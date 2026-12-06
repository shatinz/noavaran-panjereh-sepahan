import cv2
import numpy as np

# Load logo mask
logo_mask_full = cv2.imread("logo_mask.png", cv2.IMREAD_GRAYSCALE)
# The logo mask is 200x450
logo_mask_crop = logo_mask_full[25:145, 25:385]

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

def clean_frame(frame, t):
    h, w = frame.shape[:2]
    
    # Shot 1 (0 to 5s) & Shot 28 (672.7s to end): clean black
    if t < 5.0 or t > 672.6:
        return np.zeros_like(frame)
    
    # Top-left logo: y: 25..145, x: 25..385
    patch_logo = frame[25:145, 25:385]
    # Check if surrounding area is white studio background [248, 248, 248]
    # Sample borders: right of logo (x: 390..405, y: 30..140) and bottom of logo (y: 150..165, x: 30..380)
    border_r = frame[30:140, 390:405]
    border_b = frame[150:165, 30:380]
    is_white_r = np.all(np.abs(border_r.astype(float) - 248.0) < 15)
    is_white_b = np.all(np.abs(border_b.astype(float) - 248.0) < 15)
    
    if is_white_r and is_white_b:
        # 100% white studio background: simply fill with [248, 248, 248]
        frame[25:145, 25:385] = [248, 248, 248]
    else:
        # Profile passes underneath: inpaint using logo mask
        frame[25:145, 25:385] = cv2.inpaint(patch_logo, logo_mask_crop, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
        
    # Shot 8 Center Banner (116.8s to 146.0s):
    if 116.8 <= t <= 146.0:
        # Red text in banner:
        patch_b = frame[630:880, 500:1360]
        red_b = (patch_b[:, :, 2].astype(float) - np.maximum(patch_b[:, :, 0], patch_b[:, :, 1])) > 30
        red_b = cv2.dilate(red_b.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        frame[630:880, 500:1360] = cv2.inpaint(patch_b, red_b, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
        
        # White background left of profile: x: 500..950
        # If border is white, clean the shadow on the white side
        patch_bw = frame[640:870, 500:960]
        # Any grey pixel (160..240) in this region that is not green
        is_grey = (patch_bw[:, :, 0] > 140) & (patch_bw[:, :, 1] > 140) & (patch_bw[:, :, 2] > 140) & \
                  (np.abs(patch_bw[:, :, 0].astype(float) - patch_bw[:, :, 1]) < 15)
        # Fill grey banner on white background with 248
        patch_bw[is_grey] = [248, 248, 248]
        frame[640:870, 500:960] = patch_bw
        
    # Shot 10 Technical Callout (146.8s to 153.4s):
    if 146.5 <= t <= 153.5:
        # Black text "20068" & cyan line & yellow tag
        patch_10 = frame[650:870, 580:1780]
        dark = (patch_10[:, :, 0] < 90) & (patch_10[:, :, 1] < 90) & (patch_10[:, :, 2] < 90)
        cyan = (patch_10[:, :, 0] > 130) & (patch_10[:, :, 1] > 165) & (patch_10[:, :, 2] < 165)
        yellow = (patch_10[:, :, 0] < 90) & (patch_10[:, :, 1] > 160) & (patch_10[:, :, 2] > 175)
        m10 = cv2.dilate((dark | cyan | yellow).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        frame[650:870, 580:1780] = cv2.inpaint(patch_10, m10, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
        
    # Shot 16 Technical Callouts (440s to 540s):
    if 440.0 <= t <= 540.0:
        # Callouts are on the white background x: 100..1100, y: 550..850
        patch_16 = frame[550:850, 100:1100]
        dark = (patch_16[:, :, 0] < 80) & (patch_16[:, :, 1] < 80) & (patch_16[:, :, 2] < 80)
        cyan = (patch_16[:, :, 0] > 130) & (patch_16[:, :, 1] > 165) & (patch_16[:, :, 2] < 165)
        yellow = (patch_16[:, :, 0] < 90) & (patch_16[:, :, 1] > 160) & (patch_16[:, :, 2] > 175)
        m16 = cv2.dilate((dark | cyan | yellow).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        frame[550:850, 100:1100] = cv2.inpaint(patch_16, m16, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

    # Credits "DIRECTED BY AKPA iran" (550s to 658s):
    if 550.0 <= t <= 658.0:
        patch_dir = frame[380:620, 680:1280]
        white_txt = (patch_dir[:, :, 0] > 200) & (patch_dir[:, :, 1] > 200) & (patch_dir[:, :, 2] > 200)
        m_dir = cv2.dilate(white_txt.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        frame[380:620, 680:1280] = cv2.inpaint(patch_dir, m_dir, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

    # Red text on glass "AKPA" (detected whenever present across the window):
    # In shots with the window (5s to 670s):
    # Red text on green glass:
    # Green glass has B ~ 130..190, G ~ 160..210, R ~ 130..180
    # Red text has R > 120 and R - G > 40 and R - B > 40
    red_on_glass = (frame[:, :, 2].astype(float) - frame[:, :, 1].astype(float) > 40) & \
                   (frame[:, :, 2].astype(float) - frame[:, :, 0].astype(float) > 40) & \
                   (frame[:, :, 2] > 100)
    # Exclude the red sealant in Shot 7 & Shot 8 (y: 500..1000, x: 1000..1300 in Shot 7/8)
    if 42.0 <= t <= 146.0:
        # Don't touch the red corner sealant membrane in shots 7 and 8!
        red_on_glass[400:1080, 800:1400] = False
    
    # Also exclude the red line of the top-left logo (already handled)
    red_on_glass[0:180, 0:420] = False
    
    if np.sum(red_on_glass) > 0:
        m_glass = cv2.dilate(red_on_glass.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        frame = cv2.inpaint(frame, m_glass, inpaintRadius=3, flags=cv2.INPAINT_TELEA)

    # Shot 27 Contact Information (663s to 672.6s):
    if 663.0 <= t <= 672.6:
        # "شماره تماس: 041-3103" is at y: 190..350, x: 90..460
        # Background is white [248, 248, 248]
        frame[190:350, 90:460] = [248, 248, 248]

    return frame

# Test on key timestamps
test_timestamps = [2, 10, 30, 130, 150, 474, 514, 630, 670, 680]
for t in test_timestamps:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cleaned = clean_frame(frame, t)
        cv2.imwrite(f"cleaned_t{t}s.png", cleaned)
        print(f"Processed and saved cleaned_t{t}s.png")

cap.release()
print("All test frames cleaned successfully!")

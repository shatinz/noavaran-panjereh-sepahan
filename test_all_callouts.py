import cv2
import numpy as np

# Callout regions catalog: (t_start, t_end, (ymin, ymax, xmin, xmax))
CALLOUTS = [
    # t=23.0..28.0: 20791-20792
    (23.0, 28.0, 720, 930, 150, 950),
    # t=29.5..34.5: 21689
    (29.5, 34.5, 800, 1020, 80, 950),
    # t=35.0..41.0: 21689 top right
    (35.0, 41.0, 140, 320, 1050, 1850),
    # t=146.5..153.5: 20068 (Shot 10)
    (146.5, 153.5, 620, 900, 580, 1800),
    # t=195.5..200.5: 20796-20797
    (195.5, 200.5, 680, 920, 250, 1100),
    # t=203.5..207.5: 20902
    (203.5, 207.5, 800, 1000, 250, 1050),
    # t=211.5..216.5: 21208
    (211.5, 216.5, 280, 500, 1150, 1850),
    # t=383.0..388.0: MO19
    (383.0, 388.0, 520, 750, 1150, 1750),
    # t=410.5..414.5: 24 a
    (410.5, 414.5, 560, 780, 140, 700),
    # t=419.0..421.5: 20795
    (419.0, 421.5, 750, 960, 250, 800),
    # t=440.0..540.0: Shot 16 all callouts (1008, 10444, NPP028, 10443)
    (440.0, 540.0, 200, 950, 50, 1850),
    # t=563.5..567.5: TS 143
    (563.5, 567.5, 720, 920, 1180, 1750),
    # t=593.5..598.5: 31106
    (593.5, 598.5, 750, 980, 850, 1600),
    # t=618.5..622.5: Stoper
    (618.5, 622.5, 740, 950, 1180, 1750)
]

def clean_callout(frame, ymin, ymax, xmin, xmax):
    patch = frame[ymin:ymax, xmin:xmax]
    # Detect dark text
    dark = (patch[:, :, 0] < 90) & (patch[:, :, 1] < 90) & (patch[:, :, 2] < 90)
    # Detect cyan leader line: blue > 120, green > 140, red < 140, blue > red + 30
    cyan = (patch[:, :, 0] > 120) & (patch[:, :, 1] > 140) & (patch[:, :, 2] < 140) & (patch[:, :, 0].astype(int) - patch[:, :, 2].astype(int) > 30)
    # Detect yellow tag: red > 150, green > 150, blue < 100
    yellow = (patch[:, :, 2] > 150) & (patch[:, :, 1] > 150) & (patch[:, :, 0] < 100)
    
    mask = (dark | cyan | yellow).astype(np.uint8) * 255
    if np.sum(mask) > 0:
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask_dilated = cv2.dilate(mask, kernel)
        cleaned_patch = cv2.inpaint(patch, mask_dilated, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
        frame[ymin:ymax, xmin:xmax] = cleaned_patch
    return frame

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

test_ts = [25.5, 32.0, 38.0, 149.0, 198.0, 205.0, 214.0, 385.0, 412.0, 420.0, 442.0, 471.5, 505.0, 524.0, 565.0, 595.0, 620.0]

for t in test_ts:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if not ret:
        continue
    # Save original crop
    for t0, t1, ymin, ymax, xmin, xmax in CALLOUTS:
        if t0 <= t <= t1:
            orig = frame.copy()
            cleaned = clean_callout(frame, ymin, ymax, xmin, xmax)
            # Save side by side or cleaned
            cv2.imwrite(f"callout_test_{int(t)}s_clean.png", cleaned[ymin:ymax, xmin:xmax])
            cv2.imwrite(f"callout_test_{int(t)}s_orig.png", orig[ymin:ymax, xmin:xmax])
            print(f"Tested t={t}s: callout cleaned")
            break

cap.release()
print("All callout tests done.")

import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# We want to check: for each shot or frame, does the 3D model intersect with the top-left box?
# Logo box: x in [25, 385], y in [25, 145]
# Let's check the perimeter of the logo box:
# Top border: y=20, x in [20, 390]
# Bottom border: y=150, x in [20, 390]
# Right border: x=390, y in [20, 150]
# If all borders are pure white (~248), then the background of the logo is 100% white cyclorama!
# If borders are not white, then 3D geometry is passing through!

non_white_frames = []
shot_stats = {}

# Check every 10th frame (about 0.4s intervals)
step = 10
for i in range(0, total_frames, step):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i)
    ret, frame = cap.read()
    if not ret:
        break
    
    # Check borders around the logo
    bottom_border = frame[150:155, 20:390]
    right_border = frame[20:150, 390:395]
    
    # Mean deviation from white [248, 248, 248]
    dev_b = np.mean(np.abs(bottom_border.astype(np.float32) - 248.0))
    dev_r = np.mean(np.abs(right_border.astype(np.float32) - 248.0))
    
    is_non_white = (dev_b > 15) or (dev_r > 15)
    t = i / fps
    if is_non_white:
        non_white_frames.append((i, t, dev_b, dev_r))

cap.release()

with open("non_white_logo_frames.txt", "w", encoding="utf-8") as f:
    f.write(f"Total sampled frames: {total_frames // step}\n")
    f.write(f"Non-white border frames count: {len(non_white_frames)}\n")
    # Group into time ranges
    if non_white_frames:
        ranges = []
        start_t = non_white_frames[0][1]
        prev_t = start_t
        for idx, t, db, dr in non_white_frames[1:]:
            if t - prev_t > 1.0:
                ranges.append((start_t, prev_t))
                start_t = t
            prev_t = t
        ranges.append((start_t, prev_t))
        f.write("Time ranges where 3D model intersects top-left:\n")
        for st, en in ranges:
            f.write(f"  {st:6.1f}s - {en:6.1f}s ({en-st:5.1f}s)\n")

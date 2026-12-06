import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

# Shot 8: 116.8s to 146.0s (frames 2800 to 3500)
# Let's compare frame 2800, 2900, 3000, 3100, 3200, 3300, 3400, 3500
frames = []
for f_idx in [2800, 2900, 3000, 3100, 3200, 3300, 3400, 3500]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
    ret, frame = cap.read()
    if ret:
        frames.append((f_idx, frame))

cap.release()

with open("shot8_motion.txt", "w", encoding="utf-8") as f:
    for i in range(len(frames) - 1):
        f1_idx, f1 = frames[i]
        f2_idx, f2 = frames[i+1]
        # Diff in the top-right profile area (away from banner and logo: y: 150..500, x: 1000..1800)
        p1 = f1[150:500, 1000:1800]
        p2 = f2[150:500, 1000:1800]
        mean_diff = np.mean(np.abs(p1.astype(np.float32) - p2.astype(np.float32)))
        f.write(f"Frames {f1_idx} -> {f2_idx}: mean diff = {mean_diff:.2f}\n")

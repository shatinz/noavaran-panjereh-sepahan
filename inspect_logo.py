import cv2
import json
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
duration = total_frames / fps

print(f"Video: {width}x{height} @ {fps:.3f} fps, {total_frames} frames, {duration:.2f} s")

# Check the top-left logo in sample frames from shot 2 to 27
# Let's inspect frames at 10s, 30s, 60s, 100s, 200s, 300s, 400s, 500s, 600s
sample_times = [10, 30, 60, 100, 150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650]
logo_crops = []

for t in sample_times:
    frame_idx = int(t * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ret, frame = cap.read()
    if ret:
        # Top-left region: y: 0 to 180, x: 0 to 450
        crop = frame[0:180, 0:450]
        logo_crops.append((t, crop))
        # Check background color around the logo: e.g. at x=400, y=50, or y=160, x=50
        bg_sample = frame[160:175, 400:440]
        mean_bg = np.mean(bg_sample, axis=(0, 1))
        print(f"Time {t:3d}s: top-left region sample bg BGR = {mean_bg}")

cap.release()

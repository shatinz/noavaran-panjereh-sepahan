import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

# Shot 8 starts at 116.825s, ends at 146.063s
# Sample at 117s, 120s, 125s, 130s, 135s, 140s, 145s
for t in [117, 120, 125, 130, 135, 140, 145]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"banner_s8_{t}s.png", frame[600:880, 450:1400])

cap.release()
print("Saved Shot 8 banner samples")

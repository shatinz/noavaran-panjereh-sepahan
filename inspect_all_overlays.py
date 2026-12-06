import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

# Let's inspect specific scenes:
# 1. Shot 8 banner: sample around 120s, 130s, 140s
for t in [120, 130, 140]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"shot8_frame_{t}s.png", frame)

# 2. Shot 10 callout: sample at 148s, 150s
for t in [148, 150]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"shot10_frame_{t}s.png", frame)

# 3. Shot 16 callouts: sample at 440s, 470s, 510s
for t in [440, 470, 510]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"shot16_frame_{t}s.png", frame)

# 4. Shot 18 credit: sample at 620s, 630s
for t in [620, 630]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"shot18_frame_{t}s.png", frame)

# 5. Shot 27 contact: sample at 665s, 670s
for t in [665, 670]:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"shot27_frame_{t}s.png", frame)

cap.release()
print("Saved all diagnostic frames!")

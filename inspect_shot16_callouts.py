import cv2
import numpy as np

# Let's inspect frame at 474s (where "درپوش سه لنگه وسط بازشو 10444" appears)
cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

# Frame at 474s
cap.set(cv2.CAP_PROP_POS_FRAMES, int(474 * fps))
ret, f474 = cap.read()
if ret:
    cv2.imwrite("shot16_callout1.png", f474)

# Frame at 514s
cap.set(cv2.CAP_PROP_POS_FRAMES, int(514 * fps))
ret, f514 = cap.read()
if ret:
    cv2.imwrite("shot16_callout2.png", f514)

cap.release()
print("Saved shot 16 callouts")

import cv2

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
# frame at 10s
cap.set(cv2.CAP_PROP_POS_FRAMES, int(10 * 23.976))
ret, frame = cap.read()
if ret:
    # Save the top-left 300x500 crop
    crop = frame[0:200, 0:450]
    cv2.imwrite("logo_crop_10s.png", crop)
    print("Saved logo_crop_10s.png")

# Also check at 30s (where 3D model is behind)
cap.set(cv2.CAP_PROP_POS_FRAMES, int(30 * 23.976))
ret, frame = cap.read()
if ret:
    crop = frame[0:200, 0:450]
    cv2.imwrite("logo_crop_30s.png", crop)
    print("Saved logo_crop_30s.png")

# Check at 150s
cap.set(cv2.CAP_PROP_POS_FRAMES, int(150 * 23.976))
ret, frame = cap.read()
if ret:
    crop = frame[0:200, 0:450]
    cv2.imwrite("logo_crop_150s.png", crop)
    print("Saved logo_crop_150s.png")

cap.release()

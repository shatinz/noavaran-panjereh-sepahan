import cv2
import numpy as np

crop = cv2.imread("real_crop_line_10.png")

# Mask:
# 1. Black text: grayscale < 120
gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
text_m = gray < 120

# 2. Cyan line:
cyan_m = (crop[:, :, 0] > 140) & (crop[:, :, 1] > 170) & (crop[:, :, 2] < 160)

# 3. Yellow tag:
yellow_m = (crop[:, :, 0] < 100) & (crop[:, :, 1] > 160) & (crop[:, :, 2] > 180)

mask = (text_m | cyan_m | yellow_m).astype(np.uint8) * 255
# Dilate by 3 pixels
mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

clean = cv2.inpaint(crop, mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_real_crop_line.png", clean)
print("Saved clean_real_crop_line.png")

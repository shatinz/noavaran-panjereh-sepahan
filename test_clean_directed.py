import cv2
import numpy as np

crop = cv2.imread("directed_by_crop.png")

# Text is bright white:
white = (crop[:, :, 0] > 200) & (crop[:, :, 1] > 200) & (crop[:, :, 2] > 200)
# Shadow is dark grey right around the letters:
# Let's dilate the white mask by 4 pixels to capture the shadow and anti-aliasing
mask = cv2.dilate(white.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))

clean = cv2.inpaint(crop, mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_directed_by.png", clean)
print("Saved clean_directed_by.png")

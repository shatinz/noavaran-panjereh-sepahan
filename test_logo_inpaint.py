import cv2
import numpy as np

# Load the logo crop from 10s
crop = cv2.imread("logo_crop_10s.png")
# The background in crop is ~248, 248, 248
# Let's find all pixels that differ from 248 by more than 8
diff = np.abs(crop.astype(np.float32) - 248.0)
diff_max = np.max(diff, axis=2)
mask = (diff_max > 10).astype(np.uint8) * 255

# Dilate mask slightly (3px) to cover anti-aliased edges
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
mask_dilated = cv2.dilate(mask, kernel, iterations=1)

cv2.imwrite("logo_mask.png", mask_dilated)

# Let's test inpainting on logo_crop_10s.png
clean_10s = cv2.inpaint(crop, mask_dilated, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_logo_10s.png", clean_10s)

# Let's test on logo_crop_30s.png (where profile passes behind)
crop_30s = cv2.imread("logo_crop_30s.png")
clean_30s = cv2.inpaint(crop_30s, mask_dilated, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_logo_30s.png", clean_30s)

# Let's test on logo_crop_150s.png
crop_150s = cv2.imread("logo_crop_150s.png")
clean_150s = cv2.inpaint(crop_150s, mask_dilated, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_logo_150s.png", clean_150s)

print("Saved logo mask and cleaned test crops!")

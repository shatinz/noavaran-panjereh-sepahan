import cv2
import numpy as np

crop = cv2.imread("clean_directed_by.png")

# Detect red text on glass (x > 300)
patch_glass = crop[:, 300:].copy()
# Red text: R > 120, G < 60, B < 60
red = (patch_glass[:, :, 2] > 100) & (patch_glass[:, :, 1] < 70) & (patch_glass[:, :, 0] < 70)
mask_red = cv2.dilate(red.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

clean_glass = cv2.inpaint(patch_glass, mask_red, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
crop[:, 300:] = clean_glass

cv2.imwrite("clean_directed_and_glass.png", crop)
print("Saved clean_directed_and_glass.png")

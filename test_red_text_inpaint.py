import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")

# Mask only the red text inside the banner
# In BGR: R > 130, G < 70, B < 70
patch = img[630:870, 500:1360]
red_mask = (patch[:, :, 2] > 120) & (patch[:, :, 1] < 70) & (patch[:, :, 0] < 70)
red_mask = cv2.dilate(red_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

full_red_mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)
full_red_mask[630:870, 500:1360] = red_mask

clean_text_only = cv2.inpaint(img, full_red_mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_s8_text_only.png", clean_text_only)
print("Saved clean_s8_text_only.png")

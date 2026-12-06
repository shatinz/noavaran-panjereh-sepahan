import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")
h, w = img.shape[:2]

# Create full image mask for text and leader line
mask = np.zeros((h, w), dtype=np.uint8)

# The leader line and text are only on the right half of the frame (x > 580, y > 600)
roi = img[600:900, 580:1800]

# Dark text:
# To avoid picking up the shadow, notice text is very sharp black (< 60)
# while shadow is smooth grey (> 120)
dark_text = (roi[:, :, 0] < 70) & (roi[:, :, 1] < 70) & (roi[:, :, 2] < 70)

# Cyan line:
cyan_line = (roi[:, :, 0] > 140) & (roi[:, :, 1] > 180) & (roi[:, :, 2] < 170)

# Yellow tag:
yellow_tag = (roi[:, :, 0] < 100) & (roi[:, :, 1] > 150) & (roi[:, :, 2] > 180)

roi_mask = dark_text | cyan_line | yellow_tag
# Dilate by 3 pixels
roi_mask = cv2.dilate(roi_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

mask[600:900, 580:1800] = roi_mask
cv2.imwrite("test_shot10_mask.png", mask)

# Full inpaint
clean_full = cv2.inpaint(img, mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_shot10_full.png", clean_full)
print("Saved clean_shot10_full.png")

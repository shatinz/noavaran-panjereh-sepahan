import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")

# In Shot 10, the text and line are in y: 620..880, x: 550..1800
# The text is dark black (R < 80, G < 80, B < 80)
# The line is cyan/green [B > 140, G > 180, R < 160]
# The tag is yellow [B < 80, G > 160, R > 180]
patch = img[620:880, 550:1800].copy()

# Mask of dark text:
dark_text = (patch[:, :, 0] < 80) & (patch[:, :, 1] < 80) & (patch[:, :, 2] < 80)
# Mask of cyan line:
cyan_line = (patch[:, :, 0] > 140) & (patch[:, :, 1] > 180) & (patch[:, :, 2] < 160)
# Mask of yellow tag:
yellow_tag = (patch[:, :, 0] < 100) & (patch[:, :, 1] > 150) & (patch[:, :, 2] > 180)

mask = dark_text | cyan_line | yellow_tag
# Dilate slightly by 4px to cover edges
mask = cv2.dilate(mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

clean_patch = cv2.inpaint(patch, mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
img[620:880, 550:1800] = clean_patch

cv2.imwrite("clean_shot10_gradient.png", img)
print("Saved clean_shot10_gradient.png")

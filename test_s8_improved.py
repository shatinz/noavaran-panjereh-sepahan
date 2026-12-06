import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")

# In Shot 8:
# 1. Left of the profile: x < 970
# The background is white. Any pixel in y: 620..880, x: 450..970 that is not white (diff > 5 from 248) is the banner or shadow!
# If we set them to [248, 248, 248], the left half of the banner completely disappears into the white background!
patch_left = img[620:880, 450:970]
diff_left = np.max(np.abs(patch_left.astype(np.float32) - 248.0), axis=2)
# Create mask where it differs from white
mask_left = diff_left > 5
patch_left[mask_left] = [248, 248, 248]
img[620:880, 450:970] = patch_left

# 2. Over the profile: remove the red text and the grey trapezoid overlay
# Let's see: on the profile (x: 970..1360, y: 620..880), find the red text:
patch_right = img[620:880, 970:1360]
# Red text: R is high compared to G and B
red_mask = (patch_right[:, :, 2].astype(float) - np.maximum(patch_right[:, :, 0], patch_right[:, :, 1])) > 30
red_mask = cv2.dilate(red_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))

# Inpaint the red text on the right patch:
clean_right = cv2.inpaint(patch_right, red_mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
img[620:880, 970:1360] = clean_right

# 3. Top-left logo:
logo_patch = img[20:150, 20:385]
diff_logo = np.max(np.abs(logo_patch.astype(np.float32) - 248.0), axis=2)
# In this frame, top-left is over the green profile:
mask_logo = cv2.imread("logo_mask.png", cv2.IMREAD_GRAYSCALE)[20:150, 20:385]
img[20:150, 20:385] = cv2.inpaint(logo_patch, mask_logo, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

cv2.imwrite("test_s8_improved.png", img)
print("Saved test_s8_improved.png")

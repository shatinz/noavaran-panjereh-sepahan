import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")

# In Shot 10, the text and line are in y: 600..900, x: 550..1800
# Notice that behind the text and line, the background is pure white [248, 248, 248]
# except for the tip of the leader line that touches the stainless steel rail!
# Let's inspect the patch:
patch = img[600:900, 550:1800].copy()

# The text is black, the leader line is cyan/green [B=180..220, G=210..240, R=120..160],
# and the tag is yellow [B=40, G=200, R=230].
# The background is white [248, 248, 248].
# If we mask anything in this region where B < 240 or G < 240 or R < 240,
# BUT wait: does the 3D profile enter y: 600..900, x: 550..1800?
# In shot10_frame_150s.png:
# The 3D profile is on the left: x < 630!
# At x > 630, EVERYTHING is pure white background!
# Let's check:
print("Patch shape:", patch.shape)
# For x > 630 in full image (x > 80 in patch):
# The entire background is white!
# So any non-white pixel for x > 630 is text or leader line or yellow tag!
# And for x <= 630 (near the rail):
# The line tip is just a tiny green rectangle at the rail.
patch_white_area = patch[:, 80:]
diff = np.max(np.abs(patch_white_area.astype(np.float32) - 248.0), axis=2)
patch_white_area[diff > 10] = [248, 248, 248]
patch[:, 80:] = patch_white_area

# For the tiny line tip touching the rail (x between 580 and 630, y between 620 and 780):
tip_patch = img[620:780, 580:635]
# Tip is cyan [180, 220, 130]
tip_mask = (tip_patch[:, :, 0] > 150) & (tip_patch[:, :, 1] > 180) & (tip_patch[:, :, 2] < 160)
tip_mask = cv2.dilate(tip_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))
clean_tip = cv2.inpaint(tip_patch, tip_mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
img[620:780, 580:635] = clean_tip

img[600:900, 550:1800] = patch

# Also remove top-left logo:
# Top-left is over green profile in this frame:
logo_mask = cv2.imread("logo_mask.png", cv2.IMREAD_GRAYSCALE)
img[0:200, 0:450] = cv2.inpaint(img[0:200, 0:450], logo_mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

cv2.imwrite("clean_shot10_test.png", img)
print("Saved clean_shot10_test.png")

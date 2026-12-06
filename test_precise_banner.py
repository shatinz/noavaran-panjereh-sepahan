import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")
h, w = img.shape[:2]

# Let's see: on the left (x < 1000), the banner is over white background.
# We can find the banner by detecting pixels that are significantly different from the white background
# or are part of the grey box.
# Grey box color is around [160, 160, 160] (BGR)
# Red text is [40, 20, 210]
# Shadow is dark grey [100..200]

# Let's inspect the exact banner region: y: 640..860, x: 500..1360
banner_region = img[630:870, 500:1360].copy()

# On the left side where x in full image is 500..1000:
# Everything inside the banner that is not the green profile can be filled with white!
# Where is the green profile?
# Green profile has high G/R ratio or dark value:
# Profile pixels in BGR: B ~ 40..80, G ~ 50..100, R ~ 50..100
# White background: B > 240, G > 240, R > 240

# Let's test inpainting with a precise mask:
mask = np.zeros((h, w), dtype=np.uint8)

# The grey box + shadow polygon:
# Let's detect non-white pixels in y: 640..860, x: 500..1000
patch_left = img[630:870, 500:1000]
diff_left = np.max(np.abs(patch_left.astype(np.float32) - 248.0), axis=2)
# Any pixel differing by > 8 in this left region is banner or shadow!
mask_left = (diff_left > 8).astype(np.uint8) * 255
mask[630:870, 500:1000] = mask_left

# On the right side (x: 1000..1360), find the banner and red text over the profile:
patch_right = img[630:870, 1000:1360]
# The banner here has red text or grey tint
# Red text:
red_text = (patch_right[:, :, 2] > 140) & (patch_right[:, :, 1] < 60) & (patch_right[:, :, 0] < 60)
# English text "AKPA IRAN": red text as well!
# Grey box edge and body:
# Let's create polygon for the right half of the banner
# Polygon in patch_right coords (x offset 1000, y offset 630):
# From x=1000 (0 in patch) to x=1350 (350 in patch)
# Top-right corner of banner is around (1320-1000, 640-630) = (320, 10)
# Bottom-right corner is around (1350-1000, 850-630) = (350, 220)
pts_right = np.array([
    [0, 220],
    [0, 10],
    [330, 10],
    [355, 220]
], np.int32)
poly_mask_right = np.zeros((patch_right.shape[0], patch_right.shape[1]), dtype=np.uint8)
cv2.fillPoly(poly_mask_right, [pts_right], 255)
mask[630:870, 1000:1360] = cv2.dilate(poly_mask_right, cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5)))

cv2.imwrite("precise_banner_mask.png", mask)

# For the left part (x < 1000), since it's on white background, directly set to [248, 248, 248]!
clean_img = img.copy()
clean_img[630:870, 500:1000][mask_left > 0] = [248, 248, 248]

# For the right part (x >= 1000), inpaint only the right part with radius 5
clean_img = cv2.inpaint(clean_img, mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)

cv2.imwrite("clean_s8_precise.png", clean_img)
print("Saved clean_s8_precise.png")

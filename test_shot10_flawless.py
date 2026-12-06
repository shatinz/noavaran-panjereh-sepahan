import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")
h, w = img.shape[:2]

mask = np.zeros((h, w), dtype=np.uint8)

# 1. Text area: y: 640..780, x: 920..1780
# In this area, background is bright floor (> 230)
patch_t = img[640:780, 920:1780]
# Any pixel with brightness < 200 is text!
gray_t = cv2.cvtColor(patch_t, cv2.COLOR_BGR2GRAY)
text_m = (gray_t < 210).astype(np.uint8) * 255
text_m = cv2.dilate(text_m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
mask[640:780, 920:1780] = text_m

# 2. Line & Tag area: y: 730..800, x: 670..1750
patch_l = img[730:800, 670:1750]
line_m = ((patch_l[:, :, 0] > 140) & (patch_l[:, :, 1] > 175) & (patch_l[:, :, 2] < 170)) | \
         ((patch_l[:, :, 0] < 110) & (patch_l[:, :, 1] > 140) & (patch_l[:, :, 2] > 170))
line_m = cv2.dilate(line_m.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5)))
mask[730:800, 670:1750] = np.maximum(mask[730:800, 670:1750], line_m)

# 3. Vertical line tip: y: 630..770, x: 575..630
patch_v = img[630:770, 575:630]
v_m = (patch_v[:, :, 0] > 140) & (patch_v[:, :, 1] > 175) & (patch_v[:, :, 2] < 170)
v_m = cv2.dilate(v_m.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))
mask[630:770, 575:630] = np.maximum(mask[630:770, 575:630], v_m)

clean_img = cv2.inpaint(img, mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_shot10_flawless.png", clean_img)
print("Saved clean_shot10_flawless.png")

import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")

# Text "ریل زیر چرخ بلبرینگ 20068" is strictly in:
# y: 650..770, x: 950..1780
patch_text = img[650:770, 950:1780].copy()
# In this region, background is smooth floor (values around 200..250)
# Text is black (values < 100)
text_mask = (patch_text[:, :, 0] < 100) & (patch_text[:, :, 1] < 100) & (patch_text[:, :, 2] < 100)
text_mask = cv2.dilate(text_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

clean_text = cv2.inpaint(patch_text, text_mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
img[650:770, 950:1780] = clean_text

# Yellow tag and horizontal leader line:
# y: 730..800, x: 670..1750
patch_line = img[730:800, 670:1750].copy()
# Cyan line [180, 220, 130] or Yellow tag [40, 200, 230]
line_mask = ((patch_line[:, :, 0] > 140) & (patch_line[:, :, 1] > 180) & (patch_line[:, :, 2] < 170)) | \
            ((patch_line[:, :, 0] < 100) & (patch_line[:, :, 1] > 150) & (patch_line[:, :, 2] > 180))
line_mask = cv2.dilate(line_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5)))
clean_line = cv2.inpaint(patch_line, line_mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
img[730:800, 670:1750] = clean_line

# Vertical leader line segment:
# y: 630..770, x: 575..630
patch_v = img[630:770, 575:630].copy()
v_mask = (patch_v[:, :, 0] > 140) & (patch_v[:, :, 1] > 180) & (patch_v[:, :, 2] < 170)
v_mask = cv2.dilate(v_mask.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))
clean_v = cv2.inpaint(patch_v, v_mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
img[630:770, 575:630] = clean_v

cv2.imwrite("clean_shot10_perfect.png", img)
print("Saved clean_shot10_perfect.png")

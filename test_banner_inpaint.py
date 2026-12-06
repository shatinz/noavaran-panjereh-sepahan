import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")
# Let's create a mask for the banner
# The banner box is roughly y: 640 to 860, x: 480 to 1350
patch = img[630:870, 480:1350]

# Banner contains grey background (#a0a0a0), red text, and black drop shadow
# Background around it is white (x < 1000) or green profile (x > 1000)
# Let's create a polygon mask of the trapezoid banner + shadow
mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)

# The trapezoid vertices in full image coordinates:
# top-left: (640, 640)
# top-right: (1320, 640)
# bottom-right: (1340, 850)
# bottom-left: (490, 850)
pts = np.array([
    [480, 860],
    [550, 640],
    [1330, 640],
    [1360, 860]
], np.int32)

cv2.fillPoly(mask, [pts], 255)
# Dilate slightly for shadow
mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15)), iterations=1)

cv2.imwrite("banner_mask.png", mask)

# Test inpaint
clean_s8 = cv2.inpaint(img, mask, inpaintRadius=7, flags=cv2.INPAINT_TELEA)
cv2.imwrite("clean_s8_130s.png", clean_s8)
print("Saved clean_s8_130s.png")

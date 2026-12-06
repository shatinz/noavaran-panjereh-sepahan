import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")

# Let's search for black text in the lower half (y > 500, x > 500)
patch = img[500:1080, 500:1920]
# Black text: B < 50, G < 50, R < 50
black_pixels = (patch[:, :, 0] < 50) & (patch[:, :, 1] < 50) & (patch[:, :, 2] < 50)
ys, xs = np.where(black_pixels)

with open("text_coords_10.txt", "w", encoding="utf-8") as f:
    f.write(f"Black text Y range: {ys.min() + 500} to {ys.max() + 500}\n")
    f.write(f"Black text X range: {xs.min() + 500} to {xs.max() + 500}\n")

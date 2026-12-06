import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")

# Let's find the yellow tag: yellow is B < 80, G > 180, R > 200
yellow = (img[:, :, 0] < 80) & (img[:, :, 1] > 180) & (img[:, :, 2] > 200)
ys, xs = np.where(yellow)

with open("yellow_tag_pos.txt", "w", encoding="utf-8") as f:
    f.write(f"Yellow tag Y: {ys.min()} to {ys.max()}\n")
    f.write(f"Yellow tag X: {xs.min()} to {xs.max()}\n")

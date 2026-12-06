import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")

# Let's find non-white pixels in the region y: 600..900, x: 400..1400
# Background is 248, 248, 248
diff = np.max(np.abs(img[600:900, 400:1400].astype(np.float32) - 248.0), axis=2)
# Save diff visualization
cv2.imwrite("banner_diff.png", (diff > 15).astype(np.uint8) * 255)

# Also let's find the red text in that region
patch = img[600:900, 400:1400]
red_mask = (patch[:, :, 2] > 140) & (patch[:, :, 1] < 60) & (patch[:, :, 0] < 60)
cv2.imwrite("banner_red_text.png", red_mask.astype(np.uint8) * 255)

# Where is the red text?
ys, xs = np.where(red_mask)
with open("banner_box.txt", "w", encoding="utf-8") as f:
    f.write(f"Red text Y: {ys.min() + 600} to {ys.max() + 600}\n")
    f.write(f"Red text X: {xs.min() + 400} to {xs.max() + 400}\n")

import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")
# Crop Y: 720..815, X: 1070..1780
crop_text = img[720:815, 1070:1780]
cv2.imwrite("real_crop_text_10.png", crop_text)

# And the leader line is at Y: 730..890, X: 580..1750
crop_line = img[730:890, 580:1750]
cv2.imwrite("real_crop_line_10.png", crop_line)

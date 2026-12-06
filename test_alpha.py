import cv2
import numpy as np

# Load the logo crop on white background (10s)
crop_white = cv2.imread("logo_crop_10s.png").astype(np.float32)

# Check the red box: the red color is roughly [B=40, G=12, R=215]
# On white background [248, 248, 248], wherever Alpha=1, Frame=Logo.
# Let's inspect the values of the red box and the black text:
# For black text: Logo is [0, 0, 0] or [30, 30, 30].
# If Logo is [0,0,0], then Frame = (1-Alpha)*248, so Alpha = 1 - Frame/248!
# Let's check!
print("Crop white shape:", crop_white.shape)
# Sample a pixel in the black text 'AKPAI': around y=80, x=180
print("Pixel in 'A':", crop_white[80, 180])
# Sample a pixel in the red box: around y=80, x=80
print("Pixel in red 'P':", crop_white[80, 80])
# Sample white background: around y=10, x=10
print("White background:", crop_white[10, 10])

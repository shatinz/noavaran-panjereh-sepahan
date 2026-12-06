import cv2
import numpy as np

img = cv2.imread("shot8_frame_130s.png")

# Let's inspect the white background area:
# Outside banner (x=300, y=700): pure white ~248
print("White outside banner:", img[700, 300])

# Inside grey banner where background is white: (x=600, y=660)
print("Grey banner on white bg:", img[660, 600])

# Inside banner on the red sealant: (x=1150, y=750)
print("Inside banner on red sealant:", img[750, 1150])

# Just above banner on red sealant: (x=1150, y=600)
print("Above banner on red sealant:", img[600, 1150])

# Calculate alpha:
# If Frame = Alpha * Banner_Color + (1 - Alpha) * Background
# For white background (Background = 248):
# If Frame = 180, then 180 = Alpha * Banner_Color + (1 - Alpha) * 248
# Let's test!
with open("banner_alpha_test.txt", "w", encoding="utf-8") as f:
    f.write(f"White outside banner: {img[700, 300]}\n")
    f.write(f"Grey banner on white: {img[660, 600]}\n")
    f.write(f"Inside banner on red: {img[750, 1150]}\n")
    f.write(f"Above banner on red: {img[600, 1150]}\n")

import cv2
import numpy as np

crop_white = cv2.imread("logo_crop_10s.png").astype(np.float32)

with open("test_alpha_res.txt", "w", encoding="utf-8") as f:
    f.write(f"Crop white shape: {crop_white.shape}\n")
    f.write(f"Pixel in 'A' (y=80, x=180): {crop_white[80, 180]}\n")
    f.write(f"Pixel in red 'P' (y=80, x=80): {crop_white[80, 80]}\n")
    f.write(f"White background (y=10, x=10): {crop_white[10, 10]}\n")

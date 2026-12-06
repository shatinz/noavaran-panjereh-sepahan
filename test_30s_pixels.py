import cv2
import numpy as np

crop_30s = cv2.imread("logo_crop_30s.png").astype(np.float32)

with open("test_30s_res.txt", "w", encoding="utf-8") as f:
    f.write(f"30s Pixel in 'A' (y=80, x=180): {crop_30s[80, 180]}\n")
    f.write(f"30s Pixel in red 'P' (y=80, x=80): {crop_30s[80, 80]}\n")
    # Also check nearby background on the profile at y=80, x=380 (outside logo)
    f.write(f"30s Profile nearby (y=80, x=380): {crop_30s[80, 380]}\n")

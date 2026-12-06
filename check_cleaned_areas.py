import cv2
import numpy as np

# 1. Check t=2s (intro) - should be solid black
f02 = cv2.imread("verify_t02s_intro.png")
is_black_02 = np.all(f02 == 0)

# 2. Check t=15s top-left logo (y:25..145, x:25..385)
f15 = cv2.imread("verify_t15s_topleft_logo.png")
patch_tl_15 = f15[25:145, 25:385]
# Background should be clean white [248, 248, 248]
is_clean_white_tl = np.all(patch_tl_15 == 248)

# 3. Check t=130s center banner (y:630..880, x:500..1360)
f130 = cv2.imread("verify_t130s_center_banner.png")
patch_b_130 = f130[630:880, 500:1360]
# Check for red text in banner
red_pixels_130 = np.sum((patch_b_130[:, :, 2].astype(float) - np.maximum(patch_b_130[:, :, 0], patch_b_130[:, :, 1])) > 30)

# 4. Check t=668s contact info (y:190..350, x:70..460)
f668 = cv2.imread("verify_t668s_contact_info.png")
patch_contact = f668[190:350, 70:460]
is_clean_white_contact = np.all(patch_contact == 248)

# 5. Check t=678s outro - should be solid black
f678 = cv2.imread("verify_t678s_outro.png")
is_black_678 = np.all(f678 == 0)

with open("pixel_verification.txt", "w", encoding="utf-8") as out:
    out.write(f"Intro (t=2s) solid black: {is_black_02}\n")
    out.write(f"Top-Left Logo (t=15s) clean studio white: {is_clean_white_tl}\n")
    out.write(f"Shot 8 Banner (t=130s) red text pixels remaining: {red_pixels_130}\n")
    out.write(f"Contact Info (t=668s) clean studio white: {is_clean_white_contact}\n")
    out.write(f"Outro (t=678s) solid black: {is_black_678}\n")

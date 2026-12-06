import cv2
import numpy as np

f15 = cv2.imread("verify_t15s_topleft_logo.png")
patch_tl_15 = f15[25:145, 25:385]

f668 = cv2.imread("verify_t668s_contact_info.png")
patch_contact = f668[190:350, 70:460]

with open("quant_noise.txt", "w") as f:
    f.write(f"patch_tl_15 min: {patch_tl_15.min()}, max: {patch_tl_15.max()}, mean: {patch_tl_15.mean():.2f}, std: {patch_tl_15.std():.2f}\n")
    f.write(f"patch_contact min: {patch_contact.min()}, max: {patch_contact.max()}, mean: {patch_contact.mean():.2f}, std: {patch_contact.std():.2f}\n")

import cv2
import numpy as np

img = cv2.imread("shot10_frame_150s.png")
# Let's crop right around the text: y: 680..760, x: 1050..1780
crop_text = img[680:760, 1050:1780]
cv2.imwrite("crop_text_10.png", crop_text)

# Check pixel values inside crop_text
print("Min pixel:", np.min(crop_text, axis=(0,1)))
print("Max pixel:", np.max(crop_text, axis=(0,1)))
# Sample a pixel on the letter:
print("Pixel on letter:", crop_text[30, 200])
# Sample a pixel on the background:
print("Pixel on bg:", crop_text[5, 5])
with open("crop_text_vals.txt", "w", encoding="utf-8") as f:
    f.write(f"Letter: {crop_text[30, 200]}\n")
    f.write(f"Bg: {crop_text[5, 5]}\n")

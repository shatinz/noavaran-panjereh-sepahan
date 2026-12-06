import cv2
import numpy as np

img = cv2.imread("clean_s8_text_only.png").astype(np.float32)

# Inside the banner:
# On the left (white background), we can simply set it to [248, 248, 248]!
# On the right (over the profile):
# Let's test alpha de-blending!
# If Frame = alpha * C_banner + (1 - alpha) * Background
# For grey banner, C_banner ~ [140, 140, 140] (or grey)
# Let's try different alpha values: 0.35, 0.4, 0.45, 0.5
for alpha in [0.35, 0.40, 0.45, 0.50]:
    C_banner = 150.0
    deblended = (img - alpha * C_banner) / (1.0 - alpha)
    deblended = np.clip(deblended, 0, 255).astype(np.uint8)
    cv2.imwrite(f"deblend_alpha_{int(alpha*100)}.png", deblended[600:880, 850:1350])

print("Saved deblend tests")

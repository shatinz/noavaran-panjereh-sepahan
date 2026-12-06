import cv2
import numpy as np

img = cv2.imread("shot18_frame_630s.png")

# Text "DIRECTED BY AKPA iran" is around y: 400..600, x: 700..1250
patch = img[400:600, 700:1250].copy()

# The text is bright white (values > 220) with dark shadow (values < 80)
# But note: it sits over the sash frame (grey/green ~80..120) and glass pane (green ~150..180)
# Let's save a crop first to see exact values
cv2.imwrite("directed_by_crop.png", patch)

print("Saved directed_by_crop.png")

import time
import cv2
import numpy as np

crop = cv2.imread("logo_crop_30s.png")
mask = cv2.imread("logo_mask.png", cv2.IMREAD_GRAYSCALE)

# Benchmark inpaint on 200x450
t0 = time.time()
for _ in range(100):
    res = cv2.inpaint(crop, mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
t1 = time.time()

fps_inpaint = 100 / (t1 - t0)
with open("benchmark_inpaint.txt", "w", encoding="utf-8") as f:
    f.write(f"Inpaint speed: {fps_inpaint:.1f} fps ({(t1-t0)/100*1000:.2f} ms per frame)\n")
    f.write(f"Estimated time for 16,000 frames: {16371 / fps_inpaint:.1f} seconds\n")

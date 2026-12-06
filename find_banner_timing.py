import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)

# Check between 116s and 146s
# The banner has bright red text "آکپا ، مرز سکوت و صدا" around y=770, x=500..1200
# Red color in BGR: R > 150, G < 50, B < 50
banner_frames = []

start_f = int(116.8 * fps)
end_f = int(146.1 * fps)

for f_idx in range(start_f, end_f, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
    ret, frame = cap.read()
    if not ret:
        break
    patch = frame[650:850, 480:1350]
    # Check red text
    red_mask = (patch[:, :, 2] > 140) & (patch[:, :, 1] < 60) & (patch[:, :, 0] < 60)
    red_count = np.sum(red_mask)
    t = f_idx / fps
    if red_count > 100:
        banner_frames.append((f_idx, t, red_count))

cap.release()

with open("banner_timing.txt", "w", encoding="utf-8") as f:
    if banner_frames:
        f.write(f"Banner appears at {banner_frames[0][1]:.3f}s (frame {banner_frames[0][0]})\n")
        f.write(f"Banner disappears at {banner_frames[-1][1]:.3f}s (frame {banner_frames[-1][0]})\n")
        f.write(f"Duration: {banner_frames[-1][1] - banner_frames[0][1]:.3f}s\n")
    else:
        f.write("No banner detected\n")

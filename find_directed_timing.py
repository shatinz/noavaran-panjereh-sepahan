import cv2
import numpy as np

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Search around 550s to 660s (frame 13000 to 15800)
# "DIRECTED BY AKPA iran" is around y: 400..600, x: 700..1250
# Bright white text: B > 230, G > 230, R > 230
detected_frames = []

for f_idx in range(int(550 * fps), int(660 * fps), 4):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
    ret, frame = cap.read()
    if not ret:
        break
    patch = frame[400:600, 700:1250]
    white_mask = (patch[:, :, 0] > 230) & (patch[:, :, 1] > 230) & (patch[:, :, 2] > 230)
    white_count = np.sum(white_mask)
    if white_count > 1000:  # significant white text
        detected_frames.append((f_idx, f_idx / fps, white_count))

cap.release()

with open("directed_by_timing.txt", "w", encoding="utf-8") as f:
    if detected_frames:
        f.write(f"First seen at: {detected_frames[0][1]:.3f}s (frame {detected_frames[0][0]})\n")
        f.write(f"Last seen at: {detected_frames[-1][1]:.3f}s (frame {detected_frames[-1][0]})\n")
    else:
        f.write("None detected\n")

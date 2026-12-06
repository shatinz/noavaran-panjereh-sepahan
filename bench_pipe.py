import cv2
import numpy as np
import time
import subprocess

ffmpeg_cmd = [
    "ffmpeg", "-y",
    "-f", "rawvideo",
    "-vcodec", "rawvideo",
    "-s", "1920x1080",
    "-pix_fmt", "bgr24",
    "-r", "23.976",
    "-i", "-",
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-crf", "18",
    "-pix_fmt", "yuv420p",
    "test_pipe.mp4"
]

proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

cap = cv2.VideoCapture(r"C:\Users\PC\Downloads\143-2.m4v")
t0 = time.time()
n = 100
for i in range(n):
    ret, frame = cap.read()
    if not ret:
        break
    proc.stdin.write(frame.tobytes())

proc.stdin.close()
proc.wait()
cap.release()

dt = time.time() - t0
fps = n / dt
with open("pipe_bench.txt", "w") as f:
    f.write(f"Pipe encoded {n} frames in {dt:.2f}s -> {fps:.1f} fps\n")
    f.write(f"Estimated full encode: {16371 / fps / 60:.1f} minutes\n")

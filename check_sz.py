import os

size = os.path.getsize(r"C:\Users\PC\Downloads\clean_video_temp.mp4")
with open("exact_size.txt", "w") as f:
    f.write(f"Size: {size} bytes\n")

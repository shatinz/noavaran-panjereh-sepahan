import os
import subprocess

size = os.path.getsize(r"C:\Users\PC\Downloads\audio_original.aac")
with open("audio_check.txt", "w") as f:
    f.write(f"Audio size: {size} bytes ({size / (1024*1024):.2f} MB)\n")

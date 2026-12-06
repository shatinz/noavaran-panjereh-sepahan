import subprocess

cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", r"C:\Users\PC\Downloads\clean_video_temp.mp4"]
try:
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
    with open("probe_res.txt", "w") as f:
        f.write(res.stdout + "\n" + res.stderr)
except Exception as e:
    with open("probe_res.txt", "w") as f:
        f.write(str(e))

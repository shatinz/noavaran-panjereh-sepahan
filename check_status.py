import os

p_temp = r"C:\Users\PC\Downloads\clean_video_temp.mp4"
p_out = r"C:\Users\PC\Downloads\TS143_Clean_Regenerated.mp4"

with open("status_summary.txt", "w", encoding="utf-8") as f:
    if os.path.exists(p_temp):
        f.write(f"Temp video size: {os.path.getsize(p_temp)/(1024*1024):.2f} MB\n")
    if os.path.exists(p_out):
        f.write(f"Final output size: {os.path.getsize(p_out)/(1024*1024):.2f} MB\n")
    
    with open("render_progress.txt", "r", encoding="utf-8") as rp:
        lines = rp.readlines()
        f.write(f"Latest line: {lines[-1] if lines else 'empty'}\n")

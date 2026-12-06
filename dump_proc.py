import psutil

with open("process_status.txt", "w", encoding="utf-8") as f:
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
        try:
            name = p.info['name'].lower()
            if 'python' in name or 'ffmpeg' in name:
                f.write(f"PID: {p.info['pid']}, Name: {p.info['name']}, Memory: {p.info['memory_info'].rss / (1024*1024):.1f} MB\n")
        except:
            pass

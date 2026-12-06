import psutil
import time

p1 = psutil.Process(171588)
p2 = psutil.Process(181204)

p1.cpu_percent()
p2.cpu_percent()
time.sleep(1.0)
c1 = p1.cpu_percent()
c2 = p2.cpu_percent()

with open("cpu_measure.txt", "w") as f:
    f.write(f"ffmpeg cpu: {c1}%, python cpu: {c2}%\n")

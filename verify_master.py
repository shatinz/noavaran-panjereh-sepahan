import cv2
import subprocess
import json
import os

final_video = r"C:\Users\PC\Downloads\TS143_Clean_Regenerated.mp4"

# 1. FFprobe info
probe_cmd = [
    "ffprobe", "-v", "quiet", "-print_format", "json",
    "-show_format", "-show_streams", final_video
]
res = subprocess.run(probe_cmd, capture_output=True, text=True)
data = json.loads(res.stdout)

video_stream = next(s for s in data["streams"] if s["codec_type"] == "video")
audio_stream = next(s for s in data["streams"] if s["codec_type"] == "audio")

report = []
report.append("=== MASTER VIDEO VERIFICATION ===")
report.append(f"File: {final_video}")
report.append(f"Size: {os.path.getsize(final_video) / (1024*1024):.2f} MB")
report.append(f"Format Duration: {float(data['format']['duration']):.3f}s")
report.append(f"Video Codec: {video_stream['codec_name']}, {video_stream['width']}x{video_stream['height']}, r_frame_rate: {video_stream['r_frame_rate']}")
report.append(f"Audio Codec: {audio_stream['codec_name']}, Channels: {audio_stream['channels']}, Sample Rate: {audio_stream['sample_rate']} Hz")

# 2. Extract verification frames
cap = cv2.VideoCapture(final_video)
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
report.append(f"OpenCV Frame Count: {total_frames} @ {fps:.4f} fps")

check_timestamps = [
    (2.0, "verify_t02s_intro.png"),
    (15.0, "verify_t15s_topleft_logo.png"),
    (130.0, "verify_t130s_center_banner.png"),
    (150.0, "verify_t150s_callout_shot10.png"),
    (475.0, "verify_t475s_callout_shot16.png"),
    (630.0, "verify_t630s_directed_by.png"),
    (668.0, "verify_t668s_contact_info.png"),
    (678.0, "verify_t678s_outro.png")
]

for t, filename in check_timestamps:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(filename, frame)
        report.append(f"Saved: {filename} at t={t}s")

cap.release()

with open("master_verification_report.txt", "w", encoding="utf-8") as out:
    out.write("\n".join(report) + "\n")

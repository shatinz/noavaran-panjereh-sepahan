import os
import sys
import time
import subprocess
import cv2
import numpy as np

def main():
    input_video = r"C:\Users\PC\Downloads\143-2.m4v"
    audio_file = r"C:\Users\PC\Downloads\audio_original.aac"
    temp_video = r"C:\Users\PC\Downloads\clean_video_temp.mp4"
    final_output = r"C:\Users\PC\Downloads\TS143_Clean_Regenerated.mp4"
    log_file = "render_progress.txt"

    with open(log_file, "w", encoding="utf-8") as log:
        log.write("Starting TS143 Video Clean & Regeneration Pipeline...\n")

    # Load logo mask
    logo_mask_full = cv2.imread("logo_mask.png", cv2.IMREAD_GRAYSCALE)
    if logo_mask_full is None:
        raise RuntimeError("logo_mask.png not found!")
    logo_mask_crop = logo_mask_full[25:145, 25:385]

    # Technical Callout regions catalog: (t_start, t_end, (ymin, ymax, xmin, xmax))
    CALLOUTS = [
        (23.0, 28.0, 720, 930, 150, 950),
        (29.5, 34.5, 800, 1020, 80, 950),
        (35.0, 41.0, 140, 320, 1050, 1850),
        (146.5, 153.5, 620, 900, 580, 1800),
        (195.5, 200.5, 680, 920, 250, 1100),
        (203.5, 207.5, 800, 1000, 250, 1050),
        (211.5, 216.5, 280, 500, 1150, 1850),
        (383.0, 388.0, 520, 750, 1150, 1750),
        (410.5, 414.5, 560, 780, 140, 700),
        (419.0, 421.5, 750, 960, 250, 800),
        (440.0, 540.0, 200, 950, 50, 1850),
        (563.5, 567.5, 720, 920, 1180, 1750),
        (593.5, 598.5, 750, 980, 850, 1600),
        (618.5, 622.5, 740, 950, 1180, 1750)
    ]

    cap = cv2.VideoCapture(input_video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    with open(log_file, "a", encoding="utf-8") as log:
        log.write(f"Source: {width}x{height} @ {fps:.4f} fps, Total frames: {total_frames}\n")

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{width}x{height}",
        "-pix_fmt", "bgr24",
        "-r", str(fps),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        temp_video
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    start_time = time.time()
    frame_idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        t = frame_idx / fps

        # 1. Opening and Closing slates -> clean black
        if t < 5.0 or t > 672.6:
            frame.fill(0)
            proc.stdin.write(frame.tobytes())
            frame_idx += 1
            continue

        # 2. Top-left logo (AKPAi ALUMINIUM)
        patch_logo = frame[25:145, 25:385]
        border_r = frame[30:140, 390:405]
        border_b = frame[150:165, 30:380]
        if np.all(np.abs(border_r.astype(float) - 248.0) < 15) and np.all(np.abs(border_b.astype(float) - 248.0) < 15):
            frame[25:145, 25:385] = [248, 248, 248]
        else:
            frame[25:145, 25:385] = cv2.inpaint(patch_logo, logo_mask_crop, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

        # 3. Shot 8 Center Banner (116.8s to 146.0s)
        if 116.8 <= t <= 146.0:
            patch_b = frame[630:880, 500:1360]
            red_b = (patch_b[:, :, 2].astype(float) - np.maximum(patch_b[:, :, 0], patch_b[:, :, 1])) > 30
            if np.any(red_b):
                red_b = cv2.dilate(red_b.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
                frame[630:880, 500:1360] = cv2.inpaint(patch_b, red_b, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
            
            patch_bw = frame[640:870, 500:960]
            is_grey = (patch_bw[:, :, 0] > 140) & (patch_bw[:, :, 1] > 140) & (patch_bw[:, :, 2] > 140) & \
                      (np.abs(patch_bw[:, :, 0].astype(float) - patch_bw[:, :, 1]) < 15)
            patch_bw[is_grey] = [248, 248, 248]
            frame[640:870, 500:960] = patch_bw

        # 4. Technical Callouts
        for t0, t1, ymin, ymax, xmin, xmax in CALLOUTS:
            if t0 <= t <= t1:
                patch = frame[ymin:ymax, xmin:xmax]
                dark = (patch[:, :, 0] < 90) & (patch[:, :, 1] < 90) & (patch[:, :, 2] < 90)
                cyan = (patch[:, :, 0] > 120) & (patch[:, :, 1] > 140) & (patch[:, :, 2] < 140) & (patch[:, :, 0].astype(int) - patch[:, :, 2].astype(int) > 30)
                yellow = (patch[:, :, 2] > 150) & (patch[:, :, 1] > 150) & (patch[:, :, 0] < 100)
                mask = (dark | cyan | yellow).astype(np.uint8) * 255
                if np.sum(mask) > 10:
                    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
                    frame[ymin:ymax, xmin:xmax] = cv2.inpaint(patch, mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
                break

        # 5. Credits "DIRECTED BY AKPA iran"
        if 550.0 <= t <= 658.0:
            patch_dir = frame[380:620, 680:1280]
            white_txt = (patch_dir[:, :, 0] > 200) & (patch_dir[:, :, 1] > 200) & (patch_dir[:, :, 2] > 200)
            if np.sum(white_txt) > 20:
                m_dir = cv2.dilate(white_txt.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
                frame[380:620, 680:1280] = cv2.inpaint(patch_dir, m_dir, inpaintRadius=4, flags=cv2.INPAINT_TELEA)

        # 6. Red text on glass
        if (270.0 <= t <= 290.0) or (405.0 <= t <= 475.0) or (515.0 <= t <= 545.0) or (625.0 <= t <= 665.0):
            red_on_glass = (frame[:, :, 2].astype(float) - frame[:, :, 1].astype(float) > 40) & \
                           (frame[:, :, 2].astype(float) - frame[:, :, 0].astype(float) > 40) & \
                           (frame[:, :, 2] > 100)
            red_on_glass[0:180, 0:420] = False
            if np.sum(red_on_glass) > 15:
                m_glass = cv2.dilate(red_on_glass.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
                frame = cv2.inpaint(frame, m_glass, inpaintRadius=3, flags=cv2.INPAINT_TELEA)

        # 7. Contact info in Shot 27
        if 660.0 <= t <= 672.6:
            frame[190:350, 70:460] = [248, 248, 248]

        # Write frame to ffmpeg pipe
        proc.stdin.write(frame.tobytes())
        frame_idx += 1

        if frame_idx % 500 == 0:
            elapsed = time.time() - start_time
            cur_fps = frame_idx / elapsed
            remaining_s = (total_frames - frame_idx) / cur_fps if cur_fps > 0 else 0
            with open(log_file, "a", encoding="utf-8") as log:
                log.write(f"Frame {frame_idx}/{total_frames} ({frame_idx/total_frames*100:.1f}%) | {cur_fps:.1f} fps | Elapsed: {elapsed:.1f}s | ETA: {remaining_s:.1f}s\n")

    proc.stdin.close()
    proc.wait()
    cap.release()

    total_time = time.time() - start_time
    with open(log_file, "a", encoding="utf-8") as log:
        log.write(f"Video frame rendering completed in {total_time:.1f}s ({total_frames/total_time:.1f} fps)!\n")
        log.write("Now muxing lossless audio track...\n")

    # Mux clean video with original lossless audio
    mux_cmd = [
        "ffmpeg", "-y",
        "-i", temp_video,
        "-i", audio_file,
        "-c:v", "copy",
        "-c:a", "copy",
        "-movflags", "+faststart",
        final_output
    ]
    res = subprocess.run(mux_cmd, capture_output=True, text=True)
    with open(log_file, "a", encoding="utf-8") as log:
        log.write(f"Audio mux exit code: {res.returncode}\n")
        if res.returncode == 0 and os.path.exists(final_output):
            final_size = os.path.getsize(final_output)
            log.write(f"SUCCESS! Master Video saved to: {final_output} ({final_size / (1024*1024):.2f} MB)\n")
        else:
            log.write(f"Audio mux error: {res.stderr}\n")

if __name__ == "__main__":
    main()

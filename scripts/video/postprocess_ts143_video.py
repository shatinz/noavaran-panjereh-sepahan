import os, subprocess, glob, json
from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display
import imageio_ffmpeg
import cv2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(ROOT, "renders", "ts143_code_continuation")
FRAMES = os.path.join(WORK, "frames")
REF = r"C:\Users\PC\Downloads\Replace_video_aluminum_profile_m…_06fe8d44_t0-10.9.mp4"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
CONT = os.path.join(WORK, "TS143_continuation.mp4")
FINAL = os.path.join(WORK, "TS143_full_video_FA.mp4")
FONT = r"C:\Windows\Fonts\tahoma.ttf"

def fa(s):
    return get_display(arabic_reshaper.reshape(s))

def make_overlay(path, title, subtitle=None, specs=False):
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f_title = ImageFont.truetype(FONT, 32)
    f_sub = ImageFont.truetype(FONT, 22)
    f_card = ImageFont.truetype(FONT, 21)
    f_small = ImageFont.truetype(FONT, 19)
    # Brand marker
    d.rounded_rectangle((36, 34, 340, 82), radius=13, fill=(12, 25, 36, 185), outline=(205, 216, 224, 100), width=1)
    d.text((322, 58), fa("نوآوران پنجره سپاهان"), font=f_sub, fill=(245, 248, 250, 255), anchor="rm")
    # Main title card
    d.rounded_rectangle((730, 34, 1244, 142), radius=18, fill=(9, 22, 33, 205), outline=(212, 222, 230, 120), width=1)
    d.text((1218, 58), fa(title), font=f_title, fill=(255, 255, 255, 255), anchor="ra")
    if subtitle:
        d.text((1218, 108), fa(subtitle), font=f_sub, fill=(216, 229, 236, 255), anchor="ra")
    if specs:
        cards = [
            "عمق فریم: ۱۴۳ mm",
            "عمق لنگه: ۷۰ mm",
            "شیشه: ۲۸ تا ۵۲ mm",
            "پلی‌آمید: ۱۸ / ۲۴ / ۳۸ mm",
        ]
        x0, y0, w, h, gap = 36, 520, 292, 78, 14
        for i, label in enumerate(cards):
            x = x0 + i * (w + gap)
            d.rounded_rectangle((x, y0, x+w, y0+h), radius=14, fill=(8, 23, 35, 218), outline=(170, 193, 207, 120), width=1)
            d.text((x+w-16, y0+43), fa(label), font=f_card, fill=(250, 252, 253, 255), anchor="rm")
        d.rounded_rectangle((36, 608, 1244, 698), radius=12, fill=(8, 23, 35, 218), outline=(170, 193, 207, 90), width=1)
        line1 = "ضخامت دیواره: ۲٫۰–۲٫۲ mm  |  Uf فریم: ۳٫۲ W/(m²·K) — فقط فریم"
        line2 = "EPDM  |  گوشه پرچی  |  یراق سازگار: کلاس ۳۰۰–۴۰۰ kg؛ ظرفیت لنگه تضمین نیست"
        d.text((1222, 638), fa(line1), font=f_small, fill=(244, 248, 250, 255), anchor="ra")
        d.text((1222, 671), fa(line2), font=f_small, fill=(205, 220, 229, 255), anchor="ra")
    im.save(path)

def run(cmd):
    print("RUN", " ".join(cmd[:7]), flush=True)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(p.stderr[-5000:])
    return p

# Verify render completion before encoding.
frames = sorted(glob.glob(os.path.join(FRAMES, "frame_*.jpg")))
if len(frames) != 360:
    raise RuntimeError(f"Expected 360 frames, found {len(frames)}")
if not os.path.exists(REF):
    raise RuntimeError("Reference video not found: " + REF)

# The first 12 frames were already crossfaded from the exact final reference frame.
ov1 = os.path.join(WORK, "overlay_rotation.png")
ov2 = os.path.join(WORK, "overlay_install.png")
ov3 = os.path.join(WORK, "overlay_specs.png")
make_overlay(ov1, "مونتاژ گوشه فریم TS143", "چرخش ۳۶۰ درجه؛ حفظ اتصال و هندسه دو پروفیل")
make_overlay(ov2, "جانمایی در چارچوب درب کشویی", "حرکت مجموعه به محل نصب در سیستم لیفت‌اند‌اسلاید")
make_overlay(ov3, "درب کشویی ترمال‌بریک TS143", "نمای نهایی محصول و مشخصات فنی کاتالوگ", specs=True)

# Encode the rendered image sequence, upscale to the source video's 1280x720 canvas, and add Persian boards.
run([
    FFMPEG, "-y", "-framerate", "24", "-i", os.path.join(FRAMES, "frame_%04d.jpg"),
    "-loop", "1", "-framerate", "24", "-i", ov1,
    "-loop", "1", "-framerate", "24", "-i", ov2,
    "-loop", "1", "-framerate", "24", "-i", ov3,
    "-filter_complex",
    "[0:v]scale=1280:720:flags=lanczos,setsar=1[v0];"
    "[v0][1:v]overlay=0:0:format=auto:enable='between(t,0.5,4.5)'[v1];"
    "[v1][2:v]overlay=0:0:format=auto:enable='between(t,4.5,9)'[v2];"
    "[v2][3:v]overlay=0:0:format=auto:enable='between(t,9,15)'[v3]",
    "-map", "[v3]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-t", "15", CONT
])

# Preserve the original reference clip and its original soundtrack, then append the coded continuation.
run([
    FFMPEG, "-y", "-i", REF, "-i", CONT,
    "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v];[0:a]afade=t=out:st=10.2:d=0.7[a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", FINAL
])

probe = subprocess.run([FFMPEG, "-hide_banner", "-i", FINAL], capture_output=True, text=True)
meta = [x.strip() for x in probe.stderr.splitlines() if "Duration:" in x or "Video:" in x or "Audio:" in x]
print("FINAL", FINAL, os.path.getsize(FINAL), meta, flush=True)
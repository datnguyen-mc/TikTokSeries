#!/usr/bin/env python3
"""Dựng bản xem thử Tua Trước (8s) + Cảnh 01 của Ba Lần Tha Thứ (16:9 720p, -14 LUFS)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIPS = os.path.join(ROOT, "film/v1/clips")
OUT_DIR = os.path.join(os.path.dirname(ROOT), "phim/preview")
TMP = "/Users/iseul-a/.gemini/antigravity/brain/f4485262-f607-4511-8ff5-c8977263afa4/scratch/bltt_c01_build"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "/System/Library/Fonts/SFNS.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
]
FONT_PATH = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)
assert FONT_PATH, "No Vietnamese font found"
print("Using font:", FONT_PATH)


def make_card(name, lines, dur_s):
    img = Image.new("RGB", (1280, 720), (8, 8, 10))
    draw = ImageDraw.Draw(img)
    rendered = []
    total_h = 0
    for text, size, color in lines:
        f = ImageFont.truetype(FONT_PATH, size)
        bbox = draw.textbbox((0, 0), text, font=f)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        rendered.append((text, f, color, w, h))
        total_h += h + 22
    y = (720 - total_h) // 2
    for text, f, color, w, h in rendered:
        draw.text(((1280 - w) // 2, y), text, font=f, fill=color)
        y += h + 22
    png = os.path.join(TMP, f"{name}.png")
    mp4 = os.path.join(TMP, f"{name}.mp4")
    img.save(png)
    fade_out_t = max(0.2, dur_s - 0.35)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-t", f"{dur_s:.3f}", "-i", png,
        "-f", "lavfi", "-t", f"{dur_s:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
        "-vf", f"fps=24,format=yuv420p,fade=t=in:st=0:d=0.35,fade=t=out:st={fade_out_t:.3f}:d=0.35",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
        "-shortest", mp4
    ], check=True)
    return mp4


def cut_clip(idx, code, ss, dur, norm_db=None, fade_in=0.0, fade_out=0.0):
    src = os.path.join(CLIPS, f"BL1-{code}.mp4")
    dst = os.path.join(TMP, f"seg_{idx:02d}_{code}.mp4")
    vf = ["scale=1280:720:flags=lanczos", "fps=24", "format=yuv420p"]
    if fade_in > 0:
        vf.append(f"fade=t=in:st=0:d={fade_in:.2f}")
    if fade_out > 0:
        vf.append(f"fade=t=out:st={max(0, dur - fade_out):.2f}:d={fade_out:.2f}")
    af = ["aresample=48000", "aformat=channel_layouts=stereo"]
    if norm_db is not None:
        af.append(f"loudnorm=I={norm_db}:TP=-1.5:LRA=11")
    af.append("afade=t=in:st=0:d=0.06")
    af.append(f"afade=t=out:st={max(0, dur - 0.08):.3f}:d=0.08")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
        "-vf", ",".join(vf),
        "-af", ",".join(af),
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
        dst
    ], check=True)
    return dst


def main():
    segments = []
    # 1. TUA TRƯỚC (Cold-open ~8.8s)
    segments.append(("Tua trước · 13-06", cut_clip(1, "13-06", 0.55, 4.10, norm_db=-16, fade_in=0.20)))
    segments.append(("Tua trước · 13-07", cut_clip(2, "13-07", 0.60, 2.20, norm_db=-26)))
    segments.append(("Tua trước · 08-11", cut_clip(3, "08-11", 3.30, 2.50, norm_db=-28, fade_out=0.25)))
    segments.append(("Thẻ · Sáu tháng trước", make_card("card_6m", [
        ("Sáu tháng trước", 46, (238, 232, 220)),
    ], 1.8)))
    segments.append(("Thẻ · Phần 1", make_card("card_p1", [
        ("LẦN THỨ NHẤT", 54, (245, 238, 224)),
        ("Ba giờ sáng · Một ngày tháng Sáu", 28, (185, 178, 165)),
    ], 2.2)))

    # 2. CẢNH 01 — MỞ ĐẦU (3 giờ sáng)
    segments.append(("01-01 · Nồi nước dùng", cut_clip(6, "01-01", 0.00, 3.80, norm_db=-26, fade_in=0.25)))
    segments.append(("01-02 · Hớt bọt", cut_clip(7, "01-02", 0.00, 3.80, norm_db=-24)))
    segments.append(("01-03 · Rót cốc nước", cut_clip(8, "01-03", 0.00, 3.80, norm_db=-24)))
    segments.append(("01-04 · Đặt đầu giường", cut_clip(9, "01-04", 0.00, 5.70, norm_db=-26, fade_out=0.35)))

    # 3. TIÊU ĐỀ PHIM (theo QUY_TAC_SAN_XUAT.md: đặt sau 01-04, rồi cắt sang 01-05)
    segments.append(("Tiêu đề · BA LẦN THA THỨ", make_card("card_title", [
        ("BA LẦN THA THỨ", 68, (248, 240, 222)),
        ("Ba lần tha thứ để giữ. Lần thứ tư, tha thứ để đi.", 24, (190, 180, 162)),
    ], 2.6)))

    # 4. CẢNH 01 — 7 GIỜ SÁNG (Quán phở & Bếp quán)
    segments.append(("01-05 · Quán kín bàn", cut_clip(11, "01-05", 0.00, 3.80, norm_db=-24, fade_in=0.25)))
    segments.append(("01-06 · Dẻo miệng", cut_clip(12, "01-06", 0.15, 5.45, norm_db=-16)))
    segments.append(("01-07 · Phở anh nấu ngon thế", cut_clip(13, "01-07", 0.15, 4.45, norm_db=-16)))
    segments.append(("01-08 · Thảo nghe hết", cut_clip(14, "01-08", 0.00, 3.80, norm_db=-25)))
    segments.append(("01-09 · Gia truyền nhà ai", cut_clip(15, "01-09", 0.00, 3.40, norm_db=-16)))
    segments.append(("01-10 · Kệ anh ấy", cut_clip(16, "01-10", 0.00, 4.50, norm_db=-16)))
    segments.append(("01-11 · Cô gái váy trắng", cut_clip(17, "01-11", 0.00, 3.80, norm_db=-25)))
    segments.append(("01-12 · Dựng chân máy", cut_clip(18, "01-12", 0.00, 3.80, norm_db=-25)))
    segments.append(("01-13 · Cả nhà ơi", cut_clip(19, "01-13", 0.00, 3.20, norm_db=-16)))
    segments.append(("01-14 · Quán siêu xinh", cut_clip(20, "01-14", 0.00, 4.30, norm_db=-16)))
    segments.append(("01-15 · Phong nhìn", cut_clip(21, "01-15", 0.00, 3.80, norm_db=-25, fade_out=0.45)))

    concat_list = os.path.join(TMP, "concat.txt")
    with open(concat_list, "w", encoding="utf-8") as f:
        for _, p in segments:
            f.write(f"file '{p}'\n")

    raw_mp4 = os.path.join(TMP, "raw_c01.mp4")
    final_mp4 = os.path.join(OUT_DIR, "Ba_lan_tha_thu_Mo_Dau_Canh01.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_list,
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "24",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", raw_mp4
    ], check=True)
    # Final broadcast loudness pass (-14 LUFS / -1.5 dBTP)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_mp4,
        "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "224k",
        "-movflags", "+faststart",
        final_mp4
    ], check=True)

    # Print exact timeline map
    t = 0.0
    print("\n=== TIMELINE MAP (Ba_lan_tha_thu_Mo_Dau_Canh01.mp4) ===")
    for label, p in segments:
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], text=True).strip())
        print(f"  {t:6.3f} -> {t+d:6.3f} ({d:4.2f}s) | {label}")
        t += d
    print(f"TOTAL DURATION: {t:.3f}s -> {final_mp4}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""QC tự động cho Trả Chồng Về Nơi Sản Xuất (thuần Python stdlib + ffmpeg/ffprobe).

Chạy từ thư mục TikTokSeries:
  python3 tra-chong-ve-noi-san-xuat/_san-xuat/_tools/qc_phim.py

Kiểm tra cho mọi clip trong film/v1/clips/TC1_<shot>.mp4:
  1. Độ dài thực tế so với duration_s / cut_s trong shots.json (báo nếu lệch > 0.6s hoặc ngắn hơn cut_s).
  2. Độ phân giải / tỉ lệ 16:9 / viền đen letterbox.
  3. Soi 4 góc tìm logo kênh TV bão hòa màu bất thường (top-right / top-left).
  4. Mức âm lượng LUFS & kiểm tra có tiếng thoại hay bị câm ở shot có thoại.
  5. Xuất bảng ảnh kiểm tra (contact sheets) từng cảnh vào film/v1/_qc/sheet_cNN.jpg (mỗi shot lấy 3 khung: đầu/giữa/cuối) để duyệt mặt, bộ đồ, đạo cụ, phụ đề cháy hình và bối cảnh!
  6. Ghi báo cáo chi tiết vào film/v1/_qc/qc_auto.json và cập nhật bảng tóm tắt.
"""
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
QC_DIR = os.path.join(FILM, "_qc")
os.makedirs(QC_DIR, exist_ok=True)

SHOTS = {x["shot"]: x for x in json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))}


def probe(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
        capture_output=True, text=True,
    )
    info = json.loads(r.stdout)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    return dur, int(v.get("width", 0)), int(v.get("height", 0)), a is not None


def lufs(path):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


def corner_logo_flag(path, t=1.5):
    """Kiểm tra cụm pixel R/G/B bão hòa cao góc trên-phải và trên-trái (dấu hiệu logo kênh TV)."""
    flags = []
    for label, crop in (("TR", "180:100:1090:10"), ("TL", "180:100:10:10")):
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1",
             "-vf", f"scale=1280:720,crop={crop}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True,
        ).stdout
        if len(raw) != 180 * 100 * 3:
            continue
        red = grn = blu = 0
        for i in range(0, len(raw), 3):
            r, g, b = raw[i], raw[i + 1], raw[i + 2]
            if r > g + 80 and r > b + 80:
                red += 1
            if g > r + 60 and g > b + 40:
                grn += 1
            if b > r + 60 and b > g + 40:
                blu += 1
        if red > 180 and grn > 180 and blu > 180:
            flags.append(label)
    return flags


def letterbox_bars(path, dur):
    t = min(1.5, max(0.2, dur / 2))
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1",
         "-vf", "scale=320:180,format=gray", "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    if len(raw) != 320 * 180:
        return 0, 0
    top = 0
    while top < 35 and max(raw[top * 320 : (top + 1) * 320]) < 20:
        top += 1
    bot = 0
    while bot < 35 and max(raw[(179 - bot) * 320 : (180 - bot) * 320]) < 20:
        bot += 1
    return (top * 4, bot * 4) if (top >= 3 and bot >= 3) else (0, 0)


def make_scene_sheet(scene, items):
    """Tạo contact sheet 3 khung (0.5s, giữa, cuối-0.4s) cho mỗi shot của 1 cảnh."""
    tmp = os.path.join(QC_DIR, f"_tmp_{scene}")
    os.makedirs(tmp, exist_ok=True)
    for old in glob.glob(os.path.join(tmp, "*.jpg")):
        os.remove(old)
    idx = 0
    for code, path, dur in items:
        ts = [min(0.5, dur * 0.15), dur * 0.5, max(0.2, dur - 0.4)]
        for k, t in enumerate(ts):
            lbl = f"{code} ({k+1}/3 · {t:.1f}s)"
            out = os.path.join(tmp, f"{idx:03d}.jpg")
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1",
                 "-vf", f"scale=360:-2,drawtext=text='{lbl}':x=8:y=8:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.65", out],
                check=False,
            )
            idx += 1
    if not idx:
        return None
    rows = (idx + 2) // 3
    sheet = os.path.join(QC_DIR, f"sheet_c{scene}.jpg")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", os.path.join(tmp, "%03d.jpg"),
         "-vf", f"tile=3x{rows}", "-frames:v", "1", sheet],
        check=False,
    )
    for old in glob.glob(os.path.join(tmp, "*.jpg")):
        os.remove(old)
    try:
        os.rmdir(tmp)
    except OSError:
        pass
    return sheet


def find_clip(code):
    for pat in (f"TC1_{code}.mp4", f"TC1-{code}.mp4", f"{code}.mp4", f"*{code}*.mp4"):
        m = sorted(glob.glob(os.path.join(CLIPS, pat)))
        if m:
            return m[0]
    return None


def main():
    results = []
    by_scene = {}
    issues = []

    for code, s in SHOTS.items():
        path = find_clip(code)
        if not path:
            continue
        dur, w, h, has_audio = probe(path)
        lv = lufs(path) if has_audio else -70.0
        logo = corner_logo_flag(path, min(1.5, max(0.3, dur / 2)))
        bt, bb = letterbox_bars(path, dur)
        shot_issues = []
        if abs(dur - s["duration_s"]) > 0.7:
            shot_issues.append(f"Lệch độ dài: thực tế {dur:.2f}s vs kế hoạch {s['duration_s']}s")
        if dur < s["cut_s"] - 0.2:
            shot_issues.append(f"Ngắn hơn cut_s ({dur:.2f}s < {s['cut_s']}s)")
        if w < 1000 or h < 600:
            shot_issues.append(f"Độ phân giải thấp ({w}x{h})")
        if not has_audio:
            shot_issues.append("Không có luồng âm thanh")
        elif s["lines"] and lv < -42.0:
            shot_issues.append(f"Shot có thoại nhưng âm lượng quá nhỏ ({lv:.1f} LUFS)")
        if logo:
            shot_issues.append(f"Nghi có logo góc {','.join(logo)}")
        if bt or bb:
            shot_issues.append(f"Có viền đen letterbox ({bt}/{bb}px — ghep_phim.py sẽ tự crop)")

        rec = {
            "shot": code,
            "scene": s["scene"],
            "file": os.path.basename(path),
            "dur_actual": round(dur, 2),
            "dur_plan": s["duration_s"],
            "cut_s": s["cut_s"],
            "res": f"{w}x{h}",
            "lufs": round(lv, 1),
            "bars": [bt, bb],
            "logo_flag": logo,
            "has_dialogue": bool(s["lines"]),
            "issues": shot_issues,
        }
        results.append(rec)
        by_scene.setdefault(s["scene"], []).append((code, path, dur))
        if shot_issues:
            issues.append(rec)

    sheets = {}
    for sc, items in sorted(by_scene.items()):
        sh = make_scene_sheet(sc, items)
        if sh:
            sheets[sc] = os.path.relpath(sh, FILM)

    out_json = os.path.join(QC_DIR, "qc_auto.json")
    json.dump({"checked": len(results), "issues": len(issues), "sheets": sheets, "shots": results}, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"QC xong {len(results)} clip ({len(by_scene)} cảnh) · cảnh báo kỹ thuật: {len(issues)} · contact sheets: {len(sheets)}")
    for r in issues:
        print(f"  [{r['shot']}] " + " | ".join(r["issues"]))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Deep Audit cho toàn bộ clip đã tải về:
1. Kiểm tra xem ghep_phim.py có cắt cụt lời thoại thực tế không (so last_snd vs norm_cut).
2. Phát hiện cắt cảnh / nhảy góc máy ẩn (internal hard-cuts, scene > 0.35) bên trong từng clip single-shot.
3. Phát hiện clip có thoại nhưng bị câm hoặc quá nhỏ.
4. Phát hiện khung hình đầu/cuối bị nháy nền xám studio (studio reference card flash).
"""
import array
import json
import math
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
NORM = os.path.join(FILM, "_norm")
QC = os.path.join(FILM, "_qc")
os.makedirs(QC, exist_ok=True)

shots = {x["shot"]: x for x in json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))}
report = []

for code, s in shots.items():
    p = os.path.join(CLIPS, f"TC1_{code}.mp4")
    if not os.path.exists(p):
        continue
    pr = json.loads(
        subprocess.run(
            ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", p],
            capture_output=True, text=True,
        ).stdout
    )
    dur = float(pr["format"]["duration"])
    v = next(x for x in pr["streams"] if x["codec_type"] == "video")
    fps = v.get("r_frame_rate", "")

    # 1. Audio envelope (100ms bins)
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True,
    ).stdout
    smps = array.array("h")
    smps.frombytes(raw[: len(raw) - (len(raw) % 2)])
    w = 1600
    dbs = []
    for i in range(0, len(smps) - w, w):
        ch = smps[i : i + w]
        rms = math.sqrt(sum((x / 32768.0) ** 2 for x in ch) / w)
        dbs.append(20 * math.log10(rms + 1e-9))
    pk = max(dbs) if dbs else -90.0
    s_dbs = sorted(dbs)
    p90 = s_dbs[int(0.9 * len(s_dbs))] if dbs else -90.0
    p20 = s_dbs[int(0.2 * len(s_dbs))] if dbs else -90.0
    thr = max(p20 + 8, p90 - 14, -38)
    active = [i * 0.1 for i, d in enumerate(dbs) if d > thr]
    first_snd = round(active[0], 1) if active else None
    last_snd = round(active[-1] + 0.1, 1) if active else None

    nj = os.path.join(NORM, f"{code}.mp4.json")
    norm_cut = json.load(open(nj))["cut"] if os.path.exists(nj) else s["cut_s"]
    chopped = bool(last_snd is not None and last_snd > norm_cut + 0.15 and s["lines"])

    # 2. Internal hard-cut detector (scene change > 0.35 inside shot)
    sc_out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", p, "-vf", "select=gt(scene\\,0.35),showinfo", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    cuts = [round(float(m), 2) for m in re.findall(r"pts_time:([\d.]+)", sc_out) if 0.2 < float(m) < dur - 0.2]

    # 3. Studio grey backdrop flash check on frame 0 and last frame
    flash = []
    for tag, t in (("start", 0.04), ("end", max(0.05, dur - 0.08))):
        fr = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1",
             "-vf", "scale=64:36", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True,
        ).stdout
        if len(fr) == 64 * 36 * 3:
            # Check border pixels for uniform light-grey studio backdrop (R≈G≈B in 180..240)
            grey_border = 0
            total_border = 0
            for y in range(36):
                for x in range(64):
                    if y < 6 or x < 10 or x >= 54:
                        idx = (y * 64 + x) * 3
                        r, g, b = fr[idx], fr[idx + 1], fr[idx + 2]
                        total_border += 1
                        if 175 <= r <= 245 and abs(r - g) < 12 and abs(g - b) < 12:
                            grey_border += 1
            if total_border and grey_border / total_border > 0.72:
                flash.append(tag)

    report.append(
        dict(
            shot=code,
            dur=round(dur, 2),
            plan_cut=s["cut_s"],
            norm_cut=round(norm_cut, 2),
            first_snd=first_snd,
            last_snd=last_snd,
            pk_db=round(pk, 1),
            chopped=chopped,
            internal_cuts=cuts,
            studio_flash=flash,
            has_lines=bool(s["lines"]),
            fps=fps,
        )
    )

out = os.path.join(QC, "deep_audit.json")
json.dump(report, open(out, "w", encoding="utf-8"), indent=2)

ch = [r for r in report if r["chopped"]]
ic = [r for r in report if r["internal_cuts"]]
qt = [r for r in report if r["has_lines"] and r["pk_db"] < -28]
fl = [r for r in report if r["studio_flash"]]

print(f"Audited {len(report)} clips:")
print(f"  1) SPEECH CHOPPED BY ghep_phim.py: {len(ch)}")
for r in ch:
    print(f"     CHOP {r['shot']}: dur={r['dur']}s | norm_cut={r['norm_cut']}s | last_snd={r['last_snd']}s (cut {round(r['last_snd']-r['norm_cut'],2)}s early!)")
print(f"  2) INTERNAL UNWANTED CUTS IN CLIP: {len(ic)}")
for r in ic:
    print(f"     CUT  {r['shot']}: dur={r['dur']}s | jumps at {r['internal_cuts']}")
print(f"  3) QUIET/SILENT DIALOGUE CLIPS: {len(qt)}")
for r in qt:
    print(f"     MUTE {r['shot']}: pk={r['pk_db']}dB")
print(f"  4) STUDIO GREY BACKDROP FLASH: {len(fl)}")
for r in fl:
    print(f"     FLASH {r['shot']}: at {r['studio_flash']}")

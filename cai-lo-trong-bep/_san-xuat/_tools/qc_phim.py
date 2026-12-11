#!/usr/bin/env python3
"""Cái Lò Trong Bếp — giải nén ZIP tải từ Flow, gom clip và chạy QC kỹ thuật + tạo bảng khung hình.

Chạy từ thư mục TikTokSeries:
    python3 cai-lo-trong-bep/_san-xuat/_tools/qc_phim.py [đường_dẫn_file_zip_hoặc_thư_mục]
"""
import concurrent.futures
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILM = os.path.join(ROOT, "film", "v1")
SHOTS_JSON = os.path.join(FILM, "shots.json")
CLIPS_DIR = os.path.join(FILM, "clips")
RAW_DIR = os.path.join(FILM, "_raw_zip")
REV_DIR = os.path.join(FILM, "review")
SHEETS_DIR = os.path.join(REV_DIR, "sheets")
BOARDS_DIR = os.path.join(REV_DIR, "boards")


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_shot_name(filename):
    """Nhận diện mã shot từ tên file mp4 tải về từ Flow."""
    base = os.path.splitext(os.path.basename(filename))[0]
    m = re.search(r"(?:CL[\s_-]*)?(\d{2}-(?:\d{2}|A\d+))(?:\s*[-_ ]*\s*(v\d+))?", base, re.IGNORECASE)
    if m:
        code = m.group(1).upper()
        ver = (m.group(2) or "v1").lower()
        return code, ver
    return None, None


def unpack_if_needed(src):
    if not src:
        candidates = [
            os.path.join(FILM, "Cái Lò Trong Bếp.zip"),
            os.path.join(FILM, "Cai Lo Trong Bep.zip"),
        ]
        for f in os.listdir(FILM):
            if f.lower().endswith(".zip"):
                candidates.insert(0, os.path.join(FILM, f))
        for c in candidates:
            if os.path.exists(c):
                src = c
                break
    if src and os.path.isfile(src) and src.lower().endswith(".zip"):
        print(f"Đang giải nén {src} -> {RAW_DIR}")
        os.makedirs(RAW_DIR, exist_ok=True)
        with zipfile.ZipFile(src, "r") as zf:
            zf.extractall(RAW_DIR)
        return RAW_DIR
    if src and os.path.isdir(src):
        return src
    if os.path.isdir(CLIPS_DIR) and any(f.endswith(".mp4") for f in os.listdir(CLIPS_DIR)):
        return CLIPS_DIR
    if os.path.isdir(RAW_DIR):
        return RAW_DIR
    return None


def collect_mp4s(source_dir):
    mp4s = []
    for root, _, files in os.walk(source_dir):
        if "_bo" in root or "_cu" in root:
            continue
        for f in sorted(files):
            if f.lower().endswith(".mp4") and not f.startswith("._"):
                mp4s.append(os.path.join(root, f))
    return mp4s


def probe_clip(path):
    res = run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", path
    ])
    if res.returncode != 0:
        return {"error": res.stderr.strip()}
    info = json.loads(res.stdout)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    v_dur = float(v.get("duration", dur)) if v else 0.0
    a_dur = float(a.get("duration", 0)) if a else 0.0
    return {
        "duration": round(dur, 3),
        "v_duration": round(v_dur, 3),
        "a_duration": round(a_dur, 3),
        "width": int(v.get("width", 0)) if v else 0,
        "height": int(v.get("height", 0)) if v else 0,
        "has_audio": a is not None,
    }


def analyze_video_audio(path, sheet_path):
    meta = probe_clip(path)
    if "error" in meta:
        return meta
    dur = meta["v_duration"] or meta["duration"]

    # 1. Scene cuts + blackdetect + freezedetect + ebur128 in one ffmpeg pass
    vf = "select='gt(scene,0.35)',showinfo"
    r_sc = run(["ffmpeg", "-v", "info", "-i", path, "-vf", vf, "-an", "-f", "null", "-"])
    cuts = []
    for line in r_sc.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            t = float(m.group(1))
            if 0.35 < t < max(0.5, dur - 0.35):
                cuts.append(round(t, 2))

    # 2. Black bars check (cropdetect)
    r_cd = run(["ffmpeg", "-v", "info", "-i", path, "-vf", "cropdetect=24:2:0", "-an", "-f", "null", "-"])
    crops = re.findall(r"crop=(\d+:\d+:\d+:\d+)", r_cd.stderr)
    crop_mode = max(set(crops), key=crops.count) if crops else ""
    letterbox = False
    if crop_mode and meta["height"]:
        cw, ch, cx, cy = map(int, crop_mode.split(":"))
        if ch < meta["height"] - 12 or cw < meta["width"] - 12:
            letterbox = True

    # 3. Audio loudness (ebur128) + speech/active segments via silencedetect
    lufs = None
    peak = None
    speech_segs = []
    if meta["has_audio"]:
        r_au = run([
            "ffmpeg", "-v", "info", "-i", path,
            "-af", "ebur128=peak=true,silencedetect=noise=-32dB:d=0.25",
            "-vn", "-f", "null", "-"
        ])
        m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", r_au.stderr)
        m_p = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", r_au.stderr)
        if m_i:
            lufs = float(m_i[-1])
        if m_p:
            peak = float(m_p[-1])
        # Compute non-silent intervals
        sil_starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", r_au.stderr)]
        sil_ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", r_au.stderr)]
        silences = []
        for idx, st in enumerate(sil_starts):
            en = sil_ends[idx] if idx < len(sil_ends) else dur
            silences.append((st, en))
        cur = 0.0
        for st, en in silences:
            if st - cur >= 0.15:
                speech_segs.append([round(cur, 2), round(st, 2)])
            cur = max(cur, en)
        if dur - cur >= 0.15:
            speech_segs.append([round(cur, 2), round(dur, 2)])

    # 4. 5-frame horizontal contact sheet
    os.makedirs(os.path.dirname(sheet_path), exist_ok=True)
    fps_val = 5.0 / max(dur, 0.5)
    run([
        "ffmpeg", "-y", "-v", "error", "-i", path,
        "-vf", f"fps={fps_val:.4f},scale=320:-2,tile=5x1",
        "-frames:v", "1", "-q:v", "4", sheet_path
    ])

    meta.update({
        "cuts": cuts,
        "crop": crop_mode,
        "letterbox": letterbox,
        "lufs": lufs,
        "peak_dbfs": peak,
        "active_audio_segs": speech_segs,
        "sheet": os.path.relpath(sheet_path, ROOT),
    })
    return meta


def make_scene_boards(qc_records):
    """Ghép các contact sheet thành ảnh lớn (tối đa 12 clip / bảng) để duyệt mắt nhanh."""
    os.makedirs(BOARDS_DIR, exist_ok=True)
    by_scene = defaultdict(list)
    for rec in qc_records:
        sc = rec["shot"][:2] if rec["shot"] else "XX"
        by_scene[sc].append(rec)

    board_paths = []
    for sc, items in sorted(by_scene.items()):
        items.sort(key=lambda x: (x["shot"] or "ZZ", x["version"] or "", x["filename"]))
        per_board = 12
        for b_idx in range(0, len(items), per_board):
            chunk = items[b_idx:b_idx + per_board]
            out_img = os.path.join(BOARDS_DIR, f"canh_{sc}_p{b_idx // per_board + 1}.jpg")
            inputs = []
            filters = []
            valid = 0
            for i, it in enumerate(chunk):
                sp = os.path.join(ROOT, it["sheet"]) if it.get("sheet") else ""
                if not sp or not os.path.exists(sp):
                    continue
                inputs += ["-i", sp]
                label = f"{it['shot'] or it['filename']} ({it['version'] or '?'}) {it.get('v_duration', 0):.1f}s"
                if it.get("cuts"):
                    label += " CUT!"
                if it.get("letterbox"):
                    label += " BAR!"
                label_esc = label.replace(":", r"\:").replace("'", "")
                filters.append(
                    f"[{valid}:v]pad=1600:210:0:30:color=0x181818,"
                    f"drawtext=text='{label_esc}':x=10:y=6:fontsize=18:fontcolor=white[v{valid}]"
                )
                valid += 1
            if not valid:
                continue
            stack_in = "".join(f"[v{i}]" for i in range(valid))
            fc = ";".join(filters) + (f";{stack_in}vstack=inputs={valid}[out]" if valid > 1 else ";[v0]copy[out]")
            run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "[out]", "-q:v", "4", out_img])
            board_paths.append(out_img)
    return board_paths


def main():
    src_arg = sys.argv[1] if len(sys.argv) > 1 else None
    source_dir = unpack_if_needed(src_arg)
    if not source_dir:
        print("CHƯA TÌM THẤY file ZIP hoặc thư mục clip. Hãy đặt file ZIP vào cai-lo-trong-bep/_san-xuat/film/v1/ rồi chạy lại.")
        sys.exit(1)

    shots = json.load(open(SHOTS_JSON, encoding="utf-8"))
    shot_map = {s["shot"]: s for s in shots}
    mp4s = collect_mp4s(source_dir)
    print(f"Tìm thấy {len(mp4s)} file MP4 trong {source_dir}")

    os.makedirs(CLIPS_DIR, exist_ok=True)
    os.makedirs(SHEETS_DIR, exist_ok=True)

    # Copy normalized names into CLIPS_DIR if source_dir != CLIPS_DIR
    tasks = []
    seen_targets = defaultdict(int)
    for p in mp4s:
        fname = os.path.basename(p)
        code, ver = parse_shot_name(fname)
        if code:
            stem = f"CL_{code}_{ver}"
        else:
            stem = "OTHER_" + re.sub(r"[^A-Za-z0-9_-]+", "_", os.path.splitext(fname)[0])[:48]
        seen_targets[stem] += 1
        if seen_targets[stem] > 1:
            stem = f"{stem}_{seen_targets[stem]}"
        dst = os.path.join(CLIPS_DIR, stem + ".mp4")
        if os.path.abspath(p) != os.path.abspath(dst):
            if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(p):
                shutil.copy2(p, dst)
        sheet = os.path.join(SHEETS_DIR, stem + ".jpg")
        tasks.append((dst, fname, code, ver, sheet))

    records = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        fut_map = {ex.submit(analyze_video_audio, dst, sheet): (dst, fname, code, ver) for dst, fname, code, ver, sheet in tasks}
        done = 0
        for fut in concurrent.futures.as_completed(fut_map):
            dst, fname, code, ver = fut_map[fut]
            res = fut.result()
            exp = shot_map.get(code)
            flags = []
            if exp:
                if abs((res.get("v_duration") or 0) - exp["duration_s"]) > 0.45:
                    flags.append(f"DUR({res.get('v_duration')}s vs {exp['duration_s']}s)")
                if exp["lines"]:
                    exp_end = max(l["end"] for l in exp["lines"])
                    segs = res.get("active_audio_segs") or []
                    if not segs:
                        flags.append("NO_AUDIO_SPEECH")
                    elif exp["cut_s"] and segs[-1][1] > exp["cut_s"] + 0.15:
                        flags.append(f"AUDIO_PAST_CUT({segs[-1][1]}s>{exp['cut_s']}s)")
                else:
                    if res.get("lufs") is not None and res["lufs"] > -24:
                        flags.append(f"LOUD_SILENT_SHOT({res['lufs']:.1f}LUFS)")
            else:
                flags.append("NOT_IN_SHOTS_JSON")
            if res.get("cuts"):
                flags.append(f"SCENE_CUT({res['cuts']})")
            if res.get("letterbox"):
                flags.append(f"LETTERBOX({res.get('crop')})")
            if res.get("peak_dbfs") is not None and res["peak_dbfs"] > -0.5:
                flags.append(f"CLIP_PEAK({res['peak_dbfs']}dB)")
            rec = {
                "shot": code,
                "version": ver,
                "clip": os.path.basename(dst),
                "filename": fname,
                "flags": flags,
                **res,
            }
            records.append(rec)
            done += 1
            if done % 50 == 0 or done == len(tasks):
                print(f"  QC {done}/{len(tasks)}...")

    records.sort(key=lambda x: (x["shot"] or "ZZ", x["version"] or "", x["clip"]))
    boards = make_scene_boards(records)

    present = {r["shot"] for r in records if r["shot"]}
    missing = [s["shot"] for s in shots if s["shot"] not in present]
    flagged = [r for r in records if r["flags"]]

    out_json = os.path.join(REV_DIR, "qc_data.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "total_clips": len(records),
            "planned_shots": len(shots),
            "present_shots": len(present & set(shot_map)),
            "missing_shots": missing,
            "flagged_count": len(flagged),
            "boards": [os.path.relpath(b, ROOT) for b in boards],
            "records": records,
        }, f, ensure_ascii=False, indent=1)

    print(f"\nXONG QC: {len(records)} clip · có {len(present & set(shot_map))}/{len(shots)} shot · thiếu {len(missing)} shot · cảnh báo kỹ thuật {len(flagged)} clip · tạo {len(boards)} bảng duyệt mắt.")
    print("Thiếu:", ", ".join(missing) or "không")
    print("Kết quả JSON:", out_json)


if __name__ == "__main__":
    main()

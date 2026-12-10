#!/usr/bin/env python3
"""QC tự động hàng loạt cho clip V2: tìm file mới nhất trong downloads/, copy sang film/v2/clips/BL2-<step>.mp4,
xuất contact sheet, đo ffprobe + ebur128 và chạy Whisper large-v3-turbo cho các clip có thoại.

Chạy: python3 ba-lan-tha-thu/_san-xuat/_tools/qc_v2.py 02-S01 02-S02 ...
"""
import glob
import json
import os
import shutil
import subprocess
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS_DIR)
CLIPS_DIR = os.path.join(ROOT, "film/v2/clips")
STEPS_JSON = os.path.join(ROOT, "film/v2/steps.json")
DL_DIR = "/Users/iseul-a/.gemini/antigravity/brain/f4485262-f607-4511-8ff5-c8977263afa4/browser_sandbox/downloads"
QC_DIR = "/Users/iseul-a/.gemini/antigravity/brain/f4485262-f607-4511-8ff5-c8977263afa4/scratch/bltt_v2_qc"
WHISPER_PY = "/Users/iseul-a/Documents/Codex/2026-11-13/https-github-com-kaomei-stickman-video/work/whisper-env/bin/python"

os.makedirs(CLIPS_DIR, exist_ok=True)
os.makedirs(QC_DIR, exist_ok=True)


def find_latest_download(step_code):
    pats = [
        os.path.join(DL_DIR, f"BL2-{step_code}*.mp4"),
        os.path.join(DL_DIR, f"*{step_code}*.mp4"),
    ]
    cands = []
    for p in pats:
        cands.extend(glob.glob(p))
    cands = sorted(set(cands), key=os.path.getmtime, reverse=True)
    return cands[0] if cands else None


def main():
    codes = sys.argv[1:]
    if not codes:
        print("Usage: qc_v2.py <step_code> [...]")
        sys.exit(1)

    steps_map = {s["step"]: s for s in json.load(open(STEPS_JSON, encoding="utf-8"))}
    dialogue_clips = []

    for code in codes:
        src = find_latest_download(code)
        dst = os.path.join(CLIPS_DIR, f"BL2-{code}.mp4")
        if src:
            shutil.copy2(src, dst)
        elif not os.path.exists(dst):
            print(f"❌ {code}: KHÔNG TÌM THẤY FILE trong downloads/ hay clips/")
            continue

        dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst], text=True
        ).strip())
        res = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", dst], text=True
        ).strip()
        eb = subprocess.run(["ffmpeg", "-hide_banner", "-i", dst, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        i_lufs = [l.strip() for l in eb.splitlines() if "I:" in l and "LUFS" in l][-1]
        pk = [l.strip() for l in eb.splitlines() if "Peak:" in l and "dBFS" in l][-1]

        tiles, nf = ("3x3", 9) if dur >= 9.5 else ("3x2", 6)
        sheet = os.path.join(QC_DIR, f"BL2-{code}_sheet.jpg")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", dst, "-vf", f"fps={nf / max(dur, 1.0):.4f},scale=426:240,tile={tiles}", "-frames:v", "1", sheet],
            check=True,
        )
        st = steps_map.get(code, {})
        exp_lines = [ln["text"] for ln in st.get("lines", [])]
        print(f"OK {code} | {dur:.2f}s (exp {st.get('duration_s')}s) | {res} | {i_lufs} | {pk} | sheet={sheet}")
        if exp_lines:
            dialogue_clips.append((code, dst, exp_lines))

    if dialogue_clips:
        w_code = """
import sys, json, whisper
items = json.loads(sys.argv[1])
m = whisper.load_model("large-v3-turbo", device="cpu")
for code, path, exp in items:
    r = m.transcribe(path, language="vi", fp16=False, condition_on_previous_text=False)
    print(f"=== WHISPER {code} (expected: {' | '.join(exp)}) ===")
    for seg in r["segments"]:
        print(f"  {seg['start']:5.2f}-{seg['end']:5.2f}s: {seg['text'].strip()}")
"""
        subprocess.run([WHISPER_PY, "-c", w_code, json.dumps(dialogue_clips, ensure_ascii=False)], check=True)


if __name__ == "__main__":
    main()

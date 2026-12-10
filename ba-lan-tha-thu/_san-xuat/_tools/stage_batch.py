#!/usr/bin/env python3
"""Đóng gói danh sách step V2 thành file .txt trong browser_sandbox/references/ để browser subagent đọc nguyên văn 100% không bị cắt ngắn.

Chạy: python3 ba-lan-tha-thu/_san-xuat/_tools/stage_batch.py <batch_name> <step1> <step2> ...
"""
import json
import os
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS_DIR)
STEPS_JSON = os.path.join(ROOT, "film/v2/steps.json")
REF_DIR = "/Users/iseul-a/.gemini/antigravity/brain/f4485262-f607-4511-8ff5-c8977263afa4/browser_sandbox/references"


def main():
    if len(sys.argv) < 3:
        print("Usage: stage_batch.py <name> <step1> [step2 ...]")
        sys.exit(1)
    name = sys.argv[1]
    codes = sys.argv[2:]
    steps = {s["step"]: s for s in json.load(open(STEPS_JSON, encoding="utf-8"))}
    os.makedirs(REF_DIR, exist_ok=True)
    out = []
    tot_s = tot_cr = 0
    for code in codes:
        s = steps[code]
        tot_s += s["duration_s"]
        tot_cr += s["credits_x1"]
        p = open(os.path.join(ROOT, s["prompt_file"]), encoding="utf-8").read().strip()
        ing = list(s["refs"])
        if s["prev_clip_ref"]:
            ing.insert(0, s["prev_clip_ref"])
        out.append(
            f"==================================================\n"
            f"STEP: {code}\n"
            f"TÊN FLOW: BL2-{code} · {s['name']}\n"
            f"THỜI LƯỢNG: {s['duration_s']} giây ({s['credits_x1']} tín dụng)\n"
            f"THÀNH PHẦN ({len(ing)}): {', '.join(ing)}\n"
            f"LƯU KHUNG CUỐI SAU KHI TẠO: {'CÓ -> đặt tên REF-' + code + '-END' if s['needs_save_frame'] else 'KHÔNG CẦN'}\n"
            f"PROMPT NGUYÊN VĂN:\n{p}\n"
        )
    path = os.path.join(REF_DIR, f"{name}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"STAGED {len(codes)} steps ({tot_s}s, {tot_cr}cr) -> {path} ({os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()

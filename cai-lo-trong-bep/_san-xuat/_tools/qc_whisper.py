#!/usr/bin/env python3
"""Chạy whisper-cli (tiếng Việt) cho toàn bộ 296 clip và so đối chiếu với thoại trong shots.json."""
import concurrent.futures
import json
import os
import re
import subprocess
import unicodedata
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILM = os.path.join(ROOT, "film", "v1")
SHOTS_JSON = os.path.join(FILM, "shots.json")
QC_JSON = os.path.join(FILM, "review", "qc_data.json")
CLIPS_DIR = os.path.join(FILM, "clips")
WAV_DIR = os.path.join(FILM, "review", "_wav")
MODEL = "/Users/iseul-a/Documents/TikTokSeries/stickman/_tools/models/ggml-small.bin"
WHISPER = "/opt/homebrew/bin/whisper-cli"


def norm(s):
    s = unicodedata.normalize("NFC", s.lower())
    s = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", s)
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def transcribe_one(rec, expected_text):
    clip_path = os.path.join(CLIPS_DIR, rec["clip"])
    wav_path = os.path.join(WAV_DIR, os.path.splitext(rec["clip"])[0] + ".wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", clip_path, "-ac", "1", "-ar", "16000", wav_path],
        check=True
    )
    res = subprocess.run(
        [WHISPER, "-m", MODEL, "-l", "vi", "-nt", "--no-prints", "-f", wav_path],
        capture_output=True, text=True
    )
    raw = " ".join(line.strip() for line in res.stdout.splitlines() if line.strip())
    # Filter common whisper hallucinations on pure ambient noise
    cleaned = norm(raw)
    exp_norm = norm(expected_text)
    ratio = round(SequenceMatcher(None, exp_norm, cleaned).ratio(), 3) if exp_norm else (1.0 if not cleaned else 0.0)

    # Word overlap (recall of expected words)
    exp_words = exp_norm.split()
    got_words = cleaned.split()
    recall = 1.0
    if exp_words:
        # multiset overlap
        rem = list(got_words)
        hit = 0
        for w in exp_words:
            if w in rem:
                rem.remove(w)
                hit += 1
        recall = round(hit / len(exp_words), 3)

    status = "OK"
    if exp_words:
        if not got_words:
            status = "MISSING_SPEECH"
        elif recall < 0.65 and ratio < 0.65:
            status = "BAD_DIALOGUE"
        elif recall < 0.82 or len(got_words) > len(exp_words) * 1.45 + 3:
            status = "CHECK_DIALOGUE"
    else:
        # Silent shot: ignore short 1-2 word whisper noise hallucinations unless loud
        if len(got_words) >= 4 and (rec.get("lufs") or -50) > -34:
            status = "UNEXPECTED_SPEECH"

    return {
        "shot": rec["shot"],
        "version": rec["version"],
        "clip": rec["clip"],
        "expected": expected_text,
        "heard": raw,
        "ratio": ratio,
        "recall": recall,
        "lufs": rec.get("lufs"),
        "status": status,
    }


def main():
    os.makedirs(WAV_DIR, exist_ok=True)
    shots = {s["shot"]: s for s in json.load(open(SHOTS_JSON, encoding="utf-8"))}
    qc = json.load(open(QC_JSON, encoding="utf-8"))
    recs = qc["records"]
    print(f"Chạy Whisper tiếng Việt trên {len(recs)} clip (4 luồng song song)...")

    out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = []
        for r in recs:
            s = shots.get(r["shot"])
            exp = " ".join(l["text"] for l in s["lines"]) if s else ""
            futs.append(ex.submit(transcribe_one, r, exp))
        done = 0
        for f in concurrent.futures.as_completed(futs):
            out.append(f.result())
            done += 1
            if done % 30 == 0 or done == len(futs):
                print(f"  Whisper {done}/{len(futs)}...")

    out.sort(key=lambda x: (x["shot"] or "ZZ", x["version"] or "", x["clip"]))
    out_path = os.path.join(FILM, "review", "whisper_qc.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    counts = {}
    for x in out:
        counts[x["status"]] = counts.get(x["status"], 0) + 1
    print("XONG WHISPER:", counts)
    print("Kết quả:", out_path)


if __name__ == "__main__":
    main()

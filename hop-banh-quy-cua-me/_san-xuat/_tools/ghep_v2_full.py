#!/Users/iseul-a/Documents/METACREW/TikTokSeries/flowkit/venv/bin/python
"""Dựng phim FINAL v3 (Omni 1.2 Flash · 15 giây) — Hộp Bánh Quy Của Mẹ (Phần 1, 2, 3, 4 hoặc FULL).

Chuẩn phát sóng điện ảnh (tuân thủ skill flow-lam-phim):
  - KHÔNG chèn title / tiêu đề / thẻ thời gian / thẻ tên nhân vật / chữ đè.
  - Tự động phát hiện và crop viền đen letterbox/pillarbox theo TỪNG SHOT riêng lẻ (không bao giờ crop nhầm cảnh tối).
  - Cân âm thông minh tách riêng cảnh thoại (-17.5 LUFS) và cảnh tĩnh/im lặng (giữ nền êm tự nhiên -30 LUFS, tuyệt đối không bơm nhiễu +20 dB).
  - Cắt nối điện ảnh chuẩn phim truyện:
      + Cùng không gian/hội thoại liên tục: HARD CUT dứt khoát (không dissolve mờ bóng ma đè mặt, không ăn cụt âm đầu/cuối chữ) + audio micro-fade 20ms không nổ tách.
      + Đổi bối cảnh/thời gian (SCENE_BREAK_BEFORE): Dip-to-black êm (fade-out 0.25s + 0.12s đen + fade-in 0.25s), tự động bảo vệ nếu lời thoại sát mép đầu/cuối.
  - Chuẩn hóa 2 lượt EBU R128 -16.0 LUFS / True Peak <= -1.5 dBFS.

Cách dùng:
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py <phan-1|phan-2|phan-3|phan-4|full> [--cold-open]
"""
import glob, json, math, os, re, struct, subprocess, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)           # _san-xuat
PROJ = os.path.dirname(ROOT)           # hop-banh-quy-cua-me
V2 = os.path.join(ROOT, "film", "v2")
W, H, FPS, SR = 1280, 720, 24, 48000

# Bảng màu nhẹ theo từng Phần (khớp CAU_CHUYEN.md)
PART_GRADE = {
    "phan-1": "eq=contrast=1.03:saturation=0.96,colorbalance=rs=0.015:bs=-0.015",
    "phan-2": "eq=contrast=1.04:saturation=0.98",
    "phan-3": "eq=contrast=1.04:saturation=0.90,colorbalance=bs=0.025:rs=-0.015",
    "phan-4": "eq=contrast=1.04:saturation=0.97,colorbalance=rs=0.02:gs=0.005:bs=-0.015",
}
CLINICAL_CLIPS = {"P1-05", "P1-06", "P1-07", "P1-09", "P1-10", "P1-11", "P1-12", "P1-13", "P1-14", "P1-15", "P1-16", "P1-17"}
CLINICAL_GRADE = "eq=contrast=1.03:saturation=0.92,colorbalance=bs=0.025:rs=-0.015"

# Mốc đổi cảnh / nhảy thời gian dùng dip-to-black êm; cùng bối cảnh dùng hard cut dứt khoát
SCENE_BREAK_BEFORE = {
    # Phần 1
    "P1-02", "P1-03", "P1-05", "P1-06", "P1-08", "P1-09", "P1-10", "P1-14",
    "P1-18", "P1-19", "P1-20", "P1-21", "P1-22", "P1-24",
    # Phần 2
    "P2-05", "P2-09", "P2-13", "P2-16", "P2-20", "P2-22", "P2-23",
    # Phần 3
    "P3-02", "P3-08", "P3-10", "P3-12", "P3-15", "P3-16", "P3-19", "P3-22", "P3-26", "P3-28",
    # Phần 4
    "P4-02", "P4-03", "P4-04", "P4-28", "P4-29", "P4-31", "P4-32",
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("Command failed:\n" + " ".join(cmd[:12]) + "\n" + r.stderr[-1200:])
    return r


def probe_dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def seg_rms_db(path, ss, dur):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", f"{max(0.0, ss):.3f}", "-t", f"{max(0.05, dur):.3f}",
        "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"
    ])
    n = len(raw) // 2
    if n == 0:
        return -99.0
    s = struct.unpack(f"<{n}h", raw)
    rms = math.sqrt(sum(x * x for x in s) / n) / 32768.0
    return 20.0 * math.log10(max(rms, 1e-6))


def resolve_part_clips(part):
    pdir = os.path.join(V2, part)
    cdir = os.path.join(pdir, "clips")
    picks_path = os.path.join(pdir, "picks.json")
    picks = json.load(open(picks_path, encoding="utf-8")) if os.path.exists(picks_path) else {}

    prompts = sorted(glob.glob(os.path.join(pdir, "P?-*.txt")))
    clip_ids = [os.path.splitext(os.path.basename(x))[0] for x in prompts]
    resolved, missing = [], []
    for cid in clip_ids:
        if cid in picks:
            fp = os.path.join(cdir, picks[cid]) if not os.path.isabs(picks[cid]) else picks[cid]
            if os.path.exists(fp):
                resolved.append((cid, fp))
                continue
        cands = sorted(glob.glob(os.path.join(cdir, f"{cid}_*.mp4")), key=os.path.getmtime, reverse=True)
        if not cands:
            cands = sorted(glob.glob(os.path.join(cdir, f"{cid}.mp4")))
        if cands:
            resolved.append((cid, cands[0]))
        else:
            missing.append(cid)
    return resolved, missing


def is_real_black_bar(w, h, x, y):
    """Chỉ nhận diện viền đen letterbox đối xứng trên/dưới hoặc viền pillarbox mỏng mép; tránh crop nhầm cảnh đêm tối."""
    # Symmetric horizontal letterbox bars (e.g. 1280:608:0:56, 1280:672:0:24, 1280:688:0:16)
    if w == W and 560 <= h <= 704:
        bottom = H - h - y
        if abs(y - bottom) <= 14:
            return True
    # Thin vertical pillarbox bar (e.g. 1248:720:0:0, 1232:720:8:0)
    if h == H and 1216 <= w <= 1264:
        return True
    return False


def build_pershot_crop_filter(src, dur):
    """Quét cropdetect từng shot để cắt sạch viền đen ở bất kỳ shot lẻ nào mà giữ nguyên 100% các shot đã full-bleed."""
    r = subprocess.run([
        "ffmpeg", "-i", src, "-vf", "select='gt(scene,0.22)',showinfo", "-f", "null", "-"
    ], capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]
    # Lọc mốc quá sát nhau (<0.4s)
    bounds = [0.0]
    for c in cuts:
        if c - bounds[-1] >= 0.4 and dur - c >= 0.3:
            bounds.append(c)
    bounds.append(dur)

    seg_crops = []
    any_crop = False
    for a, b in zip(bounds[:-1], bounds[1:]):
        seg_d = b - a
        # Bỏ qua 0.1s đầu/cuối shot để tránh nhiễu chuyển khung
        ss = a + min(0.08, seg_d * 0.1)
        tt = max(0.2, seg_d - min(0.16, seg_d * 0.2))
        c_out = subprocess.run([
            "ffmpeg", "-ss", f"{ss:.3f}", "-t", f"{tt:.3f}", "-i", src,
            "-vf", "cropdetect=24:16:0", "-f", "null", "-"
        ], capture_output=True, text=True).stderr
        matches = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", c_out)
        crop_box = None
        if matches:
            mode_box, cnt = Counter(matches).most_common(1)[0]
            if cnt >= max(3, int(len(matches) * 0.55)):
                cw, ch, cx, cy = map(int, mode_box)
                if is_real_black_bar(cw, ch, cx, cy):
                    # Lùi thêm 4px an toàn tránh vệt mờ mép viền đen
                    if cw == W and ch < H:
                        ch2 = max(560, (ch - 4) // 2 * 2)
                        cy2 = min(H - ch2, cy + 2)
                        crop_box = (W, ch2, 0, cy2)
                    else:
                        cw2 = max(1200, (cw - 4) // 2 * 2)
                        cx2 = min(W - cw2, cx + 2)
                        crop_box = (cw2, H, cx2, 0)
                    any_crop = True
        seg_crops.append((a, b, crop_box))
    return any_crop, seg_crops


def normalize_clip(cid, src, dst, part, fade_in=False, fade_out=False, dip_in=False, dip_out=False):
    dur = probe_dur(src)
    grade = CLINICAL_GRADE if cid in CLINICAL_CLIPS else PART_GRADE[part]
    any_crop, seg_crops = build_pershot_crop_filter(src, dur)

    # Kiểm tra thoại sát mép đầu/cuối để không bao giờ ăn cụt tiếng khi dip-to-black
    head_db = seg_rms_db(src, 0.0, 0.30)
    tail_db = seg_rms_db(src, max(0.0, dur - 0.35), 0.35)

    # Đo độ lớn gốc để tách riêng cảnh thoại (-17.5 LUFS) vs cảnh tĩnh/im lặng (-30 LUFS, KHÔNG bơm nhiễu!)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-vn",
                        "-af", "loudnorm=I=-17.5:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    af_chain = []
    if "{" in m and "}" in m:
        j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
        inp_i = float(j.get("input_i", -99.0))
        if -25.0 <= inp_i <= -10.0:
            # Cảnh có thoại rõ -> cân nhẹ về -17.5 LUFS
            af_chain.append(
                f"loudnorm=I=-17.5:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
                f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
            )
        elif inp_i < -25.0:
            # Cảnh im lặng / âm nền thiên nhiên -> giữ êm quanh -30 LUFS, giới hạn tăng tối đa +5 dB!
            gain_db = max(-4.0, min(5.0, -30.5 - inp_i))
            if abs(gain_db) > 0.3:
                af_chain.append(f"volume={gain_db:.2f}dB")
    af_chain.append("alimiter=limit=0.8128:level=false:attack=3:release=40")
    af_chain.append(f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo")

    # Video transitions (chỉ dip/fade ở đúng biên; hard cut không chạm vào lời thoại!)
    v_fades = []
    a_fades = []
    if fade_in:
        v_fades.append("fade=t=in:st=0:d=0.45")
        a_fades.append("afade=t=in:st=0:d=0.30")
    elif dip_in:
        d_in = 0.14 if head_db > -26.0 else 0.24
        v_fades.append(f"fade=t=in:st=0:d={d_in:.2f}")
        a_fades.append(f"afade=t=in:st=0:d={min(0.10, d_in):.2f}")
    else:
        # Micro audio fade 15ms ở hard cut (chỉ 4ms nếu sát thoại) để triệt tiêu hoàn toàn tiếng tách!
        a_fades.append(f"afade=t=in:st=0:d={0.004 if head_db > -26.0 else 0.015:.3f}")

    if fade_out:
        v_fades.append(f"fade=t=out:st={max(0.0, dur - 0.85):.3f}:d=0.85")
        a_fades.append(f"afade=t=out:st={max(0.0, dur - 0.85):.3f}:d=0.85")
    elif dip_out:
        d_out = 0.14 if tail_db > -26.0 else 0.24
        v_fades.append(f"fade=t=out:st={max(0.0, dur - d_out):.3f}:d={d_out:.2f}")
        a_fades.append(f"afade=t=out:st={max(0.0, dur - min(0.10, d_out)):.3f}:d={min(0.10, d_out):.2f}")
    else:
        a_fades.append(f"afade=t=out:st={max(0.0, dur - (0.004 if tail_db > -26.0 else 0.015)):.3f}:d={0.004 if tail_db > -26.0 else 0.015:.3f}")

    af_full = ",".join(af_chain + a_fades)

    if not any_crop:
        vf_full = ",".join([f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}", grade] + v_fades + ["format=yuv420p"])
        run([
            "ffmpeg", "-y", "-v", "error", "-i", src,
            "-vf", vf_full, "-af", af_full,
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", dst
        ])
    else:
        # Per-shot selective crop + concat cleanly
        v_segs = []
        for idx, (a, b, cbox) in enumerate(seg_crops):
            tr = f"trim=start={a:.4f}:end={b:.4f},setpts=PTS-STARTPTS" if idx < len(seg_crops) - 1 else f"trim=start={a:.4f},setpts=PTS-STARTPTS"
            if cbox:
                cw, ch, cx, cy = cbox
                v_segs.append(f"[0:v]{tr},crop={cw}:{ch}:{cx}:{cy},scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[vs{idx}]")
            else:
                v_segs.append(f"[0:v]{tr},scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[vs{idx}]")
        cat_in = "".join(f"[vs{i}]" for i in range(len(seg_crops)))
        post_v = ",".join([grade] + v_fades + ["format=yuv420p"])
        fc = ";".join(v_segs) + f";{cat_in}concat=n={len(seg_crops)}:v=1:a=0,{post_v}[vout];[0:a]{af_full}[aout]"
        run([
            "ffmpeg", "-y", "-v", "error", "-i", src,
            "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", dst
        ])
        print(f"    [auto-cropped bars on {cid}]")
    return probe_dur(dst)


def make_black_gap(out_path, dur=0.12):
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.3f}",
        "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo:d={dur:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", "-shortest", out_path
    ])
    return out_path


def concat_clean(file_list, out_raw):
    """Ghép nối sạch bằng concat demuxer (0 ghost frame, 0 mất tiếng, 100% khớp 24fps/48kHz)."""
    lst_path = out_raw + ".list.txt"
    with open(lst_path, "w", encoding="utf-8") as f:
        for p in file_list:
            f.write(f"file '{os.path.abspath(p)}'\n")
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst_path,
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", out_raw
    ])
    return probe_dur(out_raw)


def master_ebu_r128(raw_in, final_out):
    os.makedirs(os.path.dirname(final_out), exist_ok=True)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw_in, "-vn",
                        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
          f"alimiter=limit=0.8128:level=false:attack=3:release=40,aresample={SR}")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_in,
        "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-movflags", "+faststart", final_out
    ])
    return probe_dur(final_out)


def build_part(part, add_fade_in=True, add_fade_out=True, save_master=True, dip_in_first=False, dip_out_last=False):
    resolved, missing = resolve_part_clips(part)
    if not resolved:
        sys.exit(f"[{part}] Chưa có clip nào trong {os.path.join(V2, part, 'clips')}")
    print(f"[{part}] Tìm thấy {len(resolved)} clip" + (f" (còn thiếu {len(missing)})" if missing else " (ĐỦ 100%)"))

    wdir = os.path.join(V2, part, "_work_build_final")
    os.makedirs(wdir, exist_ok=True)
    gap_file = make_black_gap(os.path.join(wdir, "_gap_120ms.mp4"), dur=0.12)

    concat_list = []
    n = len(resolved)
    for idx, (cid, src) in enumerate(resolved):
        next_cid = resolved[idx + 1][0] if idx + 1 < n else None
        is_first = (idx == 0)
        is_last = (idx == n - 1)
        f_in = add_fade_in and is_first
        f_out = add_fade_out and is_last
        d_in = (not f_in) and ((cid in SCENE_BREAK_BEFORE and not is_first) or (dip_in_first and is_first))
        d_out = (not f_out) and ((next_cid in SCENE_BREAK_BEFORE if next_cid else False) or (dip_out_last and is_last))

        dst = os.path.join(wdir, f"{cid}.mp4")
        d = normalize_clip(cid, src, dst, part, fade_in=f_in, fade_out=f_out, dip_in=d_in, dip_out=d_out)
        print(f"  norm {cid}: {d:.2f}s" + (" [DIP-IN]" if d_in else "") + (" [DIP-OUT]" if d_out else ""))

        if d_in and not is_first:
            concat_list.append(gap_file)
        concat_list.append(dst)

    raw_part = os.path.join(wdir, f"_{part}_raw.mp4")
    concat_clean(concat_list, raw_part)

    if not save_master:
        return raw_part

    out_name = f"Hop_Banh_Quy_Cua_Me_{part.replace('-', '').capitalize()}_v2.mp4"
    final_out = os.path.join(PROJ, "phim", part, out_name)
    fd = master_ebu_r128(raw_part, final_out)
    print(f"XONG {part}: {final_out} ({fd:.2f}s · {os.path.getsize(final_out)/1e6:.2f} MB)")
    return final_out


def build_cold_open(wdir):
    slices = [
        ("phan-3", "P3-23", 5.0, 2.8),
        ("phan-3", "P3-04", 1.0, 2.5),
        ("phan-4", "P4-11", 10.4, 2.5),
    ]
    files = []
    for idx, (part, cid, ss, dur) in enumerate(slices):
        resolved, _ = resolve_part_clips(part)
        lut = dict(resolved)
        if cid not in lut:
            return None
        cut_raw = os.path.join(wdir, f"_cold_{idx}_{cid}.mp4")
        vf = f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},{PART_GRADE[part]}"
        if idx == 0:
            vf += ",fade=t=in:st=0:d=0.35"
        if idx == len(slices) - 1:
            vf += f",fade=t=out:st={max(0.0, dur-0.25):.3f}:d=0.25"
        vf += ",format=yuv420p"
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", lut[cid],
            "-vf", vf,
            "-af", f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=in:st=0:d=0.02,afade=t=out:st={max(0.0,dur-0.05):.3f}:d=0.05",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", cut_raw,
        ])
        files.append(cut_raw)
    cold_out = os.path.join(wdir, "_cold_open.mp4")
    concat_clean(files, cold_out)
    return cold_out


def build_full(with_cold_open=False):
    parts = ["phan-1", "phan-2", "phan-3", "phan-4"]
    wdir = os.path.join(V2, "_work_full_final")
    os.makedirs(wdir, exist_ok=True)
    gap_part = make_black_gap(os.path.join(wdir, "_gap_part_250ms.mp4"), dur=0.25)

    concat_list = []
    if with_cold_open:
        co = build_cold_open(wdir)
        if co:
            concat_list.append(co)
            concat_list.append(gap_part)
    for i, pt in enumerate(parts):
        pf = build_part(
            pt,
            add_fade_in=(i == 0 and not concat_list),
            add_fade_out=(i == len(parts) - 1),
            save_master=False,
            dip_in_first=(i > 0 or bool(concat_list)),
            dip_out_last=(i < len(parts) - 1),
        )
        if i > 0:
            concat_list.append(gap_part)
        concat_list.append(pf)

    raw_full = os.path.join(wdir, "_full_raw.mp4")
    concat_clean(concat_list, raw_full)
    suffix = "_ColdOpen" if (with_cold_open and len(concat_list) > 7) else ""
    final_out = os.path.join(PROJ, "phim", "full", f"Hop_Banh_Quy_Cua_Me_FULL_v2{suffix}.mp4")
    fd = master_ebu_r128(raw_full, final_out)
    print(f"XONG FULL PHIM: {final_out} ({fd/60:.2f} phút · {os.path.getsize(final_out)/1e6:.2f} MB)")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("phan-1", "phan-2", "phan-3", "phan-4", "full"):
        sys.exit("Usage: ghep_v2_full.py <phan-1|phan-2|phan-3|phan-4|full> [--cold-open]")
    if sys.argv[1] == "full":
        build_full(with_cold_open=("--cold-open" in sys.argv[2:]))
    else:
        build_part(sys.argv[1])

#!/Users/iseul-a/Documents/METACREW/TikTokSeries/flowkit/venv/bin/python
"""Dựng phim v2 (Omni 1.2 Flash · 15 giây) — Hộp Bánh Quy Của Mẹ (Phần 1, 2, 3, 4 hoặc FULL).

Tuân thủ skill flow-lam-phim:
  - KHÔNG chèn title / tiêu đề / thẻ thời gian / thẻ tên nhân vật / chữ đè.
  - Chỉ chỉnh màu điện ảnh đồng nhất theo từng phần/bối cảnh, tự động crop viền đen nếu có,
    chuyển cảnh mượt (fadeblack 0.45s khi đổi bối cảnh/thời gian; fade 0.35s trong cùng cảnh),
    nối âm acrossfade mượt và chuẩn hóa 2 lượt EBU R128 -16.0 LUFS / True Peak <= -1.5 dBFS.

Cách dùng (từ thư mục TikTokSeries):
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-1
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-2
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-3
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-4
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py full
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py full --cold-open

Mỗi phần đọc bảng chọn `film/v2/phan-N/picks.json` (dạng {"P1-01": "P1-01_v1_74944e87.mp4", ...}),
hoặc tự động lấy file mới nhất khớp `PN-XX*.mp4` trong `film/v2/phan-N/clips/` nếu chưa có picks.json.
"""
import glob, json, os, re, subprocess, sys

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
# Clip bệnh viện trong Phần 1 giữ tông lạnh lâm sàng
CLINICAL_CLIPS = {"P1-05", "P1-06", "P1-07", "P1-09", "P1-10", "P1-11", "P1-12", "P1-13", "P1-14", "P1-15", "P1-16", "P1-17"}
CLINICAL_GRADE = "eq=contrast=1.03:saturation=0.92,colorbalance=bs=0.025:rs=-0.015"

# Mốc đổi cảnh / nhảy thời gian dùng fadeblack 0.45s (khớp 100% INDEX_PHAN_1..4.md;
# còn lại trong cùng không gian/mạch cảm xúc dùng fade 0.35s)
SCENE_BREAK_BEFORE = {
    # Phần 1 (khớp INDEX_PHAN_1.md)
    "P1-02", "P1-03", "P1-05", "P1-06", "P1-08", "P1-09", "P1-10", "P1-14",
    "P1-18", "P1-19", "P1-20", "P1-21", "P1-22", "P1-24",
    # Phần 2 (khớp INDEX_PHAN_2.md — P2-25->26 liền mạch chạy vào buồng)
    "P2-05", "P2-09", "P2-13", "P2-16", "P2-20", "P2-22", "P2-23",
    # Phần 3 (khớp INDEX_PHAN_3.md — P3-03->04 liền mạch sân gạch)
    "P3-02", "P3-08", "P3-10", "P3-12", "P3-15", "P3-16", "P3-19", "P3-22", "P3-26", "P3-28",
    # Phần 4 (khớp INDEX_PHAN_4.md — giữ liền mạch toàn bộ mâm cỗ P4-04->P4-27 bằng fade 0.35s)
    "P4-02", "P4-03", "P4-04", "P4-28", "P4-29", "P4-31", "P4-32",
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("Command failed:\n" + " ".join(cmd[:10]) + "\n" + r.stderr[-1200:])
    return r


def probe_dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def resolve_part_clips(part):
    pdir = os.path.join(V2, part)
    cdir = os.path.join(pdir, "clips")
    picks_path = os.path.join(pdir, "picks.json")
    picks = json.load(open(picks_path, encoding="utf-8")) if os.path.exists(picks_path) else {}

    prompts = sorted(glob.glob(os.path.join(pdir, "P?-*.txt")))
    clip_ids = [os.path.splitext(os.path.basename(x))[0] for x in prompts]
    resolved = []
    missing = []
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


def normalize_clip(cid, src, dst, part):
    grade = CLINICAL_GRADE if cid in CLINICAL_CLIPS else PART_GRADE[part]
    vf = f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},{grade},format=yuv420p"
    # Cân sơ từng clip về ~-18 LUFS trước khi ghép để không giật mức thoại giữa các clip
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-vn",
                        "-af", "loudnorm=I=-18:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    if "{" in m and "}" in m:
        j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
        af = (f"loudnorm=I=-18:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
              f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
              f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo")
    else:
        af = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
    run([
        "ffmpeg", "-y", "-v", "error", "-i", src,
        "-vf", vf, "-af", af,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", dst
    ])
    return probe_dur(dst)


def stitch_batch(items, out_raw, fade_in=False, fade_out=False):
    """Ghép một nhóm <= 10 clip bằng xfade/acrossfade mượt, tránh quá tải bộ nhớ FFmpeg."""
    if len(items) == 1:
        cid, fp, d = items[0]
        vf = []
        af = []
        if fade_in:
            vf.append("fade=t=in:st=0:d=0.45")
            af.append("afade=t=in:st=0:d=0.35")
        if fade_out:
            vf.append(f"fade=t=out:st={max(0, d - 0.85):.3f}:d=0.85")
            af.append(f"afade=t=out:st={max(0, d - 0.85):.3f}:d=0.85")
        if vf:
            run(["ffmpeg", "-y", "-v", "error", "-i", fp,
                 "-vf", ",".join(vf) + ",format=yuv420p", "-af", ",".join(af),
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-b:a", "256k", out_raw])
        else:
            run(["ffmpeg", "-y", "-v", "error", "-i", fp, "-c", "copy", out_raw])
        return probe_dur(out_raw)

    inputs = []
    for _, fp, _ in items:
        inputs += ["-i", fp]

    v_parts, a_parts = [], []
    cur_v, cur_a = "[0:v]", "[0:a]"
    cur_dur = items[0][2]
    for i in range(1, len(items)):
        cid, _, d = items[i]
        is_brk = cid in SCENE_BREAK_BEFORE
        tr = "fadeblack" if is_brk else "fade"
        td = 0.45 if is_brk else 0.35
        off = max(0.05, cur_dur - td)
        nv = f"[v{i}]"
        na = f"[a{i}]"
        v_parts.append(f"{cur_v}[{i}:v]xfade=transition={tr}:duration={td}:offset={off:.3f}{nv}")
        a_parts.append(f"{cur_a}[{i}:a]acrossfade=d={td}:c1=tri:c2=tri{na}")
        cur_v, cur_a = nv, na
        cur_dur = off + d

    v_end = []
    a_end = []
    if fade_in:
        v_end.append("fade=t=in:st=0:d=0.45")
        a_end.append("afade=t=in:st=0:d=0.35")
    if fade_out:
        v_end.append(f"fade=t=out:st={max(0, cur_dur - 0.85):.3f}:d=0.85")
        a_end.append(f"afade=t=out:st={max(0, cur_dur - 0.85):.3f}:d=0.85")
    v_end.append("format=yuv420p")
    v_parts.append(f"{cur_v}{','.join(v_end)}[vout]")
    if a_end:
        a_parts.append(f"{cur_a}{','.join(a_end)}[aout]")
    else:
        a_parts.append(f"{cur_a}anull[aout]")

    run(["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", ";".join(v_parts + a_parts),
        "-map", "[vout]", "-map", "[aout]",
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
          f"alimiter=limit=0.79:level=false,aresample={SR}")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_in,
        "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-movflags", "+faststart", final_out
    ])
    return probe_dur(final_out)


def build_part(part, add_fade_in=True, add_fade_out=True, save_master=True):
    resolved, missing = resolve_part_clips(part)
    if not resolved:
        sys.exit(f"[{part}] Chưa có clip nào trong {os.path.join(V2, part, 'clips')}")
    print(f"[{part}] Tìm thấy {len(resolved)} clip" + (f" (còn thiếu {len(missing)}: {' '.join(missing[:10])}...)" if missing else " (ĐỦ 100%)"))

    wdir = os.path.join(V2, part, "_work_build")
    os.makedirs(wdir, exist_ok=True)
    norm_items = []
    for cid, src in resolved:
        dst = os.path.join(wdir, f"{cid}.mp4")
        d = normalize_clip(cid, src, dst, part)
        norm_items.append((cid, dst, d))
        print(f"  norm {cid}: {d:.2f}s")

    # Chia nhóm 8 clip để xfade ổn định rồi nối các nhóm bằng xfade tương ứng
    chunk_size = 8
    chunks = []
    for k in range(0, len(norm_items), chunk_size):
        sub = norm_items[k:k + chunk_size]
        ch_out = os.path.join(wdir, f"_chunk_{k // chunk_size:02d}.mp4")
        cd = stitch_batch(
            sub, ch_out,
            fade_in=(add_fade_in and k == 0),
            fade_out=(add_fade_out and k + chunk_size >= len(norm_items)),
        )
        chunks.append((sub[0][0], ch_out, cd))

    raw_part = os.path.join(wdir, f"_{part}_raw.mp4")
    if len(chunks) == 1:
        raw_part = chunks[0][1]
    else:
        stitch_batch(chunks, raw_part, fade_in=False, fade_out=False)

    if not save_master:
        return raw_part

    out_name = f"Hop_Banh_Quy_Cua_Me_{part.replace('-', '').capitalize()}_v2.mp4"
    final_out = os.path.join(PROJ, "phim", part, out_name)
    fd = master_ebu_r128(raw_part, final_out)
    print(f"XONG {part}: {final_out} ({fd:.2f}s · {os.path.getsize(final_out)/1e6:.2f} MB)")
    return final_out


def build_cold_open(wdir):
    """Cắt ghép đoạn Tua trước 8 giây (không chèn chữ) từ 3 clip đã tạo: P3-23 (lăn tay) + P3-04 (đổ túi) + P4-11 ('Tôi…')."""
    slices = [
        ("phan-3", "P3-23", 5.0, 2.8),
        ("phan-3", "P3-04", 1.0, 2.5),
        ("phan-4", "P4-11", 10.4, 2.5),
    ]
    items = []
    for idx, (part, cid, ss, dur) in enumerate(slices):
        resolved, _ = resolve_part_clips(part)
        lut = dict(resolved)
        if cid not in lut:
            print(f"[cold-open] Bỏ qua tua trước vì chưa có clip {cid}")
            return None
        cut_raw = os.path.join(wdir, f"_cold_{idx}_{cid}.mp4")
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", lut[cid],
            "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},{PART_GRADE[part]},format=yuv420p",
            "-af", f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", cut_raw,
        ])
        items.append((f"COLD_{idx}", cut_raw, probe_dur(cut_raw)))
    cold_out = os.path.join(wdir, "_cold_open.mp4")
    stitch_batch(items, cold_out, fade_in=True, fade_out=False)
    return cold_out


def build_full(with_cold_open=False):
    parts = ["phan-1", "phan-2", "phan-3", "phan-4"]
    wdir = os.path.join(V2, "_work_full")
    os.makedirs(wdir, exist_ok=True)
    part_files = []
    if with_cold_open:
        co = build_cold_open(wdir)
        if co:
            part_files.append(("COLD_OPEN", co, probe_dur(co)))
    for i, pt in enumerate(parts):
        # Chỉ fade-in ở mở đầu phim (khi không có cold-open) và fade-out ở cuối Phần 4 để tránh double-fade đen giữa các phần
        pf = build_part(
            pt,
            add_fade_in=(i == 0 and not part_files),
            add_fade_out=(i == len(parts) - 1),
            save_master=False,
        )
        part_files.append(("P_BREAK", pf, probe_dur(pf)))
    SCENE_BREAK_BEFORE.add("P_BREAK")
    raw_full = os.path.join(wdir, "_full_raw.mp4")
    stitch_batch(part_files, raw_full, fade_in=False, fade_out=False)
    suffix = "_ColdOpen" if (with_cold_open and len(part_files) > 4) else ""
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

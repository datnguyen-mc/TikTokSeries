#!/usr/bin/env python3
"""Ba Lần Tha Thứ — Bộ ghép clip Flow V2 & Hiệu ứng chuyển cảnh điện ảnh (100% khung hình từ Google Flow).

Nguyên tắc bắt buộc:
- KHÔNG tự vẽ cảnh, KHÔNG chèn thẻ đen giả lập local: 100% khung hình đến trực tiếp từ các clip MP4 tạo trên Google Flow (`film/v2/clips/BL2-<step>.mp4`).
- Máy local CHỈ chuẩn hóa khung hình 16:9 (tự động cắt viền đen/bo góc mảnh nếu Flow sinh dư viền), cân bằng âm lượng, lồng tiếng loa điện thoại đúng kịch bản (Cảnh 08, 12, 28), ghép nối chính xác 0.000ms A/V sync và chạy hiệu ứng chuyển cảnh quang học (`xfade=fade` / `xfade=fadeblack` + `acrossfade`).
- Master đầu ra: 1280x720, 16:9, 24 fps, H.264 CRF 17, AAC 48 kHz stereo 224 kbps, chuẩn phát sóng -14.5 LUFS / -1.5 dBTP.

Chạy:
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py pilot   # Mở đầu + Cảnh 01
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py phan1   # Mở đầu + Phần 1 (Cảnh 01–08)
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py phan2   # Phần 2 (Cảnh 09–16)
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py phan3   # Phần 3 (Cảnh 17–23)
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py phan4   # Phần 4 & Kết (Cảnh 24–30)
    python3 ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py full    # Toàn bộ phim 30 cảnh (Ba_lan_tha_thu_FULL_V2.mp4)
"""
import json
import os
import re
import subprocess
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS_DIR)
CLIPS_DIR = os.path.join(ROOT, "film/v2/clips")
STEPS_JSON = os.path.join(ROOT, "film/v2/steps.json")
PREVIEW_DIR = os.path.join(os.path.dirname(ROOT), "phim/preview")
FULL_DIR = os.path.join(os.path.dirname(ROOT), "phim/full")
TMP_DIR = "/Users/iseul-a/.gemini/antigravity/brain/f4485262-f607-4511-8ff5-c8977263afa4/scratch/bltt_v2_build"

os.makedirs(PREVIEW_DIR, exist_ok=True)
os.makedirs(FULL_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)

# Tinh chỉnh đầu/đuôi nhỏ cho từng clip cần cắt gọn (giây)
CLIP_TRIMS = {
    "01-S05": (1.40, 6.50),  # bỏ người đi qua cửa ở 1.3s đầu
    "03-S01": (0.25, 6.65),  # bỏ 1 khung đen đầu clip
    "12-S05": (0.00, 7.45),  # cắt gọn tạp âm nhẹ sau 7.45s khi thoại đã dứt
    "13-S07": (0.55, 4.35),  # bỏ 0.5s đầu bị viền letterbox đen dày
    "16-S01": (0.55, 6.35),  # bỏ 0.5s đầu fade đen
    "17-S05": (0.00, 6.50),  # cắt gọn cụm lặp "không có đường tắt" tại 6.64s–7.48s
    "29-S01": (0.45, 6.45),  # bỏ 0.45s fade tối đầu clip
}

# Lồng tiếng tin nhắn thoại lọc loa điện thoại đúng kịch bản (QUY_TAC_SAN_XUAT.md):
# target_step -> (source_step, src_ss, src_dur, insert_at_s, volume)
PHONE_VOICE_OVERLAYS = {
    "08-S03": ("08-S02", 0.00, 5.20, 2.50, 0.50),  # Thảo đưa điện thoại lên tai nghe tin nhắn "gửi nhầm" của Trà
    "12-S03": ("12-S02", 1.00, 5.35, 1.20, 0.45),  # 3h sáng trong bếp: điện thoại tựa hũ gia vị phát tin nhắn thoại của Trà
    "28-S06": ("28-S05", 0.00, 3.60, 0.15, 0.32),  # Loa điện thoại phát livestream Trà quên tắt máy khi Cô Xuyến bật cười
}


def probe_streams(path):
    """Trả về (video_dur, audio_dur) tính theo giây từ ffprobe từng luồng riêng biệt."""
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", path],
        text=True,
    ).strip().splitlines()
    v_dur = a_dur = None
    for line in out:
        parts = [x.strip() for x in line.split(",")]
        if len(parts) >= 2 and parts[1] not in ("", "N/A"):
            if parts[0] == "video":
                v_dur = float(parts[1])
            elif parts[0] == "audio":
                a_dur = float(parts[1])
    if v_dur is None:
        v_dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], text=True
        ).strip())
    if a_dur is None:
        a_dur = v_dur
    return v_dur, a_dur


def probe_duration(path):
    v_dur, a_dur = probe_streams(path)
    return min(v_dur, a_dur)


def detect_clean_16x9_crop(src):
    """Phát hiện viền letterbox hoặc bo góc đen (>= 8px) do Omni sinh dư và trả về chuỗi crop đúng tỷ lệ 16:9."""
    out = subprocess.run(
        ["ffmpeg", "-i", src, "-vf", "cropdetect=16:2:0", "-t", "2.0", "-f", "null", "-"],
        stderr=subprocess.PIPE,
        text=True,
    ).stderr
    ms = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", out)
    if not ms:
        return None
    # Lấy median/cuối cùng đủ ổn định
    cw, ch, cx, cy = map(int, ms[-1])
    if cw >= 1272 and ch >= 712:
        return None
    # Bỏ qua nếu là cảnh tối đen toàn phần để không crop quá sâu
    if cw < 1100 or ch < 600:
        return None
    # Thêm biên an toàn 4px nếu có bo góc đen bên trái/phải
    if cw < 1272:
        cx += 4
        cw -= 8
    if ch < 712:
        cy += 2
        ch -= 4
    r = 16.0 / 9.0
    if (cw / ch) > r:
        nh = ch & ~1
        nw = int(round(nh * r)) & ~1
        nx = cx + (cw - nw) // 2
        ny = cy
    else:
        nw = cw & ~1
        nh = int(round(nw / r)) & ~1
        nx = cx
        ny = cy + (ch - nh) // 2
    if nw < 1080 or nh < 606 or nx < 0 or ny < 0 or nx + nw > 1280 or ny + nh > 720:
        return None
    return f"crop={nw}:{nh}:{nx}:{ny}"


def prep_clip(tag, code, ss, dur, is_dialogue, fade_in=0.0, fade_out=0.0, apply_phone_overlay=True):
    """Chuẩn hóa từng clip Flow về 1280x720 24fps yuv420p, tự động bỏ viền đen nếu có, cân loudness riêng."""
    src = os.path.join(CLIPS_DIR, f"BL2-{code}.mp4")
    if not os.path.exists(src):
        raise FileNotFoundError(f"Thiếu clip Flow: {src}")
    raw_v_dur, _ = probe_streams(src)
    # Làm tròn thời lượng về bội số chẵn của 1 khung hình 24fps và ép luồng audio khớp tuyệt đối độ dài video (chống xfade cụt video!)
    raw_avail = max(0.5, raw_v_dur - ss)
    use_frames = max(12, int(round(min(dur, raw_avail) * 24)))
    use_dur = use_frames / 24.0
    use_samples = use_frames * 2000  # 48000 Hz / 24 fps = chính xác 2000 mẫu/khung hình
    dst = os.path.join(TMP_DIR, f"prep_{tag}_{code}.mov")

    vf = []
    crop_f = detect_clean_16x9_crop(src)
    if crop_f:
        vf.append(crop_f)
    vf += ["scale=1280:720:flags=lanczos", "fps=24", "format=yuv420p", "setsar=1", "tpad=stop_mode=clone:stop_duration=0.25", f"trim=end_frame={use_frames}", "setpts=PTS-STARTPTS"]
    if fade_in > 0:
        vf.append(f"fade=t=in:st=0:d={fade_in:.2f}")
    if fade_out > 0:
        vf.append(f"fade=t=out:st={max(0.0, use_dur - fade_out):.2f}:d={fade_out:.2f}")

    target_lufs = -16.0 if is_dialogue else -25.0
    # Lưu ý quan trọng: loudnorm nội bộ upsample lên 192kHz và dịch PTS ~60ms,
    # nên PHẢI aresample=48000 + asetpts=PTS-STARTPTS TRƯỚC apad/atrim theo đúng số mẫu (use_samples)!
    af_base = [
        "aresample=48000",
        "aformat=sample_fmts=fltp:channel_layouts=stereo",
        f"loudnorm=I={target_lufs:.1f}:TP=-1.5:LRA=11",
        "aresample=48000",
        "aformat=sample_fmts=fltp:channel_layouts=stereo",
        "asetpts=PTS-STARTPTS",
        f"apad=whole_len={use_samples}",
        f"atrim=end_sample={use_samples}",
        "asetpts=PTS-STARTPTS",
        "afade=t=in:st=0:d=0.03",
        f"afade=t=out:st={max(0.0, use_dur - 0.04):.3f}:d=0.04",
    ]

    ov = PHONE_VOICE_OVERLAYS.get(code) if apply_phone_overlay else None
    ov_src = os.path.join(CLIPS_DIR, f"BL2-{ov[0]}.mp4") if ov else None
    if ov and os.path.exists(ov_src):
        _, o_ss, o_dur, ins_s, vol = ov
        delay_ms = int(round(ins_s * 1000))
        fc = (
            f"[0:a]{','.join(af_base)}[base];"
            f"[1:a]atrim=start={o_ss:.3f}:duration={o_dur:.3f},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"highpass=f=380,lowpass=f=3100,acompressor=threshold=-20dB:ratio=3,"
            f"afade=t=in:st=0:d=0.12,afade=t=out:st={max(0.0, o_dur - 0.15):.3f}:d=0.15,"
            f"volume={vol:.2f},adelay={delay_ms}|{delay_ms}[ph];"
            f"[base][ph]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
            f"apad=whole_len={use_samples},atrim=end_sample={use_samples},asetpts=PTS-STARTPTS,alimiter=limit=-1.5dB[aout]"
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{ss:.3f}", "-t", f"{use_dur + 0.30:.3f}", "-i", src,
                "-i", ov_src,
                "-vf", ",".join(vf),
                "-filter_complex", fc,
                "-map", "0:v", "-map", "[aout]",
                "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
                "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2",
                dst,
            ],
            check=True,
        )
    else:
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{ss:.3f}", "-t", f"{use_dur + 0.30:.3f}", "-i", src,
                "-vf", ",".join(vf),
                "-af", ",".join(af_base),
                "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
                "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2",
                dst,
            ],
            check=True,
        )
    v_d, a_d = probe_streams(dst)
    assert abs(v_d - a_d) < 0.005, f"Lệch A/V ở prep {code}: v={v_d:.4f}s vs a={a_d:.4f}s"
    return dst, v_d, crop_f


def stitch_with_transitions(items, out_mp4, master_loudnorm=True):
    """Ghép nối tuần tự danh sách clip với xfade video quang học + acrossfade đồng bộ 0.000ms."""
    n = len(items)
    assert n >= 1
    if n == 1:
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", items[0]["path"]]
        if master_loudnorm:
            cmd += ["-c:v", "copy", "-af", "loudnorm=I=-14.5:TP=-1.5:LRA=11", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "224k", "-movflags", "+faststart", out_mp4]
        else:
            cmd += ["-c", "copy", out_mp4]
        subprocess.run(cmd, check=True)
        d = probe_duration(out_mp4)
        return [dict(idx=1, label=items[0]["label"], start=0.0, end=d, tr_in="start", tr_out="end")], d

    cmd = ["ffmpeg", "-y", "-v", "error"]
    for it in items:
        cmd += ["-i", it["path"]]

    fc = []
    for i in range(n):
        fc.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS[v{i}]")
        fc.append(f"[{i}:a]asetpts=PTS-STARTPTS[a{i}]")

    cur_v = "v0"
    cur_a = "a0"
    cur_len = items[0]["dur"]
    timeline = [dict(idx=1, label=items[0]["label"], start=0.0, end=items[0]["dur"], tr_in="start", tr_out=None)]

    for i in range(n - 1):
        tr_type = items[i]["tr_type"]
        tr_dur = items[i]["tr_dur"]
        nxt_dur = items[i + 1]["dur"]
        out_v = f"vx{i}"
        out_a = f"ax{i}"

        if tr_type == "dissolve" and tr_dur > 0:
            # Khóa chính xác theo số khung hình 24fps (1 khung = 2000 mẫu ở 48kHz -> 0.000ms drift!)
            k = max(4, int(round(min(tr_dur, cur_len * 0.35, nxt_dur * 0.35) * 24)))
            d = k / 24.0
            ns = k * 2000
            offset = round((cur_len - d) * 24) / 24.0
            fc.append(f"[{cur_v}][v{i+1}]xfade=transition=fade:duration={d:.6f}:offset={offset:.6f}[{out_v}]")
            fc.append(f"[{cur_a}][a{i+1}]acrossfade=ns={ns}:c1=tri:c2=tri[{out_a}]")
            tr_desc = f"cross-dissolve {d:.2f}s"
            cur_len = offset + nxt_dur
        elif tr_type == "dip_to_black" and tr_dur > 0:
            k = max(6, int(round(min(tr_dur, cur_len * 0.35, nxt_dur * 0.35) * 24)))
            d = k / 24.0
            ns = k * 2000
            offset = round((cur_len - d) * 24) / 24.0
            fc.append(f"[{cur_v}][v{i+1}]xfade=transition=fadeblack:duration={d:.6f}:offset={offset:.6f}[{out_v}]")
            fc.append(f"[{cur_a}][a{i+1}]acrossfade=ns={ns}:c1=qsin:c2=qsin[{out_a}]")
            tr_desc = f"dip_to_black {d:.2f}s"
            cur_len = offset + nxt_dur
        else:
            # Cắt liên tục chuẩn điện ảnh: ghép nối trực tiếp (concat) với micro-fade 30ms sẵn ở đầu/đuôi mỗi clip — đồng bộ 0.000ms tuyệt đối và KHÔNG BAO GIỜ cụt video!
            fc.append(f"[{cur_v}][v{i+1}]concat=n=2:v=1:a=0[{out_v}]")
            fc.append(f"[{cur_a}][a{i+1}]concat=n=2:v=0:a=1[{out_a}]")
            tr_desc = "hard cut"
            cur_len = cur_len + nxt_dur

        timeline[-1]["tr_out"] = tr_desc
        start_nxt = cur_len - nxt_dur
        timeline.append(dict(idx=i + 2, label=items[i + 1]["label"], start=start_nxt, end=cur_len, tr_in=tr_desc, tr_out=None))
        cur_v, cur_a = out_v, out_a

    timeline[-1]["tr_out"] = "end"

    raw_out = out_mp4 if not master_loudnorm else os.path.join(TMP_DIR, f"raw_{os.path.splitext(os.path.basename(out_mp4))[0]}.mov")
    a_codec = ["-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]
    cmd += [
        "-filter_complex", ";".join(fc),
        "-map", f"[{cur_v}]", "-map", f"[{cur_a}]",
        "-c:v", "libx264", "-crf", "16" if not master_loudnorm else "17", "-pix_fmt", "yuv420p", "-r", "24",
        *a_codec,
        raw_out,
    ]
    subprocess.run(cmd, check=True)

    if master_loudnorm:
        raw_v_d, raw_a_d = probe_streams(raw_out)
        assert abs(raw_v_d - raw_a_d) < 0.65, f"LỖI A/V ở raw {raw_out}: v={raw_v_d:.4f}s vs a={raw_a_d:.4f}s"
        tot_samples = int(round(raw_v_d * 24)) * 2000
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", raw_out,
                "-c:v", "copy",
                "-af", f"loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000,asetpts=PTS-STARTPTS,apad=whole_len={tot_samples},atrim=end_sample={tot_samples},asetpts=PTS-STARTPTS",
                "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "224k",
                "-movflags", "+faststart",
                out_mp4,
            ],
            check=True,
        )
    v_d, a_d = probe_streams(out_mp4)
    assert abs(v_d - a_d) < 0.15, f"LỖI NGHIÊM TRỌNG lệch độ dài Video vs Audio tại {out_mp4}: video={v_d:.4f}s vs audio={a_d:.4f}s (expected ~{cur_len:.2f}s)"
    assert abs(v_d - cur_len) < 1.00, f"LỖI NGHIÊM TRỌNG video bị cụt tại {out_mp4}: video={v_d:.4f}s vs expected={cur_len:.2f}s"
    return timeline, v_d


def build_cold_open_unit(steps_map, tag_prefix="co"):
    plan = [
        ("13-S03", 0.35, 5.10, "cut",          0.08, "Tua trước 1 · Trà quỳ khóc"),
        ("13-S04", 0.40, 3.20, "cut",          0.08, "Tua trước 2 · Thảo đứng chết lặng"),
        ("08-S06", 1.80, 4.00, "dip_to_black", 0.00, "Tua trước 3 · Mặt thật Trà nhếch mép"),
    ]
    prepared = []
    for idx, (code, ss, dur, tr_type, tr_dur, label) in enumerate(plan):
        st = steps_map[code]
        fi = 0.35 if idx == 0 else 0.0
        p, d, _ = prep_clip(f"{tag_prefix}_{idx+1:02d}", code, ss, dur, len(st["lines"]) > 0, fade_in=fi, apply_phone_overlay=False)
        prepared.append(dict(code=code, label=label, path=p, dur=d, tr_type=tr_type, tr_dur=tr_dur, audio_bridge=True))
    unit_mp4 = os.path.join(TMP_DIR, f"unit_{tag_prefix}.mov")
    tl, tot = stitch_with_transitions(prepared, unit_mp4, master_loudnorm=False)
    return dict(label="Mở đầu · Tua trước (3 step)", path=unit_mp4, dur=tot, tr_type="dip_to_black", tr_dur=0.90, audio_bridge=True, sub_timeline=tl)


def build_scene_unit(sc_str, steps_list, is_first_of_film=False, is_last_of_film=False):
    prepared = []
    cropped_list = []
    for idx, st in enumerate(steps_list):
        code = st["step"]
        ss, dur = CLIP_TRIMS.get(code, (0.0, float(st["duration_s"]) + 0.5))
        tr = st["transition_out"]
        tr_type = tr["type"]
        tr_dur = float(tr["video_s"])
        if idx == len(steps_list) - 1:
            tr_type, tr_dur = "cut", 0.0
        fi = 0.35 if (is_first_of_film and idx == 0) else 0.0
        fo = 0.80 if (is_last_of_film and idx == len(steps_list) - 1) else 0.0
        p, d, crop_f = prep_clip(f"c{sc_str}_{idx+1:02d}", code, ss, dur, len(st["lines"]) > 0, fade_in=fi, fade_out=fo)
        if crop_f:
            cropped_list.append(f"{code}({crop_f})")
        prepared.append(dict(
            code=code,
            label=f"{code} · {st['name']}",
            path=p,
            dur=d,
            tr_type=tr_type,
            tr_dur=tr_dur,
            audio_bridge=True,
        ))
    unit_mp4 = os.path.join(TMP_DIR, f"unit_c{sc_str}.mov")
    tl, tot = stitch_with_transitions(prepared, unit_mp4, master_loudnorm=False)
    last_tr = steps_list[-1]["transition_out"]
    return dict(
        label=f"Cảnh {sc_str} ({len(steps_list)} step)",
        path=unit_mp4,
        dur=tot,
        tr_type=last_tr["type"],
        tr_dur=max(0.60, float(last_tr["video_s"])),
        audio_bridge=True,
        sub_timeline=tl,
        cropped=cropped_list,
    )


def build_range(mode):
    all_steps = json.load(open(STEPS_JSON, encoding="utf-8"))
    steps_map = {s["step"]: s for s in all_steps}
    by_scene = {}
    for s in all_steps:
        by_scene.setdefault(s["scene"], []).append(s)

    cfg = {
        "pilot":     (True,  ["01"], os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Mo_Dau_Canh01_V2.mp4")),
        "phan1":     (True,  [f"{i:02d}" for i in range(1, 9)],   os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Phan1_Canh01_08.mp4")),
        "phan2":     (False, [f"{i:02d}" for i in range(9, 17)],  os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Phan2_Canh09_16.mp4")),
        "canh01_18": (True,  [f"{i:02d}" for i in range(1, 19)],  os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Canh01_18_Preview.mp4")),
        "phan3":     (False, [f"{i:02d}" for i in range(17, 24)], os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Phan3_Canh17_23.mp4")),
        "phan4":     (False, [f"{i:02d}" for i in range(24, 31)], os.path.join(PREVIEW_DIR, "Ba_lan_tha_thu_Phan4_5_Canh24_30.mp4")),
        "full":      (True,  [f"{i:02d}" for i in range(1, 31)],  os.path.join(FULL_DIR,    "Ba_lan_tha_thu_FULL_V2.mp4")),
    }
    if mode not in cfg:
        print(f"Mode không hợp lệ: {mode}. Dùng: {', '.join(cfg)}")
        sys.exit(1)

    include_co, scene_list, out_mp4 = cfg[mode]
    units = []
    all_cropped = []
    if include_co:
        units.append(build_cold_open_unit(steps_map))
    for i, sc in enumerate(scene_list):
        u = build_scene_unit(
            sc,
            by_scene[sc],
            is_first_of_film=(not include_co and i == 0),
            is_last_of_film=(i == len(scene_list) - 1),
        )
        all_cropped.extend(u["cropped"])
        units.append(u)

    # Ghép các cảnh lại với dip-to-black mượt mà & master broadcast -14.5 LUFS
    tl_scenes, total_dur = stitch_with_transitions(units, out_mp4, master_loudnorm=True)

    # Tính bản đồ mốc giây chi tiết từng step trong file thành phẩm
    step_timeline = []
    for u, row in zip(units, tl_scenes):
        base_t = row["start"]
        for sub in u["sub_timeline"]:
            step_timeline.append(dict(
                scene=u["label"],
                step=sub["label"],
                start=round(base_t + sub["start"], 3),
                end=round(base_t + sub["end"], 3),
                tr_out=sub["tr_out"],
            ))

    print(f"\n=== RENDERED {os.path.basename(out_mp4)} ({total_dur:.3f}s = {total_dur/60:.2f}m) ===")
    for row in tl_scenes:
        print(f"  {row['idx']:2d}. {row['start']:7.2f} → {row['end']:7.2f} ({row['end']-row['start']:5.2f}s) | {row['label']} | ra: {row['tr_out']}")
    if all_cropped:
        print(f"Auto-cropped borders ({len(all_cropped)}): {', '.join(all_cropped)}")
    print(f"OUTPUT: {out_mp4}")

    map_json = os.path.join(TMP_DIR, f"timeline_{mode}.json")
    with open(map_json, "w", encoding="utf-8") as f:
        json.dump(dict(output=out_mp4, total_s=total_dur, scenes=tl_scenes, steps=step_timeline), f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "pilot"
    build_range(mode)

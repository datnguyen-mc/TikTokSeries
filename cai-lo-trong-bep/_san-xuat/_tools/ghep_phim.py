#!/usr/bin/env python3
"""Ghép phim Cái Lò Trong Bếp (bản full 16:9 -16 LUFS + 8 shorts -14 LUFS) từ film/v1/picks.json.

Chạy từ thư mục TikTokSeries:
  python3 cai-lo-trong-bep/_san-xuat/_tools/ghep_phim.py all
  # hoặc từng bước: norm | full | shorts
"""
import array
import glob
import json
import math
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # _san-xuat
PROJ = os.path.dirname(ROOT)                      # cai-lo-trong-bep
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
NORM = os.path.join(FILM, "_norm")
os.makedirs(NORM, exist_ok=True)

W, H, FPS, SR = 1280, 720, 24, 48000

SHOTS_LIST = json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))
SHOTS = {x["shot"]: x for x in SHOTS_LIST}
PICKS = json.load(open(os.path.join(FILM, "picks.json"), encoding="utf-8"))

FONT_REG = "/Users/iseul-a/Documents/TikTokSeries/.production-skills/directing-stickman-videos/assets/fonts/NotoSans.ttf"
FONT_SERIF = "/System/Library/Fonts/Supplemental/Times New Roman.ttf"
FONT_SERIF_B = "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"
if not os.path.exists(FONT_REG):
    FONT_REG = FONT_SERIF

# Overlay chữ trên hình: V8 bỏ nhãn thời gian mở cảnh ("6 giờ 40 sáng"), chỉ giữ 2 bong bóng tin nhắn điện thoại nội truyện
OVERLAYS = {
    "05-17": ("Tin nhắn cũ · Liên: Để em", 1.0, 5.2, "bubble"),
    "08-23": ("Liên (hôm qua): Mẹ ơi, mai con dùng bếp tới trưa nha mẹ.", 0.6, 5.2, "bubble"),
}

# Các shot bị Flow tự bịa tiếng khi lẽ ra phải im để lồng tiếng điện thoại (VO)
# Map shot -> (clip nguồn lấy tiếng nền thực tế tự nhiên, vị trí bắt đầu, độ lớn dB)
MUTE_ORIG_AUDIO = {
    "04-09": ("04-01", 0.5, -14.0),  # nền hẻm ngoài hiên tự nhiên (tránh lặng tuyệt đối -120dB)
    "05-14": ("05-01", 0.5, -14.0),  # nền bếp bà Thu tự nhiên
    "11-04": ("11-01", 0.5, -14.0),  # nền bếp thuê buổi chiều tự nhiên
}

# Gợi ý 8 shorts theo QUY_TAC_SAN_XUAT.md
SHORTS_SPEC = [
    ("01_me-ban-cai-lo", "01-09", "01-22", "Mẹ bán cái lò của con hả?"),
    ("02_vo-em-dong-y-roi", "04-03", "04-15", "Vợ em đồng ý rồi"),
    ("03_em-hoi-anh-ba-lan", "06-19", "06-30", "Em hỏi anh ba lần từ sáng"),
    ("04_trai-trung-bay-lang", "07-06", "07-16", "Trái trứng cũng ra bảy lạng"),
    ("05_con-an-gi-chua", "08-13", "08-24", "Con ăn gì chưa?"),
    ("06_anh-noi-doi", "09-04", "09-13", "Anh nói dối"),
    ("07_me-xin-loi-con", "10-12", "10-18", "Mẹ xin lỗi con"),
    ("08_me-vo-duoc-khong", "11-08", "11-24", "Mẹ vô được không?"),
]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(" ".join(cmd[:8]) + " ...\n" + r.stderr[-800:])
    return r


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def bars(p, ss, d):
    """Tự đo viền đen trên/dưới (px trên khung 720p)."""
    n = 8
    r = subprocess.run([
        "ffmpeg", "-v", "error", "-ss", f"{ss}", "-t", f"{d}", "-i", p,
        "-vf", f"fps={n / max(d, 0.5):.3f},scale=320:180,format=gray",
        "-frames:v", str(n), "-f", "rawvideo", "-"
    ], capture_output=True)
    b = r.stdout
    frame_sz = 320 * 180
    k = len(b) // frame_sz
    if not k:
        return 0, 0

    def depth(from_bottom=False):
        hits = []
        for idx in range(k):
            base = idx * frame_sz
            t = 0
            while t < 36:
                row = (179 - t) if from_bottom else t
                off = base + row * 320
                if max(b[off:off + 320]) >= 20:
                    break
                t += 1
            if t >= 3:
                hits.append(t)
        return max(hits) if len(hits) >= max(1, round(0.4 * k)) else 0

    t = depth(False)
    bo = depth(True)
    if not (t and bo):
        return 0, 0
    return t * 4, bo * 4


def smart_cut(p, ss, cut, total, maxext=0.9):
    """Nới điểm cắt nhẹ nếu đang còn tiếng nói."""
    end = min(total - 0.04, ss + cut + maxext)
    if end <= ss + cut:
        return min(cut, total - ss - 0.04)
    r = subprocess.run([
        "ffmpeg", "-v", "error", "-ss", f"{ss}", "-to", f"{end}", "-i", p,
        "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"
    ], capture_output=True)
    a = array.array("h")
    a.frombytes(r.stdout[:len(r.stdout) - (len(r.stdout) % 2)])
    if len(a) < 1600:
        return min(cut, total - ss - 0.04)
    w = 800  # 50 ms
    db = []
    for i in range(0, len(a) - w, w):
        s2 = sum((x / 32768.0) ** 2 for x in a[i:i + w]) / w
        db.append(20.0 * math.log10(math.sqrt(s2) + 1e-9))
    sd = sorted(db)
    ref = sd[min(len(sd) - 1, int(0.9 * len(sd)))]
    thr = max(ref - 18.0, -45.0)
    i0 = int(round(cut / 0.05))
    if i0 >= len(db) or max(db[max(0, i0 - 2):i0 + 1]) <= thr:
        return min(cut, total - ss - 0.04)
    for j in range(i0, len(db)):
        if db[j] <= thr:
            return min(round(j * 0.05 + 0.05, 2), end - ss)
    return round(min(cut + maxext, end - ss), 2)


def loud(p, ss, d):
    r = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{d}",
        "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"
    ], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


def clip_path(code):
    entry = PICKS.get(code)
    if not entry or not entry.get("clip"):
        return None
    p = os.path.join(CLIPS, entry["clip"])
    return p if os.path.exists(p) else None


def norm_one(code):
    p = clip_path(code)
    assert p, f"Thiếu clip cho {code}"
    dst = os.path.join(NORM, f"{code}.mp4")
    meta_p = dst + ".json"

    entry = PICKS[code]
    s = SHOTS.get(code)
    is_speaking = bool(s and s["lines"])
    ss = float(entry.get("trim_start") or 0.0)
    total = duration(p)
    avail = max(0.5, total - ss - 0.04)
    if entry.get("trim_end"):
        plan_cut = min(float(entry["trim_end"]) - ss, avail)
    elif ss > 0:
        plan_cut = avail
    else:
        plan_cut = float(s["cut_s"] if s and s["cut_s"] else total)
    sig = [3, entry["clip"], ss, round(plan_cut, 3), OVERLAYS.get(code), MUTE_ORIG_AUDIO[code] if code in MUTE_ORIG_AUDIO else False]
    if entry.get("custom_crop"):
        sig.append(entry["custom_crop"])
    if os.path.exists(dst) and os.path.exists(meta_p):
        try:
            if json.load(open(meta_p)).get("sig") == sig:
                return f"{code} (cached)"
        except Exception:
            pass

    if entry.get("trim_end") or ss > 0:
        cut = min(plan_cut, avail)
    elif is_speaking:
        cut = smart_cut(p, ss, plan_cut, total)
    else:
        cut = min(plan_cut, avail)
    nfr = max(1, round(cut * FPS))
    cut = nfr / FPS

    t, bo = bars(p, ss, cut)
    vf = []
    if entry.get("custom_crop"):
        vf.append(entry["custom_crop"])
    elif t or bo:
        keep = (H - t - bo) / H - 0.01
        vf.append(
            f"crop=iw*{keep:.4f}:ih*{keep:.4f}:"
            f"iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - bo) / 2) / H - keep / 2:.4f}"
        )
    vf.append(f"scale={W}:{H},setsar=1,fps={FPS}")

    if code in OVERLAYS:
        txt, t0, t1, style = OVERLAYS[code]
        if style == "bottom_left":
            vf.append(
                f"drawtext=fontfile='{FONT_REG}':text='{esc(txt)}':fontsize=30:fontcolor=white@0.95:"
                f"x=56:y=h-88:box=1:boxcolor=black@0.45:boxborderw=14:enable='between(t,{t0},{t1})'"
            )
        else:
            vf.append(
                f"drawtext=fontfile='{FONT_REG}':text='{esc(txt)}':fontsize=26:fontcolor=white@0.96:"
                f"x=(w-text_w)/2:y=h-96:box=1:boxcolor=0x16221c@0.78:boxborderw=16:enable='between(t,{t0},{t1})'"
            )
    vf.append("format=yuv420p")

    if code in MUTE_ORIG_AUDIO:
        # Thay thoại bịa của Flow bằng nền phòng/hẻm tự nhiên rất êm (-36 LUFS) để nối VO không bị hẫng tiếng
        amb_code, amb_ss, _ = MUTE_ORIG_AUDIO[code]
        amb_p = clip_path(amb_code)
        if amb_p:
            amb_li = loud(amb_p, amb_ss, min(cut, max(1.0, duration(amb_p) - amb_ss - 0.1)))
            amb_g = 0.0 if amb_li < -60 else max(-24.0, min(6.0, -35.0 - amb_li))
            run([
                "ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-i", p,
                "-stream_loop", "-1", "-ss", f"{amb_ss}", "-i", amb_p,
                "-map", "0:v", "-map", "1:a",
                "-frames:v", str(nfr), "-vf", ",".join(vf),
                "-af", f"aresample={SR},volume={amb_g:.1f}dB,afade=t=in:st=0:d=0.05,afade=t=out:st={max(0, cut - 0.05):.3f}:d=0.05,apad,atrim=end_sample={nfr * SR // FPS}",
                "-t", f"{cut}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
                "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000", "-threads", "2",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
            ])
            json.dump({"sig": sig, "cut": cut, "crop": [t, bo]}, open(meta_p, "w"))
            return f"{code}: {cut:.2f}s amb={amb_code} crop={t}/{bo}"
        af = f"aresample={SR},volume=0.0,apad,atrim=end_sample={nfr * SR // FPS}"
    else:
        target = -19.0 if is_speaking else (-31.0 if (s and s.get("vo")) else -27.5)
        li = loud(p, ss, cut)
        gain = 0.0 if li < -60 else max(-16.0, min(10.0, target - li))
        af = (
            f"aresample={SR},volume={gain:.1f}dB,"
            f"afade=t=in:st=0:d=0.025,afade=t=out:st={max(0, cut - 0.035):.3f}:d=0.035,"
            f"apad,atrim=end_sample={nfr * SR // FPS}"
        )

    run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-i", p,
        "-frames:v", str(nfr), "-vf", ",".join(vf), "-af", af, "-t", f"{cut}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
        "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000", "-threads", "2",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
    ])
    json.dump({"sig": sig, "cut": cut, "crop": [t, bo]}, open(meta_p, "w"))
    return f"{code}: {cut:.2f}s crop={t}/{bo}"


def make_vo_phone_wav(audio_code):
    """Tách tiếng điện thoại từ 04-A1 / 05-A1 / 11-A1, lọc dải 300-3400 Hz."""
    src_p = clip_path(audio_code)
    assert src_p, f"Thiếu clip tiếng {audio_code}"
    out_wav = os.path.join(NORM, f"_vo_{audio_code}.wav")
    li = loud(src_p, 0.0, duration(src_p))
    gain = 0.0 if li < -60 else max(-12.0, min(12.0, -21.5 - li))
    run([
        "ffmpeg", "-y", "-v", "error", "-i", src_p, "-vn",
        "-af", f"highpass=f=300,lowpass=f=3400,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,volume={gain:.1f}dB,aresample={SR}",
        "-ac", "2", "-ar", str(SR), out_wav
    ])
    return out_wav


def build_vo_composite(name, shot_codes, audio_code, delay_s):
    """Ghép cụm shot dùng chung một đoạn tiếng điện thoại (VO) chạy xuyên cảnh (start_pts=0 tuyệt đối)."""
    vo_wav = make_vo_phone_wav(audio_code)
    lst = os.path.join(NORM, f"_list_{name}.txt")
    paths = [os.path.join(NORM, f"{c}.mp4") for c in shot_codes]
    open(lst, "w").writelines(f"file '{p}'\n" for p in paths)
    raw_v = os.path.join(NORM, f"_rawv_{name}.mp4")
    raw_a = os.path.join(NORM, f"_rawa_{name}.raw")
    mix_wav = os.path.join(NORM, f"_mixa_{name}.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
        "-an", "-c:v", "copy", "-video_track_timescale", "24000", raw_v
    ])
    nf = 0
    with open(raw_a, "wb") as fa:
        for p in paths:
            c_nf = int(run([
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p
            ]).stdout.strip())
            nf += c_nf
            fa.write(subprocess.run([
                "ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "2", "-ar", str(SR),
                "-af", f"apad,atrim=end_sample={c_nf * SR // FPS}", "-f", "s16le", "-"
            ], capture_output=True, check=True).stdout)
    delay_ms = int(round(delay_s * 1000))
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", raw_a, "-i", vo_wav,
        "-filter_complex",
        f"[1:a]adelay={delay_ms}|{delay_ms},apad[vo];"
        f"[0:a][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,apad,atrim=end_sample={nf * SR // FPS}[aout]",
        "-map", "[aout]", "-ar", str(SR), "-ac", "2", mix_wav
    ])
    out_mp4 = os.path.join(NORM, f"{name}.mp4")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_v, "-i", mix_wav,
        "-map", "0:v", "-map", "1:a", "-t", f"{nf / FPS:.6f}",
        "-c:v", "copy", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", out_mp4
    ])
    for tmp in (raw_v, raw_a, mix_wav):
        if os.path.exists(tmp):
            os.remove(tmp)
    print(f"VO composite {name}: {'+'.join(shot_codes)} + {audio_code}@{delay_s}s -> {duration(out_mp4):.3f}s ({nf} frames)")
    return out_mp4


def make_title_with_ding(fname, text, d=3.25, size=62, bold=True):
    """Tựa phim trên nền đen kèm tiếng 'ting' chuông lò nướng sắc gọn từ 03-19."""
    nfr = max(1, round(d * FPS))
    d = nfr / FPS
    dst = os.path.join(NORM, f"v3_{fname}")
    font = FONT_SERIF_B if bold else FONT_REG
    vf = (
        f"drawtext=fontfile='{font}':text='{esc(text)}':fontsize={size}:fontcolor=white:"
        f"x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.25,fade=t=out:st={max(0, d - 0.4):.3f}:d=0.4,format=yuv420p"
    )
    ding_src = clip_path("03-19")
    ding_wav = os.path.join(NORM, "_ding_0319.wav")
    if ding_src:
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", "2.15", "-t", "1.60", "-i", ding_src, "-vn",
            "-af", f"highpass=f=600,volume=8dB,afade=t=in:st=0:d=0.02,afade=t=out:st=1.25:d=0.35,adelay=100|100,apad,atrim=end_sample={nfr * SR // FPS},aresample={SR}",
            "-ac", "2", "-ar", str(SR), ding_wav
        ])
        run([
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
            "-i", ding_wav,
            "-frames:v", str(nfr), "-vf", vf, "-map", "0:v", "-map", "1:a", "-t", f"{d:.6f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
            "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
        ])
        if os.path.exists(ding_wav):
            os.remove(ding_wav)
        return dst
    return make_card(fname, text, d=d, size=size, bold=bold)


def build_cold_open():
    """Tạo đoạn Cold Open 18.5s móc thẳng vào cú sốc mở đầu (Phương án A, strict CFR -bf 0, start_pts=0)."""
    segs = []

    def cut_norm_seg(name, src_code, ss, dur_s, gain_db=0.0, mute=False):
        p = clip_path(src_code)
        assert p, f"Thiếu clip {src_code} cho Cold Open"
        nfr = max(1, round(dur_s * FPS))
        d = nfr / FPS
        dst = os.path.join(NORM, f"{name}.mp4")
        t, bo = bars(p, ss, d)
        vf = []
        cc = PICKS.get(src_code, {}).get("custom_crop")
        if cc:
            vf.append(cc)
        elif t or bo:
            keep = (H - t - bo) / H - 0.01
            vf.append(
                f"crop=iw*{keep:.4f}:ih*{keep:.4f}:"
                f"iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - bo) / 2) / H - keep / 2:.4f}"
            )
        vf.append(f"scale={W}:{H},setsar=1,fps={FPS},format=yuv420p")
        if mute:
            af = f"aresample={SR},volume=0.0,apad,atrim=end_sample={nfr * SR // FPS}"
        else:
            li = loud(p, ss, d)
            target = -19.0 + gain_db
            g = 0.0 if li < -60 else max(-16.0, min(10.0, target - li))
            af = (
                f"aresample={SR},volume={g:.1f}dB,"
                f"afade=t=in:st=0:d=0.025,afade=t=out:st={max(0, d - 0.035):.3f}:d=0.035,"
                f"apad,atrim=end_sample={nfr * SR // FPS}"
            )
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{ss:.3f}", "-i", p,
            "-frames:v", str(nfr), "-vf", ",".join(vf), "-af", af, "-t", f"{d:.6f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
            "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
        ])
        return dst, nfr

    # Beat 1 (2.0s): Bánh đang nở vàng trong lò bạc + 3 tiếng gõ cửa sắt phá vỡ sự yên ắng lúc 0.95s
    co1_v, nf1 = cut_norm_seg("_co1_base", "01-04", 0.0, 2.0, gain_db=-7.0)
    knock_src = clip_path("01-09")
    co1 = os.path.join(NORM, "_co_01.mp4")
    co1_mix = os.path.join(NORM, "_co1_mix.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", co1_v, "-ss", "3.15", "-t", "0.85", "-i", knock_src,
        "-filter_complex",
        f"[1:a]aresample={SR},highpass=f=120,volume=6dB,afade=t=in:st=0:d=0.02,afade=t=out:st=0.70:d=0.15,adelay=950|950,apad[kn];"
        f"[0:a]aresample={SR}[bg];[bg][kn]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,apad,atrim=end_sample={nf1 * SR // FPS}[aout]",
        "-map", "[aout]", "-ar", str(SR), "-ac", "2", co1_mix
    ])
    run([
        "ffmpeg", "-y", "-v", "error", "-i", co1_v, "-i", co1_mix,
        "-map", "0:v", "-map", "1:a", "-t", f"{nf1 / FPS:.6f}",
        "-c:v", "copy", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", co1
    ])
    os.remove(co1_mix)
    segs.append(co1)

    # Beat 2 (8.0s): Anh Tấn đứng ngoài cửa lưới với thước dây vàng: "Chị cho em hỏi lò nướng cô Thu bán..."
    co2, _ = cut_norm_seg("_co_02", "01-10", 0.0, 8.0)
    segs.append(co2)

    # Beat 3 (2.5s): Liên quay phắt lại nhìn chiếc lò đang đỏ đèn phía sau (01-14)
    co3, _ = cut_norm_seg("_co_03", "01-14", 2.2, 2.5, gain_db=-7.0)
    segs.append(co3)

    # Beat 4 (3.25s): Bấm mở điện thoại (04-09, 1.25s) -> mặt Liên sững lại (04-10, 2.0s) + loa điện thoại "Vợ em đồng ý rồi."
    co4a, nfa = cut_norm_seg("_co4a", "04-09", 2.0, 1.25, mute=True)
    co4b, nfb = cut_norm_seg("_co4b", "04-10", 2.5, 2.00, gain_db=-10.0)
    nf4 = nfa + nfb
    lst4 = os.path.join(NORM, "_list_co4.txt")
    open(lst4, "w").writelines([f"file '{co4a}'\n", f"file '{co4b}'\n"])
    raw4v = os.path.join(NORM, "_raw4v.mp4")
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst4,
        "-an", "-c:v", "copy", "-video_track_timescale", "24000", raw4v
    ])
    vo_src = clip_path("04-A1")
    amb_src = clip_path("04-01")
    amb_li = loud(amb_src, 0.5, 3.25)
    amb_g = 0.0 if amb_li < -60 else max(-24.0, min(6.0, -34.0 - amb_li))
    co4_wav = os.path.join(NORM, "_co4_mix.wav")
    run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", "2.85", "-t", "1.75", "-i", vo_src,
        "-stream_loop", "-1", "-ss", "0.5", "-i", amb_src,
        "-filter_complex",
        f"[0:a]highpass=f=300,lowpass=f=3400,acompressor=threshold=-20dB:ratio=3:attack=10:release=120,"
        f"volume=4dB,afade=t=in:st=0:d=0.03,afade=t=out:st=1.55:d=0.20,adelay=800|800,apad,aresample={SR}[vo];"
        f"[1:a]aresample={SR},atrim=duration={nf4/FPS:.6f},volume={amb_g:.1f}dB,afade=t=in:st=0:d=0.05,afade=t=out:st={nf4/FPS - 0.05:.3f}:d=0.05[bg];"
        f"[bg][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,apad,atrim=end_sample={nf4 * SR // FPS}[aout]",
        "-map", "[aout]", "-t", f"{nf4/FPS:.6f}", "-ac", "2", "-ar", str(SR), co4_wav
    ])
    co4 = os.path.join(NORM, "_co_04.mp4")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw4v, "-i", co4_wav,
        "-map", "0:v", "-map", "1:a", "-t", f"{nf4 / FPS:.6f}",
        "-c:v", "copy", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", co4
    ])
    for tmp in (raw4v, co4_wav):
        if os.path.exists(tmp):
            os.remove(tmp)
    segs.append(co4)

    # Beat 5 (2.75s): Liên hỏi gằn: "Mẹ bán cái lò của con hả?" (tự động dùng bản 01-18 mới nhất)
    co5, _ = cut_norm_seg("_co_05", "01-18", 0.0, 2.75)
    segs.append(co5)

    # V8: Bỏ thẻ chữ tựa phim CÁI LÒ TRONG BẾP — nối liền 1 mạch từ Cold Open thẳng vào Cảnh 01
    return segs


def apply_edge_fade(src_mp4, tag, fade_in=0.0, fade_out=0.0):
    """Tạo bản bọc chuyển tối mượt đầu/cuối ngay trên khung hình (giữ nguyên số khung CFR 24fps, 0 B-frame, không chèn khung đen tĩnh)."""
    nfr = int(run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", src_mp4
    ]).stdout.strip())
    d = nfr / FPS
    dst = os.path.join(NORM, f"_edge_{tag}.mp4")
    vf, af = [], []
    if fade_in > 0:
        vf.append(f"fade=t=in:st=0:d={fade_in:.3f}")
        af.append(f"afade=t=in:st=0:d={fade_in:.3f}")
    if fade_out > 0:
        st = max(0.0, d - fade_out)
        vf.append(f"fade=t=out:st={st:.3f}:d={fade_out:.3f}")
        af.append(f"afade=t=out:st={st:.3f}:d={fade_out:.3f}")
    vf.append("format=yuv420p")
    af.append(f"aresample={SR},apad,atrim=end_sample={nfr * SR // FPS}")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", src_mp4,
        "-frames:v", str(nfr), "-vf", ",".join(vf), "-af", ",".join(af), "-t", f"{d:.6f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
        "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
    ])
    return dst


def make_card(fname, text, d=2.2, size=48, bold=False):
    nfr = max(1, round(d * FPS))
    d = nfr / FPS
    dst = os.path.join(NORM, f"v2_{fname}")
    font = FONT_SERIF_B if bold else FONT_REG
    vf = (
        f"drawtext=fontfile='{font}':text='{esc(text)}':fontsize={size}:fontcolor=white:"
        f"x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.4,fade=t=out:st={max(0, d - 0.4):.3f}:d=0.4,format=yuv420p"
    )
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
        "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo",
        "-frames:v", str(nfr), "-vf", vf, "-af", f"atrim=end_sample={nfr * SR // FPS}", "-t", f"{d}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
        "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
    ])
    return dst


def make_black(d=0.5):
    nfr = max(1, round(d * FPS))
    d = nfr / FPS
    dst = os.path.join(NORM, f"v2_black_{nfr}.mp4")
    if not os.path.exists(dst):
        run([
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
            "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo",
            "-frames:v", str(nfr), "-af", f"atrim=end_sample={nfr * SR // FPS}", "-t", f"{d}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
            "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
        ])
    return dst


def concat_and_master(segs, out_mp4, target_lufs=-16.0):
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    tag = os.path.splitext(os.path.basename(out_mp4))[0]
    lst = os.path.join(NORM, f"_list_{tag}.txt")
    open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
    vtmp = os.path.join(NORM, f"_v_{tag}.mp4")
    araw = os.path.join(NORM, f"_a_{tag}.raw")
    anorm = os.path.join(NORM, f"_a_{tag}.wav")

    # Nối bitstream không giải mã lại (0 B-frame, strict CFR 24fps, timescale 24000 đồng nhất -> tuyệt đối không giật)
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
        "-an", "-c:v", "copy", "-video_track_timescale", "24000", vtmp
    ])
    expected_frames = 0
    with open(araw, "wb") as fa:
        for s_ in segs:
            nf = int(run([
                "ffprobe", "-v", "error", "-select_streams", "v:0",
                "-count_packets", "-show_entries", "stream=nb_read_packets",
                "-of", "csv=p=0", s_
            ]).stdout.strip())
            expected_frames += nf
            fa.write(subprocess.run([
                "ffmpeg", "-v", "error", "-i", s_, "-vn", "-ac", "2", "-ar", str(SR),
                "-af", f"apad,atrim=end_sample={nf * SR // FPS}", "-f", "s16le", "-"
            ], capture_output=True, check=True).stdout)
    actual_frames = int(run([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-count_packets", "-show_entries", "stream=nb_read_packets",
        "-of", "csv=p=0", vtmp
    ]).stdout.strip())
    if actual_frames != expected_frames:
        raise RuntimeError(f"LỖI ĐỒNG BỘ KHUNG HÌNH {tag}: video {actual_frames} != kỳ vọng {expected_frames}!")

    m = subprocess.run([
        "ffmpeg", "-hide_banner", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", araw,
        "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (
        f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:"
        f"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
        f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
        f"alimiter=limit=0.80:level=false,aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo"
    )
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2",
        "-channel_layout", "stereo", "-i", araw, "-af", ln, "-ar", str(SR), "-ac", "2", anorm
    ])
    run([
        "ffmpeg", "-y", "-v", "error", "-i", vtmp, "-i", anorm,
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "256k", "-t", f"{expected_frames / FPS:.6f}",
        "-movflags", "+faststart", out_mp4
    ])
    for tmp in (vtmp, araw, anorm):
        if os.path.exists(tmp):
            os.remove(tmp)
    d_out = duration(out_mp4)
    print(f"XONG {os.path.basename(out_mp4)}: {d_out:.1f}s ({int(d_out)//60:02d}:{int(d_out)%60:02d}) · {target_lufs} LUFS")
    return out_mp4


def cmd_norm():
    pic_codes = [s["shot"] for s in SHOTS_LIST if not s["audio_only"]]
    if PICKS.get("_EXTRA_10_24B", {}).get("clip"):
        pic_codes.append("_EXTRA_10_24B")
    print(f"Chuẩn hoá {len(pic_codes)} shot hình (4 luồng song song)...")
    done = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        for res in ex.map(norm_one, pic_codes):
            done += 1
            if done % 40 == 0 or done == len(pic_codes):
                print(f"  norm {done}/{len(pic_codes)} ({res})")
    build_vo_composite("_vo_c04", ["04-09", "04-10", "04-11"], "04-A1", 4.5)
    build_vo_composite("_vo_c05", ["05-14"], "05-A1", 0.4)
    build_vo_composite("_vo_c11", ["11-04", "11-05"], "11-A1", 1.0)


def build_sequence(start_code=None, end_code=None, include_cards=True):
    """Trả về danh sách đường dẫn segment đã chuẩn hoá theo đúng kịch bản, Cold Open & VO."""
    vo_replace = {
        "04-09": os.path.join(NORM, "_vo_c04.mp4"),
        "04-10": None,
        "04-11": None,
        "05-14": os.path.join(NORM, "_vo_c05.mp4"),
        "11-04": os.path.join(NORM, "_vo_c11.mp4"),
        "11-05": None,
    }
    pic_shots = [s for s in SHOTS_LIST if not s["audio_only"]]
    in_range = start_code is None
    segs = []
    last_sc = None

    # V10: Bỏ hoàn toàn phân cảnh giới thiệu mở đầu (Cold Open) và bỏ toàn bộ thẻ chữ chuyển cảnh + khung đen tĩnh.
    # Phim vào thẳng 01-01 liền 1 mạch từ đầu tới cuối; chỉ dùng fade mượt trực tiếp trên khung ở đầu/cuối phim và 2 bước nhảy ngày.
    full_edge_fades = {
        "01-01": (0.35, 0.0),   # Fade-in mở đầu phim trực tiếp vào hẻm sáng sớm (00:00)
        "09-27": (0.0, 0.35),   # Dip cuối Cảnh 09 trước bước nhảy chiều hôm sau
        "10-01": (0.35, 0.0),   # Mở mượt Cảnh 10 (Chiều hôm sau)
        "10-28": (0.0, 0.35),   # Dip cuối Cảnh 10 trước bước nhảy ba tuần sau
        "11-01": (0.35, 0.0),   # Mở mượt Cảnh 11 (Ba tuần sau)
        "11-24": (0.0, 0.85),   # Fade-out mượt kết phim (không chèn màn đen thừa)
    }

    for s in pic_shots:
        code = s["shot"]
        sc = s["scene"]
        if start_code and code == start_code:
            in_range = True
        if not in_range:
            continue
        if PICKS.get(code, {}).get("skip"):
            if end_code and code == end_code:
                break
            continue

        if code in vo_replace:
            rep = vo_replace[code]
            if rep is not None:
                segs.append(rep)
        else:
            seg_p = os.path.join(NORM, f"{code}.mp4")
            if include_cards and start_code is None and code in full_edge_fades:
                fi, fo = full_edge_fades[code]
                seg_p = apply_edge_fade(seg_p, code, fade_in=fi, fade_out=fo)
            segs.append(seg_p)

        # Chèn clip nối đẹp khiêng lò lên xe đẩy giữa 10-24 và 10-25
        if code == "10-24" and PICKS.get("_EXTRA_10_24B", {}).get("clip"):
            segs.append(os.path.join(NORM, "_EXTRA_10_24B.mp4"))

        last_sc = sc
        if end_code and code == end_code:
            break

    return segs


def cmd_preview_opening():
    """Xuất nhanh bản xem trước 1 phút 45 giây mở đầu (Cold Open + Tựa phim + toàn bộ Cảnh 01 nén nhịp)."""
    segs = build_sequence(start_code=None, end_code="01-22", include_cards=True)
    out = os.path.join(FILM, "review", "preview_opening_A.mp4")
    concat_and_master(segs, out, target_lufs=-16.0)


def cmd_full():
    segs = build_sequence(include_cards=True)
    out = os.path.join(PROJ, "phim", "full", "Cai_Lo_Trong_Bep_FULL.mp4")
    concat_and_master(segs, out, target_lufs=-16.0)


def cmd_shorts():
    out_dir = os.path.join(PROJ, "phim", "shorts")
    os.makedirs(out_dir, exist_ok=True)
    for slug, c0, c1, title in SHORTS_SPEC:
        segs = build_sequence(start_code=c0, end_code=c1, include_cards=False)
        out = os.path.join(out_dir, f"{slug}.mp4")
        concat_and_master(segs, out, target_lufs=-14.0)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "norm"):
        cmd_norm()
    if mode == "preview_opening":
        cmd_norm()
        cmd_preview_opening()
    if mode in ("all", "full"):
        cmd_full()
    if mode in ("all", "shorts"):
        cmd_shorts()

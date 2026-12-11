#!/usr/bin/env python3
"""Ghép phim Trả Chồng Về Nơi Sản Xuất từ các bản đã chọn (film/v1/picks.json) hoặc tên file TC1_<shot>_*.mp4.

Chạy từ thư mục TikTokSeries:
  python3 tra-chong-ve-noi-san-xuat/_san-xuat/_tools/ghep_phim.py norm     # chuẩn hoá từng shot; chạy tới khi "còn 0"
  python3 tra-chong-ve-noi-san-xuat/_san-xuat/_tools/ghep_phim.py concat   # nối thành bản FULL hoặc bản dựng thử

Đủ mọi shot  -> tra-chong-ve-noi-san-xuat/phim/full/Tra_Chong_Ve_Noi_San_Xuat_FULL.mp4
Còn thiếu    -> _san-xuat/film/v1/dung-thu/TC1_dungthu.mp4 (ghép mọi shot đã có, in danh sách shot thiếu)
"""
import array
import glob
import json
import math
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROJ = os.path.dirname(ROOT)
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
NORM = os.path.join(FILM, "_norm")
os.makedirs(NORM, exist_ok=True)

W, H, FPS, SR = 1280, 720, 24, 48000
SHOTS = {x["shot"]: x for x in json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))}
PICKS_PATH = os.path.join(FILM, "picks.json")
PICKS = json.load(open(PICKS_PATH, encoding="utf-8")) if os.path.exists(PICKS_PATH) else {}

TITLE = "TRẢ CHỒNG VỀ NƠI SẢN XUẤT"
END_CARD = "Ví mới bị giật. Chồng thì tự đi."

# Tua trước 8 giây (không tốn tín dụng tạo thêm): 28-01 → 03-07 → 03-10 → 26-09 → màn đen "Bảy ngày trước"
COLD_OPEN = [("28-01", 0.4, 2.6), ("03-07", 0.5, 1.8), ("03-10", 0.4, 1.8), ("26-09", 0.5, 1.8)]

# Thẻ thời gian theo CAU_CHUYEN.md
CARDS = {
    "03-01": "NGÀY 1 · Chủ nhật",
    "06-01": "NGÀY 2 · Thứ Hai",
    "07-01": "Còn năm ngày.",
    "08-01": "NGÀY 3 · Thứ Ba",
    "11-01": "NGÀY 4 · Thứ Tư",
    "16-01": "NGÀY 5 · Thứ Năm",
    "20-01": "NGÀY 6 · Thứ Sáu",
    "24-01": "NGÀY 7 · Thứ Bảy",
    "30-01": "MỘT THÁNG SAU",
}

# Giới thiệu nhân vật lần đầu xuất hiện
NAMES = {
    "01-02": "Ánh · 36 tuổi, trưởng Hội Chị Em",
    "01-03": "Cô Loan · 58 tuổi, nguyên phát thanh viên loa phường",
    "01-09": "Bơ · 21 tuổi, chị em danh dự",
    "01-14": "Hân · 27 tuổi, cô giáo mầm non",
    "02-01": "Vinh · 40 tuổi, thầy dạy lái xe, chồng Ánh",
    "02-05": "Bà Sinh · 64 tuổi, mẹ chồng Ánh",
    "19-03": "Trâm · 25 tuổi, học viên khóa mới",
    "27-01": "Bà Thơm · 60 tuổi, mẹ Hân",
}

EDIT = {
    "02-03": {"crop_pct": 0.03},                         # cắt sạch viền bo góc phim 16mm
    "02-06": {"crop_pct": 0.03},                         # cắt sạch viền bo góc
    "02-12": {"mute": True, "cut": 1.15, "nosmart": True},  # tắt tiếng Anh hallucinated & cắt trước lúc mở miệng (chờ tạo lại)
    "02-13": {"af_extra": "lowpass=f=450,volume=-22dB"}, # triệt tiếng còi ấm nước rít chói, giữ nền bếp ấm
    "03-05": {"crop_pct": 0.035},                        # cắt sạch viền bo góc & lỗ phim hai mép
    "03-08": {"crop_pct": 0.035},                        # cắt sạch viền bo góc & lỗ phim hai mép
    "04-03": {"crop_pct": 0.035},                        # cắt sạch viền bo góc & lỗ phim hai mép
    "04-08": {"hflip": True, "crop_pct": 0.035},         # sửa đảo trục 180° với 04-07 + cắt viền bo góc
    "05-09": {"crop_pct": 0.035},                        # cắt sạch viền bo góc & lỗ phim hai mép
    "06-06": {"blur": [900, 610, 180, 110]},             # làm mờ thẻ chữ "Hân" trên góc bàn
    "07-05": {"ss": 0.25},                               # cắt 0.25s viền đen bo góc đầu khung
    "07-08": {"ss": 0.25, "crop_pct": 0.03},             # cắt 0.25s viền đen đầu khung + bo góc mờ
    "08-05": {"hflip": True},                            # sửa đảo trục 180° với 08-01 (Bơ trái, Ánh phải)
}
CUT_SHOTS = set()
BLACK_BETWEEN_SCENES = 0.5


def _font(names):
    for n in names:
        for d in ("/usr/share/fonts", "/System/Library/Fonts", "/Library/Fonts"):
            g = glob.glob(f"{d}/**/{n}", recursive=True)
            if g:
                return g[0]
    return None


FONT = _font(["DejaVuSerif.ttf", "Times New Roman.ttf", "Georgia.ttf", "Arial.ttf"])
FONT_B = _font(["DejaVuSerif-Bold.ttf", "Times New Roman Bold.ttf", "Georgia Bold.ttf", "Arial Bold.ttf"]) or FONT


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(" ".join(cmd[:6]) + " ...\n" + r.stderr[-600:])
    return r


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")


def src(c):
    if c in PICKS:
        h = PICKS[c]
        for pat in (f"TC1_{c}_{h}.mp4", f"TC1-{c}_{h}.mp4", h):
            p = os.path.join(CLIPS, pat)
            if os.path.exists(p):
                return p
    matches = sorted(glob.glob(os.path.join(CLIPS, f"*{c}*.mp4")))
    return matches[0] if matches else None


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def bars(p, ss, d):
    """Phát hiện viền đen trên/dưới (px trên khung 720) bằng thuần Python stdlib + ffmpeg."""
    n = 10
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{ss}", "-t", f"{d}", "-i", p,
         "-vf", f"fps={n / max(d, 0.5):.3f},scale=320:180,format=gray", "-frames:v", str(n), "-f", "rawvideo", "-"],
        capture_output=True,
    )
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
            while t < 40:
                row = (179 - t) if from_bottom else t
                row_slice = b[base + row * 320 : base + (row + 1) * 320]
                if max(row_slice) >= 22:
                    break
                t += 1
            if t >= 3:
                hits.append(t)
        return max(hits) if len(hits) >= max(1, round(0.3 * k)) else 0

    t = depth(False)
    bo = depth(True)
    return (t * 4, bo * 4) if (t and bo) else (0, 0)


def smart_cut(p, ss, cut, total, has_lines=False):
    """Không bao giờ cắt cụt thoại thật: đo phong bì âm thanh thực tế trên toàn clip để giữ trọn câu nói + 0.35s thở."""
    avail = max(0.5, total - ss - 0.04)
    if not has_lines:
        return min(cut, avail)
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True,
    )
    raw = r.stdout
    if len(raw) < 3200:
        return avail
    samples = array.array("h")
    samples.frombytes(raw[: len(raw) - (len(raw) % 2)])
    w = 1600  # 100 ms
    db = []
    for i in range(0, len(samples) - w, w):
        chunk = samples[i : i + w]
        sq = sum((x / 32768.0) ** 2 for x in chunk) / w
        db.append(20.0 * math.log10(math.sqrt(sq) + 1e-9))
    if not db:
        return avail
    s_db = sorted(db)
    p90 = s_db[min(len(s_db) - 1, int(0.9 * len(s_db)))]
    p20 = s_db[min(len(s_db) - 1, int(0.2 * len(s_db)))]
    thr = max(p20 + 7.5, p90 - 15.0, -40.0)
    active = [i * 0.1 for i, val in enumerate(db) if val > thr]
    if not active:
        return min(max(cut, avail), avail)
    need = active[-1] + 0.45
    return min(max(cut, need), avail)


def loud(p, ss, d):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{d}", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"],
        capture_output=True,
        text=True,
    )
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


def plan():
    order = [c for c in SHOTS if c not in CUT_SHOTS]
    # Sửa thứ tự dựng Cảnh 03 theo đúng mạch thoại clip thực tế:
    # 03-03 (vợ cũ chưa dọn đi) -> 03-05 (Cô Loan: Vợ cũ bám dai hả?) -> 03-08 (đặt dây buộc tóc) -> 03-04 (số lạ nhắn số hội) -> 03-06 (đưa điện thoại)
    for target, before in [("03-05", "03-04"), ("03-08", "03-04")]:
        if target in order and before in order:
            order.remove(target)
            order.insert(order.index(before), target)
    # Sửa thứ tự dựng Cảnh 05 theo đúng mạch thoại clip thực tế:
    # 05-03 (Ánh: Đơn mới khó quá anh...) -> 05-02 (Vinh: Loại ấy em đừng theo điện thoại. Theo thói quen.) -> 05-04 (Ai cũng có một thói quen...)
    if "05-03" in order and "05-02" in order:
        order.remove("05-03")
        order.insert(order.index("05-02"), "05-03")
    return order


VER = 3


def key(c, ss, d, name):
    return [VER, src(c), EDIT.get(c, {}), ss, d, name]


def stale(c, ss, d, name, tag):
    j = os.path.join(NORM, f"{c}{tag}.mp4.json")
    try:
        return json.load(open(j)).get("key") != json.loads(json.dumps(key(c, ss, d, name)))
    except Exception:
        return True


def norm_one(c, ss=None, d=None, name="", tag=""):
    k0 = key(c, ss, d, name)
    p = src(c)
    s = SHOTS[c]
    e = EDIT.get(c, {})
    total = duration(p)
    ss = e.get("ss", 0.0) if ss is None else ss
    cut = e.get("cut", s["cut_s"]) if d is None else d
    if d is None and not e.get("nosmart"):
        cut = smart_cut(p, ss, cut, total, has_lines=bool(s["lines"]))
    cut = min(cut, total - ss - 0.04)
    nfr = max(1, round(cut * FPS))
    cut = nfr / FPS
    t, b = bars(p, ss, cut)
    vf = []
    if t or b:
        keep = (H - t - b) / H - 0.01
        vf.append(f"crop=iw*{keep:.4f}:ih*{keep:.4f}:iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - b) / 2) / H - keep / 2:.4f}")
    if e.get("crop_pct"):
        cp = e["crop_pct"]
        keep = 1.0 - 2.0 * cp
        vf.append(f"crop=iw*{keep:.4f}:ih*{keep:.4f}:iw*{cp:.4f}:ih*{cp:.4f}")
    vf.append(f"scale={W}:{H},setsar=1,fps={FPS}")
    if e.get("hflip"):
        vf.append("hflip")
    if "blur" in e:
        x, y, w, h = e["blur"]
        vf = [",".join(vf) + f",split[m][b];[b]crop={w}:{h}:{x}:{y},boxblur=12:2[bb];[m][bb]overlay={x}:{y}"]
    if "grade" in e:
        vf.append(e["grade"])
    if name and FONT:
        vf.append(
            f"drawtext=fontfile={FONT}:text='{esc(name)}':fontsize=30:fontcolor=white:x=60:y=h-110:"
            f"box=1:boxcolor=black@0.45:boxborderw=14:enable='between(t,0.4,3.4)'"
        )
    vf.append("format=yuv420p")
    target = -19.0 if s["lines"] else -27.0
    li = loud(p, ss, cut)
    gain = 0.0 if li < -60 else max(-15.0, min(10.0, target - li))
    if e.get("mute"):
        af = f"aresample={SR},volume=0,apad,atrim=end_sample={nfr * SR // FPS}"
    else:
        af_parts = [f"aresample={SR}", f"volume={gain:.1f}dB"]
        if e.get("af_extra"):
            af_parts.append(e["af_extra"])
        af_parts += [
            "afade=t=in:st=0:d=0.03",
            f"afade=t=out:st={max(0, cut - 0.04):.3f}:d=0.04",
            "apad",
            f"atrim=end_sample={nfr * SR // FPS}",
        ]
        af = ",".join(af_parts)
    dst = os.path.join(NORM, f"{c}{tag}.mp4")
    run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-i", p, "-frames:v", str(nfr), "-vf", ",".join(vf),
        "-af", af, "-t", f"{cut}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
        "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000", "-threads", "2",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst,
    ])
    json.dump({"key": k0, "cut": cut, "nfr": nfr, "plan": s["cut_s"], "crop": [t, b], "gain": round(gain, 1), "lufs_in": li}, open(dst + ".json", "w"))
    return f"{c}{tag} cut={cut:.2f} (plan {s['cut_s']}) bars={t}/{b} gain={gain:+.1f}dB"


def card(fname, text, d=2.4, size=44, bold=False):
    nfr = max(1, round(d * FPS))
    d = nfr / FPS
    dst = os.path.join(NORM, f"v{VER}_{fname}")
    if os.path.exists(dst):
        return dst
    fnt = FONT_B if bold else FONT
    vf = (
        f"drawtext=fontfile={fnt}:text='{esc(text)}':fontsize={size}:fontcolor=white:"
        f"x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.4,fade=t=out:st={max(0, d - 0.4):.3f}:d=0.4,format=yuv420p"
    )
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
        "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-frames:v", str(nfr), "-vf", vf,
        "-af", f"atrim=end_sample={nfr * SR // FPS}", "-t", f"{d}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
        "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst,
    ])
    return dst


def black(d=BLACK_BETWEEN_SCENES):
    nfr = max(1, round(d * FPS))
    d = nfr / FPS
    dst = os.path.join(NORM, f"v{VER}_black_{nfr}.mp4")
    if not os.path.exists(dst):
        run([
            "ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
            "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-frames:v", str(nfr),
            "-af", f"atrim=end_sample={nfr * SR // FPS}", "-t", f"{d}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-bf", "0",
            "-r", str(FPS), "-fps_mode", "cfr", "-video_track_timescale", "24000",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst,
        ])
    return dst


def jobs():
    js = []
    names_left = dict(NAMES)
    for c in plan():
        if src(c):
            js.append((c, None, None, names_left.pop(c, ""), ""))
    if all(src(c) for c, _, _ in COLD_OPEN):
        js += [(c, ss, d, "", "_cold") for c, ss, d in COLD_OPEN]
    return js


def norm(budget=180):
    t0 = time.time()
    todo = [j for j in jobs() if stale(*j)]
    done = []
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: norm_one(*j) if time.time() - t0 < budget else None, todo):
            if r:
                done.append(r)
                print(r)
    left = sum(1 for j in jobs() if stale(*j))
    miss = [c for c in plan() if not src(c)]
    print(f"xong {len(done)} shot, còn {left}" + (f" · thiếu {len(miss)} shot: {' '.join(miss[:30])}{' …' if len(miss) > 30 else ''}" if miss else ""))


def concat():
    miss = [c for c in plan() if not src(c)]
    full = not miss
    segs = []
    if all(src(c) for c, _, _ in COLD_OPEN):
        segs += [os.path.join(NORM, f"{c}_cold.mp4") for c, _, _ in COLD_OPEN] + [black(0.8)]
        segs.append(card("_card_bayngaytruoc.mp4", "Bảy ngày trước", d=2.0))
    segs.append(card("_title.mp4", TITLE, d=3.2, size=58, bold=True))
    last_sc = None
    pending_cards = dict(CARDS)
    for c in plan():
        sc = c[:2]
        if not src(c):
            continue
        if last_sc and sc != last_sc:
            segs.append(black())
        for k in sorted(list(pending_cards)):
            if k <= c:
                segs.append(card(f"_card_{k}.mp4", pending_cards.pop(k)))
        segs.append(os.path.join(NORM, f"{c}.mp4"))
        last_sc = sc
    segs += [black(1.0), card("_end_card.mp4", END_CARD, d=3.5, size=42, bold=False)]
    for s_ in segs:
        if not os.path.exists(s_):
            sys.exit(f"Chưa chuẩn hoá: {s_} — chạy 'norm' trước")
    out = os.path.join(PROJ, "phim", "full", "Tra_Chong_Ve_Noi_San_Xuat_FULL.mp4") if full else os.path.join(FILM, "dung-thu", "TC1_dungthu.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    lst = os.path.join(NORM, "list.txt")
    open(lst, "w").writelines(f"file '{s_}'\n" for s_ in segs)
    vtmp = os.path.join(NORM, "_v.mp4")
    araw = os.path.join(NORM, "_a.raw")
    anorm = os.path.join(NORM, "_a.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-an",
        "-c:v", "copy", "-video_track_timescale", "24000", vtmp,
    ])
    expected_frames = 0
    with open(araw, "wb") as fa:
        for s_ in segs:
            nf = int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", s_]).stdout.strip())
            expected_frames += nf
            fa.write(subprocess.run(["ffmpeg", "-v", "error", "-i", s_, "-vn", "-ac", "2", "-ar", str(SR), "-af", f"apad,atrim=end_sample={nf * SR // FPS}", "-f", "s16le", "-"], capture_output=True).stdout)
    actual_frames = int(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", vtmp]).stdout.strip())
    if actual_frames != expected_frames:
        raise RuntimeError(f"LỖI ĐỒNG BỘ KHUNG HÌNH: video có {actual_frames} frame ≠ kỳ vọng {expected_frames} frame (lệch {(actual_frames - expected_frames)/FPS:+.3f}s)!")
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", araw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{") : m.rindex("}") + 1])
    ln = (
        f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
        f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.84:level=false,aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo"
    )
    run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-channel_layout", "stereo", "-i", araw, "-af", ln, "-ar", str(SR), "-ac", "2", anorm])
    v_dur, a_dur = duration(vtmp), duration(anorm)
    if abs(v_dur - a_dur) > 0.05:
        raise RuntimeError(f"LỖI ĐỒNG BỘ A/V: video {v_dur:.3f}s ≠ audio {a_dur:.3f}s!")
    run(["ffmpeg", "-y", "-v", "error", "-i", vtmp, "-i", anorm, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out])
    print(("Xong bản FULL: " if full else "Xong bản dựng thử (còn thiếu shot): ") + out, f"· {len(segs)} đoạn · {actual_frames} frame · {duration(out):.2f} s (A/V diff {abs(v_dur-a_dur)*1000:.1f} ms)")
    if miss:
        print("Thiếu:", " ".join(miss))


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("norm", "concat"):
        sys.exit("Dùng: python3 ghep_phim.py norm | concat")
    {"norm": norm, "concat": concat}[sys.argv[1]]()

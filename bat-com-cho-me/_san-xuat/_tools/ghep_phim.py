#!/usr/bin/env python3
"""Ghép phim Bát Cơm Chờ Mẹ từ các bản đã chọn (film/v1/picks.json), áp các quyết định dựng rút ra từ review QC.

Chạy từ thư mục TikTokSeries:
  python3 bat-com-cho-me/_san-xuat/_tools/ghep_phim.py norm     # chuẩn hoá từng shot; chạy lại tới khi báo "còn 0"
  python3 bat-com-cho-me/_san-xuat/_tools/ghep_phim.py concat   # nối thành phim

Đủ mọi shot  -> bat-com-cho-me/phim/full/Bat_Com_Cho_Me_FULL.mp4
Còn thiếu    -> _san-xuat/film/v1/dung-thu/BCM_dungthu.mp4 (bỏ qua shot thiếu, in danh sách thiếu)

Mỗi shot được:
  - cắt bỏ viền đen nếu có (tự đo, kể cả viền chỉ xuất hiện một đoạn) để khung không nhảy;
  - cắt đúng độ dài dựng, nhưng nếu tại điểm cắt vẫn còn tiếng thì nới tới chỗ lặng gần nhất (tối đa +1 s);
  - cân mức âm từng shot (thoại -19 LUFS, không thoại -27 LUFS) và fade 30-40 ms hai đầu để không lụp bụp;
  - áp chỉnh riêng trong EDIT (chọn đoạn, làm mờ vùng chữ, chỉnh màu cho khớp bối cảnh).
Cả phim chuẩn hoá hai lượt -16 LUFS / -1,5 dBTP.
"""
import json, os, sys, time, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # _san-xuat
PROJ = os.path.dirname(ROOT)                      # bat-com-cho-me
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
NORM = os.path.join(FILM, "_norm"); os.makedirs(NORM, exist_ok=True)
W, H, FPS, SR = 1280, 720, 24, 48000

SHOTS = {x["shot"]: x for x in json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))}
PICKS = json.load(open(os.path.join(FILM, "picks.json"), encoding="utf-8"))

TITLE = "BÁT CƠM CHỜ MẸ"
# Tua trước 8 giây (CAU_CHUYEN): (shot, giây bắt đầu, độ dài). Chỉ dùng khi đã có đủ cả ba shot.
COLD_OPEN = [("13-03", 0.5, 3.0), ("13-04", 0.5, 2.5), ("13-09", 0.5, 2.5)]
# Thẻ chữ thời gian/nơi chốn, đặt trước shot đầu tiên có mặt của mỗi mục (theo trục thời gian trong CAU_CHUYEN)
CARDS = {
    "01-01": "Tối thứ Năm, giữa tháng Mười",
    "02-01": "Chiều thứ Sáu · Tiệm cầm đồ thị trấn",
    "03-01": "Sáng thứ Bảy",
    "04-01": "Trưa thứ Bảy",
    "05-01": "Khuya thứ Tư tuần sau",
    "06-01": "Tối thứ Bảy, đầu tháng Mười Một",
    "07-01": "Khuya cùng đêm",
    "08-01": "Giữa tháng Mười Một",
    "09-01": "Tối cùng ngày · Tiệm cầm đồ",
    "10-01": "Chiều thứ Sáu, cuối tháng Mười Một",
    "11-01": "Tối thứ Năm · Một công trường ở Hà Nội",
    "12-01": "Đầu tháng Chạp",
    "13-01": "Đêm 12 tháng Chạp",
    "14-01": "Rạng sáng 13 tháng Chạp · Trạm y tế xã",
    "15-01": "Chiều 13 tháng Chạp",
    "16-01": "Sáng rằm tháng Chạp",
    "17-01": "Tối rằm tháng Chạp",
    "18-01": "Ba tháng sau · Mùa hoa gạo",
}
# Tên nhân vật ở lần xuất hiện đầu
NAMES = {
    "01-02": "Na · 12 tuổi, học lớp 7",
    "01-04": "Bin · 6 tuổi, em trai Na",
    "01-06": "Chị Huệ · mẹ của Na và Bin",
    "01-08": "Bà Tư Liên · chủ chiếu bài trong xóm",
    "01-09": "Long · chủ tiệm cầm đồ thị trấn",
    "03-01": "Anh Thật · thợ xây, cuối tuần mới về",
    "04-01": "Bà Sáu · mẹ anh Thật, nhà sát vách",
}
# Chỉnh riêng từng shot (rút ra từ REVIEW_QC_canh01-03.md)
#   ss: giây bắt đầu trong clip · cut: độ dài dùng (ghi đè cut_s) · nosmart: không nới điểm cắt
#   blur: [x, y, w, h] vùng làm mờ (toạ độ khung 1280x720) · grade: bộ lọc màu thêm vào
EDIT = {
    "01-06": {"cut": 3.3},
    "01-11": {"ss": 4.0, "cut": 2.0},             # tạm dùng 2 giây cuối (lồng bàn ngả xanh) tới khi có bản tạo lại
    "02-06": {"cut": 3.0, "nosmart": True, "blur": [600, 100, 170, 110]},
    "03-06": {"grade": "eq=saturation=0.82:contrast=0.94:brightness=0.02,colortemperature=temperature=6300"},
    "04-01": {"cut": 3.6},                      # câu gọi có thể kéo tới 3,5 s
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


FONT = _font(["DejaVuSerif.ttf", "Times New Roman.ttf", "Georgia.ttf"])
FONT_B = _font(["DejaVuSerif-Bold.ttf", "Times New Roman Bold.ttf", "Georgia Bold.ttf"]) or FONT


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(" ".join(cmd[:6]) + " ...\n" + r.stderr[-600:])
    return r


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")


def src(c):
    h = PICKS.get(c)
    p = os.path.join(CLIPS, f"BCM_{c}_{h}.mp4") if h else None
    return p if p and os.path.exists(p) else None


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def bars(p, ss, d):
    """Viền đen trên/dưới (px trên khung 720). Có viền ở >= 30 % số khung mẫu thì cắt cho cả shot, để khung không nhảy."""
    n = 10
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-t", f"{d}", "-i", p, "-vf", f"fps={n / max(d, 0.5):.3f},scale=320:180,format=gray",
                        "-frames:v", str(n), "-f", "rawvideo", "-"], capture_output=True)
    b = np.frombuffer(r.stdout, np.uint8)
    k = len(b) // (320 * 180)
    if not k:
        return 0, 0
    fr = b[:k * 57600].reshape(k, 180, 320)
    def depth(rows):
        out = []
        for f in fr:
            t = 0
            while t < 40 and f[rows(t)].max() < 22:
                t += 1
            out.append(t)
        out = np.array(out)
        hit = out[out >= 3]
        return int(hit.max()) if len(hit) >= max(1, round(0.3 * k)) else 0
    t = depth(lambda i: i); bo = depth(lambda i: 179 - i)
    if not (t and bo):          # viền một phía: thường là cảnh tối, không cắt
        return 0, 0
    return t * 4, bo * 4


def smart_cut(p, ss, cut, total, maxext=1.0):
    """Nếu tại điểm cắt vẫn còn tiếng, nới tới chỗ lặng gần nhất."""
    end = min(total - 0.05, ss + cut + maxext)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-to", f"{end}", "-i", p, "-vn", "-ac", "1", "-ar", "16000",
                        "-f", "s16le", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768
    if len(a) < 1600:
        return cut
    w = 800  # 50 ms
    db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
    ref = np.percentile(db, 90)
    thr = max(ref - 18, -45)
    i0 = int(round(cut / 0.05))
    if i0 >= len(db) or db[max(0, i0 - 2):i0 + 1].max() <= thr:
        return cut
    for j in range(i0, len(db)):
        if db[j] <= thr:
            return min(round(j * 0.05 + 0.05, 2), end - ss)
    return round(min(cut + maxext, end - ss), 2)


def loud(p, ss, d):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{d}", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    import re
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


def plan():
    """Thứ tự shot theo shots.json, bỏ CUT_SHOTS."""
    order = [c for c in SHOTS if c not in CUT_SHOTS]
    return order


def norm_one(c, ss=None, d=None, name="", tag=""):
    k0 = key(c, ss, d, name)
    p = src(c)
    s = SHOTS[c]; e = EDIT.get(c, {})
    total = duration(p)
    ss = e.get("ss", 0.0) if ss is None else ss
    cut = e.get("cut", s["cut_s"]) if d is None else d
    if d is None and not e.get("nosmart"):
        cut = smart_cut(p, ss, cut, total)
    cut = min(cut, total - ss - 0.04)
    nfr = max(1, round(cut * FPS)); cut = nfr / FPS
    t, b = bars(p, ss, cut)
    vf = []
    if t or b:
        keep = (H - t - b) / H - 0.01
        vf.append(f"crop=iw*{keep:.4f}:ih*{keep:.4f}:iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - b) / 2) / H - keep / 2:.4f}")
    vf.append(f"scale={W}:{H},setsar=1,fps={FPS}")
    if "blur" in e:            # làm mờ một vùng (chữ/biển hiệu) — vẫn là một chuỗi -vf một vào một ra
        x, y, w, h = e["blur"]
        vf = [",".join(vf) + f",split[m][b];[b]crop={w}:{h}:{x}:{y},boxblur=12:2[bb];[m][bb]overlay={x}:{y}"]
    if "grade" in e:
        vf.append(e["grade"])
    if name:
        vf.append(f"drawtext=fontfile={FONT}:text='{esc(name)}':fontsize=30:fontcolor=white:x=60:y=h-110:"
                  f"box=1:boxcolor=black@0.45:boxborderw=14:enable='between(t,0.4,3.4)'")
    vf.append("format=yuv420p")
    target = -19.0 if s["lines"] else -27.0
    li = loud(p, ss, cut)
    gain = 0.0 if li < -60 else max(-15.0, min(10.0, target - li))
    af = f"aresample={SR},volume={gain:.1f}dB,afade=t=in:st=0:d=0.03,afade=t=out:st={max(0, cut - 0.04):.3f}:d=0.04,apad"
    dst = os.path.join(NORM, f"{c}{tag}.mp4")   # ghi đè thẳng (thư mục không cho xoá/đổi tên đè)
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-i", p, "-frames:v", str(nfr), "-vf", ",".join(vf),
         "-af", af, "-t", f"{cut}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "2",
         "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst])
    json.dump({"key": k0, "cut": cut, "plan": s["cut_s"], "crop": [t, b], "gain": round(gain, 1), "lufs_in": li},
              open(dst + ".json", "w"))
    return f"{c}{tag} cut={cut:.2f} (kế hoạch {s['cut_s']}) viền={t}/{b} gain={gain:+.1f}dB"


def card(fname, text, d=2.4, size=44, bold=False):
    dst = os.path.join(NORM, fname)
    if os.path.exists(dst):
        return dst
    vf = (f"drawtext=fontfile={FONT_B if bold else FONT}:text='{esc(text)}':fontsize={size}:fontcolor=white:"
          f"x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.4,fade=t=out:st={d - 0.4}:d=0.4,format=yuv420p")
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}", "-f", "lavfi", "-i",
         f"anullsrc=r={SR}:cl=stereo", "-t", str(d), "-vf", vf, "-c:v", "libx264", "-c:a", "aac", "-ar", str(SR), "-ac", "2", dst])
    return dst


def black(d=BLACK_BETWEEN_SCENES):
    dst = os.path.join(NORM, f"_black_{d}.mp4")
    if not os.path.exists(dst):
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}", "-f", "lavfi", "-i",
             f"anullsrc=r={SR}:cl=stereo", "-t", str(d), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", str(SR), "-ac", "2", dst])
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


VER = 2


def key(c, ss, d, name):
    return [VER, PICKS.get(c), EDIT.get(c, {}), ss, d, name]


def stale(c, ss, d, name, tag):
    """Shot cần chuẩn hoá lại nếu chưa có, hoặc bản chọn / chỉnh sửa / tên đã đổi."""
    j = os.path.join(NORM, f"{c}{tag}.mp4.json")
    try:
        return json.load(open(j)).get("key") != json.loads(json.dumps(key(c, ss, d, name)))
    except Exception:
        return True


def norm(budget=150):
    t0 = time.time()
    todo = [j for j in jobs() if stale(*j)]
    done = []
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: norm_one(*j) if time.time() - t0 < budget else None, todo):
            if r:
                done.append(r); print(r)
    left = sum(1 for j in jobs() if stale(*j))
    miss = [c for c in plan() if not src(c)]
    print(f"xong {len(done)} shot, còn {left}" + (f" · thiếu {len(miss)} shot: {' '.join(miss[:30])}{' …' if len(miss) > 30 else ''}" if miss else ""))


def concat():
    miss = [c for c in plan() if not src(c)]
    full = not miss
    segs = []
    if all(src(c) for c, _, _ in COLD_OPEN):
        segs += [os.path.join(NORM, f"{c}_cold.mp4") for c, _, _ in COLD_OPEN] + [black(1.0)]
    segs.append(card("_title.mp4", TITLE, d=3.5, size=64, bold=True))
    if all(src(c) for c, _, _ in COLD_OPEN):
        segs.append(card("_card_haithangtruoc.mp4", "Hai tháng trước", d=2.0))
    last_sc = None
    pending_cards = dict(CARDS)
    for c in plan():
        sc = c[:2]
        if not src(c):
            continue
        if last_sc and sc != last_sc:
            segs.append(black())
        # thẻ chữ: đặt trước shot đầu tiên có mặt của mục đó (kể cả khi shot mốc bị thiếu)
        for k in sorted(list(pending_cards)):
            if k <= c:
                segs.append(card(f"_card_{k}.mp4", pending_cards.pop(k)))
        segs.append(os.path.join(NORM, f"{c}.mp4"))
        last_sc = sc
    for s_ in segs:
        if not os.path.exists(s_):
            sys.exit(f"Chưa chuẩn hoá: {s_} — chạy 'norm' trước")
    out = os.path.join(PROJ, "phim", "full", "Bat_Com_Cho_Me_FULL.mp4") if full else os.path.join(FILM, "dung-thu", "BCM_dungthu.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    lst = os.path.join(NORM, "list.txt")
    open(lst, "w").writelines(f"file '{s_}'\n" for s_ in segs)
    vtmp = os.path.join(NORM, "_v.mp4"); araw = os.path.join(NORM, "_a.raw"); anorm = os.path.join(NORM, "_a.wav")
    # Hình: nối, đánh lại mốc thời gian liền mạch
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-an", "-vf", f"setpts=N/({FPS}*TB)", "-vsync", "passthrough",
         "-video_track_timescale", "24000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", vtmp])
    # Tiếng: ghép chính xác từng mẫu theo số khung hình của từng đoạn (tránh lệch tiếng dần)
    with open(araw, "wb") as fa:
        for s_ in segs:
            nf = int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets",
                          "-of", "csv=p=0", s_]).stdout.strip())
            fa.write(subprocess.run(["ffmpeg", "-v", "error", "-i", s_, "-vn", "-ac", "2", "-ar", str(SR), "-af",
                                     f"apad,atrim=end_sample={nf * SR // FPS}", "-f", "s16le", "-"], capture_output=True).stdout)
    # Chuẩn hoá hai lượt -16 LUFS / -1,5 dBTP
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", araw, "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.84:level=false,aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo")
    run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-channel_layout", "stereo", "-i", araw, "-af", ln, "-ar", str(SR), "-ac", "2", anorm])
    run(["ffmpeg", "-y", "-v", "error", "-i", vtmp, "-i", anorm, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
         "-shortest", "-movflags", "+faststart", out])
    print(("Xong bản FULL: " if full else "Xong bản dựng thử (còn thiếu shot): ") + out, f"· {len(segs)} đoạn · {duration(out):.1f} s")
    if miss:
        print("Thiếu:", " ".join(miss))


if __name__ == "__main__":
    {"norm": norm, "concat": concat}[sys.argv[1]]()

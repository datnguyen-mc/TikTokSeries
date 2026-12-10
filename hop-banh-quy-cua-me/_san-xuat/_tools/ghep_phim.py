#!/Users/iseul-a/Documents/METACREW/TikTokSeries/flowkit/venv/bin/python
"""Ghép phim Hộp Bánh Quy Của Mẹ từ các bản đã chọn (film/v1/picks.json), áp các quyết định dựng rút ra từ review QC.

Chạy từ thư mục TikTokSeries:
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_phim.py norm
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_phim.py concat

Đủ Phần 1 (cảnh 01-06) -> hop-banh-quy-cua-me/phim/phan-1/Hop_Banh_Quy_Cua_Me_Phan1.mp4
Đủ cả 30 cảnh          -> hop-banh-quy-cua-me/phim/full/Hop_Banh_Quy_Cua_Me_FULL.mp4
Thiếu shot             -> _san-xuat/film/v1/dung-thu/HBQ_dungthu.mp4

Hình:
  - cắt viền đen tự động nếu phát hiện >= 30% khung mẫu có viền trên/dưới (giữ đúng tỉ lệ 16:9);
  - tiêu đề phim, thẻ thời gian/nơi chốn (góc trên trái), tên nhân vật lần xuất hiện đầu (góc dưới trái)
    vẽ bằng Pillow (Times New Roman Unicode) thành PNG trong suốt rồi chồng mượt bằng ffmpeg overlay + fade;
  - giữa hai cảnh: mờ dần 0,3 s -> 0,5 s đen -> hiện dần 0,3 s; kết Phần 1 mờ dần + thẻ kết.
Tiếng:
  - cắt đúng mốc dựng; nếu điểm cắt vẫn còn tiếng thì tự nới tới chỗ lặng gần nhất (tối đa +1 s, trừ nosmart);
  - cân mức: shot thoại -19 LUFS; shot không thoại cân theo âm nền các shot thoại cùng cảnh (-32..-20 LUFS);
  - nối đuôi tiếng 0,3 s của shot trước vào đầu shot sau cùng cảnh (chỉ khi đuôi không có tiếng nói);
  - cả phim chuẩn hoá hai lượt EBU R128 -16 LUFS, chặn đỉnh -1,5 dBTP.
"""
import array, glob, json, math, os, re, statistics, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # _san-xuat
PROJ = os.path.dirname(ROOT)                      # hop-banh-quy-cua-me
FILM = os.path.join(ROOT, "film", "v1")
CLIPS = os.path.join(FILM, "clips")
NORM = os.path.join(FILM, "_norm")
OVDIR = os.path.join(NORM, "_ov")
os.makedirs(NORM, exist_ok=True)
os.makedirs(OVDIR, exist_ok=True)

W, H, FPS, SR = 1280, 720, 24, 48000

SHOTS = {x["shot"]: x for x in json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))}
PICKS = json.load(open(os.path.join(FILM, "picks.json"), encoding="utf-8"))

TITLE = "HỘP BÁNH QUY CỦA MẸ"
SUBTITLE = "PHẦN 1 · ĐÙN"
# Tua trước 8 giây (chỉ chạy khi đã có đủ shot từ cảnh 21, 16, 25)
COLD_OPEN = [("21-04", 0.5, 3.0), ("16-05", 0.5, 2.5), ("25-08", 0.5, 2.5)]

# Thẻ thời gian/nơi chốn đầu mỗi cảnh (theo kich-ban/README.md & CAU_CHUYEN.md)
CARDS = {
    "01-02": "Ngày thứ nhất · Sáng sớm cuối tháng Chín",
    "02-01": "Trưa cùng ngày · Bệnh viện huyện",
    "03-01": "Chủ nhật · Phòng bệnh viện huyện",
    "04-01": "Ngày ra viện · Hành lang bệnh viện huyện",
    "05-01": "Những đêm đầu ở nhà",
    "06-01": "Sáng hôm sau · Quán nước đầu ngõ",
}

# Tên nhân vật ở lần xuất hiện rõ mặt đầu tiên (góc dưới trái)
NAMES = {
    "01-03": "Bà Hậu · 72 tuổi",
    "01-04": "Nết · 30 tuổi, con dâu út",
    "01-07": "Nghĩa · 34 tuổi, con trai út",
    "01-10": "Tài · 45 tuổi, con trai cả",
    "02-05": "Kim · 48 tuổi, chị cả",
    "02-08": "Ngoan · 38 tuổi, con dâu thứ",
    "03-02": "Diễm · 42 tuổi, con dâu trưởng",
    "03-06": "Lộc · 40 tuổi, con trai thứ",
    "05-07": "Bà Xoan · 60 tuổi, bán nước đầu ngõ",
    "06-01": "Hưng · 35 tuổi, cò đất",
}

# Chỉnh riêng từng shot (rút ra từ review hình + nghe thoại toàn bộ 160 clip)
NO_TITLES = True  # Chỉ làm hiệu ứng màu & chuyển cảnh mượt, KHÔNG chèn tiêu đề/thẻ chữ

# Chỉnh màu điện ảnh nhẹ đồng nhất theo bối cảnh
SCENE_GRADE = {
    "01": "eq=contrast=1.03:saturation=0.97,colorbalance=rs=0.02:bs=-0.02",
    "02": "eq=contrast=1.03:saturation=0.93,colorbalance=bs=0.025:rs=-0.015",
    "03": "eq=contrast=1.03:saturation=0.93,colorbalance=bs=0.025:rs=-0.015",
    "04": "eq=contrast=1.03:saturation=0.93,colorbalance=bs=0.025:rs=-0.015",
    "05": "eq=contrast=1.03:saturation=0.97,colorbalance=rs=0.02:gs=0.008:bs=-0.018",
    "06": "eq=contrast=1.04:saturation=0.98",
}
NEUTRAL_SHOTS = {"01-10", "02-05", "02-07", "02-08", "02-10", "02-11", "04-11"}

EDIT = {
    "01-04": {"cut": 3.5, "nosmart": True},       # cắt gọn sau tiếng cười nhẹ, tránh tiếng thở cuối clip
    "01-11": {"cut": 3.85},                        # giữ trọn âm cuối "phần chúng nó"
    "01-13": {"cut": 3.2},                         # giữ trọn hành động Nết chạy vụt qua cửa bếp
    "01-14": {"cut": 4.4},                         # câu "Anh Nghĩa ơi! Mẹ ngã rồi!" kéo tới ~4,0 s
    "02-03": {"cut": 6.4},                         # giữ trọn âm cuối "cho bà nhé"
    "03-02": {"af_pre": "highpass=f=120,lowpass=f=2800,volume=-8dB"},  # giảm ù loa/đèn huỳnh quang
    "03-03": {"cut": 4.8},                         # giữ nhịp Diễm tắt nụ cười ngay sau khi chụp selfie
    "03-05": {"af_pre": "highpass=f=120,lowpass=f=2800,volume=-9dB"},  # giảm tiếng vo ve/ù đèn
    "03-07": {"cut": 3.4},                         # giữ nhịp bàn tay Nghĩa chìa ra không ai bắt
    "03-09": {"af_pre": "highpass=f=120"},         # lọc bớt tiếng ù nền thấp đầu câu
    "03-11": {"af_pre": "highpass=f=140,lowpass=f=2200,volume=-12dB"}, # giảm tiếng ruồi vo ve khó chịu
    "03-14": {"cut": 3.9, "nosmart": True},        # kết gọn ngay sau câu dỗ mẹ của Nết
    "04-06": {"cut": 4.6},                         # câu "Mỗi nhà góp một phần. Chị ghi vào sổ." kéo tới ~4,4 s
    "04-07": {"af_pre": "highpass=f=120,lowpass=f=2200,volume=-11dB"}, # giảm tiếng nhiễu trắng xì mạnh
    "04-08": {"cut": 2.9},                         # giữ ánh nhìn ấm áp sau "Con đưa mẹ về."
    "05-04": {"cut": 2.9},                         # giữ nỗi buồn trên mắt bà sau tiếng "Ư..."
    "05-07": {"cut": 3.8},                         # giữ trọn câu hỏi của bà Xoan
    "05-08": {"cut": 3.3},                         # giữ cái quay mặt đi sau nụ cười gượng của Nết
    "05-09": {"cut": 5.4, "nosmart": True},        # giữ trọn cụm cuối "được cả Kim." (bị cắt mất ở 4.25s!)
    "05-10": {"cut": 3.5},                         # giữ ánh mắt lạnh khi bà Xoan dừng quạt
    "06-07": {"cut": 3.6},                         # câu "Năm trăm mét. Chục tỷ." kéo tới ~3,3 s
    "06-09": {"cut": 3.95, "nosmart": True},       # giữ trọn "Có tin này." tới 3,85 s
    "06-12": {"blur": [260, 0, 195, 200]},         # làm mờ chữ nền "REUY SPA" trên tường hồng bên trái
    "06-14": {"cut": 3.8},                         # giữ nụ cười nhếch mép trong gương kết Phần 1
}

CUT_SHOTS = set()
BLACK_BETWEEN_SCENES = 0.45
SCENE_FADE = 0.35
END_FADE = 1.0
TAIL = 0.3
VER = 2


def _font_path(names):
    for n in names:
        for d in ("/System/Library/Fonts/Supplemental", "/System/Library/Fonts", "/Library/Fonts", "/usr/share/fonts"):
            g = glob.glob(f"{d}/**/{n}", recursive=True)
            if g:
                return g[0]
    return None


FONT_REG = _font_path(["Times New Roman.ttf", "Georgia.ttf", "Arial Unicode.ttf"])
FONT_BOLD = _font_path(["Times New Roman Bold.ttf", "Georgia Bold.ttf", "Arial Unicode.ttf"]) or FONT_REG


def load_font(bold, size):
    p = FONT_BOLD if bold else FONT_REG
    return ImageFont.truetype(p, size) if p else ImageFont.load_default()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(" ".join(cmd[:8]) + " ...\n" + r.stderr[-800:])
    return r


def src(c):
    h = PICKS.get(c)
    p = os.path.join(CLIPS, f"HBQ_{c}_{h}.mp4") if h else None
    return p if p and os.path.exists(p) else None


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def percentile(vals, p):
    if not vals:
        return -70.0
    s = sorted(vals)
    k = (len(s) - 1) * p / 100.0
    f = math.floor(k); c = math.ceil(k)
    return s[f] if f == c else s[f] + (s[c] - s[f]) * (k - f)


def pcm(p, ss, to, sr=16000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-to", f"{to}", "-i", p,
                        "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True)
    buf = r.stdout
    buf = buf[:len(buf) - (len(buf) % 2)]
    a = array.array("h")
    a.frombytes(buf)
    return a


def env_db(samples, w=800):
    out = []
    denom = w * (32768.0 ** 2)
    for i in range(0, max(0, len(samples) - w), w):
        seg = samples[i:i + w]
        ms = sum(x * x for x in seg) / denom
        out.append(20.0 * math.log10(math.sqrt(ms) + 1e-9))
    return out


def bars(p, ss, d):
    """Đo viền đen trên/dưới (px trên khung 720). >= 30% khung mẫu có cả 2 viền thì cắt cho cả shot."""
    n = 10
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-t", f"{d}", "-i", p,
                        "-vf", f"fps={n / max(d, 0.5):.3f},scale=320:180,format=gray",
                        "-frames:v", str(n), "-f", "rawvideo", "-"], capture_output=True)
    buf = r.stdout
    fsz = 320 * 180
    k = len(buf) // fsz
    if not k:
        return 0, 0
    th, bh = [], []
    for fi in range(k):
        base = fi * fsz
        t = 0
        while t < 40 and max(buf[base + t * 320: base + (t + 1) * 320]) < 22:
            t += 1
        if t >= 3:
            th.append(t)
        bo = 0
        while bo < 40 and max(buf[base + (179 - bo) * 320: base + (180 - bo) * 320]) < 22:
            bo += 1
        if bo >= 3:
            bh.append(bo)
    req = max(1, round(0.3 * k))
    tv = max(th) if len(th) >= req else 0
    bv = max(bh) if len(bh) >= req else 0
    if not (tv and bv):
        return 0, 0
    return tv * 4, bv * 4


def smart_cut(p, ss, cut, total, maxext=1.0):
    """Nếu tại điểm cắt vẫn còn tiếng thì nới tới chỗ lặng gần nhất."""
    end = min(total - 0.05, ss + cut + maxext)
    a = pcm(p, ss, end)
    if len(a) < 1600:
        return cut
    db = env_db(a)
    thr = max(percentile(db, 90) - 18.0, -45.0)
    i0 = int(round(cut / 0.05))
    if i0 >= len(db) or max(db[max(0, i0 - 2):i0 + 1]) <= thr:
        return cut
    for j in range(i0, len(db)):
        if db[j] <= thr:
            return min(round(j * 0.05 + 0.05, 2), end - ss)
    return round(min(cut + maxext, end - ss), 2)


def lufs(p, ss, d):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{d}", "-i", p,
                        "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


def analyze(c, ss=None, d=None, tag=""):
    key = [VER, PICKS.get(c), EDIT.get(c, {}), ss, d]
    jp = os.path.join(NORM, f"{c}{tag}.stat.json")
    try:
        st = json.load(open(jp))
        if st.get("key") == json.loads(json.dumps(key)):
            return st
    except Exception:
        pass
    p = src(c); s = SHOTS[c]; e = EDIT.get(c, {})
    total = duration(p)
    ss_ = e.get("ss", 0.0) if ss is None else ss
    cut = e.get("cut", s["cut_s"]) if d is None else d
    if d is None and not e.get("nosmart"):
        cut = smart_cut(p, ss_, cut, total)
    cut = min(cut, total - ss_ - 0.04)
    nfr = max(1, round(cut * FPS)); cut = nfr / FPS
    t, b = bars(p, ss_, cut)
    a = pcm(p, ss_, ss_ + cut); db = env_db(a)
    p90 = percentile(db, 90) if db else -70.0
    floor = percentile(db, 20) if db else -70.0
    avail = max(0.0, min(TAIL, total - (ss_ + cut) - 0.03))
    tail_ok = False
    if avail >= 0.12:
        tdb = env_db(pcm(p, ss_ + cut, ss_ + cut + avail))
        tm = max(tdb) if tdb else 0.0
        tail_ok = bool(tdb) and (tm < max(p90 - 15.0, floor + 6.0) or (not s["lines"] and tm <= p90 + 2.0))
    st = {
        "key": key, "ss": ss_, "cut": cut, "nfr": nfr, "plan": s["cut_s"], "crop": [t, b],
        "lufs": lufs(p, ss_, cut), "p90": p90, "floor": floor,
        "tail": round(avail, 3) if tail_ok else 0.0, "dialogue": bool(s["lines"])
    }
    json.dump(st, open(jp, "w"))
    return st


def gains(stats):
    """Thoại -19 LUFS. Không thoại: cân theo âm nền giữa các câu thoại cùng cảnh (-32..-20 LUFS)."""
    clamp = lambda g: max(-15.0, min(10.0, g))
    out, by_scene = {}, {}
    for c in stats:
        by_scene.setdefault(c[:2], []).append(c)
    for sc, cs in by_scene.items():
        ref = []
        for c in cs:
            st = stats[c]
            if st["dialogue"]:
                g = 0.0 if st["lufs"] < -60 else clamp(-19.0 - st["lufs"])
                out[c] = g; ref.append(st["floor"] + g)
        rf = float(statistics.median(ref)) if ref else None
        for c in cs:
            st = stats[c]
            if st["dialogue"]:
                continue
            if st["lufs"] < -60:
                out[c] = 0.0
            elif rf is not None:
                g = clamp(rf + 6.0 - st["floor"])
                g = min(g, -20.0 - st["lufs"])
                g = max(g, -32.0 - st["lufs"])
                out[c] = clamp(g)
            else:
                out[c] = clamp(-27.0 - st["lufs"])
    return out


def order_available():
    return [c for c in SHOTS if c not in CUT_SHOTS and src(c)]


def decorations(av, cold):
    deco = {c: {} for c in av}
    if not av:
        return deco
    if not NO_TITLES:
        deco[av[0]]["title"] = True
    if not cold:
        deco[av[0]]["vin"] = 0.65
    names = {} if NO_TITLES else dict(NAMES)
    cards = {} if NO_TITLES else dict(CARDS)
    for i, c in enumerate(av):
        e = EDIT.get(c, {})
        if c in names:
            deco[c]["name"] = names.pop(c)
        for k in sorted(list(cards)):
            if k <= c:
                deco[c]["card"] = cards.pop(k)
        first = i == 0 or av[i - 1][:2] != c[:2]
        last = i == len(av) - 1 or av[i + 1][:2] != c[:2]
        if first and i > 0:
            deco[c]["vin"] = SCENE_FADE
        if last and i < len(av) - 1:
            deco[c]["vout"] = SCENE_FADE
        if i == len(av) - 1:
            deco[c]["vout"] = END_FADE; deco[c]["aout"] = END_FADE
        for k in ("vin", "vout"):
            if k in e:
                deco[c][k] = e[k]
    return deco


# ───────────────────────── vẽ chữ bằng Pillow (không cần drawtext) ─────────────────────────
def render_title_png(path, main_text, sub_text=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f_main = load_font(True, 68)
    bb = dr.textbbox((0, 0), main_text, font=f_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x = (W - tw) // 2
    y = (H - th) // 2 - (36 if sub_text else 20)
    # shadow + outline
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-2, -1, 0, 1, 2):
            if dx or dy:
                dr.text((x + dx, y + dy), main_text, font=f_main, fill=(0, 0, 0, 150))
    dr.text((x + 3, y + 4), main_text, font=f_main, fill=(0, 0, 0, 175))
    dr.text((x, y), main_text, font=f_main, fill=(255, 255, 255, 255))
    if sub_text:
        f_sub = load_font(False, 30)
        bb2 = dr.textbbox((0, 0), sub_text, font=f_sub)
        sw = bb2[2] - bb2[0]
        sx, sy = (W - sw) // 2, y + th + 28
        dr.text((sx + 2, sy + 2), sub_text, font=f_sub, fill=(0, 0, 0, 190))
        dr.text((sx, sy), sub_text, font=f_sub, fill=(245, 232, 200, 240))
    im.save(path)


def render_box_text_png(path, text, pos="tl"):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f = load_font(False, 30 if pos == "tl" else 28)
    bb = dr.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 18, 12
    x = 56
    y = 46 if pos == "tl" else H - th - pad_y * 2 - 54
    bg_alpha = 115 if pos == "tl" else 135
    dr.rounded_rectangle([x, y, x + tw + pad_x * 2, y + th + pad_y * 2], radius=6, fill=(0, 0, 0, bg_alpha))
    tx, ty = x + pad_x - bb[0], y + pad_y - bb[1]
    dr.text((tx + 1, ty + 2), text, font=f, fill=(0, 0, 0, 170))
    dr.text((tx, ty), text, font=f, fill=(255, 255, 255, 250))
    im.save(path)


def encode(c, st, gain, dc, tag=""):
    p = src(c); e = EDIT.get(c, {})
    ss, cut, nfr = st["ss"], st["cut"], st["nfr"]
    t, b = st["crop"]

    inputs = ["-ss", f"{ss}", "-i", p]
    vf_base = []
    if t or b:
        keep = (H - t - b) / H - 0.01
        vf_base.append(f"crop=iw*{keep:.4f}:ih*{keep:.4f}:iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - b) / 2) / H - keep / 2:.4f}")
    vf_base.append(f"scale={W}:{H},setsar=1,fps={FPS}")
    grade = e.get("grade") or (None if c in NEUTRAL_SHOTS else SCENE_GRADE.get(c[:2]))
    if grade:
        vf_base.append(grade)

    fc_parts = []
    cur_v = "v0"
    if "blur" in e:
        x, y, w, h = e["blur"]
        fc_parts.append(f"[0:v]{','.join(vf_base)},split[m][b];[b]crop={w}:{h}:{x}:{y},boxblur=10:2[bb];[m][bb]overlay={x}:{y}[{cur_v}]")
    else:
        fc_parts.append(f"[0:v]{','.join(vf_base)}[{cur_v}]")

    # Overlay PNG layers with smooth alpha fade
    overlays = []
    if dc.get("title"):
        ovp = os.path.join(OVDIR, f"{c}{tag}_title.png")
        render_title_png(ovp, TITLE, SUBTITLE)
        overlays.append((ovp, 0.5, min(cut - 0.1, 4.2), 0.55))
    if dc.get("card"):
        ovp = os.path.join(OVDIR, f"{c}{tag}_card.png")
        render_box_text_png(ovp, dc["card"], pos="tl")
        overlays.append((ovp, 0.25, min(cut - 0.1, 3.2), 0.35))
    if dc.get("name"):
        ovp = os.path.join(OVDIR, f"{c}{tag}_name.png")
        render_box_text_png(ovp, dc["name"], pos="bl")
        overlays.append((ovp, 0.35, min(cut - 0.1, 3.3), 0.35))

    for idx, (ovp, t_in, t_out, fd) in enumerate(overlays, 1):
        inputs += ["-loop", "1", "-t", f"{cut:.3f}", "-i", ovp]
        ov_lbl = f"ov{idx}"
        nxt_v = f"v{idx}"
        dur_show = max(0.2, t_out - t_in)
        fd_ = min(fd, dur_show / 2.2)
        fc_parts.append(
            f"[{idx}:v]format=rgba,fade=t=in:st={t_in:.3f}:d={fd_:.3f}:alpha=1,"
            f"fade=t=out:st={max(t_in, t_out - fd_):.3f}:d={fd_:.3f}:alpha=1[{ov_lbl}]"
        )
        fc_parts.append(f"[{cur_v}][{ov_lbl}]overlay=0:0:shortest=1[{nxt_v}]")
        cur_v = nxt_v

    vf_post = []
    if dc.get("vin"):
        vf_post.append(f"fade=t=in:st=0:d={dc['vin']}")
    if dc.get("vout"):
        vf_post.append(f"fade=t=out:st={max(0, cut - dc['vout']):.3f}:d={dc['vout']}")
    vf_post.append("format=yuv420p")
    fc_parts.append(f"[{cur_v}]{','.join(vf_post)}[vout]")

    ain = max(0.03, dc.get("vin", 0) if not dc.get("title") else 0.03)
    aout = dc.get("aout", 0.04)
    af_pre = (e["af_pre"] + ",") if "af_pre" in e else ""
    af = f"{af_pre}aresample={SR},volume={gain:.1f}dB,afade=t=in:st=0:d={ain},afade=t=out:st={max(0, cut - aout):.3f}:d={aout},apad"

    dst = os.path.join(NORM, f"{c}{tag}.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", "0:a",
        "-frames:v", str(nfr), "-af", af, "-t", f"{cut:.4f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "2",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst
    ]
    run(cmd)
    if st["tail"] > 0:
        tl = st["tail"]
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss + cut}", "-t", f"{tl}", "-i", p, "-vn", "-af",
             f"aresample={SR},volume={gain:.1f}dB,afade=t=out:st=0:d={tl}", "-ac", "2", "-ar", str(SR), "-f", "s16le",
             os.path.join(NORM, f"{c}{tag}.tail.raw")])
    return dst


def norm_key(c, st, gain, dc):
    return json.loads(json.dumps([VER, st["key"], round(gain, 1), dc]))


def plan_jobs():
    av = order_available()
    cold = all(src(c) for c, _, _ in COLD_OPEN)
    jobs = [(c, None, None, "") for c in av]
    if cold:
        jobs += [(c, ss, d, "_cold") for c, ss, d in COLD_OPEN]
    return av, cold, jobs


def norm(budget=300):
    t0 = time.time()
    av, cold, jobs = plan_jobs()
    with ThreadPoolExecutor(6) as ex:
        stats = dict(zip([(c, tag) for c, _, _, tag in jobs], ex.map(lambda j: analyze(j[0], j[1], j[2], j[3]), jobs)))
    g = gains({c: stats[(c, "")] for c in av})
    deco = decorations(av, cold)
    todo = []
    for c, ss, d, tag in jobs:
        st = stats[(c, tag)]
        gain = g.get(c, 0.0)
        dc = deco.get(c, {}) if not tag else ({"vin": 0.5} if c == COLD_OPEN[0][0] else {})
        k = norm_key(c, st, gain, dc)
        jp = os.path.join(NORM, f"{c}{tag}.mp4.json")
        try:
            fresh = json.load(open(jp)).get("key") == k and os.path.exists(os.path.join(NORM, f"{c}{tag}.mp4"))
        except Exception:
            fresh = False
        if not fresh:
            todo.append((c, st, gain, dc, tag, k))
    done = []
    def one(j):
        if time.time() - t0 > budget:
            return None
        c, st, gain, dc, tag, k = j
        encode(c, st, gain, dc, tag)
        json.dump({"key": k, "cut": st["cut"], "plan": st["plan"], "crop": st["crop"], "gain": round(gain, 1),
                   "lufs_in": st["lufs"], "floor": round(st["floor"], 1), "tail": st["tail"], "deco": dc},
                  open(os.path.join(NORM, f"{c}{tag}.mp4.json"), "w"))
        return (f"{c}{tag} cut={st['cut']:.2f} (kế hoạch {st['plan']}) viền={st['crop'][0]}/{st['crop'][1]} "
                f"gain={gain:+.1f}dB nền={st['floor'] + gain:.0f}dB đuôi={st['tail']}s {' '.join(dc)}")
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, todo):
            if r:
                done.append(r); print(r)
    left = len(todo) - len(done)
    miss = [c for c in SHOTS if c not in CUT_SHOTS and not src(c)]
    print(f"xong {len(done)} shot, còn {left}" + (f" · thiếu {len(miss)} shot: {' '.join(miss[:30])}" if miss else ""))


def card(fname, main_text, sub_text=None, d=2.4):
    dst = os.path.join(NORM, fname)
    ovp = os.path.join(OVDIR, fname + ".png")
    render_title_png(ovp, main_text, sub_text)
    run(["ffmpeg", "-y", "-v", "error",
         "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
         "-loop", "1", "-t", str(d), "-i", ovp,
         "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo",
         "-filter_complex", f"[1:v]format=rgba,fade=t=in:st=0.1:d=0.5:alpha=1,fade=t=out:st={d - 0.6:.2f}:d=0.5:alpha=1[ov];[0:v][ov]overlay=0:0:shortest=1,format=yuv420p[v]",
         "-map", "[v]", "-map", "2:a", "-t", str(d),
         "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-ar", str(SR), "-ac", "2", dst])
    return dst


def black(d=BLACK_BETWEEN_SCENES):
    dst = os.path.join(NORM, f"_black_{d}.mp4")
    if not os.path.exists(dst):
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={d}",
             "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", str(d),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", str(SR), "-ac", "2", dst])
    return dst


def nframes(s_):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets",
                    "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", s_]).stdout.strip())


def concat():
    av, cold, _ = plan_jobs()
    miss = [c for c in SHOTS if c not in CUT_SHOTS and not src(c)]
    all_written_done = not miss
    is_part1 = all_written_done and len(SHOTS) == 80
    segs = []
    if cold:
        segs += [(os.path.join(NORM, f"{c}_cold.mp4"), None) for c, _, _ in COLD_OPEN]
        segs += [(black(0.5), None), (card("_card_bathangtruoc.mp4", "Ba tháng trước", d=2.0), None)]
    for i, c in enumerate(av):
        if i and av[i - 1][:2] != c[:2]:
            segs.append((black(), None))
        segs.append((os.path.join(NORM, f"{c}.mp4"), c))
    if is_part1 and not NO_TITLES:
        segs.append((black(0.4), None))
        segs.append((card("_card_het_phan1.mp4", "Hết Phần 1 · ĐÙN", "Tiếp theo: Phần 2 · GIÀNH (Ngày thứ 30)", d=2.8), None))
    for s_, _ in segs:
        if not os.path.exists(s_):
            sys.exit(f"Chưa chuẩn hoá: {s_} — chạy 'norm' trước")

    if is_part1:
        out = os.path.join(PROJ, "phim", "phan-1", "Hop_Banh_Quy_Cua_Me_Phan1.mp4")
    elif all_written_done:
        out = os.path.join(PROJ, "phim", "full", "Hop_Banh_Quy_Cua_Me_FULL.mp4")
    else:
        out = os.path.join(FILM, "dung-thu", "HBQ_dungthu.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    lst = os.path.join(NORM, "list.txt")
    open(lst, "w").writelines(f"file '{s_}'\n" for s_, _ in segs)
    vtmp = os.path.join(NORM, "_v.mp4"); araw = os.path.join(NORM, "_a.raw"); anorm = os.path.join(NORM, "_a.wav")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-an",
         "-vf", f"setpts=N/({FPS}*TB)", "-fps_mode", "passthrough",
         "-video_track_timescale", "24000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", vtmp])

    # Tiếng: ghép chính xác từng mẫu theo số khung hình, trộn đuôi 0,3 s của shot trước vào đầu shot sau cùng cảnh
    edl = []; t = 0.0; prev = None
    with open(araw, "wb") as fa:
        for s_, c in segs:
            nf = nframes(s_); ns = nf * SR // FPS
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", s_, "-vn", "-ac", "2", "-ar", str(SR),
                                  "-af", f"apad,atrim=end_sample={ns}", "-f", "s16le", "-"], capture_output=True).stdout
            a = array.array("h"); a.frombytes(raw[:len(raw) - (len(raw) % 2)])
            if c and prev and prev[:2] == c[:2]:
                tp = os.path.join(NORM, f"{prev}.tail.raw")
                pj = json.load(open(os.path.join(NORM, f"{prev}.mp4.json")))
                if pj.get("tail", 0) > 0 and os.path.exists(tp):
                    tb = open(tp, "rb").read()
                    tl = array.array("h"); tl.frombytes(tb[:len(tb) - (len(tb) % 2)])
                    n_mix = min(len(a), len(tl))
                    for idx in range(n_mix):
                        v = a[idx] + tl[idx]
                        a[idx] = 32767 if v > 32767 else (-32768 if v < -32768 else v)
            fa.write(a.tobytes())
            edl.append([round(t, 3), round(nf / FPS, 3), c or os.path.basename(s_)])
            t += nf / FPS
            prev = c
    json.dump(edl, open(os.path.join(NORM, "edl.json"), "w"), indent=2)

    # Chuẩn hoá hai lượt EBU R128 -16 LUFS / -1,5 dBTP
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", araw,
                        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
          f"alimiter=limit=0.79:level=false,aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo")
    run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-channel_layout", "stereo",
         "-i", araw, "-af", ln, "-ar", str(SR), "-ac", "2", anorm])
    run(["ffmpeg", "-y", "-v", "error", "-i", vtmp, "-i", anorm, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out])
    print("Xong bản dựng:", out, f"· {len(segs)} đoạn · {duration(out):.1f} s")
    if miss:
        print("Thiếu:", " ".join(miss))


if __name__ == "__main__":
    {"norm": norm, "concat": concat}[sys.argv[1]]()

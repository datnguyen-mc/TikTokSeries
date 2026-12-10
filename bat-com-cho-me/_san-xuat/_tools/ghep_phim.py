#!/usr/bin/env python3
"""Ghép phim Bát Cơm Chờ Mẹ từ các bản đã chọn (film/v1/picks.json), áp các quyết định dựng rút ra từ review QC.

Chạy từ thư mục TikTokSeries:
  python3 bat-com-cho-me/_san-xuat/_tools/ghep_phim.py norm     # phân tích + chuẩn hoá từng shot; chạy lại tới khi báo "còn 0"
  python3 bat-com-cho-me/_san-xuat/_tools/ghep_phim.py concat   # nối thành phim

Đủ mọi shot  -> bat-com-cho-me/phim/full/Bat_Com_Cho_Me_FULL.mp4
Còn thiếu    -> _san-xuat/film/v1/dung-thu/BCM_dungthu.mp4 (bỏ qua shot thiếu, in danh sách thiếu)

Hình:
  - cắt viền đen nếu có (tự đo, kể cả viền chỉ xuất hiện một đoạn) để khung không nhảy;
  - tên phim chồng lên shot đầu, thẻ thời gian/nơi chốn chồng lên shot đầu của mỗi mục (góc trên trái), tên nhân vật lần đầu (góc dưới trái);
  - giữa hai cảnh: hình mờ dần ra đen, 0,5 s đen, rồi hiện dần cảnh sau; cuối phim mờ dần 1,2 s.
Tiếng:
  - cắt đúng độ dài dựng; nếu tại điểm cắt vẫn còn tiếng thì nới tới chỗ lặng gần nhất (tối đa +1 s);
  - cân mức: shot thoại -19 LUFS; shot không thoại cân theo âm nền của các shot thoại cùng cảnh (để nền không nhảy);
  - nối đuôi tiếng: 0,3 s âm nền sau điểm cắt của shot trước được trộn vào đầu shot sau (chỉ khi đoạn đuôi không có tiếng nói), lấp khe hụt ở điểm cắt;
  - cả phim chuẩn hoá hai lượt -16 LUFS, chặn đỉnh -1,5 dBTP.
"""
import json, os, re, sys, time, glob, subprocess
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
# Thẻ thời gian/nơi chốn (trục thời gian trong CAU_CHUYEN). Khoá là shot mốc; thẻ hiện trên shot đầu tiên có mặt từ mốc đó.
CARDS = {
    "01-02": "Tối thứ Năm, giữa tháng Mười",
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
# Tên nhân vật ở lần xuất hiện đầu (góc dưới trái)
NAMES = {
    "01-03": "Na · 12 tuổi, học lớp 7",
    "01-04": "Bin · 6 tuổi, em trai Na",
    "01-06": "Chị Huệ · mẹ của Na và Bin",
    "01-08": "Bà Tư Liên · chủ chiếu bài trong xóm",
    "01-09": "Long · chủ tiệm cầm đồ thị trấn",
    "03-01": "Anh Thật · thợ xây, cuối tuần mới về",
    "04-01": "Bà Sáu · mẹ anh Thật, nhà sát vách",
}
# Chỉnh riêng từng shot (rút ra từ các lần review QC)
#   ss: giây bắt đầu trong clip · cut: độ dài dùng (ghi đè cut_s) · nosmart: không nới điểm cắt
#   blur: [x, y, w, h] vùng làm mờ (khung 1280x720) · grade: bộ lọc màu · vin/vout: mờ hình vào/ra (giây)
EDIT = {
    "01-06": {"cut": 3.3},
    "01-09": {"vout": 0.25},                      # mờ qua 01-10: báo thời gian trôi (sới đã tan)
    "01-10": {"vin": 0.25},
    "01-11": {"ss": 4.0, "cut": 2.0},             # tạm dùng 2 giây cuối tới khi có bản tạo lại
    "02-06": {"cut": 3.0, "nosmart": True, "blur": [600, 100, 170, 110]},
    "03-06": {"grade": "eq=saturation=0.82:contrast=0.94:brightness=0.02,colortemperature=temperature=6300"},
    "04-01": {"cut": 3.6},                        # câu gọi có thể kéo tới 3,5 s
}
CUT_SHOTS = set()
BLACK_BETWEEN_SCENES = 0.5
SCENE_FADE = 0.3           # mờ ra/vào ở ranh giới cảnh
END_FADE = 1.2
TAIL = 0.3                 # nối đuôi tiếng qua điểm cắt
VER = 4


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


def pcm(p, ss, to, sr=16000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-to", f"{to}", "-i", p, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768


def env_db(a, w=800):
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, max(0, len(a) - w), w)])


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
    a = pcm(p, ss, end)
    if len(a) < 1600:
        return cut
    db = env_db(a)
    thr = max(np.percentile(db, 90) - 18, -45)
    i0 = int(round(cut / 0.05))
    if i0 >= len(db) or db[max(0, i0 - 2):i0 + 1].max() <= thr:
        return cut
    for j in range(i0, len(db)):
        if db[j] <= thr:
            return min(round(j * 0.05 + 0.05, 2), end - ss)
    return round(min(cut + maxext, end - ss), 2)


def lufs(p, ss, d):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{d}", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


# ───────────────────────── phân tích (có bộ nhớ đệm) ─────────────────────────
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
    p90 = float(np.percentile(db, 90)) if len(db) else -70.0
    floor = float(np.percentile(db, 20)) if len(db) else -70.0
    avail = max(0.0, min(TAIL, total - (ss_ + cut) - 0.03))
    tail_ok = False
    if avail >= 0.12:
        tdb = env_db(pcm(p, ss_ + cut, ss_ + cut + avail))
        tm = float(tdb.max()) if len(tdb) else 0.0
        # đuôi không có tiếng nói: shot thoại thì phải lặng hẳn; shot không thoại chỉ cần không to hơn chính shot đó
        tail_ok = bool(len(tdb)) and (tm < max(p90 - 15, floor + 6) or (not s["lines"] and tm <= p90 + 2))
    st = {"key": key, "ss": ss_, "cut": cut, "nfr": nfr, "plan": s["cut_s"], "crop": [t, b], "lufs": lufs(p, ss_, cut),
          "p90": p90, "floor": floor, "tail": round(avail, 3) if tail_ok else 0.0, "dialogue": bool(s["lines"])}
    json.dump(st, open(jp, "w"))
    return st


def gains(stats):
    """Thoại -19 LUFS. Không thoại: âm nền khớp âm nền giữa các câu thoại cùng cảnh (+6 dB cho tiếng động), trong khoảng -32 … -20 LUFS."""
    clamp = lambda g: max(-15.0, min(10.0, g))
    out = {}
    by_scene = {}
    for c, st in stats.items():
        by_scene.setdefault(c[:2], []).append(c)
    for sc, cs in by_scene.items():
        ref = []
        for c in cs:
            st = stats[c]
            if st["dialogue"]:
                g = 0.0 if st["lufs"] < -60 else clamp(-19.0 - st["lufs"])
                out[c] = g; ref.append(st["floor"] + g)
        rf = float(np.median(ref)) if ref else None
        for c in cs:
            st = stats[c]
            if st["dialogue"]:
                continue
            if st["lufs"] < -60:
                out[c] = 0.0
            elif rf is not None:
                g = clamp(rf + 6 - st["floor"])
                g = min(g, -20.0 - st["lufs"])         # không để shot nền to hơn -20 LUFS
                g = max(g, -32.0 - st["lufs"])         # cũng không chìm dưới -32 LUFS
                out[c] = clamp(g)
            else:
                out[c] = clamp(-27.0 - st["lufs"])
    return out


def order_available():
    return [c for c in SHOTS if c not in CUT_SHOTS and src(c)]


def decorations(av, cold):
    """Chữ và mờ hình cho từng shot, theo vị trí trong phim."""
    deco = {c: {} for c in av}
    if not av:
        return deco
    deco[av[0]]["title"] = True
    if not cold:
        deco[av[0]]["vin"] = 0.8
    names = dict(NAMES); cards = dict(CARDS)
    for i, c in enumerate(av):
        e = EDIT.get(c, {})
        if c in names:
            deco[c]["name"] = names.pop(c)
        for k in sorted(list(cards)):
            if k <= c:
                deco[c]["card"] = cards.pop(k)      # thẻ mốc gần nhất (mốc bị thiếu thì hiện ở shot kế tiếp)
                deco[c]["cs"] = 2                   # kiểu thẻ: chữ có nền mờ để đọc được trên trời sáng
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


def fade_alpha(a, b, f=0.4):
    return f"if(lt(t,{a}),0,if(lt(t,{a + f}),(t-{a})/{f},if(lt(t,{b - f}),1,if(lt(t,{b}),({b}-t)/{f},0))))"


def encode(c, st, gain, dc, tag=""):
    p = src(c); e = EDIT.get(c, {})
    ss, cut, nfr = st["ss"], st["cut"], st["nfr"]
    t, b = st["crop"]
    vf = []
    if t or b:
        keep = (H - t - b) / H - 0.01
        vf.append(f"crop=iw*{keep:.4f}:ih*{keep:.4f}:iw*{(1 - keep) / 2:.4f}:ih*{(t + (H - t - b) / 2) / H - keep / 2:.4f}")
    vf.append(f"scale={W}:{H},setsar=1,fps={FPS}")
    if "blur" in e:            # làm mờ một vùng (chữ/biển hiệu), vẫn là chuỗi -vf một vào một ra
        x, y, w, h = e["blur"]
        vf = [",".join(vf) + f",split[m][b];[b]crop={w}:{h}:{x}:{y},boxblur=12:2[bb];[m][bb]overlay={x}:{y}"]
    if "grade" in e:
        vf.append(e["grade"])
    if dc.get("title"):
        vf.append(f"drawtext=fontfile={FONT_B}:text='{esc(TITLE)}':fontsize=72:fontcolor=white:borderw=2:bordercolor=black@0.55:"
                  f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=(w-text_w)/2:y=(h-text_h)/2-20:alpha='{fade_alpha(0.5, min(cut, 3.8), 0.6)}'")
    if dc.get("card"):
        vf.append(f"drawtext=fontfile={FONT}:text='{esc(dc['card'])}':fontsize=32:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2:"
                  f"box=1:boxcolor=black@0.32:boxborderw=12:x=60:y=50:alpha='{fade_alpha(0.3, min(cut - 0.1, 3.0))}'")
    if dc.get("name"):
        vf.append(f"drawtext=fontfile={FONT}:text='{esc(dc['name'])}':fontsize=30:fontcolor=white:x=60:y=h-110:"
                  f"box=1:boxcolor=black@0.45:boxborderw=14:enable='between(t,0.4,{min(cut - 0.1, 3.4)})'")
    if dc.get("vin"):
        vf.append(f"fade=t=in:st=0:d={dc['vin']}")
    if dc.get("vout"):
        vf.append(f"fade=t=out:st={max(0, cut - dc['vout']):.3f}:d={dc['vout']}")
    vf.append("format=yuv420p")
    ain = max(0.03, dc.get("vin", 0) if not dc.get("title") else 0.03)
    aout = dc.get("aout", 0.04)
    af = f"aresample={SR},volume={gain:.1f}dB,afade=t=in:st=0:d={ain},afade=t=out:st={max(0, cut - aout):.3f}:d={aout},apad"
    dst = os.path.join(NORM, f"{c}{tag}.mp4")      # ghi đè thẳng (thư mục không cho xoá/đổi tên đè)
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss}", "-i", p, "-frames:v", str(nfr), "-vf", ",".join(vf),
         "-af", af, "-t", f"{cut}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "2",
         "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", dst])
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


def norm(budget=150):
    t0 = time.time()
    av, cold, jobs = plan_jobs()
    with ThreadPoolExecutor(3) as ex:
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
        json.dump({"key": k, "cut": st["cut"], "plan": st["plan"], "crop": st["crop"], "gain": round(gain, 1), "lufs_in": st["lufs"],
                   "floor": round(st["floor"], 1), "tail": st["tail"], "deco": dc}, open(os.path.join(NORM, f"{c}{tag}.mp4.json"), "w"))
        return (f"{c}{tag} cut={st['cut']:.2f} (kế hoạch {st['plan']}) viền={st['crop'][0]}/{st['crop'][1]} gain={gain:+.1f}dB "
                f"nền={st['floor'] + gain:.0f}dB đuôi={st['tail']}s {' '.join(dc)}")
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, todo):
            if r:
                done.append(r); print(r)
    left = len(todo) - len(done)
    miss = [c for c in SHOTS if c not in CUT_SHOTS and not src(c)]
    print(f"xong {len(done)} shot, còn {left}" + (f" · thiếu {len(miss)} shot: {' '.join(miss[:30])}{' …' if len(miss) > 30 else ''}" if miss else ""))


def card(fname, text, d=1.8, size=44):
    dst = os.path.join(NORM, fname)
    if not os.path.exists(dst):
        vf = (f"drawtext=fontfile={FONT}:text='{esc(text)}':fontsize={size}:fontcolor=white:"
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


def nframes(s_):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets",
                    "-of", "csv=p=0", s_]).stdout.strip())


def concat():
    av, cold, _ = plan_jobs()
    miss = [c for c in SHOTS if c not in CUT_SHOTS and not src(c)]
    full = not miss
    segs = []     # (đường dẫn, mã shot hoặc None)
    if cold:
        segs += [(os.path.join(NORM, f"{c}_cold.mp4"), None) for c, _, _ in COLD_OPEN]
        segs += [(black(0.5), None), (card("_card_haithangtruoc.mp4", "Hai tháng trước"), None)]
    for i, c in enumerate(av):
        if i and av[i - 1][:2] != c[:2]:
            segs.append((black(), None))
        segs.append((os.path.join(NORM, f"{c}.mp4"), c))
    for s_, _ in segs:
        if not os.path.exists(s_):
            sys.exit(f"Chưa chuẩn hoá: {s_} — chạy 'norm' trước")
    out = os.path.join(PROJ, "phim", "full", "Bat_Com_Cho_Me_FULL.mp4") if full else os.path.join(FILM, "dung-thu", "BCM_dungthu.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    lst = os.path.join(NORM, "list.txt")
    open(lst, "w").writelines(f"file '{s_}'\n" for s_, _ in segs)
    vtmp = os.path.join(NORM, "_v.mp4"); araw = os.path.join(NORM, "_a.raw"); anorm = os.path.join(NORM, "_a.wav")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-an", "-vf", f"setpts=N/({FPS}*TB)", "-vsync", "passthrough",
         "-video_track_timescale", "24000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", vtmp])
    # Tiếng: ghép chính xác từng mẫu theo số khung hình của từng đoạn; trộn đuôi tiếng của shot trước vào đầu shot sau cùng cảnh
    edl = []; t = 0.0; prev = None
    with open(araw, "wb") as fa:
        for s_, c in segs:
            nf = nframes(s_); ns = nf * SR // FPS
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", s_, "-vn", "-ac", "2", "-ar", str(SR), "-af", f"apad,atrim=end_sample={ns}",
                                  "-f", "s16le", "-"], capture_output=True).stdout
            a = np.frombuffer(raw, np.int16).astype(np.int32).reshape(-1, 2).copy()
            if c and prev and prev[:2] == c[:2]:
                tp = os.path.join(NORM, f"{prev}.tail.raw")
                pj = json.load(open(os.path.join(NORM, f"{prev}.mp4.json")))
                if pj.get("tail", 0) > 0 and os.path.exists(tp):
                    tl = np.frombuffer(open(tp, "rb").read(), np.int16).astype(np.int32).reshape(-1, 2)[:len(a)]
                    a[:len(tl)] += tl
            fa.write(np.clip(a, -32768, 32767).astype(np.int16).tobytes())
            edl.append([round(t, 3), round(nf / FPS, 3), c or os.path.basename(s_)]); t += nf / FPS
            prev = c
    json.dump(edl, open(os.path.join(NORM, "edl.json"), "w"))
    # Chuẩn hoá hai lượt -16 LUFS / -1,5 dBTP
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", araw, "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.79:level=false,"
          f"aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo")
    run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-channel_layout", "stereo", "-i", araw, "-af", ln,
         "-ar", str(SR), "-ac", "2", anorm])
    run(["ffmpeg", "-y", "-v", "error", "-i", vtmp, "-i", anorm, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
         "-shortest", "-movflags", "+faststart", out])
    print(("Xong bản FULL: " if full else "Xong bản dựng thử (còn thiếu shot): ") + out, f"· {len(segs)} đoạn · {duration(out):.1f} s")
    if miss:
        print("Thiếu:", " ".join(miss))


if __name__ == "__main__":
    {"norm": norm, "concat": concat}[sys.argv[1]]()

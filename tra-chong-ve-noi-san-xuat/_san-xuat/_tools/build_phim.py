#!/usr/bin/env python3
"""Trả Chồng Về Nơi Sản Xuất — sinh toàn bộ hồ sơ quay từ một nguồn duy nhất (khuôn của Bát Cơm Chờ Mẹ).

Chạy (từ thư mục TikTokSeries):  python3 tra-chong-ve-noi-san-xuat/_san-xuat/_tools/build_phim.py [01 02 ...]
Nguồn:  du_lieu.py (nhân vật, bộ đồ, đạo cụ, bối cảnh) · canh_a.py, canh_b.py, canh_c.py (30 cảnh)
Sinh:   NHAN_VAT_FLOW.md · kich-ban/README.md · kich-ban/canh-NN.md · film/v1/cNN/NN-SS.txt (+ NN-SS_b.txt: thoại dự phòng)
        film/v1/SHOTS.md · film/v1/shots.json · film/v1/KIEM_TRA.md · film/v1/CON_LAI.md · DUNG_PHIM.md
Chuẩn:  Gemini Omni 1.2 Flash · Ingredients · 16:9 · 720p · mỗi shot 4/6/8/10 giây. Không sửa tay các file sinh ra.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from du_lieu import PEOPLE, VOICE, LOOK, PROPS, PLACES, LOC, GRADE, CINE, AVOID, REF_TAIL, ALT, WARD, LIGHT, NEG, STYLE
import canh_a, canh_b, canh_c

TITLE = "Trả Chồng Về Nơi Sản Xuất"
TAG = "TC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = "film/v1"
OMNI_MIN, OMNI_MAX = 3, 15     # Omni 1.2 Flash: 3–15 giây, bước 1 giây (OMNI_FLASH.md)
RATE = 3.6
LEAD, GAP, TAIL = 0.5, 0.5, 0.9
HOLD = 0.8          # khi dựng giữ thêm 0,8 giây phản ứng sau câu cuối (nếu clip còn đủ)
SCENES = {**canh_a.SCENES_A, **canh_b.SCENES_B, **canh_c.SCENES_C}
CHEN = {**canh_a.CHEN, **canh_b.CHEN, **canh_c.CHEN}
ACTS = {1: "Hồi 1 · Nhận đơn", 2: "Hồi 2 · Thuộc bài", 3: "Hồi 3 · Đánh nhầm người", 4: "Hồi 4 · Trả hàng"}
BATCH = {1: ("01", "07"), 2: ("08", "15"), 3: ("16", "23"), 4: ("24", "30")}
TEASER = ["28-02", "03-10", "26-11"]
RISK = ["03-13", "16-04", "24-05", "24-08", "28-02"]   # tạo thử trước
SHORTS = [("Hội có ba không", "01-02", "01-11"), ("Anh ấy đẹp trai chị nhỉ?", "03-07", "03-13"), ("Chồng dạy vợ cách bắt chính mình", "05-02", "05-10"),
          ("Chỗ này phòng em bé", "07-02", "07-07"), ("Vì chị là vợ. Không có chữ cũ", "12-03", "13-07a"), ("Em có bệnh rồi, Ánh ạ", "15-01", "15-08"),
          ("Chồng ngồi trong xe xem", "16-02", "16-12"), ("Riêng. Cho ba đứa", "19-04", "20-17"), ("Em cũng không nhận!", "24-05", "26-16a"),
          ("Tôi đẻ ra, tôi nhận", "28-02", "29-05"), ("Nơi sản xuất nghe", "30-12", "30-16")]

# Đánh số lại theo thứ tự (shot chèn khai báo dạng "NN-SSa"); các tham chiếu ở trên dùng mã khai báo.
DECLARED, MAP = [], {}
for _sc, _S in SCENES.items():
    _new = []
    for _i, _s in enumerate(_S["shots"], 1):
        DECLARED.append(_s[0]); MAP[_s[0]] = f"{_sc}-{_i:02d}"
        _new.append((MAP[_s[0]],) + tuple(_s[1:]))
    _S["shots"] = _new
TEASER = [MAP[k] for k in TEASER]; RISK = [MAP[k] for k in RISK]
CHEN = {MAP[k]: v for k, v in CHEN.items()}
SHORTS = [(t, MAP[a], MAP[z]) for t, a, z in SHORTS]

def isx(c): return c.startswith("X|")
def syl(text): return len(re.findall(r"[^\s.,!?…:;]+", text))

def speaker(c):
    if isx(c):
        _, desc, voice = c.split("|")
        return "an unnamed person (" + desc.split(",")[0].replace("an unnamed ", "") + ")", voice
    per = LOOK[c][0]
    return "@" + per, PEOPLE[per]["voice"]

def who_vn(c):
    return c.split("|")[1].split(",")[0].replace("an unnamed ", "") if isx(c) else PEOPLE[LOOK[c][0]]["vn"]

def timing(shot):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    t, out = LEAD, []
    for c, s in lines:
        d = max(0.8, syl(s) / RATE)
        out.append((c, s, round(t, 1), round(t + d, 1)))
        t += d + GAP
    need = (t - GAP + TAIL) if lines else mind
    import math
    # shot thoại: đúng thời lượng thoại + 0,6 giây thở; shot không thoại: giữ số giây tối thiểu đã định
    dur = max(OMNI_MIN, math.ceil((need + 0.6) if lines else mind))
    dur = dur if dur <= OMNI_MAX else None
    cut = round(min(dur, need + HOLD), 1) if lines else mind
    return out, dur, cut

def alt_text(s):
    for a, b in ALT:
        s = s.replace(a, b)
    return s

SCALE_WORDS = [("extreme close-up", "ECU"), ("macro", "ECU"), ("medium close-up", "MCU"), ("close-up", "CU"), ("over-the-shoulder", "OTS"),
               ("two-shot", "MS"), ("medium", "MS"), ("wide", "WS"), ("establishing", "EWS")]
MOVES = ("locked off", "push", "pull", "tracking", "pan", "handheld", "rack", "dolly", "crane", "arc")
def scale_of(cam):
    c = cam.lower()
    return next((k for w, k in SCALE_WORDS if w in c), "MS")

def split_cam(cam):
    parts = [x.strip() for x in cam.split(",")]
    mv = [x for x in parts if any(m in x.lower() for m in MOVES)]
    fr = [x for x in parts if x not in mv]
    framing = ", ".join(fr) or cam
    move = "; ".join(mv) or "locked-off static"
    move = move.replace("locked off", "locked-off static")
    return framing[0].upper() + framing[1:], move[0].upper() + move[1:]

def name_of(c):
    if isx(c):
        d = c.split("|")[1].split(",")[0].replace("an unnamed ", "the ")
        return d.replace("the a ", "the ")
    return PEOPLE[LOOK[c][0]]["vn"]

def tone_of(c):
    v = c.split("|")[2] if isx(c) else PEOPLE[LOOK[c][0]]["voice"]
    parts = [x.strip() for x in v.split(",")]
    return parts[1] if len(parts) > 1 else parts[0]

def human(action):
    # tên khóa trong dữ liệu -> tên hiển thị tiếng Việt
    for k, p in PEOPLE.items():
        action = re.sub(rf"\b{k}\b", p["vn"], action)
    return action

def prompt(shot, act, alt=False):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    if alt:
        lines = [(c, alt_text(t)) for c, t in lines]
        shot = (code, name, mind, place, looks, cam, action, lines, extra)
    timed, dur, _ = timing(shot)
    framing, move = split_cam(cam)
    chars = [c for c in looks if c in LOOK]
    props = [c for c in looks if c in PROPS]
    xs = list(dict.fromkeys([c for c in looks if isx(c)] + [c for c, _ in lines if isx(c)]))
    out = [f"{framing}. One continuous {dur}s shot, no cuts."]
    pl = PLACES[place][0]
    out.append(f"Setting: {pl.split(':')[0] if len(pl) > 160 else pl.rstrip('.')}." + (" Location as the attached image." if LOC.get(place) else ""))
    if chars:
        who = "; ".join(f"{PEOPLE[LOOK[c][0]]['vn']} ({WARD[c]})" for c in chars)
        out.append(f"Characters, as the attached references: {who}.")
        if {"Anh", "Han"} <= {LOOK[c][0] for c in chars}:
            out.append("Hân stands half a head taller than Ánh.")
    for x in xs:
        d = x.split('|')[1].replace('an unnamed ', 'a ').replace('a old', 'an old').replace('a upset', 'an upset')
        out.append(f"Also in frame: {d}.")
    if props:
        out.append("Props as attached: " + "; ".join(PROPS[p][1].split(";")[0].split(",")[0] for p in props) + ".")
    act_txt = human(action).rstrip(".")
    # nhịp theo giây (fk-scriptwriter §C2, §I2)
    beats = []
    if timed:
        beats.append(f"From 0s: {act_txt}.")
        for c, t, a, b in timed:
            beats.append(f'{a:.1f}-{b:.1f}s: {name_of(c)} says: "{t}" (no subtitles) — {tone_of(c)}.')
        last = timed[-1][3]
        who = name_of(timed[-1][0]) if not isx(timed[-1][0]) else "the speaker"
        beats.append(f"{last:.1f}-{dur}s: silence; {who} holds the look, no one speaks.")
    else:
        a = max(1, round(dur * 0.4)); b = max(a + 1, round(dur * 0.8))
        beats.append(f"0-{a}s: {act_txt}.")
        beats.append(f"{a}-{dur}s: the moment settles; hold, small natural movement only.")
    out += beats
    out.append(f"Camera: {move}.")
    out.append(f"Lighting: {LIGHT[place]}. {STYLE}. {GRADE[act]}")
    aud = f"Audio: {PLACES[place][1]}." + (f" SFX: {extra}." if extra else "")
    if timed:
        aud += " Dialogue: Northern Vietnamese, lip-synced, each line once, only the speaker's lips move."
        if "P_LOA" in props:
            aud += " The loudspeaker voice is recorded clean and close."
    else:
        aud += " No dialogue, mouths closed."
    out.append(aud + " No music.")
    out.append(f"Negative: {NEG}.")
    return "\n".join(out) + "\n"

def ref_prompt(code):
    per, flow, outfit, _, note = LOOK[code]
    return f"Full-body photorealistic character reference of {PEOPLE[per]['face']}, wearing {outfit}{REF_TAIL}"

def edit_prompt(code):
    per, flow, outfit, _, note = LOOK[code]
    return f"Same person, same face, same height and hair, exactly. Now wearing {outfit}. Full body, plain light-grey studio background."

def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)

def flow_name(c): return LOOK[c][1] if c in LOOK else PROPS[c][0]
def refs(s):
    r = [flow_name(c) for c in s[4] if not isx(c)]
    if LOC.get(s[3]): r.append(LOC[s[3]])
    return r
def has_danh(s): return any("đánh" in t.lower() for _, t in s[7])

# ───────────────────────── CỔNG KIỂM TRA ─────────────────────────
def gate():
    errs, warns = [], []
    seen, prev_cam, used_looks, used_props, used_places = set(), None, set(), set(), set()
    prev_scale, prev_lines, prev_cast = None, False, None
    for k in set(DECLARED):
        if DECLARED.count(k) > 1: errs.append(f"{k}: trùng mã khai báo")
    order = list(SCENES)
    if order != [f"{i:02d}" for i in range(1, 31)]: errs.append("Cảnh không đủ 01–30 theo thứ tự")
    for sc, S in SCENES.items():
        for i, s in enumerate(S["shots"], 1):
            code, name, mind, place, looks, cam, action, lines, extra = s
            if code in seen: errs.append(f"{code}: trùng mã")
            seen.add(code)
            timed, dur, cut = timing(s)
            if place not in PLACES: errs.append(f"{code}: bối cảnh {place} chưa khai báo")
            used_places.add(place)
            for c in looks:
                if not isx(c) and c not in LOOK and c not in PROPS: errs.append(f"{code}: {c} không có trong LOOK/PROPS")
                if c in LOOK: used_looks.add(c)
                if c in PROPS: used_props.add(c)
            if dur is None: errs.append(f"{code}: thoại quá dài, vượt 15 giây")
            for c, t in lines:
                if '"' in t or "“" in t: errs.append(f"{code}: thoại có ngoặc kép")
                if not isx(c) and c not in looks: errs.append(f"{code}: người nói {c} không có trong khung")
                if syl(t) > 16: warns.append(f"{code}: câu {syl(t)} âm tiết, dài — kiểm tra khẩu hình")
            if len({c for c, _ in lines}) > 2: errs.append(f"{code}: hơn 2 người nói trong một shot")
            nref = len([c for c in looks if not isx(c)]) + (1 if LOC.get(place) else 0)
            if nref > 7: errs.append(f"{code}: {nref} ảnh tham chiếu, quá 7")
            n_named = len([c for c in looks if c in LOOK])
            if n_named >= 3: errs.append(f"{code}: {n_named} nhân vật có tham chiếu trong một shot — chuẩn fk-scriptwriter tối đa 2")
            wc = len(prompt(s, S["act"]).rsplit("\nNegative:", 1)[0].split())
            if wc > 160: warns.append(f"{code}: prompt {wc} từ (không tính Negative), chuẩn 100–150")
            sc_ = scale_of(cam)
            if prev_scale == sc_ and prev_cast == tuple(looks): warns.append(f"{code}: cùng cỡ cảnh {sc_} và cùng người với shot liền trước")
            prev_cast = tuple(looks)
            prev_scale, prev_lines = sc_, bool(lines)
            for bad in ('"', "logo", "METACREW"):
                if bad in action: errs.append(f"{code}: hành động chứa '{bad}'")
            if re.search(r"slap|punch|push(es|ed)? (her|him)|grab(s|bed)? (her|his)|hit(s)? ", action.lower()): errs.append(f"{code}: hành động có động tay")
            if prev_cam == (cam, tuple(looks)): warns.append(f"{code}: trùng cả máy lẫn người với shot trước")
            prev_cam = (cam, tuple(looks))
    for c in LOOK:
        if c not in used_looks: warns.append(f"Bộ đồ {c} không được shot nào dùng")
    for c in PROPS:
        if c not in used_props: warns.append(f"Đạo cụ {c} không được shot nào dùng")
    for k in PLACES:
        if k not in used_places: warns.append(f"Bối cảnh {k} không được shot nào dùng")
    for k in TEASER + RISK + list(CHEN):
        if k not in seen: errs.append(f"Tham chiếu tới shot {k} không tồn tại")
    return errs, warns

# ───────────────────────── XUẤT FILE ─────────────────────────
def main():
    only = sys.argv[1:] or list(SCENES)
    errs, warns = gate()
    allshots = [(sc, S, s) for sc, S in SCENES.items() for s in S["shots"]]
    data, md = [], [f"# {TITLE} — Danh sách shot (bản 1)", "",
                    "*Sinh bởi `_tools/build_phim.py`.* Flow: **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x2. "
                    f"Đính kèm đúng các nhân vật/bối cảnh/đạo cụ ghi ở mỗi shot. Tên trên Flow: `{TAG}-<shot> · <tên>`. "
                    "Shot có dấu ⓑ có thêm file `_b.txt`: thoại dự phòng nếu Flow chặn chữ \"đánh\".", ""]
    tot_gen = tot_cut = 0
    n_alt = 0
    for sc, S in SCENES.items():
        md += [f"## Cảnh {sc} · {S['ten']}", f"*{S['khi']} · {S['noi']}*", "",
               "| Shot | Tạo (s) | Dùng (s) | Đính trên Flow | Thoại |", "|---|---|---|---|---|"]
        flows = []
        for s in S["shots"]:
            for f in refs(s):
                if f not in flows: flows.append(f)
        scene_md = [f"# Cảnh {sc} · {S['ten']}", "", f"**{ACTS[S['act']]}** · {S['khi']} · {S['noi']}", "",
                    "## Ảnh tham chiếu cần đính (tên trên Flow)", ""] + [f"- {f}" for f in flows] + ["",
                    "## Bảng shot", "", "| Shot | Tên | Tạo | Dùng | Máy | Hành động | Đính | Thoại |", "|---|---|---|---|---|---|---|---|"]
        for s in S["shots"]:
            timed, dur, cut = timing(s)
            tot_gen += dur or 0; tot_cut += cut
            alt = has_danh(s)
            if sc in only:
                write(f"{FILM}/c{sc}/{s[0]}.txt", prompt(s, S["act"]))
                if alt: write(f"{FILM}/c{sc}/{s[0]}_b.txt", prompt(s, S["act"], alt=True))
            n_alt += alt
            att = ", ".join(refs(s)) or "— (chỉ prompt)"
            dl = " / ".join(f"{who_vn(c)}: {t}" for c, t in s[7])
            mk = " ⓑ" if alt else ""
            md.append(f"| {s[0]} · {s[1]}{mk} | {dur} | {cut} | {att} | {dl} |")
            scene_md.append(f"| {s[0]}{mk} | {s[1]} | {dur}s | {cut}s | {s[5]} | {s[6]} | {att} | {dl} |")
            data.append(dict(shot=s[0], scene=sc, name=s[1], duration_s=dur, cut_s=cut, place=s[3], refs=refs(s),
                             lines=[dict(speaker=who_vn(c), text=t, start=a, end=b) for c, t, a, b in timed],
                             prompt_file=f"{FILM}/c{sc}/{s[0]}.txt", alt_prompt_file=(f"{FILM}/c{sc}/{s[0]}_b.txt" if alt else None),
                             model="omni_flash 1.2", aspect="16:9", resolution="720p"))
        md.append("")
        write(f"kich-ban/canh-{sc}.md", "\n".join(scene_md) + "\n")
    n = len(allshots)
    cards = 2 + 30 * 2.5 + 8 + 6
    md.append(f"**Tổng {n} shot · tạo {tot_gen} giây ({tot_gen/60:.1f} phút tín dụng Flow, x2 = {2*tot_gen/60:.1f}) · "
              f"dùng khi dựng ≈ {tot_cut/60:.1f} phút, cộng tua trước, tiêu đề, thẻ chữ ≈ {(tot_cut+cards)/60:.1f} phút.**")
    write(f"{FILM}/SHOTS.md", "\n".join(md) + "\n")
    write(f"{FILM}/shots.json", json.dumps(data, ensure_ascii=False, indent=1))

    rd = [f"# {TITLE} — Kịch bản từng cảnh", "", "*Sinh bởi `_tools/build_phim.py` từ `CAU_CHUYEN.md`.*", "",
          f"**{len(SCENES)} cảnh · {n} shot · dựng ≈ {(tot_cut+cards)/60:.1f} phút (kể cả thẻ chữ).**", "",
          "| Cảnh | Tên | Hồi | Thẻ chữ / thời điểm | Shot | Dùng (s) |", "|---|---|---|---|---|---|"]
    for sc, S in SCENES.items():
        rd.append(f"| [{sc}](canh-{sc}.md) | {S['ten']} | {ACTS[S['act']]} | {S['khi']} | {len(S['shots'])} | {round(sum(timing(s)[2] for s in S['shots']))} |")
    write("kich-ban/README.md", "\n".join(rd) + "\n")

    # Nhân vật Flow
    nv = [f"# {TITLE} — Nhân vật, bộ đồ, đạo cụ, bối cảnh trên Flow", "",
          "*Sinh bởi `_tools/build_phim.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Thứ tự tạo: (1) bộ gốc ★ của từng người bằng **Prompt đầy đủ** (ảnh dọc 9:16, toàn thân); (2) bộ còn lại: đính ảnh bộ gốc rồi dùng "
          "**Prompt sửa** để giữ nguyên khuôn mặt; (3) đạo cụ: ảnh ngang 16:9; (4) bối cảnh: ảnh ngang 16:9, không người.", "",
          "**Chiều cao:** tạo ảnh ★ của Ánh và Hân cùng tỉ lệ khung, Hân cao hơn Ánh nửa cái đầu. Chi tiết ghế phụ (05-09) dựa vào điều này.", "",
          "## Khóa mặt và giọng", "", "Mọi bộ đồ của cùng một người dùng **cùng một giọng Flow**.", "",
          "| Tag | Nhân vật | Khuôn mặt | Giọng mô tả | Giọng Flow |", "|---|---|---|---|---|"]
    for k, p in PEOPLE.items():
        nv.append(f"| `@{k}` | {p['vn']} | {p['face']} | {p['voice']} | {VOICE[k]} |")
    nv += ["", f"## {len(LOOK)} bộ đồ", "", "| Mã | Tên trên Flow | Cảnh dùng | Ghi chú | Prompt sửa (từ ảnh gốc) | Prompt đầy đủ |", "|---|---|---|---|---|---|"]
    for c, (per, flow, outfit, scenes, note) in LOOK.items():
        star = "★" in note
        nv.append(f"| {c}{' ★' if star else ''} | {flow} | {scenes} | {note.replace('★', '').strip()} | "
                  f"{'— (tạo bằng prompt đầy đủ)' if star else edit_prompt(c)} | {ref_prompt(c)} |")
    nv += ["", f"## {len(PROPS)} đạo cụ", "", "| Mã | Tên trên Flow | Prompt |", "|---|---|---|"]
    for c, (flow, desc) in PROPS.items():
        nv.append(f"| {c} | {flow} | Photorealistic product-style reference photo of {desc}, on a plain light-grey background, soft even light, 16:9, 8K. No text, no logos. |")
    inv = {}
    for k, v in LOC.items(): inv.setdefault(v, []).append(k)
    nv += ["", f"## {len(inv)} bối cảnh (ảnh 16:9, không người)", "", "| Tên trên Flow | Bối cảnh trong script | Prompt |", "|---|---|---|"]
    for v, ks in inv.items():
        nv.append(f"| {v} | {', '.join(ks)} | Photorealistic establishing photo, no people, 16:9, 8K, no text, no signs: {PLACES[ks[0]][0]} |")
    nv += ["", "## Cảnh nào dùng bộ nào", "", "| Cảnh | Bộ đồ và đạo cụ |", "|---|---|"]
    for sc, S in SCENES.items():
        u = []
        for s in S["shots"]:
            for c in s[4]:
                if not isx(c) and c not in u: u.append(c)
        nv.append(f"| {sc} | {', '.join(u)} |")
    write("NHAN_VAT_FLOW.md", "\n".join(nv) + "\n")

    # Còn lại phải tạo: theo đợt
    cl = [f"# {TITLE} — Shot cần tạo trên Flow", "", "*Sinh bởi `_tools/build_phim.py`.* Tạo tay từng shot (bài học 15 của *Bát Cơm Chờ Mẹ*: không gửi Flow bằng script). "
          "Đặt tên trên Flow `" + TAG + "-<shot> · <tên>`, tải về đặt tên `" + TAG + "-<shot>_<id8>.mp4` vào `film/v1/clips/`.", "",
          "## Đợt 0 · Tạo thử (trước mọi đợt)", "", "Các shot có chữ \"đánh\" hoặc cảnh đối đầu. Bị chặn thì dùng file `_b.txt` cùng tên.", ""]
    cl += [f"- [ ] `{k}` → `film/v1/c{k[:2]}/{k}.txt`" for k in RISK]
    for b, (a, z) in BATCH.items():
        cl += ["", f"## Đợt {b} · {ACTS[b]} (cảnh {a}–{z})", ""]
        for sc, S, s in allshots:
            if a <= sc <= z:
                cl.append(f"- [ ] `{s[0]}` {s[1]} · {timing(s)[1]}s{' · ⓑ' if has_danh(s) else ''}")
    write(f"{FILM}/CON_LAI.md", "\n".join(cl) + "\n")

    # Kế hoạch dựng
    dp = [f"# {TITLE} — Kế hoạch dựng", "", "*Sinh bởi `_tools/build_phim.py`.*", "",
          "## Thứ tự", "", f"1. **Tua trước (≈8 giây):** {' → '.join(TEASER)} (cắt ngắn mỗi shot còn 2–3 giây), màn đen, thẻ chữ *Bảy ngày trước*.",
          f"2. Cảnh 01–30 đúng thứ tự. Tiêu đề **TRẢ CHỒNG VỀ NƠI SẢN XUẤT** đặt sau {MAP['01-03']} (câu loa phường), màn đen 2 giây.",
          f"   Mỗi shot có thoại: giữ thêm {HOLD} giây phản ứng sau câu cuối (đã tính trong cột *Dùng*).",
          f"3. Thẻ chữ đầu cảnh theo cột *Thẻ chữ* dưới đây (chỉ hiện khi đổi ngày). Thẻ *Còn năm ngày* sau {MAP['06-08']}.",
          f"4. Thẻ kết sau {MAP['30-16']}: *Ví mới bị giật. Chồng thì tự đi.*", "",
          "## Thẻ chữ", "", "| Trước shot | Thẻ |", "|---|---|"]
    last = None
    for sc, S in SCENES.items():
        day = S["khi"].split(" · ")[0]
        if day.startswith(("NGÀY", "MỘT")) and day != last:
            dp.append(f"| {sc}-01 | {day} |")
            last = day
    dp += ["", "## Chèn tiếng khi dựng", "", "| Sau shot | Người | Câu | Cách làm |", "|---|---|---|---|"]
    for k, (per, line) in CHEN.items():
        dp.append(f"| {k} | {PEOPLE[per]['vn']} (giọng Flow {VOICE[per]}) | {line} | Lấy từ một clip của Trâm có câu này hoặc tạo bằng cùng giọng; lọc băng hẹp như loa điện thoại, đặt dưới tiếng nước chảy |")
    dp += ["", "## Âm thanh", "",
           "- Giọng loa: thêm méo nhẹ (lọc băng 300–3.400 Hz, bão hòa nhẹ, vang ngắn) cho các câu nói vào loa: " + ", ".join(MAP[k] for k in ("01-03", "23-01", "28-02", "28-03", "30-11a", "30-16")) + ".",
           "- Nhạc: lót nhẹ dưới thẻ chữ và các nhịp lớn (" + ", ".join(MAP[k] for k in ("03-08", "12-05", "16-11", "20-12", "24-09", "28-10", "30-16")) + "). Nhạc và tiếng môi trường hạ 12–15 dB khi có thoại (fk-sound-design §3).",
           "- Master: −14 LUFS, đỉnh −1 dBTP, LRA 7–10 (fk-sound-design §5): `loudnorm=I=-14:LRA=7:TP=-1.0`.",
           "- Thẻ NGÀY 1–7 và MỘT THÁNG SAU làm như bumper 3,5 giây (fk-cinematic-transitions §2): nền đen #08080A, chữ serif vàng #E6C280, zoom chậm 1.0→1.04, vào/ra từ đen 0,8 giây, lót tiếng trầm 40–60 Hz.",
           "- Còi: " + ", ".join(MAP[k] for k in ("01-02", "23-09", "24-07")) + " giữ tiếng gốc; nếu clip không có tiếng còi thì chèn.", "",
           "## Soát", "", "Sau mỗi đợt: ghép bản dựng thử của đợt đó, chạy skill `review-phim`, ghi kết quả vào `film/v1/REVIEW.md` theo bảng của skill. "
           "Sửa xong mới sang đợt sau.", "",
           "## Shorts (cắt từ bản dựng)", ""]
    for i, (t, a, z) in enumerate(SHORTS, 1):
        dp.append(f"{i}. **{t}** · {a} → {z}")
    write("DUNG_PHIM.md", "\n".join(dp) + "\n")

    kt = ["# Cổng kiểm tra tự động", "", f"Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}** · Shot có thoại dự phòng: **{n_alt}**", ""]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    write(f"{FILM}/KIEM_TRA.md", "\n".join(kt) + "\n")
    print(n, "shot · tạo", tot_gen, "s · dựng", round(tot_cut), "s (+thẻ ≈", round(cards), "s) ·", len(errs), "lỗi,", len(warns), "cảnh báo,", n_alt, "shot có _b")
    for e in errs: print("LỖI", e)
    for w in warns: print("CB", w)
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())

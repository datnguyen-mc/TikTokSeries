#!/usr/bin/env python3
"""Sinh PHAN_CANH_OMNI.json cho "Tổng Tài Vì Gái Mất Trắng" từ dữ liệu gọn ở data_a/b/c.py.

    python3 tong-tai-vi-gai-mat-trang/_parts/gen.py          # ghi JSON + kiểm tra
    python3 tong-tai-vi-gai-mat-trang/_parts/gen.py --plan   # + khung thoại từng clip

Mỗi clip chỉ khai báo nhân vật, lượt thoại (người nói, câu, nhịp, sắc thái), hành động khi nói
và hành động kết; 15 bước (mỗi giây một bước) và 3–5 cảnh quay được dựng tự động theo
khung thoại mà compiler tính, nên khẩu hình luôn khớp người đang nói.
"""
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = os.path.dirname(HERE)
REPO = os.path.dirname(SERIES)
sys.path.insert(0, os.path.join(REPO, "flowkit", "scripts"))
import build_omni_horror_prompts as B  # noqa: E402

HEADER = {
    "series": "tong-tai-vi-gai-mat-trang",
    "title": "Tổng Tài Vì Gái Mất Trắng",
    "clip_seconds": 15,
    "language": "vi-nam",
    "style": "Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.",
    "lighting": "Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.",
    "voice_common": "every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.",
    "characters": {
        "@Diep": {"name": "Diệp", "anchor": "Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.",
                  "voice": "woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet", "rate": 4.0},
        "@Khang": {"name": "Khang", "anchor": "Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.",
                   "voice": "man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured", "rate": 4.0},
        "@Tuyet": {"name": "Tuyết", "anchor": "Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.",
                   "voice": "young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat", "rate": 4.0},
        "@BaHao": {"name": "Bà Hảo", "anchor": "Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; purple floral silk blouse, black trousers, a jade bangle, black loafers.",
                   "voice": "old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical", "rate": 3.8},
        "@Linh": {"name": "Linh", "anchor": "Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; white short-sleeve school shirt, navy pleated skirt, white sneakers.",
                  "voice": "girl of 14, clear bright teenage voice, Southern accent, quick and sharp", "rate": 4.0},
        "@Bong": {"name": "Bống", "anchor": "Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.",
                  "voice": "boy of 6, high small child's voice, Southern accent, earnest", "rate": 3.8},
        "@ChuTu": {"name": "Chú Tư", "anchor": "Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.",
                   "voice": "man of 58, calm dry tenor, unhurried Southern speech, plain and honest", "rate": 4.0},
        "@BaPhuong": {"name": "Bà Phượng", "anchor": "Bà Phượng, 52, a tycoon's formidable wife; tall, sleek black bob, sharp cheekbones, dark red lipstick; black tailored dress, a pearl necklace, cream structured handbag with no logo.",
                      "voice": "woman of 52, low cool contralto, crisp Southern Sài Gòn accent, unhurried and icy", "rate": 4.0},
    },
}

SETTINGS = {
    "VILLA_GATE_RAIN": ("The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.", "the rainy villa courtyard"),
    "VILLA_DINING": ("The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.", "the long marble dining room"),
    "CEO_OFFICE": ("A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.", "the glass-walled office"),
    "PENTHOUSE": ("A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.", "the penthouse living room"),
    "PENTHOUSE_HALL": ("The private marble hallway outside a penthouse door at night: a heavy dark door with a digital keypad lock, cold strip lights, a polished floor, an elevator lobby at the far end.", "the marble hallway"),
    "MALL": ("The bright atrium of a luxury Sài Gòn shopping mall: a glossy marble floor, blurred designer shop windows with no readable signs, a small café counter, shoppers far away and out of focus.", "the mall atrium"),
    "YACHT": ("The rear deck of a white yacht off Phú Quốc island at sunset: cream sun loungers, two champagne glasses on a low table, a turquoise sea and a golden sky.", "the yacht deck at sunset"),
    "MEETING_ROOM": ("A furniture company meeting room in the afternoon: a long dark wooden table with untouched glasses of tea, empty leather chairs, a sample sofa in the corner, a large window over the city, flat afternoon light.", "the meeting room"),
    "COURT_HALL": ("A quiet courthouse corridor in Sài Gòn: long wooden benches against a cream wall, the closed heavy wooden doors of a hearing room, cold white ceiling light, a tiled floor.", "the courthouse corridor"),
    "RENTED_ROOM": ("A cramped twelve-square-metre rented room in a Sài Gòn alley at night: a thin mattress on the tiled floor, a mini gas stove, an old rice cooker, a standing fan, a metal door, a single fluorescent tube light, clothes hanging on a wall hook.", "the tiny rented room"),
    "RENTED_HALL": ("The narrow open-air corridor of a row of rented rooms on a rainy night: identical metal doors side by side, washing lines, potted plants, rain splashing from the roof edge, a dim yellow bulb.", "the rainy corridor of rented rooms"),
    "PAWN_SHOP": ("A small pawnshop at night: a glass counter with old watches and gold chains, a metal grille, a single bright lamp, dim walls.", "the pawnshop counter"),
    "RICE_STALL": ("A small cơm tấm rice stall at the mouth of a Sài Gòn alley in the morning: a charcoal grill with pork chops smoking, a big pot of broken rice, trays of pickles, low plastic stools and a folding table, motorbikes passing, warm morning sun.", "the rice stall at the alley mouth"),
    "RICE_SHOP": ("A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.", "the busy little restaurant"),
    "STREET_DAY": ("A busy Sài Gòn street at noon: rows of motorbikes, street trees, shop fronts with no readable signs, bright hard sunlight.", "the noon street"),
    "TUYET_ROOM": ("A cheap rented room at midnight: bare walls, a narrow bed, a cardboard box of lipsticks, a ring light on a stand, a phone on a small tripod, one suitcase, a dim desk lamp.", "the bare rented room"),
    "SMALL_HOUSE": ("A small rented house in a Sài Gòn alley in the evening: a family meal laid out on a mat on the tiled floor, a small ancestor altar, a window with a pot of flowers, a birthday cake with lit candles, warm yellow lamp light.", "the small lamp-lit house"),
}

CAM = {"@Diep": "the mother", "@Khang": "the man in his forties", "@Tuyet": "the young woman", "@BaHao": "the old woman",
       "@Linh": "the teenage girl", "@Bong": "the little boy", "@ChuTu": "the grey-haired accountant", "@BaPhuong": "the woman in black"}
MOVES = ["slow push-in", "locked off", "gentle handheld drift", "slow dolly to the side", "slow pull-back"]
ADV = {"fast": "quickly", "normal": "at an even pace", "slow": "slowly and softly"}
GEST = ["eyes fixed on {L}", "one hand moving with the words", "leaning slightly forward", "head tilting a little", "brows drawn together as the words come"]

WARD = {}  # filled by data files: WARD[clip_id] = {"@Tag": outfit}


def S(num, title, time_of_day, location, axis, props, setting, sfx, clips):
    return dict(num=num, title=title, tod=time_of_day, location=location, axis=axis, props=props, setting=setting, sfx=sfx, clips=clips)


def C(chars, turns, do, end, cont="cut", setting=None, wardrobe=None, extras=None, intercut=False):
    return dict(chars=chars, turns=turns, do=do, end=end, cont=cont, setting=setting, wardrobe=wardrobe, extras=extras, intercut=intercut)


def build_clip(header, sc, k, spec, prev_setting_key):
    cid = f"{sc['num']:02d}.{k + 1}"
    skey = spec["setting"] or sc["setting"]
    c = {"id": cid, "chars": spec["chars"],
         "turns": [{"speaker": t[0], "line": t[1], "pace": t[2], **({"tone": t[3]} if len(t) > 3 and t[3] else {})} for t in spec["turns"]],
         "continuity": spec["cont"], "sfx": spec.get("sfx") or sc["sfx"]}
    if spec["setting"]:
        c["setting"] = SETTINGS[skey][0]
    if spec["wardrobe"]:
        c["wardrobe"] = spec["wardrobe"]
    if spec["extras"]:
        c["extras"] = spec["extras"]
    if spec["intercut"]:
        c["intercut"] = True
    c["_dialogue_only"] = True
    return c, skey


def fill_visuals(header, sc_json, i, c, spec, skey, clip_no):
    D = 15
    cont = B.effective_continuity(sc_json["clips"], i, sc_json["setting"])
    c["steps"] = ["."] * D  # multi-shot clip: speech starts at 0.4s (talks_from_start)
    plan = B.speech_plan(header, c, cont, D, clamp=False)
    chars = c["chars"]
    def other(sp):
        o = [x for x in chars if x != sp]
        return o[0] if o else None
    # who talks in each second
    owner = []
    for s in range(D):
        best, ov = None, 0.0
        for k, (sp, ln, a, b) in enumerate(plan):
            o = min(b, s + 1) - max(a, s)
            if o > ov:
                best, ov = k, o
        owner.append(best if ov >= 0.25 else None)
    owner[0] = 0  # Omni talks from the first frame
    steps, g = [], 0
    end = spec["end"] if isinstance(spec["end"], list) else [spec["end"]]
    tail_i = 0
    for s in range(D):
        k = owner[s]
        if k is None:
            nxt = next((owner[x] for x in range(s + 1, D) if owner[x] is not None), None)
            if nxt is not None:
                sp = plan[nxt][0]
                steps.append(f"{sp} draws a short breath, mouth closed, about to answer.")
            else:
                steps.append(end[min(tail_i, len(end) - 1)] if tail_i < len(end) else
                             f"Nobody speaks; {' and '.join(chars)} hold still, mouths closed, as the moment settles.")
                tail_i += 1
            continue
        sp, t = plan[k][0], c["turns"][k]
        L = other(sp)
        first = s == 0 or owner[s - 1] != k
        last = s == D - 1 or owner[s + 1] != k
        adv = ADV[t["pace"]]
        if first:
            txt = f"{sp} {spec['do'][k]}, speaking {adv}"
            if L:
                txt += f", while {L} listens with mouth closed"
        elif last:
            txt = f"{sp} says the last words, then closes the mouth"
            if L:
                txt += f" and looks at {L}"
        else:
            gest = GEST[g % len(GEST)]; g += 1
            if "{L}" in gest:
                gest = gest.format(L=L) if L else "eyes moving around the room"
            txt = f"{sp} keeps speaking {adv}, {gest}"
        steps.append(txt + ".")
    # shots: one per turn, then a tail shot if there is room
    bounds = []
    tprev = 0
    for k, (sp, ln, a, b) in enumerate(plan):
        u = min(D, max(tprev + 2, math.ceil(b)))
        if k == len(plan) - 1 and D - u < 2:
            u = D
        bounds.append((u, k))
        tprev = u
    if tprev < D:
        bounds.append((D, None))
    fixed = []
    for u, k in bounds:  # every shot lasts at least 2s
        while fixed and u - (fixed[-2][0] if len(fixed) > 1 else 0) < 4 and u - fixed[-1][0] < 2:
            fixed.pop()
        if fixed and u - fixed[-1][0] < 2:
            fixed.pop()
        fixed.append((u, k))
    bounds = fixed
    while len(bounds) < 3:  # split the longest shot
        spans = [(u - (bounds[j - 1][0] if j else 0), j) for j, (u, k) in enumerate(bounds)]
        ln, j = max(spans)
        start = bounds[j - 1][0] if j else 0
        mid = start + ln // 2
        bounds.insert(j, (mid, bounds[j][1]))
    while len(bounds) > 5:
        bounds.pop(-2)
    move = MOVES[clip_no % len(MOVES)]
    place = SETTINGS[skey][1]
    shots, last_kind = [], None
    for j, (u, k) in enumerate(bounds):
        if k is None:
            if len(chars) >= 2:
                cam = f"35mm medium two-shot of {CAM[chars[0]]} and {CAM[chars[1]]}, {move}"; kind = "two"
            else:
                cam = f"24mm wide shot of {place}, {move}"; kind = "wide"
            if kind == last_kind:
                cam = f"24mm wide shot of {place}, {move}"; kind = "wide"
        else:
            sp = plan[k][0]; L = other(sp)
            opts = [("medium", f"50mm medium shot of {CAM[sp]}, {move}"), ("close", f"85mm close-up of {CAM[sp]}, locked off")]
            if L:
                opts.append(("ots", f"40mm over-the-shoulder shot from behind {CAM[L]} onto {CAM[sp]}, {move}"))
            pick = opts[(k + clip_no) % len(opts)]
            if pick[0] == last_kind:
                pick = opts[(k + clip_no + 1) % len(opts)]
            kind, cam = pick
        if shots and B.shot_scale(cam) and B.shot_scale(cam) == B.shot_scale(shots[-1]["camera"]):
            alts = [f"85mm close-up of {CAM[plan[k][0]]}, locked off"] if k is not None else []
            alts.append(f"24mm wide shot of {place}, {move}")
            cam = next(a for a in alts if B.shot_scale(a) != B.shot_scale(shots[-1]["camera"]))
        if j == 0 and cont == "continuous":
            cam = "continuing straight from the previous frame, " + cam
        shots.append({"until": u, "camera": cam})
        last_kind = kind
    c["shots"], c["steps"] = shots, steps


def load():
    sys.path.insert(0, HERE)
    scenes = []
    for mod in ("data_a", "data_b", "data_c"):
        if os.path.exists(os.path.join(HERE, mod + ".py")):
            m = __import__(mod)
            scenes += m.SCENES
    return scenes


# Bản 15–17 phút (28/11/2026, user: "làm lại phim này tầm 15-17 phút"): giữ 2–3 clip mạnh nhất mỗi phân đoạn.
KEEP = {1: [1, 2, 3, 4], 2: [1, 2, 3], 3: [2, 3, 4], 4: [2, 4], 5: [2, 3], 6: [2, 3], 7: [2, 3], 8: [1, 4],
        9: [2, 3], 10: [1, 2, 4], 11: [1, 3], 12: [2, 4], 13: [3, 4], 14: [3, 4], 15: [1, 3, 4], 16: [2, 3, 4],
        17: [1, 4], 18: [2, 3], 19: [3, 4], 20: [1, 3, 4], 21: [1, 2, 4], 22: [1, 3], 23: [2, 4], 24: [3, 4], 25: [2, 4]}


def main():
    header = json.loads(json.dumps(HEADER))
    raw = load()
    if "--full" not in sys.argv:
        for sc in raw:
            keep = KEEP[sc["num"]]
            new = []
            for j, i in enumerate(keep):
                spec = dict(sc["clips"][i - 1])
                if j == 0 or keep[j - 1] != i - 1:
                    spec["cont"] = "cut"
                new.append(spec)
            sc["clips"] = new
    out, n = [], 0
    for sc in raw:
        num = sc["num"]
        sj = {"num": num, "title": sc["title"],
              "time_label": f"{sc['tod']} ({num - 1:02d}:00–{num:02d}:00)",
              "location": sc["location"], "axis": sc["axis"], "props": sc["props"],
              "setting": SETTINGS[sc["setting"]][0], "clips": []}
        skeys = []
        for k, spec in enumerate(sc["clips"]):
            c, skey = build_clip(header, sc, k, spec, None)
            sj["clips"].append(c); skeys.append(skey)
        header["scenes"] = out + [sj]
        for i, (c, spec) in enumerate(zip(sj["clips"], sc["clips"])):
            n += 1
            fill_visuals(header, sj, i, c, spec, skeys[i], n)
        out.append(sj)
    header["scenes"] = out
    errors, warns = B.validate(header)
    for sc in out:
        for c in sc["clips"]:
            c.pop("_dialogue_only", None)
    D = 15
    for sc in out:
        for i, c in enumerate(sc["clips"]):
            cont = B.effective_continuity(sc["clips"], i, sc["setting"])
            c["_dialogue_only"] = True
            b = B.speech_plan(header, c, cont, D, clamp=False)[-1][3]
            c.pop("_dialogue_only")
            if b > D - 0.8:
                errors.append(f"{c['id']}: lip-sync ends at {b:.1f}s (> {D - 0.8:.1f}s)")
            if "--plan" in sys.argv:
                print(f"PLAN {c['id']} {cont:10s} {sum(B.syllables(t['line']) for t in c['turns']):3d} syl  end {b:4.1f}s  " +
                      " | ".join(f"{t['speaker']} {t['pace']} {B.syllables(t['line'])}" for t in c["turns"]))
    nb = re.compile(r"(?<!\w)(thế(?! chấp)|nhé|vâng|gì đấy|đấy|bố)(?!\w)", re.I)
    for sc in out:
        for c in sc["clips"]:
            for t in c["turns"]:
                m = nb.search(t["line"])
                if m:
                    warns.append(f"{c['id']}: Northern word '{m.group(0)}' in a Sài Gòn line")
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(out)} scenes, {sum(len(s['clips']) for s in out)} clips, {len(errors)} errors, {len(warns)} warnings")
    header.pop("scenes"); header["scenes"] = out
    if not errors and "--dry" not in sys.argv:
        with open(os.path.join(SERIES, "PHAN_CANH_OMNI.json"), "w", encoding="utf-8") as f:
            json.dump(header, f, ensure_ascii=False, indent=1)
        print("wrote PHAN_CANH_OMNI.json")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

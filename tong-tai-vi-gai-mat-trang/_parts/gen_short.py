#!/usr/bin/env python3
"""Clip ngắn 8–10 giây (28/11/2026, user: "làm từng video dưới 10 giây để tiết kiệm chi phí").
Giá Flow Omni 1.2 Flash 720p: 15s = 60 credit (4/giây), 10s = 30, 8s = 24 (3/giây).
Mỗi clip gốc 3 lượt thoại → giữ 2 lượt liền nhau vừa khung (ưu tiên giữ câu chốt), dựng lại shots/steps.
Ghi prompt vào short/<id>.md và danh sách short/LIST.json.   python3 .../_parts/gen_short.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SERIES = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import gen as G
B = G.B
B.BEAT_WINDOWS[8] = [(0.0, 3.0), (3.0, 5.5), (5.5, 8.0)]

# Clip ngắn theo thứ tự phim: (cảnh, clip gốc). 02.2 và 06.3 làm lại (bản 15s lỗi âm thanh / bị chặn).
ORDER = [(2, 2), (6, 3), (8, 1), (8, 4), (9, 1), (9, 2), (9, 3), (10, 1), (10, 2), (10, 4), (11, 1), (11, 3), (11, 4),
         (12, 2), (12, 3), (12, 4), (13, 3), (13, 4), (14, 1), (14, 3), (14, 4), (15, 1), (15, 2), (15, 3), (15, 4),
         (16, 1), (16, 2), (16, 3), (16, 4), (17, 1), (17, 3), (17, 4), (18, 1), (18, 2), (18, 3), (19, 1), (19, 3), (19, 4),
         (20, 1), (20, 2), (20, 3), (20, 4), (21, 1), (21, 2), (21, 3), (21, 4), (22, 1), (22, 3), (22, 4),
         (23, 2), (23, 3), (23, 4), (24, 1), (24, 3), (24, 4), (25, 2), (25, 3), (25, 4)]
# Lượt thoại giữ lại (chỉ số 0-based) — chọn tay để không mất câu gài/trả.
PICK = {"02.2": (0, 1), "08.1": (0, 1), "08.4": (0, 1), "09.3": (1, 2), "10.1": (0, 1), "10.2": (0, 1), "11.1": (0, 1),
        "11.3": (0, 2), "11.4": (0, 2), "12.4": (0, 2), "14.4": (1, 2), "15.1": (0, 2),
        "15.2": (0, 1), "16.2": (0, 1), "16.3": (0, 1), "17.1": (0, 1), "17.4": (0, 1), "18.1": (0, 1), "18.2": (0, 1),
        "18.3": (0, 2), "19.1": (0, 1), "19.3": (0, 1), "19.4": (0, 2), "20.1": (0, 1), "20.2": (0, 1), "20.3": (0, 2),
        "20.4": (0, 1), "21.2": (0, 1), "21.3": (0, 1), "22.1": (0, 1), "22.3": (0, 2), "22.4": (0, 2), "23.2": (0, 2),
        "23.4": (0, 1), "24.3": (0, 2), "24.4": (1, 2), "25.2": (0, 1), "25.3": (0, 2), "25.4": (0, 2)}
CUSTOM = {
    "14.4": ([("@Linh", "Mình đi đâu bây giờ hả mẹ?", "slow", "lost"),
              ("@Diep", "Mẹ thuê được một phòng nhỏ trong hẻm. Có nồi cơm là có nhà.", "slow", "warm resolve")],
             ["looks back once at the sealed door", "lifts the rice cooker higher and starts walking toward the gate"]),
    "17.1": ([("@BaHao", "Diệp ơi, má đây con. Mở cửa cho má với.", "slow", "small and wet"),
              ("@Diep", "Má! Sao má ướt hết vầy nè? Má vô đi má.", "normal", "alarmed")],
             ["knocks on the metal door, soaked, her floral suitcase beside her", "opens the door and reaches for her hand"]),
    "18.2": ([("@Diep", "Được tám dĩa rồi má. Con mừng muốn khóc.", "slow", "moved"),
              ("@BaHao", "Hồi đó con nấu ngon vậy mà má không khen câu nào.", "normal", "regretful")],
             ["counts the small stack of money in her apron pocket", "stands up and dries her hands on a towel"]),
    "20.3": ([("@BaPhuong", "Đứng tên cô, nhưng tiền là của người khác.", "slow", "knowing"),
              ("@BaPhuong", "Ông Khang đang kiện đòi lại. Thẩm mỹ viện của cô cũng đang bị tố cáo.", "normal", "closing the trap")],
             ["sets the handbag down and looks her in the eye", "slides a folder of papers across the marble"]),
    "20.4": ([("@Tuyet", "Anh Lực ơi! Vợ anh tới lấy hết đồ của em rồi!", "normal", "desperate"),
              ("@Tuyet", "Anh nói sao? Anh hết tiền rồi thì hết duyên hả anh?", "slow", "hollow disbelief")],
             ["presses her phone to her ear in the marble hallway, one suitcase beside her", "lowers the phone slightly and stares at nothing"]),
    "21.3": ([("@Khang", "Hồi xưa ngày nào ba cũng có cơm mẹ nấu, mà không biết quý.", "slow", "regret"),
              ("@Bong", "Vậy bữa nay ba ở lại ăn đi ba!", "normal", "hopeful")],
             ["looks past the boy at the woman working the grill", "points at a free table"]),
    "22.1": ([("@Khang", "Diệp, anh sai rồi. Anh xin về, được không em?", "slow", "raw"),
              ("@Diep", "Anh về đâu? Biệt thự đâu còn. Phòng trọ em cũng không có chỗ cho anh.", "normal", "steady")],
             ["stands in the doorway holding his helmet", "keeps wiping the wooden table"]),
    "23.2": ([("@Tuyet", "Có bình luận nè: sao chị không live ở văn phòng tổng tài nữa?", "normal", "reading aloud"),
              ("@Tuyet", "Bạn nói bạn là con gái anh Khang. Ba bạn giờ đi giao cơm.", "slow", "stunned")],
             ["reads from the phone screen with a frown", "stares at the screen in her hands"]),
    "23.4": ([("@Tuyet", "Mẹ mình từng nói, cái gì giật được của người ta thì cũng có người giật lại.", "slow", "remembering"),
              ("@Tuyet", "Bây giờ mình mới biết mẹ nói đúng.", "normal", "quietly")],
             ["looks at a small faded photo of an old village woman tucked in the suitcase lid", "reaches up and switches off the ring light"]),
    "25.3": ([("@BaHao", "Khang, vô ăn chén cơm rồi về.", "normal", "motherly"),
              ("@BaHao", "Nhà này nhỏ xíu, nhưng không có ai đuổi con đâu.", "slow", "gentle")],
             ["looks up from the meal on the mat toward the open door", "pats the empty spot on the mat"]),
    "25.4": ([("@Bong", "Mẹ ơi, sao nhà mình bây giờ nhỏ vậy mẹ?", "normal", "curious"),
              ("@Diep", "Nhà nhỏ mà đủ người ăn cơm. Vậy là nhà rồi con.", "slow", "the last word")],
             ["looks around the small lamp-lit room with a bowl in his hands", "looks around the mat at everyone eating"]),
    "13.4": ([("@Khang", "Diệp ơi, sau này anh còn được gặp con không em?", "slow", "small voice"),
              ("@Diep", "Con là con anh. Mười lăm năm, em đi trước. Anh ở lại mà tính.", "slow", "quiet goodbye")],
             ["looks up at her as she stands", "puts her old handbag on her shoulder and turns to go"]),
    "13.3": ([("@Diep", "Biệt thự thế chấp, công ty mang nợ. Em chỉ xin nuôi hai đứa nhỏ.", "slow", "steady"),
              ("@Khang", "Anh sẽ gửi tiền nuôi con mỗi tháng, anh hứa.", "normal", "earnest")],
             ["holds up the court decision with both hands", "leans forward with his elbows on his knees"]),
    "10.4": ([("@ChuTu", "Hợp đồng ba năm, công nhân cả ngàn người trông vào. Anh Khang ơi, anh có biết anh vừa làm mất cái gì không?", "slow", "crushed")],
             ["watches the guests close their folders and stand, then sinks into a chair"]),
    "15.4": ([("@Khang", "Đồng hồ này hai tỷ, giờ bao nhiêu cũng được. Anh cần trả lương cho công nhân. Tụi nó không thể trắng tay giống anh được.", "slow", "hollow")],
             ["unbuckles his gold watch and lays it on the glass counter"]),
    "21.1": ([("@Khang", "Đơn mới, quán cơm tấm cô Diệp, hai mươi phần.", "normal", "reading the order"),
              ("@Khang", "Cô Diệp, chắc trùng tên thôi. Mà nếu là cổ thật thì sao đây trời?", "slow", "unsettled")],
             ["sits on his motorbike at a red light, reading his phone in its holder", "looks up from the phone into the traffic"]),
}
SOFTEN = {"shouting": "upset, voice wavering", "barking": "stern", "shouting across the rain": "calling out across the rain"}


def plan_end(header, c, D):
    header["clip_seconds"] = D
    c["steps"] = ["."] * D; c["_dialogue_only"] = True
    return B.speech_plan(header, c, "cut", D, clamp=False)[-1][3]


def choose(header, spec, cid=None):
    ts = spec["turns"]
    if cid in PICK:
        idx = PICK[cid]
        c = {"id": "x", "chars": spec["chars"], "turns": [{"speaker": ts[i][0], "line": ts[i][1], "pace": ts[i][2], **({"tone": ts[i][3]} if len(ts[i]) > 3 and ts[i][3] else {})} for i in idx]}
        for D in (8, 10):
            e = plan_end(header, c, D)
            if e <= D - 0.8:
                return (D, 0, idx, None, e, c)
        print("PICK too long", cid, round(e, 1)); return None
    cands = []
    for a, b in ([(1, 3), (0, 2), (0, 3)] if len(ts) == 3 else [(0, len(ts))]):
        sub = ts[a:b]
        c = {"id": "x", "chars": spec["chars"], "turns": [{"speaker": t[0], "line": t[1], "pace": t[2], **({"tone": t[3]} if len(t) > 3 and t[3] else {})} for t in sub]}
        for D in (8, 10):
            e = plan_end(header, c, D)
            if e <= D - 0.8:
                cands.append((D, -(b == len(ts)), a, b, e, c)); break
    if not cands:
        return None
    cands.sort(key=lambda x: (x[0], x[1]))
    return cands[0]


def main():
    header = json.loads(json.dumps(G.HEADER)); header["scenes"] = []
    raw = {sc["num"]: sc for sc in G.load()}
    os.makedirs(os.path.join(SERIES, "short"), exist_ok=True)
    out, total, cost = [], 0, 0
    for n, (sn, ci) in enumerate(ORDER):
        sc = raw[sn]; spec = dict(sc["clips"][ci - 1]); cid0 = f"{sn:02d}.{ci}"
        if cid0 in CUSTOM:
            spec["turns"], spec["do"] = CUSTOM[cid0]
        ch = choose(header, spec, None if cid0 in CUSTOM else cid0)
        if not ch:
            print("NOFIT", sn, ci); continue
        D, _, a, b, e, c = ch
        for t in c["turns"]:
            if t.get("tone") in SOFTEN: t["tone"] = SOFTEN[t["tone"]]
        # hành động khi nói theo các lượt được giữ; hành động kết giữ nguyên
        sub = dict(spec); sub["do"] = [spec["do"][i] for i in a] if b is None else spec["do"][a:b]
        kept = "+".join(str(i + 1) for i in a) if b is None else f"{a + 1}-{b}"
        cid = f"{sn:02d}.{ci}"
        c["id"] = cid; c["continuity"] = "cut"; c["sfx"] = spec.get("sfx") or sc["sfx"]
        skey = spec["setting"] or sc["setting"]
        if spec["setting"]: c["setting"] = G.SETTINGS[skey][0]
        if spec["wardrobe"]: c["wardrobe"] = spec["wardrobe"]
        if spec["extras"]: c["extras"] = spec["extras"]
        sj = {"num": sn, "title": sc["title"], "setting": G.SETTINGS[sc["setting"]][0], "clips": [c]}
        header["clip_seconds"] = D
        # fill_visuals dựng steps/shots theo khung D
        G_D = D
        orig = G.fill_visuals.__code__
        fill_visuals(header, sj, c, sub, skey, n, D)
        c["_dialogue_only"] = True
        p = B.render_prompt(header, sj, c, "cut")
        c.pop("_dialogue_only", None)
        p = p.replace("16:9 widescreen, 24 fps,", "16:9 widescreen full frame,").replace("letterbox bars,", "letterbox bars, black bars, frame-rate or place-name captions,")
        open(os.path.join(SERIES, "short", cid + ".md"), "w", encoding="utf-8").write(p)
        out.append({"id": cid, "D": D, "chars": [x[1:] for x in c["chars"]], "end": e, "kept": kept})
        total += D; cost += 3 * D
    json.dump(out, open(os.path.join(SERIES, "short", "LIST.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(out)} clip ngắn, {total}s = {total/60:.1f} phút, ~{cost} credit")
    for o in out: print(o["id"], o["D"], o["kept"], f"{o['end']:.1f}", ",".join(o["chars"]))


def fill_visuals(header, sj, c, spec, skey, clip_no, D):
    plan = B.speech_plan(header, c, "cut", D, clamp=False)
    chars = c["chars"]
    other = lambda sp: next((x for x in chars if x != sp), None)
    owner = []
    for s in range(D):
        best, ov = None, 0.0
        for k, (sp, ln, a, b) in enumerate(plan):
            o = min(b, s + 1) - max(a, s)
            if o > ov: best, ov = k, o
        owner.append(best if ov >= 0.25 else None)
    owner[0] = 0
    steps, g, tail = [], 0, 0
    end = spec["end"] if isinstance(spec["end"], list) else [spec["end"]]
    for s in range(D):
        k = owner[s]
        if k is None:
            nxt = next((owner[x] for x in range(s + 1, D) if owner[x] is not None), None)
            if nxt is not None:
                steps.append(f"{plan[nxt][0]} draws a short breath, mouth closed, about to answer.")
            else:
                steps.append(end[tail] if tail < len(end) else f"Nobody speaks; {' and '.join(chars)} hold still, mouths closed.")
                tail += 1
            continue
        sp, t = plan[k][0], c["turns"][k]; L = other(sp)
        first = s == 0 or owner[s - 1] != k; last = s == D - 1 or owner[s + 1] != k
        adv = G.ADV[t["pace"]]
        if first:
            txt = f"{sp} {spec['do'][k]}, speaking {adv}" + (f", while {L} listens with mouth closed" if L else "")
        elif last:
            txt = f"{sp} says the last words, then closes the mouth" + (f" and looks at {L}" if L else "")
        else:
            gest = G.GEST[g % len(G.GEST)]; g += 1
            gest = gest.format(L=L) if "{L}" in gest and L else ("eyes moving around the room" if "{L}" in gest else gest)
            txt = f"{sp} keeps speaking {adv}, {gest}"
        steps.append(txt + ".")
    bounds, tprev = [], 0
    for k, (sp, ln, a, b) in enumerate(plan):
        u = min(D, max(tprev + 2, math.ceil(b)))
        if k == len(plan) - 1 and D - u < 2: u = D
        bounds.append((u, k)); tprev = u
    if tprev < D: bounds.append((D, None))
    while len(bounds) < 3:
        spans = [(u - (bounds[j - 1][0] if j else 0), j) for j, (u, k) in enumerate(bounds)]
        ln, j = max(spans); start = bounds[j - 1][0] if j else 0
        bounds.insert(j, (start + ln // 2, bounds[j][1]))
    move = G.MOVES[clip_no % len(G.MOVES)]; place = G.SETTINGS[skey][1]
    shots = []
    for j, (u, k) in enumerate(bounds):
        if k is None:
            cam = (f"35mm medium two-shot of {G.CAM[chars[0]]} and {G.CAM[chars[1]]}, {move}" if len(chars) >= 2 else f"24mm wide shot of {place}, {move}")
        else:
            sp = plan[k][0]; L = other(sp)
            opts = [f"50mm medium shot of {G.CAM[sp]}, {move}", f"85mm close-up of {G.CAM[sp]}, locked off"]
            if L: opts.append(f"40mm over-the-shoulder shot from behind {G.CAM[L]} onto {G.CAM[sp]}, {move}")
            cam = opts[(k + j + clip_no) % len(opts)]
        if shots and B.shot_scale(cam) == B.shot_scale(shots[-1]["camera"]):
            for alt in ([f"85mm close-up of {G.CAM[plan[k][0]]}, locked off"] if k is not None else []) + [f"24mm wide shot of {place}, {move}", f"50mm medium shot of {G.CAM[chars[0]]}, {move}"]:
                if B.shot_scale(alt) != B.shot_scale(shots[-1]["camera"]): cam = alt; break
        shots.append({"until": u, "camera": cam})
    c["shots"], c["steps"] = shots, steps


if __name__ == "__main__":
    main()

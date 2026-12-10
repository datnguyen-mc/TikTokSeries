#!/usr/bin/env python3
"""Cái Lò Trong Bếp — sinh lệnh giao cho Tác nhân Flow, mỗi cảnh một lệnh (một dòng, không xuống dòng).

Chạy:  python3 cai-lo-trong-bep/_san-xuat/_tools/agent_brief.py [số clip tối đa mỗi phần]
Sinh:  film/v1/agent/canh-SS[_pN].txt  — dán nguyên văn vào ô lệnh của Tác nhân Flow.
Luật chung của phim (một máy, không cắt, giọng Nam, không chữ, không nhạc) đã nằm trong Bộ nhớ của Tác nhân ở dự án Flow.
"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build_phim.py")); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)

def clip(s):
    timed, dur, _ = b.timing(s)
    att = "; ".join(b.refs(s)) or "nothing"
    cam = s["cam"] + "." + b.eyeline(s)
    if timed:
        dl = "SAY: " + " / ".join(f"{b.who_vn(c) if not c.startswith('X|') else 'the woman'}{' (' + how + ')' if how else ''}: {t}" for c, t, how, _, _ in timed)
    else:
        dl = "no dialogue"
    x = f" | SND: {s['extra']}" if s["extra"] else ""
    extra_char = ""
    xs = [c for c, _, _ in s["lines"] if c.startswith("X|")]
    if xs: extra_char = f" | IN FRAME: {xs[0].split('|')[1]}; voice: {xs[0].split('|')[2]}"
    return f"CL {s['code']} | {dur}s | Attach: {att} | {s['place']} | CAM: {cam} | ACT: {s['action']}.{extra_char} | {dl}{x}"

KNOWN = set()   # bối cảnh đã định nghĩa cho Tác nhân ở các lệnh trước

def build(sc, sd, part, first=False):
    places = [p for p in dict.fromkeys(s["place"] for s in part) if p not in KNOWN]
    who = {}
    for s in part:
        for c in s["looks"]:
            if c in b.LOOK: who[b.LOOK[c][0]] = b.LOOK[c][1]
    if first:
        head = (f"Create these {len(part)} video clips of scene {sc} of the film, in this order. Every clip: Omni 1.2 Flash, 16:9, 720p, 1 result, exactly the stated length, "
                "one continuous shot from one camera angle. Attach to each clip exactly the ingredients listed after Attach (Flow characters and project images, by name) and nothing else. "
                "Build each generation prompt from the clip's place, CAM (camera), ACT (action), SAY (dialogue) and SND (sound), keeping every detail; dialogue is spoken in Vietnamese with a Southern (Saigon) accent, "
                "word for word, each line once, by the named speaker on camera. Name each clip with its code (CL and the shot number). ")
    else:
        head = (f"Next batch: create these {len(part)} video clips of scene {sc}, in this order, with exactly the same rules, settings and place definitions as the earlier batches "
                "(Omni 1.2 Flash, 16:9, 720p, 1 result, exact length, one continuous shot, attach exactly the listed ingredients by name, Southern Vietnamese dialogue word for word, name each clip CL plus its code). ")
    head += f"LOOK: {b.GRADE[sd['act']]} "
    if who: head += "NAMES: " + "; ".join(f"{k} = {v}" for k, v in who.items()) + ". "
    if places: head += "NEW PLACES: " + " ".join(f"{p} = {b.PLACES[p][0]} Ambient sound: {b.PLACES[p][1]}." for p in places)
    return head + " || " + " || ".join(clip(s) for s in part)

def main():
    # in một đoạn bất kỳ:  agent_brief.py print SS từ đến   (thứ tự shot trong cảnh, tính từ 1)
    if len(sys.argv) >= 5 and sys.argv[1] == "print":
        sc, a, z = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        if len(sys.argv) > 5: KNOWN.update(sys.argv[5].split(","))
        sd = b.SCENES[sc]; part = sd["shots"][a - 1:z]
        sys.stderr.write(f"{sc}: {len(part)} clip, {sum(b.timing(s)[1] for s in part)} giây, {part[0]['code']} → {part[-1]['code']}\n")
        print(build(sc, sd, part)); return
    maxn = int(sys.argv[1]) if len(sys.argv) > 1 else 99
    out = os.path.join(b.ROOT, b.FILM, "agent"); os.makedirs(out, exist_ok=True)
    for sc, sd in b.SCENES.items():
        shots = sd["shots"]
        parts = [shots[i:i + maxn] for i in range(0, len(shots), maxn)]
        for pi, part in enumerate(parts, 1):
            text = build(sc, sd, part, first=(sc == '01' and pi == 1))
            KNOWN.update(s['place'] for s in part)
            assert "\n" not in text
            name = f"canh-{sc}.txt" if len(parts) == 1 else f"canh-{sc}_p{pi}.txt"
            open(os.path.join(out, name), "w", encoding="utf-8").write(text)
            print(name, len(part), "clip", len(text), "ký tự", sum(b.timing(s)[1] for s in part), "giây")

if __name__ == "__main__":
    main()

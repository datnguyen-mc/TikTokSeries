#!/usr/bin/env python3
"""Ba Lần Tha Thứ — sinh lệnh giao cho Tác nhân Flow, mỗi cảnh/đợt một dòng (không xuống dòng).

Chạy:  python3 ba-lan-tha-thu/_san-xuat/_tools/agent_brief.py [số clip tối đa mỗi phần]
       python3 ba-lan-tha-thu/_san-xuat/_tools/agent_brief.py coldopen
Sinh:  film/v1/agent/coldopen.txt · film/v1/agent/canh-SS[_pN].txt
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build_phim.py"))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


def clip_line(s):
    code, name, mind, place, looks, cam, action, lines, extra = s
    timed, dur, _ = b.timing(s)
    att = "; ".join(b.refs(s)) or "nothing"
    cam_full = f"{cam}.{b.eyeline(s)}"
    if timed:
        dl = "SAY (exact Northern/Hanoi Vietnamese, once each, on camera, lip-synced): " + " / ".join(
            f"{b.who(c)} [{a:.1f}s-{e:.1f}s]: {t}" for c, t, a, e in timed
        )
    else:
        dl = "NO DIALOGUE (every mouth stays closed, no voices)"
    xs = list(dict.fromkeys([c for c in looks if b.is_x(c)] + [c for c, _ in lines if b.is_x(c)]))
    extra_char = ""
    if xs:
        extra_char = " | EXTRA IN FRAME: " + "; ".join(f"{x.split('|')[1]} (voice: {x.split('|')[2]})" for x in xs)
    snd = f" | SND: {extra}" if extra else ""
    return f"BL1 {code} | {dur}s | Attach: {att} | {place} | CAM: {cam_full} | ACT: {action}.{extra_char} | {dl}{snd}"


def build_batch(label, shots, act_grades, known_places, first=False, n_results=1):
    places = [p for p in dict.fromkeys(s[3] for s in shots) if p not in known_places]
    who = {}
    for s in shots:
        for c in s[4]:
            if c in b.LOOK:
                who[b.LOOK[c][0]] = b.LOOK[c][1]
    res_word = f"{n_results} result" if n_results == 1 else f"{n_results} results"
    if first:
        head = (
            f"Create these {len(shots)} video clips ({label}) in this exact order. "
            f"Every clip: Omni 1.2 Flash, Ingredients (Thành phần), 16:9, 720p, {res_word}, exactly the stated duration, "
            "one continuous shot from one camera angle, NO cuts, NO music, NO subtitles/text/logos/watermarks, "
            "never flash attached grey reference portraits. Attach to each clip ONLY the exact ingredients listed after Attach "
            "(Flow characters, props, and location images by exact name) and nothing else. "
            "All dialogue is spoken in standard Northern (Hanoi) Vietnamese, word for word, each line spoken exactly once by the visible speaker on camera with accurate lip-sync. "
            "Name each generated clip exactly with its code (BL1 <shot>, e.g. BL1 01-01). "
        )
    else:
        head = (
            f"Next batch ({label}): create these {len(shots)} video clips in this exact order using the exact same rules and settings "
            f"(Omni 1.2 Flash, Ingredients, 16:9, 720p, {res_word}, exact duration, one continuous shot, no cuts, no music, no text/logos, "
            "attach ONLY the listed ingredients by exact name, Northern Hanoi Vietnamese dialogue word for word, name each clip BL1 <shot>). "
        )
    head += "LOOK: " + " ".join(act_grades) + " "
    if who:
        head += "CHARACTER TAGS: " + "; ".join(f"{k} = {v}" for k, v in who.items()) + ". "
    if places:
        head += "PLACES: " + " ".join(
            f"{p} = {b.PLACES[p][0]} Ambient: {b.PLACES[p][1]}." for p in places
        )
    return head + " || " + " || ".join(clip_line(s) for s in shots)


def main():
    out = os.path.join(b.ROOT, b.FILM, "agent")
    os.makedirs(out, exist_ok=True)
    n_results = int(os.environ.get("FLOW_RESULTS", "1"))
    maxn = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8

    # 1. Cold-open 3 priority shots (13-06, 13-07, 08-11)
    by_code = {s[0]: (sc, S, s) for sc, S in b.SCENES.items() for s in S["shots"]}
    co_codes = ["13-06", "13-07", "08-11"]
    co_shots = [by_code[c][2] for c in co_codes]
    co_grades = [b.GRADE[1], b.GRADE[2]]
    co_txt = build_batch("cold-open hook 3 shots: 13-06, 13-07, 08-11", co_shots, co_grades, set(), first=True, n_results=n_results)
    assert "\n" not in co_txt
    open(os.path.join(out, "coldopen.txt"), "w", encoding="utf-8").write(co_txt)
    print("coldopen.txt", len(co_shots), "clip", len(co_txt), "ký tự", sum(b.timing(s)[1] for s in co_shots), "giây")

    # 2. All 30 scenes split into batches of <= maxn clips
    known = set()
    for sc, S in b.SCENES.items():
        shots = S["shots"]
        parts = [shots[i:i + maxn] for i in range(0, len(shots), maxn)]
        grade = S.get("grade") or b.GRADE[S["act"]]
        for pi, part in enumerate(parts, 1):
            label = f"Scene {sc} part {pi}/{len(parts)}" if len(parts) > 1 else f"Scene {sc}"
            txt = build_batch(label, part, [grade], known, first=(sc == "01" and pi == 1), n_results=n_results)
            known.update(s[3] for s in part)
            assert "\n" not in txt
            name = f"canh-{sc}.txt" if len(parts) == 1 else f"canh-{sc}_p{pi}.txt"
            open(os.path.join(out, name), "w", encoding="utf-8").write(txt)
    print(f"Generated scene briefs (max {maxn} clips/batch, x{n_results}) in {out}")


if __name__ == "__main__":
    main()

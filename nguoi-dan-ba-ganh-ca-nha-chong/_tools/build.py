#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh prompt Flow từng shot + kịch bản duyệt + prompt ảnh tham chiếu.
    python3 _tools/build.py
Ra: flow/pNN/NN-SS.txt, flow/manifest.json, KICH_BAN.md, ANH_THAM_CHIEU.md"""
import json, math, os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from core import *  # noqa

PARTS = []
for m in ("parts1", "parts1b", "parts2", "parts2b", "parts3", "parts4"):
    PARTS += importlib.import_module(m).PARTS
PARTS.sort(key=lambda p: p["num"])


def look_of(part, s, w):
    return s["look"].get(w) or part["looks"].get(w)


def place_text(part, s):
    loc = s["loc"] or part["loc"]
    short, desc, setname, sfx = PLACE[loc]
    light = s.get("light") or (part.get("light") if loc == part["loc"] else None)
    if light:
        desc = desc.rsplit(";", 1)[0] + "; " + light
    return loc, short, desc, setname, sfx


def subj(n):
    return f"{TAG[n]} ({ROLE[n]})"


def render(part, s, d):
    loc, short, desc, setname, sfx = place_text(part, s)
    size, move = (s["cam"].split() + ["static"])[:2]
    who, say = s["who"], s["say"]
    a = (say[0] if say and say[0] in who else (who[0] if who else None))
    b = next((w for w in who if w != a), None)
    cam = SIZE[size].format(a=subj(a) if a else "the scene", b=subj(b) if b else "", place=short)
    L = [f"A single continuous {d}-second shot, 16:9, one camera angle, no cuts.", "", "[LOOK] " + LOOK + " " + GRADE.get(loc, GRADE["_"]), "",
         f"[PLACE] {desc[0].upper() + desc[1:]}. The attached image \"{setname}\" shows this exact set: match its architecture, furniture and props, "
         "seen from this shot's camera angle, with the light described here; never show the reference image itself.", ""]
    if who:
        L.append("[CHARACTERS] Use the attached character image for each person: same face, same hair, same outfit, exactly; only face and clothes come from it, never its background.")
        for w in who:
            if w in TEXT_ONLY:
                L.append(f"- {TAG[w]} = {NAME[w]}, {ROLE[w]}: {FACE[w]}; wears {TEXT_ONLY[w]}. No attached image.")
            else:
                code = look_of(part, s, w)
                L.append(f"- {TAG[w]} = {NAME[w]}, {ROLE[w]}: {FACE[w]}; wears {LOOKS[code][2]}. Attached image: \"{LOOKS[code][1]}\".")
        L.append("Each named person appears exactly once. Nobody else is in focus.")
    else:
        L.append("[CHARACTERS] No named characters on screen; any people in frame are distant, blurred and unidentifiable.")
    L += ["", f"[CAMERA] {cam}; {MOVE[move]}.", "", f"[ACTION] {s['act'].rstrip('.')}.", ""]
    if say:
        n, pace, tone, line = say
        end = round(0.3 + speech_secs(n, pace, line), 1)
        where = "on camera" if n in who else "off-screen, the speaker is never seen"
        L += [("[DIALOGUE] In Vietnamese with exact lip-sync, standard Hà Nội Northern Vietnamese accent; spoken exactly once, on camera:" if n in who else
               "[DIALOGUE] In Vietnamese, standard Hà Nội Northern Vietnamese accent; one line heard once from off-screen; the speaker is never seen:"),
              f"- 0.3s–{end}s, {TAG[n]} ({VOICE[n]}; {PACE[pace][1]}; {tone}): {line}",
              (f"Only {TAG[n]} moves the lips" + (f"; {TAG[b]} listens with the mouth closed" if b else "") + ". ") if n in who else
              "Every mouth on screen stays closed. ",
              f"After the last word nobody speaks until {d}.0s. A real actor recorded close on set with natural breaths, never a voice-over; never read these directions aloud.", ""]
    else:
        L += ["[DIALOGUE] None. Every mouth stays closed; no voices.", ""]
    L += [f"[SOUND] {sfx}. No music.", "", "[AVOID] " + AVOID]
    return "\n".join(L) + "\n"


def main():
    out = os.path.join(ROOT, "flow"); os.makedirs(out, exist_ok=True)
    man, warn, total = [], [], 0
    kb = ["# NGƯỜI ĐÀN BÀ GÁNH CẢ NHÀ CHỒNG — KỊCH BẢN TỪNG SHOT", "",
          "Phim bi kịch gia đình 20 phần × ~1 phút. Bối cảnh làng quê Bắc Bộ, giọng Bắc. Kết mở.", "",
          "Đọc cột **Thoại** để duyệt lời (tiếng Việt). Cột Hành động là mô tả gửi Flow (tiếng Anh).", ""]
    used_looks, used_sets, credits = {}, {}, 0
    toc = []
    for part in PARTS:
        pdir = os.path.join(out, f"p{part['num']:02d}"); os.makedirs(pdir, exist_ok=True)
        rows, ptot = [], 0
        for k, s in enumerate(part["shots"], 1):
            sid = f"{part['num']:02d}-{k:02d}"; d = s["d"]
            if s["say"]:
                d = max(d, math.ceil(0.3 + speech_secs(s["say"][0], s["say"][1], s["say"][3]) + 0.8))
            d = min(max(d, 3), 8)
            txt = render(part, s, d)
            open(os.path.join(pdir, f"{sid}.txt"), "w", encoding="utf-8").write(txt)
            loc, *_ = place_text(part, s)
            imgs = [LOOKS[look_of(part, s, w)][1] for w in s["who"] if w not in TEXT_ONLY]
            for w in s["who"]:
                if w not in TEXT_ONLY:
                    used_looks[look_of(part, s, w)] = 1
            used_sets[loc] = 1
            if len(imgs) > 2: warn.append(f"{sid}: {len(imgs)} ảnh nhân vật (tối đa 2)")
            r = RISKY.search(s["act"]); 
            if r: warn.append(f"{sid}: từ dễ bị chặn '{r.group(0)}'")
            man.append(dict(id=sid, dur=d, set=PLACE[loc][2], chars=imgs, ingredients=[PLACE[loc][2]] + imgs,
                            line=(f"{NAME[s['say'][0]]}: {s['say'][3]}" if s["say"] else ""), n=len(txt)))
            size, move = (s["cam"].split() + ["static"])[:2]
            mm, ss = divmod(total + ptot, 60)
            line = f"**{NAME[s['say'][0]]}**: {s['say'][3]}" if s["say"] else "—"
            rows.append(f"| {mm}:{ss:02d} | `{sid}` | {d}s | {CAM_VI[size]}, {MOVE_VI[move]} | {', '.join(NAME[w] for w in s['who']) or '—'} | {PLACE[loc][2].split('· ')[1]} | {s['act'].rstrip('.')} | {line} |")
            ptot += d; credits += d * 3
        toc.append(f"| {part['num']} | {part['title']} | {ptot}s | {len(part['shots'])} |")
        kb += [f"## Phần {part['num']} · {part['title']} ({ptot} giây, {len(part['shots'])} shot)", "",
               f"- **Mở (3 giây đầu):** {part['hook']}", f"- **Câu treo:** {part['cliff']}", f"- **Chuyển cảnh:** {part['tr']}", "",
               "| Mốc | Shot | Dài | Máy quay | Ai trong khung | Bối cảnh | Hành động | Thoại |", "|---|---|---|---|---|---|---|---|"] + rows + [""]
        total += ptot
    kb[5:5] = [f"**Tổng:** {len(man)} shot, {total // 60} phút {total % 60} giây. Tín dụng ước tính: {credits} cho 1 bản mỗi shot, {credits * 2} nếu tạo 2 bản (x2).", "",
               "| Phần | Tên | Dài | Số shot |", "|---|---|---|---|"] + toc + [""]
    json.dump(man, open(os.path.join(out, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(ROOT, "KICH_BAN.md"), "w", encoding="utf-8").write("\n".join(kb) + "\n")
    # ảnh tham chiếu
    R = ["# Ảnh tham chiếu — Người Đàn Bà Gánh Cả Nhà Chồng", "",
         "Tạo bằng Nano Banana trên Flow (không tốn tín dụng). Bộ đồ đầu tiên của mỗi người tạo từ mô tả; các bộ sau tạo từ ảnh bộ đầu (giữ mặt).", "",
         "## Nhân vật (mỗi bộ đồ = một nhân vật trên Flow, đặt đúng tên)", ""]
    first = {}
    for code, (w, flow, outfit) in LOOKS.items():
        if code not in used_looks: continue
        base = first.setdefault(w, code)
        if base == code:
            p = (f"Cinematic full-body character still of a real film actor for a Vietnamese arthouse feature film: {FACE[w]}, wearing {outfit}; "
                 "natural relaxed pose, three-quarter angle, face clearly visible; soft natural window light, natural skin texture with pores, no retouching, "
                 "no makeup gloss; plain dark-grey studio backdrop; shot on ARRI Alexa with an 85mm lens, fine film grain. Fictional person, not resembling "
                 "any real person. No text, no logo.")
            R += [f"### {flow}", "```", p, "```", ""]
        else:
            p = (f"Keep exactly the same person, face and hair as the attached image. Now wearing {outfit}. Same plain dark-grey studio backdrop, "
                 "full body, three-quarter angle, soft natural light, fine film grain. No text, no logo.")
            R += [f"### {flow}  ← từ ảnh \"{LOOKS[base][1]}\"", "```", p, "```", ""]
    R += ["## Bối cảnh (ảnh không người)", ""]
    for loc in sorted(used_sets, key=lambda x: int(x[1:])):
        R += [f"### {PLACE[loc][2]}", "```",
              f"Cinematic establishing still of an empty real location for a Vietnamese arthouse feature film, no people: {PLACE[loc][1]}. Wide 24mm view "
              "showing the whole layout, natural available light, muted earthy palette, fine 35mm film grain, 16:9. No film equipment, no cameras, no light "
              "stands, no text, no logo, no people.", "```", ""]
    open(os.path.join(ROOT, "ANH_THAM_CHIEU.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
    print(f"{len(man)} shot, {total}s ({total/60:.1f} phút), tín dụng {credits} (x2: {credits*2}); bộ đồ dùng: {len(used_looks)}/{len(LOOKS)}, bối cảnh: {len(used_sets)}")
    for p in PARTS:
        print(p["num"], sum(m["dur"] for m in man if m["id"].startswith(f"{p['num']:02d}-")), end="s  ")
    print()
    print("\n".join(warn) or "không cảnh báo")


if __name__ == "__main__":
    main()

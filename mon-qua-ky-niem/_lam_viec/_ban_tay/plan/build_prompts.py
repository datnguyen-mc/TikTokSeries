#!/usr/bin/env python3
"""Món Quà Kỷ Niệm — sinh prompt Flow cho từng clip từ common.py + scenes_*.py và kiểm lỗi kịch bản.
Chạy: python3 plan/build_prompts.py   (từ thư mục mon-qua-ky-niem)
Ra:  prompts/MQ_Sxx-Cyy.txt, FLOW_PROMPTS.md, KICH_BAN_TUNG_CLIP.md, REF_PROMPTS.md, clips.json
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import common
from common import GLOBAL, CHAR, WARD, LOC, LOCREF, WATCH, SCENES
import scenes_a, scenes_b, scenes_c  # noqa: F401  (đăng ký cảnh vào SCENES)

ROOT = os.path.dirname(HERE)
PROP_TEXT = {
 "WATCH BOX": "square black leather box",
 "WATCH": WATCH,
 "WHITE ENVELOPE": "plain white letter envelope, no writing",
 "RED ENVELOPE": "plain deep-red letter-size envelope, no writing",
 "FOLDER": "black leather document folder",
 "PHONE": "black smartphone, screen never readable",
}
LIMIT = {8: 20, 10: 25, 12: 30}   # số chữ thoại tối đa theo độ dài clip (2,5 chữ/giây)

def cid(sn, k): return f"S{sn:02d}-C{k:02d}"

def positions(order, who):
    w = [x for x in order if x in who]
    if len(w) < 2: return ""
    if len(w) == 2: return f" Screen-left: {w[0]}. Screen-right: {w[1]}."
    return f" Screen-left: {w[0]}. Centre: {', '.join(w[1:-1])}. Screen-right: {w[-1]}."

def prop_glossary(text):
    out = []
    t = text
    for k in ["WATCH BOX", "WHITE ENVELOPE", "RED ENVELOPE", "FOLDER", "PHONE"]:
        if k in t: out.append(f"{k} = {PROP_TEXT[k]}"); t = t.replace(k, "")
    if "WATCH" in t: out.insert(0, f"WATCH = {PROP_TEXT['WATCH']}")
    return out

def prompt(sc, k, c):
    name = cid(sc["n"], k)
    people = c["who"] + [b for b in c["back"] if b not in c["who"]]
    lines = [f"MQ {name} | {c['dur']} s", f"GLOBAL: {GLOBAL}",
             f"SCENE: {sc['loc']}: {LOC[sc['loc']]} {sc['time']}.{positions(sc['order'], c['who'])}"]
    inframe = [f"{p} ({sc['wardrobe'][p]}: {WARD[sc['wardrobe'][p]]})" for p in c["who"]]
    inframe += [f"{p} seen from behind or out of focus ({sc['wardrobe'][p]}: {WARD[sc['wardrobe'][p]]})" for p in c["back"] if p not in c["who"]]
    if c["guests"]: inframe.append("background guests in evening wear, soft-focus and silent")
    refs = [f"{p}-{sc['wardrobe'][p]}" for p in people] + [sc["locref"]]
    lines.append("IN FRAME: " + ("; ".join(inframe) if inframe else "no main character") + ". References: " + ", ".join(refs) + ".")
    for p in people: lines.append(f"CHARACTER {p.upper()}: {CHAR[p]}")
    lines.append(f"SHOT: {c['shot']}.")
    lines.append(f"ACTION: {c['action']}")
    gl = prop_glossary(c["props"] + " " + c["action"])
    lines.append(f"PROPS: {c['props']}." + (" " + ". ".join(gl) + "." if gl else ""))
    lines.append("DIALOGUE: " + (" / ".join(f'{s}: "{t}"' for s, t in c["dlg"]) if c["dlg"] else "none"))
    lines.append(f"EMOTION: {c['emo']}")
    lines.append(f"END: {c['end']}")
    return "\n".join(lines)

def validate():
    errs = []; total = 0; n = 0
    for sc in SCENES:
        for k, c in enumerate(sc["clips"], 1):
            name = cid(sc["n"], k); n += 1; total += c["dur"]
            if c["dur"] not in LIMIT: errs.append(f"{name}: độ dài {c['dur']} không hợp lệ")
            words = sum(len(t.split()) for _, t in c["dlg"])
            if c["dur"] in LIMIT and words > LIMIT[c["dur"]]: errs.append(f"{name}: {words} chữ thoại > {LIMIT[c['dur']]}")
            if len(c["who"]) > 3: errs.append(f"{name}: {len(c['who'])} người rõ mặt")
            sp = {s for s, _ in c["dlg"]}
            if len(sp) > 2: errs.append(f"{name}: {len(sp)} người nói")
            for s in sp:
                if s not in c["who"]: errs.append(f"{name}: {s} nói nhưng không có trong khung")
            for p in c["who"] + c["back"]:
                if p not in sc["wardrobe"]: errs.append(f"{name}: {p} chưa có mã trang phục ở cảnh {sc['n']}")
                elif not sc["wardrobe"][p].startswith(tuple(k for k, v in common.WARD_OWNER.items() if v == p)):
                    errs.append(f"{name}: mã {sc['wardrobe'][p]} không phải của {p}")
            for f in ("shot", "action", "emo", "end"):
                if not c[f]: errs.append(f"{name}: thiếu {f}")
            if "WATCH" in c["action"] and "WATCH" not in c["props"]: errs.append(f"{name}: hành động nhắc WATCH nhưng PROPS không ghi")
    return errs, total, n

def main():
    errs, total, n = validate()
    os.makedirs(os.path.join(ROOT, "prompts"), exist_ok=True)
    allp = ["# Món Quà Kỷ Niệm — prompt Flow cho từng clip", "",
            "File sinh tự động từ `plan/`. Không sửa tay ở đây: sửa trong `plan/scenes_*.py` rồi chạy lại `python3 plan/build_prompts.py`.", ""]
    kb = ["# Món Quà Kỷ Niệm — kịch bản từng clip", "",
          f"{len(SCENES)} cảnh, {n} clip, {total} giây cần tạo ({total//60} phút {total%60} giây). Cảnh 15 dùng lại 5 clip của cảnh 1.", ""]
    data = []
    for sc in SCENES:
        dur = sum(c["dur"] for c in sc["clips"])
        head = f"## Cảnh {sc['n']} · {sc['title']} ({len(sc['clips'])} clip, {dur} giây)"
        allp += [head, ""]; kb += [head, ""]
        ward = ", ".join(f"{p} {w}" for p, w in sc["wardrobe"].items())
        kb += [f"Bối cảnh {sc['locref']} · {sc['time']} · Trang phục: {ward}", ""]
        if sc["caption"]: kb += [f"Dựng: {sc['caption']}", ""]
        if sc["note"]: kb += [f"Lưu ý: {sc['note']}", ""]
        kb += ["| Clip | Giây | Trong khung | Thoại | Hành động |", "| --- | --- | --- | --- | --- |"]
        for k, c in enumerate(sc["clips"], 1):
            name = cid(sc["n"], k); p = prompt(sc, k, c)
            open(os.path.join(ROOT, "prompts", f"MQ_{name}.txt"), "w").write(p + "\n")
            allp += [f"### MQ {name}", "", "```text", p, "```", ""]
            who = ", ".join(c["who"]) or ("khách mờ" if c["guests"] else "không ai")
            dlg = " / ".join(f"**{s}:** “{t}”" for s, t in c["dlg"]) or "(không lời)"
            kb.append(f"| {name} | {c['dur']} | {who} | {dlg} | {c['action']} |")
            data.append(dict(id=name, scene=sc["n"], clip=k, dur=c["dur"], who=c["who"], back=c["back"], guests=c["guests"],
                             locref=sc["locref"], wardrobe={p: sc["wardrobe"][p] for p in c["who"] + c["back"]},
                             dialogue=[dict(speaker=s, text=t) for s, t in c["dlg"]], status="todo"))
        kb.append("")
    open(os.path.join(ROOT, "FLOW_PROMPTS.md"), "w").write("\n".join(allp))
    open(os.path.join(ROOT, "KICH_BAN_TUNG_CLIP.md"), "w").write("\n".join(kb))
    json.dump(data, open(os.path.join(ROOT, "clips.json"), "w"), ensure_ascii=False, indent=1)

    # Ảnh tham chiếu
    used = {}
    for sc in SCENES:
        for p, w in sc["wardrobe"].items(): used.setdefault(w, p)
    rp = ["# Món Quà Kỷ Niệm — prompt ảnh tham chiếu", "",
          f"{len(used)} ảnh nhân vật theo mã trang phục và {len(LOCREF)} ảnh bối cảnh. Tạo và duyệt hết trước khi tạo clip.", "",
          "## Nhân vật", ""]
    for w in sorted(used, key=lambda x: (list(CHAR).index(used[x]), x)):
        p = used[w]; desc = CHAR[p].split(" VOICE:")[0]
        rp += [f"### {p}-{w}", "", "```text",
               f"Reference sheet of an {desc} Wearing: {WARD[w]}. Three views of the same person side by side: full body front, full body three-quarter, head-and-shoulders portrait. "
               "Neutral expression, plain light-grey studio background, soft even light, photorealistic, 16:9. No text, no labels, no logos.",
               "```", ""]
    rp += ["## Bối cảnh", ""]
    for k, (loc, t) in LOCREF.items():
        rp += [f"### {k}", "", "```text",
               f"Empty {LOC[loc]} No people. {t}. Wide 28 mm view at eye level, photorealistic premium-cinema look, 16:9. No text, no signs, no logos.",
               "```", ""]
    open(os.path.join(ROOT, "REF_PROMPTS.md"), "w").write("\n".join(rp))

    print(f"{len(SCENES)} cảnh, {n} clip, {total} giây ({total/60:.1f} phút); {len(used)} ảnh nhân vật, {len(LOCREF)} ảnh bối cảnh")
    for sc in SCENES: print(f"  Cảnh {sc['n']:2d}: {len(sc['clips']):2d} clip, {sum(c['dur'] for c in sc['clips']):3d} s")
    print("LỖI:" if errs else "Không có lỗi kiểm tra.")
    for e in errs: print("  -", e)
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())

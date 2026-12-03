# -*- coding: utf-8 -*-
"""Sinh toàn bộ file sản xuất từ data.py:
  KICH_BAN_CHI_TIET.md   kịch bản phân cảnh tiếng Việt (từng shot: cỡ cảnh, hành động, thoại, sắc thái)
  kich-ban/canh-XX.md    kịch bản chi tiết từng cảnh + bảng shot
  SHOTS.md               bảng shot cho người render
  NHAN_VAT_FLOW.md       nhân vật theo bộ đồ + prompt ảnh mẫu
  film/cXX/XX-YY.txt     prompt dán vào Flow
  film/shots.json        danh sách shot cho công cụ
Chạy: python3 _tools/build.py  (đứng ở đâu cũng được)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import TITLE, PEOPLE, OUTFITS, PLACES, PLACE_VI, PLACE_FLASH, PLACE_SOUND, LOOK, AVOID, AGE_EDIT, S
try:
    from data import PLACE_AVOID, SHOT_AVOID
except ImportError:
    PLACE_AVOID, SHOT_AVOID = {}, {}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SYL_PER_S = 4.2          # tiếng Việt: ~4,2 âm tiết/giây khi nói chậm rõ
MAX_SECS = 15            # Omni tạo tối đa 15 giây một lần


def tag(p):
    return "@" + p


def tone_en(t):
    return t.split("|")[0].strip()


def tone_vi(t):
    return t.split("|")[1].strip() if "|" in t else t


def full_prompt(code):
    person, flow, outfit, *_ = OUTFITS[code]
    P = PEOPLE[person]
    return (f"Full-body photorealistic character reference of {P['face']}, wearing {outfit}; standing relaxed, face clearly visible; "
            "plain light-grey studio background, soft even daylight, natural skin texture with pores and fine wrinkles, realistic proportions, 8K. "
            + ("Fictional child, not resembling any real person. No text, no logo." if P.get("child") else "Fictional adult, not resembling any real person. No text, no logo."))


def base_of(code):
    b = OUTFITS[code][5]
    return None if b is True else b


def edit_prompt(code):
    person, flow, outfit, *_ = OUTFITS[code]
    if code in AGE_EDIT:
        return AGE_EDIT[code].format(face=PEOPLE[person]["face"], outfit=outfit)
    return f"Same person, same face and hair, exactly. Now wearing {outfit}. Full body, plain light-grey studio background."


def timeline(lines):
    t = 0.3
    out = []
    for ln in lines:
        who, text, tone = ln[:3]
        t += ln[3] if len(ln) > 3 else 0      # khoảng lặng trước câu (giây), tùy chọn
        n = len(text.replace("…", " ").split())
        d = max(0.8, n / SYL_PER_S)
        out.append((round(t, 1), round(t + d, 1), who, text, tone))
        t += d + 0.45
    return out


def shot_secs(minimum, tl):
    if not tl:
        return max(4, minimum)
    return min(MAX_SECS, max(minimum, 4, math.ceil(tl[-1][1] + 2.2)))


def char_line(code):
    if code in OUTFITS:
        person, flow, outfit, *_ = OUTFITS[code]
        P = PEOPLE[person]
        return f"- {tag(person)} = {P['name']}, {P['role']} ({P['face']}); wears {outfit}. Attached image: \"{flow}\"."
    P = PEOPLE[code]
    return f"- {tag(code)} = {P['name']}, {P['role']} ({P['face']}); wears {P['outfit_text']}. No attached image."


def place_of(sc, sh):
    extra = sh[6]
    return extra if extra in PLACES else sc["place"]


def prompt_for(sc, sh, secs, tl, sid=""):
    name, _, codes, cam, action, lines, extra, vi = sh
    place = place_of(sc, sh)
    flash = PLACE_FLASH.get(place, "")
    look = LOOK + (" " + flash if flash else "")
    sound = PLACE_SOUND[place] if (place != sc["place"] and place in PLACE_SOUND) else sc["sound"]
    parts = [f"A single continuous {secs}-second shot, 16:9, one camera angle, no cuts.", "",
             f"[LOOK] {look}", "", f"[PLACE] {PLACES[place]}", ""]
    if codes:
        parts.append("[CHARACTERS] Use the attached character image for each person: same face, same hair, same outfit, exactly.")
        parts += [char_line(c) for c in codes]
        parts.append("Each named person appears exactly once. Background people stay distant, blurred and clearly different from them.")
    else:
        parts.append("[CHARACTERS] No named characters in this shot. Any people stay distant, blurred and anonymous.")
    parts += ["", f"[CAMERA] {cam}.", "", f"[ACTION] {action}", ""]
    if tl:
        if any(PEOPLE[w].get("offscreen") for _, _, w, _, _ in tl):
            parts.append("[DIALOGUE] In Vietnamese, standard Northern Vietnamese accent; each line spoken exactly once; people in frame lip-sync exactly and only the speaker moves the lips; the off-screen voice comes from outside the frame and nobody in frame moves the lips while it speaks:")
        else:
            parts.append("[DIALOGUE] In Vietnamese with exact lip-sync, standard Northern Vietnamese accent; each line spoken exactly once, on camera; only the speaker moves the lips:")
        for a, b, who, text, tone in tl:
            P = PEOPLE[who]
            if P.get("offscreen"):
                parts.append(f"- {a}s–{b}s, {P['role']}, never seen, speaking from off-screen ({P['voice']}, {tone_en(tone)}): {text}")
            else:
                parts.append(f"- {a}s–{b}s, {tag(who)} ({P['voice']}, {tone_en(tone)}): {text}")
        parts.append(f"After the last word nobody speaks until {secs}.0s. Never read these directions aloud.")
    else:
        parts.append("[DIALOGUE] None. Nobody speaks in this shot.")
    extra_avoid = "; ".join(x for x in (SHOT_AVOID.get(sid, ""), PLACE_AVOID.get(place, "")) if x)
    parts += ["", f"[SOUND] {sound}", "", f"[AVOID] {extra_avoid + '; ' if extra_avoid else ''}{AVOID}"]
    return "\n".join(parts) + "\n"


def check():
    """Bắt lỗi dữ liệu trước khi sinh file."""
    errs = []
    for sc in S:
        for i, sh in enumerate(sc["shots"], 1):
            sid = f"{sc['num']}-{i:02d}"
            if len(sh) != 8:
                errs.append(f"{sid}: shot phải có 8 phần tử (có {len(sh)})"); continue
            name, mins, codes, cam, action, lines, extra, vi = sh
            for c in codes:
                if c not in OUTFITS and not (c in PEOPLE and PEOPLE[c].get("text_only")):
                    errs.append(f"{sid}: mã '{c}' không có trong OUTFITS")
            if len([c for c in codes if c in OUTFITS]) > 2:
                errs.append(f"{sid}: quá 2 nhân vật gắn ảnh")
            if extra and extra not in PLACES:
                errs.append(f"{sid}: bối cảnh '{extra}' không có")
            if not vi:
                errs.append(f"{sid}: thiếu mô tả tiếng Việt")
            in_frame = {OUTFITS[c][0] if c in OUTFITS else c for c in codes}
            for ln in lines:
                who, text, tone = ln[:3]
                if who not in PEOPLE:
                    errs.append(f"{sid}: người nói '{who}' không có")
                elif who not in in_frame and not PEOPLE[who].get("offscreen"):
                    errs.append(f"{sid}: {who} nói nhưng không có trong khung")
                if "|" not in tone:
                    errs.append(f"{sid}: sắc thái thiếu phần tiếng Việt ('en|vi')")
            tl = timeline(lines)
            if tl and tl[-1][1] + 1.0 > MAX_SECS:
                errs.append(f"{sid}: thoại quá dài cho {MAX_SECS}s")
    for sc in S:
        for p in [sc["place"]] + [sh[6] for sh in sc["shots"] if sh[6]]:
            if p not in PLACE_VI:
                errs.append(f"cảnh {sc['num']}: thiếu PLACE_VI['{p}']")
    ids = {f"{sc['num']}-{i:02d}": sh[0] for sc in S for i, sh in enumerate(sc["shots"], 1)}
    for k in SHOT_AVOID:
        if k not in ids:
            errs.append(f"SHOT_AVOID: không có shot {k}")
    if errs:
        print("\n".join(sorted(set(errs)))); sys.exit(1)


def fmt_secs(t):
    return f"{t // 60:02d}:{t % 60:02d}"


def screenplay_scene(sc, rows_data, start):
    """Kịch bản phân cảnh tiếng Việt cho một cảnh."""
    places = []
    for p in [sc["place"]] + [r["place"] for r in rows_data]:
        if PLACE_VI[p] not in places:
            places.append(PLACE_VI[p])
    out = [f"## CẢNH {sc['num']} · {sc['title'].upper()}", "",
           f"*{sc['act']} · {sc['when']} · {len(rows_data)} shot · {sum(r['secs'] for r in rows_data)} giây · phút {fmt_secs(start)}*", "",
           "**Bối cảnh:** " + " / ".join(places), ""]
    for k, lab in (("goal", "Mục đích cảnh"), ("mood", "Cảm xúc & nhịp"), ("music", "Nhạc khi dựng"), ("trans", "Chuyển cảnh vào")):
        if sc.get(k):
            out.append(f"- **{lab}:** {sc[k]}")
    out.append("")
    for r in rows_data:
        flash = " · *hồi tưởng*" if r["place"] in PLACE_FLASH else ""
        out.append(f"**{r['id']}** · {r['name']} · {r['secs']}s{flash}  ")
        out.append(r["vi"])
        for who, text, tone, *_ in r["lines"]:
            out.append(f"> **{PEOPLE[who]['name'].upper()}** *({tone_vi(tone)})*: {text}  ")
        out.append("")
    return out


def main():
    check()
    manifest = []; total = 0; gen_total = 0
    os.makedirs(os.path.join(ROOT, "kich-ban"), exist_ok=True)
    shots_md = [f"# {TITLE} — bảng shot", "",
                "*Sinh bởi `_tools/build.py` từ `_tools/data.py`. Sửa dữ liệu rồi chạy lại.* Flow: Omni 1.2 Flash, 16:9, 720p, x1. Tên video trên Flow: `<shot> · <tên>`.", ""]
    screenplay = [f"# {TITLE} — Kịch bản phân cảnh chi tiết", "",
                  "*Sinh bởi `_tools/build.py` từ `_tools/data.py`. Mỗi shot là một clip Flow liền mạch, một góc máy. "
                  "Thoại in đậm tên người nói, sắc thái trong ngoặc. Thẻ chữ và nhạc chèn khi dựng.*", ""]
    index = ["| Cảnh | Tên | Hồi | Thời điểm | Shot | Giây |", "|---|---|---|---|---|---|"]
    for sc in S:
        d = os.path.join(ROOT, "film", "c" + sc["num"]); os.makedirs(d, exist_ok=True)
        rows = []; rows_data = []; sc_secs = 0
        for i, sh in enumerate(sc["shots"], 1):
            sid = f"{sc['num']}-{i:02d}"
            name, mins, codes, cam, action, lines, extra, vi = sh
            tl = timeline(lines); secs = shot_secs(mins, tl)
            fpath = os.path.join(d, f"{sid}.txt")
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(prompt_for(sc, sh, secs, tl, sid))
            attach = ", ".join(OUTFITS[c][1] for c in codes if c in OUTFITS) or "Text-to-Video"
            gen_total += secs; sc_secs += secs
            dia = " / ".join(f"{PEOPLE[w]['name']}: {t}" for w, t, *_ in lines)
            rows.append(f"| {sid} | {name} | {secs} | {attach} | {dia} |")
            rows_data.append(dict(id=sid, name=name, secs=secs, place=place_of(sc, sh), vi=vi, lines=lines))
            manifest.append(dict(id=sid, scene=sc["num"], name=name, secs=secs, place=place_of(sc, sh),
                                 attach=[OUTFITS[c][1] for c in codes if c in OUTFITS],
                                 prompt=os.path.relpath(fpath, ROOT), output=f"film/clips/{sid}.mp4"))
        sp = screenplay_scene(sc, rows_data, total)
        screenplay += sp + ["---", ""]
        total += sc_secs
        hdr = f"## Cảnh {sc['num']} · {sc['title']} · {sc['when']}"
        tbl = ["| Shot | Tên | Giây | Đính trên Flow | Thoại |", "|---|---|---|---|---|"] + rows
        shots_md += [hdr, ""] + tbl + [""]
        index.append(f"| [{sc['num']}](canh-{sc['num']}.md) | {sc['title']} | {sc['act']} | {sc['when']} | {len(sc['shots'])} | {sc_secs} |")
        outfits = sorted({c for sh in sc["shots"] for c in sh[2] if c in OUTFITS})
        with open(os.path.join(ROOT, "kich-ban", f"canh-{sc['num']}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(["# " + sp[0][3:], ""] + sp[2:] +
                              ["## Nhân vật & bộ đồ (tên trên Flow)", ""] + [f"- {OUTFITS[c][1]}" for c in outfits] +
                              ["", "## Bảng shot", ""] + tbl +
                              ["", f"Prompt Flow từng shot: `film/c{sc['num']}/`. Clip đã tải: `film/clips/{sc['num']}-*.mp4`.", ""]))
    summary = f"**{len(S)} cảnh · {len(manifest)} shot · {total // 60} phút {total % 60} giây chưa tính thẻ chữ · {gen_total} giây cần tạo trên Flow.**\n"
    shots_md.insert(4, summary)
    screenplay.insert(4, summary)
    with open(os.path.join(ROOT, "SHOTS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(shots_md))
    with open(os.path.join(ROOT, "KICH_BAN_CHI_TIET.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(screenplay))
    with open(os.path.join(ROOT, "film", "shots.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "kich-ban", "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join([f"# {TITLE} — Kịch bản từng cảnh", "",
                           f"*Sinh bởi `_tools/build.py`.* **{len(S)} cảnh · {len(manifest)} shot · ~{total // 60} phút {total % 60} giây, chưa tính thẻ chữ.** "
                           "Bản liền một file: `../KICH_BAN_CHI_TIET.md`.", ""] + index) + "\n")
    # NHAN_VAT_FLOW.md
    nv = [f"# {TITLE} — Nhân vật theo bộ đồ trên Flow", "",
          "*Sinh bởi `_tools/build.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Tạo bộ gốc (★) bằng prompt đầy đủ; các bộ còn lại đính ảnh bộ ở cột *Gốc từ* rồi dùng *Prompt sửa* "
          "(nếu sửa ra lệch mặt thì dùng *Prompt đầy đủ*). Hồ sơ tính cách: `NHAN_VAT_GOC.md`.", "",
          "## Khóa mặt và giọng", "", "| Tag | Nhân vật | Khuôn mặt | Giọng |", "|---|---|---|---|"]
    for k, P in PEOPLE.items():
        nv.append(f"| `@{k}` | {P['name']}{' *(không gắn ảnh)*' if P.get('text_only') else ''} | {P['face']} | {P['voice']} |")
    nv += ["", f"## {len(OUTFITS)} nhân vật theo bộ đồ", "",
           "| Mã | Tên trên Flow | Cảnh dùng | Ghi chú | Gốc từ | Prompt sửa | Prompt đầy đủ |", "|---|---|---|---|---|---|---|"]
    for c, (person, flow, outfit, scenes, note, base) in OUTFITS.items():
        b = base_of(c)
        nv.append(f"| {c}{' ★' if b is None else ''} | {flow} | {scenes} | {note} | {OUTFITS[b][1] if b else '—'} | "
                  f"{edit_prompt(c) if b else '—'} | {full_prompt(c)} |")
    with open(os.path.join(ROOT, "NHAN_VAT_FLOW.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(nv) + "\n")
    print(f"{len(S)} cảnh, {len(manifest)} shot, {total // 60}:{total % 60:02d} phim, {gen_total}s cần tạo (~{gen_total * 4} credit)")


if __name__ == "__main__":
    main()

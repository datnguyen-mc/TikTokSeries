#!/usr/bin/env python3
"""Cái Lò Trong Bếp — giao shot cho Tác nhân Flow bằng PROMPT ĐẦY ĐỦ, nguyên văn.

Vì sao có file này (10/12/2026): bản giao rút gọn (agent_brief.py) để Tác nhân tự viết lại prompt, và nó viết
gọn đi: mất khối [PLACE] khóa bố cục, mất [CHARACTERS], mất mô tả giọng, mất gần hết [AVOID], lại đặt thoại
trong ngoặc kép. Như vậy không đúng chuẩn prompt của kênh (FLOW_GUIDE.md, flowkit/docs/TIKTOK_PROMPT_SPEC.md,
omni-flash-prompt-contract.md: mỗi prompt tự đứng được, lặp đủ mọi khóa, thoại không ngoặc kép, [AVOID] ở cuối).
Bản này đưa nguyên file prompt film/v1/cNN/NN-SS.txt vào giữa <<< >>> và bắt Tác nhân dùng đúng từng chữ.
Đã thử với CL 01-18: nhật ký của clip trên Flow khớp 3.687/3.687 ký tự.

Chạy (đứng ở thư mục TikTokSeries):
    python3 cai-lo-trong-bep/_san-xuat/_tools/agent_full.py            # ghi film/v1/agent-full/canh-SS_pN.txt
    python3 cai-lo-trong-bep/_san-xuat/_tools/agent_full.py 6          # số clip tối đa mỗi lệnh (mặc định 6)
Mỗi file là MỘT lệnh, dán nguyên vào ô Tác nhân Flow, chờ nó báo chi phí (= tổng giây x 3) rồi mới phê duyệt.
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build_phim.py"))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

HEAD = ("Create these {n} video clips in this exact order. Every clip: Omni 1.2 Flash, Ingredients (Thành phần), 16:9, 720p, "
        "1 result, exactly the stated duration. Attach to each clip exactly the ingredients listed after ATTACH (Flow characters and "
        "images, by exact name) and nothing else. Name each clip exactly as written after CLIP. For each clip, the text between <<< and >>> "
        "is the complete video prompt: use it EXACTLY and COMPLETELY, word for word, from its first words to the last full stop of [AVOID]. "
        "Do not shorten, summarise, paraphrase, reorder or translate it, do not put any dialogue in quotation marks, and do not add anything.")


def one_line(text):
    return " ".join(x.strip() for x in text.split("\n") if x.strip())


def clips(scenes=None):
    out = []
    for sc, sd in b.SCENES.items():
        if scenes and sc not in scenes:
            continue
        for s in sd["shots"]:
            _, dur, _ = b.timing(s)
            out.append(dict(code=s["code"], scene=sc, dur=dur, attach=b.refs(s), prompt=one_line(b.prompt(s, sd["act"]))))
    return out


def entry(c):
    att = "; ".join(c["attach"]) if c["attach"] else "nothing"
    return f"CLIP: CL {c['code']} | DURATION: {c['dur']} seconds | ATTACH: {att} | PROMPT: <<< {c['prompt']} >>>"


def message(batch):
    return HEAD.format(n=len(batch)) + " ||| " + " ||| ".join(entry(c) for c in batch)


def fnv(s):
    h = 0x811C9DC5
    for ch in s:
        o = ord(ch)
        for byte in (o & 0xFF, o >> 8):
            h = ((h ^ byte) * 0x01000193) & 0xFFFFFFFF
    return h


def main():
    per = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    out_dir = os.path.join(b.ROOT, b.FILM, "agent-full")
    os.makedirs(out_dir, exist_ok=True)
    index = ["# Lệnh giao cho Tác nhân Flow — prompt đầy đủ, nguyên văn", "",
             "Mỗi file là một lệnh. Dán nguyên file vào ô Tác nhân, chờ báo chi phí (= tổng giây x 3), đúng thì phê duyệt.",
             "Sau mỗi lệnh mở một clip bất kỳ, bấm *Hiện nhật ký* và so số ký tự của prompt với cột *Ký tự* trong `PROMPT_CHECK.md`.", "",
             "| File | Shot | Giây | Tín dụng |", "|---|---|---|---|"]
    check = ["# Số ký tự và mã kiểm của từng prompt (một dòng)", "", "| Shot | Giây | Ký tự | Mã kiểm (FNV-1a) | Thành phần |", "|---|---|---|---|---|"]
    for sc in b.SCENES:
        cs = clips([sc])
        for c in cs:
            check.append(f"| {c['code']} | {c['dur']} | {len(c['prompt'])} | {fnv(c['prompt']):08x} | {', '.join(c['attach'])} |")
        parts = [cs[i:i + per] for i in range(0, len(cs), per)]
        for i, part in enumerate(parts, 1):
            name = f"canh-{sc}_p{i:02d}.txt"
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
                f.write(message(part) + "\n")
            secs = sum(c["dur"] for c in part)
            index.append(f"| {name} | {part[0]['code']} → {part[-1]['code']} | {secs} | {secs * 3} |")
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(index) + "\n")
    with open(os.path.join(out_dir, "PROMPT_CHECK.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(check) + "\n")
    print("ghi", out_dir)


if __name__ == "__main__":
    main()

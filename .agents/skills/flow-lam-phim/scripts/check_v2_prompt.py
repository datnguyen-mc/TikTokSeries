#!/usr/bin/env python3
"""Validator cho prompt phim 15 giây Google Flow (skill flow-lam-phim).

Kiểm tra tự động trước khi đưa prompt lên Google Flow:
  1. Đủ 8 khối bắt buộc ([STYLE], [LIGHTING], [LOCATION], [CHARACTERS], [SHOT LIST], [TIMELINE], [AUDIO], [AVOID]).
  2. Đúng 15 dòng step từng giây (0–1s ... 14–15s).
  3. Mốc cắt shot đúng giây tròn, mỗi shot >= 2s, xen kẽ cỡ cảnh.
  4. Kiểm tra toán học thoại: mỗi Turn phải kết thúc sớm hơn mốc cắt shot >= 0.4s (tránh tràn tiếng sang mặt người khác!).
  5. Kiểm tra khóa tuổi giọng trong mọi Turn (phải ghi rõ tuổi, vd "of 72", "of 30", "30-year-old", ...).
  6. Cảnh báo từ khóa dễ gây lỗi chính sách Flow (ngã/bất động/tiền nong cạnh người ốm) và lỗi "giả" (diễn lố, đặt đồ lên giường, đi về phía cửa sổ).

Cách chạy:
  python3 .agents/skills/flow-lam-phim/scripts/check_v2_prompt.py path/to/clip-01.txt [clip-02.txt ...]
"""
import re, sys

REQUIRED_SECTIONS = [
    "[STYLE]", "[LIGHTING]", "[LOCATION]", "[CHARACTERS]",
    "[SHOT LIST", "[TIMELINE", "[AUDIO]", "[AVOID]"
]

POLICY_RISK = [
    (r"\bknees?\s+(suddenly\s+)?buckl", "Mô tả khụy gối ngã dễ bị Flow chặn chính sách"),
    (r"\blying motionless on (the )?(red )?bricks\b", "Mô tả nằm bất động ngoài sân dễ bị Flow chặn"),
    (r"\bcold hand\b", "Cụm 'cold hand' dễ kích hoạt bộ lọc tử vong/gây hại"),
    (r"\b(blood|bleeding|slap|punch|hit|choke|strangle|knife|weapon)\b", "Từ khóa bạo lực/máu me dễ bị Flow chặn"),
    (r"\b(đồng nào|tiền viện phí)\b", "Nhắc trực tiếp tiền nong trong bối cảnh người ốm dễ bị Flow chặn"),
]

SICK_MONEY_PAT = r"\b(triệu|đồng)\b"
SICK_CTX_PAT = r"\b(hospital|ward|IV|bệnh viện|tai biến|nằm viện|đang ốm|nằm ốm|bác sĩ|y tá)\b"

REALISM_RISK = [
    (r"\bgrimac(e|ing)\b(?!.*no theatrical)", "Tránh mô tả nhăn mặt kịch hóa (trừ khi nằm trong câu cấm)"),
    (r"\brests? open on the sheet\b", "Dễ khiến tay người bệnh ngửa cứng đơ như tượng — đổi sang 'rests naturally relaxed'"),
    (r"\bwalk(s|ing)? (away )?(out|toward the back)\b", "Cần chỉ rõ hướng đi về phía cửa ra vào (tránh đi về phía cửa sổ phía sau)"),
]


def count_syllables(text: str) -> int:
    clean = re.sub(r"[^\w'À-ỹ\s]", " ", text)
    return len([w for w in clean.split() if w.strip("'")])


def check_file(path: str) -> tuple[list[str], list[str]]:
    txt = open(path, encoding="utf-8").read()
    errs, warns = [], []

    # 1. Sections
    for sec in REQUIRED_SECTIONS:
        if sec not in txt:
            errs.append(f"Thiếu khối bắt buộc: {sec}")

    # 2. 15 steps (0-1s .. 14-15s)
    steps = re.findall(r"^- (\d+)[–-](\d+)s\b", txt, re.M)
    expected = [(str(i), str(i + 1)) for i in range(15)]
    if steps != expected:
        errs.append(f"Timeline không đủ đúng 15 dòng 0–1s..14–15s (tìm thấy {len(steps)} dòng)")
    if "- Incoming handoff:" not in txt or "- Outgoing handoff:" not in txt:
        warns.append("Nên ghi rõ '- Incoming handoff:' và '- Outgoing handoff:' để khóa mạch nối đầu-cuối giữa 2 clip liên tiếp")

    # 3. Shots & cuts
    shots = re.findall(r"^- Shot (\d+),\s*(\d+)[–-](\d+)s:\s*(.+)$", txt, re.M)
    if not (3 <= len(shots) <= 5):
        warns.append(f"Số shot = {len(shots)} (khuyến nghị 3–5 shot trong clip 15s)")
    shot_spans = []
    for num, a, b, cam in shots:
        ai, bi = int(a), int(b)
        shot_spans.append((ai, bi, cam))
        if bi - ai < 2:
            errs.append(f"Shot {num} ({ai}–{bi}s) ngắn hơn 2 giây")
    if shot_spans and (shot_spans[0][0] != 0 or shot_spans[-1][1] != 15):
        errs.append(f"Shot spans không phủ đúng 0–15s: {[(a, b) for a, b, _ in shot_spans]}")

    # 4. Turns, age lock, and cut-bleed check
    turns = re.findall(
        r'^- Turn (\d+),\s*([\d.]+)[–-]([\d.]+)s,\s*spoken on camera by ([^:]+):\s*"([^"]+)"',
        txt, re.M
    )
    total_syll = 0
    for tnum, ts, te, desc, line in turns:
        s_t, e_t = float(ts), float(te)
        syll = count_syllables(line)
        total_syll += syll
        # Age in voice description
        if not re.search(r"\b(of \d{1,2}|\d{1,2}-year-old)\b", desc):
            errs.append(f"Turn {tnum} thiếu quy định độ tuổi cụ thể trong mô tả giọng: {desc[:60]}")
        # Estimate realistic duration by pace
        if "speaking slowly" in desc:
            rate = 3.0
        elif "speaking quickly" in desc:
            rate = 4.2
        else:
            rate = 3.6
        est_end = s_t + syll / rate
        # Find shot containing s_t
        for a, b, _ in shot_spans:
            if a <= s_t < b:
                if est_end > b - 0.35:
                    errs.append(
                        f"Turn {tnum} ({syll} âm tiết, ước tính hết {est_end:.1f}s) có nguy cơ TRÀN TIẾNG qua mốc cắt {b}s của Shot ({a}–{b}s)!"
                    )
                if e_t > b - 0.25:
                    warns.append(f"Turn {tnum} ghi mốc hết {e_t}s quá sát mốc cắt {b}s (nên chừa >= 0.4s)")
                break
    is_solitary_whisper = (
        len(turns) == 1
        and total_syll <= 8
        and any(k in turns[0][3].lower() for k in ("whisper", "hushed", "faint"))
    )
    if turns and not is_solitary_whisper and not (22 <= total_syll <= 54):
        warns.append(f"Tổng số âm tiết = {total_syll} (khuyến nghị 24–30 âm tiết cho clip có đoạn lặng dài, 34–52 âm tiết cho clip đối thoại)")

    # 5. Character tag anti-burn safeguard in AVOID
    avoid_idx = txt.find("[AVOID]")
    avoid_blk = txt[avoid_idx:] if avoid_idx != -1 else ""
    body_blk = txt[:avoid_idx] if avoid_idx != -1 else txt
    if "tag" not in avoid_blk.lower() and "@-" not in avoid_blk.lower():
        warns.append("Khối [AVOID] nên cấm rõ 'character tag overlays / @-mentions' để tránh Flow in đè @Tag lên góc hình")
    if "theatrical" not in avoid_blk.lower() and "grimac" not in avoid_blk.lower():
        warns.append("Khối [AVOID] nên cấm rõ 'theatrical grimacing, exaggerated expressions' để diễn xuất thật hơn")

    # 5b. Character @Tag count (<= 3) and declaration match (body only, excluding AVOID)
    char_idx = body_blk.find("[CHARACTERS]")
    shot_idx = body_blk.find("[SHOT LIST")
    if char_idx != -1 and shot_idx != -1:
        char_blk = body_blk[char_idx:shot_idx]
        declared_tags = set(re.findall(r"^- (@[A-Za-z]+)\s*=", char_blk, re.M))
        used_tags = set(re.findall(r"@[A-Za-z]+", body_blk))
        undeclared = sorted(used_tags - declared_tags)
        if undeclared:
            errs.append(f"Thẻ @Tag chưa khai báo trong [CHARACTERS] (tránh nhắc @Tag người vắng mặt): {undeclared}")
        if len(declared_tags) > 3:
            errs.append(f"Quá 3 nhân vật có @Tag trong một clip 15s ({len(declared_tags)}: {sorted(declared_tags)})")

    # 5c. No production ID / meta-instruction leaks in prompt text
    meta_hit = re.search(r"\b(P[1-4]-\d{2}|Save Frame|Flow Save)\b", body_blk)
    if meta_hit:
        warns.append(f"Chứa mã sản xuất/ghi chú nội bộ '{meta_hit.group(0)}' trong prompt — nên thay bằng 'the attached previous frame'")

    # 6. Policy & realism risks (check body only, excluding AVOID)
    for pat, msg in POLICY_RISK:
        if re.search(pat, body_blk, re.I):
            errs.append(f"[POLICY] {msg}")
    if re.search(SICK_MONEY_PAT, body_blk, re.I) and re.search(SICK_CTX_PAT, body_blk, re.I):
        errs.append("[POLICY] Nhắc trực tiếp số tiền ('triệu/đồng') trong bối cảnh người ốm/bệnh viện dễ bị Flow chặn")
    for pat, msg in REALISM_RISK:
        if re.search(pat, body_blk, re.I):
            warns.append(f"[REALISM] {msg}")

    return errs, warns


def main():
    if len(sys.argv) < 2:
        print("Usage: check_v2_prompt.py <prompt1.txt> [...]")
        sys.exit(2)
    any_err = False
    for p in sys.argv[1:]:
        errs, warns = check_file(p)
        status = "FAIL" if errs else ("WARN" if warns else "PASS")
        print(f"=== {status}: {p} (errors={len(errs)}, warns={len(warns)}) ===")
        for e in errs:
            print("  [ERROR]", e)
            any_err = True
        for w in warns:
            print("  [WARN ]", w)
    sys.exit(1 if any_err else 0)


if __name__ == "__main__":
    main()

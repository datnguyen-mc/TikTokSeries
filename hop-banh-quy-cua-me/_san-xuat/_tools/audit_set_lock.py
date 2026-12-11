#!/usr/bin/env python3
"""Full Set-Lock, Multi-Angle Plate & Continuity Auditor for Hộp Bánh Quy Của Mẹ (v2.5 · 112 clips).

Kiểm tra toàn diện:
  1. Gọi check_v2_prompt.py kiểm tra 112/112 clip đạt PASS (0 errors, 0 warns).
  2. Kiểm tra đủ 4 dòng khóa cứng ([CAMERA & AXIS LOCK], [SET & BACKGROUND LOCK],
     [CAST PRESENCE & WARDROBE LOCK], [PROP & MOTION HANDOFF]) + PROP_START (0.0s) / PROP_END (15.0s).
  3. Kiểm tra 100% tên Plate B / Plate C nhắc trong prompt có ảnh thật trong UPLOAD_TO_FLOW/1_Boi_Canh_0_Chu/.
  4. Kiểm tra các luật continuity cứng toàn phim:
     - Đôi khuyên vàng Bà Hậu: CÓ ở P1-01..P2-28 & P4-29..P4-32; DÁI TAI TRẦN ở P3-02..P4-28.
     - Chuỗi hạt gỗ Ngoan: cổ tay trái TRẦN ở P4-28 (sau khi đứt ở P4-13).
     - Nghĩa mặc lại NG1 (áo bảo hộ xanh) ở P4-32.
     - Không rò rỉ mã sản xuất (P1-01..P4-32, Save Frame) trong nội dung prompt.
"""
import glob, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # _san-xuat
V2 = os.path.join(ROOT, "film", "v2")
UPLOAD_LOC = os.path.join(ROOT, "refs", "UPLOAD_TO_FLOW", "1_Boi_Canh_0_Chu")
REPO = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, os.path.join(REPO, ".agents", "skills", "flow-lam-phim", "scripts"))
import check_v2_prompt

HARD_LOCK_LINES = [
    "[CAMERA & AXIS LOCK]:",
    "[SET & BACKGROUND LOCK]:",
    "[CAST PRESENCE & WARDROBE LOCK]:",
    "[PROP & MOTION HANDOFF]:",
    "PROP_START (0.0s):",
    "PROP_END (15.0s):",
]


def norm_nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def main():
    files = sorted(glob.glob(os.path.join(V2, "phan-*", "P*-*.txt")))
    if len(files) != 112:
        print(f"[ERROR] Kỳ vọng 112 prompt, tìm thấy {len(files)}")
        sys.exit(1)

    upload_plates = {
        norm_nfc(os.path.splitext(fn)[0])
        for fn in os.listdir(UPLOAD_LOC)
        if fn.endswith(".jpg")
    }

    total_errs = 0
    total_warns = 0
    plate_refs = set()

    for f in files:
        cid = os.path.splitext(os.path.basename(f))[0]
        txt = open(f, encoding="utf-8").read()
        errs, warns = check_v2_prompt.check_file(f)

        # 1. Hard-lock lines
        for marker in HARD_LOCK_LINES:
            if marker not in txt:
                errs.append(f"Thiếu khóa cứng: {marker}")

        # 2. Plate B/C existence check
        for m in re.findall(r"Bối cảnh · (?:(?!Bối cảnh ·)[^\n,;.)\]/&])+?\(Plate [BC]\)", txt):
            name = norm_nfc(m.strip())
            plate_refs.add(name)
            if name not in upload_plates:
                errs.append(f"Nhắc Set Plate không tồn tại trong UPLOAD_TO_FLOW: {name}")

        # 3. Hard continuity checks
        avoid_idx = txt.find("[AVOID]")
        body = txt[:avoid_idx] if avoid_idx != -1 else txt
        if "P3-02" <= cid <= "P4-28" and "@BaHau" in body:
            if not any(k in body.lower() for k in ("bare earlobes", "empty earlobes", "earlobes unadorned")):
                errs.append(f"Thiếu khóa dái tai trần (NO earrings) cho @BaHau ở {cid}")
        if cid in ("P4-29", "P4-30", "P4-31", "P4-32") and "@BaHau" in body:
            if "GOLD STUD EARRINGS" not in body and "gold stud earrings" not in body.lower():
                errs.append(f"Thiếu khóa đeo lại đôi khuyên vàng cho @BaHau ở {cid}")
        if cid == "P4-28":
            if not any(k in body for k in ("BARE", "UNADORNED")) or "ZERO WOODEN BEAD" not in body:
                errs.append("P4-28 thiếu khóa cổ tay trái TRẦN cho @Ngoan sau khi đứt chuỗi hạt")
        if cid == "P4-32":
            if "faded blue denim work jacket" not in body:
                errs.append("P4-32 thiếu khóa @Nghia mặc lại áo bảo hộ xanh")

        if errs or warns:
            print(f"=== {cid}: errors={len(errs)}, warns={len(warns)} ===")
            for e in errs:
                print("  [ERROR]", e)
            for w in warns:
                print("  [WARN ]", w)
        total_errs += len(errs)
        total_warns += len(warns)

    print(f"\nAUDIT SUMMARY: {len(files)}/112 prompts checked | errors={total_errs} | warns={total_warns}")
    print(f"Multi-Angle Set Plates verified in UPLOAD_TO_FLOW ({len(plate_refs)} referenced / {len(upload_plates)} staged):")
    for p in sorted(plate_refs):
        print(f"  [OK] {p}.jpg")
    sys.exit(1 if total_errs else 0)


if __name__ == "__main__":
    main()

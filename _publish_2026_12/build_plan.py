#!/usr/bin/env python3
"""Build verified publish_plan.json and LICH_DANG_10-18_THANG_12.md for the 3 films."""
import json
import os
import re
from pathlib import Path

BASE = Path("/Users/iseul-a/Documents/TikTokSeries")
OUT_DIR = BASE / "_publish_2026_12"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_yt_caption_txt(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    sections = {}
    headers = [
        "TIÊU ĐỀ KHUYÊN DÙNG",
        "MÔ TẢ YOUTUBE — COPY PHẦN DƯỚI",
        "TIÊU ĐỀ THAY THẾ",
        "BÌNH LUẬN GHIM",
        "CAPTION NGẮN ĐỂ GIỚI THIỆU PHIM",
        "TAGS",
        "THÔNG TIN TỆP",
    ]
    positions = []
    for h in headers:
        m = re.search(rf"^{re.escape(h)}\s*$", text, re.MULTILINE)
        if m:
            positions.append((m.start(), m.end(), h))
    positions.sort()
    for i, (_, end, h) in enumerate(positions):
        next_start = positions[i + 1][0] if i + 1 < len(positions) else len(text)
        sections[h] = text[end:next_start].strip()
    return {
        "title": sections["TIÊU ĐỀ KHUYÊN DÙNG"],
        "description": sections["MÔ TẢ YOUTUBE — COPY PHẦN DƯỚI"],
        "tags": [t.strip() for t in sections["TAGS"].split(",") if t.strip()],
        "pinned_comment": sections["BÌNH LUẬN GHIM"],
    }


def trim_yt_title(title: str, max_len: int = 100) -> str:
    title = title.strip()
    if len(title) <= max_len:
        return title
    # First remove trailing #Shorts (already in description)
    t2 = re.sub(r"\s+#Shorts$", "", title).strip()
    if len(t2) <= max_len:
        return t2
    # Shorten film name suffix if still slightly over
    t3 = t2.replace(" | Người Đàn Bà Gánh Cả Nhà Chồng", " | Người Đàn Bà Gánh Nhà Chồng")
    if len(t3) <= max_len:
        return t3
    return t3[: max_len - 1].rstrip() + "…"


def parse_tong_tai_short_md(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    # TikTok block
    m_tt = re.search(r"## TikTok\s+```text\n(.*?)\n```", text, re.DOTALL)
    # YT Title block
    m_yt_title = re.search(r"\*\*Tiêu đề\*\*[^\n]*\n\s*```text\n(.*?)\n```", text, re.DOTALL)
    # YT Desc block
    m_yt_desc = re.search(r"\*\*Mô tả:\*\*\s*```text\n(.*?)\n```", text, re.DOTALL)
    # Pinned comment
    m_pin = re.search(r"\*\*Bình luận ghim:\*\*\s*`([^`]+)`", text)
    return {
        "tiktok_caption": m_tt.group(1).strip() if m_tt else "",
        "yt_title": trim_yt_title(m_yt_title.group(1).strip()) if m_yt_title else "",
        "yt_description": m_yt_desc.group(1).strip() if m_yt_desc else "",
        "pinned_comment": m_pin.group(1).strip() if m_pin else "",
    }


def parse_tong_tai_fb(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## Phần (\d)/3 — ", text, flags=re.MULTILINE)
    res = []
    date_replacements = {
        "Thứ Hai 30/11 – 20:30": "Thứ Sáu 11/12 – 20:30",
        "Thứ Ba 1/12 – 20:30": "Thứ Bảy 12/12 – 20:30",
    }
    for i in range(1, len(parts), 2):
        num = int(parts[i])
        body = parts[i + 1]
        m_title = re.search(r"\*\*Tiêu đề video:\*\*\s*```text\n(.*?)\n```", body, re.DOTALL)
        m_post = re.search(r"\*\*Nội dung bài đăng:\*\*\s*```text\n(.*?)\n```", body, re.DOTALL)
        m_pin = re.search(r"\*\*Bình luận ghim:\*\*\s*`([^`]+)`", body)
        post = m_post.group(1).strip() if m_post else ""
        for old, new in date_replacements.items():
            post = post.replace(old, new)
        res.append(
            {
                "part": num,
                "title": m_title.group(1).strip() if m_title else "",
                "description": post,
                "pinned_comment": m_pin.group(1).strip() if m_pin else "",
            }
        )
    return res


def parse_ndb_social(path: Path) -> tuple[list[dict], list[dict]]:
    text = path.read_text(encoding="utf-8")
    part_a, part_b = text.split("B. FACEBOOK —")
    shorts = []
    for m in re.finditer(
        r"SHORT (\d+) · (SHORT-\d+_[^\s]+\.mp4)[^\n]*\n\n\[TikTok\]\n(.*?)\n\n\[YouTube Shorts\]\nTiêu đề: (.*?)\nMô tả: (.*?)\n\nBình luận ghim: (.*?)(?=\n\n---|\Z)",
        part_a,
        re.DOTALL,
    ):
        num = int(m.group(1))
        fname = m.group(2).strip()
        tt_cap = m.group(3).strip().replace("#giadinh #tretho #giadinh", "#giadinh #tretho")
        yt_title = trim_yt_title(m.group(4).strip())
        yt_desc = m.group(5).strip().replace("#giadinh #tretho #giadinh", "#giadinh #tretho")
        pin = m.group(6).strip()
        shorts.append(
            {
                "num": num,
                "filename": fname,
                "tiktok_caption": tt_cap,
                "yt_title": yt_title,
                "yt_description": yt_desc,
                "pinned_comment": pin,
            }
        )

    fb_videos = []
    for m in re.finditer(
        r"Phần (\d)/4 · (FB_Phan-\d-4_[^\s]+\.mp4)[^\n]*\n\n(.*?)(?=\n\n---|\n\n\nGHI CHÚ|\Z)",
        part_b,
        re.DOTALL,
    ):
        num = int(m.group(1))
        fname = m.group(2).strip()
        desc = m.group(3).strip()
        # Schedule: P1=13/12 20:30, P2=14/12 12:30, P3=14/12 20:30, P4=15/12 20:30
        if num == 1:
            desc = desc.replace("Xem tiếp Phần 2 vào tối mai.", "Xem tiếp Phần 2 vào trưa mai (14/12 – 12:30).")
            title = "Người Đàn Bà Gánh Cả Nhà Chồng – Phần 1/4: Ba giờ sáng"
        elif num == 2:
            desc = desc.replace("Xem tiếp Phần 3 vào tối mai.", "Xem tiếp Phần 3 vào tối nay (14/12 – 20:30).")
            title = "Người Đàn Bà Gánh Cả Nhà Chồng – Phần 2/4: Cuộc gọi lúc nửa đêm"
        elif num == 3:
            desc = desc.replace("Xem tiếp Phần 4 vào tối mai.", "Xem tiếp Phần 4 (Tập cuối) vào tối mai (15/12 – 20:30).")
            title = "Người Đàn Bà Gánh Cả Nhà Chồng – Phần 3/4: Cô ơi, cô trả bố cho cháu"
        else:
            title = "Người Đàn Bà Gánh Cả Nhà Chồng – Phần 4/4 (Tập cuối): Mâm cơm có chồng"
        fb_videos.append({"part": num, "filename": fname, "title": title, "description": desc})
    return shorts, fb_videos


def parse_lsc_social(path: Path) -> tuple[list[dict], list[dict]]:
    text = path.read_text(encoding="utf-8")
    part_a, part_b = text.split("B. FACEBOOK —")
    shorts = []
    for m in re.finditer(
        r"S(\d{2}) · (LSC_S\d{2}_[^\s]+\.mp4)\nTiêu đề: (.*?)\nCaption: (.*?)(?=\n\n|\Z)",
        part_a,
        re.DOTALL,
    ):
        num = int(m.group(1))
        fname = m.group(2).strip()
        raw_title = m.group(3).strip()
        cap = m.group(4).strip()
        yt_title = trim_yt_title(f"{raw_title} | Lời Sau Cùng P{num}")
        yt_desc = (
            f"{cap}\n\n"
            f"🎬 Xem trọn phim \"Lời Sau Cùng\" (27 phút): [dán link]\n"
            f"Phim hư cấu. Hình ảnh và giọng nói trong phim được tạo bằng AI.\n\n"
            f"#Shorts #LoiSauCung #phimngan #phimviet #chutin #HiddenCinema"
        )
        tt_cap = f"{raw_title}\n{cap}\n#phimviet #baihoccuocsong #phimcamdong #HiddenCinema"
        shorts.append(
            {
                "num": num,
                "filename": fname,
                "yt_title": yt_title,
                "yt_description": yt_desc,
                "tiktok_caption": tt_cap,
                "pinned_comment": 'Xem trọn phim "Lời Sau Cùng" (27 phút) trên kênh.',
            }
        )

    fb_videos = []
    fb_next_hints = {
        1: "👉 Xem tiếp Phần 2 vào tối nay (16/12 – 20:30)!",
        2: "👉 Xem tiếp Phần 3 vào trưa mai (17/12 – 12:30)!",
        3: "👉 Xem tiếp Phần 4 vào tối nay (17/12 – 20:30)!",
        4: "👉 Xem tiếp Phần 5 (Tập cuối) vào tối mai (18/12 – 20:30)!",
        5: "🎬 Tập cuối. Cảm ơn cả nhà đã theo dõi trọn bộ Lời Sau Cùng!",
    }
    for m in re.finditer(
        r"Phần (\d)/5 · (.*?) — (LSC_FB_Phan-\d_[^\s]+\.mp4)[^\n]*\n(.*?)(?=\n\nPhần |\n\nGhi chú:|\Z)",
        part_b,
        re.DOTALL,
    ):
        num = int(m.group(1))
        subtitle = m.group(2).strip()
        fname = m.group(3).strip()
        lines = m.group(4).strip().splitlines()
        body = "\n".join(lines[:-1]).strip() if lines[-1].startswith("#") else m.group(4).strip()
        tags = lines[-1].strip() if lines[-1].startswith("#") else "#LoiSauCung #phimngan #phimviet"
        desc = f"{body}\n\n{fb_next_hints[num]}\nPhim hư cấu. Hình ảnh và giọng nói trong phim được tạo bằng AI.\n\n{tags}"
        title = f"Lời Sau Cùng – Phần {num}/5: {subtitle}"
        fb_videos.append({"part": num, "filename": fname, "title": title, "description": desc})
    return shorts, fb_videos


items = []

# ==============================================================================
# FILM 1: tong-tai-vi-gai-mat-trang (10/12 – 12/12)
# ==============================================================================
f1_dir = BASE / "tong-tai-vi-gai-mat-trang"
f1_yt = parse_yt_caption_txt(f1_dir / "thumbnail/final/CAPTION-YOUTUBE-2026-11-29.txt")
f1_chapters = (f1_dir / "output_videos/tong-tai-vi-gai-mat-trang_FULL_DIEN_ANH_CHUONG.txt").read_text(encoding="utf-8").strip()

items.append(
    {
        "id": "F1_YT_FULL",
        "film": "tong-tai-vi-gai-mat-trang",
        "film_title": "Tổng Tài Vì Gái Mất Trắng",
        "platform": "youtube_full",
        "scheduled_at": "2026-12-10 20:00",
        "timezone": "Asia/Ho_Chi_Minh",
        "video_path": str(f1_dir / "output_videos/tong-tai-vi-gai-mat-trang_FULL_DIEN_ANH.mp4"),
        "thumbnail_path": str(f1_dir / "thumbnail/final/het-tien-het-duyen-youtube.jpg"),
        "subtitle_path": str(f1_dir / "output_videos/tong-tai-vi-gai-mat-trang_FULL_DIEN_ANH.srt"),
        "title": f1_yt["title"],
        "description": f1_yt["description"] + "\n\nCác phân đoạn:\n" + f1_chapters,
        "tags": f1_yt["tags"],
        "pinned_comment": f1_yt["pinned_comment"],
        "ai_content_label": True,
        "status": "pending",
        "published_url": "",
    }
)

f1_short_dirs = sorted([d for d in (f1_dir / "shorts").iterdir() if d.is_dir() and d.name.startswith("phan-")])
f1_short_times = [
    "2026-12-10 11:30",
    "2026-12-10 17:30",
    "2026-12-10 21:00",
    "2026-12-11 11:30",
    "2026-12-11 17:30",
    "2026-12-11 20:30",
    "2026-12-12 11:30",
    "2026-12-12 20:00",
]
for idx, (sdir, dt) in enumerate(zip(f1_short_dirs, f1_short_times), 1):
    meta = parse_tong_tai_short_md(sdir / "caption.md")
    vid = sdir / f"{sdir.name}.mp4"
    cov = sdir / "cover.jpg"
    srt = sdir / "phu-de.srt"
    items.append(
        {
            "id": f"F1_YT_S{idx:02d}",
            "film": "tong-tai-vi-gai-mat-trang",
            "film_title": "Tổng Tài Vì Gái Mất Trắng",
            "platform": "youtube_short",
            "related_full_id": "F1_YT_FULL",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": str(cov),
            "subtitle_path": str(srt),
            "title": meta["yt_title"],
            "description": meta["yt_description"],
            "pinned_comment": meta["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )
    items.append(
        {
            "id": f"F1_TT_S{idx:02d}",
            "film": "tong-tai-vi-gai-mat-trang",
            "film_title": "Tổng Tài Vì Gái Mất Trắng",
            "platform": "tiktok",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": str(cov),
            "caption": meta["tiktok_caption"],
            "pinned_comment": meta["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

f1_fb = parse_tong_tai_fb(f1_dir / "facebook/CAPTION_FACEBOOK.md")
f1_fb_times = ["2026-12-10 20:30", "2026-12-11 20:30", "2026-12-12 20:30"]
for fb, dt in zip(f1_fb, f1_fb_times):
    p = fb["part"]
    items.append(
        {
            "id": f"F1_FB_P{p}",
            "film": "tong-tai-vi-gai-mat-trang",
            "film_title": "Tổng Tài Vì Gái Mất Trắng",
            "platform": "facebook_video",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(f1_dir / f"facebook/tong-tai-vi-gai-mat-trang_PHAN-{p}.mp4"),
            "thumbnail_path": str(f1_dir / f"facebook/tong-tai-vi-gai-mat-trang_PHAN-{p}_bia.jpg"),
            "title": fb["title"],
            "description": fb["description"],
            "pinned_comment": fb["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

# ==============================================================================
# FILM 2: nguoi-dan-ba-ganh-ca-nha-chong (13/12 – 15/12)
# ==============================================================================
f2_dir = BASE / "nguoi-dan-ba-ganh-ca-nha-chong"
f2_yt = parse_yt_caption_txt(f2_dir / "thumbnail/final/CAPTION-YOUTUBE-2026-11-29.txt")
items.append(
    {
        "id": "F2_YT_FULL",
        "film": "nguoi-dan-ba-ganh-ca-nha-chong",
        "film_title": "Người Đàn Bà Gánh Cả Nhà Chồng",
        "platform": "youtube_full",
        "scheduled_at": "2026-12-13 20:00",
        "timezone": "Asia/Ho_Chi_Minh",
        "video_path": str(f2_dir / "film/export/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p.mp4"),
        "thumbnail_path": str(f2_dir / "thumbnail/final/nhan-cuoi-tren-tay-ai-youtube.jpg"),
        "subtitle_path": str(f2_dir / "film/export/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_phu-de-tieng-Viet.srt"),
        "title": f2_yt["title"],
        "description": f2_yt["description"],
        "tags": f2_yt["tags"],
        "pinned_comment": f2_yt["pinned_comment"],
        "ai_content_label": True,
        "status": "pending",
        "published_url": "",
    }
)

f2_shorts, f2_fb = parse_ndb_social(f2_dir / "film/export/mang-xa-hoi/CAPTION_DANG-BAI.txt")
f2_short_times = [
    "2026-12-13 11:30",
    "2026-12-13 17:30",
    "2026-12-13 21:00",
    "2026-12-14 11:30",
    "2026-12-14 17:30",
    "2026-12-14 20:30",
    "2026-12-15 11:30",
    "2026-12-15 17:30",
    "2026-12-15 20:30",
]
for s, dt in zip(f2_shorts, f2_short_times):
    vid = f2_dir / "film/export/mang-xa-hoi/tiktok-youtube-shorts_9x16" / s["filename"]
    items.append(
        {
            "id": f"F2_YT_S{s['num']:02d}",
            "film": "nguoi-dan-ba-ganh-ca-nha-chong",
            "film_title": "Người Đàn Bà Gánh Cả Nhà Chồng",
            "platform": "youtube_short",
            "related_full_id": "F2_YT_FULL",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": "",
            "title": s["yt_title"],
            "description": s["yt_description"],
            "pinned_comment": s["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )
    items.append(
        {
            "id": f"F2_TT_S{s['num']:02d}",
            "film": "nguoi-dan-ba-ganh-ca-nha-chong",
            "film_title": "Người Đàn Bà Gánh Cả Nhà Chồng",
            "platform": "tiktok",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": "",
            "caption": s["tiktok_caption"],
            "pinned_comment": s["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

f2_fb_times = ["2026-12-13 20:30", "2026-12-14 12:30", "2026-12-14 20:30", "2026-12-15 20:30"]
for fb, dt in zip(f2_fb, f2_fb_times):
    items.append(
        {
            "id": f"F2_FB_P{fb['part']}",
            "film": "nguoi-dan-ba-ganh-ca-nha-chong",
            "film_title": "Người Đàn Bà Gánh Cả Nhà Chồng",
            "platform": "facebook_video",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(f2_dir / "film/export/mang-xa-hoi/facebook_16x9" / fb["filename"]),
            "thumbnail_path": str(f2_dir / "thumbnail/final/nhan-cuoi-tren-tay-ai-youtube.jpg") if fb["part"] == 1 else "",
            "title": fb["title"],
            "description": fb["description"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

# ==============================================================================
# FILM 3: loi-sau-cung (16/12 – 18/12)
# ==============================================================================
f3_dir = BASE / "loi-sau-cung"
f3_yt = parse_yt_caption_txt(f3_dir / "thumbnail/final/CAPTION-YOUTUBE-2026-11-29.txt")
items.append(
    {
        "id": "F3_YT_FULL",
        "film": "loi-sau-cung",
        "film_title": "Lời Sau Cùng",
        "platform": "youtube_full",
        "scheduled_at": "2026-12-16 20:00",
        "timezone": "Asia/Ho_Chi_Minh",
        "video_path": str(f3_dir / "film/LOI-SAU-CUNG_ban-dung-v4_1080p.mp4"),
        "thumbnail_path": str(f3_dir / "thumbnail/final/me-tra-sao-het-youtube.jpg"),
        "subtitle_path": str(f3_dir / "film/LOI-SAU-CUNG_ban-dung-v4_1080p.srt"),
        "title": f3_yt["title"],
        "description": f3_yt["description"],
        "tags": f3_yt["tags"],
        "pinned_comment": f3_yt["pinned_comment"],
        "ai_content_label": True,
        "status": "pending",
        "published_url": "",
    }
)

f3_shorts, f3_fb = parse_lsc_social(f3_dir / "film/highlights/CAPTIONS.txt")
f3_short_times = [
    "2026-12-16 08:30",
    "2026-12-16 12:00",
    "2026-12-16 17:30",
    "2026-12-16 21:00",
    "2026-12-17 08:30",
    "2026-12-17 12:00",
    "2026-12-17 17:30",
    "2026-12-17 20:30",
    "2026-12-18 11:30",
    "2026-12-18 17:30",
    "2026-12-18 20:30",
]
for s, dt in zip(f3_shorts, f3_short_times):
    vid = f3_dir / "film/highlights/SHORTS_doc_9x16" / s["filename"]
    items.append(
        {
            "id": f"F3_YT_S{s['num']:02d}",
            "film": "loi-sau-cung",
            "film_title": "Lời Sau Cùng",
            "platform": "youtube_short",
            "related_full_id": "F3_YT_FULL",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": "",
            "title": s["yt_title"],
            "description": s["yt_description"],
            "pinned_comment": s["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )
    items.append(
        {
            "id": f"F3_TT_S{s['num']:02d}",
            "film": "loi-sau-cung",
            "film_title": "Lời Sau Cùng",
            "platform": "tiktok",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(vid),
            "thumbnail_path": "",
            "caption": s["tiktok_caption"],
            "pinned_comment": s["pinned_comment"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

f3_fb_times = [
    "2026-12-16 12:30",
    "2026-12-16 20:30",
    "2026-12-17 12:30",
    "2026-12-17 20:30",
    "2026-12-18 20:30",
]
for fb, dt in zip(f3_fb, f3_fb_times):
    items.append(
        {
            "id": f"F3_FB_P{fb['part']}",
            "film": "loi-sau-cung",
            "film_title": "Lời Sau Cùng",
            "platform": "facebook_video",
            "scheduled_at": dt,
            "timezone": "Asia/Ho_Chi_Minh",
            "video_path": str(f3_dir / "film/highlights/FB_5phut_16x9" / fb["filename"]),
            "thumbnail_path": str(f3_dir / "thumbnail/final/me-tra-sao-het-youtube.jpg") if fb["part"] == 1 else "",
            "title": fb["title"],
            "description": fb["description"],
            "ai_content_label": True,
            "status": "pending",
            "published_url": "",
        }
    )

# Validate all files exist & titles <= 100 chars for YouTube
errors = []
for it in items:
    if not os.path.isfile(it["video_path"]):
        errors.append(f"Missing video for {it['id']}: {it['video_path']}")
    if it.get("thumbnail_path") and not os.path.isfile(it["thumbnail_path"]):
        errors.append(f"Missing thumb for {it['id']}: {it['thumbnail_path']}")
    if it.get("subtitle_path") and not os.path.isfile(it["subtitle_path"]):
        errors.append(f"Missing srt for {it['id']}: {it['subtitle_path']}")
    if it["platform"].startswith("youtube"):
        if not it.get("title"):
            errors.append(f"Empty title for {it['id']}")
        elif len(it["title"]) > 100:
            errors.append(f"Title > 100 chars ({len(it['title'])}) for {it['id']}: {it['title']}")
    if it["platform"] == "tiktok" and not it.get("caption"):
        errors.append(f"Empty tiktok caption for {it['id']}")
    if it["platform"] == "facebook_video" and (not it.get("title") or not it.get("description")):
        errors.append(f"Empty fb title/desc for {it['id']}")

if errors:
    print("VALIDATION ERRORS:")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)

# Counts summary
from collections import Counter

counts = Counter(it["platform"] for it in items)
print("TOTAL ITEMS:", len(items), dict(counts))

plan_json = OUT_DIR / "publish_plan.json"
plan_json.write_text(json.dumps({"timezone": "Asia/Ho_Chi_Minh", "items": items}, ensure_ascii=False, indent=2), encoding="utf-8")

# Write human-readable Markdown schedule
md_lines = [
    "# Kế hoạch đăng tự động 3 bộ phim (`10/12 – 18/12/2026`)",
    "",
    f"- **Tổng cộng:** `{len(items)}` lượt đăng (`{counts['youtube_full']}` YouTube Full, `{counts['youtube_short']}` YouTube Shorts, `{counts['facebook_video']}` Facebook Video, `{counts['tiktok']}` TikTok)",
    "- **Múi giờ:** `Asia/Ho_Chi_Minh (GMT+7)`",
    "- **Nhãn AI:** Bật trên tất cả 3 nền tảng.",
    "",
    "| ID | Nền tảng | Lịch đăng | Phim | Tiêu đề / Tệp | Trạng thái |",
    "| :--- | :--- | :--- | :--- | :--- | :--- |",
]
for it in sorted(items, key=lambda x: (x["scheduled_at"], x["platform"], x["id"])):
    label = it.get("title") or Path(it["video_path"]).name
    if len(label) > 65:
        label = label[:62] + "..."
    md_lines.append(f"| `{it['id']}` | {it['platform']} | `{it['scheduled_at']}` | {it['film_title']} | {label} | `{it['status']}` |")

plan_md = OUT_DIR / "LICH_DANG_10-18_THANG_12.md"
plan_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
print("WROTE:", plan_json, "and", plan_md)

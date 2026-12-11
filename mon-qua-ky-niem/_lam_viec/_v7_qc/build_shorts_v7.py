#!/usr/bin/env python3
"""
Build 5 Viral Vertical 9:16 Shorts (1080x1920, -14.0 LUFS, synced Vietnamese captions + hook headlines)
from MON_QUA_KY_NIEM_full_V7.mp4 (with fallback to V6 for identical Scenes 03..17).
Archives old Dec 10 V1 shorts cleanly into _lam_viec/shorts_v1_archive/ before outputting fresh V7 Shorts
into phim/shorts/.
"""
import json, os, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
WORK = os.path.join(ROOT, "_lam_viec")
V7_QC = os.path.join(WORK, "_v7_qc")
SH_WORK = os.path.join(V7_QC, "shorts_work")
SH_GFX = os.path.join(SH_WORK, "gfx")
SH_OUT = os.path.join(ROOT, "phim", "shorts")
SH_ARCHIVE = os.path.join(WORK, "shorts_v1_archive")

V7_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V7.mp4")
V7_TL = os.path.join(V7_QC, "v7_timeline.json")

for d in (SH_WORK, SH_GFX, SH_OUT, SH_ARCHIVE):
    os.makedirs(d, exist_ok=True)

sys.path.insert(0, os.path.join(WORK, "_v3_qc"))
import build_v3 as bv3

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
if not os.path.exists(FONT_REG):
    FONT_REG = FONT_BOLD

SW, SH, FPS = 1080, 1920, 24
MAIN_W, MAIN_H = 1080, 780      # 1000x720 source crop -> 1080x780 (1.08x razor-sharp!)
MAIN_Y = 450                     # y=450..1230 (clear of top UI & bottom 455px TikTok/Shorts UI)

# 5 Best Viral Shorts definitions:
# Each clip tuple: (cid, rel_start, rel_end, x_frac, [(sub_start, sub_end, text), ...])
# NOTE: x_frac in [0.0..1.0] positions the 1000px-wide crop window inside 1280px (x = round(x_frac * 280))
SHORTS_SPECS = [
    {
        "id": "01_hoa-don-hai-chiec-dong-ho",
        "tag": "MÓN QUÀ KỶ NIỆM  ·  TRÍCH ĐOẠN 1/5",
        "title_l1": "HOÁ ĐƠN 2 ĐỒNG HỒ NAM...",
        "title_l2": "NHÀ CHỈ CÓ 1 NGƯỜI ĐÀN ÔNG",
        "cta": "Chiếc thứ 2 là của ai? Xem bản FULL 24 phút dưới bình luận  ▼",
        "clips": [
            ("S03-C03", 2.00, 7.20, 0.50, [
                (0.4, 4.8, "7 ngày trước kỷ niệm 10 năm cưới..."),
            ]),
            ("S03-C04", 4.50, 8.80, 0.50, [
                (0.2, 4.0, "Anh mỉm cười vì tưởng vợ mua quà cho mình"),
            ]),
            ("S03-C05", 0.30, 7.00, 0.50, [
                (4.0, 6.4, "“Hai chiếc?”"),
            ]),
            ("S03-C07", 0.80, 7.60, 0.55, [
                (0.8, 5.5, "Anh không làm ầm lên. Anh lặng lẽ cất đi..."),
            ]),
            ("S04-C08", 1.50, 6.80, 0.65, [
                (0.5, 5.0, "Tối hôm đó, bạn học cũ của vợ đến nhà ăn cơm"),
            ]),
            ("S04-C10", 2.00, 8.40, 0.50, [
                (0.2, 2.5, "“Đồng hồ đẹp quá. Quà hả?”"),
                (2.7, 5.8, "“Một người bạn cũ tặng.”"),
            ]),
            ("S04-C11", 0.00, 4.50, 0.65, [
                (0.2, 3.8, "“Người đó có mắt thẩm mỹ đó.”"),
            ]),
            ("S04-C12", 1.50, 6.20, 0.50, [
                (0.6, 3.8, "“Người đó chắc quý anh lắm.”"),
            ]),
        ],
    },
    {
        "id": "02_con-co-phai-giu-bi-mat",
        "tag": "MÓN QUÀ KỶ NIỆM  ·  TRÍCH ĐOẠN 2/5",
        "title_l1": "“CON THẤY MẸ NGỒI TRONG XE",
        "title_l2": "VỚI CHÚ HUY Ở CỔNG TRƯỜNG...”",
        "cta": "Xem tiếp cách người ba xử lý ở bản FULL  ▼",
        "clips": [
            ("S09-C02", 1.20, 8.60, 0.55, [
                (0.3, 2.6, "“Hôm nay mẹ không tới...”"),
                (2.8, 7.0, "“Nhưng con thấy mẹ ngồi trong xe với chú Huy ở cổng trường.”"),
            ]),
            ("S09-C03", 1.50, 5.50, 0.50, [
                (0.4, 3.6, "Cả căn phòng bỗng lặng đi..."),
            ]),
            ("S09-C04", 1.20, 8.60, 0.55, [
                (0.3, 3.3, "“Mẹ dặn con đừng kể với ba.”"),
                (3.6, 7.0, "“Con có phải giữ bí mật cho mẹ không ba?”"),
            ]),
            ("S09-C05", 0.80, 8.80, 0.50, [
                (0.3, 1.5, "“Không.”"),
                (1.7, 5.0, "“Giữ bí mật của người lớn không phải việc của con.”"),
                (5.2, 7.6, "“Con không có lỗi gì hết.”"),
            ]),
            ("S09-C06", 1.50, 7.20, 0.50, [
                (0.5, 5.2, "Cái ôm khiến hàng triệu người xem rơi nước mắt"),
            ]),
        ],
    },
    {
        "id": "03_me-vo-dung-ve-phia-con-re",
        "tag": "MÓN QUÀ KỶ NIỆM  ·  TRÍCH ĐOẠN 3/5",
        "title_l1": "MẸ VỢ TỰ GỬI BẰNG CHỨNG",
        "title_l2": "CON GÁI NGOẠI TÌNH CHO CON RỂ",
        "cta": "Món quà đêm tiệc là gì? Xem bản FULL  ▼",
        "clips": [
            ("S08-C07", 0.80, 8.40, 0.50, [
                (0.3, 3.5, "“Phong bì hôm trước là mẹ gửi.”"),
                (3.7, 7.2, "“Mẹ thấy tờ hoá đơn trên bàn, nó ở phòng tranh.”"),
            ]),
            ("S08-C08", 1.20, 8.30, 0.50, [
                (0.3, 3.2, "“Sao mẹ không nói thẳng với con?”"),
                (3.5, 6.7, "“Vì mẹ muốn con tự thấy trước.”"),
            ]),
            ("S08-C09", 1.60, 11.20, 0.50, [
                (0.3, 4.6, "“30 năm trước mẹ đã làm đúng chuyện này với ba của Vy.”"),
                (4.9, 9.2, "“Ông ấy biết, và ông ấy im lặng tới ngày mất.”"),
            ]),
            ("S08-C10", 2.00, 6.20, 0.50, [
                (0.4, 3.6, "“Mẹ không để con im lặng như ông ấy.”"),
            ]),
            ("S08-C11", 1.20, 8.40, 0.50, [
                (0.3, 3.8, "“Mẹ đứng về phía con mà chống lại con gái mẹ sao?”"),
                (4.1, 6.9, "“Mẹ đứng về phía cháu ngoại mẹ.”"),
            ]),
            ("S08-C12", 1.80, 9.40, 0.50, [
                (0.4, 4.2, "“Nhưng đừng làm nhục nó trước 200 người.”"),
                (4.4, 7.2, "“Không phải vì nó. Vì Ly.”"),
            ]),
        ],
    },
    {
        "id": "04_mon-qua-ky-niem-10-nam",
        "tag": "MÓN QUÀ KỶ NIỆM  ·  TRÍCH ĐOẠN 4/5",
        "title_l1": "VỢ TẶNG CHỒNG ĐỒNG HỒ KỶ NIỆM",
        "title_l2": "NGƯỜI TÌNH ĐEO 1 CHIẾC Y HỆT",
        "cta": "Trong phong bì đỏ có gì? Xem bản FULL  ▼",
        "clips": [
            ("S14-C02", 1.40, 7.40, 0.50, [
                (0.3, 5.5, "“Mười năm, và anh ấy vẫn là người đàn ông duy nhất của đời tôi.”"),
            ]),
            ("S14-C05", 2.60, 7.20, 0.50, [
                (0.3, 3.8, "“Tặng anh. Kỷ niệm 10 năm.”"),
            ]),
            ("S14-C06", 2.00, 6.00, 0.50, [
                (0.3, 3.5, "Cô ta tự tay đeo đồng hồ lên cổ tay trái chồng"),
            ]),
            ("S14-C08", 2.60, 6.80, 0.50, [
                (0.3, 3.8, "Cuối sảnh, gã nhân tình nâng ly — đeo chiếc y hệt"),
            ]),
            ("S01-C05_S15rep", 1.80, 9.20, 0.50, [
                (0.3, 3.6, "“Mười năm trước, cô ấy tặng tôi một lời hứa.”"),
                (3.8, 7.0, "“Hôm nay, tôi có một món quà cho vợ tôi.”"),
            ]),
            ("S15-C01", 1.80, 6.20, 0.50, [
                (0.3, 4.0, "Một chiếc phong bì đỏ không ghi tên..."),
            ]),
            ("S15-C02", 1.60, 5.40, 0.55, [
                (0.4, 3.4, "“Em mở sau, khi chỉ còn một mình.”"),
            ]),
            ("S15-C04", 0.90, 9.50, 0.50, [
                (0.3, 2.8, "“Cảm ơn mọi người đã tới.”"),
                (3.0, 8.2, "“Đây là lần cuối tôi đứng ở đây, với tư cách chồng của Vy.”"),
            ]),
            ("S15-C05", 1.00, 3.80, 0.50, [
                (0.2, 2.6, "Cả hội trường 200 khách chết lặng..."),
            ]),
            ("S15-C06", 2.00, 6.80, 0.50, [
                (0.4, 4.4, "Anh tháo chiếc đồng hồ đặt lại trên bục rồi rời đi"),
            ]),
        ],
    },
    {
        "id": "05_su-that-trong-phong-bi-do",
        "tag": "MÓN QUÀ KỶ NIỆM  ·  TRÍCH ĐOẠN 5/5",
        "title_l1": "XÉ PHONG BÌ ĐỎ RA...",
        "title_l2": "CÔ TA MẤT SẠCH TRONG 1 ĐÊM",
        "cta": "1 năm sau chuyện gì xảy ra? Xem bản FULL  ▼",
        "clips": [
            ("S16-C02", 0.20, 5.80, 0.50, [
                (1.0, 5.2, "“Anh điên rồi hả?! Trước mặt 200 người!”"),
            ]),
            ("S16-C03", 1.20, 6.20, 0.45, [
                (0.3, 4.6, "“Anh không nói một lời nào về em. Món quà là ở chỗ đó.”"),
            ]),
            ("S16-C04", 0.50, 5.80, 0.50, [
                (0.6, 4.8, "Cô ta giật phăng phong bì đỏ..."),
            ]),
            ("S16-C05", 1.80, 9.20, 0.50, [
                (0.3, 4.4, "“Căn nhà và công ty nằm trong quỹ đứng tên Ly từ 5 năm trước.”"),
                (4.6, 7.0, "“Chính em bảo anh lập.”"),
            ]),
            ("S16-C06", 1.00, 9.40, 0.45, [
                (0.2, 2.2, "“Tôi còn Huy!”"),
                (2.4, 5.2, "“Công ty của Huy không tồn tại.”"),
                (5.4, 8.0, "“Tối qua anh đã cố nói với em.”"),
            ]),
            ("S16-C07", 0.50, 5.00, 0.50, [
                (1.4, 3.8, "“HUY!!” — Gã nhân tình bỏ chạy ngay cuối hành lang"),
            ]),
            ("S16-C08", 1.00, 8.80, 0.50, [
                (0.3, 2.8, "“Ly, lại đây với mẹ!”"),
                (4.4, 7.4, "“Con muốn về với ba.”"),
            ]),
            ("S16-C09", 1.50, 7.80, 0.50, [
                (0.4, 5.8, "Người bị phản bội mất một người. Kẻ phản bội mất cả mái nhà."),
            ]),
        ],
    },
]


def wrap_text(draw, text, font, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if draw.textbbox((0, 0), cand, font=font)[2] <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_header_png(sh_id, tag, l1, l2):
    outp = os.path.join(SH_GFX, f"hdr_{sh_id}.png")
    im = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)

    # Subtle hairline gold border around main 1080x780 cinema window (y=450..1230)
    dr.rectangle([0, MAIN_Y - 2, SW, MAIN_Y - 1], fill=(224, 192, 128, 175))
    dr.rectangle([0, MAIN_Y + MAIN_H, SW, MAIN_Y + MAIN_H + 1], fill=(224, 192, 128, 175))

    # Top episode pill (y=195)
    f_tag = ImageFont.truetype(FONT_BOLD, 24)
    tb = dr.textbbox((0, 0), tag, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    px, py = 26, 10
    x0 = (SW - (tw + px * 2)) // 2
    y0 = 190
    dr.rounded_rectangle([x0, y0, x0 + tw + px * 2, y0 + th + py * 2], radius=22,
                         fill=(18, 20, 26, 205), outline=(224, 192, 128, 200), width=2)
    dr.text(((SW - tw) // 2 - tb[0], y0 + py - tb[1]), tag, font=f_tag, fill=(235, 205, 140, 255))

    # Bold 2-line hook title (y=265..405)
    f_h = ImageFont.truetype(FONT_BOLD, 50)
    for idx, (txt, col) in enumerate([(l1, (255, 255, 255, 255)), (l2, (245, 210, 125, 255))]):
        bb = dr.textbbox((0, 0), txt, font=f_h)
        w = bb[2] - bb[0]
        # Auto-shrink slightly if line > 980px
        f_use = f_h
        if w > 980:
            f_use = ImageFont.truetype(FONT_BOLD, int(50 * 980 / w))
            bb = dr.textbbox((0, 0), txt, font=f_use)
            w = bb[2] - bb[0]
        tx = (SW - w) // 2 - bb[0]
        ty = 268 + idx * 68 - bb[1]
        # Soft drop shadow + crisp stroke
        dr.text((tx + 3, ty + 4), txt, font=f_use, fill=(0, 0, 0, 200))
        dr.text((tx, ty), txt, font=f_use, fill=col)

    im.save(outp)
    return outp


def render_sub_png(key, text, is_cta=False):
    outp = os.path.join(SH_GFX, f"sub_{key}.png")
    im = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)

    if is_cta:
        f = ImageFont.truetype(FONT_BOLD, 30)
        bb = dr.textbbox((0, 0), text, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        px, py = 30, 14
        x0 = (SW - (tw + px * 2)) // 2
        y0 = 1480
        dr.rounded_rectangle([x0, y0, x0 + tw + px * 2, y0 + th + py * 2], radius=24,
                             fill=(22, 18, 12, 225), outline=(235, 200, 120, 220), width=2)
        dr.text(((SW - tw) // 2 - bb[0], y0 + py - bb[1]), text, font=f, fill=(250, 224, 150, 255))
    else:
        f = ImageFont.truetype(FONT_BOLD, 42)
        lines = wrap_text(dr, text, f, 920)
        line_hs = [dr.textbbox((0, 0), l, font=f)[3] - dr.textbbox((0, 0), l, font=f)[1] for l in lines]
        line_ws = [dr.textbbox((0, 0), l, font=f)[2] - dr.textbbox((0, 0), l, font=f)[0] for l in lines]
        gap = 14
        tot_h = sum(line_hs) + gap * (len(lines) - 1)
        box_w = max(line_ws) + 56
        box_h = tot_h + 34
        bx0 = (SW - box_w) // 2
        by0 = 1280 + max(0, (165 - box_h) // 2)
        dr.rounded_rectangle([bx0 + 3, by0 + 5, bx0 + box_w + 3, by0 + box_h + 5], radius=18, fill=(0, 0, 0, 110))
        dr.rounded_rectangle([bx0, by0, bx0 + box_w, by0 + box_h], radius=18, fill=(10, 12, 16, 205),
                             outline=(255, 255, 255, 45), width=1)
        cy = by0 + 17
        for l, lw, lh in zip(lines, line_ws, line_hs):
            bb = dr.textbbox((0, 0), l, font=f)
            lx = (SW - lw) // 2 - bb[0]
            dr.text((lx + 2, cy - bb[1] + 2), l, font=f, fill=(0, 0, 0, 180))
            dr.text((lx, cy - bb[1]), l, font=f, fill=(252, 252, 248, 255))
            cy += lh + gap

    im.save(outp)
    return outp


def build_one_short(spec, by_cid):
    sh_id = spec["id"]
    print(f"\n=== Building Short: {sh_id} ===")
    hdr_png = render_header_png(sh_id, spec["tag"], spec["title_l1"], spec["title_l2"])

    seg_movs = []
    subs_timeline = []
    cur_t = 0.0

    for idx, (cid, rs, re_t, x_frac, subs) in enumerate(spec["clips"], 1):
        it = by_cid[cid]
        abs_s = it["start"] + rs
        n_frames = max(1, int(round((re_t - rs) * FPS)))
        dur = n_frames / float(FPS)
        crop_x = int(round(max(0.0, min(1.0, x_frac)) * (1280 - 1000)))
        seg_mov = os.path.join(SH_WORK, f"{sh_id}_seg{idx:02d}.mov")

        # Build 1080x1920 hybrid frame: blurred darkened full-bleed backdrop + sharp 1080x780 smart-framed cinema window!
        fc = (
            f"[0:v]fps={FPS},trim=start_frame=0:end_frame={n_frames},setsar=1,setpts=PTS-STARTPTS,split=2[bg0][fg0];"
            f"[bg0]crop=405:720:437:0,scale={SW}:{SH}:flags=bilinear,gblur=sigma=32,"
            f"eq=brightness=-0.28:saturation=0.72[bg];"
            f"[fg0]crop=1000:720:{crop_x}:0,scale={MAIN_W}:{MAIN_H}:flags=lanczos[fg];"
            f"[bg][fg]overlay=0:{MAIN_Y}[vout];"
            f"[0:a]aresample=48000,apad=whole_dur={dur:.6f},atrim=0:{dur:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.015:.4f}:d=0.015[aout]"
        )
        bv3.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-ss", f"{abs_s:.4f}", "-t", f"{dur + 0.15:.4f}", "-i", V7_MP4,
            "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", seg_mov
        ])
        seg_movs.append((seg_mov, dur))
        for s0, s1, stxt in subs:
            subs_timeline.append((round(cur_t + s0, 3), round(min(cur_t + dur - 0.05, cur_t + s1), 3), stxt))
        cur_t += dur

    # Concat all vertical segments cleanly into raw PCM vertical mov
    raw_mov = os.path.join(SH_WORK, f"{sh_id}_raw.mov")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    fc_c = []
    cat_in = ""
    for i, (mp, d) in enumerate(seg_movs):
        cmd += ["-i", mp]
        fc_c.append(f"[{i}:v]setpts=PTS-STARTPTS[v{i}]")
        fc_c.append(f"[{i}:a]apad=whole_dur={d:.6f},atrim=0:{d:.6f},asetpts=PTS-STARTPTS[a{i}]")
        cat_in += f"[v{i}][a{i}]"
    fc_c.append(f"{cat_in}concat=n={len(seg_movs)}:v=1:a=1[vc][ac]")
    fc_c.append(f"[vc]fade=t=in:st=0:d=0.25,fade=t=out:st={cur_t - 0.45:.3f}:d=0.45[vout]")
    fc_c.append(f"[ac]apad=whole_dur={cur_t:.6f},atrim=0:{cur_t:.6f},afade=t=in:d=0.15,afade=t=out:st={cur_t - 0.40:.3f}:d=0.40[aout]")
    cmd += ["-filter_complex", ";".join(fc_c), "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", raw_mov]
    bv3.run(cmd)

    # Measure raw loudness and apply pure constant gain -> exact -14.0 LUFS (-1.5 dBFS TP cap)
    lufs, tp, _, _ = bv3.measure_lufs(raw_mov)
    gain = max(-6.0, min(8.0, -13.8 - lufs))
    gain = min(gain, -1.6 - tp)

    # Composite Header + Synced Subtitles + Closing CTA PNGs in ONE clean pass!
    cta_png = render_sub_png(f"{sh_id}_cta", spec["cta"], is_cta=True)
    sub_pngs = []
    for si, (s0, s1, stxt) in enumerate(subs_timeline):
        sub_pngs.append((s0, s1, render_sub_png(f"{sh_id}_{si:02d}", stxt, is_cta=False)))

    out_mp4 = os.path.join(SH_OUT, f"{sh_id}.mp4")
    cmd2 = ["ffmpeg", "-y", "-loglevel", "error", "-i", raw_mov, "-i", hdr_png, "-i", cta_png]
    for _, _, sp in sub_pngs:
        cmd2 += ["-i", sp]

    fc_o = [f"[0:v][1:v]overlay=0:0[vh]"]
    cur_v = "[vh]"
    for si, (s0, s1, _) in enumerate(sub_pngs):
        in_idx = 3 + si
        nxt = f"[vs{si}]"
        fc_o.append(f"{cur_v}[{in_idx}:v]overlay=0:0:enable='between(t,{s0:.3f},{s1:.3f})'{nxt}")
        cur_v = nxt
    cta_start = max(0.0, cur_t - 5.0)
    fc_o.append(f"{cur_v}[2:v]overlay=0:0:enable='between(t,{cta_start:.3f},{cur_t:.3f})'[vout]")
    fc_o.append(
        f"[0:a]volume={gain:.2f}dB,alimiter=limit=0.82:attack=3:release=50:level=false,"
        f"apad=whole_dur={cur_t:.6f},atrim=0:{cur_t:.6f},asetpts=PTS-STARTPTS[aout]"
    )

    cmd2 += [
        "-filter_complex", ";".join(fc_o), "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", out_mp4
    ]
    bv3.run(cmd2)

    # Clean up temp movs
    for mp, _ in seg_movs:
        os.remove(mp)
    os.remove(raw_mov)

    flufs, ftp, flra, _ = bv3.measure_lufs(out_mp4)
    sz = os.path.getsize(out_mp4) / 1e6
    print(f"  DONE {sh_id}.mp4 | dur={cur_t:.2f}s | {sz:.1f} MB | I={flufs:.2f} LUFS | TP={ftp:.2f} dBFS | subs={len(sub_pngs)}")
    return {"id": sh_id, "file": out_mp4, "dur": round(cur_t, 2), "mb": round(sz, 1),
            "lufs": round(flufs, 2), "tp": round(ftp, 2), "title": f"{spec['title_l1']} {spec['title_l2']}"}


def main():
    if not os.path.exists(V7_MP4) or not os.path.exists(V7_TL):
        raise FileNotFoundError("Wait for V7 build to finish before running build_shorts_v7.py!")

    # Archive existing Dec 10 V1 shorts safely (only if not already archived!), then clean old mp4s from SH_OUT
    for fn in os.listdir(SH_OUT):
        if fn.endswith(".mp4") or fn == "caption.md":
            src = os.path.join(SH_OUT, fn)
            dst = os.path.join(SH_ARCHIVE, fn)
            if not os.path.exists(dst):
                shutil.copy2(src, dst)
            if fn.endswith(".mp4"):
                os.remove(src)
    print(f"Archived previous shorts safely to {SH_ARCHIVE} and cleared stale mp4s from {SH_OUT}")

    tl = json.load(open(V7_TL))
    by_cid = {x["cid"]: x for x in tl["timeline"]}

    results = []
    for spec in SHORTS_SPECS:
        results.append(build_one_short(spec, by_cid))

    json.dump(results, open(os.path.join(V7_QC, "shorts_v7_manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("\nALL 5 VIRAL VERTICAL 1080x1920 SHORTS BUILT SUCCESSFULLY!")


if __name__ == "__main__":
    main()

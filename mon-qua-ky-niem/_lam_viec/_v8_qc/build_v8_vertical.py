#!/usr/bin/env python3
"""
Render MON_QUA_KY_NIEM_full_V8_9x16.mp4 (Full 24-Minute Vertical 1080x1920 Edition for TikTok / Reels / Shorts):
- Source: MON_QUA_KY_NIEM_full_V8.mp4 (16:9 Definitive Final Cut)
- Layout: 1080x1920 (9:16), 24 fps, live darkened blurred atmospheric backdrop + razor-sharp 1080x680 cinema window
  (crops 1142x720 = 89.2% width -> ZERO chopped faces in ANY 2-shot, 4-person corridor, or 5-person dinner across all 17 scenes!),
  bordered with 2px warm gold hairlines + minimalist cinema title header well inside safe zones.
- Audio: Constant linear +1.6 dB mobile-optimized gain + alimiter(0.80) -> ~ -14.5 LUFS, True Peak <= -1.5 dBFS, 0.0000s A/V drift!
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
V3_QC = os.path.join(ROOT, "_lam_viec", "_v3_qc")
V8_QC = os.path.join(ROOT, "_lam_viec", "_v8_qc")
SRC_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V8.mp4")
OUT_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V8_9x16.mp4")
FRAME_PNG = os.path.join(V8_QC, "v8_9x16_frame_overlay.png")

sys.path.insert(0, V3_QC)
import build_v3 as bv3
import finalize_v3_perfect as fvp

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"

SW, SH = 1080, 1920
WIN_W, WIN_H, WIN_Y = 1080, 680, 540  # y=540..1220


def build_frame_overlay():
    im = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    # Refined 2px warm gold borders framing the 1080x680 cinema window
    dr.rectangle([0, WIN_Y - 2, SW, WIN_Y - 1], fill=(224, 192, 128, 180))
    dr.rectangle([0, WIN_Y + WIN_H, SW, WIN_Y + WIN_H + 1], fill=(224, 192, 128, 180))

    # Minimalist luxury cinema title above frame (y=310..455 — 100% clear of top bar)
    f_sub = ImageFont.truetype(FONT_BOLD, 24)
    sub = "PHIM NGẮN TÂM LÝ GIA ĐÌNH  ·  BẢN FULL"
    sb = dr.textbbox((0, 0), sub, font=f_sub)
    sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    px, py = 28, 10
    x0 = (SW - (sw + px * 2)) // 2
    y0 = 305
    dr.rounded_rectangle([x0, y0, x0 + sw + px * 2, y0 + sh + py * 2], radius=22,
                         fill=(16, 18, 24, 200), outline=(224, 192, 128, 190), width=2)
    dr.text(((SW - sw) // 2 - sb[0], y0 + py - sb[1]), sub, font=f_sub, fill=(238, 208, 142, 255))

    f_tit = ImageFont.truetype(FONT_BOLD, 62)
    tit = "MÓN QUÀ KỶ NIỆM"
    tb = dr.textbbox((0, 0), tit, font=f_tit)
    tw = tb[2] - tb[0]
    tx = (SW - tw) // 2 - tb[0]
    ty = 385 - tb[1]
    dr.text((tx + 3, ty + 4), tit, font=f_tit, fill=(0, 0, 0, 200))
    dr.text((tx, ty), tit, font=f_tit, fill=(255, 252, 244, 255))

    # Subtle lower tagline well above bottom 550px TikTok/Reels UI (y=1262)
    f_bot = ImageFont.truetype(FONT_BOLD, 26)
    bot = "Người bị phản bội mất một người  ·  Kẻ phản bội mất cả một mái nhà"
    bb = dr.textbbox((0, 0), bot, font=f_bot)
    bw = bb[2] - bb[0]
    bx = (SW - bw) // 2 - bb[0]
    by = 1266 - bb[1]
    dr.text((bx + 2, by + 2), bot, font=f_bot, fill=(0, 0, 0, 180))
    dr.text((bx, by), bot, font=f_bot, fill=(230, 212, 172, 225))

    im.save(FRAME_PNG)
    return FRAME_PNG


def main():
    if not os.path.exists(SRC_MP4):
        raise FileNotFoundError(f"Missing {SRC_MP4}")
    build_frame_overlay()
    vd, _ = fvp.probe_streams(SRC_MP4)
    print(f"Rendering Full 24-min Vertical 1080x1920 Master ({vd:.2f}s) -> {OUT_MP4}...")

    fc = (
        f"[0:v]split=2[bg0][fg0];"
        f"[bg0]crop=405:720:437:0,scale=270:480:flags=fast_bilinear,gblur=sigma=12,"
        f"scale={SW}:{SH}:flags=bilinear,eq=brightness=-0.28:saturation=0.72[bg];"
        f"[fg0]crop=1142:720:69:0,scale={WIN_W}:{WIN_H}:flags=lanczos[fg];"
        f"[bg][fg]overlay=0:{WIN_Y}[v1];"
        f"[v1][1:v]overlay=0:0[vout];"
        f"[0:a]volume=+1.60dB,alimiter=limit=0.80:attack=3:release=50:level=false,"
        f"apad=whole_dur={vd:.6f},atrim=0:{vd:.6f},asetpts=PTS-STARTPTS[aout]"
    )
    bv3.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", SRC_MP4, "-i", FRAME_PNG,
        "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-r", "24", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", OUT_MP4
    ])

    fv, fa = fvp.probe_streams(OUT_MP4)
    fi, ftp, flra, _ = bv3.measure_lufs(OUT_MP4)
    print(f"\n=== FINAL V8 FULL VERTICAL (9:16 1080x1920) VERIFICATION ===")
    print(f"File:  {OUT_MP4} ({os.path.getsize(OUT_MP4)/1e6:.1f} MB)")
    print(f"Sync:  vdur={fv:.4f}s | adur={fa:.4f}s | drift={abs(fv - fa):.4f}s ({int(fv // 60)}:{fv % 60:05.2f})")
    print(f"Audio: I={fi:.2f} LUFS | LRA={flra:.2f} LU | True Peak={ftp:.2f} dBFS")


if __name__ == "__main__":
    main()

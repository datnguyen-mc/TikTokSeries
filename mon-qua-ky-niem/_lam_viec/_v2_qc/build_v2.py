#!/usr/bin/env python3
"""
Build & Master "Món Quà Kỷ Niệm" V2 (MON_QUA_KY_NIEM_full_V2.mp4)
- Integrates all 7 accepted native Google Flow (Omni 1.2 Flash, Southern Vietnamese) rebuilds
- Applies 8 surgical non-dialogue audio/trim repairs without re-encoding spotless visuals
- Upgrades 9 black time/end title cards (with warm -36 dBFS cinema room air, zero dead silence)
  and 2 sleek Vietnamese lower-third graphic cards (S03-C04 invoice, S05-C03 message)
- Masters audio to EBU R128 broadcast/cinema target (~ -14.8 LUFS, LRA ~ 11-14 LU, True Peak <= -1.5 dBFS)
- Preserves MON_QUA_KY_NIEM_full.mp4 (V1) completely untouched.
"""
import hashlib, json, math, os, re, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
WORK = os.path.join(ROOT, "_lam_viec")
QC = os.path.join(WORK, "_v2_qc")
FLOW = os.path.join(QC, "flow")
NORM_V2 = os.path.join(QC, "norm_v2")
GFX = os.path.join(QC, "gfx")
BEDS = os.path.join(QC, "beds")
OUT_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V2.mp4")
V1_CONCAT = os.path.join(WORK, "build", "norm", "concat.txt")

os.makedirs(NORM_V2, exist_ok=True)
os.makedirs(GFX, exist_ok=True)
os.makedirs(BEDS, exist_ok=True)

W, H, FPS = 1280, 720, 24
VENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]

FONT_SANS = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FONT_SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
if not os.path.exists(FONT_SANS):
    FONT_SANS = "/System/Library/Fonts/Supplemental/Arial.ttf"
if not os.path.exists(FONT_SERIF):
    FONT_SERIF = FONT_SANS

# Exact card text mapping by V1 card hash
CARD_TEXTS = {
    "card_0071921ec8.mp4": ("7 ngày trước", 2.4, False),
    "card_97e99eaf28.mp4": ("Còn 6 ngày", 2.4, False),
    "card_99a7f35e99.mp4": ("Còn 5 ngày", 2.4, False),
    "card_bc0872bac2.mp4": ("Còn 4 ngày", 2.4, False),
    "card_eb5ce76d3d.mp4": ("Còn 3 ngày", 2.4, False),
    "card_2046a1c3d5.mp4": ("Còn 1 ngày", 2.4, False),
    "card_36620b4280.mp4": ("Đêm tiệc", 2.4, False),
    "card_f6ec34d250.mp4": ("Một năm sau", 2.4, False),
    "card_41789c08d5.mp4": ("Người bị phản bội mất một người.\nKẻ phản bội mất cả một mái nhà.", 5.0, True),
}

# 7 accepted Google Flow rebuilds (exact native Southern Vietnamese voice)
FLOW_REPLACEMENTS = {
    "S02-C08": os.path.join(FLOW, "ACCEPTED_S02-C08.mp4"),
    "S04-C03": os.path.join(FLOW, "ACCEPTED_S04-C03.mp4"),
    "S04-C05": os.path.join(FLOW, "ACCEPTED_S04-C05.mp4"),
    "S08-C08": os.path.join(FLOW, "ACCEPTED_S08-C08.mp4"),
    "S11-C03": os.path.join(FLOW, "ACCEPTED_S11-C03.mp4"),
    "S16-C05": os.path.join(FLOW, "ACCEPTED_S16-C05.mp4"),
    "S17-C06": os.path.join(FLOW, "ACCEPTED_S17-C06.mp4"),
}

# Raw clean source MP4s for the 2 graphic overlay rebuilds (no baked-in V1 grey box)
RAW_OVERLAY_SOURCES = {
    "S03-C04": os.path.join(WORK, "clips", "MQ_S03-C04_e1f8737f.mp4"),
    "S05-C03": os.path.join(WORK, "clips", "MQ_S05-C03_3d9f97a4.mp4"),
}

# Surgical end trims on existing clean clips
V2_TRIM_END = {
    "S06-C06": 7.60,   # trims 2.4s of -60dB dead air tail after Minh finishes phone call
    "S09-C05": 7.35,   # removes Minh's awkward smirk + "hừm hừm" chuckle (+7.7 -> +9.3s)
    "S13-C06": 7.40,   # trims 2.6s of -104dB pure digital zero tail
}

# Extra crop for S16-C05 to eliminate 16px top/bottom soft matte edge cleanly
EXTRA_VF = {
    "S16-C05": "crop=1224:688:28:16,scale=1280:720:flags=lanczos",
}


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{' '.join(cmd)}\n{p.stderr[-1800:]}")
    return p.stderr


def probe_dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        stdout=subprocess.PIPE, text=True, check=True
    ).stdout.strip()
    return float(out)


def measure_lufs(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af",
               "loudnorm=print_format=json", "-f", "null", "-"])
    j = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    i_val = float(j["input_i"]) if j["input_i"] not in ("-inf", "inf", "nan") else -60.0
    tp_val = float(j["input_tp"]) if j["input_tp"] not in ("-inf", "inf", "nan") else -60.0
    return i_val, tp_val


def render_v2_card_png(key, text, is_end=False):
    outp = os.path.join(GFX, f"card_{key.replace('.mp4', '.png')}")
    im = Image.new("RGB", (W, H), (6, 7, 10))
    dr = ImageDraw.Draw(im)
    if is_end:
        fnt = ImageFont.truetype(FONT_SANS, 40)
        bbox = dr.multiline_textbbox((0, 0), text, font=fnt, spacing=26, align="center")
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (W - tw) // 2 - bbox[0]
        y = (H - th) // 2 - bbox[1]
        # Subtle warm gold hairlines above and below quote
        line_w = 180
        dr.line([(W - line_w) // 2, y - 34, (W + line_w) // 2, y - 34], fill=(185, 155, 100), width=1)
        dr.multiline_text((x, y), text, font=fnt, fill=(242, 240, 234), spacing=26, align="center")
        dr.line([(W - line_w) // 2, y + th + 34, (W + line_w) // 2, y + th + 34], fill=(185, 155, 100), width=1)
    else:
        fnt = ImageFont.truetype(FONT_SANS, 50)
        bbox = dr.textbbox((0, 0), text, font=fnt)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (W - tw) // 2 - bbox[0]
        y = (H - th) // 2 - bbox[1]
        line_w = min(220, max(120, tw // 2))
        dr.line([(W - line_w) // 2, y - 28, (W + line_w) // 2, y - 28], fill=(175, 148, 96), width=1)
        dr.text((x, y), text, font=fnt, fill=(245, 243, 238))
        dr.line([(W - line_w) // 2, y + th + 30, (W + line_w) // 2, y + th + 30], fill=(175, 148, 96), width=1)
    im.save(outp)
    return outp


def render_v2_overlay_png(cid):
    outp = os.path.join(GFX, f"overlay_{cid}.png")
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if cid == "S03-C04":
        label = "HÓA ĐƠN MUA HÀNG"
        body = "2 đồng hồ nam – khách hàng: Trần Khánh Vy"
        accent = (218, 186, 122, 235)
        border = (218, 186, 122, 120)
    else:  # S05-C03
        label = "TIN NHẮN MỚI  ·  HUY"
        body = "Anh ta không nghi gì đâu. Nhớ em."
        accent = (162, 188, 218, 235)
        border = (162, 188, 218, 120)

    f_lbl = ImageFont.truetype(FONT_SANS, 18)
    f_body = ImageFont.truetype(FONT_SANS, 30)
    lb = dr.textbbox((0, 0), label, font=f_lbl)
    bb = dr.textbbox((0, 0), body, font=f_body)
    lw, lh = lb[2] - lb[0], lb[3] - lb[1]
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y, gap = 32, 18, 10
    card_w = max(lw, bw) + pad_x * 2
    card_h = lh + gap + bh + pad_y * 2
    x0 = (W - card_w) // 2
    y0 = H - card_h - 54
    # Subtle drop shadow
    dr.rounded_rectangle([x0 + 3, y0 + 5, x0 + card_w + 3, y0 + card_h + 5], radius=14, fill=(0, 0, 0, 95))
    # Translucent dark cinema glass card
    dr.rounded_rectangle([x0, y0, x0 + card_w, y0 + card_h], radius=14, fill=(14, 16, 22, 212), outline=border, width=2)
    # Center-aligned label & crisp Vietnamese body text
    dr.text(((W - lw) // 2 - lb[0], y0 + pad_y - lb[1]), label, font=f_lbl, fill=accent)
    dr.text(((W - bw) // 2 - bb[0], y0 + pad_y + lh + gap - bb[1]), body, font=f_body, fill=(248, 248, 245, 255))
    im.save(outp)
    return outp


def prepare_room_tones():
    """Extract authentic scene-matched room tone WAVs from spotless quiet clips in the film."""
    beds = {}
    # 1. Kitchen LOC-1A quiet afternoon air (from raw S03-C02, clean warm indoor tone)
    b_kit = os.path.join(BEDS, "bed_kitchen.wav")
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", os.path.join(WORK, "clips", "MQ_S03-C02_bca334b0.mp4"),
        "-vn", "-af", "highpass=f=85,lowpass=f=4500,aloop=loop=2:size=480000,atrim=0:12,aresample=48000",
        "-ac", "2", "-ar", "48000", b_kit
    ])
    beds["kitchen"] = b_kit

    # 2. Colonial dining room LOC-2A night ambience (from raw S04-C04, gentle evening room + faint crickets)
    b_din = os.path.join(BEDS, "bed_dining.wav")
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", os.path.join(WORK, "clips", "MQ_S04-C04_a6750dc2.mp4"),
        "-vn", "-af", "highpass=f=80,lowpass=f=5500,aloop=loop=2:size=480000,atrim=0:12,aresample=48000",
        "-ac", "2", "-ar", "48000", b_din
    ])
    beds["dining"] = b_din

    # 3. Hushed stunned ballroom LOC-4A air (warm subtle indoor hall ambience, zero applause!)
    b_ball = os.path.join(BEDS, "bed_ballroom_hush.wav")
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "lavfi", "-t", "12",
        "-i", "anoisesrc=color=brown:r=48000:a=0.025:seed=42",
        "-af", "highpass=f=70,lowpass=f=950,aecho=0.8:0.85:55:0.30,volume=-10dB,pan=stereo|c0=c0|c1=c0",
        "-ar", "48000", b_ball
    ])
    beds["ballroom_hush"] = b_ball

    # 4. Quiet carpeted hotel hallway LOC-4B (from raw S16-C01, soft receding footsteps + hallway air)
    b_hall = os.path.join(BEDS, "bed_hallway.wav")
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", os.path.join(WORK, "clips", "MQ_S16-C01_bee460d8.mp4"),
        "-vn", "-af", "highpass=f=80,lowpass=f=4200,aloop=loop=2:size=480000,atrim=0:12,afade=t=out:st=4.0:d=6.0,aresample=48000",
        "-ac", "2", "-ar", "48000", b_hall
    ])
    beds["hallway"] = b_hall

    # 5. Soft warm cinema room air for 9 black title cards & ultra-quiet pockets (-36 dBFS)
    b_card = os.path.join(BEDS, "bed_card_air.wav")
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "lavfi", "-t", "12",
        "-i", "anoisesrc=color=brown:r=48000:a=0.015:seed=108",
        "-af", "highpass=f=75,lowpass=f=750,volume=-12dB,pan=stereo|c0=c0|c1=c0",
        "-ar", "48000", b_card
    ])
    beds["card_air"] = b_card
    return beds


def build_card_segment(card_bn, dst, beds):
    text, dur, is_end = CARD_TEXTS[card_bn]
    img = render_v2_card_png(card_bn, text, is_end=is_end)
    vf = f"fade=t=in:d=0.40,fade=t=out:st={dur - 0.40:.2f}:d=0.40,fps={FPS},setsar=1"
    af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=-4dB,afade=t=in:d=0.35,afade=t=out:st={dur - 0.35:.3f}:d=0.35"
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-loop", "1", "-t", f"{dur:.3f}", "-i", img,
        "-i", beds["card_air"],
        "-vf", vf, "-af", af,
        "-map", "0:v:0", "-map", "1:a:0", "-shortest",
        *VENC, *AENC, dst
    ])
    return probe_dur(dst)


def compute_gain(lufs, tp, is_dialogue, quiet_scene=False):
    if is_dialogue and lufs > -40:
        target = -15.5
        g = max(-10.0, min(12.0, target - lufs))
    else:
        target = -25.5 if quiet_scene else -22.5
        if lufs > target:
            g = max(-14.0, target - lufs)
        else:
            g = min(14.0, target - lufs)
    # Never push True Peak above -2.0 dBFS at segment level
    g = min(g, -2.0 - tp)
    return g


def main():
    clips_meta = {c["id"]: c for c in json.load(open(os.path.join(WORK, "clips.json"), encoding="utf-8"))}
    dialogue_set = {cid for cid, c in clips_meta.items() if c.get("dialogue")}
    beds = prepare_room_tones()

    v1_lines = [l.strip() for l in open(V1_CONCAT) if l.strip().startswith("file ")]
    print(f"Building V2 from {len(v1_lines)} timeline entries...")

    v2_seq = []
    v2_timeline = []
    cur = 0.0
    cur_scene = 1
    scene_ranges = {}

    for idx, line in enumerate(v1_lines, 1):
        v1_fp = line.split("'")[1]
        bn = os.path.basename(v1_fp)
        dst = os.path.join(NORM_V2, f"{idx:03d}_{bn}")

        # --- CASE 1: BLACK TITLE / END CARD ---
        if bn in CARD_TEXTS:
            dur = build_card_segment(bn, dst, beds)
            v2_seq.append(dst)
            v2_timeline.append({
                "idx": idx, "type": "card", "cid": bn.replace(".mp4", ""),
                "scene": cur_scene, "text": CARD_TEXTS[bn][0],
                "start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3)
            })
            cur += dur
            continue

        m = re.match(r"(S(\d\d)-C(\d\d))_", bn)
        cid = m.group(1)
        sc = int(m.group(2))
        is_reprise = (idx > 100 and sc == 1)
        eff_sc = 15 if is_reprise else sc
        cur_scene = eff_sc
        is_dlg = cid in dialogue_set
        action_note = "keep_v1_remaster"

        # --- CASE 2: 7 GOOGLE FLOW REBUILDS ---
        if cid in FLOW_REPLACEMENTS and not is_reprise:
            src = FLOW_REPLACEMENTS[cid]
            dur = probe_dur(src)
            lufs, tp = measure_lufs(src)
            g = compute_gain(lufs, tp, is_dlg)
            pre_vf = (EXTRA_VF[cid] + ",") if cid in EXTRA_VF else ""
            vf = (pre_vf + f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
                  f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},setsar=1")
            af = f"volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.025):.3f}:d=0.025"
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-af", af, *VENC, *AENC, dst])
            action_note = f"flow_rebuild (lufs={lufs:.1f}, gain={g:+.1f}dB)"

        # --- CASE 3: 2 UPGRADED GRAPHIC OVERLAYS (S03-C04 & S05-C03 from raw source!) ---
        elif cid in RAW_OVERLAY_SOURCES and not is_reprise:
            src = RAW_OVERLAY_SOURCES[cid]
            dur = probe_dur(src)
            ov_png = render_v2_overlay_png(cid)
            vf_base = (f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
                       f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},setsar=1")
            # Smooth fade-in/out on overlay card (appears 1.2s -> dur-1.0s)
            t_in, t_out = 1.2, max(2.5, dur - 1.0)
            fc = (f"[0:v]{vf_base}[base];"
                  f"[1:v]format=rgba,fade=t=in:st={t_in:.2f}:d=0.35:alpha=1,"
                  f"fade=t=out:st={t_out - 0.35:.2f}:d=0.35:alpha=1[ov];"
                  f"[base][ov]overlay=0:0:shortest=1[v]")
            if cid == "S03-C04":
                # Replace awkward 3x AI chuckles with spotless LOC-1A kitchen room tone!
                blufs, btp = measure_lufs(beds["kitchen"])
                g = compute_gain(blufs, btp, False, quiet_scene=True)
                af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB,afade=t=in:d=0.02,afade=t=out:st={dur - 0.03:.3f}:d=0.03"
                run([
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-i", src, "-loop", "1", "-t", f"{dur:.3f}", "-i", ov_png, "-i", beds["kitchen"],
                    "-filter_complex", fc, "-map", "[v]", "-map", "2:a:0", "-af", af, "-shortest",
                    *VENC, *AENC, dst
                ])
                action_note = "raw_overlay_v2 + clean_kitchen_bed (removed AI chuckles)"
            else:  # S05-C03
                lufs, tp = measure_lufs(src)
                g = compute_gain(lufs, tp, False, quiet_scene=True)
                # Blend soft room air underneath ultra-quiet raw clip so zero dead silence
                fc_full = (fc + f";[0:a]volume={g:.2f}dB[a0];"
                           f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=-4dB[a1];"
                           f"[a0][a1]amix=inputs=2:duration=first:normalize=0,"
                           f"afade=t=in:d=0.02,afade=t=out:st={dur - 0.03:.3f}:d=0.03[a]")
                run([
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-i", src, "-loop", "1", "-t", f"{dur:.3f}", "-i", ov_png, "-i", beds["card_air"],
                    "-filter_complex", fc_full, "-map", "[v]", "-map", "[a]", "-shortest",
                    *VENC, *AENC, dst
                ])
                action_note = "raw_overlay_v2 + room_air_floor"

        # --- CASE 4: SURGICAL AUDIO REPAIRS (keep spotless 10/10 video stream!) ---
        elif cid in ("S03-C07", "S04-C09", "S15-C05", "S16-C09") and not is_reprise:
            dur = probe_dur(v1_fp)
            bed_map = {
                "S03-C07": ("kitchen", True),       # removes street traffic roar inside kitchen
                "S04-C09": ("dining", True),        # removes metallic bomb ticking + hum
                "S15-C05": ("ballroom_hush", True), # removes absurd 5s joyful applause at divorce climax!
                "S16-C09": ("hallway", True),       # removes car engine roar & metal clank in hotel corridor
            }
            bkey, qflag = bed_map[cid]
            blufs, btp = measure_lufs(beds[bkey])
            g = compute_gain(blufs, btp, False, quiet_scene=qflag)
            af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB,afade=t=in:d=0.02,afade=t=out:st={dur - 0.03:.3f}:d=0.03"
            run([
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", v1_fp, "-i", beds[bkey],
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", af, *AENC, "-shortest", dst
            ])
            action_note = f"surgical_audio_replace ({bkey}, gain={g:+.1f}dB)"

        # --- CASE 5: S04-C15 (keep glass clink + gentle laugh 0..6.55s, replace awkward moan 6.55..10s!) ---
        elif cid == "S04-C15":
            dur = probe_dur(v1_fp)
            blufs, btp = measure_lufs(beds["dining"])
            bg = compute_gain(blufs, btp, False, quiet_scene=True)
            fc = (
                f"[0:a]atrim=0:6.65,asetpts=PTS-STARTPTS,volume=-2dB,afade=t=out:st=6.35:d=0.30[a_head];"
                f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={bg:.2f}dB,"
                f"afade=t=in:st=6.30:d=0.35[a_tail_full];"
                f"[a_tail_full]volume='if(lt(t,6.30),0,1)':eval=frame[a_tail];"
                f"[a_head]apad=whole_dur={dur:.3f}[a_head_pad];"
                f"[a_head_pad][a_tail]amix=inputs=2:duration=first:normalize=0,"
                f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.025:.3f}:d=0.025[a]"
            )
            run([
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", v1_fp, "-i", beds["dining"],
                "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst
            ])
            action_note = "surgical_crossfade_remove_moan (keep glass clink 0..6.55s)"

        # --- CASE 6: S15-C10 (remove roaring jet/highway rumble 0..6.6s, preserve clean Vy sob 6.7..8.8s!) ---
        elif cid == "S15-C10":
            dur = probe_dur(v1_fp)
            blufs, btp = measure_lufs(beds["ballroom_hush"])
            bg = compute_gain(blufs, btp, False, quiet_scene=True)
            fc = (
                f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={bg:.2f}dB[bed];"
                f"[0:a]highpass=f=320,highpass=f=320,lowpass=f=4800,volume=+4dB,"
                f"volume='if(between(t,6.65,8.85),1,0)':eval=frame,"
                f"afade=t=in:st=6.65:d=0.25,afade=t=out:st=8.55:d=0.30[sob];"
                f"[bed][sob]amix=inputs=2:duration=first:normalize=0,"
                f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.025:.3f}:d=0.025[a]"
            )
            run([
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", v1_fp, "-i", beds["ballroom_hush"],
                "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst
            ])
            action_note = "surgical_remove_jet_rumble_keep_sob"

        # --- CASE 7: 3 PRECISION END TRIMS (S06-C06, S09-C05, S13-C06) ---
        elif cid in V2_TRIM_END:
            tdur = V2_TRIM_END[cid]
            lufs, tp = measure_lufs(v1_fp)
            g = compute_gain(lufs, tp, is_dlg)
            af = f"volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={tdur - 0.08:.3f}:d=0.08"
            run([
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", v1_fp, "-t", f"{tdur:.3f}",
                "-vf", f"fps={FPS},setsar=1", "-af", af, *VENC, *AENC, dst
            ])
            action_note = f"precision_trim_end ({tdur:.2f}s, gain={g:+.1f}dB)"

        # --- CASE 8: ALL OTHER SPOTLESS CLIPS (copy video losslessly + uniform audio level + soft floor) ---
        else:
            dur = probe_dur(v1_fp)
            lufs, tp = measure_lufs(v1_fp)
            quiet_flag = (not is_dlg and lufs < -32.0)
            g = compute_gain(lufs, tp, is_dlg, quiet_scene=quiet_flag)
            eq_str = ""
            if eff_sc == 6 and cid in ("S06-C01", "S06-C02", "S06-C03", "S06-C04", "S06-C05"):
                eq_str = "treble=g=-3:f=4500,"
            elif cid == "S11-C04":
                eq_str = "equalizer=f=2800:t=q:w=1.5:g=-4,"
            # Add ultra-subtle -40 dBFS warm room floor under ultra-quiet/S15-C06 clips to kill digital-zero dropouts
            if cid == "S15-C06" or lufs < -34.0:
                fc = (
                    f"[0:a]{eq_str}volume={g:.2f}dB[a0];"
                    f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=-6dB[air];"
                    f"[a0][air]amix=inputs=2:duration=first:normalize=0,"
                    f"afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.025):.3f}:d=0.025[a]"
                )
                run([
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-i", v1_fp, "-i", beds["card_air"],
                    "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst
                ])
                action_note = f"keep_video + level({g:+.1f}dB) + warm_air_floor"
            else:
                af = f"{eq_str}volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.025):.3f}:d=0.025"
                run([
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-i", v1_fp, "-c:v", "copy", "-af", af, *AENC, dst
                ])
                action_note = f"keep_video + level({g:+.1f}dB)"

        actual_dur = probe_dur(dst)
        v2_seq.append(dst)
        entry = {
            "idx": idx, "type": "clip",
            "cid": cid + ("_S15rep" if is_reprise else ""),
            "orig_cid": cid, "scene": eff_sc,
            "start": round(cur, 3), "end": round(cur + actual_dur, 3), "dur": round(actual_dur, 3),
            "action": action_note
        }
        v2_timeline.append(entry)
        if eff_sc not in scene_ranges:
            scene_ranges[eff_sc] = [entry["start"], entry["end"]]
        else:
            scene_ranges[eff_sc][1] = entry["end"]
        cur += actual_dur
        if idx % 25 == 0 or "flow_rebuild" in action_note or "surgical" in action_note or "raw_overlay" in action_note or "trim" in action_note:
            print(f"  [{idx:3d}/177] {entry['cid']:14s} {entry['start']:7.2f}->{entry['end']:7.2f}s | {action_note}")

    # Save V2 concat list & timeline JSON
    v2_concat = os.path.join(NORM_V2, "concat_v2.txt")
    with open(v2_concat, "w", encoding="utf-8") as f:
        for p in v2_seq:
            f.write(f"file '{p}'\n")
    json.dump({"total_dur": round(cur, 3), "scenes": scene_ranges, "timeline": v2_timeline},
              open(os.path.join(QC, "v2_timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # Concat raw V2 (lossless video copy!)
    raw_v2 = os.path.join(QC, "raw_v2_concat.mp4")
    print("\nConcatenating all 177 V2 segments...")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", v2_concat, "-c", "copy", raw_v2])

    # Measure concatenated loudness & apply final transparent broadcast/cinema master pass
    raw_i, raw_tp = measure_lufs(raw_v2)
    target_i = -14.8
    master_gain = max(-4.0, min(5.0, (target_i - raw_i) - 1.5))
    print(f"Raw V2 audio: I={raw_i:.2f} LUFS, TP={raw_tp:.2f} dBFS -> applying master gain {master_gain:+.2f} dB + gentle glue + alimiter(0.68)")

    master_af = (
        f"acompressor=threshold=-20dB:ratio=2.0:attack=25:release=260:makeup=1.5,"
        f"volume={master_gain:.2f}dB,"
        f"alimiter=limit=0.68:level=false"
    )
    run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", raw_v2,
        "-c:v", "copy",
        "-af", master_af, *AENC,
        "-movflags", "+faststart",
        OUT_MP4
    ])
    os.remove(raw_v2)
    final_dur = probe_dur(OUT_MP4)
    print(f"\nDONE! Built {OUT_MP4} | duration={final_dur:.3f}s ({int(final_dur//60)}:{final_dur%60:05.2f})")


if __name__ == "__main__":
    main()

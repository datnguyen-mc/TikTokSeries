#!/usr/bin/env python3
"""
Build & Master "Món Quà Kỷ Niệm" V3 (MON_QUA_KY_NIEM_full_V3.mp4)
Zero-Mercy Cinema Master:
- 100% native Southern Vietnamese (giọng Nam Sài Gòn) from Google Flow Omni 1.2 Flash (0% TTS)
- Integrates 9 accepted Flow rebuilds (5 V2 + 4 NEW V3: S02-C07, S04-C08, S11-C03, S16-C05)
- REMOVES ALL 9 black date/time/end title cards -> pure `flow-lam-phim` xfade (fadeblack/fade) + acrossfade
- Fixes V2 systemic +14dB silent-clip wind-roar bug across 31 silent clips with authentic -33 LUFS room tones
- Applies 14 surgical music-sting / artifact / foley / framing / continuity repairs
- Fixes Scene 14 -> Scene 15 stage continuity (removes double walk-on S01-C01_S15rep & double Huy toast S01-C04_S15rep)
- 2-pass EBU R128 broadcast/cinema audio master (~ -15.3 LUFS, LRA <= 14.5 LU, True Peak <= -1.5 dBFS, 0 dead silences)
- Preserves V1 and V2 untouched!
"""
import glob, json, math, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
WORK = os.path.join(ROOT, "_lam_viec")
V2_FLOW = os.path.join(WORK, "_v2_qc", "flow")
V3_QC = os.path.join(WORK, "_v3_qc")
V3_FLOW = os.path.join(V3_QC, "flow")
NORM_V3 = os.path.join(V3_QC, "norm_v3")
SCENES_DIR = os.path.join(V3_QC, "scenes")
ACTS_DIR = os.path.join(V3_QC, "acts")
BEDS_DIR = os.path.join(V3_QC, "beds")
GFX_DIR = os.path.join(V3_QC, "gfx")
V1_CONCAT = os.path.join(WORK, "build", "norm", "concat.txt")
OUT_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V3.mp4")

for d in (NORM_V3, SCENES_DIR, ACTS_DIR, BEDS_DIR, GFX_DIR):
    os.makedirs(d, exist_ok=True)

W, H, FPS = 1280, 720, 24
VENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-video_track_timescale", "12288"]
VENC_FINAL = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
              "-r", str(FPS), "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
PCM_A = ["-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]

FONT_SANS = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
if not os.path.exists(FONT_SANS):
    FONT_SANS = "/System/Library/Fonts/Supplemental/Arial.ttf"

# 9 Accepted Native Google Flow Rebuilds (100% Southern Vietnamese!)
FLOW_REPLACEMENTS = {
    # 5 spotless V2 Flow clips
    "S02-C08": os.path.join(V2_FLOW, "ACCEPTED_S02-C08.mp4"),
    "S04-C03": os.path.join(V2_FLOW, "ACCEPTED_S04-C03.mp4"),
    "S04-C05": os.path.join(V2_FLOW, "ACCEPTED_S04-C05.mp4"),
    "S08-C08": os.path.join(V2_FLOW, "ACCEPTED_S08-C08.mp4"),
    "S17-C06": os.path.join(V2_FLOW, "ACCEPTED_S17-C06.mp4"),
    # 4 NEW V3 Flow clips (Southern Vietnamese Khang/Minh + Full Headroom S02-C07 + Watch Reveal S04-C08)
    "S02-C07": os.path.join(V3_FLOW, "ACCEPTED_S02-C07.mp4"),
    "S04-C08": os.path.join(V3_FLOW, "ACCEPTED_S04-C08.mp4"),
    "S11-C03": os.path.join(V3_FLOW, "ACCEPTED_S11-C03.mp4"),
    "S16-C05": os.path.join(V3_FLOW, "ACCEPTED_S16-C05.mp4"),
}

RAW_OVERLAY_SOURCES = {
    "S03-C04": os.path.join(WORK, "clips", "MQ_S03-C04_e1f8737f.mp4"),
    "S05-C03": os.path.join(WORK, "clips", "MQ_S05-C03_3d9f97a4.mp4"),
}

# 31 Silent clips whose noisy/wind-roar raw tracks are replaced cleanly with matched cinema room tones
SILENT_BED_REPLACE = {
    "S03-C04": "kitchen_day",
    "S03-C06": "kitchen_day",
    "S03-C07": "kitchen_day",
    "S04-C09": "dining_night",
    "S04-C13": "dining_night",
    "S04-C14": "dining_night",
    "S05-C01": "villa_night",
    "S05-C04": "villa_night",
    "S05-C08": "villa_night",
    "S06-C02": "studio_day",
    "S06-C07": "studio_day",
    "S07-C07": "rooftop_day",
    "S07-C12": "rooftop_day",
    "S08-C04": "garden_day",
    "S08-C14": "garden_day",
    "S09-C03": "bedroom_night",
    "S09-C06": "bedroom_night",
    "S09-C07": "bedroom_night",
    "S10-C07": "gallery_eve",
    "S10-C10": "gallery_eve",
    "S11-C04": "studio_night",
    "S11-C06": "studio_night",
    "S11-C12": "studio_night",
    "S12-C01": "villa_night",
    "S12-C09": "villa_night",
    "S14-C04": "ballroom_hush",
    "S14-C07": "ballroom_hush",
    "S14-C08": "ballroom_hush",
    "S15-C01": "ballroom_hush",
    "S15-C05": "ballroom_hush",
    "S17-C03": "kitchen_day",
}

# Precision surgical head/tail music-sting & artifact replacements (keeps 100% native Southern Vietnamese speech!)
# Format: cid -> (bed_key, keep_start, keep_end_or_None, fade_dur)
# Segments outside [keep_start, keep_end] are smoothly crossfaded to matched clean cinema room bed!
HEAD_TAIL_CLEAN = {
    "S02-C04": ("kitchen_day",   0.00, 5.65, 0.30),   # removes unscripted orchestral swell 5.65..10s
    "S08-C02": ("garden_day",    2.25, None, 0.25),   # removes zipper/gravel crunch 0..2.25s before Bà Lan
    "S10-C04": ("gallery_eve",   1.75, 8.35, 0.25),   # removes synth chord head 0..1.75s & tail 8.35..10s
    "S10-C11": ("gallery_eve",   2.45, None, 0.25),   # removes cello/piano sting 0..2.45s before Huy
    "S11-C03": ("studio_night",  1.25, None, 0.22),   # removes tiny opening synth pad 0..1.25s on V3 Flow t2
    "S11-C05": ("studio_night",  1.95, None, 0.25),   # removes dark synth chord 0..1.95s before Khang
    "S14-C03": ("ballroom_hush", 0.00, 5.60, 0.35),   # removes random bright piano chime 6.0..8.0s after applause
    "S15-C04": ("ballroom_hush", 2.05, None, 0.25),   # removes cheerful applause + piano 0..2.05s before divorce speech!
    "S15-C08": ("ballroom_hush", 0.90, None, 0.20),   # removes brief synth note 0..0.90s before footsteps & Bà Lan
    "S17-C05": ("kitchen_day",   2.95, 6.45, 0.30),   # removes loud synth chords 0..2.95s & 6.45..10s around "Ly, mẹ con tới"
}

# Precision end trims (seconds)
TRIM_END = {
    "S06-C06": 7.60,
    "S09-C05": 7.35,
    "S11-C03": 11.50,  # trims faint 11.98s tail artifact cleanly after "Vy là người thứ tư."
    "S13-C06": 7.40,
    "S16-C05": 10.60,  # trims stray 11.4s tail whisper cleanly after "Chính em bảo anh lập."
    "S01-C02_S15rep": 4.20,  # tight dramatic reaction beat in Scene 15
    "S01-C03_S15rep": 3.60,  # tight stony reaction beat in Scene 15
}

# Scene boundary transitions (between scene N and scene N+1): (xfade_type, duration_sec)
# Replaces ALL 8 black date cards + 6 location shifts + 2 ballroom soft dissolves!
SCENE_TRANSITIONS = {
    1:  ("fadeblack", 0.50),  # S01 -> S02 (was "7 ngày trước")
    2:  ("fadeblack", 0.40),  # S02 -> S03 (morning -> afternoon)
    3:  ("fadeblack", 0.50),  # S03 -> S04 (was "Còn 6 ngày")
    4:  ("fadeblack", 0.40),  # S04 -> S05 (Bà Lan dining -> villa night)
    5:  ("fadeblack", 0.50),  # S05 -> S06 (was "Còn 5 ngày")
    6:  ("fadeblack", 0.40),  # S06 -> S07 (studio -> rooftop cafe)
    7:  ("fadeblack", 0.50),  # S07 -> S08 (was "Còn 4 ngày")
    8:  ("fadeblack", 0.40),  # S08 -> S09 (garden afternoon -> Ly bedroom night)
    9:  ("fadeblack", 0.50),  # S09 -> S10 (was "Còn 3 ngày")
    10: ("fadeblack", 0.40),  # S10 -> S11 (gallery -> dark studio night)
    11: ("fadeblack", 0.50),  # S11 -> S12 (was "Còn 1 ngày")
    12: ("fadeblack", 0.50),  # S12 -> S13 (was "Đêm tiệc")
    13: ("fade",      0.35),  # S13 -> S14 (same ballroom: guests -> stage)
    14: ("fade",      0.35),  # S14 -> S15 (same stage: Vy steps aside -> Minh callback)
    15: ("fadeblack", 0.40),  # S15 -> S16 (stage -> hotel corridor)
    16: ("fadeblack", 0.70),  # S16 -> S17 (was "Một năm sau" — 1-year emotional leap!)
}

# Clean applause/crowd clips that naturally sit slightly louder than quiet indoor rooms
LOUD_AMB_CLIPS = {"S01-C01", "S01-C02", "S01-C03", "S13-C01", "S13-C02", "S13-C04", "S13-C07", "S14-C01", "S14-C06"}


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{' '.join(cmd)}\n{p.stderr[-2000:]}")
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
    lra_val = float(j["input_lra"]) if j["input_lra"] not in ("-inf", "inf", "nan") else 0.0
    return i_val, tp_val, lra_val, j


def normalize_bed_to_lufs(src_wav, dst_wav, target_lufs):
    i_val, tp_val, _, _ = measure_lufs(src_wav)
    g = max(-24.0, min(14.0, target_lufs - i_val))
    g = min(g, -6.0 - tp_val)
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", src_wav,
         "-af", f"volume={g:.2f}dB,aresample=48000", "-ac", "2", "-ar", "48000", dst_wav])


def prepare_cinema_beds():
    """Create 11 ultra-clean, scene-authentic cinema room tones normalized precisely to -32..-35 LUFS."""
    beds = {}
    tmp = os.path.join(BEDS_DIR, "_tmp.wav")

    def make_synth_room(name, seed, hp, lp, echo, target_lufs):
        out = os.path.join(BEDS_DIR, f"bed_{name}.wav")
        af = f"highpass=f={hp},lowpass=f={lp}"
        if echo:
            af += f",{echo}"
        af += ",pan=stereo|c0=c0|c1=c0"
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "15",
             "-i", f"anoisesrc=color=brown:r=48000:a=0.02:seed={seed}",
             "-af", af, "-ar", "48000", tmp])
        normalize_bed_to_lufs(tmp, out, target_lufs)
        beds[name] = out

    def find_clip(cid):
        matches = sorted(glob.glob(os.path.join(WORK, "clips", f"MQ_{cid}_*.mp4")))
        if not matches:
            raise FileNotFoundError(f"Missing raw clip for {cid}")
        return matches[0]

    def make_real_loop(name, cid_ref, ss, dur, hp, lp, extra_af, target_lufs):
        out = os.path.join(BEDS_DIR, f"bed_{name}.wav")
        src = find_clip(cid_ref)
        # Extract clean chunk, crossfade-loop seamlessly into 15s
        chunk = os.path.join(BEDS_DIR, f"_chunk_{name}.wav")
        af = f"highpass=f={hp},lowpass=f={lp}" + (f",{extra_af}" if extra_af else "")
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", str(dur), "-i", src,
             "-vn", "-af", af, "-ac", "2", "-ar", "48000", chunk])
        # Seamless 4x overlap crossfade loop
        run(["ffmpeg", "-y", "-loglevel", "error",
             "-i", chunk, "-i", chunk, "-i", chunk, "-i", chunk,
             "-filter_complex",
             "[0:a][1:a]acrossfade=d=0.6:c1=tri:c2=tri[a01];"
             "[a01][2:a]acrossfade=d=0.6:c1=tri:c2=tri[a02];"
             "[a02][3:a]acrossfade=d=0.6:c1=tri:c2=tri,atrim=0:15,asetpts=PTS-STARTPTS[a]",
             "-map", "[a]", "-ac", "2", "-ar", "48000", tmp])
        normalize_bed_to_lufs(tmp, out, target_lufs)
        os.remove(chunk)
        beds[name] = out

    # Authentic sampled room tones from the cleanest clips in the film (exact -32..-34 LUFS!)
    make_real_loop("dining_night", "S04-C04", 0.5, 6.5, 95, 3400, "", -33.5)
    make_real_loop("rooftop_day",  "S07-C01", 3.5, 4.2, 125, 3200, "afftdn=nf=-25", -32.0)
    make_real_loop("garden_day",   "S08-C01", 4.0, 5.5, 110, 5000, "", -32.5)
    # Receding carpeted footsteps + corridor air for S16-C09
    out_hsteps = os.path.join(BEDS_DIR, "bed_hallway_steps.wav")
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-i", find_clip("S16-C01"),
         "-vn", "-af", "highpass=f=90,lowpass=f=3800,aloop=loop=2:size=480000,atrim=0:14,afade=t=out:st=4.5:d=5.5,aresample=48000",
         "-ac", "2", "-ar", "48000", tmp])
    normalize_bed_to_lufs(tmp, out_hsteps, -32.5)
    beds["hallway_steps"] = out_hsteps

    # Ultra-clean indoor room tones (zero street traffic, zero wind roar, zero digital silence!)
    make_synth_room("kitchen_day",   11, 80, 900,  "aecho=0.8:0.8:25:0.18", -34.0)
    make_synth_room("villa_night",   22, 75, 720,  "aecho=0.8:0.8:30:0.20", -34.5)
    make_synth_room("studio_day",    33, 80, 880,  "aecho=0.8:0.8:32:0.22", -34.0)
    make_synth_room("bedroom_night", 44, 70, 620,  "",                      -35.0)
    make_synth_room("gallery_eve",   55, 75, 950,  "aecho=0.8:0.88:65:0.35",-34.0)
    make_synth_room("studio_night",  66, 70, 680,  "aecho=0.8:0.8:35:0.20", -35.0)
    make_synth_room("ballroom_hush", 77, 70, 850,  "aecho=0.8:0.88:70:0.35",-33.5)
    make_synth_room("hallway_night", 88, 75, 750,  "aecho=0.8:0.82:40:0.22",-34.5)
    make_synth_room("ultra_air",     99, 75, 650,  "",                      -42.0)

    if os.path.exists(tmp):
        os.remove(tmp)
    print(f"Prepared {len(beds)} cinema room beds in {BEDS_DIR}")
    return beds


def render_v3_overlay_png(cid):
    outp = os.path.join(GFX_DIR, f"overlay_{cid}.png")
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if cid == "S03-C04":
        label = "HÓA ĐƠN MUA HÀNG"
        body = "2 đồng hồ nam – khách hàng: Trần Khánh Vy"
        accent = (224, 192, 128, 240)
        border = (224, 192, 128, 130)
    else:
        label = "TIN NHẮN MỚI  ·  HUY"
        body = "Anh ta không nghi gì đâu. Nhớ em."
        accent = (168, 196, 226, 240)
        border = (168, 196, 226, 130)

    f_lbl = ImageFont.truetype(FONT_SANS, 18)
    f_body = ImageFont.truetype(FONT_SANS, 30)
    lb = dr.textbbox((0, 0), label, font=f_lbl)
    bb = dr.textbbox((0, 0), body, font=f_body)
    lw, lh = lb[2] - lb[0], lb[3] - lb[1]
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y, gap = 34, 18, 10
    card_w = max(lw, bw) + pad_x * 2
    card_h = lh + gap + bh + pad_y * 2
    x0 = (W - card_w) // 2
    y0 = H - card_h - 52
    dr.rounded_rectangle([x0 + 3, y0 + 5, x0 + card_w + 3, y0 + card_h + 5], radius=14, fill=(0, 0, 0, 100))
    dr.rounded_rectangle([x0, y0, x0 + card_w, y0 + card_h], radius=14, fill=(14, 16, 22, 218), outline=border, width=2)
    dr.text(((W - lw) // 2 - lb[0], y0 + pad_y - lb[1]), label, font=f_lbl, fill=accent)
    dr.text(((W - bw) // 2 - bb[0], y0 + pad_y + lh + gap - bb[1]), body, font=f_body, fill=(248, 248, 245, 255))
    im.save(outp)
    return outp


def compute_v3_gain(lufs, tp, is_dialogue, is_loud_amb=False):
    if is_dialogue and lufs > -42:
        target = -16.0
        g = max(-8.0, min(10.0, target - lufs))
    elif is_loud_amb:
        target = -24.5
        g = max(-10.0, min(3.5, target - lufs))
    else:
        # Cinema silent/atmosphere clips sit naturally 14-16 dB below dialogue — NEVER +14 dB jet-engine boost!
        target = -30.5
        g = max(-10.0, min(3.5, target - lufs))
    g = min(g, -2.2 - tp)
    return g


def build_head_tail_clean_fc(dur, g_speech, k_start, k_end, fd):
    """Build FFmpeg audio filtergraph replacing [0..k_start] and [k_end..dur] with clean bed [1:a] while preserving [0:a] speech."""
    ke = dur if (k_end is None or k_end >= dur - 0.05) else k_end
    parts = [f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g_speech:.2f}dB[sp_raw];",
             f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed_raw];"]

    # Speech mask: fade in at k_start, fade out at ke
    sp_f = "[sp_raw]"
    if k_start > 0.05:
        s0 = max(0.0, k_start - fd)
        sp_f += f"volume='if(lt(t,{s0:.3f}),0,if(lt(t,{k_start:.3f}),(t-{s0:.3f})/{fd:.3f},1))':eval=frame,"
    if ke < dur - 0.05:
        e1 = min(dur, ke + fd)
        sp_f += f"volume='if(gt(t,{e1:.3f}),0,if(gt(t,{ke:.3f}),({e1:.3f}-t)/{fd:.3f},1))':eval=frame,"
    sp_f = sp_f.rstrip(",") + "[sp];"
    parts.append(sp_f)

    # Bed mask: active outside [k_start, ke], soft -10dB bed floor inside speech so zero silence drop
    bed_expr = "1"
    if k_start > 0.05 and ke < dur - 0.05:
        s0 = max(0.0, k_start - fd)
        e1 = min(dur, ke + fd)
        bed_expr = (f"if(lt(t,{s0:.3f}),1,"
                    f"if(lt(t,{k_start:.3f}),1-0.75*(t-{s0:.3f})/{fd:.3f},"
                    f"if(lt(t,{ke:.3f}),0.25,"
                    f"if(lt(t,{e1:.3f}),0.25+0.75*(t-{ke:.3f})/{fd:.3f},1))))")
    elif k_start > 0.05:
        s0 = max(0.0, k_start - fd)
        bed_expr = f"if(lt(t,{s0:.3f}),1,if(lt(t,{k_start:.3f}),1-0.75*(t-{s0:.3f})/{fd:.3f},0.25))"
    elif ke < dur - 0.05:
        e1 = min(dur, ke + fd)
        bed_expr = f"if(lt(t,{ke:.3f}),0.25,if(lt(t,{e1:.3f}),0.25+0.75*(t-{ke:.3f})/{fd:.3f},1))"

    parts.append(f"[bed_raw]volume='{bed_expr}':eval=frame[bd];")
    parts.append(f"[sp][bd]amix=inputs=2:duration=first:normalize=0,"
                 f"afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.02):.3f}:d=0.02[a]")
    return "".join(parts)


def join_with_xfade(seg_paths, transitions, out_path, is_final_encode=False):
    """Join a small list of scene/act MP4s (2..6 inputs) using exact xfade + acrossfade."""
    if len(seg_paths) == 1:
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", seg_paths[0], "-c", "copy", out_path])
        return
    durs = [probe_dur(p) for p in seg_paths]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for p in seg_paths:
        cmd += ["-i", p]

    fc_v = []
    fc_a = []
    cur_v = "[0:v]"
    cur_a = "[0:a]"
    cur_dur = durs[0]

    for i in range(1, len(seg_paths)):
        tr_type, tr_dur = transitions[i - 1]
        offset = round(cur_dur - tr_dur, 4)
        out_v = f"[v{i}]" if i < len(seg_paths) - 1 else "[vout]"
        out_a = f"[a{i}]" if i < len(seg_paths) - 1 else "[aout]"
        fc_v.append(f"{cur_v}[{i}:v]xfade=transition={tr_type}:duration={tr_dur:.3f}:offset={offset:.4f}{out_v}")
        fc_a.append(f"{cur_a}[{i}:a]acrossfade=d={tr_dur:.3f}:c1=tri:c2=tri{out_a}")
        cur_v, cur_a = out_v, out_a
        cur_dur = cur_dur + durs[i] - tr_dur

    fc = ";".join(fc_v + fc_a)
    enc_v = VENC_FINAL if is_final_encode else VENC
    enc_a = AENC if is_final_encode else PCM_A
    cmd += ["-filter_complex", fc, "-map", "[vout]", "-map", "[aout]", *enc_v, *enc_a, out_path]
    run(cmd)


def main():
    clips_meta = {c["id"]: c for c in json.load(open(os.path.join(WORK, "clips.json"), encoding="utf-8"))}
    dialogue_set = {cid for cid, c in clips_meta.items() if c.get("dialogue")}
    beds = prepare_cinema_beds()

    v1_lines = [l.strip() for l in open(V1_CONCAT) if l.strip().startswith("file ")]

    # Build ordered per-scene clip lists (DROPPING all 9 black cards + 2 redundant Scene 15 reprise repeats!)
    scene_clips = {s: [] for s in range(1, 18)}
    raw_items = []
    for idx, line in enumerate(v1_lines, 1):
        v1_fp = line.split("'")[1]
        bn = os.path.basename(v1_fp)
        if bn.startswith("card_"):
            continue  # REMOVE ALL 9 BLACK CARDS!
        m = re.match(r"(S(\d\d)-C(\d\d))_", bn)
        cid = m.group(1)
        sc = int(m.group(2))
        is_reprise = (idx > 100 and sc == 1)
        eff_sc = 15 if is_reprise else sc
        full_cid = cid + ("_S15rep" if is_reprise else "")
        # Remove Scene 14->15 continuity duplicates (2nd walk-on & 2nd Huy toast 18s after S14-C08)
        if full_cid in ("S01-C01_S15rep", "S01-C04_S15rep"):
            continue
        raw_items.append((len(raw_items) + 1, v1_fp, bn, cid, full_cid, eff_sc, is_reprise))

    print(f"Processing {len(raw_items)} V3 clips across 17 scenes (0 black cards, 9 Flow rebuilds, 45+ audio/visual fixes)...")

    clip_records = []
    for seq_idx, v1_fp, bn, cid, full_cid, eff_sc, is_reprise in raw_items:
        dst = os.path.join(NORM_V3, f"{seq_idx:03d}_{full_cid}.mp4")
        is_dlg = cid in dialogue_set
        is_loud_amb = cid in LOUD_AMB_CLIPS
        vf_std = f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},setsar=1"
        action = ""

        # --- 1. GOOGLE FLOW REBUILDS (9 clips: 5 V2 + 4 NEW V3) ---
        if cid in FLOW_REPLACEMENTS and not is_reprise:
            src = FLOW_REPLACEMENTS[cid]
            raw_dur = probe_dur(src)
            dur = TRIM_END.get(cid, raw_dur)
            lufs, tp, _, _ = measure_lufs(src)

            if cid == "S02-C07":
                # V3 Flow t2: keep gentle natural inhale + clean -34 LUFS sunlit kitchen morning air
                fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=+4.0dB[a0];"
                      f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                      f"[a0][bed]amix=inputs=2:duration=first:normalize=0,"
                      f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["kitchen_day"],
                     "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc,
                     "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                action = "v3_flow_rebuild (full headroom + clean kitchen air)"

            elif cid == "S04-C08":
                # V3 Flow t2: keep crisp delicate glass clink (2.4..5.6s) + replace 0..2.2s tone with dining_night
                fc = build_head_tail_clean_fc(dur, +2.0, 2.35, 5.80, 0.25)
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["dining_night"],
                     "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc,
                     "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                action = "v3_flow_rebuild (watch reveal + clean dining night air)"

            elif cid == "S11-C03":
                # V3 Flow t2: 100% Southern Vietnamese Khang! Clean tiny 0..1.25s opening pad + trim 11.50s
                g = compute_v3_gain(lufs, tp, True)
                fc = build_head_tail_clean_fc(dur, g, 1.25, None, 0.22)
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["studio_night"],
                     "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc,
                     "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                action = f"v3_flow_rebuild (Southern Khang, 0 music, trim={dur:.2f}s, gain={g:+.1f}dB)"

            elif cid == "S16-C05":
                # V3 Flow t1: 100% Southern Vietnamese Minh! Trim 10.60s + ultra-subtle hallway air floor
                g = compute_v3_gain(lufs, tp, True)
                fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                      f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=-4dB[bed];"
                      f"[a0][bed]amix=inputs=2:duration=first:normalize=0,"
                      f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["hallway_night"],
                     "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc,
                     "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                action = f"v3_flow_rebuild (Southern Minh, full-bleed, trim={dur:.2f}s, gain={g:+.1f}dB)"

            else:
                # 5 spotless V2 Flow clips (S02-C08, S04-C03, S04-C05, S08-C08, S17-C06)
                g = compute_v3_gain(lufs, tp, is_dlg, is_loud_amb)
                if cid == "S17-C06":
                    # Blend gentle morning room floor so no silence dip
                    fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                          f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=-2dB[bed];"
                          f"[a0][bed]amix=inputs=2:duration=first:normalize=0,"
                          f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                    run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["kitchen_day"],
                         "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]",
                         *VENC, *AENC, dst])
                else:
                    af = f"volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.02):.3f}:d=0.02"
                    run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf_std, "-af", af,
                         *VENC, *AENC, dst])
                action = f"v2_flow_verified (gain={g:+.1f}dB)"

        # --- 2. 2 PLOT-CLUE OVERLAYS (S03-C04 delayed reveal 5.4..9.6s, S05-C03 clean 1.2..9.0s) ---
        elif cid in RAW_OVERLAY_SOURCES and not is_reprise:
            src = RAW_OVERLAY_SOURCES[cid]
            dur = probe_dur(src)
            ov_png = render_v3_overlay_png(cid)
            t_in, t_out = (5.40, dur - 0.40) if cid == "S03-C04" else (1.20, dur - 1.00)
            fc_v = (f"[0:v]{vf_std}[base];"
                    f"[1:v]format=rgba,fade=t=in:st={t_in:.2f}:d=0.35:alpha=1,"
                    f"fade=t=out:st={t_out - 0.35:.2f}:d=0.35:alpha=1[ov];"
                    f"[base][ov]overlay=0:0:shortest=1[v]")
            if cid == "S03-C04":
                af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02"
                run(["ffmpeg", "-y", "-loglevel", "error",
                     "-i", src, "-loop", "1", "-t", f"{dur:.3f}", "-i", ov_png, "-i", beds["kitchen_day"],
                     "-filter_complex", fc_v, "-map", "[v]", "-map", "2:a:0", "-af", af, "-shortest",
                     *VENC, *AENC, dst])
                action = "overlay_v3_timed (5.4->9.6s) + kitchen_day(-34 LUFS)"
            else:
                lufs, tp, _, _ = measure_lufs(src)
                g = compute_v3_gain(lufs, tp, False)
                fc = (fc_v + f";[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                      f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                      f"[a0][bed]amix=inputs=2:duration=first:normalize=0,"
                      f"afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                run(["ffmpeg", "-y", "-loglevel", "error",
                     "-i", src, "-loop", "1", "-t", f"{dur:.3f}", "-i", ov_png, "-i", beds["villa_night"],
                     "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-shortest",
                     *VENC, *AENC, dst])
                action = "overlay_v3 + villa_night(-34.5 LUFS)"

        # --- 3. S04-C12: FIX 6px VERTICAL EDGE BORDER + 0.80s CHAIR BUMP ---
        elif cid == "S04-C12":
            raw_dur = probe_dur(v1_fp)
            dur = raw_dur - 0.80
            lufs, tp, _, _ = measure_lufs(v1_fp)
            g = compute_v3_gain(lufs, tp, True)
            vf = f"crop=1256:706:12:7,scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1"
            af = f"volume={g:.2f}dB,afade=t=in:d=0.04,afade=t=out:st={dur - 0.02:.3f}:d=0.02"
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.80", "-i", v1_fp,
                 "-vf", vf, "-af", af, *VENC, *AENC, dst])
            action = f"crop_6px_border + trim_start(0.80s) + gain={g:+.1f}dB"

        # --- 4. HEAD/TAIL MUSIC-STING & ARTIFACT SURGICAL CLEANS (9 existing clips) ---
        elif cid in HEAD_TAIL_CLEAN and not is_reprise:
            bkey, ks, ke, fd = HEAD_TAIL_CLEAN[cid]
            dur = probe_dur(v1_fp)
            lufs, tp, _, _ = measure_lufs(v1_fp)
            g = compute_v3_gain(lufs, tp, is_dlg, is_loud_amb=(cid == "S14-C03"))
            fc = build_head_tail_clean_fc(dur, g, ks, ke, fd)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]",
                 "-c:v", "copy", *AENC, "-shortest", dst])
            action = f"surgical_music_clean ({bkey}, keep={ks:.2f}..{ke or dur:.2f}s)"

        # --- 5. 30 NOISY/WIND-ROAR SILENT CLIPS -> CLEAN MATCHED CINEMA ROOM BEDS ---
        elif cid in SILENT_BED_REPLACE and not is_reprise:
            bkey = SILENT_BED_REPLACE[cid]
            dur = probe_dur(v1_fp)
            af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02"
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                 "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", af, *AENC, "-shortest", dst])
            action = f"clean_cinema_bed ({bkey})"

        # --- 6. SPECIAL FOLEY-PRESERVING SILENT REPAIRS ---
        elif cid == "S04-C15":
            dur = probe_dur(v1_fp)
            fc = build_head_tail_clean_fc(dur, -2.5, 0.0, 6.45, 0.30)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["dining_night"],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            action = "keep_clink_remove_moan (0..6.45s + dining_night)"

        elif cid == "S12-C03":
            # Keep Vy's mocking laugh (2.90..5.10s) denoised cleanly on villa_night!
            dur = probe_dur(v1_fp)
            fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,highpass=f=180,afftdn=nf=-24,volume=-1.5dB,"
                  f"volume='if(lt(t,2.65),0,if(lt(t,2.95),(t-2.65)/0.30,if(lt(t,5.05),1,if(lt(t,5.35),(5.35-t)/0.30,0))))':eval=frame[lg];"
                  f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                  f"[lg][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["villa_night"],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            action = "denoise_keep_mocking_laugh (2.9..5.1s + villa_night)"

        elif cid in ("S09-C08", "S12-C07", "S12-C08"):
            # Preserve real foley (door/tear-wipe, heels, kitchen drawer) while stripping highway hiss!
            dur = probe_dur(v1_fp)
            bkey = "bedroom_night" if cid == "S09-C08" else "villa_night"
            hp = 150 if cid == "S12-C07" else 130
            vol = -5.0 if cid == "S12-C08" else -4.0
            fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,highpass=f={hp},lowpass=f=5500,afftdn=nf=-25,volume={vol:.1f}dB[foley];"
                  f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                  f"[foley][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            action = f"denoise_foley_keep ({bkey})"

        elif cid == "S15-C10":
            # Keep Vy's raw soft sob (6.65..8.85s) cleanly on -33.5 LUFS ballroom_hush
            dur = probe_dur(v1_fp)
            fc = (f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                  f"[0:a]highpass=f=320,highpass=f=320,lowpass=f=4800,volume=+2.5dB,"
                  f"volume='if(between(t,6.65,8.85),1,0)':eval=frame,"
                  f"afade=t=in:st=6.65:d=0.25,afade=t=out:st=8.55:d=0.30[sob];"
                  f"[bed][sob]amix=inputs=2:duration=first:normalize=0,"
                  f"afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["ballroom_hush"],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            action = "keep_sob_clean_ballroom_hush (-33.5 LUFS)"

        elif cid == "S16-C09":
            # Clean receding corridor footsteps + -34.5 LUFS hallway_night (no V2 +14dB hiss!)
            dur = probe_dur(v1_fp)
            fc = (f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[st];"
                  f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[air];"
                  f"[st][air]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["hallway_steps"], "-i", beds["hallway_night"],
                 "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            action = "receding_steps + hallway_night(-34.5 LUFS)"

        # --- 7. PRECISION END TRIMS (S06-C06, S09-C05, S13-C06, S01-C02_S15rep, S01-C03_S15rep) ---
        elif full_cid in TRIM_END or cid in TRIM_END:
            tdur = TRIM_END.get(full_cid, TRIM_END.get(cid))
            lufs, tp, _, _ = measure_lufs(v1_fp)
            g = compute_v3_gain(lufs, tp, is_dlg, is_loud_amb)
            af = f"volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={tdur - 0.08:.3f}:d=0.08"
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-t", f"{tdur:.3f}",
                 "-vf", f"fps={FPS},setsar=1", "-af", af, *VENC, *AENC, dst])
            action = f"precision_trim ({tdur:.2f}s, gain={g:+.1f}dB)"

        # --- 8. ALL OTHER SPOTLESS CLIPS (lossless video copy + gentle cinema audio balance) ---
        else:
            dur = probe_dur(v1_fp)
            lufs, tp, _, _ = measure_lufs(v1_fp)
            g = compute_v3_gain(lufs, tp, is_dlg, is_loud_amb)
            eq = ""
            if cid == "S17-C04":
                g = min(g, -2.5)  # tame bright outdoor birds slightly
            elif cid == "S06-C04":
                g = min(g, 0.0)   # keep calm studio sigh natural
            elif cid in ("S06-C05", "S10-C01", "S11-C08", "S11-C13", "S16-C01", "S16-C04"):
                g = min(g, 0.5)
            elif cid == "S01-C04":
                g = min(g, 2.0)   # avoid +14dB overboost on champagne toast!

            # Add whisper-quiet -42 LUFS room air floor under quiet clips so 0 digital-zero silences
            if not is_dlg or lufs < -30.0:
                fc = (f"[0:a]{eq}volume={g:.2f}dB[a0];"
                      f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[air];"
                      f"[a0][air]amix=inputs=2:duration=first:normalize=0,"
                      f"afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.02):.3f}:d=0.02[a]")
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["ultra_air"],
                     "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
                action = f"keep_clean (gain={g:+.1f}dB + air_floor)"
            else:
                af = f"{eq}volume={g:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.02):.3f}:d=0.02"
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-c:v", "copy", "-af", af, *AENC, dst])
                action = f"keep_clean (gain={g:+.1f}dB)"

        adur = probe_dur(dst)
        scene_clips[eff_sc].append((full_cid, cid, dst, adur, action))
        if seq_idx % 25 == 0 or "v3_flow" in action or "surgical" in action or "crop" in action or "overlay" in action:
            print(f"  [{seq_idx:3d}/{len(raw_items)}] {full_cid:14s} ({adur:5.2f}s) | {action}")

    # --- STAGE 2: ASSEMBLE EACH OF THE 17 SCENES ---
    print("\nAssembling 17 individual scenes (lossless concat + opening/closing fades)...")
    scene_paths = {}
    scene_durs = {}
    for sc in range(1, 18):
        clist = scene_clips[sc]
        txt = os.path.join(SCENES_DIR, f"s{sc:02d}.txt")
        with open(txt, "w", encoding="utf-8") as f:
            for _, _, p, _, _ in clist:
                f.write(f"file '{p}'\n")
        s_raw = os.path.join(SCENES_DIR, f"scene_{sc:02d}_raw.mp4")
        s_out = os.path.join(SCENES_DIR, f"scene_{sc:02d}.mp4")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", txt,
             "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-video_track_timescale", "12288", *PCM_A, s_raw])
        sd = probe_dur(s_raw)
        if sc == 1:
            # Smooth cinema fade-in opening (0.50s)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", s_raw,
                 "-vf", "fade=t=in:st=0:d=0.50", "-af", "afade=t=in:st=0:d=0.40",
                 *VENC, *PCM_A, s_out])
            os.remove(s_raw)
        elif sc == 17:
            # Dignified cinema fade-out ending (0.90s, NO end text card!)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", s_raw,
                 "-vf", f"fade=t=out:st={sd - 0.90:.3f}:d=0.90",
                 "-af", f"afade=t=out:st={sd - 0.90:.3f}:d=0.90",
                 *VENC, *PCM_A, s_out])
            os.remove(s_raw)
        else:
            os.replace(s_raw, s_out)
        scene_paths[sc] = s_out
        scene_durs[sc] = probe_dur(s_out)
        print(f"  Scene {sc:02d}: {len(clist):2d} clips, dur={scene_durs[sc]:6.2f}s")

    # Compute exact V3 timeline accounting for exact xfade overlaps!
    v3_timeline = []
    v3_scene_ranges = {}
    sc_start = 0.0
    for sc in range(1, 18):
        c_cur = sc_start
        for full_cid, orig_cid, _, cdur, action in scene_clips[sc]:
            v3_timeline.append({
                "cid": full_cid, "orig_cid": orig_cid, "scene": sc,
                "start": round(c_cur, 3), "end": round(c_cur + cdur, 3), "dur": round(cdur, 3),
                "action": action
            })
            c_cur += cdur
        v3_scene_ranges[str(sc)] = [round(sc_start, 3), round(sc_start + scene_durs[sc], 3)]
        if sc < 17:
            _, tr_d = SCENE_TRANSITIONS[sc]
            sc_start = sc_start + scene_durs[sc] - tr_d

    # --- STAGE 3: JOIN 17 SCENES WITH TRUE `flow-lam-phim` XFADE + ACROSSFADE (IN 3 ACTS -> MASTER) ---
    print("\nJoining 17 scenes with flow-lam-phim xfade (fadeblack/fade) + acrossfade...")
    act_defs = [
        ("act1", [1, 2, 3, 4, 5]),
        ("act2", [6, 7, 8, 9, 10, 11]),
        ("act3", [12, 13, 14, 15, 16, 17]),
    ]
    act_paths = []
    for name, scs in act_defs:
        paths = [scene_paths[s] for s in scs]
        trs = [SCENE_TRANSITIONS[s] for s in scs[:-1]]
        ap = os.path.join(ACTS_DIR, f"{name}.mkv")
        join_with_xfade(paths, trs, ap, is_final_encode=False)
        act_paths.append(ap)
        print(f"  Built {name}: dur={probe_dur(ap):.2f}s")

    raw_master = os.path.join(ACTS_DIR, "raw_v3_master.mkv")
    act_trs = [SCENE_TRANSITIONS[5], SCENE_TRANSITIONS[11]]
    join_with_xfade(act_paths, act_trs, raw_master, is_final_encode=False)
    print(f"  Joined 3 Acts -> {raw_master} (dur={probe_dur(raw_master):.2f}s)")

    # --- STAGE 4: TRUE 2-PASS EBU R128 BROADCAST/CINEMA AUDIO MASTER ---
    print("\nRunning Pass 1 EBU R128 loudness analysis...")
    p1_i, p1_tp, p1_lra, p1_j = measure_lufs(raw_master)
    print(f"  Pass 1 Raw Master: I={p1_i:.2f} LUFS | LRA={p1_lra:.2f} LU | TP={p1_tp:.2f} dBFS")

    # Apply transparent 2-pass linear EBU R128 loudnorm + safety brickwall limiter (TP <= -1.5 dBFS!)
    ln_p2 = (
        f"loudnorm=I=-15.3:LRA=13.0:TP=-2.2:"
        f"measured_I={p1_j['input_i']}:measured_LRA={p1_j['input_lra']}:"
        f"measured_TP={p1_j['input_tp']}:measured_thresh={p1_j['input_thresh']}:"
        f"offset={p1_j['target_offset']}:linear=true:print_format=summary,"
        f"alimiter=limit=0.72:level=false"
    )
    print("Rendering Final V3 Master MP4 (Pass 2 EBU R128 + faststart)...")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw_master,
         *VENC_FINAL, "-af", ln_p2, *AENC, "-movflags", "+faststart", OUT_MP4])

    final_dur = probe_dur(OUT_MP4)
    fi, ftp, flra, _ = measure_lufs(OUT_MP4)
    json.dump({
        "total_dur": round(final_dur, 3),
        "clip_count": len(v3_timeline),
        "black_card_count": 0,
        "master_lufs": fi, "master_tp": ftp, "master_lra": flra,
        "scenes": v3_scene_ranges,
        "timeline": v3_timeline,
    }, open(os.path.join(V3_QC, "v3_timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # Clean giant intermediate MKVs to save disk space
    for fp in act_paths + [raw_master]:
        if os.path.exists(fp):
            os.remove(fp)

    print(f"\n=== DONE V3 MASTER ===")
    print(f"File: {OUT_MP4}")
    print(f"Duration: {final_dur:.3f}s ({int(final_dur // 60)}:{final_dur % 60:05.2f})")
    print(f"Audio: I={fi:.2f} LUFS | LRA={flra:.2f} LU | True Peak={ftp:.2f} dBFS")


if __name__ == "__main__":
    main()

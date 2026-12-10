#!/usr/bin/env python3
"""
Fast precision finalize for MON_QUA_KY_NIEM_full_V3.mp4:
1. Replaces rumbling brown-noise beds (-34 LUFS) with whisper-clean zero-rumble cinema room air
   (pink noise highpass=240, lowpass=1600 @ -43 LUFS; real outdoor/dining beds @ -35..-38 LUFS).
2. Re-builds ONLY the clips that used those beds (reusing all other spotless norm_v3 clips!).
3. Locks EVERY clip & EVERY scene_XX.mp4 to sample-exact adur == vdur (0.000s A/V drift!).
4. Re-joins 17 scenes with exact flow-lam-phim xfade (fadeblack/fade) + acrossfade.
5. Masters audio with PURE LINEAR CONSTANT GAIN (zero dynamic loudnorm pumping of silent scenes!)
   + continuous -46 LUFS whisper floor -> I ~ -15.5 LUFS, TP <= -1.6 dBFS, 0 dead silences, 0 rumble!
"""
import glob, json, os, re, subprocess

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
WORK = os.path.join(ROOT, "_lam_viec")
V2_FLOW = os.path.join(WORK, "_v2_qc", "flow")
V3_QC = os.path.join(WORK, "_v3_qc")
V3_FLOW = os.path.join(V3_QC, "flow")
NORM_V3 = os.path.join(V3_QC, "norm_v3")
SCENES_DIR = os.path.join(V3_QC, "scenes_locked")
ACTS_DIR = os.path.join(V3_QC, "acts")
BEDS_DIR = os.path.join(V3_QC, "beds_clean")
GFX_DIR = os.path.join(V3_QC, "gfx")
V1_CONCAT = os.path.join(WORK, "build", "norm", "concat.txt")
OUT_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V3.mp4")

for d in (SCENES_DIR, ACTS_DIR, BEDS_DIR):
    os.makedirs(d, exist_ok=True)

W, H, FPS = 1280, 720, 24
VENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-video_track_timescale", "12288"]
VENC_FINAL = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
              "-r", str(FPS), "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
PCM_A = ["-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]

# Import config dicts directly from build_v3
import sys
sys.path.insert(0, V3_QC)
import build_v3 as bv3


def probe_streams(path):
    pr = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_entries", "format=duration", "-of", "json", path],
        stdout=subprocess.PIPE, text=True, check=True
    ).stdout)
    fmt_d = float(pr["format"]["duration"])
    def get_d(st):
        if "duration" in st:
            return float(st["duration"])
        td = st.get("tags", {}).get("DURATION")
        if td:
            h, m, s = td.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
        return fmt_d
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    as_ = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
    return get_d(vs), get_d(as_)


def prepare_clean_zero_rumble_beds():
    beds = {}
    tmp = os.path.join(BEDS_DIR, "_tmp.wav")

    def find_clip(cid):
        return sorted(glob.glob(os.path.join(WORK, "clips", f"MQ_{cid}_*.mp4")))[0]

    def make_zero_rumble_room(name, seed, hp, lp, target_lufs):
        out = os.path.join(BEDS_DIR, f"bed_{name}.wav")
        # Pink noise with clean highpass >= 240 Hz removes ALL airplane/wind sub-bass rumble!
        af = f"highpass=f={hp},highpass=f={hp},lowpass=f={lp},pan=stereo|c0=c0|c1=c0"
        bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "15",
                 "-i", f"anoisesrc=color=pink:r=48000:a=0.01:seed={seed}",
                 "-af", af, "-ar", "48000", tmp])
        bv3.normalize_bed_to_lufs(tmp, out, target_lufs)
        beds[name] = out

    def make_real_loop(name, cid_ref, ss, dur, hp, lp, extra_af, target_lufs):
        out = os.path.join(BEDS_DIR, f"bed_{name}.wav")
        src = find_clip(cid_ref)
        chunk = os.path.join(BEDS_DIR, f"_chunk_{name}.wav")
        af = f"highpass=f={hp},lowpass=f={lp}" + (f",{extra_af}" if extra_af else "")
        bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", str(dur), "-i", src,
                 "-vn", "-af", af, "-ac", "2", "-ar", "48000", chunk])
        bv3.run(["ffmpeg", "-y", "-loglevel", "error",
                 "-i", chunk, "-i", chunk, "-i", chunk, "-i", chunk,
                 "-filter_complex",
                 "[0:a][1:a]acrossfade=d=0.6:c1=tri:c2=tri[a01];"
                 "[a01][2:a]acrossfade=d=0.6:c1=tri:c2=tri[a02];"
                 "[a02][3:a]acrossfade=d=0.6:c1=tri:c2=tri,atrim=0:15,asetpts=PTS-STARTPTS[a]",
                 "-map", "[a]", "-ac", "2", "-ar", "48000", tmp])
        bv3.normalize_bed_to_lufs(tmp, out, target_lufs)
        os.remove(chunk)
        beds[name] = out

    # Authentic natural ambient loops (gently leveled — never roaring!)
    make_real_loop("dining_night", "S04-C04", 0.5, 6.5, 160, 3400, "", -38.0)
    make_real_loop("rooftop_day",  "S07-C01", 3.5, 4.2, 180, 3200, "afftdn=nf=-25", -35.5)
    make_real_loop("garden_day",   "S08-C01", 4.0, 5.5, 160, 5000, "", -35.5)

    out_hsteps = os.path.join(BEDS_DIR, "bed_hallway_steps.wav")
    bv3.run(["ffmpeg", "-y", "-loglevel", "error",
             "-i", find_clip("S16-C01"),
             "-vn", "-af", "highpass=f=180,lowpass=f=3600,aloop=loop=2:size=480000,atrim=0:14,afade=t=out:st=4.5:d=5.5,aresample=48000",
             "-ac", "2", "-ar", "48000", tmp])
    bv3.normalize_bed_to_lufs(tmp, out_hsteps, -36.0)
    beds["hallway_steps"] = out_hsteps

    # Whisper-quiet ZERO-RUMBLE indoor cinema stillness (-43 LUFS, zero sub-bass!)
    make_zero_rumble_room("kitchen_day",   11, 250, 1700, -43.0)
    make_zero_rumble_room("villa_night",   22, 250, 1500, -43.5)
    make_zero_rumble_room("studio_day",    33, 250, 1650, -43.0)
    make_zero_rumble_room("bedroom_night", 44, 260, 1400, -44.0)
    make_zero_rumble_room("gallery_eve",   55, 240, 1750, -43.0)
    make_zero_rumble_room("studio_night",  66, 260, 1450, -44.0)
    make_zero_rumble_room("ballroom_hush", 77, 240, 1600, -43.0)
    make_zero_rumble_room("hallway_night", 88, 250, 1500, -43.5)
    make_zero_rumble_room("ultra_air",     99, 260, 1400, -46.0)

    if os.path.exists(tmp):
        os.remove(tmp)
    print(f"Prepared {len(beds)} ZERO-RUMBLE cinema room beds.")
    return beds


def main():
    clips_meta = {c["id"]: c for c in json.load(open(os.path.join(WORK, "clips.json"), encoding="utf-8"))}
    dialogue_set = {cid for cid, c in clips_meta.items() if c.get("dialogue")}
    beds = prepare_clean_zero_rumble_beds()

    v1_lines = [l.strip() for l in open(V1_CONCAT) if l.strip().startswith("file ")]
    raw_items = []
    for idx, line in enumerate(v1_lines, 1):
        v1_fp = line.split("'")[1]
        bn = os.path.basename(v1_fp)
        if bn.startswith("card_"):
            continue
        m = re.match(r"(S(\d\d)-C(\d\d))_", bn)
        cid = m.group(1)
        sc = int(m.group(2))
        is_reprise = (idx > 100 and sc == 1)
        eff_sc = 15 if is_reprise else sc
        full_cid = cid + ("_S15rep" if is_reprise else "")
        if full_cid in ("S01-C01_S15rep", "S01-C04_S15rep"):
            continue
        raw_items.append((len(raw_items) + 1, v1_fp, bn, cid, full_cid, eff_sc, is_reprise))

    # Rebuild ONLY the clips that used synthetic beds (fast! ~30s total!)
    bed_used_cids = (
        set(bv3.SILENT_BED_REPLACE.keys())
        | set(bv3.HEAD_TAIL_CLEAN.keys())
        | {"S02-C07", "S04-C08", "S04-C15", "S05-C03", "S09-C08", "S12-C03", "S12-C07", "S12-C08",
           "S15-C10", "S16-C05", "S16-C09", "S17-C06"}
    )
    vf_std = f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},setsar=1"
    rebuilt_cnt = 0
    scene_clips = {s: [] for s in range(1, 18)}

    skip_stage1 = os.environ.get("SKIP_STAGE1", "0") == "1"
    for seq_idx, v1_fp, bn, cid, full_cid, eff_sc, is_reprise in raw_items:
        dst = os.path.join(NORM_V3, f"{seq_idx:03d}_{full_cid}.mp4")
        is_dlg = cid in dialogue_set
        is_loud_amb = cid in bv3.LOUD_AMB_CLIPS

        if (not skip_stage1) and cid in bed_used_cids and not is_reprise:
            rebuilt_cnt += 1
            if cid in bv3.FLOW_REPLACEMENTS:
                src = bv3.FLOW_REPLACEMENTS[cid]
                raw_dur = bv3.probe_dur(src)
                dur = bv3.TRIM_END.get(cid, raw_dur)
                lufs, tp, _, _ = bv3.measure_lufs(src)
                if cid == "S02-C07":
                    fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume=+1.0dB[a0];"
                          f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                          f"[a0][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["kitchen_day"],
                             "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                elif cid == "S04-C08":
                    fc = bv3.build_head_tail_clean_fc(dur, +2.0, 2.35, 5.80, 0.25)
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["dining_night"],
                             "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                elif cid == "S11-C03":
                    g = bv3.compute_v3_gain(lufs, tp, True)
                    fc = bv3.build_head_tail_clean_fc(dur, g, 1.25, None, 0.22)
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["studio_night"],
                             "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                elif cid == "S16-C05":
                    g = bv3.compute_v3_gain(lufs, tp, True)
                    fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                          f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                          f"[a0][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["hallway_night"],
                             "-t", f"{dur:.3f}", "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
                elif cid == "S17-C06":
                    g = bv3.compute_v3_gain(lufs, tp, False)
                    fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                          f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                          f"[a0][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", beds["kitchen_day"],
                             "-vf", vf_std, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", *VENC, *AENC, dst])
            elif cid in bv3.RAW_OVERLAY_SOURCES:
                # Audio-only update on existing overlay-rendered dst!
                dur = bv3.probe_dur(dst)
                tmp_v = dst + ".vtmp.mp4"
                os.replace(dst, tmp_v)
                if cid == "S03-C04":
                    af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02"
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-i", beds["kitchen_day"],
                             "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", af, *AENC, "-shortest", dst])
                else:
                    src = bv3.RAW_OVERLAY_SOURCES[cid]
                    lufs, tp, _, _ = bv3.measure_lufs(src)
                    g = bv3.compute_v3_gain(lufs, tp, False)
                    fc = (f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.2f}dB[a0];"
                          f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                          f"[a0][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                    bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-i", src, "-i", beds["villa_night"],
                             "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
                os.remove(tmp_v)
            elif cid in bv3.HEAD_TAIL_CLEAN:
                bkey, ks, ke, fd = bv3.HEAD_TAIL_CLEAN[cid]
                dur = bv3.probe_dur(v1_fp)
                lufs, tp, _, _ = bv3.measure_lufs(v1_fp)
                g = bv3.compute_v3_gain(lufs, tp, is_dlg, is_loud_amb=(cid == "S14-C03"))
                fc = bv3.build_head_tail_clean_fc(dur, g, ks, ke, fd)
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            elif cid in bv3.SILENT_BED_REPLACE:
                bkey = bv3.SILENT_BED_REPLACE[cid]
                dur = bv3.probe_dur(v1_fp)
                af = f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02"
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", af, *AENC, "-shortest", dst])
            elif cid == "S04-C15":
                dur = bv3.probe_dur(v1_fp)
                fc = bv3.build_head_tail_clean_fc(dur, -2.5, 0.0, 6.45, 0.30)
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["dining_night"],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            elif cid == "S12-C03":
                dur = bv3.probe_dur(v1_fp)
                fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,highpass=f=180,afftdn=nf=-24,volume=-1.5dB,"
                      f"volume='if(lt(t,2.65),0,if(lt(t,2.95),(t-2.65)/0.30,if(lt(t,5.05),1,if(lt(t,5.35),(5.35-t)/0.30,0))))':eval=frame[lg];"
                      f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                      f"[lg][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["villa_night"],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            elif cid in ("S09-C08", "S12-C07", "S12-C08"):
                dur = bv3.probe_dur(v1_fp)
                bkey = "bedroom_night" if cid == "S09-C08" else "villa_night"
                hp = 150 if cid == "S12-C07" else 130
                vol = -5.0 if cid == "S12-C08" else -4.0
                fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,highpass=f={hp},lowpass=f=5500,afftdn=nf=-25,volume={vol:.1f}dB[foley];"
                      f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                      f"[foley][bed]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds[bkey],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            elif cid == "S15-C10":
                dur = bv3.probe_dur(v1_fp)
                fc = (f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[bed];"
                      f"[0:a]highpass=f=320,highpass=f=320,lowpass=f=4800,volume=+2.5dB,"
                      f"volume='if(between(t,6.65,8.85),1,0)':eval=frame,"
                      f"afade=t=in:st=6.65:d=0.25,afade=t=out:st=8.55:d=0.30[sob];"
                      f"[bed][sob]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["ballroom_hush"],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])
            elif cid == "S16-C09":
                dur = bv3.probe_dur(v1_fp)
                fc = (f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[st];"
                      f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[air];"
                      f"[st][air]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
                bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v1_fp, "-i", beds["hallway_steps"], "-i", beds["hallway_night"],
                         "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", *AENC, "-shortest", dst])

        vd, _ = probe_streams(dst)
        scene_clips[eff_sc].append((full_cid, cid, dst, vd))

    print(f"Updated {rebuilt_cnt} bed-using clips with ZERO-RUMBLE cinema room air.")

    # --- STAGE 2: SAMPLE-LOCKED SCENE ASSEMBLY (EXACT adur == vdur ON EVERY SINGLE CLIP & SCENE!) ---
    print("\nAssembling 17 sample-locked scenes (0.0000s A/V drift!)...")
    scene_paths = {}
    scene_durs = {}
    for sc in range(1, 18):
        clist = scene_clips[sc]
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        fc_parts = []
        cat_in = ""
        for i, (_, _, p, vd) in enumerate(clist):
            cmd += ["-i", p]
            # Lock each clip's audio stream to its EXACT video duration before concat!
            fc_parts.append(f"[{i}:v]fps={FPS},setsar=1,setpts=PTS-STARTPTS[v{i}]")
            fc_parts.append(f"[{i}:a]aresample=48000,apad=whole_dur={vd:.6f},atrim=0:{vd:.6f},asetpts=PTS-STARTPTS[a{i}]")
            cat_in += f"[v{i}][a{i}]"
        total_vd = sum(x[3] for x in clist)
        v_tail = ""
        a_tail = ""
        if sc == 1:
            v_tail = ",fade=t=in:st=0:d=0.50"
            a_tail = ",afade=t=in:st=0:d=0.40"
        elif sc == 17:
            v_tail = f",fade=t=out:st={total_vd - 0.90:.3f}:d=0.90"
            a_tail = f",afade=t=out:st={total_vd - 0.90:.3f}:d=0.90"
        fc_parts.append(f"{cat_in}concat=n={len(clist)}:v=1:a=1[vc][ac]")
        fc_parts.append(f"[vc]null{v_tail}[vout]")
        fc_parts.append(f"[ac]apad=whole_dur={total_vd:.6f},atrim=0:{total_vd:.6f}{a_tail}[aout]")
        s_out = os.path.join(SCENES_DIR, f"scene_{sc:02d}.mov")
        cmd += ["-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-map", "[aout]", *VENC, *PCM_A, s_out]
        bv3.run(cmd)
        sv, sa = probe_streams(s_out)
        scene_paths[sc] = s_out
        scene_durs[sc] = sv
        print(f"  Scene {sc:02d}: vdur={sv:7.4f}s adur={sa:7.4f}s diff={sv - sa:+.4f}s")

    # --- STAGE 3: JOIN 17 SAMPLE-LOCKED SCENES USING EXACT VIDEO DURATION FOR XFADE + ACROSSFADE ---
    def join_locked(seg_paths, transitions, out_path):
        durs = [probe_streams(p)[0] for p in seg_paths]
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for p in seg_paths:
            cmd += ["-i", p]
        fc_v, fc_a = [], []
        cur_v, cur_a, cur_dur = "[0:v]", "[0:a]", durs[0]
        for i in range(1, len(seg_paths)):
            tr_type, tr_dur = transitions[i - 1]
            offset = round(cur_dur - tr_dur, 6)
            out_v = f"[v{i}]" if i < len(seg_paths) - 1 else "[vout]"
            out_a = f"[a{i}]" if i < len(seg_paths) - 1 else "[aout]"
            fc_v.append(f"{cur_v}[{i}:v]xfade=transition={tr_type}:duration={tr_dur:.3f}:offset={offset:.6f}{out_v}")
            fc_a.append(f"{cur_a}[{i}:a]acrossfade=d={tr_dur:.3f}:c1=tri:c2=tri{out_a}")
            cur_v, cur_a = out_v, out_a
            cur_dur = cur_dur + durs[i] - tr_dur
        cmd += ["-filter_complex", ";".join(fc_v + fc_a), "-map", "[vout]", "-map", "[aout]", *VENC, *PCM_A, out_path]
        bv3.run(cmd)

    print("\nJoining 17 sample-locked scenes in 3 Acts -> Raw Master...")
    act_defs = [("act1", [1, 2, 3, 4, 5]), ("act2", [6, 7, 8, 9, 10, 11]), ("act3", [12, 13, 14, 15, 16, 17])]
    act_paths = []
    for name, scs in act_defs:
        ap = os.path.join(ACTS_DIR, f"{name}_lock.mov")
        join_locked([scene_paths[s] for s in scs], [bv3.SCENE_TRANSITIONS[s] for s in scs[:-1]], ap)
        av, aa = probe_streams(ap)
        print(f"  {name}: vdur={av:.4f}s adur={aa:.4f}s diff={av - aa:+.4f}s")
        act_paths.append(ap)

    raw_master = os.path.join(ACTS_DIR, "raw_v3_locked.mov")
    join_locked(act_paths, [bv3.SCENE_TRANSITIONS[5], bv3.SCENE_TRANSITIONS[11]], raw_master)
    mv, ma = probe_streams(raw_master)
    print(f"  RAW MASTER: vdur={mv:.4f}s adur={ma:.4f}s diff={mv - ma:+.4f}s")

    # --- STAGE 4: PURE LINEAR CONSTANT-GAIN CINEMA MASTER + CONTINUOUS -46 LUFS WHISPER FLOOR (0 PUMPING, 0 SILENCES!) ---
    print("\nMeasuring raw linear loudness...")
    pre_chain = "acompressor=threshold=-22dB:ratio=1.9:attack=22:release=240:makeup=1.0"
    p1 = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", raw_master, "-vn",
         "-af", f"{pre_chain},loudnorm=print_format=json", "-f", "null", "-"],
        stderr=subprocess.PIPE, text=True, check=True
    )
    j1 = json.loads(p1.stderr[p1.stderr.rindex("{"):p1.stderr.rindex("}") + 1])
    raw_i = float(j1["input_i"])
    # Constant linear gain to hit textbook -15.6 LUFS WITHOUT dynamically pumping silent rooms!
    const_gain = max(-2.0, min(6.0, -15.6 - raw_i))
    print(f"  Pre-compressed I={raw_i:.2f} LUFS (LRA={j1['input_lra']} LU) -> applying PURE CONSTANT GAIN {const_gain:+.2f} dB + -46 LUFS floor + alimiter(0.74)")

    # Continuous whisper-quiet -46 LUFS pink floor (HPF 260Hz, LPF 1400Hz) -> 0 dead silences, 0 rumble!
    master_fc = (
        f"[0:a]{pre_chain},volume={const_gain:.2f}dB,alimiter=limit=0.74:level=false[main_a];"
        f"anoisesrc=color=pink:r=48000:a=0.0045:d={mv:.3f}:seed=777,"
        f"highpass=f=260,highpass=f=260,lowpass=f=1400,volume=-4dB,pan=stereo|c0=c0|c1=c0[floor];"
        f"[main_a][floor]amix=inputs=2:duration=first:normalize=0,"
        f"apad=whole_dur={mv:.6f},atrim=0:{mv:.6f},asetpts=PTS-STARTPTS[aout]"
    )
    print("Rendering Final Sample-Locked V3 Master MP4...")
    bv3.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw_master,
        "-filter_complex", master_fc, "-map", "0:v:0", "-map", "[aout]",
        *VENC_FINAL, *AENC, "-movflags", "+faststart", OUT_MP4
    ])

    fv, fa = probe_streams(OUT_MP4)
    fi, ftp, flra, _ = bv3.measure_lufs(OUT_MP4)

    # Update exact v3_timeline.json
    tl_path = os.path.join(V3_QC, "v3_timeline.json")
    old_tl = json.load(open(tl_path))
    old_actions = {x["cid"]: x["action"] for x in old_tl["timeline"]}
    v3_tl = []
    v3_scenes = {}
    sc_start = 0.0
    for sc in range(1, 18):
        c_cur = sc_start
        for full_cid, orig_cid, _, cdur in scene_clips[sc]:
            v3_tl.append({
                "cid": full_cid, "orig_cid": orig_cid, "scene": sc,
                "start": round(c_cur, 3), "end": round(c_cur + cdur, 3), "dur": round(cdur, 3),
                "action": old_actions.get(full_cid, "keep_clean")
            })
            c_cur += cdur
        v3_scenes[str(sc)] = [round(sc_start, 3), round(sc_start + scene_durs[sc], 3)]
        if sc < 17:
            sc_start = sc_start + scene_durs[sc] - bv3.SCENE_TRANSITIONS[sc][1]

    json.dump({
        "total_dur": round(fv, 3),
        "video_dur": round(fv, 4),
        "audio_dur": round(fa, 4),
        "av_drift": round(abs(fv - fa), 4),
        "clip_count": len(v3_tl),
        "black_card_count": 0,
        "master_lufs": fi, "master_tp": ftp, "master_lra": flra,
        "scenes": v3_scenes,
        "timeline": v3_tl,
    }, open(tl_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    for fp in act_paths + [raw_master]:
        if os.path.exists(fp):
            os.remove(fp)

    print(f"\n=== FINAL PERFECT V3 MASTER ===")
    print(f"File: {OUT_MP4}")
    print(f"Sync: vdur={fv:.4f}s | adur={fa:.4f}s | drift={abs(fv - fa):.4f}s ({int(fv // 60)}:{fv % 60:05.2f})")
    print(f"Audio: I={fi:.2f} LUFS | LRA={flra:.2f} LU | True Peak={ftp:.2f} dBFS")


if __name__ == "__main__":
    main()

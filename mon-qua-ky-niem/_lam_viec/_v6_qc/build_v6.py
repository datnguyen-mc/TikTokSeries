#!/usr/bin/env python3
"""
Build & Master MON_QUA_KY_NIEM_full_V6.mp4 (10/10 Director's Final Cut):
- Preserves V1, V2, V3, V4, and V5 completely untouched!
- Eliminates ALL remaining 4 Mức 1 items + Studio/Dining tone mismatches spotted in the ±5s V5 Cut-by-Cut Audit:
  1. S11-C08 [V6 FLOW] — BOTH Minh (left) and lawyer Khang (right) stay seated at flat table with house model (fixes Cut #106).
  2. S17-C02 [V6 FLOW] — Strict SINGLE white marble island with Minh, Ly, Bà Lan & verbatim Southern VN dialogue (fixes Cut #160).
  3. S03-C07 [V6 FLOW] — Bright sunlit single island with built-in FRONT white drawer matching S03-C06 & S12-C08 (fixes Cut #021/#022).
  4. S13-C03 [V6 AUDIO] — Seamless ballroom crowd bed (-29 LUFS, extracted from pure S13-C04) mixed under dialogue (fixes Cut #123/#124 -27.7 dB drop).
  5. S06-C02/C04/C05 [V6 GRADE+TRIM] — Warm studio wall color match + trim_start(1.80s on C02, 3.30s on C04) eliminating repeated hands-on-face gesture.
  6. S04-C13 [V6 GRADE] — Gentle warm shadow exposure lift matching S04-C12/C14 candlelit villa dining mood.
- Reuses all 11 already-spotless sample-locked .mov scenes (01, 02, 05, 07, 08, 09, 10, 12, 14, 15, 16) and rebuilds ONLY the 6 upgraded scenes (03, 04, 06, 11, 13, 17)!
- Joins 17 scenes in 3 Acts with exact flow-lam-phim xfade/acrossfade + pure linear constant-gain cinema master (0.0000s drift, ~ -16.0 LUFS, TP <= -1.5 dBFS).
"""
import json, os, re, subprocess, sys

ROOT = "/Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem"
WORK = os.path.join(ROOT, "_lam_viec")
V3_QC = os.path.join(WORK, "_v3_qc")
V3_NORM = os.path.join(V3_QC, "norm_v3")
BEDS_DIR = os.path.join(V3_QC, "beds_clean")
V1_CONCAT = os.path.join(WORK, "build", "norm", "concat.txt")

V4_QC = os.path.join(WORK, "_v4_qc")
V4_NORM = os.path.join(V4_QC, "norm_v4")
V4_SCENES = os.path.join(V4_QC, "scenes_locked")

V5_QC = os.path.join(WORK, "_v5_qc")
V5_FLOW = os.path.join(V5_QC, "flow")
V5_NORM = os.path.join(V5_QC, "norm_v5")
V5_SCENES = os.path.join(V5_QC, "scenes_locked")

V6_QC = os.path.join(WORK, "_v6_qc")
V6_FLOW = os.path.join(V6_QC, "flow")
V6_NORM = os.path.join(V6_QC, "norm_v6")
V6_SCENES = os.path.join(V6_QC, "scenes_locked")
V6_ACTS = os.path.join(V6_QC, "acts")
OUT_MP4 = os.path.join(ROOT, "phim", "full", "MON_QUA_KY_NIEM_full_V6.mp4")

for d in (V6_FLOW, V6_NORM, V6_SCENES, V6_ACTS):
    os.makedirs(d, exist_ok=True)

sys.path.insert(0, V3_QC)
sys.path.insert(0, V5_QC)
import build_v3 as bv3
import finalize_v3_perfect as fvp
import build_v5 as bv5

W, H, FPS = 1280, 720, 24
VENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-video_track_timescale", "12288"]
VENC_FINAL = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
              "-r", str(FPS), "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
PCM_A = ["-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]

S06_WARM_GRADE = "eq=brightness=-0.04:contrast=1.05:saturation=0.94,colorbalance=rs=0.05:gs=0.01:bs=-0.06"
S04_LIFT_GRADE = "eq=brightness=0.045:gamma=1.10"
BALLROOM_MURMUR_SRC = os.path.join(V5_FLOW, "ACCEPTED_S13-C04.mp4")

V6_FLOW_SPECS = {
    "S03-C07": {"mode": "silent_mix", "bed": "kitchen_day", "boost": 3.5, "hp": 120,
                "desc": "v6_flow (Bright sunlit single island, front built-in white drawer matching S03-C06 & S12-C08)"},
    "S11-C08": {"mode": "silent_mix", "bed": "studio_night", "boost": 4.5, "hp": 100,
                "desc": "v6_flow (BOTH Minh left & Khang right STAY SEATED at flat table + house model, red envelope)"},
    "S17-C02": {"mode": "dialogue",
                "desc": "v6_flow (STRICT single white marble island + 3 plates, Minh/Ly/Bà Lan verbatim Southern VN)"},
}

TOUCHED_SCENES = {3, 4, 6, 11, 13, 17}


def main():
    # Verify all 3 accepted V6 Flow clips + ballroom murmur source exist
    missing = [os.path.join(V6_FLOW, f"ACCEPTED_{c}.mp4") for c in V6_FLOW_SPECS
               if not os.path.exists(os.path.join(V6_FLOW, f"ACCEPTED_{c}.mp4"))]
    if not os.path.exists(BALLROOM_MURMUR_SRC):
        missing.append(BALLROOM_MURMUR_SRC)
    if missing:
        raise FileNotFoundError("Missing required V6 inputs:\n  " + "\n  ".join(missing))
    print(f"Verified all {len(V6_FLOW_SPECS)}/3 accepted V6 Flow clips + ballroom murmur source present!")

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

    vf_base = f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},setsar=1"
    scene_clips = {s: [] for s in range(1, 18)}
    v6_actions = {}

    for seq_idx, v1_fp, bn, cid, full_cid, eff_sc, is_reprise in raw_items:
        v3_clip = os.path.join(V3_NORM, f"{seq_idx:03d}_{full_cid}.mp4")
        v4_clip = os.path.join(V4_NORM, f"{seq_idx:03d}_{full_cid}.mp4")
        v5_clip = os.path.join(V5_NORM, f"{seq_idx:03d}_{full_cid}.mp4")
        v6_clip = os.path.join(V6_NORM, f"{seq_idx:03d}_{full_cid}.mp4")

        def best_prev():
            if os.path.exists(v5_clip):
                return v5_clip
            if os.path.exists(v4_clip):
                return v4_clip
            return v3_clip

        # 1. 3 NEW V6 Google Flow Clips (S03-C07, S11-C08, S17-C02)
        if (not is_reprise) and cid in V6_FLOW_SPECS:
            src = os.path.join(V6_FLOW, f"ACCEPTED_{cid}.mp4")
            tdur, note = bv5.process_flow_clip(src, v6_clip, V6_FLOW_SPECS[cid], vf_base)
            use_path = v6_clip
            v6_actions[full_cid] = note
            print(f"  [FLOW ] {full_cid:10s} ({tdur:5.2f}s) | {note}")

        # 2. S04-C13 Gentle Warm Shadow Lift (fixes lumaΔ +40 into S04-C14)
        elif (not is_reprise) and cid == "S04-C13":
            bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v5_clip,
                     "-vf", f"{S04_LIFT_GRADE},{vf_base}", "-c:a", "copy", *VENC, v6_clip])
            use_path = v6_clip
            v6_actions[full_cid] = "v6_grade (gentle shadow exposure lift matching S04-C12/C14 candlelit dining)"
            print(f"  [GRADE] {full_cid:10s} | {v6_actions[full_cid]}")

        # 3. Scene 06 Warm Studio Wall Match + Eliminate Repeated Forehead Gestures (S06-C02, C04, C05)
        elif (not is_reprise) and cid in ("S06-C02", "S06-C04", "S06-C05"):
            src = os.path.join(V5_FLOW, f"ACCEPTED_{cid}.mp4")
            spec = dict(bv5.V5_FLOW_SPECS[cid])
            if cid == "S06-C02":
                spec["trim_start"] = 1.80
                spec["desc"] = "v6_polish (warm studio grade + trim_start=1.80s removes repeated hands-on-face)"
            elif cid == "S06-C04":
                spec["trim_start"] = 3.30
                spec["boost"] = 4.5
                spec["desc"] = "v6_polish (warm studio grade + trim_start=3.30s starts cleanly on resolute sigh)"
            else:
                spec["desc"] = "v6_polish (warm studio grade matching S06-C01/C03/C06/C07 + standing phone pickup)"
            tdur, note = bv5.process_flow_clip(src, v6_clip, spec, f"{S06_WARM_GRADE},{vf_base}")
            use_path = v6_clip
            v6_actions[full_cid] = note
            print(f"  [GRADE] {full_cid:10s} ({tdur:5.2f}s) | {note}")

        # 4. S13-C03 Seamless Ballroom Crowd Bed Mix (fixes Cut #123/#124 -27.7 dB dry ambience hole!)
        elif (not is_reprise) and cid == "S13-C03":
            src_clip = best_prev()
            dur = bv3.probe_dur(src_clip)
            mlufs, mtp, _, _ = bv3.measure_lufs(BALLROOM_MURMUR_SRC)
            # Place pure gala murmur softly at -29.0 LUFS beneath crystal-clear dialogue
            mg = max(-10.0, min(12.0, -29.0 - mlufs))
            mg = min(mg, -6.0 - mtp)
            fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[dlg];"
                  f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,highpass=f=120,lowpass=f=3200,volume={mg:.2f}dB,"
                  f"afade=t=in:d=0.04,afade=t=out:st={dur - 0.04:.3f}:d=0.04[amb];"
                  f"[dlg][amb]amix=inputs=2:duration=first:normalize=0,"
                  f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[a]")
            bv3.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src_clip, "-i", BALLROOM_MURMUR_SRC,
                     "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]",
                     "-c:v", "copy", *AENC, v6_clip])
            use_path = v6_clip
            v6_actions[full_cid] = f"v6_audio (continuous ballroom murmur -29 LUFS [mg={mg:+.1f}dB] fixes S13-C02->C03->C04 dry drop)"
            print(f"  [AUDIO] {full_cid:10s} ({dur:5.2f}s) | {v6_actions[full_cid]}")

        else:
            use_path = best_prev()

        vd, _ = fvp.probe_streams(use_path)
        scene_clips[eff_sc].append((full_cid, cid, use_path, vd))

    # --- STAGE 2: REBUILD ONLY 6 TOUCHED SCENES (REUSE 11 SPOTLESS LOCKED SCENES!) ---
    print("\nBuilding 6 V6 sample-locked scenes (reusing 11 spotless V5/V4 scenes)...")
    scene_paths = {}
    scene_durs = {}
    for sc in range(1, 18):
        if sc not in TOUCHED_SCENES:
            s_out = os.path.join(V4_SCENES if sc == 10 else V5_SCENES, f"scene_{sc:02d}.mov")
        else:
            s_out = os.path.join(V6_SCENES, f"scene_{sc:02d}.mov")
            clist = scene_clips[sc]
            cmd = ["ffmpeg", "-y", "-loglevel", "error"]
            fc_parts = []
            cat_in = ""
            for i, (_, _, p, vd) in enumerate(clist):
                cmd += ["-i", p]
                fc_parts.append(f"[{i}:v]fps={FPS},setsar=1,setpts=PTS-STARTPTS[v{i}]")
                fc_parts.append(f"[{i}:a]aresample=48000,apad=whole_dur={vd:.6f},atrim=0:{vd:.6f},asetpts=PTS-STARTPTS[a{i}]")
                cat_in += f"[v{i}][a{i}]"
            total_vd = sum(x[3] for x in clist)
            v_fx = f",fade=t=out:st={total_vd - 0.90:.3f}:d=0.90" if sc == 17 else ""
            a_fx = f",afade=t=out:st={total_vd - 0.80:.3f}:d=0.80" if sc == 17 else ""
            fc_parts.append(f"{cat_in}concat=n={len(clist)}:v=1:a=1[vc][ac]")
            fc_parts.append(f"[vc]null{v_fx}[vout]")
            fc_parts.append(f"[ac]apad=whole_dur={total_vd:.6f},atrim=0:{total_vd:.6f}{a_fx}[aout]")
            cmd += ["-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-map", "[aout]", *VENC, *PCM_A, s_out]
            bv3.run(cmd)
        sv, sa = fvp.probe_streams(s_out)
        scene_paths[sc] = s_out
        scene_durs[sc] = sv
        tag = "REBUILT" if sc in TOUCHED_SCENES else "REUSED "
        print(f"  Scene {sc:02d} [{tag}]: vdur={sv:7.4f}s adur={sa:7.4f}s diff={sv - sa:+.4f}s")

    # --- STAGE 3: JOIN 17 SCENES IN 3 ACTS -> RAW MASTER -> SINGLE-PASS PURE LINEAR MASTER ---
    def join_locked(seg_paths, transitions, out_path):
        durs = [fvp.probe_streams(p)[0] for p in seg_paths]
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

    print("\nJoining 3 Acts -> Raw Master...")
    act_defs = [("act1", [1, 2, 3, 4, 5]), ("act2", [6, 7, 8, 9, 10, 11]), ("act3", [12, 13, 14, 15, 16, 17])]
    act_paths = []
    for name, scs in act_defs:
        ap = os.path.join(V6_ACTS, f"{name}_v6.mov")
        join_locked([scene_paths[s] for s in scs], [bv3.SCENE_TRANSITIONS[s] for s in scs[:-1]], ap)
        av, aa = fvp.probe_streams(ap)
        print(f"  {name}: vdur={av:.4f}s adur={aa:.4f}s diff={av - aa:+.4f}s")
        act_paths.append(ap)

    raw_master = os.path.join(V6_ACTS, "raw_v6_master.mov")
    join_locked(act_paths, [bv3.SCENE_TRANSITIONS[5], bv3.SCENE_TRANSITIONS[11]], raw_master)
    mv, ma = fvp.probe_streams(raw_master)
    print(f"  RAW MASTER: vdur={mv:.4f}s adur={ma:.4f}s diff={mv - ma:+.4f}s")

    pre_chain = "acompressor=threshold=-21dB:ratio=2.0:attack=20:release=220:makeup=1.0"
    p1 = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", raw_master, "-vn",
         "-af", f"{pre_chain},loudnorm=print_format=json", "-f", "null", "-"],
        stderr=subprocess.PIPE, text=True, check=True
    )
    j1 = json.loads(p1.stderr[p1.stderr.rindex("{"):p1.stderr.rindex("}") + 1])
    raw_i = float(j1["input_i"])
    const_gain = max(0.0, min(10.0, -15.4 - raw_i))
    print(f"\nPre-compressed I={raw_i:.2f} LUFS -> applying PURE CONSTANT GAIN {const_gain:+.2f} dB + -46.5 dBFS zero-rumble floor + alimiter(0.66)")

    master_fc = (
        f"[0:a]{pre_chain},volume={const_gain:.2f}dB,alimiter=limit=0.66:attack=3:release=50:level=false[m];"
        f"anoisesrc=color=pink:r=48000:a=0.011:d={mv:.3f}:seed=808,"
        f"highpass=f=260,highpass=f=260,lowpass=f=1400,pan=stereo|c0=c0|c1=c0[fl];"
        f"[m][fl]amix=inputs=2:duration=first:normalize=0,"
        f"alimiter=limit=0.66:attack=3:release=50:level=false,"
        f"apad=whole_dur={mv:.6f},atrim=0:{mv:.6f},asetpts=PTS-STARTPTS[aout]"
    )
    print("Rendering Final MON_QUA_KY_NIEM_full_V6.mp4...")
    bv3.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw_master,
        "-filter_complex", master_fc, "-map", "0:v:0", "-map", "[aout]",
        *VENC_FINAL, *AENC, "-movflags", "+faststart", OUT_MP4
    ])

    for fp in act_paths + [raw_master]:
        if os.path.exists(fp):
            os.remove(fp)

    # --- STAGE 4: FULL FORENSIC VERIFICATION ---
    fv, fa = fvp.probe_streams(OUT_MP4)
    fi, ftp, flra, _ = bv3.measure_lufs(OUT_MP4)
    p = subprocess.run([
        "ffmpeg", "-hide_banner", "-v", "info", "-i", OUT_MP4,
        "-vf", "blackdetect=d=0.45:pix_th=0.05,freezedetect=n=0.001:d=2.0",
        "-af", "silencedetect=n=-52dB:d=0.45", "-f", "null", "-"
    ], stderr=subprocess.PIPE, text=True)
    blacks = [l for l in p.stderr.splitlines() if "black_start:" in l]
    freezes = [l for l in p.stderr.splitlines() if "freeze_start:" in l]
    silences = [l for l in p.stderr.splitlines() if "silence_start:" in l]
    errs = [l for l in p.stderr.splitlines() if "Error" in l or "Invalid" in l or "corrupt" in l]

    old_tl = json.load(open(os.path.join(V5_QC, "v5_timeline.json")))
    old_actions = {x["cid"]: x["action"] for x in old_tl["timeline"]}
    old_actions.update(v6_actions)
    v6_tl = []
    v6_scenes = {}
    sc_start = 0.0
    for sc in range(1, 18):
        c_cur = sc_start
        for full_cid, orig_cid, _, cdur in scene_clips[sc]:
            v6_tl.append({
                "cid": full_cid, "orig_cid": orig_cid, "scene": sc,
                "start": round(c_cur, 3), "end": round(c_cur + cdur, 3), "dur": round(cdur, 3),
                "action": old_actions.get(full_cid, "keep_clean")
            })
            c_cur += cdur
        v6_scenes[str(sc)] = [round(sc_start, 3), round(sc_start + scene_durs[sc], 3)]
        if sc < 17:
            sc_start = sc_start + scene_durs[sc] - bv3.SCENE_TRANSITIONS[sc][1]

    json.dump({
        "version": "V6",
        "total_dur": round(fv, 3),
        "video_dur": round(fv, 4),
        "audio_dur": round(fa, 4),
        "av_drift": round(abs(fv - fa), 4),
        "clip_count": len(v6_tl),
        "black_card_count": 0,
        "v6_flow_rebuilds": len(V6_FLOW_SPECS),
        "v6_polish_upgrades": len(v6_actions) - len(V6_FLOW_SPECS),
        "master_lufs": fi, "master_tp": ftp, "master_lra": flra,
        "forensic": {
            "decode_errors": len(errs),
            "black_cards": len(blacks),
            "freezes": len(freezes),
            "dead_silences": len(silences),
            "blacks_detail": blacks,
            "freezes_detail": freezes,
            "silences_detail": silences,
        },
        "scenes": v6_scenes,
        "timeline": v6_tl,
    }, open(os.path.join(V6_QC, "v6_timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print(f"\n=== FINAL V6 (10/10 DIRECTOR'S CUT) MASTER VERIFICATION ===")
    print(f"File:  {OUT_MP4} ({os.path.getsize(OUT_MP4)/1e6:.1f} MB)")
    print(f"Sync:  vdur={fv:.4f}s | adur={fa:.4f}s | drift={abs(fv - fa):.4f}s ({int(fv // 60)}:{fv % 60:05.2f})")
    print(f"Audio: I={fi:.2f} LUFS | LRA={flra:.2f} LU | True Peak={ftp:.2f} dBFS")
    print(f"QC:    DECODE_ERRORS={len(errs)} | BLACK_CARDS={len(blacks)} | FREEZES={len(freezes)} | DEAD_SILENCES={len(silences)}")
    if blacks: print("  BLACKS:", blacks)
    if freezes: print("  FREEZES:", freezes)
    if silences: print("  SILENCES:", silences)


if __name__ == "__main__":
    main()

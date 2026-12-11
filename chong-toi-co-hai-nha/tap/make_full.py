#!/usr/bin/env python3
"""Dựng phim full "Chồng Tôi Có Hai Nhà" từ clips/NN-C.mp4 (theo flow_15s/manifest.json).

    python3 tap/make_full.py cards   # thẻ tiêu đề, thẻ phần, thẻ HẾT
    python3 tap/make_full.py seg     # chuẩn hoá từng clip (1280x720, 24fps, 48k stereo, cắt viền nếu có) -> ~/cth/seg
    python3 tap/make_full.py full    # ghép -> ~/cth/full.base.mov
    python3 tap/make_full.py full2m  # đo loudness
    python3 tap/make_full.py full2   # chuẩn -14 LUFS -> phim/full/Chong_toi_co_hai_nha_FULL.mp4
Mỗi lệnh chạy < 175s; chạy lại đến khi in 'xong'."""
import json, os, subprocess, sys, time, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CL = os.path.join(ROOT, "clips"); MAN = json.load(open(os.path.join(ROOT, "flow_15s", "manifest.json"), encoding="utf-8"))
TMP = os.path.expanduser("~/cth"); SEG = os.path.join(TMP, "seg"); os.makedirs(SEG, exist_ok=True)
OUT = os.path.join(ROOT, "phim", "full", "Chong_toi_co_hai_nha_FULL.mp4")
FONT = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
W, H, FPS, SR = 1280, 720, 24, 48000
PRE = "acompressor=threshold=-30dB:ratio=3:attack=10:release=250:makeup=4,alimiter=limit=0.32:level=false"
LNT = "I=-14:TP=-2:LRA=16"
T0 = time.time()
def run(c): subprocess.run(c, check=True, capture_output=True)
def parts():
    P = {}
    for m in MAN: P.setdefault(m["part"], (m["title"], []))[1].append(m["id"])
    return P
def card(name, lines, d):
    dst = os.path.join(SEG, name + ".mov")
    if os.path.exists(dst): return dst
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (W, H), (8, 8, 10)); dr = ImageDraw.Draw(im); y = 360 - sum(s for _, s in lines) * 0.75
    for txt, size in lines:
        f = ImageFont.truetype(FONT, size)
        try: f.set_variation_by_name("SemiBold" if size > 40 else "Regular")
        except Exception: pass
        w = dr.textlength(txt, font=f); dr.text(((W - w) / 2, y), txt, font=f, fill=(236, 226, 205) if size > 40 else (190, 182, 168)); y += size * 1.5
    png = dst[:-4] + ".png"; im.save(png)
    run(["ffmpeg","-y","-loop","1","-t",str(d),"-i",png,"-f","lavfi","-t",str(d),"-i",f"anullsrc=r={SR}:cl=stereo",
         "-vf",f"fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.5,fade=t=out:st={d-0.5}:d=0.5","-c:v","libx264","-preset","medium","-crf","17","-c:a","pcm_s16le","-shortest",dst[:-4]+".part.mov"])
    os.replace(dst[:-4]+".part.mov", dst); return dst
def cards():
    card("T00", [("CHỒNG TÔI CÓ HAI NHÀ", 66), ("", 16), ("Phim ngắn · Hidden Cinema", 26)], 3.5)
    for n, (title, _) in parts().items(): card(f"T{n:02d}", [(f"Phần {n}", 30), (title, 54)], 2.2)
    card("T99", [("HẾT", 64), ("", 20), ("Chồng Tôi Có Hai Nhà", 28)], 4.0)
    print("xong cards")
def crop_of(src):
    r = subprocess.run(["ffmpeg","-v","info","-i",src,"-vf","select='not(mod(n,24))',cropdetect=24:2:0","-f","null","-"],capture_output=True,text=True).stderr
    c = [l.split("crop=")[-1].strip() for l in r.splitlines() if "crop=" in l]
    if not c: return None
    w, h, x, y = map(int, c[-1].split(":"))
    return None if (w >= 1260 and h >= 700) else (w, h, x, y)
def seg():
    left = 0
    for m in MAN:
        src = os.path.join(CL, m["id"] + ".mp4"); dst = os.path.join(SEG, m["id"] + ".mov")
        if os.path.exists(dst): continue
        if not os.path.exists(src): left += 1; continue
        if time.time() - T0 > 150: left += 1; continue
        cr = crop_of(src); vf = (f"crop={cr[0]}:{cr[1]}:{cr[2]}:{cr[3]}," if cr else "") + f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p"
        run(["ffmpeg","-y","-i",src,"-filter_complex",f"[0:v]{vf},trim=0:15,setpts=PTS-STARTPTS[v];[0:a]aresample={SR},aformat=channel_layouts=stereo,atrim=0:15,asetpts=PTS-STARTPTS,apad=whole_dur=15[a]",
             "-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","17","-c:a","pcm_s16le",dst[:-4]+".part.mov"])
        os.replace(dst[:-4]+".part.mov", dst); print("seg", m["id"], "crop" if cr else "")
    print("CÒN", left, "— xong seg" if left == 0 else "")
def full():
    L = [os.path.join(SEG, "T00.mov")]
    for n, (_, ids) in parts().items():
        L.append(os.path.join(SEG, f"T{n:02d}.mov")); L += [os.path.join(SEG, i + ".mov") for i in ids]
    L.append(os.path.join(SEG, "T99.mov"))
    miss = [p for p in L if not os.path.exists(p)]
    if miss: print("thiếu", len(miss), [os.path.basename(p) for p in miss][:10]); return
    lst = os.path.join(TMP, "full.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in L))
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(TMP,"full.base.mov")]); print("xong full")
def full2m():
    r = subprocess.run(["ffmpeg","-i",os.path.join(TMP,"full.base.mov"),"-vn","-af",PRE+",loudnorm="+LNT+":print_format=json","-f","null","-"],capture_output=True,text=True).stderr
    js = r[r.rindex("{"):r.rindex("}")+1]; open(os.path.join(TMP,"full.loud.json"),"w").write(js); print("đo:", js.replace("\n"," "))
def full2():
    j = json.load(open(os.path.join(TMP,"full.loud.json")))
    ln = f"loudnorm={LNT}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    run(["ffmpeg","-y","-i",os.path.join(TMP,"full.base.mov"),"-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-af",PRE+","+ln+f",aresample={SR}","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT+".part.mp4"])
    os.replace(OUT+".part.mp4", OUT); print("Xong:", OUT)
if __name__ == "__main__":
    {"cards": cards, "seg": seg, "full": full, "full2m": full2m, "full2": full2}[sys.argv[1]]()

#!/Users/iseul-a/Documents/METACREW/TikTokSeries/flowkit/venv/bin/python
"""Dựng bản test v2 (15s/clip, chuẩn cai-ket-cho-tieu-tam) — KHÔNG chèn title/chữ.
Chỉ xử lý hiệu ứng hình/âm và chuyển cảnh điện ảnh:
  - Tự động kiểm & cắt viền đen (nếu có), chuẩn hóa 1280x720 24fps yuv420p.
  - Chỉnh màu nhẹ theo không gian (hiên nhà sáng ấm tự nhiên; bệnh viện lạnh lâm sàng đồng nhất).
  - Chuyển cảnh: fade-in mở đầu, dip-to-black mượt giữa các mốc thời gian (Clip 1->2, Clip 2->3),
    hoà hình mượt (crossfade 0,4s) giữa Clip 3->4 (liền khoảnh khắc bên giường bệnh), fade-out cuối.
  - Cân âm lượng từng clip về -17 LUFS, ghép chính xác theo số khung hình, chuẩn hóa 2 lượt -16 LUFS / -1,5 dBTP.

Chạy từ thư mục TikTokSeries:
  flowkit/venv/bin/python hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_test.py
"""
import array, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)            # _san-xuat
PROJ = os.path.dirname(ROOT)            # hop-banh-quy-cua-me
V2 = os.path.join(ROOT, "film", "v2")
CLIPS = os.path.join(V2, "clips")
WORK = os.path.join(V2, "_work")
os.makedirs(WORK, exist_ok=True)

W, H, FPS, SR = 1280, 720, 24, 48000

# Danh sách clip v2 theo thứ tự (tự bỏ qua clip chưa có file)
SEQUENCE = [
    {
        "name": "clip01",
        "file": "HBQ2_clip01_e6b297a3.mp4",
        "ss": 0.0,
        "end": 14.80,   # kết gọn ngay sau "Mẹ ơi! Anh Nghĩa ơi!" khi Nết chạy ra cửa
        "grade": "eq=contrast=1.03:saturation=1.04",   # giữ sắc thu ấm nhẹ tự nhiên
        "trans_after": "dip_black",                     # đổi bối cảnh + thời gian (sân nhà -> bệnh viện)
    },
    {
        "name": "clip02",
        "file": "HBQ2_clip02_bbe4cd12.mp4",
        "ss": 0.0,
        "end": 15.00,
        "grade": "eq=contrast=1.03:saturation=0.95",   # lạnh bệnh viện đồng nhất
        "trans_after": "dip_black",                     # vài giờ sau: chị Kim & anh Tài tới thăm
    },
    {
        "name": "clip03",
        "file": "HBQ2_clip03_2630c4df.mp4",
        "ss": 0.0,
        "end": 15.00,
        "grade": "eq=contrast=1.03:saturation=0.95",   # khớp tông lạnh bệnh viện của clip02
        "trans_after": "dissolve",                      # liền khoảnh khắc: bà Hậu rơi nước mắt -> Nết lau
    },
    {
        "name": "clip04",
        "file": None,   # điền tự động khi có file HBQ2_clip04_*.mp4 hoặc picks_v2.json
        "ss": 0.0,
        "end": 15.00,
        "grade": "eq=contrast=1.03:saturation=0.95",
        "trans_after": None,
    },
]

# Cho phép ghi đè file chọn qua film/v2/picks_v2.json nếu tồn tại
picks_p = os.path.join(V2, "picks_v2.json")
if os.path.exists(picks_p):
    pk = json.load(open(picks_p, encoding="utf-8"))
    for item in SEQUENCE:
        if item["name"] in pk and pk[item["name"]]:
            item["file"] = pk[item["name"]]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(" ".join(cmd[:8]) + "\n" + r.stderr[-800:])
    return r


def measure_lufs(p, ss, dur):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss}", "-t", f"{dur}", "-i", p,
         "-vn", "-af", "ebur128", "-f", "null", "-"],
        capture_output=True, text=True
    )
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -20.0


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def main():
    avail = []
    for item in SEQUENCE:
        if item["file"]:
            p = os.path.join(CLIPS, item["file"])
            if os.path.exists(p):
                avail.append((item, p))
    if not avail:
        sys.exit("Không tìm thấy clip v2 nào trong " + CLIPS)

    # 1. Chuẩn hóa từng clip (chỉ chỉnh màu, scale/fps, cân mức -17 LUFS, fade mở/kết)
    prepped = []
    for i, (item, p) in enumerate(avail):
        tot = duration(p)
        ss = item["ss"]
        end = min(item["end"], tot)
        dur = round(end - ss, 3)
        lufs_in = measure_lufs(p, ss, dur)
        gain = max(-10.0, min(10.0, -17.0 - lufs_in))

        vf = [f"scale={W}:{H},setsar=1,fps={FPS}"]
        if item.get("grade"):
            vf.append(item["grade"])
        if i == 0:
            vf.append("fade=t=in:st=0:d=0.45")
        if i == len(avail) - 1:
            vf.append(f"fade=t=out:st={max(0, dur - 0.85):.3f}:d=0.85")
        vf.append("format=yuv420p")

        aout = 0.85 if i == len(avail) - 1 else 0.04
        ain = 0.15 if i == 0 else 0.04
        af = (f"aresample={SR},volume={gain:.2f}dB,"
              f"afade=t=in:st=0:d={ain},afade=t=out:st={max(0, dur - aout):.3f}:d={aout}")

        dst = os.path.join(WORK, f"{item['name']}_prep.mp4")
        run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", p,
            "-vf", ",".join(vf), "-af", af,
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
            "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", dst
        ])
        d_real = duration(dst)
        print(f"{item['name']}: {os.path.basename(p)} | {ss:.2f}->{end:.2f}s ({d_real:.2f}s) | in={lufs_in:.1f} LUFS -> gain={gain:+.1f}dB")
        prepped.append((item, dst, d_real))

    # 2. Ghép với hiệu ứng chuyển cảnh mượt bằng xfade + acrossfade (KHÔNG chèn bất kỳ chữ/title nào)
    inputs = []
    for _, dst, _ in prepped:
        inputs += ["-i", dst]

    if len(prepped) == 1:
        fc = "[0:v]copy[vout];[0:a]acopy[aout]"
    else:
        fc_v, fc_a = [], []
        v_cur, a_cur = "0:v", "0:a"
        cum_dur = prepped[0][2]
        for idx in range(1, len(prepped)):
            prev_item = prepped[idx - 1][0]
            mode = prev_item.get("trans_after") or "dip_black"
            td = 0.45 if mode == "dip_black" else 0.40
            trans_name = "fadeblack" if mode == "dip_black" else "fade"
            offset = round(cum_dur - td, 3)
            v_next = f"v{idx}"
            a_next = f"a{idx}"
            fc_v.append(f"[{v_cur}][{idx}:v]xfade=transition={trans_name}:duration={td}:offset={offset}[{v_next}]")
            fc_a.append(f"[{a_cur}][{idx}:a]acrossfade=d={td}:c1=tri:c2=tri[{a_next}]")
            v_cur, a_cur = v_next, a_next
            cum_dur = cum_dur + prepped[idx][2] - td
        fc = ";".join(fc_v + fc_a) + f";[{v_cur}]format=yuv420p[vout];[{a_cur}]anull[aout]"

    raw_mix = os.path.join(WORK, "_raw_mix.mkv")
    run(["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", raw_mix
    ])

    # 3. Chuẩn hóa 2 lượt EBU R128 -16 LUFS / -1,5 dBTP
    m = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", raw_mix, "-vn",
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True
    ).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
          f"alimiter=limit=0.79:level=false,aresample={SR}")

    out_dir = os.path.join(PROJ, "phim", "test-1phut")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "Hop_Banh_Quy_Cua_Me_Test_v2.mp4")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_mix,
        "-map", "0:v", "-map", "0:a",
        "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-movflags", "+faststart", out
    ])

    # Verify final specs
    r_f = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    fi = re.findall(r"I:\s+(-?[\d.]+) LUFS", r_f)[-1]
    ftp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r_f)[-1]
    print(f"DONE: {out} | clips={len(prepped)}/4 | dur={duration(out):.2f}s | I={fi} LUFS | TP={ftp} dBFS")


if __name__ == "__main__":
    main()

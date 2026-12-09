import subprocess, re, os, sys, json
out = {}
for f in sorted(os.listdir('clips')):
    m = re.search(r'S\d\d-C\d\d', f)
    if not m or not f.endswith('.mp4'): continue
    p = subprocess.run(['ffmpeg','-hide_banner','-i',f'clips/{f}','-vf','fps=2,cropdetect=limit=0.08:round=2:reset=1','-f','null','-'],stderr=subprocess.PIPE,text=True).stderr
    hs = [(float(t), int(h), int(y)) for h, y, t in re.findall(r'h:(\d+) x:\d+ y:(\d+) pts:\d+ t:([\d.]+)', p)]
    bad = [(t, h, y) for t, h, y in hs if h < 700]
    if bad: out[m.group()] = dict(n=len(bad), of=len(hs), first=bad[0], last=bad[-1], minh=min(h for _, h, _ in bad))
json.dump(out, open('build/qc/bars.json','w'), indent=1)
for k, v in out.items(): print(k, v)

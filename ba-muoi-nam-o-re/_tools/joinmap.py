import subprocess, sys, os, re, numpy as np
D = sys.argv[1]
for pno in sys.argv[2:]:
    lst = open(os.path.join(D, 'seg2', f'p{int(pno):02d}.txt')).read().split('\n')
    segs = [re.match(r"file '(.*)'", l).group(1) for l in lst if l.strip()]
    durs = [float(subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',s],capture_output=True,text=True).stdout.split()[0]) for s in segs]
    st = np.concatenate([[0], np.cumsum(durs)])
    b = subprocess.run(['ffmpeg','-v','error','-i',os.path.join(D,'v2',f'p{int(pno):02d}.v.mp4'),'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(b,np.uint8).reshape(-1,90,160).astype(np.float32); d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
    rows = []
    for k in range(1, len(segs)):
        f = int(round(st[k]*24)); w = d[max(0,f-3):f+2]
        rows.append((os.path.basename(segs[k-1])[:14] + '>' + os.path.basename(segs[k])[:14], round(float(w.max()),1)))
    big = [(round((i+1)/24,2), round(float(d[i]),1)) for i in np.where(d > 20)[0]]
    print('P'+pno, 'joins', rows)
    print('   >20 inside:', [x for x in big if all(abs(x[0]-t) > 0.15 for t in st)][:12])

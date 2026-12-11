import subprocess, sys, numpy as np
for p in sys.argv[1:]:
    b = subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(b,np.uint8).reshape(-1,90,160).astype(np.float32)
    d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
    idx = np.argsort(-d)[:6]
    print(p.split('/')[-1], 'frames', len(a), 'median', round(float(np.median(d)),2), 'top', [(round(float(i+1)/24,2), round(float(d[i]),1)) for i in sorted(idx)])

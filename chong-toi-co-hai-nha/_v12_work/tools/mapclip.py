import numpy as np, subprocess, sys, os
B=np.memmap('/tmp/ct/v12.rgb',dtype=np.uint8,mode='r',shape=(41289,54,96,3))
path=os.path.expanduser('~/mnt/Downloads/'+sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3])
raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf','scale=96:54:flags=area','-vsync','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
X=np.frombuffer(raw,np.uint8).reshape(-1,54,96,3).astype(np.int16); n=len(X)
print('clip frames',n)
R=B[lo:hi].astype(np.int16)
# per-frame best match
best=[]
for k in range(n):
    d=np.abs(R-X[k]).mean(axis=(1,2,3)); j=int(np.argmin(d)); best.append((lo+j, float(d[j])))
offs=[b[0]-k for k,b in enumerate(best)]
from collections import Counter
c=Counter(offs).most_common(5); print('offset votes',c)
off=c[0][0]
for k in range(0,n,max(1,n//24)):
    f=off+k; dd=float(np.abs(B[f].astype(np.int16)-X[k]).mean()) if 0<=f<41289 else -1
    print(k, 'V12', f, 'diff@off', round(dd,2), 'best', best[k][0], round(best[k][1],2))

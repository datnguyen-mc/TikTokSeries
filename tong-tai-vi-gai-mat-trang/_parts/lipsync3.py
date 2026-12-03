import cv2,numpy as np,subprocess,sys,os,json
C=os.path.expanduser('~/mnt/TikTokSeries/tong-tai-vi-gai-mat-trang/output_videos/clips')
det=cv2.FaceDetectorYN.create(os.path.expanduser('~/yunet.onnx'),'',(640,360),0.6,0.3,50)
def analyze(f):
    cap=cv2.VideoCapture(f); M=[]; prev=None; pg=None; cut=[]
    while True:
        ok,fr=cap.read()
        if not ok: break
        fr=cv2.resize(fr,(640,360)); g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY)
        small=cv2.resize(g,(64,36)).astype(float)
        cut.append(0 if pg is None else np.mean(np.abs(small-pg))); pg=small
        _,faces=det.detect(fr); roi=None
        if faces is not None and len(faces):
            fc=max(faces,key=lambda x:x[2]*x[3]*x[14])
            mr=np.array(fc[10:12]); ml=np.array(fc[12:14]); w=np.linalg.norm(ml-mr)
            if w>8:
                cx,cy=(mr+ml)/2; x0,x1=int(cx-0.9*w),int(cx+0.9*w); y0,y1=int(cy-0.45*w),int(cy+0.65*w)
                if x0>=0 and y0>=0 and x1<640 and y1<360:
                    roi=cv2.resize(g[y0:y1,x0:x1],(32,20)).astype(float); roi=(roi-roi.mean())/(roi.std()+1e-6)
        M.append(np.nan if roi is None or prev is None else np.mean(np.abs(roi-prev))); prev=roi
    M=np.array(M); cut=np.array(cut)
    thr=np.median(cut)*4+8
    for i in np.where(cut>thr)[0]: M[max(0,i-1):i+2]=np.nan
    n=len(M)
    b=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-af','highpass=f=300,lowpass=f=3400','-f','s16le','-'])
    a=np.frombuffer(b,np.int16).astype(float); hop=16000//24
    E=np.array([np.log(np.mean(a[i*hop:(i+1)*hop]**2)+1) for i in range(n)])
    return M,E
def score(M,E,maxlag=12):
    res={}
    for L in range(-maxlag,maxlag+1):
        # audio shifted: compare M[t] with E[t+L]
        if L>=0: m=M[:len(M)-L]; e=E[L:]
        else: m=M[-L:]; e=E[:len(E)+L]
        ok=~np.isnan(m)
        if ok.sum()<40: continue
        mm=m[ok]; ee=e[ok]
        res[L]=float(np.corrcoef(mm,ee)[0,1])
    return res
def ratio(M,E):
    ok=~np.isnan(M)
    if ok.sum()<40: return np.nan
    thr=np.percentile(E,35)+0.6*(np.percentile(E,95)-np.percentile(E,35))
    sp=(E>thr)&ok; si=(E<np.percentile(E,30))&ok
    if sp.sum()<10 or si.sum()<10: return np.nan
    return float(np.median(M[sp])/max(np.median(M[si]),1e-3))
ids=sys.argv[1:]
for cid in ids:
    M,E=analyze(f'{C}/{cid}.mp4'); r=score(M,E)
    if not r: print(cid,'noface'); continue
    L=max(r,key=r.get); print(cid,L,'%.2f'%r[L],'%.2f'%r.get(0,np.nan),'%.2f'%ratio(M,E),int((~np.isnan(M)).sum()),flush=True)

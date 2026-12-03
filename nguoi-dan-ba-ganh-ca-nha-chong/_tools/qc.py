#!/usr/bin/env python3
"""Kiểm tra chất lượng (giữ lại để mỗi lần dựng đều chạy):
  qc.py strip OUT.jpg FILE[,FILE...]   dải 8 khung/clip (FILE: mã shot -> _build/s, hoặc đường dẫn)
  qc.py cuts [a b]                     tìm cú cắt nhảy hình bên trong shot (_build/s)
  qc.py sync FILE a b                  độ lệch tiếng/hình từng shot trên file phim (ms)
  qc.py freeze FILE ss t               tìm đoạn đứng hình
  qc.py speech FILE                    năng lượng giọng nói theo 0.1s (xem thoại có bị cụt)
"""
import os,sys,json,re,subprocess,glob
import numpy as np
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong'); S=f'{R}/film/_build/s'
def path(x): return x if '/' in x else f'{S}/{x}.mp4'
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def strip(out,files):
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13); W,H,N=240,135,8
    im=Image.new('RGB',(W*N,H*len(files))); d=ImageDraw.Draw(im)
    for r,x in enumerate(files):
        p=path(x); du=dur(p)
        raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'fps={N/du:.4f},scale={W}:{H}','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        for k in range(min(N,len(raw)//(W*H*3))): im.paste(Image.frombytes('RGB',(W,H),raw[k*W*H*3:(k+1)*W*H*3]),(k*W,r*H))
        d.rectangle([0,r*H,90,r*H+16],fill=(0,0,0)); d.text((2,r*H+1),os.path.basename(x)[:12],fill=(255,255,0),font=f)
    im.save(out,quality=80)
def cuts(a=0,b=999,thr=0.06):
    res={}
    for p in sorted(glob.glob(f'{S}/[0-2][0-9]-[0-9][0-9].mp4'))[a:b]:
        r=subprocess.run(['ffmpeg','-nostats','-i',p,'-vf',f"scale=320:-2,select='gt(scene,{thr})',metadata=print:key=lavfi.scene_score",'-an','-f','null','-'],capture_output=True,text=True).stderr
        h=[(round(float(t),2),round(float(s),2)) for t,s in zip(re.findall(r'pts_time:([\d.]+)',r),re.findall(r'lavfi.scene_score=([\d.]+)',r)) if float(t)>0.12]
        if h: res[os.path.basename(p)[:5]]=h
    print(len(res),res)
def rd(f,ss,t):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',str(t),'-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(float)
def sync(f,a,b):
    F=json.load(open(f'{R}/film/_build/final_times.json')); T=F['T']; ids=sorted(T,key=lambda k:T[k]); res={}
    for i in ids[a:b]:
        src=rd(path(i),0.6,1.8)
        if src.std()<80: res[i]=None; continue
        seg=rd(f,T[i]+0.6-0.4,2.6); x=src-src.mean(); y=seg-seg.mean(); c=np.correlate(y,x,'valid'); k=int(np.argmax(c))
        res[i]=(round((k-3200)/8,1),round(float(c[k]/(np.linalg.norm(x)*np.linalg.norm(y[k:k+len(x)])+1e-9)),2))
    v=[x for x in res.values() if x and x[1]>0.5]
    print('checked',len(res),'confident',len(v),'max |ms|',max([abs(x[0]) for x in v] or [0]),'bad',{k:x for k,x in res.items() if x and x[1]>0.5 and abs(x[0])>10})
def freeze(f,ss,t):
    r=subprocess.run(['ffmpeg','-nostats','-threads','4','-ss',str(ss),'-t',str(t),'-i',f,'-an','-vf','scale=480:-2,freezedetect=n=-55dB:d=2.5','-f','null','-'],capture_output=True,text=True).stderr
    print('freezes:',re.findall(r'freeze_start: ([\d.]+)',r))
def speech(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path(f),'-af','highpass=f=250,lowpass=f=3500','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(float)/32768; w=1600
    print(f,round(len(a)/16000,2),' '.join(f'{20*np.log10(np.sqrt(np.mean(a[k:k+w]**2))+1e-9):3.0f}' for k in range(0,len(a)-w+1,w)))
if __name__=='__main__':
    c=sys.argv[1]; A=sys.argv[2:]
    if c=='strip': strip(A[0],A[1].split(','))
    elif c=='cuts': cuts(*(int(x) for x in A[:2]))
    elif c=='sync': sync(A[0],int(A[1]),int(A[2]))
    elif c=='freeze': freeze(A[0],A[1],A[2])
    elif c=='speech': speech(A[0])

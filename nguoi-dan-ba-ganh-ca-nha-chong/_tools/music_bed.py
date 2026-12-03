#!/usr/bin/env python3
"""Lót nhạc: đặt cue theo mã shot, hạ nhạc khi có thoại -> film/_build/music_bed.wav"""
import json,subprocess,numpy as np,os
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
FT=json.load(open(f'{R}/film/_build/final_times.json')); T=FT['T']; TOT=FT['total']; SUBS=FT['subs']
SR=48000; N=int(TOT*SR)+SR
TR={k:f'{R}/film/music/{v}' for k,v in {'A':'A_chu-de.wav','B':'B_binh-minh.wav','C':'C_cang-thang.wav','D':'D_me-chong.wav','E':'E_cap-cuu.wav','F':'F_hy-vong.wav'}.items()}
_cache={}
def track(k):
    if k not in _cache:
        raw=subprocess.run(['ffmpeg','-v','error','-i',TR[k],'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
        _cache[k]=np.frombuffer(raw,dtype=np.float32).reshape(-1,2)
    return _cache[k]
def t(ref):
    if isinstance(ref,(int,float)): return float(ref)
    s,o=(ref.split('+')+['0'])[:2] if '+' in ref else (ref,'0')
    return T[s]+float(o)
END=TOT
CUES=[ # track, start, end, pos, gain_dB, fade_in, fade_out
 ('A',0,'01-02+2',0,-14,1.5,3.0),
 ('B','01-04','01-11',0,-14,2,3),
 ('C','02-11','03-01',20,-16,2,0.5),
 ('C','03-08','04-01',60,-15,2,2),
 ('D','04-01','04-09',0,-15,2,0.3),
 ('C','04-14','05-01',100,-16,2,1.5),
 ('A','05-09','05-12+1',30,-12,2,2),
 ('C','05-14','06-06',0,-15,1,2),
 ('D','06-06','06-09',40,-16,1.5,2),
 ('C','06-13','07-01+2',120,-14,1,2.5),
 ('C','07-08','08-01',30,-16,3,2),
 ('D','08-01','08-07',0,-14,2,1.5),
 ('D','08-10','09-01+1.5',50,-14,1.5,1.5),
 ('E','09-05','09-09',0,-12,0.5,1.5),
 ('C','09-13','10-01+1',140,-14,0.5,1.5),
 ('C','10-07','11-01',70,-17,2,1),
 ('B','11-01','11-10',60,-16,2,2),
 ('C','11-11','12-01+1.2',10,-15,1,2),
 ('D','12-11','13-01+1',10,-15,2,2),
 ('D','13-08','14-01',60,-14,2,2),
 ('D','14-01','14-07',0,-17,2,2),
 ('A','14-13','15-01',60,-14,1.5,1),
 ('A','15-01','16-01+1.5',0,-11,2,2),
 ('C','16-08','16-12',50,-16,1,1),
 ('E','16-12','17-01',30,-14,1,0.5),
 ('D','17-01','17-04',80,-16,1,1.5),
 ('E','17-13','18-05',50,-12,1,1.5),
 ('A','18-05','18-11',90,-14,2,2),
 ('A','18-13','19-01',110,-15,1.5,2),
 ('F','19-01','19-13',0,-13,2,2),
 ('E','19-13','20-01',70,-15,1,1),
 ('A','20-01','20-08',40,-12,1,2),
 ('F','20-08','20-14+0.2',60,-13,2,1.2),
 ('A','20-14+2.6',END,138,-12,1,1.8),
]
bed=np.zeros((N,2),dtype=np.float32)
log=[]
for (k,a,b,pos,g,fi,fo) in CUES:
    t0=t(a); t1=t(b) if b is not END else END
    tr=track(k); i0=int(t0*SR); n=int((t1-t0)*SR); p0=int(pos*SR)
    seg=tr[p0:p0+n]
    if len(seg)<n:  # not enough: shift pos earlier
        p0=max(0,len(tr)-n); seg=tr[p0:p0+n]
    n=len(seg); env=np.ones(n,dtype=np.float32)
    nfi=int(fi*SR); nfo=int(fo*SR)
    if nfi>0: env[:nfi]=np.linspace(0,1,min(nfi,n))[:len(env[:nfi])]
    if nfo>0: env[-nfo:]=np.minimum(env[-nfo:],np.linspace(1,0,min(nfo,n)))
    g=g+(8 if t0<1 else 5)
    bed[i0:i0+n]+=seg*(env[:,None]*10**(g/20))
    log.append(f'{k} {t0:7.1f}-{t1:7.1f} pos{p0/SR:5.1f} {g}dB')
# duck under dialogue
duck=np.ones(N,dtype=np.float32)
for (s,e,_) in SUBS:
    i0=int((s-0.15)*SR); i1=int((e+0.25)*SR); duck[max(0,i0):i1]=10**(-9/20)
# smooth: attack 120ms / release 350ms via simple one-pole both directions
from math import exp
def smooth(x,ms):
    k=int(ms/1000*SR/64)  # operate on decimated envelope
    d=x[::64].copy()
    a=np.exp(-1.0/max(1,k))
    y=np.empty_like(d); acc=d[0]
    for i in range(len(d)):
        acc=a*acc+(1-a)*d[i]; y[i]=acc
    return np.repeat(y,64)[:len(x)]
duck=np.minimum(smooth(duck,120),smooth(duck[::-1],120)[::-1])
bed*=duck[:,None]
pk=np.abs(bed).max(); print('peak',pk)
if pk>0.95: bed*=0.95/pk
out=f'{R}/film/_build/music_bed.wav'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le',out],stdin=subprocess.PIPE)
p.stdin.write(bed.tobytes()); p.stdin.close(); p.wait()
open(f'{R}/film/music/LICH_NHAC.txt','w').write('\n'.join(log))
print('\n'.join(log[:6])); print(len(CUES),'cues ->',out)

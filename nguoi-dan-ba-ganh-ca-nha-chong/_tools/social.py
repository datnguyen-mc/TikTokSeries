#!/usr/bin/env python3
"""Clip mạng xã hội từ bản phim cuối.
  python3 social.py short N        -> shorts 9:16 (TikTok / YouTube Shorts), 1 clip
  python3 social.py fbchunk P K    -> Facebook 16:9 phần P, đoạn K (dựng từng đoạn ~95s cho vừa thời gian)
  python3 social.py fbjoin P       -> ghép các đoạn thành clip Facebook phần P
  python3 social.py qc             -> kiểm tra định dạng, khớp tiếng, đứng hình, độ to
"""
import os,sys,json,re,subprocess,math
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
E=f'{R}/film/export'; OUT=f'{E}/mang-xa-hoi'; SHD=f'{OUT}/tiktok-youtube-shorts_9x16'; FBD=f'{OUT}/facebook_16x9'
TMP=f'{R}/film/_build/social'; [os.makedirs(d,exist_ok=True) for d in (SHD,FBD,TMP,f'{OUT}/_phu-de_ass')]
SRC=f'{E}/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p.mp4'
FT=json.load(open(f'{R}/film/_build/final_times.json')); T=FT['T']; SUBS=FT['subs']; TOT=FT['total']
IDS=sorted(T,key=lambda k:T[k])
def nxt(i): k=IDS.index(i); return T[IDS[k+1]] if k+1<len(IDS) else TOT
fr=lambda x: round(x*24)/24
DIS={'01-03','01-04','01-10','02-04','03-04','03-07','04-13','05-08','05-11','06-05','06-08','08-06','08-09','11-09','14-08','17-03','17-12','18-04','18-10','19-12','20-10'}
def st(i):  # bỏ nửa giây hoà cảnh của shot trước nếu có
    k=IDS.index(i); return T[i]+(0.5 if k>0 and IDS[k-1] in DIS else 0)
TITLE='NGƯỜI ĐÀN BÀ GÁNH CẢ NHÀ CHỒNG'
SHORTS=[
 dict(slug='vo-anh-co-tien',      r=[('02-01','02-11')], hook='Vợ dậy từ 3 giờ sáng,\\Nchồng ra quán khoe vợ giàu'),
 dict(slug='dep',                 r=[('04-14','05-11')], hook='Đi trả nợ hộ chồng, thấy\\Nnhẫn cưới của mình\\Ntrên tay người khác'),
 dict(slug='trom-biet-cho-duoi-ban-tho', r=[('05-13','06-05'),('06-09','06-13')], hook='80 triệu tiền mổ tim của mẹ\\Nbiến mất khỏi hộp sắt'),
 dict(slug='me-co-loi-voi-con',   r=[('08-01','08-14')], hook='Mười năm chỉ bênh con trai,\\Nđêm nay bà nắm tay con dâu'),
 dict(slug='anh-nghe-may-di',     r=[('09-01','09-11'),('10-01','10-01'),('10-04','10-05')], hook='Nửa đêm mẹ chồng khó thở,\\Nchồng không nghe máy'),
 dict(slug='dan-ba-minh-kho-thi-do-nhau', r=[('11-01','11-12')], hook='Bán đôi bông tai mẹ đẻ cho\\Nđể lo tiền mổ cho mẹ chồng'),
 dict(slug='co-tra-bo-cho-chau',  r=[('14-01','14-15')], hook='Con bé 8 tuổi tìm đến\\Nquán của người tình của bố'),
 dict(slug='may-ngoi-day-hat-voi-ai', r=[('17-04','17-14')], hook='Con mày sốt cả đêm.\\NMày ngồi đây hát với ai?'),
 dict(slug='me-no-vo-may-mot-doi', r=[('18-01','18-13')], hook='Bán xe chạy lên viện,\\Nmẹ chỉ nói với con một câu'),
]
FB=[dict(name='Ba giờ sáng',a='01-01',b='05-15'),dict(name='Cuộc gọi lúc nửa đêm',a='06-01',b='10-15'),
    dict(name='Cô ơi, cô trả bố cho cháu',a='11-01',b='15-13'),dict(name='Mâm cơm có chồng',a='16-01',b='20-14')]
def at(t):
    t=max(0,t); h=int(t//3600); m=int(t%3600//60); s=t%60; return f'{h}:{m:02d}:{s:05.2f}'
def wrap(txt,n):
    txt=txt.replace('\n',' ').strip()
    if len(txt)<=n: return txt
    w=txt.split(' '); best=None
    for k in range(1,len(w)):
        a,b=' '.join(w[:k]),' '.join(w[k:]); sc=max(len(a),len(b))
        if best is None or sc<best[0]: best=(sc,a,b)
    return best[1]+'\\N'+best[2]
def subs_in(ranges):
    """ranges: list of (src_start, src_end); returns [(out_start,out_end,text)]"""
    out=[]; o=0.0
    for s,e in ranges:
        for a,b,t in SUBS:
            if b<=s+0.05 or a>=e-0.05: continue
            out.append((o+max(a,s)-s, o+min(b,e)-s, t))
        o+=e-s
    return out
def loud(ranges):
    tot=0; w=0
    for s,e in ranges:
        r=subprocess.run(['ffmpeg','-nostats','-ss',f'{s:.3f}','-t',f'{e-s:.3f}','-i',SRC,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); tot+=(e-s)*10**(I/10); w+=e-s
    return 10*math.log10(tot/w)
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print('ERR',r.stderr[-800:]); sys.exit(1)
def short(n):
    S=SHORTS[n-1]; ranges=[(fr(st(a)),fr(nxt(b))) for a,b in S['r']]
    D=sum(e-s for s,e in ranges); name=f'SHORT-{n}_{S["slug"]}'
    subs=subs_in(ranges)
    ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Brand,Lora,38,&H0090D8F0,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,2,0,8,50,50,190,1
Style: Hook,DejaVu Sans,60,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,8,50,50,290,1
Style: Sub,DejaVu Sans,52,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,8,50,50,1305,1
Style: End,DejaVu Sans,46,&H0090D8F0,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,3,1,2,60,60,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{at(0)},{at(D)},Brand,,0,0,0,,{TITLE}
Dialogue: 0,{at(0)},{at(D)},Hook,,0,0,0,,{{\\fad(250,0)}}{S['hook']}
Dialogue: 0,{at(D-2.6)},{at(D)},End,,0,0,0,,{{\\fad(300,0)}}Xem trọn phim trên kênh
"""+''.join(f"Dialogue: 0,{at(a)},{at(b)},Sub,,0,0,0,,{wrap(t,26)}\n" for a,b,t in subs)
    ap=f'{OUT}/_phu-de_ass/{name}.ass'; open(ap,'w').write(ass)
    g=-15-loud(ranges)
    ins=[]; fc=[]
    for k,(s,e) in enumerate(ranges):
        ins+=['-ss',f'{s:.4f}','-i',SRC]; d=e-s
        fc.append(f"[{k}:v]trim=duration={d:.4f},setpts=PTS-STARTPTS[v{k}];[{k}:a]atrim=duration={d:.4f},asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,apad=whole_dur={d:.4f},atrim=duration={d:.4f},afade=t=in:d=0.08,afade=t=out:st={d-0.1:.4f}:d=0.1[a{k}]")
    K=len(ranges)
    fc.append(''.join(f'[v{k}][a{k}]' for k in range(K))+f'concat=n={K}:v=1:a=1[cv][ca]')
    fc.append(f"[cv]split[x1][x2];[x1]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=8:2,scale=1080:1920,eq=brightness=-0.20:saturation=0.75[bg];[x2]scale=1080:608:flags=lanczos[fg];[bg][fg]overlay=0:656,subtitles={ap},fade=t=in:d=0.3,fade=t=out:st={D-0.5:.3f}:d=0.5,format=yuv420p[vo]")
    fc.append(f"[ca]volume={g:.2f}dB,afade=t=in:d=0.3,afade=t=out:st={D-0.6:.3f}:d=0.6,alimiter=limit=0.82:level=false[ao]")
    o=f'{SHD}/{name}.mp4'
    run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','faster','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-r','24','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o])
    json.dump({'ranges':ranges,'gain':g,'dur':D},open(f'{TMP}/{name}.json','w'))
    print(name,round(D,2),'s gain',round(g,1),'subs',len(subs))
def fbrange(p):
    P=FB[p-1]; return fr(T[P['a']]), fr(nxt(P['b']))
def fbass(p):
    P=FB[p-1]; s,e=fbrange(p); D=e-s; subs=subs_in([(s,e)])
    nexttxt=f'Còn tiếp · Phần {p+1}/4' if p<4 else 'Hết'
    ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Lora,46,&H00FFFFFF,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,1,0,1,2,1,7,60,60,46,1
Style: Part,DejaVu Sans,30,&H00E8E8E8,&H000000FF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,2,1,7,62,60,108,1
Style: Sub,DejaVu Sans,46,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,2.6,1,2,80,80,52,1
Style: Next,Lora,40,&H0090D8F0,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,1,0,1,2,1,9,60,60,50,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{at(0.4)},{at(7)},Title,,0,0,0,,{{\\fad(400,500)}}{TITLE}
Dialogue: 0,{at(0.6)},{at(7)},Part,,0,0,0,,{{\\fad(400,500)}}Phần {p}/4 · {P['name']}
"""+(f"Dialogue: 0,{at(D-4.5)},{at(D)},Next,,0,0,0,,{{\\fad(400,0)}}{nexttxt}\n" if p<4 else '')+''.join(f"Dialogue: 0,{at(a)},{at(b)},Sub,,0,0,0,,{wrap(t,52)}\n" for a,b,t in subs)
    ap=f'{OUT}/_phu-de_ass/FB_Phan-{p}.ass'; open(ap,'w').write(ass); return ap,s,e,D
def fbchunks(p):
    s,e=fbrange(p); D=e-s; n=math.ceil(D/95); L=[fr(D*k/n) for k in range(n+1)]; L[-1]=D; return L
def fbchunk(p,k):
    ap,s,e,D=fbass(p); L=fbchunks(p); c0,c1=L[k],L[k+1]; d=c1-c0
    gfile=f'{TMP}/FB_{p}_gain.json'
    if not os.path.exists(gfile): json.dump({'g':-14-loud([(s,e)])},open(gfile,'w'))
    g=json.load(open(gfile))['g']
    vf=[f'trim=duration={d:.4f}',f'setpts=PTS-STARTPTS+{c0:.4f}/TB',f'subtitles={ap}']
    af=[f'atrim=duration={d:.4f}','asetpts=PTS-STARTPTS','aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo',f'apad=whole_dur={d:.4f}',f'atrim=duration={d:.4f}',f'volume={g:.2f}dB']
    if k==0: vf.append(f'fade=t=in:st={c0:.4f}:d=0.4'); af.append('afade=t=in:d=0.4')
    if k==len(L)-2: vf.append(f'fade=t=out:st={D-0.8:.4f}:d=0.8'); af.append(f'afade=t=out:st={d-0.8:.4f}:d=0.8')
    vf+=['setpts=PTS-STARTPTS','format=yuv420p']; af.append('alimiter=limit=0.82:level=false')
    o=f'{TMP}/FB_{p}_{k}.mov'
    run(['ffmpeg','-v','error','-y','-ss',f'{s+c0:.4f}','-i',SRC,'-vf',','.join(vf),'-af',','.join(af),'-c:v','libx264','-preset','faster','-crf','18','-pix_fmt','yuv420p','-profile:v','high','-r','24','-c:a','pcm_s16le','-ar','48000',o])
    print('FB',p,'chunk',k,'of',len(L)-1,round(d,2))
def fbjoin(p):
    L=fbchunks(p); fl=[f'{TMP}/FB_{p}_{k}.mov' for k in range(len(L)-1)]
    lst=f'{TMP}/FB_{p}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in fl))
    slug=re.sub(r'[^a-z0-9]+','-',__import__('unicodedata').normalize('NFKD',FB[p-1]['name'].lower().replace('đ','d')).encode('ascii','ignore').decode()).strip('-')
    o=f'{FBD}/FB_Phan-{p}-4_{slug}.mp4'
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c:v','copy','-af','alimiter=limit=0.708:level=false,atrim=start=0.005,asetpts=PTS-STARTPTS,apad','-shortest','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o])
    print('joined',o)
if __name__=='__main__':
    a=sys.argv
    if a[1]=='short': short(int(a[2]))
    elif a[1]=='fbchunk': fbchunk(int(a[2]),int(a[3]))
    elif a[1]=='fbjoin': fbjoin(int(a[2]))
    elif a[1]=='plan':
        for n,S in enumerate(SHORTS,1):
            rg=[(fr(T[x]),fr(nxt(y))) for x,y in S['r']]; print(n,S['slug'],round(sum(e-s for s,e in rg),1))
        for p in range(1,5): s,e=fbrange(p); print('FB',p,round(s,2),round(e,2),round(e-s,1),fbchunks(p))

def qc():
    import numpy as np, glob
    def rd(f,ss,t):
        raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',str(t),'-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
        return np.frombuffer(raw,np.int16).astype(float)
    def off(out,ot,src,st):
        a=rd(src,st,1.6); b=rd(out,max(0,ot-0.4),2.4)
        if a.std()<80 or len(b)<len(a): return None
        x=a-a.mean(); y=b-b.mean(); c=np.correlate(y,x,'valid'); k=int(np.argmax(c))
        conf=c[k]/(np.linalg.norm(x)*np.linalg.norm(y[k:k+len(x)])+1e-9)
        return (round((k-int(min(0.4,ot)*8000))/8,1), round(float(conf),2))
    rep=[]
    for f in sorted(glob.glob(f'{SHD}/*.mp4'))+sorted(glob.glob(f'{FBD}/*.mp4')):
        pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,pix_fmt,profile,duration:format=duration','-of','json',f],capture_output=True,text=True).stdout)
        v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; a=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
        e=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]); P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
        fz=re.findall(r'freeze_start: ([\d.]+)',subprocess.run(['ffmpeg','-nostats','-threads','4','-i',f,'-an','-vf','scale=320:-2,freezedetect=n=-55dB:d=2.5','-f','null','-'],capture_output=True,text=True).stderr)
        # sync points
        name=os.path.basename(f)[:-4]; pts=[]
        if name.startswith('SHORT'):
            J=json.load(open(f'{TMP}/{name}.json')); o=0
            for s,e2 in J['ranges']:
                for q in (0.8,(e2-s)/2,e2-s-2.2):
                    if 0.5<q<e2-s-1.7: pts.append((o+q,s+q))
                o+=e2-s
        else:
            p=int(re.search(r'Phan-(\d)',name).group(1)); s,e2=fbrange(p)
            for q in (5,50,93,95,140,186,189,240,(e2-s)-8): pts.append((q,s+q))
        offs=[off(f,ot,SRC,st) for ot,st in pts]; good=[x for x in offs if x and x[1]>0.5]
        rep.append(f"{name}: {v['width']}x{v['height']} {v['profile']} {v['pix_fmt']} v{float(v['duration']):.2f}/a{float(a['duration']):.2f}s  {I} LUFS peak {P}  freeze {fz}  lệch tiếng max {max([abs(x[0]) for x in good] or [None])} ms ({len(good)}/{len(pts)} điểm)")
    print('\n'.join(rep)); open(f'{OUT}/_qc.txt','w').write('\n'.join(rep)+'\n')
if __name__=='__main__' and sys.argv[1]=='qc': qc()

import re,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
R='build/rv'; F='../phim/full/MON_QUA_KY_NIEM_full.mp4'
rows=[]
for l in open('phim_nhap/MON_QUA_KY_NIEM_full_baocao.txt'):
    m=re.match(r'\s+([\d.]+)s\s+(S\d\d-C\d\d)\s+([\d.]+)s',l)
    if m: rows.append((float(m[1]),m[2],float(m[3])))
a,b=int(sys.argv[1]),int(sys.argv[2])
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
for i,(t,c,d) in enumerate(rows):
    if not (a<=i<b): continue
    for k,f in enumerate((0.2,0.8)):
        o=f'{R}/f_{i:03d}_{k}.jpg'
        if os.path.exists(o): continue
        ts=t+d*f
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',f'{ts:.2f}','-i',F,'-frames:v','1','-vf','scale=320:180',o])
        im=Image.open(o); dr=ImageDraw.Draw(im)
        mm=int(ts//60); ss=ts%60
        dr.rectangle([0,0,200,22],fill=(0,0,0)); dr.text((3,1),f'{c} {mm:02d}:{ss:04.1f}',font=font,fill=(255,255,0)); im.save(o)
print(len(rows))

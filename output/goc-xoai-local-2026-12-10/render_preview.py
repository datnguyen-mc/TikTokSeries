"""Original procedural cut-paper blocking study. No recovered source art used."""
from pathlib import Path
import math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
W,H,FPS,DURATION = 1280,720,24,24
rng=np.random.default_rng(21)
noise=rng.normal(0,1.65,(H,2200,1))
paper=np.clip(np.array([239,228,201])[None,None,:]+noise,0,255).astype('uint8')
BG=Image.fromarray(paper)
d=ImageDraw.Draw(BG)
def poly(points,fill,outline='#655b43',width=2):
    d.polygon(points,fill=fill); d.line(points+[points[0]],fill=outline,width=width)
def oval(box,fill):d.ellipse(box,fill=fill)
# Layered rural courtyard: intentionally simple original test artwork.
poly([(0,321),(160,285),(360,311),(600,270),(850,310),(1150,267),(1490,302),(1780,266),(2200,300),(2200,480),(0,480)],'#b6bd98','#b6bd98')
poly([(0,417),(340,403),(710,430),(1200,400),(1700,424),(2200,402),(2200,720),(0,720)],'#c8b68b','#c8b68b')
poly([(0,568),(500,520),(1030,545),(1530,601),(2200,621),(2200,720),(0,720)],'#dbc69c','#dbc69c')
# House and porch.
poly([(44,222),(365,222),(365,518),(44,518)],'#d6bb87')
poly([(20,226),(199,113),(430,227)],'#8e6650')
poly([(25,230),(199,141),(418,230)],'#a97859')
for y in [173,194,215]:d.line([(96-(y-173),y),(260+(y-173)*2,y)],fill='#78513d',width=3)
poly([(85,321),(159,321),(159,519),(85,519)],'#514d40')
poly([(224,307),(310,307),(310,385),(224,385)],'#65736b')
for x in [247,269,291]:d.line([(x,309),(x,384)],fill='#d6bb87',width=6)
poly([(31,253),(391,253),(427,287),(14,287)],'#9b7453')
for x in [38,381]:poly([(x,282),(x+11,282),(x+11,536),(x,536)],'#786447')
poly([(12,519),(400,519),(433,542),(0,542)],'#ad9675')
poly([(0,542),(433,542),(454,565),(0,565)],'#c6ae87')
# Fence behind mango tree.
for x in range(1410,2130,47):poly([(x,400),(x+9,386),(x+18,400),(x+18,510),(x,510)],'#a3926c')
for y in [433,477]:d.rectangle((1400,y,2180,y+9),fill='#897d59')
# Tree with angular paper trunk, separate leaf clusters.
oval((1140,542,1520,595),'#b2a27c')
poly([(1290,567),(1304,404),(1270,290),(1294,268),(1332,370),(1368,277),(1387,286),(1353,414),(1355,562)],'#7b6850')
poly([(1316,422),(1328,553),(1342,555),(1340,422)],'#9b8160','#9b8160')
for cx,cy,rx,ry,col in [(1190,266,133,89,'#667b56'),(1395,245,161,91,'#78895b'),(1286,185,171,103,'#859461'),(1148,197,102,78,'#91a16b'),(1455,188,102,80,'#8e9b63'),(1292,270,151,80,'#7f915f')]:
    pts=[(cx+rx*math.cos(a)*(1+.06*math.sin(7*a)),cy+ry*math.sin(a)) for a in np.linspace(0,2*math.pi,23,endpoint=False)]
    poly(pts,col,col)
for x,y in [(1160,270),(1235,240),(1370,278),(1460,225),(1288,303),(1407,170)]:
    d.line([(x,y-12),(x+2,y)],fill='#666d42',width=2);oval((x-7,y-2,x+8,y+20),'#d7b957')
for i in range(130):
    x=int(rng.integers(0,2200));y=int(rng.integers(590,715))
    d.line([(x,y),(x+int(rng.integers(2,9)),y-2)],fill='#b6a27c',width=1)
BG.save(OUT/'background-original.png')

def smooth(u):
    u=max(0,min(1,u));return u*u*(3-2*u)
def distance(t):
    # Constant-speed middle, eased start and finish. 700 world pixels.
    u=max(0,min(1,t/8));r=.12
    if u<r:q=u*u/(2*r)
    elif u>1-r:q=1-r-(1-u)**2/(2*r)
    else:q=u-r/2
    return 700*q/(1-r)
def pose(t):
    if t<1:return 420,0,1,False
    if t<9:return 420+distance(t-1),distance(t-1),1,True
    if t<13:return 1120,700,(1 if t<12 else -1),False
    if t<21:return 1120-distance(t-13),distance(t-13),-1,True
    return 420,700,-1,False

def render(t):
    x,travel,facing,moving=pose(t)
    # Continuous camera path; holds porch and tree in a single world.
    cam=(x-420)*.69
    im=BG.crop((round(cam),0,round(cam)+W,H)).copy()
    dr=ImageDraw.Draw(im)
    def P(p):return (p[0]-cam,p[1])
    def part(points,col):
        pts=[P(p) for p in points]
        dr.polygon([(a+3,b+4) for a,b in pts],fill='#9e8e70')
        dr.polygon(pts,fill=col);dr.line(pts+[pts[0]],fill='#5f5846',width=2)
    def limb(a,b,width,col):
        vx=b[0]-a[0];vy=b[1]-a[1];ln=max(.01,math.hypot(vx,vy));nx=-vy/ln*width/2;ny=vx/ln*width/2
        part([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)],col)
    def foot(offset):
        # Each stance foot stays fixed in world space; swing advances one stride.
        stride=100;p=travel/stride+offset;k=math.floor(p);u=p-k
        if u<.6:along=(k-offset)*stride+30;lift=0
        else:
            q=(u-.6)/.4;along=(k-offset)*stride+30+stride*smooth(q);lift=23*math.sin(math.pi*q)
        origin=420 if facing==1 else 1120
        return origin+facing*along,574-lift
    phase=2*math.pi*travel/100
    bob=2*math.cos(phase*2) if moving else .5*math.sin(t*2)
    hip=(x,491+bob)
    dr.ellipse((x-cam-49,569,x-cam+51,583),fill='#b3a17c')
    for idx,col in [(1,'#8d704c'),(0,'#b49160')]:
        fx,fy=foot(idx*.5) if moving else (x+(-15 if idx else 15),574)
        # Two-segment IK, forward-bending knee.
        hx=hip[0]+(-5 if idx else 5);hy=hip[1]
        dx,dy=fx-hx,fy-hy;dist=max(1,math.hypot(dx,dy));L=51
        h=math.sqrt(max(0,L*L-(dist/2)**2))
        knee=((hx+fx)/2+facing*dy/dist*h,(hy+fy)/2-facing*dx/dist*h)
        limb((hx,hy),knee,18,col);limb(knee,(fx,fy-5),13,'#bd906a' if idx==0 else '#a67e5d')
        part([(fx-10,fy-8),(fx+10,fy-8),(fx+facing*18,fy),(fx-10,fy)],'#514d42')
    swing=math.sin(phase)*22 if moving else 0
    shoulder=(x,426+bob)
    # Back arm.
    limb((x-12,432+bob),(x-17-facing*swing,466+bob),12,'#658d90')
    limb((x-17-facing*swing,466+bob),(x-facing*swing,493+bob),10,'#af815e')
    part([(x-22,420+bob),(x+19,420+bob),(x+26,482+bob),(x+14,496+bob),(x-23,489+bob)],'#79a4a4')
    part([(x-6,405+bob),(x+8,405+bob),(x+9,426+bob),(x-7,426+bob)],'#c99b72')
    # Head profile, hand-cut silhouette.
    pts=[(-23,-24),(-5,-33),(15,-27),(22,-10),(30,-3),(22,3),(21,18),(7,27),(-14,20),(-24,3)]
    part([(x+facing*a,389+bob+b) for a,b in pts],'#d3a57b')
    hair=[(-24,1),(-26,-22),(-11,-35),(12,-33),(22,-21),(18,-13),(0,-18),(-8,-5),(-16,-9),(-17,5)]
    part([(x+facing*a,389+bob+b) for a,b in hair],'#46483c')
    ex=x+facing*16-cam;ey=383+bob
    if int(t*2)%9!=0:dr.ellipse((ex-2,ey-2,ex+2,ey+2),fill='#3e443a')
    else:dr.line([(ex-2,ey),(ex+3,ey)],fill='#3e443a',width=2)
    dr.line([P((x+facing*19,400+bob)),P((x+facing*13,401+bob))],fill='#7e5d49',width=2)
    elbow=(x+facing*swing+10,460+bob)
    hand=(x+facing*swing+5,487+bob)
    if 9.5<t<11.8:
        reach=smooth((t-9.5)/.6)*(1-smooth((t-11.1)/.7))
        elbow=(elbow[0]+32*reach,elbow[1]-28*reach);hand=(hand[0]+65*reach,hand[1]-57*reach)
    limb((x+10,432+bob),elbow,14,'#8bb2ae');limb(elbow,hand,11,'#d3a57b')
    dr.ellipse((hand[0]-cam-6,hand[1]-5,hand[0]-cam+6,hand[1]+7),fill='#d3a57b',outline='#655b43')
    # Foreground leaves add depth without hiding the action.
    for xx in [35,71,1990,2040]:
        sx=xx-cam*1.12
        dr.polygon([(sx-24,720),(sx,650),(sx+8,720)],fill='#7c8760')
    return im

if __name__=='__main__':
    target=OUT/'goc-xoai-ban-thu-v1.mp4'
    args=['/opt/homebrew/bin/ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(target)]
    proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    for i in range(FPS*DURATION):
        im=render(i/FPS)
        proc.stdin.write(im.tobytes())
        if i in [0,96,192,252,360,456,552]:im.save(OUT/f'frame-{i:04}.jpg')
    proc.stdin.close()
    if proc.wait()!=0:raise RuntimeError('Render failed')
    (OUT/'source-manifest.json').write_text(json.dumps({'duration_seconds':DURATION,'fps':FPS,'resolution':[W,H],'source':'Original procedural vector artwork; exact source assets not found in TikTokSeries','audio':False,'action':'Porch to mango tree, pause and gesture, turn and return. Single continuous shot.','limitations':['Blocking study, not final character artwork','Turn uses profile switch','No dialogue or sound design']},ensure_ascii=False,indent=2))
    print(target)

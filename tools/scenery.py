import math,random
import numpy as np
from PIL import Image
from px import S,NOISE,glyph,hexrgb,BOLD
FIR='06201c 0c3428 184c38 2c6c4c 50946c'; BARK='1c1418 3c2c2c 604840 8c7060'; DARK='0c1018 1c2430 303c4c 4c5c70'; WOOD='381c10 683820 985c34 c88c54'
def fin(s,th=3,seed=0): return s.snow(th,seed).outline().out()
def tree(w,h,ln,trunk=8,depth=6,spread=.5,seed=0):
    s=S(w,h); R=random.Random(seed)
    def br(x,y,a,l,t,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l; n=max(2,int(l))
        for i in range(n+1):
            q=i/n; k=max(.5,t*(1-.35*q)/2); px,py=x+(x2-x)*q,y+(y2-y)*q; y0,y1,x0,x1=[int(v) for v in(max(0,py-k),py+k+1,max(0,px-k),px+k+1)]
            if x1>=w or y0>=h: continue
            s.rect(x0,y0,x1,y1,BARK,.75,.15)
            if d<depth and math.cos(a)**2>.12 and R.random()<.85: s.rect(x0,y0,x1,y0+1,'ffffff')
        if d>0:
            for _ in range(2 if d>2 else 3): br(x2,y2,a+(_*2-1 if d>2 else _-1)*spread*R.uniform(.55,1.2)+R.uniform(-.12,.12),l*R.uniform(.70,.92),t*.62,d-1)
    br(w/2,h,-math.pi/2,ln*.60,trunk,depth); return s
def fir_s(w,h,seed,snowy=.55): return fir(w,h,seed,snowy,raw=True)
def fir(w,h,seed,snowy=.55,lights=False,raw=False):
    s=S(w,h);c=w/2;R=random.Random(seed); s.rect(int(c-w*.05),h-int(h*.1),int(c+w*.05)+1,h,BARK,.8,.2); n=max(4,h//17); 
    for i in range(n):
        q=(i+1)/n; y0=h*.92*(i/n)*.92; y1=y0+h*.92/n*1.75; hw=w/2*(.16+.84*q)
        for x in range(int(c-hw),int(c+hw)+1):
            k=abs(x-c)/hw; jag=R.random()*4+3*((x//3)%2); ya=y0+k*(y1-y0)*.92; yb=min(h-h*.07,y1-k*2-jag+k*4)
            if yb<=ya: continue
            m=s.R(x,int(ya),x+1,int(yb)+1); s.fill(m,FIR,.85-.5*(x-c+hw)/(2*hw)-.35*(s.Y-ya)/max(1,yb-ya))
            if R.random()<snowy+.3: s.fill(s.R(x,int(ya),x+1,int(ya)+1+int(R.random()*h*.03*(1+snowy))),'a8c4ec e4f0ff ffffff',.95-.5*(x-c+hw)/(2*hw))
    if lights:
        for i in range(int(w*1.6)):
            y=R.uniform(.08,.86)*h; hw=w/2*y/h*.8; x=c+R.uniform(-hw,hw); col=R.choice(['ff4040','ffd040','40e0ff','ff70d0','70ff70']); m=s.R(int(x),int(y),int(x)+2,int(y)+2)&s.a; s.fill(m,col); s.g|=m; s.gcol[m]=hexrgb(col)
        m=np.abs(s.X-c)+np.abs(s.Y-5)*1.2<6; s.fill(m,'ffe060 fff8c0',.8); s.g|=m; s.gcol[m]=(255,230,110)
    return s if raw else s.outline().out()
def lamp():
    s=S(46,150);c=23; s.rect(c-2,26,c+2,150,DARK,.95,.3); s.rect(c-5,136,c+5,150,DARK,.8,.3); s.rect(c-3,100,c+3,104,DARK,.9)
    s.line(5,34,41,34,'303c4c',2); s.line(8,34,c,44,'303c4c'); s.line(38,34,c,44,'303c4c'); 
    for x in (6,23,40):
        y=22 if x!=23 else 14; m=(s.X+.5-x)**2+(s.Y+.5-y)**2<34; s.fill(m,'e8c868 ffe8a0 fffce8',.9-.4*(s.Y-y+6)/12); s.g|=m; s.gcol[m]=(255,226,140); s.rect(x-3,y+6,x+3,y+8,DARK); s.rect(x-1,y+7,x+1,34,DARK)
    # Christmas star garland
    for i,(x,y) in enumerate(((c+7,58),(c+12,64),(c+14,72),(c+11,80),(c+6,86))):
        col=('ff4040','ffd040','40e0ff')[i%3]; m=s.R(x,y,x+3,y+3); s.fill(m,col); s.g|=m; s.gcol[m]=hexrgb(col)
    return fin(s,2,3)
def board(lines,bg,fg,w=120,h=58,legs=34,icon=None,border='f4f8ff'):
    s=S(w,h+legs); 
    for x in (w*0.2,w*0.8): s.rect(int(x)-2,h-2,int(x)+3,h+legs,WOOD,.8,.3)
    s.rect(0,4,w,h,border); s.rect(3,7,w-3,h-3,bg,.8,.5); n=len(lines); y=11 if n>2 else 15
    ox=w/2 if not icon else (w+34)/2
    for t,col,sc in lines: s.ctext(t,ox,y,col,sc=sc,bold=True,shadow='101020'); y+=9*sc+3
    if icon: icon(s)
    return fin(s,4,len(lines[0][0]))
def covrig(s):
    for r0,col in ((12,'8c4c14'),(10,'d88c34')):
        d=np.hypot(s.X-21,s.Y-31); m=(d<r0+1)&(d>r0-(6 if r0==12 else 3)); s.fill(m,col)
    for k in range(9): a=k*.7; s.rect(int(21+9*math.cos(a)),int(31+9*math.sin(a)),int(22+9*math.cos(a)),int(32+9*math.sin(a)),'fff4d0')
def cup(s): s.rect(12,26,30,44,'a01420 d8202c f86050',.95,.2); s.ell(31,34,5,6,'d8202c'); s.ell(31,34,2,3,'184878'); s.rect(12,26,30,28,'fff4d0'); [s.line(x,23,x+2,15,'ffffff') for x in (15,20,25)]
def tape(s): s.rect(8,20,36,42,'101020 303048',.8); s.rect(11,23,33,31,'ff70c0 ffd040',.9,.1); s.ell(15,36,4,4,'ffffff'); s.ell(29,36,4,4,'ffffff'); s.ell(15,36,1.5,1.5,'101020'); s.ell(29,36,1.5,1.5,'101020')
def cat(s): s.ell(22,34,11,9,'101020'); s.ell(22,23,8,7,'101020'); s.poly([(14,22),(15,11),(20,18)],'101020'); s.poly([(24,18),(29,11),(30,22)],'101020'); s.rect(18,22,20,24,'ffd040'); s.rect(24,22,26,24,'ffd040'); s.line(32,38,38,22,'101020',3)
def curve_sign(d):
    s=S(66,64)
    for x in (12,52): s.rect(x,44,x+3,64,DARK)
    s.rect(0,8,66,46,'f4f8ff'); s.rect(2,10,64,44,'a01420 d8202c',.8)
    for k in range(3):
        x=(10+k*18) if d>0 else (56-k*18); s.poly([(x,14),(x+d*8,14),(x+d*16,27),(x+d*8,40),(x,40),(x+d*8,27)],'ffffff')
    return fin(s,2,5)
def kmstone(t):
    s=S(30,42); s.ell(15,16,14,15,'a01420 d8202c f86050',top=True); s.rect(1,15,29,42,'98a0b4 d0d4dc f4f2e8',.98,.4); s.ctext(t,15,20,'101830'); s.ctext('KM',15,31,'101830'); return fin(s,4,7)
def snowman():
    s=S(54,78); SN='90a8d8 b8ccf0 e0ecff ffffff'; s.ell(27,60,19,17,SN); s.ell(27,38,13,12,SN); s.ell(27,20,10,10,SN); s.rect(15,9,39,12,'101020'); s.rect(19,0,35,10,'101020 303048',.9,.2); s.rect(19,7,35,9,'d8202c')
    for x in (22,30): s.rect(x,16,x+2,19,'101020')
    s.poly([(27,20),(40,23),(27,24)],'f89038'); s.rect(16,27,38,31,'1858d0'); s.rect(16,29,38,30,'f0c018'); s.rect(32,30,36,42,'d8202c')
    for y in (36,42,54): s.rect(26,y,28,y+2,'101020')
    s.line(14,38,1,24,'604840',2); s.line(40,38,53,26,'604840',2); return fin(s,2,8)
def crowd(seed):
    R=random.Random(seed); s=S(150,62); cols=['a01420 d8202c f86050','0c2050 1858d0 58a0e4','0c5c38 18945c 60d49c','906010 f0c018 ffec80','5c1048 c83c8c ff90d0','484c60 9098b0 e0e4f0','702408 e06418 ffb070']
    for r in range(3):
        for i in range(13):
            x=6+i*11+R.randint(-3,3)+r*3; y=20+r*10+R.randint(-3,3); c=R.choice(cols); s.rect(x-4,y+4,x+5,62,c,.9,.3); s.ell(x+.5,y,3.5,4,'8a4a34 e8a884 fcd0b0'); s.rect(x-3,y-5,x+4,y-1,R.choice(cols),.8,.4); s.rect(x,y-7,x+1,y-5,'ffffff')
            if R.random()<.35: d=R.choice((-1,1)); s.line(x+d*3,y+7,x+d*6,y-5,c.split()[1],2)
            if R.random()<.2:
                s.rect(x+5,y-17,x+6,y+4,'c8d4e4')
                for k,q in enumerate(('1858d0','f0c018','d8202c')): s.rect(x+6+k*3,y-17,x+9+k*3,y-11,q)
    for x in range(0,150,1): s.fill(s.R(x,50,x+1,52),'c8d4e4'); 
    for x in range(0,150,10): s.rect(x,50,x+2,62,'9aa2b4')
    return s.outline().out()
def hut(seed,title):
    s=S(112,92); s.rect(10,40,102,92,WOOD,.85,.4); s.rect(16,48,96,72,'28140c 402010 905820',.9,.6); m=s.R(16,48,96,60); s.g|=m; s.gcol[m]=(255,190,90); R=random.Random(seed)
    for i in range(9): x=18+i*9; s.ell(x+3,68,4,4,R.choice(['d88c34 ffc070','a01420 f86050','18945c 60d49c','f0c018 ffec80']))
    s.rect(12,72,100,77,'c88c54'); s.poly([(0,42),(16,14),(96,14),(112,42)],'70101c a81c28 d83844',.9,.4)
    for x in range(4,110,12): s.poly([(x,42),(x+6,42),(x+12,14) if False else (x+6,46),(x,46)],'ffffff')
    s.rect(18,20,94,33,'f0e8c4'); s.ctext(title,56,23,'701018',bold=True)
    for i in range(14): x=4+i*8; col=('ff4040','ffd040','40e0ff')[i%3]; m=s.R(x,47,x+2,49); s.fill(m,col); s.g|=m; s.gcol[m]=hexrgb(col)
    return fin(s,6,seed)
def bloc(seed,w=170,floors=8,ramp='484c60 747890 a0a4b4 c4c8d0 e4e6e8',acc='c06840'):
    h=floors*22+30; s=S(w+26,h); R=random.Random(seed); s.rect(0,14,w,h,ramp,.8,.62); s.poly([(w,14),(w+26,22),(w+26,h),(w,h)],ramp,.35,.2); s.rect(-1,12,w,16,ramp,.95)
    for f in range(floors):
        y=20+f*22; n=w//24
        for i in range(n):
            x=5+i*24
            s.gc=R.choice(['ffc860','ffe0a0','ffb040','a0d0ff'])
            if i%3==1: s.rect(x-2,y+9,x+20,y+18,acc if R.random()<.6 else 'a0a4b4 c4c8d0',.7); s.rect(x-2,y+8,x+20,y+9,'ffffff'); s.win(x+3,y,12,9)
            else: s.win(x+1,y+2,14,11)
            if R.random()<.45:
                k=s.R(x-2,y,x+18,y+14); s.g&=~k
        s.rect(0,y+19,w,y+20,ramp.split()[1])
    for x in (20,70,120):
        if x<w-10: s.line(x,14,x,2,'1c2430'); s.line(x-5,4,x+5,4,'1c2430'); s.line(x-3,7,x+3,7,'1c2430')
    s.rect(0,h-14,w,h,'303448 4c5068',.7); s.gc='ffe0a0'; s.row(0,w,h-12,7,16,10); return fin(s,4,seed)
def house(seed,wall,roof):
    s=S(140,104); b=104; s.rect(16,54,124,b,wall,.95,.6); s.poly([(4,56),(34,18),(106,18),(136,56)],roof,.9,.35); s.rect(92,6,104,30,'702820 a04838',.8,.4); s.win(28,64,16,18); s.win(94,64,16,18); s.rect(60,64,80,b,'281810 684028',.8,.4); s.ledge(14,126,54,wall); s.gc='ffe0a0'; s.win(62,24,14,12); 
    for i in range(12): col=('ff4040','ffd040','40e0ff','70ff70')[i%4]; m=s.R(10+i*11,57+(i%2),12+i*11,59+(i%2)); s.fill(m,col); s.g|=m; s.gcol[m]=hexrgb(col)
    return fin(s,8,seed)
def stop():
    s=S(104,80); s.rect(4,14,8,80,DARK); s.rect(96,14,100,80,DARK); s.rect(8,20,96,64,'305880 5088b0 90c0dc',.95,.5); s.rect(0,10,104,17,'a01420 d8202c',.8); s.rect(14,60,90,64,WOOD); s.rect(60,22,92,54,'f4f8ff'); s.rect(62,24,90,52,'f0c018 ffec80',.8); s.ctext('BAYON',76,28,'d8202c'); s.ctext('RUN',76,38,'101830')
    for x,c in ((24,'0c2050 1858d0'),(40,'702408 e06418')): s.rect(x-5,40,x+6,66,c,.8,.4); s.ell(x+.5,35,4,5,'e8a884'); s.rect(x-4,28,x+5,33,'2c1810 604030',.8)
    return fin(s,5,2)
def snowpile(seed): s=S(76,28); s.ell(26,30,26,20,'90a8d8 b8ccf0 e0ecff ffffff'); s.ell(50,30,25,26,'90a8d8 b8ccf0 e0ecff ffffff'); return s.outline('7088c0').out()
def bush(): s=S(60,40); [s.ell(x,y,13,12,FIR) for x,y in ((14,28),(30,20),(46,28),(30,30))]; return fin(s,8,4)
def dog():
    s=S(44,34); B='402818 745030 a87848 d0a470'; s.ell(22,18,14,7,B); s.ell(36,10,6,6,B); s.poly([(33,7),(34,0),(38,5)],B); s.rect(39,11,44,14,B); s.rect(37,8,39,10,'101020'); [s.rect(x,20,x+3,34,B,.7,.3) for x in (11,16,28,33)]; s.line(9,16,2,6,'a87848',3); return s.outline().out()
def tramlight():
    s=S(30,110); s.rect(13,40,17,110,DARK,.9,.3); s.rect(4,2,26,42,'101830 1c2850',.8); s.rect(4,2,26,3,'4468a0'); 
    for y,c in ((9,'a01420 ff4848'),(21,'906010 ffd040'),(33,'0c5c38 40e080')): m=(s.X+.5-15)**2+(s.Y+.5-y)**2<26; s.fill(m,c,.9); s.g|=m; s.gcol[m]=hexrgb(c.split()[1])
    return fin(s,3,1)
def gantry(t,ramp,fg,w=430,h=126):
    s=S(w,h); 
    for x in (0,w-12): s.rect(x,8,x+12,h,'303c4c 4c5c70 9aa2b4 d0d8e4',.95,.2); [s.line(x+1,y,x+11,y+10,'1c2430') for y in range(14,h-10,12)]
    s.poly([(8,10),(w//2,16),(w-8,10),(w-8,54),(w//2,60),(8,54)],ramp,.95,.55)
    for x in range(12,w-12,3): 
        k=.5+.5*math.sin(x*.07)+.2*math.sin(x*.19)
        if k<.35: s.fill(s.R(x,12,x+3,58)&s.a&(s.X>12)&(s.X<w-12),ramp,.45)
    s.ctext(t,w/2,24,fg,sc=3,bold=True,shadow='101020')
    for d in (-1,1):   # little palace towers either side of the wording
        cx=w//2+d*(s.tw(t,3,True)//2+24); s.rect(cx-6,30,cx+7,50,'101830 1c2850',.8); s.poly([(cx-7,30),(cx,16),(cx+7,30)],'d8202c'); s.ell(cx+.5,38,4,4,'fff8d8')
    for i in range(38): x=16+i*(w-34)//37; col=('ff4040','ffd040','40e0ff','ff70d0')[i%4]; y=62+int(3*math.sin(i*1.3)); m=s.R(x,y,x+3,y+3); s.fill(m,col); s.g|=m; s.gcol[m]=hexrgb(col)
    return fin(s,4,len(t))
PARTS=('hills','city','blocks','woods','clouds')
def strips():
    """tileable parallax layers, 1024 wide"""
    W=1024; X=np.arange(W); T=2*np.pi*X/W; o={}
    s=S(W,70); h1=34+12*np.sin(T*2+1)+8*np.sin(T*5)+3*np.sin(T*13)
    s.fill(s.Y>70-h1,'6c88c0 98b0dc c4d8f4 e8f2ff',.9-.55*(s.Y-70+h1)/40); R=random.Random(4)
    for i in range(700):
        x=R.randrange(W); y=70-h1[x]+R.random()**1.5*30; k=R.randint(2,5)
        for j in range(k): s.fill(s.R(x-j//2,int(y)-k+j,x+j//2+1,int(y)-k+j+1),'3c5884 587cac',.3+.5*(x%2))
    o['hills']=s.out((0,70))
    s=S(W,76); R=random.Random(9); x=0
    while x<W-12:
        w=R.choice((18,26,34,44)); 
        w=min(w,W-x)
        if W-x-w<16: w=W-x
        t=R.random(); wl=R.choice(['586890 7c8cb4 a4b4d4','6c6480 9088a4 b8b0c4','50648c 7890b8 a4bcdc']); 
        if t<.34:
            h=R.randint(26,46); s.rect(x,76-h,x+w,76,wl,.8,.4)
            for yy in range(76-h+4,74,6):
                for xx in range(x+3,x+w-3,5):
                    if R.random()<.7: m=s.R(xx,yy,xx+2,yy+3); s.fill(m,'30446c'); 
                    if R.random()<.35: s.g|=m; s.gcol[m]=(255,206,120)
        elif t<.86:
            h=R.randint(10,20); s.rect(x,76-h,x+w,76,wl,.9,.5); s.poly([(x-2,76-h),(x+w*.25,76-h-10),(x+w*.75,76-h-10),(x+w+2,76-h)],'5c3c4c 84586c',.8,.3)
            for xx in range(x+3,x+w-4,7): m=s.R(xx,76-h+4,xx+3,76-h+8); s.fill(m,'30446c'); s.g|=m&(R.random()<.6); s.gcol[m]=(255,206,120)
        else:
            c=x+w//2; s.rect(c-6,36,c+6,76,'7c8cb4 a4b4d4 ccd8ec',.9,.4); s.ell(c,36,7,9,'385480 587cac',top=True); s.rect(c,20,c+1,28,'ffe070'); s.rect(x,58,x+w,76,wl,.8,.4)
        x+=w-(R.randint(0,5) if x+w<W else 0)
    s.snow(3,6); 
    for i in range(170): xx=R.randrange(W); k=R.randint(6,13); [s.fill(s.R(xx-j//3,75-k+j,xx+j//3+1,76-k+j),'243c5c 3c5c80',.6) for j in range(k)]; s.fill(s.R(xx,75-k,xx+1,77-k),'e8f2ff')
    o['city']=s.out((0,76))
    s=S(W,76); R=random.Random(21); x=0            # concrete skyline: Podu Ros, Nicolina, the station side
    while x<W-14:
        w=min(R.choice((22,30,44,58)),W-x); w=W-x if W-x-w<16 else w; h=R.randint(30,64); wl=R.choice(['586080 8088a8 acb4cc','6c6070 9c8c9c c8b8c0','505c78 7888a4 a4b4c8']); s.rect(x,76-h,x+w-2,76,wl,.85,.45)
        for yy in range(76-h+4,72,6):
            for xx in range(x+3,x+w-5,5):
                m=s.R(xx,yy,xx+3,yy+3); s.fill(m,'2c3c60')
                if R.random()<.4: s.g|=m; s.gcol[m]=(255,206,120)
        s.rect(x+w//2,76-h-5,x+w//2+1,76-h,'303c4c'); x+=w
    o['blocks']=s.snow(2,8).out((0,76))
    s=S(W,76); R=random.Random(33)                 # forest skyline: Breazu, Bucium, the lakes
    for row,(lo,hi,rp) in enumerate(((34,62,'4c6c98 6888b0'),(20,44,'2c4c70 446890'))):
        for i in range(230):
            xx=int(i*W/230); k=int(lo+(hi-lo)*(.5+.35*math.sin(2*math.pi*xx*3/W+row)+.3*R.random()))
            for j in range(k):
                hw=(j%9)*.45+j*.13
                for off in (-W,0,W): s.rect(math.ceil(xx+off-hw),75-k+j,int(xx+off+hw)+1,76-k+j,'dceaff' if j%9==0 and j>3 else rp,.65,.65)
    o['woods']=s.out((0,76))
    s=S(W,90); R=random.Random(2)
    for i in range(16):
        cx=R.randrange(W); cy=R.randint(30,84); n=R.randint(4,9); bw=R.randint(8,22)
        for j in range(n):
            x=cx+(j-n/2)*bw*.8; r=bw*(.5+.6*math.sin(math.pi*(j+.5)/n)); 
            for off in (-W,0,W): m=(((s.X-x-off)/r)**2+((s.Y-cy)/(r*.55))**2<1)&(s.Y<cy+2); s.fill(m,'a8c0e8 d0e0f8 f4f8ff ffffff',.95-.8*(s.Y-cy+r*.5)/(r*.6+1),1.6)
    o['clouds']=s.out((0,90)); return o
def logo():
    from PIL import ImageDraw
    K=4; L={'B':[[(0,0),(0,100)],[(0,0),(46,0),(60,12),(60,36),(46,48),(0,48)],[(46,48),(64,60),(64,88),(48,100),(0,100)]],'A':[[(0,100),(0,30),(30,0),(64,0),(64,100)],[(0,62),(64,62)]],'Y':[[(0,0),(0,34),(16,50),(48,50),(64,34),(64,0)],[(32,50),(32,100)]],'O':[[(14,0),(50,0),(64,14),(64,86),(50,100),(14,100),(0,86),(0,14),(14,0)]],'N':[[(0,100),(0,0),(12,0),(52,100),(64,100),(64,0)]],'R':[[(0,100),(0,0),(50,0),(64,14),(64,42),(50,54),(0,54)],[(30,54),(64,100)]],'U':[[(0,0),(0,86),(14,100),(50,100),(64,86),(64,0)]]}
    W,H=480,120; im=Image.new('L',(W*K,H*K)); d=ImageDraw.Draw(im); x=26.0; sx=.50; sy=.62
    for ch in 'BAYON RUN':
        if ch==' ': x+=20; continue
        for pl in L[ch]:
            p=[(int((x+a*sx+(100-b)*sy*.28)*K),int((30+b*sy)*K)) for a,b in pl]; d.line(p,fill=255,width=int(11*K),joint='curve')
            for q in p: d.ellipse([q[0]-5.5*K,q[1]-5.5*K,q[0]+5.5*K,q[1]+5.5*K],fill=255)
        x+=64*sx+17
    im=im.crop(im.getbbox()); m=np.array(im.resize((292,int(im.height*292/im.width)),Image.LANCZOS))>127; h,w=m.shape; s=S(w+16,h+22); M=np.zeros((s.h,s.w),bool); M[8:8+h,4:4+w]=m
    for k in range(6,0,-1): s.fill(np.roll(np.roll(M,k,0),k,1),'14083c 3c1068 801c80',.9-k*.12)
    e=M.copy(); 
    for dx in (-2,-1,0,1,2):
        for dy in (-2,-1,0,1,2): e|=np.roll(np.roll(M,dx,1),dy,0)
    s.fill(e,'ffffff'); t=(s.Y-8)/h; up=M&(t<.52); dn=M&~up
    s.fill(up,'1840a8 2878e0 50b8ff a8ecff ffffff',.08+t/.52*.95); s.fill(dn,'70104c c81c4c f85028 ffa030 ffe860',1-(t-.52)/.48*1.05); s.fill(M&(np.abs(t-.52)<.02),'ffffff')
    a=M.copy(); top=e&~np.roll(e,1,0)
    for y,x in zip(*np.nonzero(top)):
        n=2+int(3*(math.sin(x*.35)+1)*.5+3*NOISE[3,x//3]); 
        for i in range(-2,n): 
            if 0<=y+i<s.h: s.c[y+i,x]=(255,255,255) if i<n-1 else (176,200,240); s.a[y+i,x]=1
    return s.outline('140a30').out()
def font():
    s=S(8*64,11); s.a[:]=0; chars=''.join(chr(i) for i in range(32,91))+'ĂÂÎȘȚ'
    for i,ch in enumerate(chars):
        g=BOLD(glyph(ch),ch); s.a[0:10,i*8:i*8+6]=g; s.c[0:10,i*8:i*8+6][g]=255
    return Image.fromarray(np.dstack([s.c,s.a*np.uint8(255)]))
def build():
    Wt='ffffff'; Y='ffe860'
    o={f'fir{i}':fir(*a) for i,a in enumerate(((78,150,1),(96,176,2,.8),(60,104,3,.4)))}; o['xmas']=fir(130,220,5,.3,True)
    o['tree0']=tree(170,170,58,9,7,.42,3).out(); o['tree1']=tree(150,186,64,8,7,.36,8).out(); o['poplar']=tree(70,200,66,7,7,.15,5).out()
    o['lamp']=lamp(); o['light']=tramlight(); o['left']=curve_sign(-1); o['right']=curve_sign(1); o['snowman']=snowman(); o['crowd0']=crowd(1); o['crowd1']=crowd(2); o['crowd2']=crowd(3)
    o['hut0']=hut(1,'COVRIGI'); o['hut1']=hut(2,'VIN FIERT'); o['hut2']=hut(3,'TURTA DULCE'); o['stop']=stop(); o['pile']=snowpile(1); o['bush']=bush(); o['dog']=dog()
    o['bloc0']=bloc(1); o['bloc1']=bloc(2,146,10,'584c48 887468 b09c8c d0c0b0 ece4d8','28785c'); o['bloc2']=bloc(3,194,5,'5c4c50 907c7c b8a4a0 dcccc4 f4ece4','1858d0')
    o['house0']=house(1,'6c7490 a4acc0 d4dae6 fffcf0','5c1c18 903028 c04c38'); o['house1']=house(2,'184878 2868a0 5898cc 98c8ec','303c4c 4c5c70 74849a'); o['house2']=house(3,'906010 c89030 f0c860 fff0b0','183c30 28604c 409070')
    o['b_covrigi']=board([('COVRIGI',Y,1),('CALZI!',Wt,1)],'5c1c10 a03418',Y,icon=covrig); o['b_ceai']=board([('CEAI',Wt,2),('DE TEI',Y,1)],'0c4030 187050',Y,icon=cup); o['b_fm']=board([('BAYON',Y,1),('FM 86.0',Wt,1)],'2c1068 6c1c90',Y,icon=tape); o['b_cat']=board([('PISICA',Y,1),('NEAGRA',Wt,1)],'a0b8dc e8f2ff',Y,icon=cat,border='d8202c')
    o['b_copou']=board([('COPOU',Wt,2),('< 2 KM',Y,1)],'0c2850 184884',Wt); o['b_iasi']=board([('IAȘI',Wt,3)],'0c2850 184884',Wt); o['b_drift']=board([('DERAPAJ',Y,1),('MAXIM!',Wt,2)],'a01420 e83838',Y); o['b_gheata']=board([('ATENȚIE',Wt,1),('GHEAȚĂ',Y,2)],'184884 3c84d4',Y); o['b_tei']=board([('ORAȘUL',Wt,1),('TEILOR',Y,2)],'0c5038 209060',Y)
    for i in (1,2,3): o[f'km{i}']=kmstone(str(i*7))
    o['start']=gantry('START','c4d4e4 e4eef8 ffffff','d8202c'); o['check']=gantry('CHECKPOINT','0c2850 184884 2c70bc','ffe860'); o['finish']=gantry('SOSIRE','a01420 d8202c f04040','ffffff'); return o

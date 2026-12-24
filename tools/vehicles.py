import numpy as np
from voxel import Model
RUB='0a0a12 14141e 22222e 343442'; 
def common(m):
    m.mat('rub',RUB); m.mat('rim','3a3e50 666c80 9aa2b4 d0d8e4 ffffff'); m.mat('blk','08080e 101018 1a1a26 2a2a3a 44445a')
    m.mat('chr','4a5066 7c849a b4bccc e4eaf2 ffffff'); m.mat('gls','141c34 1e2c50 30487a 5c80b0 a8d0e8')
    m.mat('red','6a0a14 a01420 d8202c ff4838',('brake','ff5a3c')); m.mat('amb','8a4408 c86c10 f8a020 ffc850')
    m.mat('snw','8898c8 b4c4e4 dce8f8 ffffff ffffff'); m.mat('wht','6c7490 a4acc0 d4dae6 f4f6fa ffffff')
    m.mat('plt','a8b0c0 d8dce4 f4f6fa ffffff'); m.mat('skn','8a4a34 c0785a e8a884 fcd0b0'); m.mat('sus','08080e 0e0e16 16161f')
def smooth(z,pts): return np.interp(z,[p[0] for p in pts],[p[1] for p in pts]).astype(np.float32)

def sedan(ramp):
    m=Model(1.9,1.6,4.4,36); common(m); m.mat('bod',ramp); x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    top=smooth(z,[(0,.86),(.1,.92),(1.0,.95),(2.9,.95),(4.0,.86),(4.3,.78)])
    hw=smooth(z,[(0,.78),(.2,.81),(4.0,.81),(4.3,.75)])
    ty=np.clip((y-.5)/(top-.5),0,1); m.put((z>.05)&(z<4.3)&(y>.24)&(y<top)&(ax<hw*(1-ty**5)**.2),'bod')
    zr=smooth(y,[(0,0)]) if False else None
    t=np.clip((y-.93)/.47,0,1); cab=(y>.9)&(y<1.42)&(z>.85+t*.55)&(z<3.05-t*.65)&(ax<.76-t*.13)
    m.put(cab,'bod')
    g=cab&(y>.99)&(y<1.32)
    m.paint(g&(z<.93+t*.55)&(ax<.66-t*.12),'gls'); m.paint(g&(z>2.97-t*.65)&(ax<.66-t*.12),'gls')
    m.paint(g&(ax>.70-t*.13)&(((z>1.25+t*.3)&(z<1.95))|((z>2.03)&(z<2.8-t*.5))),'gls')
    m.put((y>1.40)&(y<1.47)&(z>1.45)&(z<2.4)&(ax<.6),'snw'); m.put((y>.9)&(y<1.0)&(z>.12)&(z<.75)&(ax<.62)&(y<top+.045),'snw')
    m.put((z<.12)&(y>.34)&(y<.45)&(ax<.82),'chr'); m.put((z>4.25)&(y>.34)&(y<.45)&(ax<.82),'chr')
    r=z<.22
    m.paint(r&(y>.56)&(y<.74)&(ax>.50)&(ax<.68),'red'); m.paint(r&(y>.56)&(y<.74)&(ax>=.68)&(ax<.78),'amb')
    m.put((z<.1)&(y>.52)&(y<.63)&(ax<.24),'plt'); m.paint((z<.1)&(y>.555)&(y<.595)&(ax<.19)&(np.floor(x*22)%2==0),'blk')
    m.paint((ax>.79)&(np.abs(y-.66)<.015),'chr'); m.paint((z>4.15)&(y>.55)&(y<.75)&(ax<.7),'blk'); m.paint((z>4.15)&(y>.55)&(y<.75)&(ax>.42)&(ax<.7),'wht')
    for cz in (.85,3.4):
        m.put(((y-.3)**2+(z-cz)**2<.36**2)&(ax>.6),None); m.put(m.wheel(.29,cz,.29,.58,.78),'rub'); m.put(m.wheel(.29,cz,.16,.7,.79),'rim')
    m.put(m.box(-.55,.55,.2,.26,.2,4.1),'sus')
    return m.bake()

def hatch():  # little boxy city hatch with a fir tree on the roof
    m=Model(1.8,2.2,3.6,36); common(m); m.mat('bod','5c3c08 a06c10 dc9c18 f8c830 ffec80'); m.mat('fir','082818 104428 1c6438 34884c'); m.mat('trk','3c2010 6c4020 98602c')
    x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    m.put((z>.1)&(z<3.3)&(y>.24)&(y<.92)&(ax<.75),'bod'); t=np.clip((y-.9)/.5,0,1)
    cab=(y>.88)&(y<1.45)&(z>.16+t*.22)&(z<2.6-t*.6)&(ax<.74-t*.1); m.put(cab,'bod')
    g=cab&(y>.98)&(y<1.34); m.paint(g&(z<.26+t*.22)&(ax<.6),'gls'); m.paint(g&(ax>.67-t*.1)&(z>.55)&(z<2.2-t*.4),'gls'); m.paint(g&(z>2.5-t*.6)&(ax<.62),'gls')
    m.paint((z<.2)&(y>.6)&(y<.84)&(ax>.58),'red'); m.put((z<.14)&(z>.04)&(y>.34)&(y<.46)&(ax<.78),'blk'); m.put((z<.1)&(z>.03)&(y>.55)&(y<.66)&(ax<.22),'plt')
    for cz in (.65,2.65): m.put(((y-.28)**2+(z-cz)**2<.34**2)&(ax>.55),None); m.put(m.wheel(.27,cz,.27,.55,.73),'rub'); m.put(m.wheel(.27,cz,.15,.66,.74),'rim')
    rr=np.interp(z,[-.1,.15,.5,3.3],[.05,.42,.40,.05]).astype(np.float32); jag=.07*np.sin(z*28)+.05*np.sin(np.arctan2(y-1.78,x)*9+z*12)
    m.put((z>.05)&(z<3.4)&(x**2+(y-1.78)**2<(rr+jag*rr*1.6)**2),'fir'); m.put((x**2+(y-1.78)**2<.06**2)&(z<.4),'trk')
    m.paint((y>1.98+.05*np.sin(z*15+x*20)),'snw'); m.paint((np.abs(z-1.0)<.03)&(y>1.4),'red')
    return m.bake()

def truck():
    m=Model(2.7,3.4,7.0,30); common(m); m.mat('cab','0c2c50 144878 2068a4 4494d0'); m.mat('tar','20341c 344c28 4c6838 6c8850'); m.mat('wod','402410 6c4020 94602c b88040')
    x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    m.put(m.box(-.9,.9,.5,.8,.1,6.6),'sus'); m.put(m.box(-1.22,1.22,.85,1.55,.1,4.8),'wod')
    for sy in (1.08,1.31): m.paint((np.abs(y-sy)<.025)&(z<4.9),'blk')
    for sx in (-.8,0,.8): m.paint((np.abs(x-sx)<.04)&(z<.2)&(y<1.6),'blk')
    m.put((z>.12)&(z<4.75)&(y>1.5)&(y<3.05-.30*(ax/1.2)**4)&(ax<1.2),'tar'); m.paint((y>1.55)&(np.abs((z%1.1)-.5)<.035)&(z>.2)&(z<4.7),'blk')
    m.paint((z<.2)&(np.abs(x+.0)<.02)&(y>1.6),'blk'); m.put((z>.2)&(z<4.7)&(y>2.98-.30*(ax/1.2)**4)&(y<3.18-.30*(ax/1.2)**4)&(ax<1.12),'snw')
    m.put((z>5.0)&(z<6.6)&(y>.6)&(y<2.6)&(ax<1.15),'cab'); m.paint((z>5.3)&(z<6.3)&(y>1.7)&(y<2.35),'gls'); m.paint((z>6.4)&(y>1.7)&(y<2.35)&(ax<1),'gls')
    m.put((z<.2)&(y>.62)&(y<.84)&(ax>.75)&(ax<1.15),'blk'); m.put((z<.14)&(y>.65)&(y<.81)&(ax>.8)&(ax<1.0),'red'); m.put((z<.14)&(y>.65)&(y<.81)&(ax>=1.0)&(ax<1.12),'amb')
    m.put((z<.14)&(y>.6)&(y<.8)&(ax<.3),'plt'); m.paint((z<.1)&(y>.66)&(y<.74)&(ax<.24)&(np.floor(x*14)%2==0),'blk')
    for cz in (1.0,2.1,5.7): m.put(m.wheel(.5,cz,.5,.62,1.16),'rub'); m.put(m.wheel(.5,cz,.26,1.05,1.18),'rim')
    m.put(m.box(-1.1,-.65,.18,.5,.35,.42),'blk'); m.put(m.box(.65,1.1,.18,.5,.35,.42),'blk')
    return m.bake()

def coach(kind):
    L=11 if kind=='tram' else 9; m=Model(2.7,3.9,L,28); common(m); x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    if kind=='tram': m.mat('lo','6c0c14 a01820 cc2c2c ec5444'); m.mat('hi','a08048 d4b470 f0dca0 fff4cc'); W,T=1.1,3.1
    else: m.mat('lo','0c4448 14686c 209494 48c0b8'); m.mat('hi','8890a4 c0c8d4 e8ecf0 ffffff'); W,T=1.22,2.95
    m.mat('win','141c34 1e2c50 30487a 5c80b0 a8d0e8',('glow','ffd070'))
    ty=np.clip((y-2.3)/(T-2.3),0,1); rear=np.clip((.5-z)/.5,0,1); front=np.clip((z-L+.7)/.5,0,1)
    b=(z>.08)&(z<L-.2)&(y>.38)&(y<T)&(ax<W*(1-ty**4)**.22*(1-.10*rear**2-.10*front**2)); m.put(b,'hi'); m.paint(y<1.35,'lo'); m.paint(np.abs(y-1.35)<.03,'chr'); m.paint((y>2.45)&(y<2.58),'lo')
    m.paint((z<.4)&(y>1.5)&(y<2.35)&(ax<W*.78)&(np.abs(ax-.36)>.03),'win')
    m.paint((ax>W*.93)&(y>1.5)&(y<2.35)&((z%1.05)>.14)&(z>.5)&(z<L-.8),'win'); m.paint((z>L-.6)&(y>1.4)&(y<2.35)&(ax<.95),'win')
    m.paint((ax>W*.93)&(y>.5)&(y<2.3)&(np.abs((z%4)-2)<.04),'blk')
    m.paint((z<.35)&(y>.72)&(y<.94)&(ax>.68)&(ax<.92),'red'); m.paint((z<.35)&(y>1.0)&(y<1.14)&(ax>.68)&(ax<.92),'amb')
    m.put((y>.3)&(y<.5)&(z>.0)&(z<.25)&(ax<.9),'blk'); m.put((y>T-.06)&(y<T+.1)&(z>.4)&(z<L-.6)&(ax<W*.72),'snw')
    m.paint((z<.3)&(y>2.62)&(y<2.88)&(ax<.52),'blk')
    # route number
    pts={'1':['010','110','010','010','111'],'3':['111','001','011','001','111'],'8':['111','101','111','101','111'],'6':['111','100','111','101','111']}
    for cx,ch in ((-.2,'1' if kind=='tram' else '2'),(.06,'3' if kind=='tram' else '8')):
        for j,row in enumerate(pts.get(ch,['111','001','111','100','111'])):
            for i,c in enumerate(row):
                if c=='1': m.paint((z<.3)&(x>cx+i*.045)&(x<cx+i*.045+.05)&(y<2.86-j*.044)&(y>2.81-j*.044),'amb')
    for cz in ((1.3,2.4,L-3,L-1.9) if kind=='tram' else (2.0,L-2.0)):
        m.put(m.wheel(.42,cz,.42,.7,W-.03),'rub'); m.put(m.wheel(.42,cz,.22,W-.1,W-.01),'rim')
    if kind=='tram':
        m.put((np.abs(z-4.5)<.35)&(y>T+.05)&(y<T+.2)&(ax<.6),'blk')
        for s in (0,1): u=(y-T-.15)/.5; m.put((y>T+.1)&(y<T+.62)&(np.abs(z-(4.1 if s else 4.9)-(u*.4 if s else -u*.4))<.05)&(np.abs(ax-.35)<.04),'blk')
        m.put((np.abs(y-T-.63)<.03)&(np.abs(z-4.5)<.08)&(ax<.8),'blk')
    return m.bake()

def sleigh():
    m=Model(2.0,2.4,5.2,36); common(m); x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    m.mat('wod','401c10 703418 a05828 c88448'); m.mat('hay','886018 b88828 e0b440 f8dc78'); m.mat('hor','2c1810 50301c 78482c a06c48'); m.mat('coa','40301c 685030 947448 bc9c68'); m.mat('hat','14100e 241c18 3c302a'); m.mat('rug','70101c a81c28 dc3c38 f87860')
    m.put((np.abs(ax-.55)<.05)&(z>.1)&(z<2.6)&(y>.0)&(y<.1),'blk'); m.put((np.abs(ax-.55)<.05)&(z>2.5)&(z<2.9)&(np.abs(y-(z-2.5)*1.1)<.06),'blk')
    for zz in (.5,1.3,2.1): m.put((np.abs(ax-.55)<.04)&(np.abs(z-zz)<.05)&(y<.42),'wod')
    m.put(m.box(-.72,.72,.4,.85,.2,2.3),'wod'); m.paint((np.abs(y-.62)<.02),'blk'); m.put(m.ell(0,.95,.95,.66,.38,.72),'hay'); m.put(m.box(-.73,.73,.62,.9,.14,.3),'rug'); m.paint((y>.7)&(y<.8)&(z<.4)&(np.floor(x*7)%2==0),'hay')
    m.put(m.ell(0,1.25,1.9,.30,.42,.24),'coa'); m.put(m.ell(0,1.74,1.92,.13,.15,.13),'skn'); m.put(m.ell(0,1.88,1.92,.17,.17,.17),'hat')
    m.put(m.ell(0,1.18,3.9,.30,.34,.78),'hor'); m.put(m.ell(0,1.62,4.6,.13,.42,.2),'hor'); m.put(m.ell(0,1.92,4.85,.12,.14,.28),'hor')
    for sx in (-.17,.17):
        for zz in (3.3,4.4): m.put(m.box(sx-.06,sx+.06,0,1.0,zz-.07,zz+.07),'hor')
        m.put(m.ell(sx*.5,2.1,4.7,.04,.11,.04),'hor')
    m.put(m.ell(0,1.0,3.08,.07,.4,.09),'hat'); m.put((np.abs(ax-.4)<.03)&(z>2.2)&(z<4.3)&(np.abs(y-.9)<.03),'wod'); m.put(((x**2+(y-1.55)**2)**.5<.5)&((x**2+(y-1.55)**2)**.5>.43)&(np.abs(z-4.4)<.04)&(y>1.4),'rug')
    m.put(m.box(-.12,.12,.45,.56,.12,.2),'red')
    return m.bake()

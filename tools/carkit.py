"""Shared parts for the player cars in tools/cars/: body shells, lamps, plate, badges, monster wheels."""
import numpy as np
from voxel import Model
from vehicles import common, smooth
PLATE='IS 99 MVC'; TAIL=.35      # TAIL: the rear bumper sits this far into the voxel grid
FONT={k:v.split() for k,v in {'A':'.#. #.# ### #.# #.#','B':'##. #.# ##. #.# ##.','C':'### #.. #.. #.. ###','E':'### #.. ##. #.. ###','F':'### #.. ##. #.. #..','H':'#.# #.# ### #.# #.#','K':'#.# #.# ##. #.# #.#','8':'### #.# ### #.# ###','I':'# # # # #','L':'#.. #.. #.. #.. ###','M':'#...# ##.## #.#.# #...# #...#',
 'N':'#..# ##.# #.## #..# #..#','O':'### #.# #.# #.# ###','P':'### #.# ### #.. #..','R':'##. #.# ##. #.# #.#','S':'### #.. ### ..# ###','T':'### .#. .#. .#. .#.','U':'#.# #.# #.# #.# ###','V':'#.# #.# #.# #.# .#.','Y':'#.# #.# .#. .#. .#.',
 '0':'### #.# #.# #.# ###','2':'### ..# ### #.. ###','3':'### ..# ### ..# ###','4':'#.# #.# ### ..# ..#','9':'### #.# ### ..# ###'}.items()}
def word(t,gap=1,space=2):
    rows=['']*5
    for i,ch in enumerate(t):
        g=['.'*space]*5 if ch==' ' else [r+('.'*gap if i<len(t)-1 else '') for r in FONT[ch]]; rows=[a+b for a,b in zip(rows,g)]
    return rows
def plate(m,ytop,plane=TAIL,z0=-.04,z1=.09,front=3.2,text=PLATE):
    t=word(text); w=len(t[0]); body=['w'*(w+3)]+['w'+r.replace('.','w')+'ww' for r in t]+['g'*(w+3)]
    eu=['bbb','byb','bbb','bbb','byb','bbb','bbb']; rows=['k'*(w+8)]+['k'+e+b+'k' for e,b in zip(eu,body)]+['k'*(w+8)]
    pal={'#':'101018','w':'fcfcff','g':'c4c8d8','b':'1848c8','y':'ffe040','k':'14141c'}
    m.decal(rows,pal,0,ytop,plane,z0,z1); m.front=lambda:m.decal(rows,pal,0,.58,plane,front,front+.09,flip=True)
VW=['..ccccc..','.ccbbbcc.','cbcbcbcbc','cbbcbcbbc','ccbbcbbcc','cbcbcbcbc','.cbcbcbc.','..ccccc..']; VWP={'c':'f0f4fc','b':'1c3468'}
RINGS=['.###.###.###.###.','#...#...#...#...#','#...#...#...#...#','#...#...#...#...#','.###.###.###.###.']
BMW=['..kkkkk..','.kbbkwwk.','kbbbkwwwk','kbbbkwwwk','kkkkkkkkk','kwwwkbbbk','kwwwkbbbk','.kwwkbbk.','..kkkkk..']; BMWP={'k':'e8ecf4','b':'2090f0','w':'ffffff'}; BMW=[r.replace('w','W') for r in BMW]; BMWP={'k':'101018','b':'30a0ff','W':'ffffff'}
SKODA=['..ccccc..','.cgggggc.','cggwgwggc','cgwwwwwgc','cggwgwggc','cgggwgggc','.cgwggwc.','..ccccc..']; SKODAP={'c':'f0f4fc','g':'14502c','w':'b0f0b8'}
def badge(m,rows,pal,xc,ytop,z1=.24,base='bod',deep=0.): m.decal(rows,pal,xc,ytop,TAIL+deep,-.2,z1,base=base)
def shell(kind,ramp,wide=1.,rim=None):
    """kind: sedan | wagon | hatch. Returns the model and handy masks."""
    m=Model(2.7,2.75,3.9,44); common(m); x,y,z=m.x,m.y,m.z; ax=np.abs(x); z=z-TAIL; m.z=z
    m.mat('bod',ramp); m.mat('pia','06060c 0c0c16 1c1e2e 4c5470'); m.mat('hed','90b0d8 d8ecff ffffff'); m.mat('lam','400810 780c18 a81420 d83038')
    if rim: m.mat('rim',rim)
    sed=kind=='sedan'; H=1.04 if sed else 1.10
    hw=wide*smooth(z,[(0,.84),(.25,.93),(.7,.97),(1.6,.91),(2.5,.96),(3.0,.88),(3.25,.68)])
    top=smooth(z,[(0,H-.02),(.12,H+.02),(.7,H),(2.0,1.08),(2.3,1.04),(3.0,.90),(3.25,.76)])
    rz=smooth(y,[(.2,.10),(.34,.02),(.58,.0),(.66,.07),(H,.05 if sed else .07),(1.7,.10 if sed else (.24 if kind=='wagon' else .48))])
    ty=np.clip((y-.62)/(top-.62),0,1); tuck=1-.10*np.clip((.5-y)/.25,0,1)
    m.put((z>rz)&(z<3.25)&(y>.25)&(y<top)&(ax<hw*tuck*(1-ty**5)**.18),'bod')
    m.paint((ax>.8)&(np.abs(y-(.86+.04*(z-1.2)))<.018)&(z>.8)&(z<2.2),'pia')
    R=1.60 if sed else 1.68; t=np.clip((y-1.03)/(R-1.03),0,1); fz=2.40-t*.92; bz=(.42+t*.50) if sed else rz; cw=wide*(.86-t*.17)
    cab=(y>1.0)&(y<R)&(z>bz)&(z<fz)&(ax<cw*(1-.14*np.clip((t-.8)/.2,0,1))); m.put(cab,'bod')
    g=cab&(y>1.10)&(y<R-.10); side=g&(ax>cw-.08)
    m.paint(side&(z>bz+(.22 if sed else .16))&(z<fz-.13),'gls')
    for pz in ((1.40,) if kind!='wagon' else (1.50,.80)): m.paint(side&(np.abs(z-pz)<.045),'pia')
    m.paint(cab&(ax>cw-.09)&(np.abs(y-1.08)<.022)&(z>bz+.05)&(z<2.25),'chr' if kind!='hatch' else 'pia')
    m.paint(cab&(z>fz-.10)&(ax<cw-.10)&(y>1.09)&(y<R-.08),'gls')
    back=cab&(z<bz+.10)&(y>(1.09 if sed else 1.17))&(y<R-.09); m.paint(back&(ax<cw-.09),'pia'); m.paint(back&(ax<cw-.12)&(y>(1.10 if sed else 1.20))&(y<R-.11),'gls')
    for i in range(3): m.paint(back&(ax<cw-.13)&(np.abs(y-(1.24+i*.09))<.008),'pia')          # heater wires
    m.paint(cab&(z<bz+.11)&(np.abs(y-(R-.085))<.018)&(ax<.16),'red')                             # high brake light
    if not sed: m.put((y>R-.05)&(y<R+.02)&(z>.10+(0 if kind=='wagon' else .2))&(z<.62)&(ax<cw-.02),'bod')
    # nose
    f=z>2.8; m.paint(f&(y>.38)&(y<.56)&(ax<.72),'pia'); m.paint((z>2.68)&(y>.62)&(y<.82)&(ax>.46)&(y>.62+(.85-ax)*.12),'pia'); m.paint((z>2.68)&(y>.65)&(y<.79)&(ax>.50)&(ax<.86),'hed')
    return m,x,y,z,ax,(z<rz+.10)&(z<.5),cab,fz,cw,R
def lamps(m,rear,mask,inner=None):
    m.paint(rear&mask,'lam')
    if inner is not None: m.paint(rear&mask&inner,'red')
def pipes(m,xs,r=.085,y0=.32):
    x,y,z=m.x,m.y,m.z
    for sx in xs: q=(x-sx)**2+(y-y0)**2; m.put((q<r**2)&(z<.4)&(z>-.08),'chr'); m.paint((q<(r-.03)**2)&(z<.0),'pia')
def wheels(m,phase,spokes=5,hub='chr'):
    m.front(); x,y,z=m.x,m.y,m.z; ax=np.abs(x)
    for cz in (.62,2.55):
        q=(y-.44)**2+(z-cz)**2; m.put((q<.56**2)&(ax>.84)&(ax<1.02)&(y>.32),'bod'); m.put((q<.49**2)&(ax>.60),None)
        m.put(m.wheel(.44,cz,.44,.66,1.10),'rub'); th=np.arctan2(y-.44,z-cz)+phase*2*np.pi/spokes/4
        m.paint(m.wheel(.44,cz,.45,.6,1.2)&(np.abs(((x*11)%1)-.5)<.12)&(q>.40**2),'blk')
        m.paint(m.wheel(.44,cz,.31,1.05,1.2),'rim'); m.paint(m.wheel(.44,cz,.26,1.05,1.2)&(q>.08**2)&(np.cos(th*spokes)<-.15),'blk'); m.paint(m.wheel(.44,cz,.06,1.05,1.2),hub)
def mirrors(m,mat='bod'):
    for s in (-1,1): m.put(m.ell(s*1.02,1.14,2.02,.13,.09,.08),mat); m.paint(m.ell(s*1.02,1.14,1.95,.10,.065,.05),'gls')
def roofsnow(m,cw,R,z0,z1): m.put((m.y>R-.03)&(m.y<R+.035+.02*np.sin(m.x*9+m.z*7))&(m.z>z0)&(m.z<z1)&(np.abs(m.x)<cw.min()-.05),'snw')

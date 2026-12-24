"""VW Passat B6 estate, black, one million kilometres. Gag: moving house, with a plough on the front."""
import numpy as np
from carkit import *
META=dict(id='passat',name='VW PASSAT TDI',short='PASSAT',year=2007,order=4,topSpeed=287,accel=.94,grip=1.08,drift=.95,ability='tank')
def build(phase=0):
    m,x,y,z,ax,rear,cab,fz,cw,R=shell('wagon','050508 0a0a12 12121e 1c1c2c 2c2e44 7c80a8',1.0)
    m.mat('car','5c1420 982838 d05058 f09080'); m.mat('cr2','c8a040 f0d070 fff0b0'); m.mat('wod','4c2810 80481c b47434 e0a860'); m.mat('mtl','404858 707c90 b0bccc'); m.mat('plo','a86008 e89010 ffc030 ffe890'); m.mat('sui','183c50 2c6c84 58a4b8')
    m.paint((ax>.86)&(np.abs(y-.62)<.018)&(z>.9)&(z<2.2),'chr')
    a=(ax>.52)&(y>.80)&(y<1.06); lamps(m,rear,a,(((ax-.80)**2+(y-.93)**2<.085**2)|((ax-.62)**2+(y-.93)**2<.065**2)))                                # round LED lamps
    for c,r in ((.80,.035),(.62,.025)): m.paint(rear&((ax-c)**2+(y-.93)**2<r**2),'wht')
    badge(m,VW,VWP,0,1.14); badge(m,word('PASSAT'),{'#':'f0f4fc'},0,.925); plate(m,.78,text='NT 98 KPR'); m.paint(rear&(np.abs(y-.53)<.014)&(ax<.86),'chr')
    m.paint((z<.3)&(y<.38)&(ax<.7),'pia'); pipes(m,(-.62,-.44),.07)
    f=z>2.9; m.paint(f&(y>.40)&(y<.88)&(ax<.36),'pia'); m.paint(f&(y>.40)&(y<.90)&(np.abs(ax-.38)<.03),'chr'); m.decal(VW,VWP,0,.86,TAIL,2.9,3.4,base='pia',flip=True)
    wheels(m,phase,8); mirrors(m)
    m.put((np.abs(z-3.38-.10*((y-.42)/.3)**2-.04*ax)<.045)&(y>.10)&(y<.74)&(ax<1.12),'plo'); m.paint((z>3.2)&(np.abs(((x+y)*4)%2-.5)<.5)&(y>.60),'blk')         # plough
    for s in (-.62,.62): m.put((np.abs(x-s)<.03)&(np.abs(y-(R+.09))<.028)&(z>.25)&(z<1.9),'chr')
    b=.02*np.sin(phase*1.57); y0=R+.13
    q=(x+.42)**2+(y-y0-.15-b)**2; m.put((q<.17**2)&(z>.06)&(z<2.0),'car'); m.paint((q<.17**2)&(z<.10)&(np.sin(np.sqrt(q)*75+np.arctan2(y-y0-.15,x+.42))>0),'cr2'); m.paint((q<.18**2)&(np.abs((z*4)%1-.5)<.10),'cr2')  # rolled carpet
    q=(x-.16)**2+(y-y0-.24)**2; rr=.21+.04*np.clip(1-((z-.75)/.38)**2,0,1); m.put((q<rr**2)&(z>.38)&(z<1.12),'wod'); m.paint((q<.3**2)&(q>.0)&((np.abs(z-.50)<.035)|(np.abs(z-1.0)<.035))&(y>y0-.05)&(q<(rr+.01)**2)&(x>-.12)&(x<.44),'mtl'); m.paint((q<.05**2)&(z<.42),'pia')   # barrel of wine
    m.put(m.box(.42,.70,y0-.04,y0+.34,.35,.95),'sui'); m.paint(m.box(.41,.71,y0+.10,y0+.15,.3,1.0),'cr2');
    return m.bake()

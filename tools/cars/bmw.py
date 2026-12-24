"""BMW 3 Series (F30), graphite. Gag: a wing taller than the car's résumé, plus antlers."""
import numpy as np
from carkit import *
META=dict(id='bmw',name='BMW 3 SERIES F30',short='BMW',year=2016,order=3,topSpeed=298,accel=1.06,grip=.92,drift=1.2,ability='drift')
def build(phase=0):
    m,x,y,z,ax,rear,cab,fz,cw,R=shell('sedan','08080a 121114 1e1d22 2c2a30 424048 9a98a4',1.02)
    m.mat('m1','1870b0 38a8f0 90d8ff'); m.mat('m2','101c60 2038a0 4060d8'); m.mat('m3','90101c e02030 ff6050'); m.mat('ant','4c2c14 84542c bc8850 e4bc84'); m.mat('nos','a01020 f02038 ff90a0',('brake','ff3040'))
    a=(ax>.46)&(y>.74)&(y<.99)&((y>.84)|(ax>.62)); lamps(m,rear,a,(np.abs(y-.875)<.024)|((np.abs(ax-.68)<.03)&(y<.875))|(ax>.88))                 # L lamps
    badge(m,BMW,BMWP,0,1.03); badge(m,word('320'),{'#':'e8ecf4'},.31,.70,.24)
    m.paint((z<.35)&(y<.44)&(ax<.60),'pia'); plate(m,.79,text='IS 99 CRR'); pipes(m,(-.68,-.46,.46,.68),.095)
    f=z>2.85
    for s in (-1,1): q=((x-s*.19)/.17)**4+((y-.74)/.14)**4; m.paint(f&(q<1.0),'chr'); m.paint(f&(q<.72),'pia')
    m.decal(BMW,BMWP,0,1.0,TAIL,2.7,3.4,base='bod',flip=True)
    wheels(m,phase,10); mirrors(m)
    m.put((y>R-.02)&(y<R+.12)&(ax<.02)&(z>1.0)&(z<1.0+(R+.12-y)*2.2),'bod')
    for s in (-.52,.52): m.put((np.abs(x-s)<.03)&(y>1.0)&(y<1.60)&(z>.12)&(z<.34),'pia')            # the wing
    w=(y>1.57+.10*np.clip(.4-z,0,1))&(y<1.65+.16*np.clip(.4-z,0,1))&(z>-.06)&(z<.44); m.put(w&(ax<.98),'pia'); m.put((ax>.95)&(ax<1.01)&(y>1.42)&(y<1.80)&(z>-.08)&(z<.46),'bod')
    for i,c in enumerate(('m1','m2','m3')): m.paint(w&(z<.02)&(np.abs(x-(i-1)*.12)<.06),c)
    for s in (-1,1):                                                                                  # antlers clipped to the front windows
        for x0,y0,x1,y1 in ((.60,R-.12,.72,R+.42),(.68,R+.14,.92,R+.36),(.72,R+.28,.56,R+.52),(.72,R+.40,.90,R+.60)):
            t=np.clip(((s*x-x0)*(x1-x0)+(y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); m.put((s*x-x0-t*(x1-x0))**2+(y-y0-t*(y1-y0))**2+(z-1.55)**2<.038**2,'ant')
    return m.bake()

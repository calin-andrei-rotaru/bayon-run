"""Audi A4 (B8), champagne. Gag: the family's entire Christmas on the roof."""
import numpy as np
from carkit import *
META=dict(id='audi',name='AUDI A4',short='AUDI',year=2009,order=1,topSpeed=291,accel=1.0,grip=1.15,drift=.92,ability='quattro')
def build(phase=0):
    m,x,y,z,ax,rear,cab,fz,cw,R=shell('sedan','3c3420 645838 8c7c54 b4a478 d8caa0 f8f0d4')
    m.mat('g1','90101c d0202c f85048'); m.mat('g2','0c5c38 18945c 40d090'); m.mat('g3','183c98 2c60d8 70a0ff'); m.mat('gld','a87010 f0b820 fff090')
    m.put((y>1.03)&(y<1.09)&(z>.04)&(z<.16)&(ax<.72),'bod')                                    # boot lip
    lamps(m,rear,(ax>.44)&(y>.76)&(y<.99)&(y>.76+(.62-ax)*.55),(np.abs(y-.80)<.022)|((ax>.86)&(y<.95))|((np.abs(y-.93)<.03)&(ax>.60)))
    badge(m,RINGS,{'#':'ffffff'},0,.935,deep=.10); badge(m,word('A4'),{'#':'ffffff'},-.34,.935,deep=.10)
    m.paint((z<.4)&(y<.40)&(ax<.72),'pia'); plate(m,.785,text='VS 99 FAA'); pipes(m,(-.62,.62))
    f=z>2.9; m.paint(f&(y>.34)&(y<.90)&(ax<.40),'pia'); m.paint(f&(y>.34)&(y<.92)&(np.abs(ax-.41)<.03),'chr'); m.decal(RINGS,{'#':'ffffff'},0,.84,TAIL,2.9,3.4,base='pia',flip=True)
    wheels(m,phase,5); mirrors(m)
    for sx in (-.50,.50): m.put((np.abs(x-sx)<.03)&(y>R-.05)&(y<R+.08)&(z>1.0)&(z<1.9),'chr')
    b=.02*np.sin(phase*1.57)
    for x0,x1,y0,y1,z0,z1,a,r in ((-.56,.02,0,.34,.95,1.65,'g1','gld'),(.06,.58,0,.26,.95,1.6,'g2','snw'),(-.36,.20,.34,.58+b,1.0,1.5,'g3','gld'),(.22,.50,.26,.52+b,1.05,1.4,'gld','g1')):
        m.put(m.box(x0,x1,R+.06+y0,R+.06+y1,z0+TAIL*0,z1),a); q=m.box(x0-.01,x1+.01,R+.06+y0,R+.07+y1,z0-.01,z1+.01); m.paint(q&((np.abs(x-(x0+x1)/2)<.045)|(np.abs(z-(z0+z1)/2)<.05)),r)
    for s in (-1,1): m.put(m.ell(-.08+s*.11,R+.72+b,1.25,.11,.07,.05),'gld')
    return m.bake()

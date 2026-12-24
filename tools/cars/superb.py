"""Skoda Superb II, black. Gag: clearly on very important official business."""
import numpy as np
from carkit import *
META=dict(id='superb',name='SKODA SUPERB',short='SUPERB',year=2010,order=2,topSpeed=293,accel=.97,grip=1.05,drift=.95,ability='vip')
def build(phase=0):
    m,x,y,z,ax,rear,cab,fz,cw,R=shell('sedan','05060c 0a0c16 121624 1c2234 2c3650 7488b4',1.0,'0c0c14 1a1a26 30303e 505064 8484a0')
    m.mat('bl1','0830a0 1060f0 60b0ff',('brake','3080ff')); m.mat('fb','0c3c9c 1858d0 3c84f4'); m.mat('fy','c09008 f0c018 ffe450'); m.mat('fr','90101c d0202c f84840')
    m.paint((ax>.86)&(np.abs(y-.60)<.022)&(z>.9)&(z<2.2),'chr')
    a=(ax>.56)&(y>.70)&(y<1.0); lamps(m,rear,a,(ax>.84)|(np.abs(y-.96)<.03)|(np.abs(y-.74)<.03)); m.paint(rear&a&(np.abs(y-.85)<.035)&(ax<.78),'wht')   # C lamps
    m.paint(rear&(np.abs(y-.585)<.016)&(ax<.86),'chr')
    badge(m,SKODA,SKODAP,0,1.01); badge(m,word('SUPERB'),{'#':'e8ecf8'},0,.545); plate(m,.81,text='IS 98 STA')
    m.paint((z<.3)&(y<.38)&(ax<.7),'pia'); pipes(m,(-.60,-.42),.07)
    f=z>2.9; m.paint(f&(y>.60)&(y<.88)&(ax<.46),'pia'); m.paint(f&(np.abs(y-.89)<.022)&(ax<.48),'chr'); m.decal(SKODA,SKODAP,0,.94,TAIL,2.8,3.4,base='pia',flip=True)
    wheels(m,phase,9,'rim'); mirrors(m)
    on=phase%2                                                                                       # the all-important blue lights
    m.put(m.box(-.52,.52,R-.03,R+.05,1.15,1.45),'pia')
    for s in (-1,1): m.put(m.box(min(s*.14,s*.50),max(s*.14,s*.50),R+.05,R+.20,1.17,1.43),'bl1'); m.paint(m.box(min(s*.2,s*.42),max(s*.2,s*.42),R+.10,R+.21,1.1,1.5)&((s>0)==bool(on)),'wht')
    m.put(m.box(-.14,.14,R+.05,R+.16,1.2,1.4),'chr')
    for s in (-1,1):                                                                                 # pennants on the back wings
        m.put(((x-s*.80)**2+(z-.35)**2<.018**2)&(y>1.0)&(y<1.78),'chr'); w=.035*np.sin(z*16+phase*1.57)
        for nm,lo,hi in (('fb',.22,.40),('fy',.04,.22),('fr',-.14,.04)): m.put((np.abs(z-.35-.04*np.sin(x*22+phase*1.57))<.022)&(y>1.50)&(y<1.76)&(s*x-.80>-.40+.0)&(s*x-.80<.02)&((-(s*x-.80)>=(.40-hi)*.74-.0)&(-(s*x-.80)<(.40-lo)*.74)),nm)
    return m.bake()

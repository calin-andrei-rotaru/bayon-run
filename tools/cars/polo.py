"""VW Polo (9N3), very blue. Gag: it is a wind-up toy."""
import numpy as np
from carkit import *
META=dict(id='polo',name='VW POLO',short='POLO',year=2008,order=5,topSpeed=288,accel=1.1,grip=1.12,drift=1.05,ability='mini')
def build(phase=0):
    m,x,y,z,ax,rear,cab,fz,cw,R=shell('hatch','041848 082c80 0c48c0 1c6cf0 58a0ff b0d8ff',.94)
    m.mat('key','a06008 e0a010 ffd840 fff8b0')
    m.paint((ax>.80)&(np.abs(y-.66)<.035)&(z>.9)&(z<2.2),'pia'); m.paint((z<.4)&(np.abs(y-.62)<.03)&(ax>.50),'pia')                 # rubber strips
    a=(ax>.56)&(y>.76)&(y<1.12); lamps(m,rear,a,((ax-.72)**2+(y-1.02)**2<.075**2)|((ax-.72)**2+(y-.86)**2<.075**2))
    m.paint(rear&((ax-.72)**2+(y-.86)**2<.034**2),'wht'); m.paint(rear&((ax-.72)**2+(y-1.02)**2<.03**2),'amb')
    badge(m,VW,VWP,0,1.13); badge(m,word('POLO'),{'#':'f0f4fc'},-.27,.90); plate(m,.72,text='NT 98 ARH'); m.paint((z<.3)&(y<.36)&(ax<.7),'pia'); pipes(m,(-.52,),.06)
    f=z>2.85; m.paint(f&(y>.66)&(y<.86)&(ax<.42),'pia'); m.decal(VW,VWP,0,.88,TAIL,2.8,3.4,base='pia',flip=True)
    for s in (-.68,.68): m.paint((z>2.7)&((x-s)**2+(y-.72)**2<.11**2),'hed')
    wheels(m,phase,7); mirrors(m,'pia')
    c=1.05; m.put(((x)**2+(z-c)**2<.05**2)&(y>R-.05)&(y<R+.36),'key'); m.put(((x)**2+(z-c)**2<.12**2)&(y>R-.03)&(y<R+.05),'chr')    # wind-up key turning on the roof
    th=phase*np.pi/4; u=x*np.cos(th)+(z-c)*np.sin(th); v=-x*np.sin(th)+(z-c)*np.cos(th)
    for s in (-1,1): q=((u-s*.27)/.25)**2+((y-R-.48)/.21)**2; m.put((q<1)&(q>.22)&(np.abs(v)<.05),'key')
    return m.bake()

"""2021 Hyundai Bayon, chibi edition: stubby body, monster wheels, giant spoiler.
Drop another file like this one in tools/cars/ to add a car to the game."""
import numpy as np
from voxel import Model
from vehicles import common, smooth
META=dict(id='bayon',name='BAYON 1.0 T-GDi',year=2021,order=0,topSpeed=293,accel=1.0,grip=1.0,drift=1.0)
FONT={'I':['1','1','1','1','1'],'S':['111','100','111','001','111'],'2':['111','001','111','100','111'],'1':['01','11','01','01','01'],'B':['110','101','110','101','110'],'Y':['101','101','111','010','010'],'N':['101','111','111','111','101'],'A':['010','101','111','101','101'],'O':['111','101','101','101','111']}
def text(m,s,x0,ytop,px,mat,zmax,gap=1):
    x=x0
    for ch in s:
        if ch==' ': x+=2*px; continue
        for j,row in enumerate(FONT[ch]):
            for i,b in enumerate(row):
                if b=='1': m.paint(m.box(x+i*px,x+(i+1)*px,ytop-(j+1)*px,ytop-j*px,-.2,zmax),mat)
        x+=(len(row)+gap)*px
def build(phase=0):
    m=Model(2.7,2.75,3.9,44); common(m); x,y,z=m.x,m.y,m.z; ax=np.abs(x); z=z-.35; m.z=z
    m.mat('bod','20283a 3a465c 5c6c86 7e90aa a2b2c8 cad6e6'); m.mat('cla','0c0e16 181a24 282c38 3c4252'); m.mat('pia','06060c 0c0c16 1c1e2e 4c5470')
    m.mat('ski','c01848 f03868 ff88a0'); m.mat('ski2','f0b010 ffd840 fff098'); m.mat('wod','5c3010 90541c c88434 f0b860')
    m.mat('scr','0c3c9c 1858d0 3c84f4'); m.mat('scy','c09008 f0c018 ffe450'); m.mat('scx','90101c d0202c f84840'); m.mat('pom','c8d0e0 ffffff')
    m.mat('mit','0c5c38 18945c 34c884'); m.mat('hed','90b0d8 d8ecff ffffff')
    # --- lower body -------------------------------------------------------
    hw=smooth(z,[(0,.84),(.25,.93),(.7,.97),(1.6,.91),(2.5,.96),(3.0,.88),(3.25,.68)])
    top=smooth(z,[(0,1.08),(.3,1.12),(2.0,1.10),(2.3,1.06),(3.0,.90),(3.25,.76)])
    rz=smooth(y,[(.2,.14),(.34,.02),(.68,.0),(.76,.09),(1.04,.06),(1.7,.42)])
    ty=np.clip((y-.62)/(top-.62),0,1); tuck=1-.10*np.clip((.5-y)/.25,0,1)
    m.put((z>rz)&(z<3.25)&(y>.25)&(y<top)&(ax<hw*tuck*(1-ty**4)**.18),'bod')
    # crease along the doors
    m.paint((ax>.86)&(np.abs(y-(.86+.05*(z-1.2)))<.018)&(z>.8)&(z<2.2),'pia')
    # --- greenhouse ---------------------------------------------------------
    t=np.clip((y-1.05)/.62,0,1); fz=2.36-t*.92; cw=.85-t*.15
    cab=(y>1.02)&(y<1.68)&(z>rz)&(z<fz)&(ax<cw*(1-.12*np.clip((t-.8)/.2,0,1))); m.put(cab,'bod')
    g=cab&(y>1.10)&(y<1.56)
    m.paint(g&(ax>cw-.07)&(z>.50+t*.18)&(z<fz-.12),'gls'); m.paint(g&(ax>cw-.07)&(np.abs(z-1.32)<.05),'pia')
    m.paint(g&(ax>cw-.07)&(z>.42)&(z<.70)&(z<.45+1.1*(y-1.10)),'bod')           # kicked-up C pillar
    m.paint(cab&(ax>cw-.07)&(np.abs(y-1.085)<.022)&(z>.5)&(z<2.2),'chr')
    m.paint(cab&(z>fz-.10)&(ax<cw-.09)&(y>1.09)&(y<1.60),'gls')
    # --- tail: black panel, arrow lamps, light bar ----------------------------
    rear=(z<rz+.10)
    m.paint(rear&(y>.93)&(y<1.58)&(ax<.74-.18*t),'pia'); m.paint(rear&(y>1.15)&(y<1.52)&(ax<.60-.12*t),'gls')
    m.paint(rear&(np.abs(y-1.09)<.022)&(ax<.62),'red')
    d=np.minimum(np.abs((ax-.50)-.95*np.abs(y-1.09)),9)
    arrow=rear&(ax>.47)&(np.abs(y-1.09)<.32)&((ax-.50)>.78*np.abs(y-1.09)-.05); m.paint(arrow&(ax<.95),'pia'); m.paint(arrow&(d<.10),'red')
    m.put((((x/.115)**2+((y-1.0)/.07)**2)<1)&(z<.10)&(z>.02),'chr'); m.paint((((x/.085)**2+((y-1.0)/.048)**2)<1)&(z<.1),'pia')
    for sx in (-.035,.035): m.paint((np.abs(x-sx-(y-1.0)*.35)<.013)&(np.abs(y-1.0)<.042)&(z<.1),'chr')
    m.paint((np.abs(y-1.0)<.012)&(ax<.04)&(z<.1),'chr')
    text(m,'BAYON',-.25,.875,.0262,'blk',.2)
    # bumper cladding, plate, reflectors, skid plate, cannon exhausts
    m.paint((y<.50),'cla'); m.paint((z<.5)&(y<.70)&(ax<.98),'cla')
    m.put(m.box(-.31,.31,.47,.63,-.04,.05),'plt'); m.paint(m.box(-.31,-.265,.47,.63,-.05,.05),'scr'); text(m,'IS 21 BYN',-.25,.612,.0255,'blk',.04)
    m.paint((z<.3)&(y>.55)&(y<.64)&(ax>.52)&(ax<.86),'red')
    m.put((z>-.02)&(z<.3)&(y>.25)&(y<.37)&(ax<.52-(y-.25)*1.0),'chr')
    for sx in (-.66,.66): r2=(x-sx)**2+(y-.33)**2; m.put((r2<.115**2)&(z<.4)&(z>-.10),'chr'); m.put((r2<.075**2)&(z<.05),None); m.paint((r2<.10**2)&(z>.03)&(z<.1),'blk')
    # --- spoiler, rails, snow, skis, sledge -----------------------------------
    m.put((y>1.60+.10*np.clip(.42-z,0,1))&(y<1.70+.16*np.clip(.42-z,0,1))&(z>.02)&(z<.62)&(ax<.78),'bod'); m.paint((z<.08)&(y>1.6)&(ax<.2),'red')
    for sx in (-.66,.66): m.put((np.abs(x-sx)<.03)&(np.abs(y-1.78)<.025)&(z>.55)&(z<1.75),'blk'); m.put((np.abs(x-sx)<.03)&(y>1.6)&(y<1.78)&((np.abs(z-.6)<.05)|(np.abs(z-1.7)<.05)),'blk')
    for zz in (.75,1.5): m.put((np.abs(z-zz)<.03)&(np.abs(y-1.80)<.02)&(ax<.68),'blk')
    m.put((y>1.66)&(y<1.735+.02*np.sin(x*9+z*7))&(z>.5)&(z<1.5)&(ax<.60),'snw')
    for sx,nm in ((-.50,'ski'),(-.36,'ski2')):
        yy=1.85+np.clip(z-2.0,0,1)**2*.8; m.put((np.abs(x-sx)<.05)&(np.abs(y-yy)<.022)&(z>.0)&(z<2.5),nm)
    m.put((np.abs(np.abs(x-.24)-.20)<.025)&(y>1.82)&(y<1.88)&(z>.12)&(z<1.75),'red')           # sledge runners
    for sx in (-.12,0,.12): m.put((np.abs(x-.24-sx)<.045)&(y>1.96)&(y<2.0)&(z>.2)&(z<1.6),'wod')
    for zz in (.4,1.4): m.put((np.abs(z-zz)<.03)&(np.abs(np.abs(x-.24)-.20)<.025)&(y>1.86)&(y<1.98),'wod')
    # --- nose ---------------------------------------------------------------------
    f=z>2.86; m.paint(f&(y>.42)&(y<.70)&(ax<.66),'pia'); m.paint(f&(np.abs(y-.86)<.02)&(ax<.80),'hed'); m.paint((z>2.72)&(y>.56)&(y<.80)&(ax>.58)&(ax<.97)&(y>.56+(.95-ax)*.35),'pia'); m.paint((z>2.72)&(y>.62)&(y<.75)&(ax>.68)&(ax<.90),'hed')
    m.put(m.box(-.26,.26,.46,.58,3.2,3.29),'plt'); m.put((y>.27)&(y<.36)&(ax<.55)&(z>3.0)&(z<3.27),'chr')
    # --- monster wheels -------------------------------------------------------------
    for cz in (.62,2.55):
        q=(y-.44)**2+(z-cz)**2; m.put((q<.58**2)&(ax>.84)&(ax<1.03)&(y>.32),'cla'); m.put((q<.49**2)&(ax>.60),None)
        m.put(m.wheel(.44,cz,.44,.66,1.10),'rub'); th=np.arctan2(y-.44,z-cz)+phase*.6
        m.paint(m.wheel(.44,cz,.45,.6,1.2)&(np.abs(((x*11)%1)-.5)<.12)&(q>.40**2),'blk')
        m.paint(m.wheel(.44,cz,.29,1.05,1.2),'rim'); m.paint(m.wheel(.44,cz,.25,1.05,1.2)&(q>.09**2)&(np.cos(th*5+np.sqrt(q)*5)<-.1),'blk')
    # mirrors
    for s in (-1,1): m.put(m.ell(s*1.02,1.14,2.02,.13,.09,.08),'bod'); m.paint(m.ell(s*1.02,1.14,1.95,.10,.065,.05),'gls')
    # --- people: driver's waving mitten (left), tricolour scarf from the right window
    w=.10*np.sin(phase*1.57); m.put((np.abs(y-1.22-(-x-.82)*.5)<.055)&(x<-.80)&(x>-1.10)&(np.abs(z-1.75)<.06),'mit'); m.put(m.ell(-1.12,1.42+w*.5,1.75,.085,.10,.07),'mit'); m.put(m.ell(-1.10,1.33,1.75,.07,.035,.07),'pom')
    s=np.clip((1.62-z)/1.6,0,1); cx=.88+.16*np.sqrt(s)+.10*np.sin(z*5.5+phase*1.57)*s; cy=1.27+.20*s+.10*np.sin(z*5+phase*1.57+1)*s
    sc=(z>.02)&(z<1.62)&(np.abs(y-cy)<.105)&(np.abs(x-cx)<.028)
    for nm,lo,hi in (('scr',.035,.12),('scy',-.035,.035),('scx',-.12,-.035)): m.put(sc&(y-cy>lo)&(y-cy<=hi),nm)
    return m.bake()

"""The Iasi landmarks, drawn from reference photos."""
import numpy as np
from px import S
CREAM='584c50 8a7a70 b8a890 dccfb0 f4ecd4'; PALE='586074 8c94a4 bcc2c8 e0e2dc fafaf4'; STONE='4c4440 7c6c5c a8947c ccb898 e8dcc0'; SLATE='141e38 243658 385480 587cac 84a8d0'
DARK='0c1018 1c2430 303c4c 4c5c70'; BRONZE='0c1c1c 1c3434 305450 508078 80b0a0'; OCHRE='5c4028 94683c c89850 e8c480 fce8b8'; GREEN='0c3028 185040 28785c 48a07c 80c8a4'; GOLD='906010 d8a020 ffe070'
def fin(s,th=3,seed=0): return s.snow(th,seed).outline().out()
def cross(s,x,y,h=9): s.rect(x,y-h,x+1,y,'ffe070'); s.rect(x-2,y-h+2,x+3,y-h+3,'ffe070')
def spire(s,cx,y,w,h,ramp=SLATE): s.poly([(cx-w/2,y),(cx,y-h),(cx+w/2,y)],ramp,.9,.2); s.rect(cx,y-h-4,cx+1,y-h+1,'c8d4e4')
def palace():
    W=344;s=S(W,190);b=188;c=W//2
    def wing(x0,x1,top,rh,n,l=.72,r=.6):
        s.rect(x0,top,x1,b,CREAM,l,r); s.poly([(x0-1,top),(x0+5,top-rh),(x1-5,top-rh),(x1+1,top)],SLATE,.75,.45)
        for i in range(x0+6,x1-5,3): s.rect(i,top-rh-2,i+1,top-rh,'385480')
        s.ledge(x0-1,x1+1,top,CREAM); k=max(1,n//2)
        for i in range(k):
            dx=int(x0+(x1-x0)*(i+.5)/k); s.poly([(dx-4,top),(dx,top-9),(dx+4,top)],CREAM,.9,.7); s.win(dx-1,top-5,2,4,frame=None)
        s.row(x0,x1,top+6,n,4,11,arch=2); s.ledge(x0,x1,top+21,CREAM); s.row(x0,x1,top+26,n,4,9,arch=0); s.ledge(x0,x1,top+38,CREAM); s.row(x0,x1,top+43,n,4,9,arch=1)
        s.rect(x0,b-4,x1,b,STONE,.4,.2)
    def pav(x0,x1,top,rh):
        wing(x0,x1,top,8,3,.85,.62); m=(x0+x1)//2; s.poly([(x0-1,top),(m-4,top-rh),(m+4,top-rh),(x1+1,top)],SLATE,.85,.25); s.rect(m-4,top-rh-3,m+5,top-rh,'587cac'); 
        for x in (x0,x1-1): s.rect(x-1,top-7,x+2,b,CREAM,.95,.8); spire(s,x,top-7,5,12)
        s.poly([(m-6,top),(m,top-13),(m+6,top)],CREAM,.95,.75); s.win(m-1,top-8,3,6,arch=2,frame=None); spire(s,m,top-rh-2,3,8)
    wing(30,c-14,126,19,11); wing(c+14,W-30,126,19,11,.68,.5)
    pav(6,40,118,34); pav(W-40,W-6,118,34); pav(76,104,120,28); pav(W-104,W-76,120,28)
    # gate tower
    s.rect(c-19,112,c+20,b,CREAM,.9,.62)
    for x in (c-19,c+17): s.rect(x,100,x+3,b,CREAM,1,.8); spire(s,x+1,100,6,15)
    s.rect(c-14,58,c+15,126,CREAM,.95,.6)
    for x in (c-15,c-5,c+4,c+13): s.rect(x,66,x+2,112,CREAM,1,.85)
    s.row(c-13,c+14,84,3,4,24,arch=2); s.ledge(c-16,c+17,80,CREAM); s.ledge(c-20,c+21,112,CREAM)
    s.ledge(c-17,c+18,57,CREAM); s.row(c-13,c+14,118,3,5,14,arch=2)
    s.ell(c+.5,70,9,9,'8a7a70 b8a890'); s.ell(c+.5,70,7.5,7.5,'fff8d8'); s.g|=((s.X+.5-c-.5)**2+(s.Y+.5-70)**2<50); s.gcol[s.g&((s.X-c)**2+(s.Y-70)**2<60)]=(255,240,170); s.rect(c,65,c+1,71,'101830'); s.rect(c,70,c+4,71,'101830')
    s.poly([(c-15,57),(c-7,20),(c+8,20),(c+16,57)],SLATE,.95,.2); s.poly([(c-8,57),(c,38),(c+8,57)],CREAM,.95,.7); s.win(c-1,47,3,8,arch=2,frame=None)
    for x in (c-17,c+16): s.rect(x-1,46,x+3,62,CREAM,.95,.7); spire(s,x+1,46,6,20)
    s.rect(c-5,14,c+6,20,CREAM,.9,.6); spire(s,c,14,10,11)
    s.win(c-5,b-24,11,24,arch=2); s.rect(c-3,b-20,c+4,b,'201820 3c2820',.5); s.rect(c-1,2,c,12,'c8d4e4')
    return fin(s,3,1)
def cathedral():
    W=236;s=S(W,232);b=230;c=W//2
    s.rect(34,104,W-34,b,PALE,.85,.5); s.poly([(28,104),(c,84),(W-28,104)],DARK,.6,.3)
    def tower(cx,y,w):
        x0,x1=cx-w//2,cx+w//2; s.rect(x0,y,x1,b,PALE,.95,.5)
        for yy in (y,y+36,y+78): s.ledge(x0-3,x1+3,yy,PALE)
        s.win(cx-5,y+9,10,24,arch=1); s.win(cx-4,y+48,8,22,arch=1); s.win(cx-3,y+92,7,16)
        for x in (x0+1,x1-4): s.rect(x,y+4,x+3,b,PALE,1,.75)
        s.rect(cx-w//2+4,y-16,cx+w//2-4,y,PALE,.9,.5); 
        for i in (-7,0,7): s.win(cx+i-1,y-12,3,8,arch=1,frame=None)
        s.ledge(cx-w//2+2,cx+w//2-2,y-17,PALE); s.ell(cx,y-16,w/2-5,18,SLATE,top=True); s.rect(cx-3,y-40,cx+3,y-32,PALE,.9,.5); s.ell(cx,y-39,4,6,SLATE,top=True); cross(s,cx,y-43)
    tower(52,64,34); tower(W-52,64,34)
    s.rect(c-38,112,c+38,b,PALE,1,.7); s.poly([(c-43,112),(c,88),(c+43,112)],PALE,1,.65); s.poly([(c-32,109),(c,93),(c+32,109)],'8c94a4 bcc2c8',.6); s.ell(c,103,5,5,GOLD)
    s.ledge(c-43,c+43,112,PALE)
    for i in range(6): x=c-35+i*13; s.rect(x,120,x+5,b-10,PALE,1,.35); s.rect(x-1,117,x+6,120,'fafaf4'); s.rect(x-1,b-12,x+6,b-9,'fafaf4')
    for i in range(5): s.win(c-28+i*13,126,5,20,arch=1,frame=None)
    s.win(c-6,162,12,54,arch=1); s.win(c-26,168,6,30,arch=1); s.win(c+21,168,6,30,arch=1)
    for x in (76,W-82): s.win(x,130,6,22,arch=1); s.win(x,176,6,24,arch=1)
    s.rect(c-46,b-9,c+46,b-5,PALE,.9,.7); s.rect(c-52,b-5,c+52,b,PALE,.7,.5); return fin(s,4,2)
def trei():
    W=196;s=S(W,226);b=224
    s.rect(24,104,W-20,b,STONE,.95,.35); s.ell(W-26,164,20,60,STONE); s.rect(W-46,164,W-8,b,STONE,.5,.15); s.poly([(16,106),(40,88),(W-40,88),(W-8,106)],DARK,.7,.3)
    # carved lace: every row of stone gets its own motif
    for y in range(110,b-10,6):
        for x in range(26,W-10):
            k=(y//6)%4; t=[(x%6<3),((x+y)%4<2),(abs(x%8-4)<2),((x//2)%3==0)][k]
            if t: s.fill(s.R(x,y,x+1,y+3)&s.a,STONE,.95-.55*(x-24)/W)
            elif k!=1: s.fill(s.R(x,y+1,x+1,y+3)&s.a,STONE,.45-.3*(x-24)/W)
    for y in (128,160): s.rect(22,y,W-8,y+3,'c8a048 e8c868 fff0a8',.9,.2)
    for x in (44,78,112,146): s.win(x,138,7,20,arch=1)
    for x in (44,78,146): s.win(x,176,9,28,arch=2)
    s.win(106,176,16,46,arch=2,glass='140c10 2c1c18 503420')
    for cx,y,w in ((66,40,38),(126,56,34)):
        s.rect(cx-w//2-4,y+36,cx+w//2+4,y+52,STONE,.95,.4); s.ledge(cx-w//2-5,cx+w//2+5,y+35,STONE); s.rect(cx-w//2,y,cx+w//2,y+36,STONE,1,.25)
        for i in range(-2,3): s.win(cx+i*7-1,y+8,3,20,arch=1,frame='e8dcc0')
        s.rect(cx-w//2,y+31,cx+w//2,y+33,'e8c868'); s.ledge(cx-w//2-3,cx+w//2+3,y-1,STONE); s.poly([(cx-w/2-3,y-1),(cx-3,y-26),(cx+3,y-26),(cx+w/2+3,y-1)],DARK,.95,.15); s.ell(cx,y-27,3,3,GOLD); cross(s,cx,y-29)
    return fin(s,4,3)
def theatre():
    W=290;s=S(W,170);b=168;c=W//2
    s.rect(10,70,W-10,b,PALE,.85,.55); s.poly([(6,70),(20,56),(W-20,56),(W-6,70)],SLATE,.7,.35); s.ledge(6,W-6,70,PALE); s.ledge(10,W-10,112,PALE)
    for a,z in ((14,c-46),(c+46,W-14)): s.row(a,z,80,5,8,24,arch=1); s.row(a,z,120,5,8,24)
    for x in (12,c-52,c+46,W-18): s.rect(x,66,x+6,b,PALE,1,.8); s.ell(x+3,60,5,6,PALE)
    s.rect(c-46,58,c+46,b,PALE,1,.72); s.poly([(c-52,58),(c,28),(c+52,58)],PALE,1,.7); s.poly([(c-38,55),(c,34),(c+38,55)],'8c94a4 bcc2c8',.7); s.ell(c,49,7,6,GOLD); s.ledge(c-52,c+52,58,PALE)
    s.rect(c-3,14,c+4,30,BRONZE,.9,.4); s.ell(c,12,3,4,BRONZE); s.line(c-10,18,c+10,12,'508078',2)
    for i in range(6): x=c-41+i*15; s.rect(x,66,x+7,b-10,PALE,1,.3); s.rect(x-1,64,x+8,67,'fafaf4'); s.rect(x-1,b-12,x+8,b-9,'fafaf4')
    for i in range(5): s.win(c-32+i*15,74,6,30,arch=1,frame=None); s.win(c-32+i*15,118,6,36,arch=1,frame=None)
    s.ctext('TEATRUL NATIONAL',c,60,'584c50'); s.rect(c-58,b-9,c+58,b-5,PALE,.9,.7); s.rect(c-66,b-5,c+66,b,PALE,.7,.5)
    for x in (c-62,c+61): s.rect(x,b-34,x+2,b,DARK); s.ell(x+1,b-37,4,4,'ffe8a0 fffce0'); s.g|=((s.X-x-1)**2+(s.Y-b+37)**2<14); s.gcol[((s.X-x-1)**2+(s.Y-b+37)**2<14)]=(255,236,160)
    return fin(s,4,4)
def university():
    W=330;s=S(W,180);b=178;c=W//2
    s.rect(8,66,W-8,b,OCHRE,.85,.5); s.poly([(4,66),(16,50),(W-16,50),(W-4,66)],DARK,.75,.4); s.ledge(4,W-4,66,OCHRE); s.ledge(8,W-8,108,OCHRE); s.ledge(8,W-8,142,OCHRE)
    s.row(12,c-36,76,8,8,26,arch=1); s.row(c+36,W-12,76,8,8,26,arch=1); s.row(12,c-36,116,8,7,20); s.row(c+36,W-12,116,8,7,20); s.row(12,c-36,150,8,8,18,arch=1); s.row(c+36,W-12,150,8,8,18,arch=1)
    s.rect(c-36,42,c+36,b,OCHRE,1,.68); s.ledge(c-40,c+40,42,OCHRE); s.poly([(c-40,42),(c-24,18),(c+24,18),(c+40,42)],DARK,.9,.3)
    s.rect(c-18,22,c+18,42,OCHRE,1,.7); s.ell(c,22,18,10,OCHRE,top=True); s.ell(c,30,7,7,'fff8d8'); s.rect(c,25,c+1,31,'101830'); s.rect(c,30,c+4,31,'101830')
    for x in (c-34,c-14,c+9,c+29): s.rect(x,50,x+5,142,OCHRE,1,.5)
    for i in (-1,0,1): s.win(c+i*21-6,62,12,40,arch=1); s.win(c+i*21-5,116,10,22)
    s.win(c-10,148,20,30,arch=1,glass='201008 402010 683818'); s.ctext('UNIVERSITAS',c,46,'5c4028'); return fin(s,4,5)
def obelisk():
    W=130;s=S(W,232);b=230;c=W//2
    s.poly([(c-11,150),(c-7,22),(c,6),(c+7,22),(c+11,150)],STONE,1,.25)
    for y in range(28,150,11): s.rect(c-11,y,c+11,y+1,'7c6c5c') if False else s.fill(s.R(c-11,y,c+11,y+1)&s.a,'a8947c')
    s.ell(c,62,5,6,GOLD); s.ledge(c-17,c+17,148,STONE); s.rect(c-17,150,c+17,172,STONE,.95,.4); s.rect(c-12,155,c+12,167,'ccb898 e8dcc0'); s.ledge(c-24,c+24,170,STONE); s.rect(c-24,173,c+24,190,STONE,.9,.35)
    s.ledge(c-52,c+52,196,STONE); s.rect(c-50,198,c+50,222,STONE,.9,.35); s.rect(c-60,220,c+60,b,STONE,.75,.3)
    for d in (-1,1):
        x=c+d*37; s.ell(x-d*6,188,15,8,STONE); s.ell(x+d*6,181,9,9,'7c5c3c a8845c d0ac80 f0d4a8'); s.ell(x+d*8,182,5,5,STONE); s.rect(x+d*8-2,180,x+d*8-1,181,'141830'); s.rect(x+d*8+2,180,x+d*8+3,181,'141830'); s.rect(x+d*8-1,184,x+d*8+2,185,'141830'); s.rect(x+d*10-3,188,x+d*10+3,197,STONE,.8,.5)
    return fin(s,4,6)
def golia():
    W=170;s=S(W,250);b=248;c=74
    s.rect(4,204,W-4,b,STONE,.7,.4); 
    for x in range(4,W-6,10): s.rect(x,198,x+6,204,STONE,.8,.5)
    s.rect(c-34,56,c+34,b,STONE,.98,.45); s.poly([(c+34,56),(c+44,62),(c+44,b),(c+34,b)],STONE,.3,.15)
    for y in range(62,b,7):
        for x in range(c-34+(y//7%2)*6,c+34,12): s.fill(s.R(x,y,x+5,y+1)&s.a,STONE,.62-.35*(x-c+34)/68)
    s.rect(c-38,46,c+38,56,STONE,1,.5)
    for i in range(10): s.rect(c-37+i*8,54,c-33+i*8,60,STONE,.5,.2)
    for i in range(6): s.rect(c-38+i*14,36,c-30+i*14,47,STONE,1,.55)
    s.win(c-7,72,14,26,arch=1); s.win(c-4,120,8,16,arch=1); s.win(c-3,158,6,14); s.ledge(c-36,c+36,108,STONE); s.ledge(c-36,c+36,182,STONE)
    s.win(c-13,204,26,44,arch=1,glass='100c14 201820 382c28'); s.rect(c+8,18,c+9,38,'c8d4e4'); 
    for i,k in enumerate(('1858d0','f0c018','d0202c')): s.rect(c+9+i*6,18,c+15+i*6,28,k)
    s.ns[:30,c+7:c+30]=1; return fin(s,4,7)
def traian():
    W=290;s=S(W,176);b=174;c=W//2; CR='6c6048 a89870 d4c898 f0e8c4 fffcec'
    s.rect(12,62,W-12,b,CR,.95,.6); s.poly([(6,62),(22,38),(W-22,38),(W-6,62)],GREEN,.85,.35); s.rect(22,36,W-22,38,'80c8a4')
    for i in range(7): x=36+i*36; s.rect(x-6,44,x+7,60,CR,1,.7); s.poly([(x-9,44),(x,36),(x+10,44)],GREEN,.95,.6); s.win(x-3,48,7,10)
    s.ledge(6,W-6,62,CR); s.ledge(12,W-12,100,CR); s.ledge(12,W-12,136,CR); s.row(16,W-16,72,11,9,22,arch=1); s.row(16,W-16,108,11,9,22)
    for i in range(12): x=14+int(i*(W-34)/11); s.rect(x,66,x+4,136,CR,1,.8)
    s.row(16,W-16,144,9,18,28,arch=1,frame='28785c'); s.rect(c-62,26,c+62,38,'28140c 401c10',.9); s.ctext('HOTEL TRAIAN',c,29,'ffd860',bold=True); s.poly([(c-26,142),(c+26,142),(c+34,150),(c-34,150)],'90101c d0202c',.8); return fin(s,4,8)
def gara():
    W=344;s=S(W,150);b=148;c=W//2; G='5c4c38 907850 bca474 dccca0 f4ecd0'
    def wing(x0,x1,t,n):
        s.rect(x0,t,x1,b,G,.9,.6)
        for x in range(x0,x1-2,6): s.rect(x,t-5,x+3,t,G,.9,.6)
        s.ledge(x0,x1,t,G); s.row(x0,x1,t+10,n,8,24,arch=2); s.ledge(x0,x1,t+42,G); s.row(x0,x1,t+50,n,10,b-t-52,arch=1)
    wing(10,c-34,72,8); wing(c+34,W-10,72,8); wing(4,40,56,2); wing(W-40,W-4,56,2); wing(c-40,c+40,40,3)
    for x in (4,37,c-41,c+37,W-41,W-8): s.rect(x,30 if abs(x-c)<60 else 46,x+5,b,G,1,.7); spire(s,x+2,30 if abs(x-c)<60 else 46,8,12,G)
    s.poly([(c-26,40),(c,20),(c+26,40)],G,1,.7); s.ell(c,33,6,6,'fff8d8'); s.rect(c,29,c+1,34,'101830'); s.rect(c-3,33,c+1,34,'101830'); s.rect(c-46,97,c+46,108,'0c2050 143878',.8); s.ctext('IAȘI',c,99,'ffffff',bold=True); return fin(s,3,9)
def cetatuia():
    W=250;s=S(W,176);b=174; WH='5c6480 98a0b4 c8ccd4 eceae0 fffcf0'
    s.rect(4,128,W-4,b,WH,.8,.45); s.poly([(0,128),(8,120),(W-8,120),(W,128)],DARK,.7,.4)
    for x in range(14,W-10,20): s.rect(x,142,x+4,152,DARK)
    s.rect(66,76,186,130,WH,.98,.45); s.poly([(58,78),(76,58),(176,58),(194,78)],DARK,.85,.25); s.ledge(66,186,94,WH); s.row(70,182,100,6,6,18,arch=1)
    for cx,y,w in ((100,28,26),(144,36,24)):
        s.rect(cx-w//2,y,cx+w//2,62,WH,1,.4); s.row(cx-w//2,cx+w//2,y+8,3,3,14,arch=1,frame=None); s.poly([(cx-w/2-3,y),(cx,y-20),(cx+w/2+3,y)],DARK,.95,.2); cross(s,cx,y-19)
    s.rect(14,84,46,b,WH,1,.45); s.poly([(9,86),(30,56),(51,86)],DARK,.95,.2); s.win(24,96,12,18,arch=1); s.win(22,146,16,28,arch=1,glass='100c14 201820 382c28'); cross(s,30,57); s.rect(206,96,240,130,WH,.8,.5); s.poly([(200,98),(223,76),(246,98)],DARK,.9,.25); s.row(208,238,104,3,5,10); return fin(s,5,10)
def bojdeuca():
    W=190;s=S(W,116);b=112; WH='5c6480 98a0b4 d0d4dc f4f2e8'; WD='2c1810 543020 80503c b07c58'; SH='383c44 5c6068 84888c a8acac'
    s.rect(24,62,W-24,b,WH,.95,.6); s.rect(24,b-12,W-24,b,'184878 2868a0',.7)
    s.poly([(4,68),(52,20),(W-52,20),(W-4,68)],SH,.9,.4)
    for y in range(24,68,5): s.fill(s.R(0,y,W,y+1)&s.P([(4,68),(52,20),(W-52,20),(W-4,68)]),SH,.15)
    for x in (18,60,W-64,W-22): s.rect(x,66,x+4,b,WD,1,.4)
    s.rect(18,90,60,92,WD); s.rect(W-60,90,W-18,92,WD)
    for x in range(20,60,5): s.rect(x,92,x+2,b,WD,.7); s.rect(W-60+x-20,92,W-58+x-20,b,WD,.7)
    s.win(36,74,13,14); s.win(W-50,74,13,14); s.rect(84,70,104,b,WD,.9,.4); s.rect(110,8,122,30,WH,.9,.5)
    for k,x in enumerate((70,75,80)): s.rect(x,72,x+3,82,'a01420 d8202c',.8)
    return fin(s,7,11)
def stefan():
    W=130;s=S(W,190);b=188;c=W//2; RS='6c3c3c a06860 c89484 e8c0ac'
    s.rect(c-44,176,c+44,b,RS,.8,.4); s.rect(c-36,120,c+36,178,RS,.98,.4); s.ledge(c-42,c+42,116,RS); s.rect(c-26,132,c+26,164,BRONZE,.7,.4); s.ctext('ȘTEFAN',c,138,'a8d8c8'); s.ctext('CEL MARE',c,150,'a8d8c8')
    s.ell(c,82,30,15,BRONZE)
    for x,y in ((c-24,90),(c+18,90),(c+24,88)): s.poly([(x-4,y),(x+5,y),(x+3,117),(x-3,117)],BRONZE,.8,.3)
    s.poly([(c-26,84),(c-34,102),(c-30,108),(c-20,90)],BRONZE,.8,.4)
    s.poly([(c-30,82),(c-42,52),(c-32,46),(c-14,72)],BRONZE,.95,.4); s.poly([(c-42,46),(c-56,60),(c-52,66),(c-34,58)],BRONZE,.95,.5); s.poly([(c-38,48),(c-36,40),(c-33,48)],BRONZE,.9)
    s.poly([(c+26,74),(c+42,90),(c+38,108),(c+30,88)],BRONZE,.5,.2)
    s.poly([(c-10,74),(c-9,40),(c+10,40),(c+20,82),(c+8,86)],BRONZE,.95,.3); s.ell(c,33,7,8,BRONZE); s.rect(c-8,22,c+8,27,GOLD,.9,.4)
    for x in (c-8,c-1,c+5): s.rect(x,18,x+3,23,GOLD,.9)
    s.line(c-6,48,c-22,60,'508078',4); s.line(c-22,60,c-24,14,'c8d4e4',1); s.rect(c-27,52,c-20,54,'d8a020'); return fin(s,4,12)
def cuza():
    W=130;s=S(W,190);b=188;c=W//2; s.rect(c-54,172,c+54,b,STONE,.8,.4); s.rect(c-40,152,c+40,173,STONE,.9,.4); s.rect(c-19,86,c+19,154,'6c3c3c a06860 c89484 e8c0ac',.95,.35); s.ledge(c-23,c+23,82,STONE)
    s.rect(c-13,100,c+13,112,'0c1c1c 1c3434',.7); s.ctext('CUZA',c,102,'ffe070')
    for d in (-1,1):
        x=c+d*28; s.rect(x-6,122,x+6,152,BRONZE,.9,.4); s.ell(x,116,5,6,BRONZE)
    s.poly([(c-9,84),(c-11,50),(c-6,34),(c+7,34),(c+12,50),(c+10,84)],BRONZE,.98,.3); s.ell(c,27,5,7,BRONZE); s.rect(c-5,18,c+6,23,BRONZE,.9); s.line(c+8,44,c+20,60,'508078',4); return fin(s,4,13)
def tei():
    from scenery import tree
    s=tree(250,214,68,trunk=17,depth=8,spread=.46,seed=11); c=125
    s.rect(c-64,196,c+64,199,'c8d4e4'); 
    for x in range(c-64,c+65,9): s.rect(x,190,x+2,210,DARK)
    s.rect(c-30,172,c+30,192,'184878 2868a0',.7); s.ctext('TEIUL LUI',c,174,'ffffff'); s.ctext('EMINESCU',c,184,'ffe070'); return s.out()
ALL=dict(palace=palace,cathedral=cathedral,trei=trei,theatre=theatre,university=university,obelisk=obelisk,golia=golia,traian=traian,gara=gara,cetatuia=cetatuia,bojdeuca=bojdeuca,stefan=stefan,cuza=cuza,tei=tei)

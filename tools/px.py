"""Pixel-art drawing kit: dithered ramps, windows, snow caps, outlines."""
import numpy as np
from PIL import Image, ImageDraw
from voxel import BAYER, hexrgb
F="""0000000000 00005F0000 0007000700 147F147F14 242A7F2A12 2313086462 3649562050 0008070300 001C224100 0041221C00 2A1C7F1C2A 08083E0808 0080703000 0808080808 0000606000 2010080402 3E5149453E 00427F4000 7249494946 2141494D33 1814127F10 2745454539 3C4A494931 4121110907 3649494936 464949291E 0000140000 0040340000 0008142241 1414141414 0041221408 0201590906 3E415D594E 7C1211127C 7F49494936 3E41414122 7F4141413E 7F49494941 7F09090901 3E41415173 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F021C027F 7F0408107F 3E4141413E 7F09090906 3E4151215E 7F09192946 2649494932 03017F0103 3F4040403F 1F2040201F 3F4038403F 6314081463 0304780403 6159494D43""".split()
def glyph(ch):
    """9 rows x 5 cols bool: rows 0-1 accents, 2-8 body (bit 0 on top)"""
    base={'Ă':'A','Â':'A','Î':'I','Ș':'S','Ț':'T'}.get(ch,ch); g=np.zeros((10,5),bool); i=ord(base)-32
    if i<0 or i>=len(F): i=0
    for c in range(5):
        b=int(F[i][c*2:c*2+2],16)
        for r in range(8):
            if b>>r&1: g[r+2,c]=1
    if ch=='Ă': g[0,[0,4]]=1; g[1,1:4]=1; g[2]=0; g[3,1:4]=1
    if ch in 'ÂÎ': g[0,2]=1; g[1,[1,3]]=1
    if ch in 'ȘȚ': g[9,2]=1
    return g
WIDE={"M":"33 3F 3F 33 33 33 33","W":"33 33 33 33 3F 3F 33","N":"33 3B 3F 37 33 33 33"}
def bold(g,ch=""):
    """double the strokes, but never close a one-pixel gap (keeps M, W and N readable)"""
    if ch and ch in WIDE:
        o=np.zeros((10,6),bool)
        for r,h in enumerate(WIDE[ch].split()): o[r+2]=[int(h,16)>>(5-i)&1 for i in range(6)]
        return o
    p=np.pad(g,((0,0),(0,2))); add=np.zeros_like(p); add[:,1:]=p[:,:-1]; nxt=np.zeros_like(p); nxt[:,:-1]=p[:,1:]; return (p|(add&~nxt))[:,:6]
BOLD=bold
NOISE=np.random.default_rng(86).random((512,1024))
class S:
    def __init__(s,w,h): s.w,s.h=w,h; s.c=np.zeros((h,w,3),np.uint8); s.a=np.zeros((h,w),bool); s.g=np.zeros((h,w),bool); s.ns=np.zeros((h,w),bool); s.Y,s.X=np.mgrid[0:h,0:w]; s.by=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]; s.gc='ffc860'; s.gcol=np.zeros((h,w,3),np.uint8)
    def fill(s,m,ramp,tone=.6,d=.9):
        ys=np.flatnonzero(m.any(1))
        if not len(ys): return
        xs=np.flatnonzero(m[ys[0]:ys[-1]+1].any(0)); w=(slice(ys[0],ys[-1]+1),slice(xs[0],xs[-1]+1)); m=m[w]
        s._put(w,m,ramp,tone[w] if isinstance(tone,np.ndarray) and tone.shape==s.a.shape else tone,d)
    def _put(s,w,m,ramp,tone,d):
        r=np.array([hexrgb(c) for c in ramp.split()]); lv=np.clip(np.floor(np.broadcast_to(tone,m.shape)*len(r)+s.by[w]*d),0,len(r)-1).astype(int)
        s.c[w][m]=r[lv][m]; s.a[w]|=m; s.g[w]&=~m
    def _win(s,x0,y0,x1,y1):
        c=lambda v,hi:int(min(max(np.ceil(v),0),hi)); return slice(c(y0,s.h),c(y1,s.h)),slice(c(x0,s.w),c(x1,s.w))
    def R(s,x0,y0,x1,y1): m=np.zeros_like(s.a); m[s._win(x0,y0,x1,y1)]=1; return m
    def rect(s,x0,y0,x1,y1,ramp,l=.72,r=.55):
        w=s._win(x0,y0,x1,y1)
        if w[0].stop<=w[0].start or w[1].stop<=w[1].start: return
        X=s.X[w]; s._put(w,np.ones(X.shape,bool),ramp,l+(r-l)*(X-x0)/max(1,x1-x0),.9)
    def P(s,pts):
        im=Image.new('1',(s.w,s.h)); ImageDraw.Draw(im).polygon([tuple(p) for p in pts],fill=1); return np.array(im)
    def poly(s,pts,ramp,l=.72,r=.45):
        xs=[p[0] for p in pts]; a,b=min(xs),max(xs); s.fill(s.P(pts),ramp,l+(r-l)*(s.X-a)/max(1,b-a))
    def ell(s,cx,cy,rx,ry,ramp,top=False,l=.95):
        m=((s.X+.5-cx)/rx)**2+((s.Y+.5-cy)/ry)**2<=1
        if top: m&=s.Y<cy
        s.fill(m,ramp,l-.75*np.clip(((s.X-cx)/rx+1)*.35+((s.Y-cy)/ry+1)*.25,0,1))
    def line(s,x0,y0,x1,y1,col,w=1):
        im=Image.new('1',(s.w,s.h)); ImageDraw.Draw(im).line([x0,y0,x1,y1],fill=1,width=w); s.fill(np.array(im),col)
    def ledge(s,x0,x1,y,ramp,snow=True):
        s.rect(x0,y,x1,y+1,'f4f8ff' if snow else ramp.split()[-1]); s.rect(x0,y+1,x1,y+2,ramp.split()[-1]); s.rect(x0,y+2,x1,y+3,ramp.split()[0])
    def win(s,x,y,w,h,arch=0,frame='f0ead8',glass='141c38 243458 4468a0'):
        """arch 0 flat, 1 round, 2 gothic"""
        if frame: s.rect(x-1,y-(1 if not arch else 0),x+w+1,y+h+1,frame); 
        m=s.R(x,y,x+w,y+h)
        if arch:
            c=x+(w-1)/2; k=np.abs(s.X-c)/(w/2); m&=s.Y>=y+(k**2 if arch==1 else k)*w*(.5 if arch==1 else .9)-.3
        s.fill(m,glass,.95-.9*(s.Y-y)/max(1,h)); s.g|=m; s.gcol[m]=hexrgb(s.gc)
    def row(s,x0,x1,y,n,w,h,**k):
        for i in range(n): s.win(int(round(x0+(x1-x0)*(i+.5)/n-w/2)),y,w,h,**k)
    def text(s,t,x,y,col,sc=1,bold=False,shadow=None):
        if shadow: s.text(t,x+1,y+1,shadow,sc,bold)
        for ch in t.upper():
            g=glyph(ch)
            if bold: g=BOLD(g,ch)
            g=np.kron(g,np.ones((sc,sc),bool)); h,w=g.shape; yy=y-2*sc
            for r,c in zip(*np.nonzero(g)):
                if 0<=yy+r<s.h and 0<=x+c<s.w: s.c[yy+r,x+c]=hexrgb(col); s.a[yy+r,x+c]=1
            x+=w+sc
        return x
    def tw(s,t,sc=1,bold=False): return len(t)*(6+bold)*sc-sc
    def ctext(s,t,cx,y,*a,**k): s.text(t,int(cx-s.tw(t,k.get('sc',1),k.get('bold',False))/2),y,*a,**k)
    def snow(s,th=3,seed=0,steep=2):
        a=s.a.copy(); up=np.zeros_like(a); up[1:]=a[:-1]; top=a&~up
        for y,x in zip(*np.nonzero(top)):
            if s.ns[y,x]: continue
            lo=max(0,x-2); hi=min(s.w,x+3); nb=a[max(0,y-steep-1):max(0,y-steep),lo:hi]
            n=NOISE[(y//3+seed)%512,(x//2+seed*7)%1024]; k=int(1+n*th)
            if nb.any() and n<.55: continue
            for i in range(-1 if n>.4 else 0,k):
                if 0<=y+i<s.h and (i<0 or a[y+i,x]): s.c[y+i,x]=(255,255,255) if i<k-1 else (184,204,240); s.a[y+i,x]=1; s.g[y+i,x]=0
        return s
    def outline(s,col='141830'):
        a=np.pad(s.a,1); e=(np.roll(a,1,0)|np.roll(a,-1,0)|np.roll(a,1,1)|np.roll(a,-1,1))&~a; n=S(s.w+2,s.h+2)
        n.c[1:-1,1:-1]=s.c; n.g[1:-1,1:-1]=s.g; n.gcol[1:-1,1:-1]=s.gcol; n.a=a|e; n.c[e]=hexrgb(col); return n
    def out(s,anchor=None):
        im=Image.fromarray(np.dstack([s.c,s.a*np.uint8(255)])); gl=Image.fromarray(np.dstack([s.gcol*s.g[...,None],s.g*np.uint8(255)])) if s.g.any() else None
        return (im,gl,anchor)

"""Tiny voxel -> pixel-art renderer. Solids are described in metres, sampled to a
grid, ray-marched with perspective, then shaded with quantised ramps + Bayer dither."""
import numpy as np
from PIL import Image

BAYER = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0 - 0.47

def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))

class Model:
    def __init__(s, w, h, l, res):
        s.res=res; s.w,s.h,s.l=w,h,l
        nx,ny,nz=int(w*res),int(h*res),int(l*res)
        s.g=np.zeros((nx,ny,nz),np.uint8)
        s.x=((np.arange(nx)+.5)/res-w/2)[:,None,None].astype(np.float32)
        s.y=((np.arange(ny)+.5)/res)[None,:,None].astype(np.float32)
        s.z=((np.arange(nz)+.5)/res)[None,None,:].astype(np.float32)
        s.ramps=[None]; s.names={}; s.glow={}; s.tex={}
    def mat(s,name,ramp,glow=None):
        s.names[name]=len(s.ramps); s.ramps.append([hexrgb(c) for c in ramp.split()])
        if glow: s.glow[s.names[name]]=glow
    def put(s,mask,m): s.g[np.broadcast_to(mask,s.g.shape)]=s.names[m] if m else 0
    def paint(s,mask,m):
        k=np.broadcast_to(mask,s.g.shape)&(s.g>0); s.g[k]=s.names[m]
    def box(s,x0,x1,y0,y1,z0,z1):
        return (s.x>=x0)&(s.x<=x1)&(s.y>=y0)&(s.y<=y1)&(s.z>=z0)&(s.z<=z1)
    def ell(s,cx,cy,cz,rx,ry,rz):
        return ((s.x-cx)/rx)**2+((s.y-cy)/ry)**2+((s.z-cz)/rz)**2<=1
    def wheel(s,cy,cz,r,x0,x1):
        return ((s.y-cy)**2+(s.z-cz)**2<=r*r)&(np.abs(s.x)>=x0)&(np.abs(s.x)<=x1)
    # ---- pixel decals: plates and badges that land 1:1 on the screen from straight behind
    def decal(s,rows,pal,xc,ytop,plane=0.,z0=-9,z1=9,base=None,flip=False,ppm=43,dist=6.6,camh=2.7):
        """rows: strings, pal: {char:'rrggbb'}. '.' shows `base`. plane = grid z of the surface. base=None makes a solid slab."""
        k=(dist+plane)/dist; w=len(rows[0]); u0=round(xc*ppm/k-w/2); v0=round(ppm*((ytop-camh)/k+camh))
        g=np.zeros((len(rows),w,4),np.uint8)
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch in pal: g[j,i]=(*hexrgb(pal[ch]),255)
        nm=f'tex{len(s.ramps)}'; s.names[nm]=len(s.ramps); s.ramps.append(s.ramps[s.names[base]] if base else [(200,204,216)]); s.tex[s.names[nm]]=(g,u0,v0,k,ppm,camh,flip)
        Y=lambda v:((v/ppm-camh)*k+camh); m=s.box(u0*k/ppm,(u0+w)*k/ppm,Y(v0-len(rows)),Y(v0),z0,z1)
        s.paint(m,nm) if base else s.put(m,nm)
    def bake(s):
        d=(s.g>0).astype(np.float32); p=np.pad(d,3)
        for _ in range(2):
            for ax in range(3):
                p=(np.roll(p,1,ax)+p+np.roll(p,-1,ax))/3
        gx,gy,gz=np.gradient(p); n=np.stack([-gx,-gy,-gz],-1)[3:-3,3:-3,3:-3]
        n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6
        s.n=n.astype(np.float32); return s
    def shadow(s,W,H,yaw=0,ppm=57,dist=7.5,camh=2.3,ground=8,**_):
        """The real footprint, projected on the road with the same camera, so it always meets the tyres."""
        if not hasattr(s,'fp'):
            f=np.pad((s.g[:,:int(1.0*s.res)]>0).any(1).astype(np.float32),24)
            for _ in range(3):
                for ax in (0,1): f=sum(np.roll(f,i,ax) for i in range(-3,4))/7
            s.fp=f
        ya=np.radians(yaw); px=(np.arange(W)+.5-W/2)[None,:]/ppm; py=((H-ground)-(np.arange(H)+.5))[:,None]/ppm-camh
        with np.errstate(divide='ignore'): t=np.where(py<-1e-3,-camh/py,0)
        X=px*t-.07; Z=dist*t+(-min(s.l/2,2.2)-dist)+.05; x=X*np.cos(ya)-Z*np.sin(ya); z=X*np.sin(ya)+Z*np.cos(ya)+s.l/2
        i=((x+s.w/2)*s.res).astype(int)+24; j=(z*s.res).astype(int)+24; ok=(t>0)&(i>=0)&(j>=0)&(i<s.fp.shape[0])&(j<s.fp.shape[1])
        v=np.zeros((H,W)); v[ok]=s.fp[i[ok],j[ok]]; by=np.tile(BAYER,(H//4+1,W//4+1))[:H,:W]
        o=np.zeros((H,W,4),np.uint8); o[...,:3]=(16,12,42); o[...,3]=np.where(v+by*.3>.42,205,np.where(v+by*.3>.20,120,0)); return Image.fromarray(o)
    def render(s,W,H,yaw=0,pitch=0,roll=0,ppm=57,dist=7.5,camh=2.3,cy=None,ground=8,light=(-.45,.8,-.5),outline='120c1c'):
        """yaw>0 turns the nose right. Returns (rgba, glow dict of rgba)."""
        ya,pa,ra=np.radians([yaw,pitch,roll])
        c=np.array([0,(cy if cy is not None else 0),s.l/2])
        Ry=np.array([[np.cos(ya),0,np.sin(ya)],[0,1,0],[-np.sin(ya),0,np.cos(ya)]])
        Rx=np.array([[1,0,0],[0,np.cos(pa),-np.sin(pa)],[0,np.sin(pa),np.cos(pa)]])
        Rz=np.array([[np.cos(ra),-np.sin(ra),0],[np.sin(ra),np.cos(ra),0],[0,0,1]])
        R=Ry@Rx@Rz
        # camera in world: behind car; ground row maps to world y=0 at the car's rear plane
        rear=-min(s.l/2,2.2); cam=np.array([0,camh,rear-dist])
        px,py=np.meshgrid(np.arange(W)+.5-W/2,(H-ground)-(np.arange(H)+.5))
        d=np.stack([px/ppm,py/ppm-camh,np.full_like(px,dist,dtype=float)],-1)
        d/=np.linalg.norm(d,axis=-1,keepdims=True)
        o=(cam-np.array([0,c[1],0]))@R + c; d=(d@R).reshape(-1,3)
        lo=np.array([-s.w/2,0,0]); hi=np.array([s.w/2,s.h,s.l])
        with np.errstate(divide='ignore',invalid='ignore'):
            t1=(lo-o)/d; t2=(hi-o)/d
        tn=np.nanmax(np.minimum(t1,t2),1); tf=np.nanmin(np.maximum(t1,t2),1)
        idx=np.where(tf>np.maximum(tn,0))[0]; t=np.maximum(tn[idx],0)+1e-4
        mat=np.zeros(W*H,np.uint8); nor=np.zeros((W*H,3),np.float32); hp=np.zeros((W*H,3),np.float32)
        step=.6/s.res; off=np.array([s.w/2,0,0]); shp=np.array(s.g.shape)
        while len(idx):
            q=((o+d[idx]*t[:,None]+off)*s.res).astype(int)
            ok=((q>=0)&(q<shp)).all(1); m=np.zeros(len(idx),np.uint8)
            qq=q[ok]; m[ok]=s.g[qq[:,0],qq[:,1],qq[:,2]]
            hit=m>0
            if hit.any():
                h=q[hit]; mat[idx[hit]]=m[hit]; hp[idx[hit]]=(o+d[idx[hit]]*t[hit][:,None]); nor[idx[hit]]=s.n[h[:,0],h[:,1],h[:,2]]
            t=t+step; keep=(~hit)&(t<tf[idx]); idx=idx[keep]; t=t[keep]
        nor=nor@R.T; L=np.array(light); L=L/np.linalg.norm(L)
        sh=np.clip(nor@L,-.35,1)*.62+.36+np.clip(nor[:,1],0,1)*.12
        by=np.tile(BAYER,(H//4+1,W//4+1))[:H,:W].reshape(-1)
        out=np.zeros((W*H,4),np.uint8); glows={}
        for i in range(1,len(s.ramps)):
            k=mat==i
            if not k.any(): continue
            r=np.array(s.ramps[i]); lv=np.clip(np.floor(sh[k]*len(r)+by[k]*.55),0,len(r)-1).astype(int)
            out[k,:3]=r[lv]; out[k,3]=255
            if i in s.tex:
                g,u0,v0,kk,pm,ch,fl=s.tex[i]; P=hp[k]; u=np.floor((-P[:,0] if fl else P[:,0])*pm/kk+1e-4).astype(int)-u0; v=v0-1-np.floor(pm*((P[:,1]-ch)/kk+ch)+1e-4).astype(int)
                c=g[np.clip(v,0,g.shape[0]-1),np.clip(u,0,g.shape[1]-1)]; w=c[:,3]>0; q=out[k]; q[w,:3]=c[w,:3]; out[k]=q
            if i in s.glow:
                nm,col=s.glow[i]; g=glows.setdefault(nm,np.zeros((W*H,4),np.uint8)); g[k,:3]=hexrgb(col); g[k,3]=255
        out=out.reshape(H,W,4); a=out[...,3]>0
        # selective outline: darkest tone just outside the silhouette
        e=np.zeros_like(a); e[1:]|=a[:-1]; e[:-1]|=a[1:]; e[:,1:]|=a[:,:-1]; e[:,:-1]|=a[:,1:]; e&=~a
        out[e]=(*hexrgb(outline),255)
        return Image.fromarray(out),{k:Image.fromarray(v.reshape(H,W,4)) for k,v in glows.items()}

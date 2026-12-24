"""python tools/gen_world.py -> landmarks, scenery, parallax strips, font and logo"""
import sys,json; from concurrent.futures import ProcessPoolExecutor
import landmarks,scenery; from pack import pack
def lm(n): return n,landmarks.ALL[n]()
def part(n): return getattr(scenery,n)()
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex:
        a=[ex.submit(part,n) for n in('build','strips','logo','font')]; L=dict(ex.map(lm,landmarks.ALL)); b,st,lo,fo=[f.result() for f in a]
    print(pack(L,'assets/landmarks.png','assets/landmarks_glow.png',width=1400).size,pack(b,'assets/scenery.png','assets/scenery_glow.png',width=1400).size)
    for k,(im,g,_) in st.items():
        im.save(f'assets/{k}.png'); g and g.save(f'assets/{k}_glow.png')
    import numpy as np
    from PIL import Image
    def small(im,q):   # area-filtered, then alpha-hardened, so distant copies stay crisp
        im=im.resize((max(1,round(im.width*q)),max(1,round(im.height*q))),Image.LANCZOS); a=np.array(im); a[...,3]=np.where(a[...,3]>110,255,0); return Image.fromarray(a)
    B={}
    for k,(im,g,_) in L.items():      # horizon version, plus a thumbnail for the fork sign
        for suf,q in (('',min(.64,112/im.height,224/im.width)),('_s',min(34/im.height,70/im.width))): B[k+suf]=(small(im,q),small(g,q) if g else None,None)
    print(pack(B,'assets/backdrop.png','assets/backdrop_glow.png',width=1024,trim=False).size)
    lo[0].save('assets/logo.png'); fo.save('assets/font.png')

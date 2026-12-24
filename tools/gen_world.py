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
    for k,q in (('palace_near',.62),('palace_far',.34)):   # horizon versions, area-filtered then alpha-hardened
        def small(im):
            im=im.resize((int(im.width*q),int(im.height*q)),Image.LANCZOS); a=np.array(im); a[...,3]=np.where(a[...,3]>110,255,0); return Image.fromarray(a)
        small(L['palace'][0]).save(f'assets/{k}.png'); small(L['palace'][1]).save(f'assets/{k}_glow.png')
    lo[0].save('assets/logo.png'); fo.save('assets/font.png')

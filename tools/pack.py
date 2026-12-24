import json
from PIL import Image
def pack(items,path,glow_path=None,width=2048,trim=True):
    """items: {name:(img, glow or None, anchor(x,y) or None)}. Anchor = ground contact, default bottom-centre."""
    L=[]
    for n,(im,gl,an) in items.items():
        an=an or (im.width/2,im.height); bb=im.getbbox() if trim else (0,0,*im.size)
        L.append([n,im.crop(bb),gl.crop(bb) if gl else None,an[0]-bb[0],an[1]-bb[1]])
    L.sort(key=lambda t:-t[1].height); x=y=h=0; pos={}
    for n,im,*_ in L:
        if x+im.width+2>width: x=0;y+=h+2;h=0
        pos[n]=(x,y); x+=im.width+2; h=max(h,im.height)
    A=Image.new('RGBA',(width,y+h)); G=Image.new('RGBA',A.size); meta={}
    for n,im,gl,ax,ay in L:
        A.paste(im,pos[n]); meta[n]=[*pos[n],*im.size,round(ax,1),round(ay,1)]
        if gl: G.paste(gl,pos[n])
    A.save(path,optimize=True)
    if glow_path: G.save(glow_path,optimize=True)
    json.dump(meta,open(path.replace('.png','.json'),'w'),separators=(',',':')); return A

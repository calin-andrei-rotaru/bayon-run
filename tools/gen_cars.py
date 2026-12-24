"""python tools/gen_cars.py  ->  assets/cars/<id>.png for every tools/cars/*.py, plus assets/traffic.png"""
import sys,json,importlib,pathlib; from concurrent.futures import ProcessPoolExecutor
from PIL import Image
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import vehicles as V; from pack import pack
CARS=sorted(p.stem for p in (pathlib.Path(__file__).parent/'cars').glob('*.py'))
YAWS=[-64,-50,-38,-27,-18,-9,0,9,18,27,38,50,64]
COL={'dacia_w':'6c7084 a8a898 dcd8c0 f8f4e0 ffffff','dacia_b':'0c2850 184884 2c70bc 58a0e4 a8d8ff','dacia_g':'143c24 246038 3c8850 68b474 b0e4a8','dacia_o':'702408 ac4010 e06418 f89038 ffc880'}
def merge(g):
    o=None
    for v in g.values(): o=v if o is None else Image.alpha_composite(o,v)
    return o
def sheet(path):   # quick look at every car: python tools/gen_cars.py preview.png
    with ProcessPoolExecutor(6) as ex: L=list(ex.map(look,CARS))
    o=Image.new('RGB',(L[0].width,sum(i.height for i in L)))
    for n,i in enumerate(L): o.paste(i,(0,n*i.height))
    o.save(path)
def look(c):
    m=importlib.import_module('cars.'+c).build(0); o=Image.new('RGBA',(1000,140),(176,184,206,255))
    for i,y in enumerate((0,18,50,157.5,202.5)): im,_=m.render(200,140,yaw=y,ground=16,ppm=43,dist=6.6,camh=2.7); o.alpha_composite(Image.alpha_composite(m.shadow(200,140,yaw=y,ground=16,ppm=43,dist=6.6,camh=2.7),im),(i*200,0))
    return o.convert('RGB').resize((1500,210),0) if 0 else o.convert('RGB').resize((2000,280),0)
def job(a):
    car,k,p=a; out={}
    if car:
        m=importlib.import_module('cars.'+car).build(p if k=='p' else 0); kw=dict(ppm=43,dist=6.6,camh=2.7)
        if k=='p':
            for y in YAWS: im,g=m.render(200,140,yaw=y,ground=12,**kw); out[f'p{y}_{p}']=(im,merge(g),(100,128)); p or out.update({f's{y}':(m.shadow(200,140,yaw=y,ground=12,**kw),None,(100,128))})
        elif k=='spin':
            for i in range(p,16,2): im,g=m.render(220,150,yaw=i*22.5,ground=16,**kw); out[f'spin{i}']=(im,merge(g),(110,134)); out[f'sspin{i}']=(m.shadow(220,150,yaw=i*22.5,ground=16,**kw),None,(110,134))
        else:
            for i in range(p,12,2): im,g=m.render(240,240,yaw=30,roll=i*30,cy=.9,ground=80,**kw); out[f'roll{i}']=(im,merge(g),(120,160))
        return out
    m=V.sedan(COL[k]) if k in COL else V.coach(k) if k in('tram','bus') else getattr(V,k)()
    for i,y in enumerate([-36,-22,-10,0,10,22,36]): im,g=m.render(330,230,yaw=y,ppm=38,dist=9 if m.l>5 else 7.5,camh=2.6,ground=44); im=Image.alpha_composite(m.shadow(330,230,yaw=y,ppm=38,dist=9 if m.l>5 else 7.5,camh=2.6,ground=44),im); out[f'{k}_{i}']=(im,merge(g),(165,186))
    return out
if __name__=='__main__':
    if len(sys.argv)>1: sheet(sys.argv[1]); sys.exit()
    jobs=[(c,'p',i) for c in CARS for i in range(4)]+[(c,k,i) for c in CARS for k in('spin','roll') for i in(0,1)]+[('',k,0) for k in [*COL,'hatch','truck','tram','bus','sleigh']]
    R={}
    with ProcessPoolExecutor(8) as ex:
        for (c,*_),o in zip(jobs,ex.map(job,jobs)): R.setdefault(c,{}).update(o)
    metas=sorted((importlib.import_module('cars.'+c).META for c in CARS),key=lambda m:m['order'])
    for c in CARS: print(c,pack(R[c],f'assets/cars/{c}.png',f'assets/cars/{c}_glow.png',width=1024).size)
    json.dump(metas,open('assets/cars/index.json','w'),indent=1); print(pack(R[''],'assets/traffic.png','assets/traffic_glow.png').size)

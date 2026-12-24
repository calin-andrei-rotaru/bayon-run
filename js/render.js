import {SEG,ROAD,MAX,PLAYER_Z,ABILITIES,THEMES,STAGES,LANDMARKS,sizeOf,TRAFFIC} from './data.js';
import {roadOff} from './track.js';
export const W=480,H=270;const F=240,CAM=585,HZ=125,DRAW=300,VIEW=DRAW*SEG;
const hex=h=>[0,2,4].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),css=c=>`rgb(${c.map(v=>v|0).join()})`;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.imageSmoothingEnabled=false;return[c,x]};
const BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
const YAWS=[-64,-50,-38,-27,-18,-9,0,9,18,27,38,50,64],TY=[-36,-22,-10,0,10,22,36];
const nearest=(a,v)=>{let b=0;a.forEach((q,i)=>{if(Math.abs(q-v)<Math.abs(a[b]-v))b=i});return b};
export async function load(prog){
  const img=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(new Error('Could not load '+u));i.src='assets/'+u}),js=u=>fetch('assets/'+u).then(r=>r.json());
  const cars=await js('cars/index.json'),A={img:{},m:{},cars};
  const names=['backdrop','landmarks','scenery','traffic',...cars.map(c=>'cars/'+c.id)],jobs=[];
  for(const n of names){jobs.push(img(n+'.png').then(i=>A.img[n]=i),img(n+'_glow.png').then(i=>A.img[n+'_glow']=i),js(n+'.json').then(j=>A.m[n]=j))}
  for(const n of['hills','city','city_glow','blocks','blocks_glow','woods','clouds','logo','font'])jobs.push(img(n+'.png').then(i=>A.img[n]=i));
  let d=0;jobs.forEach(p=>p.then(()=>prog&&prog(++d/jobs.length)));await Promise.all(jobs);A.all={...A.m.scenery,...A.m.landmarks};return A}
export class Renderer{
  constructor(cv,A){cv.width=W;cv.height=H;this.g=cv.getContext('2d',{alpha:false});this.g.imageSmoothingEnabled=false;this.A=A;
    [this.rc,this.rx]=mk(W,H);this.id=this.rx.createImageData(W,H);this.px=new Uint32Array(this.id.data.buffer);
    this.noise=new Uint8Array(65536);let s=86;for(let i=0;i<65536;i++){s=Math.imul(s^s>>>13,1274126177)+i|0;this.noise[i]=(s>>>16)&255}
    for(let y=0;y<256;y++)for(let x=0;x<256;x++){const i=y*256+x;if(this.noise[i]>236)for(const j of[i+1,i+256,i+257])this.noise[j&65535]=Math.max(this.noise[j&65535],232)}
    this.flakes=Array.from({length:460},()=>({x:(Math.random()-.5)*9,y:Math.random()*4-1.6,z:Math.random()*8+.5}));this.parts=[];this.pops=[];this.fonts={};this.lut=new Uint32Array(17*8);this.bg=0;this.t=0;this.shake=0;this.tints={};this.setZone(STAGES[0][0],1)}
  // ---- light moods
  theme(n,now){if(this.th===n&&!now)return;this.prev=now?null:this.th;this.th=n;this.fade=now?1:0;this.skyA=this.skyB||null;this.skyB=this.sky(THEMES[n]);if(now){this.pal(n,n,1);this.retint(1)}}
  pal(a,b,t){const A=THEMES[a],B=THEMES[b],m=k=>mix(hex(A[k]),hex(B[k]),t),hz=m('haze'),sA=m('snowA'),sB=m('snowB'),sh=m('shade'),rA=m('roadA'),rB=m('roadB'),L=(c,q,t)=>mix(c,q,t),wh=[255,255,255];this.haze=hz;
    const C=[sA,sB,sh,rA,rB,L(sA,wh,.35),L(rA,sA,.5),L(L([110,180,230],sB,.35),rA,.15),L([200,240,255],sA,.4),L(sh,sA,.45),L(sA,wh,.6),L(rA,[14,12,26],.55),L(sB,sh,.75),L(L([90,150,200],sh,.4),rA,.2),L(sA,[150,210,240],.4),L(rA,wh,.12),L([216,44,52],sh,.2)];
    C.forEach((c,i)=>{for(let f=0;f<8;f++){const q=mix(c,hz,f/8);this.lut[i*8+f]=0xff000000|(q[2]<<16)|(q[1]<<8)|q[0]}})}
  sky(T){const[c,x]=mk(W,200),d=x.createImageData(W,200),k=T.sky.map(hex);for(let y=0;y<200;y++)for(let X=0;X<W;X++){let t=Math.min(1,y/128);t=(Math.floor(t*22+BAY[(y&3)*4+(X&3)]/16)/22);const q=t<.5?mix(k[0],k[1],t*2):mix(k[1],k[2],Math.min(1,t*2-1)),i=(y*W+X)*4;d.data[i]=q[0];d.data[i+1]=q[1];d.data[i+2]=q[2];d.data[i+3]=255}x.putImageData(d,0,0);
    if(T.stars)for(let i=0;i<120;i++){x.fillStyle=i%5?'#aab4e8':'#fff';x.fillRect((i*197)%W,(i*i*31)%105,1,1)}
    const s=T.sun;if(s)for(let y=-s.r;y<s.r;y++){const w=Math.sqrt(s.r*s.r-y*y)|0,t=(y+s.r)/(2*s.r);if(!s.moon&&y>0&&(y%7)<y/s.r*4.5)continue;x.fillStyle=css(mix(hex(s.a),hex(s.b),t));x.fillRect(s.x-w,s.y+y,w*2,1)}return c}
  retint(t){const T=THEMES[this.th],P=THEMES[this.prev||this.th],ti=mix(hex(P.tint),hex(T.tint),t),gl=P.glow+(T.glow-P.glow)*t,hz=mix(ti,hex(T.haze),.42);
    const go=(n,col,glow,h)=>{const s=this.A.img[n];if(!s)return;let o=this.tints[n];if(!o){o=this.tints[n]=mk(s.width,s.height)}const x=o[1];x.globalCompositeOperation='source-over';x.globalAlpha=1;x.clearRect(0,0,s.width,s.height);x.drawImage(s,0,0);x.globalCompositeOperation='multiply';x.fillStyle=css(col);x.fillRect(0,0,s.width,s.height);if(h){x.globalCompositeOperation='source-over';x.globalAlpha=h;x.fillStyle=css(hex(T.haze));x.fillRect(0,0,s.width,s.height)}x.globalAlpha=1;x.globalCompositeOperation='destination-in';x.drawImage(s,0,0);
      const g=this.A.img[n+'_glow'];if(g&&glow>0){x.globalCompositeOperation='source-over';x.globalAlpha=glow;x.drawImage(g,0,0);x.globalAlpha=1}};
    go('landmarks',ti,gl);go('scenery',ti,gl);go('traffic',ti,Math.max(gl,.0));go('cars/'+this.car,mix(ti,[255,255,255],.35),gl*.8);go('hills',ti,0,.22);for(const n of['city','blocks','woods'])go(n,ti,gl,.18);go('backdrop',ti,gl,.06);go('clouds',ti,0,.1)}
  // a zone is a light mood, a skyline and one landmark on the horizon
  setZone(st,now){if(this.zone===st&&!now)return;this.zoneWas=now?null:this.zone;this.zone=st;this.zf=now?1:0;if(now){this.bg=0;this.lx=0}this.theme(st.th,now)}
  setCar(id){if(this.car!==id){this.car=id;this.retint(1)}}
  // ---- text
  font(c){if(this.fonts[c])return this.fonts[c];const f=this.A.img.font,[o,x]=mk(f.width,f.height);x.drawImage(f,0,0);x.globalCompositeOperation='source-in';x.fillStyle=c;x.fillRect(0,0,f.width,f.height);return this.fonts[c]=o}
  text(s,x,y,c='#fff',k=1,al=0,sh='#140a30'){s=String(s).toUpperCase();const w=s.length*7*k;x=Math.round(x-(al===1?w/2:al===2?w:0));y=Math.round(y);const put=(f,dx,dy)=>{for(let i=0;i<s.length;i++){let q=s.charCodeAt(i)-32;if(q>58)q=59+'ĂÂÎȘȚ'.indexOf(s[i]);if(q>0)this.g.drawImage(f,q*8,0,7,10,x+i*7*k+dx,y-2*k+dy,7*k,10*k)}};if(sh){const f=this.font(sh);for(const[a,b]of k>1?[[-1,0],[1,0],[0,-1],[0,1],[k,k]]:[[1,1],[1,0],[0,1]])put(f,a,b)}put(this.font(c),0,0)}
  pop(s,c='#ffe860',k=2,d=1.1,y=96){this.pops=this.pops.filter(p=>p.y!==y);this.pops.push({s,c,k,d,t:0,y})}
  // ---- one frame of the world
  world(G,dt,demo){const g=this.g;this.t+=dt;
    if(this.fade<1){const a=this.fade;this.fade=Math.min(1,this.fade+dt/2);this.pal(this.prev,this.th,this.fade);if((a*4|0)!==(this.fade*4|0))this.retint(Math.ceil(this.fade*4)/4)}
    const S=G.t.s,pos=G.pos,base=pos/SEG|0,ps=G.seg(pos+PLAYER_Z),fr=(pos+PLAYER_Z)/SEG%1,nx=S[ps.i+1]||ps;
    const y0=ps.y+(nx.y-ps.y)*fr,ahead=G.seg(pos+PLAYER_Z+9000);const slope=(ahead.y-y0)/9000;this.pitch=(this.pitch||0)+((slope*150)-(this.pitch||0))*Math.min(1,dt*3);
    const hz=Math.round(HZ-Math.max(-26,Math.min(26,-this.pitch*-1*.45))),camY=y0+CAM,sp=G.speed/MAX;
    const shx=this.shake>0?(Math.random()-.5)*this.shake*9:0,shy=this.shake>0?(Math.random()-.5)*this.shake*7:(sp>.05&&G.off?Math.random()*2:0);this.shake=Math.max(0,this.shake-dt*2);
    const camX=G.x*ROAD*.93+(G.phi*(G.drift||0))*1.6;this.bg+=ps.curve*sp*dt*22;this.lx=Math.max(-190,Math.min(190,(this.lx-ps.curve*sp*dt*17)*Math.exp(-dt*.22)));this.zf=Math.min(1,this.zf+dt/1.1);
    // project
    const P=this.P||(this.P=Array.from({length:DRAW+2},()=>({})));let x=-(G.view||0)*0,dx=G.view||0;let maxy=H;const n0=base+1;let vis=0;
    for(let i=0;i<=DRAW;i++){const s=S[n0+i];if(!s)break;vis=i;const z=Math.max(60,(n0+i)*SEG-pos);const p=P[i],k=F/z;const back=n0+i<ps.i;p.z=z;p.k=k;p.x=W/2+(x-camX)*k+shx;p.y=hz+(camY-s.y)*k+shy;p.w=ROAD*k;p.dx=dx;p.s=s;p.clip=H;if(!back){x+=dx;dx+=s.curve}}
    this.sky_(G,hz+shy|0,dt);
    // road, near to far
    const px=this.px;px.fill(0);
    let top=H;const p0=P[0];for(let i=0;i<vis;i++){const a=P[i],b=P[i+1];a.clip=top;let ya=a.y,yb=b.y;if(i===0&&ya<H){ya=H}
      const y1=Math.min(top-1,Math.ceil(ya)-1),y2=Math.max(0,Math.ceil(yb));if(y2<=y1){const inv=1/(a.y-b.y);for(let y=y1;y>=y2;y--){const t=(a.y-y)*inv,w=a.w+(b.w-a.w)*t,X=a.x+(b.x-a.x)*t;this.row(y,X,w,a.s,b.s,Math.max(0,Math.min(1,t)),F*ROAD/w,pos)}top=Math.min(top,y2)}}
    P[vis].clip=top;for(let y=Math.max(0,hz+shy|0);y<top;y++){const c=this.lut[7];px.fill(c,y*W,y*W+W)}
    this.rx.putImageData(this.id,0,0);g.drawImage(this.rc,0,0);
    // sprites, far to near
    const by=this.by||(this.by=new Map());by.clear();for(const c of G.cars){const i=(c.z/SEG|0)-n0;if(i>=0&&i<vis)(by.get(i)||by.set(i,[]).get(i)).push(c)}
    let drawn=false;const pi=ps.i-n0;
    for(let i=vis-1;i>=0;i--){const p=P[i];if(i===pi&&!demo){this.player(G,dt,hz,shx,shy);drawn=true}
      if(p.s.sp)for(const o of p.s.sp)this.obj(o,p,i);
      const cs=by.get(i);if(cs)for(const c of cs){const q=P[i+1],f=c.z/SEG%1,k=p.k+(q.k-p.k)*f,cx=p.x+(q.x-p.x)*f,cy=p.y+(q.y-p.y)*f,sx=cx+G.carX(c)*ROAD*k,yaw=(Math.atan(p.dx/SEG)-Math.atan((sx-W/2)/F))*57.3+(c.tx-c.x)*14,fl=c.fly;this.spr('traffic',c.kind+'_'+(fl?(fl.t*22|0)%7:nearest(TY,yaw)),sx,fl?cy-Math.sin(Math.min(1,fl.t/1.3)*3.14)*2600*k:cy,k*4.96*(c.kind==='sleigh'||c.kind.length<6||c.kind.startsWith('dacia')?1.12:1),p.clip,1);}}
    if(!drawn&&!demo)this.player(G,dt,hz,shx,shy);
    this.weather(G,dt,sp,hz);
    if(G.boost>0&&!demo){g.fillStyle='rgba(255,255,255,.55)';for(let i=0;i<22;i++){const a=Math.random()*6.28,r=150+Math.random()*120;const X=W/2+Math.cos(a)*r*1.3,Y=hz+Math.sin(a)*r;for(let j=0;j<9;j++)g.fillRect(X+Math.cos(a)*j*3|0,Y+Math.sin(a)*j*2|0,2,1)}}
  }
  sky_(G,hz,dt){const g=this.g;g.fillStyle=css(this.haze);g.fillRect(0,0,W,H);const oy=hz-HZ-2;
    if(this.fade<1&&this.skyA){g.drawImage(this.skyA,0,oy);g.globalAlpha=this.fade}g.drawImage(this.skyB,0,oy);if(oy>0){g.drawImage(this.skyB,0,0,W,1,0,0,W,oy)}g.globalAlpha=THEMES[this.th].clouds;
    const strip=(n,y,f,extra=0)=>{const c=this.tints[n][0],o=(((this.bg*f+extra)%1024)+1024)%1024|0;for(let x=-o;x<W;x+=1024)g.drawImage(c,x,y)};strip('clouds',hz-122,.35,this.t*3);g.globalAlpha=1;
    strip('hills',hz-68,.6);const t=this.zf,Z=this.zone,O=this.zoneWas,mark=(z,x,k)=>{const m=this.A.m.backdrop[z.bg];g.drawImage(this.tints.backdrop[0],m[0],m[1],m[2],m[3],x-m[2]/2|0,hz+3-m[3]*k|0,m[2],m[3])};
    if(t<1&&O){g.globalAlpha=1-t;strip(O.sky,hz-74,1);g.globalAlpha=t}strip(Z.sky,hz-74,1);g.globalAlpha=1;
    // the old landmark sinks behind the horizon first, then the new one rises dead ahead
    if(t<.45&&O)mark(O,240+this.lxWas,1-t/.45);else{if(t<1)this.lx*=.5;const q=O?Math.min(1,(t-.45)/.5):1;mark(Z,240+this.lx,1-(1-q)**3)}if(t>=1||!O)this.lxWas=this.lx}
  row(y,cx,w,s,s2,t,z,pos){const L=this.lut,px=this.px,N=this.noise,inv=1/w,wz=z+pos,band=(wz/1100|0)&1,near=w>34,zn=((wz/26|0)&255)<<8,zn2=((wz/90|0)&255)<<8;let o=y*W;const fz=Math.min(6.9,Math.max(0,(z-9000)/(VIEW-9000))*9),by=(y&3)*4;
    const fk=s.f>=0;let rA=0,rB=0;if(fk){const l=(p,q)=>p+(q-p)*t,s3=s2.f<0?s:s2;rA=l(roadOff(s,-1),roadOff(s3,-1));rB=l(roadOff(s,1),roadOff(s3,1))}
    const lw=Math.max(.02,.62*inv),ew=Math.max(.032,1*inv),dash=wz%1500<620,ice=s.ice,ri=s.river,road=band?3:4,snow=band?0:1,sk=s.sk;
    for(let X=0;X<W;X++){let u=(X+.5-cx)*inv;let v=u;if(fk){const a=u-rA,b=u-rB;v=(a<0?-a:a)<(b<0?-b:b)?a:b;if(s.f<=1&&u>-s.f&&u<s.f&&(v<-1||v>1))v=0}
      const a=v<0?-v:v;let c;
      if(a<1){c=road;if(near){const n=N[zn+((u*70+512)&255)];if(n>250)c=15;else if(a>.72&&n>250-(a-.72)*640)c=6}
        if(ice&&u>ice[0]-ice[1]&&u<ice[0]+ice[1]){c=7;if((((u*26+wz*.006)|0)%5)===0||N[zn2+((u*40+512)&255)]>228)c=8}
        const e=a-.92;if((e<0?-e:e)<ew)c=5;else if(dash){const q=a-.333;if((q<0?-q:q)<lw)c=5}
      }else if(a<1.055)c=((wz/420|0)&1)?16:10;
      else if(a<1.17)c=v<0?9:10;else if(a<1.23)c=2;
      else{c=snow;if(ri&&u*ri>1.9&&u*ri<4.6){c=13;const n=N[zn2+((u*22+512)&255)];if(n>222)c=14;if(u*ri<1.98||u*ri>4.5)c=2}else if(near){const n=N[zn+((u*46+512)&255)];if(n>246)c=2;else if(n<9)c=10}}
      let f=fz+BAY[by+(X&3)]/16|0;if(f>7)f=7;px[o+X]=L[c*8+f]}
    if(sk){const ww=Math.max(1,w*.055|0);for(let i=0;i<sk.length&&i<8;i++){const X=cx+sk[i]*w-ww/2|0;for(let j=0;j<ww;j++){const q=X+j;if(q>=0&&q<W){const a=Math.abs(sk[i]);px[o+q]=L[(a>1.05?12:11)*8+Math.min(7,fz|0)]}}}}}
  spr(at,n,x,y,k,clip,al,flip){const m=this.A.m[at][n];if(!m)return;const w=m[2]*k,h=m[3]*k,X=x-m[4]*k,Y=y-m[5]*k;if(X>W||X+w<0||w<1||Y>=clip)return;let sh=m[3],dh=h;if(Y+h>clip){dh=clip-Y;sh=m[3]*dh/h}if(sh<1)return;const g=this.g;if(al<1)g.globalAlpha=al;g.drawImage(this.tints[at][0],m[0],m[1],m[2],sh,X|0,Y|0,Math.ceil(w),Math.ceil(dh));g.globalAlpha=1}
  obj(o,p,i){const at=this.A.m.landmarks[o.n]?'landmarks':'scenery',k=p.k*4.5*sizeOf(o.n)[0],al=i>DRAW-40?(DRAW-i)/40:1;this.spr(at,o.n,p.x+o.x*p.w,p.y,k,p.clip,al)}
  player(G,dt,hz,shx,shy){const g=this.g,cx=W/2+(G.x*ROAD-(G.x*ROAD*.93+(G.phi*(G.drift||0))*1.6))*F/PLAYER_Z+shx,sp=G.speed/MAX,cy=hz+CAM*F/PLAYER_Z+shy;this.px0=cx;this.py0=cy;const at='cars/'+this.car;
    const jig=sp>.1&&!G.crash?((this.t*22|0)&1&&(G.off||sp>.6)?1:0):0;
    let n;if(G.crash){const c=G.crash;n=c.type==='spin'?'spin'+(((c.t*15|0)*c.dir%16+16)%16):c.t<1.6?'roll'+((c.t*13|0)*c.dir%12+12)%12:'p0_0'}
    else{const yaw=G.phi*G.dir+(G.steer||0)*(8+3*sp)*(G.phi>12?0:1);n=`p${YAWS[nearest(YAWS,yaw)]}_${(this.t*(4+sp*14)|0)&3}`}
    const K=G.is('mini')?this.mk=Math.max(.5,(this.mk||1)-dt*2.5):this.mk=Math.min(1,(this.mk||1)+dt*2.5),AB=G.act>0?ABILITIES[G.car.ability]:null;
    // ability aura on the road, then the shadow that belongs to this exact pose
    if(AB&&(G.act>1.5||(this.t*10|0)&1)){g.fillStyle=AB.c;for(let j=0;j<17;j++){const q=Math.sqrt(1-((j-8)/8.7)**2)*(58+Math.sin(this.t*14)*4)*K;g.globalAlpha=.42;g.fillRect(cx-q|0,cy-(15-j+8)*K|0,q*2|0,1)}g.globalAlpha=1}
    const ss=n.startsWith('roll')?'s0':n.startsWith('spin')?'s'+n:'s'+n.slice(1,n.lastIndexOf('_'));this.spr(at,ss,cx,cy,K*(1-G.air/170),H+60,1);
    const blink=G.crash&&G.crash.t>1.6&&(this.t*12|0)&1;if(!blink)this.spr(at,n,cx,cy-jig-G.air,K,H+60,1);
    if(this.brk&&!G.crash){const m=this.A.m[at][n],gl=this.A.img[at+'_glow'];if(m){g.globalCompositeOperation='lighter';g.drawImage(gl,m[0],m[1],m[2],m[3],cx-m[4]*K|0,cy-jig-m[5]*K|0,m[2]*K,m[3]*K);g.globalCompositeOperation='source-over'}}
    if(G.boost>0){const d=G.phi*G.dir/57;for(const s of[-1,1])for(let j=0;j<5;j++){g.fillStyle=['#fff','#ffe860','#ff9030','#ff4848','#a02080'][j];const r=(G.is('turbo')?9:6)-j+Math.random()*2;g.fillRect(cx+s*28*K-d*20-r/2|0,cy-15+j*(G.is('turbo')?6:4)|0,r,G.is('turbo')?6:4)}}
    if(AB&&G.car.ability==='vip'&&(this.t*7|0)&1){g.globalCompositeOperation='lighter';g.fillStyle='rgba(40,110,255,.5)';const sx=(this.t*3.5|0)&1?-1:1;for(let j=0;j<9;j++){const q=Math.sqrt(1-((j-4)/4.6)**2)*26;g.fillRect(cx+sx*14-q|0,cy-84+j*3|0,q*2|0,3)}g.globalCompositeOperation='source-over'}
    if(AB&&G.car.ability==='tank'&&Math.random()<.6)this.parts.push({x:cx-26,y:cy-16,vx:-30-Math.random()*60,vy:-120-Math.random()*60,r:5+Math.random()*7,t:.7,c:['#181820','#2c2c38','#44444f'][Math.random()*3|0]});
    if(AB&&G.car.ability==='quattro')for(const q of[-1,1])this.parts.push({x:cx+q*42,y:cy-5,vx:q*(20+Math.random()*50),vy:-60-Math.random()*70,r:2+Math.random()*3,t:.4,c:'#40e0ff'});
    // spray
    const TC=['#ffffff','#7cc8ff','#ffb030','#ff50d0'];let rate=0;if(sp>.12){if(G.drift)rate=5;else if(G.off)rate=5;else if(G.slide||G.crash)rate=3;else if(sp>.5)rate=.5}
    while(rate>0){if(Math.random()<rate)this.parts.push({x:cx+(Math.random()<.5?-1:1)*(34+Math.random()*14)*K,y:cy-4,vx:(Math.random()-.5)*90-(G.drift||0)*110,vy:-40-Math.random()*(G.off||G.drift?150:60),r:2+Math.random()*(G.off||G.drift?6:3),t:.55,c:G.drift&&Math.random()<.45?TC[G.tier]:Math.random()<.3?'#b8ccf0':'#ffffff'});rate--}
    this.parts=this.parts.filter(p=>(p.t-=dt)>0);for(const p of this.parts){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=330*dt;g.fillStyle=p.c;const r=Math.max(1,p.r*p.t*1.9)|0;g.fillRect(p.x|0,p.y|0,r,r)}}
  weather(G,dt,sp,hz){const g=this.g,T=THEMES[this.th],n=Math.min(this.flakes.length,210*T.snow|0),c=G.seg(G.pos+PLAYER_Z).curve;g.fillStyle='#fff';for(let i=0;i<n;i++){const f=this.flakes[i];f.z-=dt*(.5+sp*8);f.y+=dt*.8;f.x+=dt*(Math.sin(this.t+i)*.3-c*sp*.35+(T.snow>1?1.2:0));if(f.z<.35||f.y>2.4){f.z=f.z<.35?8:f.z;f.x=(Math.random()-.5)*(2+f.z*2);f.y=f.y>2.4?-1.8:Math.random()*4-2}const X=W/2+f.x*F/f.z*.6,Y=hz+f.y*F/f.z*.4;if(X>0&&X<W&&Y>0&&Y<H){const r=f.z<1.6?3:f.z<4?2:1;g.fillRect(X|0,Y|0,r,r+(sp>.7&&f.z<2?1:0))}}}
  bar(x,y,w,h,v,cols){const g=this.g;g.fillStyle='#140a30';g.fillRect(x-1,y-1,w+2,h+2);const n=w/4|0;for(let i=0;i<n;i++){g.fillStyle=i/n<v?cols[Math.min(cols.length-1,i/n*cols.length|0)]:'#3a3460';g.fillRect(x+i*4,y,3,h)}}
  hud(G,dt,best){const t=Math.ceil(G.time),lo=G.time<10&&G.mode==='race';
    this.text('TIME',10,8,'#ffe860');if(!lo||(this.t*6|0)&1)this.text(String(t).padStart(2,'0'),10,20,lo?'#ff5050':'#fff',3);
    this.text('SCORE',W/2,8,'#7cd8ff',1,1);this.text(String(G.score|0).padStart(8,'0'),W/2,19,'#fff',1,1);if(best)this.text('TOP '+String(best).padStart(8,'0'),W/2,30,'#ff90d0',1,1);
    const m=G.total/60|0,s=(G.total%60);this.text('TRIP',W-10,8,'#ffe860',1,2);this.text(`${m}'${s.toFixed(1).padStart(4,'0')}`,W-10,19,'#fff',1,2);
    // route pyramid, like the course map
    for(let l=0;l<5;l++)for(let k=0;k<=l;k++){const x=W-54+l*10,y=46+(k-l/2)*8;this.g.fillStyle='#140a30';this.g.fillRect(x-1,y-1,8,7);const on=G.path[l]===k;this.g.fillStyle=l===G.l&&on&&(this.t*4|0)&1?'#fff':on?'#ffe860':'#5a6cb8';this.g.fillRect(x,y,6,5)}
    const kmh=G.speed/MAX*293|0,T=this.touch,vy=T?52:H-34,sy=T?92:H-26;   // touch buttons own the bottom corners
    this.text(String(kmh).padStart(3,' '),12,vy,G.boost>0?'#ffb030':'#fff',2);this.text('KM/H',58,vy+8,'#7cd8ff');this.bar(12,vy+22,96,6,G.rev||0,['#40e080','#40e080','#a0f060','#ffe860','#ff9030','#ff4848']);this.text(G.gear?'HIGH':'LOW',90,vy+8,G.gear?'#ffe860':'#40e080');
    this.text('STAGE '+G.path.length,W-10,sy,'#7cd8ff',1,2);this.text(this.zone.n,W-10,sy+12,'#fff',1,2);
    if(G.ab&&G.mode!=='done'){const A=G.ab,on=G.act>0,rdy=G.power>=1,f=(this.t*5|0)&1,py=T?88:218;this.text(rdy&&!T?'X '+A.n:A.n,12,py,on||rdy&&f?'#fff':rdy?A.c:'#9ab0e0');this.bar(12,py+10,96,4,G.power,on&&f?['#fff']:[A.c])}
    if(G.drift){const v=Math.min(1,G.charge/2.1);this.bar(W/2-48,H-10,96,5,v,['#fff','#7cc8ff','#7cc8ff','#ffb030','#ffb030','#ff50d0'])}
    const sg=G.seg(G.pos+PLAYER_Z+7000);let low=0;if(sg.f>=0&&!sg.ch&&G.l<4){const a=STAGES[G.l+1],b=(this.t*5|0)&1,w=Math.sign(G.x);const Y=T?112:56;low=Y+62;const L=a[G.k],Q=a[G.k+1],pic=(z,x)=>{const m=this.A.m.backdrop[z.bg+'_s'];this.g.drawImage(this.A.img.backdrop,m[0],m[1],m[2],m[3],x-m[2]/2|0,Y+39-m[3],m[2],m[3])};this.g.fillStyle='rgba(12,40,90,.9)';this.g.fillRect(24,Y,432,54);this.g.fillStyle=w<0?'#2c6cc0':'#143060';this.g.fillRect(24,Y,215,54);this.g.fillStyle=w>0?'#2c6cc0':'#143060';this.g.fillRect(241,Y,215,54);this.g.fillStyle='#fff';this.g.fillRect(24,Y,432,1);this.g.fillRect(24,Y+53,432,1);pic(L,131);pic(Q,349);this.text((b&&w<0?'<< ':'< ')+L.n,131,Y+43,w<0?'#ffe860':'#9ab0e0',1,1);this.text(Q.n+(b&&w>0?' >>':' >'),349,Y+43,w>0?'#ffe860':'#9ab0e0',1,1)}
    if(this.lm){this.lm.t+=dt;const q=this.lm.t,o=q<.3?1-q/.3:q>3.4?(q-3.4)/.3:0;if(q>3.7)this.lm=null;else{const[a,c]=LANDMARKS[this.lm.n],w=Math.max(a.length,c.length)*7+20,x=-o*(w+12),ly=T?150:178;this.g.fillStyle='rgba(20,10,48,.82)';this.g.fillRect(x+8,ly,w,28);this.g.fillStyle='#d8202c';this.g.fillRect(x+8,ly,4,28);this.text(a,x+18,ly+5,'#ffe860');this.text(c,x+18,ly+17,'#fff')}}
    this.pops=this.pops.filter(p=>(p.t+=dt)<p.d);for(const p of this.pops){const k=p.t<.08?p.k+1:p.k;if(p.t<p.d-.3||(this.t*20|0)&1)this.text(p.s,W/2,Math.max(low,p.y)-(p.t<.08?4:0),p.c,k,1)}}
  logo(x,y,k=1){const l=this.A.img.logo;this.g.drawImage(l,Math.round(x-l.width*k/2),Math.round(y),l.width*k,l.height*k)}
}

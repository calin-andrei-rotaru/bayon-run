import {SEG,ROAD,STAGES,BOARDS,sizeOf} from './data.js';
export function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const inn=(a,b,p)=>a+(b-a)*p*p, io=(a,b,p)=>a+(b-a)*(.5-Math.cos(p*Math.PI)/2);
export const FORK_WIDE=130,FORK_HOLD=130,FORK_OUT=430,FORK_K=30/(FORK_OUT*FORK_OUT);
export class Track{
  constructor(atlas){this.s=[];this.atlas=atlas;this.y=0;this.stages=[]}
  push(curve,y,st){const g={i:this.s.length,curve,y,sp:null,f:-1,ice:0,st,sk:null,river:st.river||0};this.s.push(g);return g}
  // ease in, hold, ease out: same three-part curve language OutRun's level data uses
  sec(a,h,b,c,dy,st){const y0=this.y,n=a+h+b;for(let i=0;i<n;i++){const cv=i<a?inn(0,c,i/a):i<a+h?c:io(c,0,(i-a-h)/b);this.push(cv,io(y0,y0+dy,(i+1)/n),st)}this.y=y0+dy}
  put(i,n,x){const g=this.s[i];if(g)(g.sp||(g.sp=[])).push({n,x})}
  // place by the inner edge, so wide buildings never sit on the road
  side(i,n,sd,gap){const m=this.atlas[n];if(!m)return;const hw=m[2]*sizeOf(n)[0]*4.5/2/ROAD;this.put(i,n,sd*(1+gap+hw))}
  stage(l,k){
    const st=STAGES[l][k],r=rng(1986+l*97+k*31),from=this.s.length;this.stages.push({l,k,st,from});
    this.sec(20,l?50:150,20,0,0,st);let last=r()<.5?-1:1;
    while(this.s.length-from<st.len){
      const t=r();let c=st.k*(.55+.6*r())*(last=r()<.72?-last:last);const dy=(r()-.5)*2*st.h*SEG*.42;
      if(t<.16)this.sec(30,30+r()*50|0,30,0,dy,st);
      else if(t<.34){this.sec(26,30,26,c,dy,st);this.sec(26,34,30,-c,-dy*.5,st);last=-last}   // S bend
      else if(t<.46)this.sec(30,90+r()*50|0,34,c*1.12,dy,st);                                  // long drift bend
      else this.sec(34,30+r()*50|0,36,c*.85,dy,st);
    }
    this.sec(20,30,20,0,-this.y*.25|0,st);const to=this.s.length,N=to-from;
    // --- scenery
    const busy=st.lm.map(([n,sd,p])=>[from+p*N|0,sd,n]);const free=(i,sd)=>!busy.some(b=>b[1]===sd&&i>b[0]-64&&i<b[0]+30);
    for(const[i,sd,n]of busy){this.side(i,n,sd,n==='palace'?1.1:.45);if(n!==st.bg||i>from+600)this.s[Math.max(from,i-95)].info=n;for(const d of[-50,-34,-18])this.side(i+d,'lamp',sd,.16)}
    for(let i=from+(l?16:26),q=0;i<to;i+=13,q++)for(const sd of[-1,1]){if(!free(i,sd)||r()<.12)continue;if(this.s[i].river===sd){if(q%3===0)this.side(i,'lamp',sd,.14);continue}const n=st.near[r()*st.near.length|0];this.side(i,n,sd,.18+r()*.5)}
    for(let i=from+40;i<to;i+=st.far[0].startsWith('bloc')?46:58)for(const sd of[-1,1]){if(!free(i,sd)||this.s[i].river===sd)continue;this.side(i+(r()*14|0),st.far[r()*st.far.length|0],sd,1.0+r()*.5)}
    for(let i=from+90;i<to-60;i+=170+r()*120|0){const sd=r()<.5?-1:1;if(free(i,sd)&&this.s[i].river!==sd)this.side(i,BOARDS[r()*BOARDS.length|0],sd,.2)}
    for(let i=from+60;i<to;i+=31){const sd=r()<.5?-1:1;this.side(i,r()<.75?'pile':'dog',sd,r()<.5?.1:1.4)}
    for(let j=1;j<4;j++)this.side(from+N*j/4|0,'km'+j,1,.08);
    for(let i=from;i<to-30;i++)if(Math.abs(this.s[i].curve)<.25&&Math.abs(this.s[i+26].curve)>st.k*.55){this.side(i+6,this.s[i+26].curve>0?'right':'left',this.s[i+26].curve>0?-1:1,.12);i+=70}
    // --- ice sheets
    for(let j=0;j<st.ice*3;j++){const a=from+200+r()*(N-320)|0,len=22+r()*26|0,c=(r()-.5)*1.1,w=.28+r()*.22;for(let i=0;i<len;i++)this.s[a+i].ice=[c,w*Math.sin(Math.PI*(i+.5)/len)];if(j===0)this.side(a-50,'b_gheata',1,.2)}
    if(!l){this.put(from+12,'start',0);for(let i=0;i<9;i++){this.side(from+6+i*4,'crowd'+i%3,-1,.12);if(i>2)this.side(from+6+i*4,'crowd'+(i+1)%3,1,.12)}this.side(from+13,'light',1,.1);this.s[from+50].info='palace'}
    else this.put(from+24,'check',0);
    if(l<4)this.fork(st);
    else{const f=this.s.length;this.sec(1,60,1,0,0,st);this.put(f+20,'finish',0);this.s[f+20].finish=1;this.sec(1,520,1,0,0,st);for(let i=0;i<16;i++){this.side(f+8+i*6,'crowd'+i%3,i%2?1:-1,.12)}for(let i=0;i<24;i++)this.side(f+110+i*16,i%3?'xmas':'snowman',i%2?1:-1,.3)}
  }
  fork(st){const a=this.s.length;this.forkAt=a;
    for(let i=0;i<FORK_WIDE;i++)this.push(0,this.y,st).f=io(0,1,i/FORK_WIDE);
    for(let i=0;i<FORK_HOLD;i++)this.push(0,this.y,st).f=1;
    for(let i=0;i<FORK_OUT;i++){const g=this.push(0,this.y,st);g.f=1+FORK_K*i*i;if(i===40)g.commit=1;if(i>34&&i%26===9){const n=i<60?'pile':st.near[i%st.near.length];if(g.f>1.35+(n==='pile'?-.25:.6))this.put(g.i,n,0)}}
    for(let i=0;i<FORK_WIDE+FORK_HOLD+FORK_OUT;i+=15){const g=this.s[a+i],n=st.near[(i/15|0)%st.near.length];for(const sd of[-1,1])this.put(a+i,n,sd*(g.f+1.75))}
    this.put(a+FORK_WIDE+FORK_HOLD+58,'left',-.0);
  }
  // Player picked a side: that road becomes the straight reference, the other one peels away.
  commit(side,st){const a=this.forkAt+FORK_WIDE+FORK_HOLD;for(let i=this.forkAt;i<a+FORK_OUT;i++){const g=this.s[i];g.ch=side;if(i>=a)g.curve+=side*2*FORK_K*ROAD;if(g.sp&&i>=a)for(const p of g.sp)p.x-=side*g.f}
    // the chosen zone starts here, not at the checkpoint
    for(let i=a+100;i<a+FORK_OUT;i++){const g=this.s[i];if(g.sp)for(const p of g.sp)if(p.n!=='pile')p.n=st.near[(i/15|0)%st.near.length]}
    for(let i=a+170;i<a+FORK_OUT-20;i+=48)this.side(i,st.far[(i/48|0)%st.far.length],side,1.1)}
}
// centre of the road on a given side, in half-road units
export const roadOff=(g,side)=>g.f<0?0:g.ch?(side===g.ch?0:side*2*g.f):side*g.f;

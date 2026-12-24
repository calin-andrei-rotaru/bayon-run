// Plays every stage holding slides through bends and reports how often each drift tier is reached.
import fs from 'fs';import {Game} from '../js/sim.js';import {STAGES} from '../js/data.js';import {SEG,PLAYER_Z} from '../js/data.js';
const J=f=>JSON.parse(fs.readFileSync(new URL('../assets/'+f,import.meta.url)));const atlas={...J('scenery.json'),...J('landmarks.json')};
STAGES.forEach((lv,l)=>lv.forEach((st,k)=>{const tr=[0,0,0,0];let off=0,crash=0,n=0,drift=0;for(let s=0;s<4;s++){const g=new Game(atlas,{topSpeed:293,accel:1,grip:1,drift:1},{seed:s,infinite:true});g.l=l;g.k=k;g.t.s=[];g.t.y=0;g.t.stage(l,k);g.cars=[];g.density=()=>0;g.mode='race';g.speed=9000;
  while(g.pos/SEG<st.len-60){const c=g.seg(g.pos+PLAYER_Z+1800).curve,d=Math.sign(c),here=g.seg(g.pos+PLAYER_Z).curve;const dr=g.drift?here*g.drift>.35:Math.abs(c)>1.2;const e=(g.drift?g.drift*.25:0)-g.x;const st2=g.drift?(e*g.drift>.12?g.drift:e*g.drift<-.12?-g.drift:0):dr?d:(e>.12?1:e<-.12?-1:0);
    g.step(1/60,{gas:1,drift:dr,left:st2<0,right:st2>0});n++;off+=g.off;drift+=!!g.drift;for(const[a,b]of g.ev){if(a==='boost')tr[b[0]]++;if(a==='crash')crash++}g.ev=[]}}
  console.log(st.n.padEnd(20),'blue/orange/pink per lap',tr.slice(1).map(v=>v/4).join(' / '),' off-road',(off/n*100).toFixed(0)+'%','drifting',(drift/n*100).toFixed(0)+'%','crash',crash/4)}));

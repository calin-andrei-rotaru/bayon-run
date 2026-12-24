// Headless check: a bot drives every route. node tools/simtest.mjs
import fs from 'fs';import {Game} from '../js/sim.js';import {STAGES,MAX,THEMES,LANDMARKS} from '../js/data.js';
const J=f=>JSON.parse(fs.readFileSync(new URL('../assets/'+f,import.meta.url)));const atlas={...J('scenery.json'),...J('landmarks.json')};let bad=0;
STAGES.flat().forEach(s=>{for(const n of[...s.near,...s.far,...s.lm.map(x=>x[0])])if(!atlas[n]){bad++;console.log('missing sprite',n)}if(!THEMES[s.th])bad++;s.lm.forEach(x=>{if(!LANDMARKS[x[0]])bad++})});
const seen=new Set(),rows=[];for(let r=0;r<16;r++){const g=new Game(atlas,{topSpeed:293,accel:1,grip:1,drift:1},{seed:r*7+1});const c={};let t=0;while(t<600&&!(g.outT>2)){const want=(r>>g.l)&1?1:-1;g.step(1/60,g.bot(want));t+=1/60;for(const[n]of g.ev){c[n]=(c[n]||0)+1;if(n==='crash'&&r<2&&process.argv[2])console.log(g.l,t.toFixed(0),g.why)}g.ev=[];if(!Number.isFinite(g.x+g.pos+g.speed)){bad++;console.log('NaN');break}}
 g.path.forEach((k,l)=>seen.add(l+'-'+k));rows.push(`${r} ${g.mode} L${g.l+1} path ${g.path} left ${g.time.toFixed(1)} splits ${g.splits.map(v=>v.toFixed(0))} score ${g.score|0} crash ${c.crash|0} boost ${c.boost|0} near ${c.near|0}`)}
console.log(rows.join('\n'));// second pass without a clock: every one of the 15 stages must be drivable to a finish line
for(let r=0;r<16;r++){const g=new Game(atlas,{topSpeed:293,accel:1,grip:1,drift:1},{seed:r+50,infinite:true});let t=0;while(t<900&&g.mode!=='done'){g.step(1/60,g.bot((r>>g.l)&1?1:-1));t+=1/60}if(g.mode!=='done'){bad++;console.log('stuck',r,g.l,g.k)}g.path.forEach((k,l)=>seen.add(l+'-'+k))}if(seen.size!==15)bad++;
console.log('stages visited',seen.size,'problems',bad);process.exit(bad?1:0);

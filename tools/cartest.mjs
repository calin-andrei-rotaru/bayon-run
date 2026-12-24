// Every car, with and without its special ability: node tools/cartest.mjs [carId]
import fs from 'fs';import {spawn} from 'child_process';import {Game} from '../js/sim.js';
const J=f=>JSON.parse(fs.readFileSync(new URL('../assets/'+f,import.meta.url))),atlas={...J('scenery.json'),...J('landmarks.json')},cars=J('cars/index.json'),id=process.argv[2];
if(!id){let bad=0;await Promise.all(cars.map(c=>new Promise(r=>spawn(process.execPath,[process.argv[1],c.id],{stdio:'inherit'}).on('close',k=>{bad+=k;r()}))));process.exit(bad?1:0)}
const car=cars.find(c=>c.id===id),run=(car,seed)=>{const g=new Game(atlas,car,{seed}),c={};let t=0,dist=0;while(t<600&&!(g.outT>2)){g.step(1/60,g.bot((seed>>g.l)&1?1:-1));t+=1/60;for(const[n]of g.ev)c[n]=(c[n]||0)+1;g.ev=[];if(!Number.isFinite(g.x+g.pos+g.speed+g.power))throw Error('NaN')}return{done:g.mode==='done',t:g.total,sc:g.score,c}};
const sum=car=>{const R=Array.from({length:16},(_,i)=>run(car,i)),k=n=>R.reduce((a,r)=>a+(r.c[n]||0),0)/16;return{done:R.filter(r=>r.done).length,t:R.filter(r=>r.done).reduce((a,r)=>a+r.t,0)/Math.max(1,R.filter(r=>r.done).length),crash:k('crash'),pow:k('power'),smash:k('smash'),near:k('near'),sc:R.reduce((a,r)=>a+r.sc,0)/16e3}};
const f=o=>`finished ${String(o.done).padStart(2)}/16  time ${o.t.toFixed(0)}s  crashes ${o.crash.toFixed(1)}  uses ${o.pow.toFixed(1)}  smashed ${o.smash.toFixed(1)}  shaves ${o.near.toFixed(0)}  score ${o.sc.toFixed(0)}k`;
const a=sum(car),b=sum({...car,ability:null});console.log(id.padEnd(7),'WITH   ',f(a),'\n'+id.padEnd(7),'WITHOUT',f(b));process.exit(a.pow>2&&a.done>=8?0:1);

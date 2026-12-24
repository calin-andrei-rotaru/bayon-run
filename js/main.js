import {load,Renderer,W,H} from './render.js';
import {Game} from './sim.js';
import {Sound} from './audio.js';
import {SONGS,STAGES,THEMES,ABILITIES,LANDMARKS} from './data.js';
const $=s=>document.querySelector(s),cv=$('#game'),snd=new Sound(),store={get(k,d){try{return JSON.parse(localStorage.getItem('bayonrun.'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('bayonrun.'+k,JSON.stringify(v))}catch{}}};
const inp={left:0,right:0,gas:0,brake:0,drift:0,axis:0,shift:0,power:0};let A,R,G,mode='title',demo,t=0,song=store.get('song',0),carI=0,pick=store.get('car','bayon'),best=store.get('best',0),manual=store.get('manual',false),touch=false,fire=[],newBest=false,want=0,menuAt=0;
const KEYS={ArrowLeft:'left',KeyA:'left',ArrowRight:'right',KeyD:'right',ArrowUp:'gas',KeyW:'gas',ArrowDown:'brake',KeyS:'brake',Space:'drift',ShiftRight:'drift'};
const ok=()=>{snd.start();
  if(mode==='title'){snd.sfx('ok');mode=A.cars.length>1?'car':'radio';t=0;menuAt=performance.now();if(mode==='radio')snd.play(song)}
  else if(mode==='car'){if(performance.now()-menuAt<200)return;snd.sfx('ok');mode='radio';t=0;menuAt=performance.now();snd.play(song)}
  else if(mode==='radio'){if(performance.now()-menuAt<250)return;snd.sfx('ok');begin()}
  else if(mode==='pause'){mode='race';snd.play(song)}
  else if(mode==='end'&&t>1.6){mode='title';t=0;snd.stop();newDemo()}};
const nav=d=>{if(mode==='radio'){song=(song+d+SONGS.length)%SONGS.length;store.set('song',song);snd.play(song);snd.sfx('move')}else if(mode==='car'){carI=(carI+d+A.cars.length)%A.cars.length;R.setCar(A.cars[carI].id);store.set('car',A.cars[carI].id);t=0;snd.sfx('move')}};
const pause=()=>{if(mode==='race'){mode='pause';snd.stop()}else if(mode==='pause'){mode='race';snd.play(song)}};
const sound=()=>{snd.start();snd.mute();$('#snd').classList.toggle('off',!snd.on);store.set('mute',!snd.on)};
function begin(){G=new Game(A.all,A.cars[carI],{manual});R.setZone(STAGES[0][0],1);R.parts=[];R.pops=[];mode='race';t=0;newBest=false;fire=[];Object.keys(inp).forEach(k=>inp[k]=0)}
function newDemo(){demo=new Game(A.all,A.cars[carI],{infinite:true});demo.mode='race';demo.speed=9000;demo.pos=12000;demo.lastSeg=66;demo.spawnAll();want=Math.random()<.5?-1:1;R.setZone(STAGES[0][0],1);R.pops=[];0}
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=KEYS[e.code];if(k){inp[k]=1;e.preventDefault()}if(e.repeat)return;
  if(e.code==='Enter'||(e.code==='Space'&&mode!=='race')){if(document.activeElement===$('#snd'))return;ok();e.preventDefault()}
  else if(k==='left')nav(-1);else if(k==='right')nav(1);else if(e.code==='KeyP'||e.code==='Escape')pause();else if(e.code==='KeyM')sound();else if(e.code==='KeyC')$('#crt').classList.toggle('off');else if(e.code==='KeyX'||e.code==='KeyF')inp.power=1;else if(e.code==='KeyH')snd.sfx('honk');
  else if(e.code==='KeyG'&&mode!=='race'){manual=!manual;store.set('manual',manual)}else if(e.code==='ShiftLeft'||e.code==='KeyE')inp.shift=1;else if(e.code==='KeyR'&&mode==='pause')begin(),snd.play(song);
  else if(e.code==='KeyQ'&&mode==='pause'){mode='title';t=0;newDemo()}});
addEventListener('keyup',e=>{const k=KEYS[e.code];if(k)inp[k]=0});
addEventListener('blur',()=>{for(const k in inp)inp[k]=0;if(mode==='race')pause()});document.addEventListener('visibilitychange',()=>{if(document.hidden&&mode==='race')pause()});
cv.addEventListener('pointerdown',e=>{cv.focus();if(e.pointerType!=='mouse'){touch=true;$('#touch').hidden=false}const x=(e.clientX-cv.getBoundingClientRect().left)/cv.clientWidth;if((mode==='radio'||mode==='car')&&(x<.3||x>.7)){snd.start();nav(x<.5?-1:1)}else if(mode!=='race')ok()});
$('#snd').onclick=e=>{sound();e.currentTarget.blur()};
$('#pw').addEventListener('click',()=>{if(mode==='race')inp.power=1});
for(const b of document.querySelectorAll('#touch button:not(#pw)')){const k=b.dataset.k,s=v=>e=>{e.preventDefault();inp[k]=v;b.classList.toggle('on',!!v);if(v&&mode!=='race'){if(k==='left')nav(-1);else if(k==='right')nav(1);else ok()}};b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);s(1)(e)};b.onpointerup=b.onpointercancel=s(0);b.oncontextmenu=e=>e.preventDefault()}
if(matchMedia('(pointer:coarse)').matches){touch=true;$('#touch').hidden=false}
let padWas={};function pad(){const p=[...(navigator.getGamepads?.()||[])].find(Boolean);if(!p)return null;const b=i=>p.buttons[i]?.value>.3,e=(k,v)=>{const r=v&&!padWas[k];padWas[k]=v;return r},ax=p.axes[0]||0;
  if(e('ok',b(0)&&mode!=='race')||e('st',b(9)))mode==='race'||mode==='pause'?pause():ok();const l=b(14)||ax<-.5,r=b(15)||ax>.5;if(e('l',l))nav(-1);if(e('r',r))nav(1);if(e('sh',b(3)))inp.shift=1;if(e('pw',b(4)))inp.power=1;return{left:b(14),right:b(15),axis:Math.abs(ax)>.15?ax:0,gas:b(7)||b(0),brake:b(6)||b(1),drift:b(5)||b(2)}}
function events(g,quiet){for(const[n,d]of g.ev){if(!quiet)snd.sfx(n,d);
    if(n==='choose'){R.setZone(d);if(!quiet)R.pop(d.n,'#fff',2,1.6,3)}
    else if(n==='checkpoint'){R.setZone(g.stage);if(!quiet)R.pop('CHECKPOINT  +'+d+' S','#ffe860',2,1.6,3)}
    else if(n==='landmark'){if(!quiet)R.pop(LANDMARKS[d][0],'#fff',1,1.6,0)}
    else if(n==='crash'||n==='bump')R.shake=n==='bump'?.35:1;
    if(quiet)continue;
    if(n==='go')R.pop('DAI-I BICE!','#40e080',3,.9,4);else if(n==='beep')R.pop(['','1','2','3'][Math.min(3,Math.ceil(g.cd))],'#ff5050',4,.8,4);
    else if(n==='tier')R.pop(['','DERAPAJ!','SUPER DERAPAJ!','MEGA '+(g.car.short||'DERAPAJ')+'!'][d],['','#7cc8ff','#ffb030','#ff50d0'][d],1,.9,1);
    else if(n==='boost')R.pop('TURBO +'+d[1],'#ffe860',1,.9,1);else if(n==='near')R.pop('+2500','#fff',1,.6,0);
    else if(n==='power'){R.pop(d.n+'!',d.c,1,1.1,2);R.shake=.4}else if(n==='smash'){R.shake=.5;if(d.kind)R.pop('+3000','#ffc030',1,.7,1);for(let i=0;i<16;i++)R.parts.push({x:R.px0+(Math.random()-.5)*70,y:R.py0-20,vx:(Math.random()-.5)*420,vy:-120-Math.random()*220,r:3+Math.random()*5,t:.7,c:['#fff','#ffc030','#b8ccf0'][i%3]})}
    else if(n==='crash')R.pop(['VAI DE MINE!','MĂI, MĂI, MĂI!','ASTA E...','AOLEU!'][Math.random()*4|0],'#ff5050',1,1.2,2);
    else if(n==='ready')R.pop('HAI, DIN NOU!','#40e080',1,.9,2);
    else if(n==='over'){R.pop('GAME OVER','#ff5050',4,4,9)}else if(n==='finish')R.pop('AI AJUNS!','#ffe860',4,4,9)}g.ev=[]}
function fireworks(dt){if(Math.random()<dt*2.4){const x=60+Math.random()*360,y=25+Math.random()*70,c=['#ffe860','#ff50d0','#7cd8ff','#40e080','#ff5050'][Math.random()*5|0];for(let i=0;i<46;i++){const a=i/46*6.283,v=26+Math.random()*52;fire.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:1.2,c})}}
  fire=fire.filter(p=>(p.t-=dt)>0);for(const p of fire){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=26*dt;p.vx*=.985;R.g.fillStyle=p.t>.95?'#fff':p.c;if(p.t>.35||Math.random()<.5)R.g.fillRect(p.x|0,p.y|0,2,2)}}
const panel=(x,y,w,h)=>{R.g.fillStyle='rgba(20,10,48,.84)';R.g.fillRect(x,y,w,h);R.g.fillStyle='#ffe860';R.g.fillRect(x,y,w,2);R.g.fillStyle='#d8202c';R.g.fillRect(x,y+h-2,w,2)};
function radio(){const g=R.g;panel(70,84,340,124);R.text('SELECT MUSIC','240',96,'#ffe860',1,1);
  // car stereo with a cassette
  g.fillStyle='#2a2450';g.fillRect(96,112,288,52);g.fillStyle='#0c1838';g.fillRect(100,116,280,28);R.text(SONGS[song],240,123,'#50ffb0',2,1,'#06281c');for(let i=0;i<28;i++){const h=2+Math.abs(Math.sin(t*7+i*.9+song)*Math.sin(t*3.1+i*.37))*14|0;g.fillStyle=h>12?'#ff5050':h>8?'#ffe860':'#40e080';g.fillRect(101+i*10,161-h,8,h)}
  R.text('<',82,130,'#fff',2);R.text('>',386,130,'#fff',2);R.text(`${song+1}/3`,240,172,'#9ab0e0',1,1);if((t*2.4|0)&1)R.text(touch?'TAP TO DRIVE':'ENTER TO DRIVE',240,188,'#fff',1,1)}
function frame(dt){if(touch)$('#touch').style.visibility=mode==='car'?'hidden':'';t+=dt;const pi=pad(),I={...inp};if(pi)for(const k in pi)I[k]=pi[k]||I[k];if(touch&&mode==='race')I.gas=inp.brake?0:1;
  if(mode==='race'||mode==='pause'||mode==='end'){
    if(mode!=='pause'){acc+=dt;while(acc>=1/60){G.step(1/60,I);I.shift=inp.shift=I.power=inp.power=0;acc-=1/60}events(G)}
    R.touch=touch;R.brk=I.brake&&mode==='race';R.world(G,mode==='pause'?0:dt);if(G.mode==='done')fireworks(dt);R.hud(G,dt,Math.max(best,0));
    if(mode==='race'&&G.outT>3.2){mode='end';t=0;const s=G.score|0;if(s>best){best=s;store.set('best',s);newBest=true}}
    if(mode==='pause'){panel(130,88,220,76);R.text('PAUSED',240,100,'#ffe860',2,1);R.text(touch?'TAP TO CONTINUE':'ENTER CONTINUE',240,126,'#fff',1,1);if(!touch)R.text('R RESTART   Q QUIT',240,142,'#9ab0e0',1,1)}
    if(mode==='end')ending();
    snd.engine(G,mode!=='pause'&&mode!=='end')
  }else{acc+=dt;while(acc>=1/60){demo.step(1/60,demo.bot(want));acc-=1/60}events(demo,true);if(demo.outT>4)newDemo();R.brk=0;R.world(demo,dt);snd.engine(null,false);
    if(mode==='title'){R.g.fillStyle='rgba(20,10,48,.18)';R.g.fillRect(0,0,W,H);R.logo(240,22+Math.sin(t*2)*2);R.text('IAȘI  1986 / 2021',240,122,'#fff',1,1);
      if((t*2|0)&1||t<.6)R.text(touch?'TAP TO START':'PRESS ENTER',240,142,'#ffe860',2,1);
      if(!touch){R.g.fillStyle='rgba(20,10,48,.72)';R.g.fillRect(0,236,W,34);R.text('ARROWS DRIVE   SPACE DRIFT   X ABILITY   P PAUSE   M SOUND',240,241,'#fff',1,1);R.text('G GEARS: '+(manual?'MANUAL, SHIFT TO CHANGE':'AUTOMATIC'),240,255,'#7cd8ff',1,1)}
      if(best)R.text('TOP '+best,240,8,'#ff90d0',1,1)}
    else if(mode==='car')garage()
    else radio()}}
function garage(){const g=R.g,c=A.cars[carI],ab=ABILITIES[c.ability],m=A.m['cars/'+c.id],im=A.img['cars/'+c.id];panel(24,14,432,242);R.text('SELECT CAR',240,22,'#fff',1,1);R.text(c.name,240,36,'#ffe860',2,1);R.text(c.year+'   '+(carI+1)+'/'+A.cars.length,240,56,'#9ab0e0',1,1);
  // turntable
  const X=146,Y=164;for(const[r,k,o]of[[84,'#5a6cb8',3],[82,'#241c58',0],[74,'#30287a',0]])for(let j=-20;j<=20;j++){const q=Math.sqrt(1-(j/20.5)**2)*r;g.fillStyle=k;g.fillRect(X-q|0,Y-12+j*r/84+o|0,q*2|0,1)}
  const f=(t*9+9|0)%16;for(const n of['sspin'+f,'spin'+f]){const p=m[n];g.drawImage(im,p[0],p[1],p[2],p[3],X-p[4]|0,Y-p[5]|0,p[2],p[3])}
  R.text('<',34,120,(t*3|0)&1?'#ffe860':'#fff',2);R.text('>',434,120,(t*3|0)&1?'#ffe860':'#fff',2);
  [['TOP SPEED',(c.topSpeed-278)/20],['PULL',(c.accel-.85)/.25],['GRIP',(c.grip-.8)/.35],['DRIFT',(c.drift-.8)/.4]].forEach(([n,v],i)=>{R.text(n,254,82+i*22,'#7cd8ff');R.bar(254,92+i*22,160,5,Math.max(.12,v),['#40e080','#a0f060','#ffe860','#ff9030'])});
  g.fillStyle='rgba(12,40,90,.9)';g.fillRect(36,190,408,38);g.fillStyle=ab.c;g.fillRect(36,190,4,38);R.text('SPECIAL: '+ab.n,50,196,ab.c);R.text(ab.d,50,211,'#fff');
  if((t*2.4|0)&1)R.text(touch?'TAP THE CAR TO CHOOSE':'ENTER TO CHOOSE',240,237,'#fff',1,1)}
function wrap(s,n){const o=[''];for(const w of s.split(' ')){if((o.at(-1)+' '+w).length>n)o.push(w);else o[o.length-1]=(o.at(-1)+' '+w).trim()}return o}
function ending(){const done=G.mode==='done';R.pops=[];panel(74,44,332,done?178:130);R.text(done?'AI AJUNS LA '+G.stage.n:'TIMPUL A EXPIRAT',240,54,'#ffe860',1,1);let y=72;
  if(done){for(const l of wrap(G.stage.end.replace('BAYON',G.car.short),44)){R.text(l,240,y,'#fff',1,1);y+=12}y+=6}else{R.text(`YOU REACHED ${G.stage.n}`,240,y,'#fff',1,1);y+=20}
  const T=G.total;for(const[a,b,c]of[['SCORE',G.score|0,'#7cd8ff'],['DRIVING TIME',(T/60|0)+"'"+(T%60).toFixed(1).padStart(4,'0'),'#ffe860'],...(done?[['TIME BONUS','+'+G.bonus,'#ffb030']]:[]),['LONGEST DRIFT',G.maxDrift.toFixed(1)+' S','#ff90d0'],['CLOSE SHAVES',G.near,'#40e080']]){R.text(a,110,y,c);R.text(b,370,y,'#fff',1,2);y+=14}
  if(newBest&&(t*4|0)&1)R.text('NEW RECORD!',240,y+2,'#ffe860',1,1);if(t>1.6&&(t*2|0)&1)R.text(touch?'TAP TO CONTINUE':'PRESS ENTER',240,y+16,'#fff',1,1)}
let acc=0,last=0;
(async()=>{const x=cv.getContext('2d',{alpha:false});const bar=p=>{x.fillStyle='#140a30';x.fillRect(0,0,480,270);x.fillStyle='#fff';x.fillRect(140,131,200,8);x.fillStyle='#d8202c';x.fillRect(142,133,196*p,4)};bar(0);
  try{A=await load(bar)}catch(e){x.fillStyle='#fff';x.font='12px monospace';x.fillText(e.message+'. Reload to try again.',90,160);throw e}
  R=new Renderer(cv,A);carI=Math.max(0,A.cars.findIndex(c=>c.id===pick));R.setCar(A.cars[carI].id);if(store.get('mute',false)){snd.on=false;$('#snd').classList.add('off')}newDemo();cv.focus();
  if(new URLSearchParams(location.search).has('debug'))window.BR={get G(){return G},get demo(){return demo},R,A,Game,frame,snd,STAGES,THEMES,set mode(m){mode=m},get mode(){return mode},begin,hold(v){held=v},inp,set best(v){best=v}};
  let held=false;Object.defineProperty(window.BR||{},'held',{set(v){held=v}});
  requestAnimationFrame(function loop(n){const dt=Math.min(.05,(n-last)/1000||0);last=n;if(!held)frame(dt);requestAnimationFrame(loop)})})();

// All sound is synthesised live: three original tunes, engine, tyres and effects.
const N=m=>440*2**((m-69)/12);
const ch=(r,t)=>({M:[0,4,7,11],m:[0,3,7,10],7:[0,4,7,10],t:[0,4,7,12],n:[0,3,7,12]}[t]).map(i=>r+i);
// melody: one entry per eighth note, 0 = rest, -1 = hold
const SONG=[
 {bpm:126,lead:'square',swing:0,bass:'latin',ch:[[55,'M'],[52,'m'],[60,'M'],[50,'7'],[55,'M'],[59,'m'],[60,'M'],[50,'7'],[52,'m'],[57,'m'],[50,'7'],[55,'M'],[60,'M'],[59,'m'],[57,'m'],[50,'7']],
  mel:[74,-1,79,78,-1,74,71,-1, 76,-1,74,71,-1,67,-1,0, 72,-1,76,79,-1,76,83,-1, 81,-1,-1,78,74,-1,0,0, 74,-1,79,78,-1,79,83,-1, 86,-1,83,81,-1,78,-1,0, 84,-1,83,79,-1,76,79,-1, 78,-1,81,-1,74,-1,0,0,
   83,-1,79,76,-1,79,83,-1, 84,-1,81,76,-1,72,-1,0, 81,-1,78,74,-1,78,81,-1, 83,-1,-1,79,-1,74,0,0, 88,-1,84,79,-1,84,88,-1, 86,-1,83,78,-1,74,-1,0, 84,-1,83,81,-1,79,76,-1, 78,79,81,-1,86,-1,-1,0]},
 {bpm:108,lead:'sawtooth',bass:'pulse',ch:[[57,'n'],[53,'M'],[60,'t'],[55,'t'],[57,'n'],[53,'M'],[50,'m'],[52,'7'],[53,'M'],[55,'t'],[57,'n'],[57,'n'],[53,'M'],[55,'t'],[52,'7'],[52,'7']],
  mel:[69,-1,-1,72,76,-1,74,72, 72,-1,69,-1,-1,-1,0,0, 67,-1,-1,72,76,-1,79,76, 74,-1,-1,-1,71,-1,0,0, 69,-1,-1,72,76,-1,81,79, 76,-1,72,-1,-1,-1,0,0, 77,-1,76,74,-1,72,69,-1, 71,-1,-1,-1,68,-1,0,0,
   81,-1,-1,-1,79,77,76,-1, 79,-1,-1,-1,74,-1,71,-1, 76,-1,-1,72,69,-1,-1,-1, 0,0,69,71,72,74,76,-1, 81,-1,-1,-1,84,81,77,-1, 83,-1,-1,79,74,-1,-1,-1, 80,-1,-1,-1,83,-1,80,-1, 76,-1,-1,-1,-1,-1,0,0]},
 {bpm:148,lead:'square',bass:'hora',ch:[[50,'n'],[50,'n'],[55,'m'],[57,'7'],[50,'n'],[58,'t'],[55,'m'],[57,'7'],[53,'t'],[60,'t'],[50,'n'],[57,'7'],[58,'t'],[55,'m'],[57,'7'],[50,'n']],
  mel:[74,77,81,-1,80,81,77,74, 76,77,76,74,73,-1,69,-1, 70,74,79,-1,77,79,74,70, 73,76,79,77,76,-1,73,-1, 74,77,81,-1,80,81,86,-1, 82,81,79,77,74,-1,70,-1, 79,77,76,74,70,74,77,79, 81,-1,76,-1,73,-1,69,-1,
   81,-1,77,72,77,81,84,-1, 79,-1,76,72,76,79,82,-1, 77,81,80,81,86,-1,81,-1, 82,81,79,76,73,-1,69,-1, 86,84,82,-1,77,82,86,-1, 82,81,79,-1,74,79,82,-1, 81,82,81,79,77,76,74,73, 74,-1,81,-1,74,-1,0,0]}];
export class Sound{
  constructor(){this.on=true;this.vol=.8}
  start(){if(this.c){this.c.resume();return}const C=window.AudioContext||window.webkitAudioContext;if(!C)return;const c=this.c=new C();
    this.m=c.createGain();this.m.gain.value=this.on?this.vol:0;const k=c.createDynamicsCompressor();this.m.connect(k);k.connect(c.destination);
    this.mus=c.createGain();this.mus.gain.value=.5;this.mus.connect(this.m);this.fx=c.createGain();this.fx.gain.value=.6;this.fx.connect(this.m);
    const d=c.createDelay(.5);d.delayTime.value=.24;const f=c.createGain();f.gain.value=.28;this.echo=c.createGain();this.echo.gain.value=.3;this.echo.connect(d);d.connect(f);f.connect(d);d.connect(this.mus);
    const b=this.nb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),a=b.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1;
    this.eng=['sawtooth','square'].map((t,i)=>{const o=c.createOscillator();o.type=t;o.detune.value=i*9;o.start();return o});this.ef=c.createBiquadFilter();this.ef.type='lowpass';this.eg=c.createGain();this.eg.gain.value=0;this.eng.forEach(o=>o.connect(this.ef));this.ef.connect(this.eg);this.eg.connect(this.fx);
    const loop=(type,fr,q)=>{const s=c.createBufferSource();s.buffer=b;s.loop=true;s.start();const f=c.createBiquadFilter();f.type=type;f.frequency.value=fr;f.Q.value=q;const g=c.createGain();g.gain.value=0;s.connect(f);f.connect(g);g.connect(this.fx);return{f,g}};
    this.skid=loop('bandpass',1500,5);this.snow=loop('lowpass',650,1);this.wind=loop('bandpass',420,.7)}
  mute(){this.on=!this.on;if(this.m)this.m.gain.value=this.on?this.vol:0}
  tone(f,t,d,type='square',g=.2,out=this.fx,to){const c=this.c;if(!c)return;const o=c.createOscillator(),v=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(to)o.frequency.exponentialRampToValueAtTime(to,t+d);v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g,t+.006);v.gain.setValueAtTime(g*.8,t+d*.6);v.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(v);v.connect(out);o.start(t);o.stop(t+d+.02);return[o,v]}
  noise(t,d,f,g,type='highpass',out=this.mus){const c=this.c;if(!c)return;const s=c.createBufferSource();s.buffer=this.nb;const q=c.createBiquadFilter();q.type=type;q.frequency.value=f;const v=c.createGain();v.gain.setValueAtTime(g,t);v.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(q);q.connect(v);v.connect(out);s.start(t,Math.random());s.stop(t+d+.02)}
  play(i){this.stop();if(!this.c)return;this.song=SONG[i];this.i=0;this.next=this.c.currentTime+.08;this.tm=setInterval(()=>this.tick(),40);this.tick()}
  stop(){clearInterval(this.tm);this.tm=0}
  tick(){const c=this.c,S=this.song,d=60/S.bpm/4;if(this.next<c.currentTime-.3)this.next=c.currentTime+.05;while(this.next<c.currentTime+.16){this.n16(this.i,this.next,d,S);this.i=(this.i+1)%256;this.next+=d}}
  n16(i,t,d,S){const M=this.mus,bar=i>>4,s=i&15,[r,q]=S.ch[bar],c=ch(r,q),lo=r-12-(r>56?12:0);
    // drums
    if(S.bass==='latin'?(s===0||s===6||s===8||s===14):S.bass==='hora'?s%4===0:(s%4===0))this.tone(150,t,.13,'sine',.75,M,42);
    if(s===4||s===12){this.noise(t,.16,1400,.38);this.tone(210,t,.09,'triangle',.3,M,110)}
    if(s%2===0||S.bass==='latin')this.noise(t,s%4===2?.09:.03,7500,s%4===2?.16:.09);
    if(S.bass==='latin'&&[0,3,6,10,12].includes(s))this.tone(1960,t,.035,'triangle',.13,M);
    if(bar%8===7&&s>=10)this.tone(260-(s-10)*24,t,.12,'sine',.5,M,70);
    // bass
    const B={latin:{0:0,3:0,6:7,8:12,11:7,14:10},pulse:{0:0,2:0,4:12,6:0,8:0,10:12,12:0,14:7},hora:{0:0,2:7,4:0,6:7,8:0,10:7,12:0,14:7}}[S.bass][s];
    if(B!==undefined){const o=this.tone(N(lo+(B===10?c[3]-r:B===7?7:B)),t,d*1.7,'sawtooth',.0001,M);if(o){const f=this.c.createBiquadFilter();f.type='lowpass';f.Q.value=6;f.frequency.setValueAtTime(1500,t);f.frequency.exponentialRampToValueAtTime(260,t+.14);const g=this.c.createGain();g.gain.setValueAtTime(.42,t);g.gain.exponentialRampToValueAtTime(.001,t+d*1.8);o[0].disconnect();o[0].connect(f);f.connect(g);g.connect(M)}}
    // chord stabs / arpeggio
    if(S.bass==='pulse')this.tone(N(c[[0,1,2,3,2,1,2,3][s%8]]+12),t,d*.9,'triangle',.13,M);
    else if((S.bass==='latin'?[2,5,8,13]:[2,6,10,14]).includes(s))for(const n of c)this.tone(N(n+(n<58?12:0)),t,d*1.3,'triangle',.095,M);
    // lead with held notes, vibrato and echo
    if(s%2===0){const k=bar*8+s/2,n=S.mel[k];if(n>0){let len=1;while(S.mel[k+len]===-1&&len<8)len++;const o=this.tone(N(n),t,d*2*len*.95,S.lead,S.lead==='square'?.085:.075,M);if(o){o[1].connect(this.echo);if(len>1){const v=this.c.createOscillator(),a=this.c.createGain();v.frequency.value=5.6;a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(9,t+.25);v.connect(a);a.connect(o[0].detune);v.start(t);v.stop(t+d*2*len)}}
      this.tone(N(n)*1.004,t,d*2*len*.9,'triangle',.07,M)}}}
  engine(g,on){if(!this.c)return;const t=this.c.currentTime,S=(p,v,k=.04)=>p.setTargetAtTime(v,t,k),r=on?g.rev||0:0;this.eng.forEach((o,i)=>S(o.frequency,(48+r*128)*(i?.5:1)));S(this.ef.frequency,260+r*1500);S(this.eg.gain,on?.10+.06*r:0);
    const sp=on?g.speed/14000:0;S(this.skid.g.gain,on&&!g.off&&(g.slide||g.crash)&&sp>.25?.16+.12*g.phi/50:0,.03);S(this.skid.f.frequency,1250+sp*500+Math.sin(t*31)*60);S(this.snow.g.gain,on&&(g.off||g.drift)?.5*sp:0);S(this.wind.g.gain,sp*sp*.22)}
  sfx(n,d){const c=this.c;if(!c)return;const t=c.currentTime,F=this.fx,q=(a,s,g=.16,ty='square')=>a.forEach((m,i)=>m&&this.tone(N(m),t+i*s,s*1.6,ty,g));
    ({beep:()=>this.tone(520,t,.25,'square',.22),go:()=>this.tone(1040,t,.7,'square',.25),tick:()=>this.tone(880,t,.08,'square',.16),shift:()=>this.noise(t,.05,900,.3,'bandpass',F),drift:()=>this.noise(t,.25,1800,.25,'bandpass',F),
     tier:()=>q([72+d*5,79+d*5],.06),boost:()=>{this.tone(180,t,.6,'sawtooth',.22,F,1200);this.noise(t,.7,900,.35,'bandpass',F);q([72,76,79,84].slice(0,1+(d?.[0]||1)),.07)},near:()=>q([88,93],.05,.12),
     power:()=>{this.tone(110,t,.9,'sawtooth',.25,F,1500);q([60,67,72,79,84,91],.06,.2)},powerready:()=>q([84,91],.07,.12,'triangle'),powerend:()=>q([79,72,67],.07,.12,'triangle'),smash:()=>{this.noise(t,.35,420,.8,'lowpass',F);this.tone(160,t,.3,'square',.3,F,50)},
     bump:()=>{this.tone(120,t,.2,'sine',.7,F,45);this.noise(t,.15,500,.4,'lowpass',F)},crash:()=>{for(let i=0;i<4;i++)this.noise(t+i*.24,.4,700+i*200,.7-i*.14,'lowpass',F);this.tone(300,t,.5,'sawtooth',.25,F,50)},
     checkpoint:()=>q([79,84,88,91,88,91],.09,.2),landmark:()=>q([84,88],.09,.09,'triangle'),choose:()=>q([76,81],.08,.14),finish:()=>q([72,76,79,84,0,79,84,88],.13,.22),over:()=>q([67,64,60,55,0,48],.22,.2,'triangle'),move:()=>q([79],.05,.14),ok:()=>q([79,84,91],.06,.16),honk:()=>{this.tone(330,t,.35,'square',.14);this.tone(415,t,.35,'square',.14)}}[n]||(()=>{}))()}
}

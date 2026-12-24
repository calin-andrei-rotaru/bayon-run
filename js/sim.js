import {SEG,ROAD,MAX,PLAYER_Z,STAGES,TRAFFIC,LANDMARKS,ABILITIES,sizeOf} from './data.js';
import {Track,roadOff,rng,FORK_K} from './track.js';
const clamp=(v,a,b)=>v<a?a:v>b?b:v;
export const TIERS=[.65,1.25,2.1], HW=.225;
export class Game{
  constructor(atlas,car,opt={}){this.atlas=atlas;this.car=car;this.t=new Track(atlas);this.opt=opt;this.rand=rng(opt.seed??(Date.now()|0));this.l=0;this.k=0;this.path=[0];this.ev=[];
    this.t.stage(0,0);Object.assign(this,{pos:0,x:0,vx:0,speed:0,steer:0,time:72,score:0,total:0,stageT:0,gear:0,mode:'count',cd:3.6,drift:0,dir:1,phi:0,charge:0,tier:0,boost:0,boostMax:1,air:0,view:0,combo:0,off:false,onIce:false,crash:null,cars:[],lastSeg:0,best:0,maxDrift:0,near:0,splits:[],power:1,act:0,smashed:0});this.ab=ABILITIES[car.ability];
    this.spawnAll()}
  emit(n,d){this.ev.push([n,d])}
  get stage(){return STAGES[this.l][this.k]}
  seg(z){return this.t.s[clamp(z/SEG|0,0,this.t.s.length-1)]}
  spawnAll(){this.cars=[];const n=this.density();for(let i=0;i<n;i++)this.cars.push(this.mk(9000+i*52000/n))}
  density(){return Math.round(this.stage.cars*.55)}
  mk(ahead){const kinds=Object.keys(TRAFFIC),r=this.rand,w=[3,3,2,2,3,2,1.4,1.5,1.2];let q=r()*w.reduce((a,b)=>a+b),i=0;while((q-=w[i])>0)i++;const kind=kinds[i],[hw,sp]=TRAFFIC[kind];const lane=kind==='tram'||kind==='sleigh'?2:r()*3|0;
    return{kind,hw,sp:sp*(.9+.25*r()),x:(lane-1)*.62,tx:(lane-1)*.62,z:this.pos+ahead,side:r()<.5?-1:1,passed:false,hit:0}}
  is(k){return this.act>0&&this.car.ability===k}
  get hw(){return this.is('mini')?HW*.42:HW}
  ability(dt,inp){const A=this.ab;if(!A)return;
    if(this.act>0){this.act-=dt;this.power=Math.max(0,this.act/A.secs);if(this.act<=0){this.act=0;this.power=0;this.emit('powerend')}return}
    const was=this.power;this.power=Math.min(1,was+dt/A.fill);if(was<1&&this.power>=1)this.emit('powerready');
    if(inp.power&&this.power>=1&&!this.crash){this.act=A.secs;this.emit('power',A);if(this.is('turbo'))this.boost=this.boostMax=A.secs}}
  charge_(v){if(this.ab&&!this.act){const was=this.power;this.power=Math.min(1,was+v);if(was<1&&this.power>=1)this.emit('powerready')}}
  smash(c,dx){this.smashed++;this.score+=c.kind?3000:500;this.emit('smash',c);if(c.kind){c.hit=9;c.fly={t:0,s:Math.sign(-dx||1)}}}
  carX(c){return c.x+roadOff(this.seg(c.z),c.side)}
  step(dt,inp){
    this.steerIn=(inp.right?1:0)-(inp.left?1:0)+(inp.axis||0);this.steerIn=clamp(this.steerIn,-1,1);
    if(this.mode==='count'){const a=Math.ceil(this.cd);this.cd-=dt;if(Math.ceil(this.cd)!==a&&a<=4)this.emit(this.cd<=0?'go':'beep');if(this.cd<=0)this.mode='race';this.rev=inp.gas?.6+.2*Math.sin(this.cd*30):.1;this.traffic(dt);return}
    if(this.mode==='over'||this.mode==='done')return this.outro(dt);
    this.total+=dt;this.stageT+=dt;const was=this.time;if(!this.opt.infinite)this.time-=dt;if(this.time<10&&Math.ceil(was)!==Math.ceil(this.time)&&this.time>0)this.emit('tick');
    if(this.time<=0){this.time=0;if(this.speed<600||this.crash){this.mode='over';this.emit('over');return}inp={...inp,gas:false,drift:false}}
    this.ability(dt,inp);if(this.crash)this.doCrash(dt);else this.drive(dt,inp);
    this.advance(dt);this.traffic(dt);if(!this.crash)this.collide();
  }
  drive(dt,inp){
    const sp=this.speed/MAX,g=this.seg(this.pos+PLAYER_Z),C=this.car,st=this.steerIn,cur=g.curve;
    this.steer+=(st-this.steer)*Math.min(1,dt*9);
    // which road surface is under us
    let u=this.x;if(g.f>=0&&!g.ch){const s=this.x<0?-1:1;u=this.x-s*g.f;if(g.f<=1)u=Math.abs(this.x)<1+g.f?clamp(u,-.9,.9):u}
    this.off=Math.abs(u)>1.08;this.onIce=!this.off&&!!g.ice&&Math.abs(u-g.ice[0])<g.ice[1];const Q=this.is('quattro');if(Q)this.onIce=false;
    // gears: LOW pulls hard to ~55%, HIGH takes over
    if(this.opt.manual){if(inp.shift){this.gear^=1;this.emit('shift')}}else{const w=this.gear;if(!w&&sp>.5)this.gear=1;if(w&&sp<.36)this.gear=0;if(w!==this.gear)this.emit('shift')}
    const top=(this.gear?1:.58)*(C.topSpeed/293);let acc=this.gear?(sp<.4?.10:.23*(1-sp*.72)):.40*(1-sp*.5);acc*=C.accel*(this.is('quattro')?1.6:1);
    if(this.boost>0){this.boost-=dt;acc=.85}const cap=this.boost>0?top*1.13:this.is('quattro')?top*1.08:top;
    if(inp.gas&&sp<cap)this.speed+=acc*MAX*dt;else if(!inp.gas)this.speed-=.14*MAX*dt;
    if(sp>cap)this.speed-=.22*MAX*dt;
    if(inp.brake)this.speed-=.62*MAX*dt;
    if(this.off&&sp>.42&&!Q&&!this.is('tank'))this.speed-=(this.boost>0?.25:.62)*MAX*dt;
    this.speed=clamp(this.speed,0,MAX*1.15);
    // --- drift
    if(!this.drift&&this.phi<14&&st&&sp>.42&&(inp.drift||(inp.brake&&inp.gas&&Math.abs(st)>.5))){this.drift=Math.sign(st);this.charge=0;this.tier=0;this.emit('drift')}
    if(this.drift){const into=st*this.drift,want=clamp(31+20*into,8,52)*(this.onIce?1.18:1);this.phi+=(want-this.phi)*Math.min(1,dt*4.2);
      const bend=cur*this.drift>.5?1:.3;this.charge+=dt*(this.phi/34)*bend*(C.drift||1)*(this.is('drift')?2.2:1);this.score+=this.phi*sp*bend*dt*(this.is('drift')?84:42);if(!this.is('drift'))this.speed-=this.phi/52*.075*MAX*dt;
      const t=TIERS.filter(v=>this.charge>=v).length;if(t>this.tier){this.tier=t;this.emit('tier',t)}
      if(!(inp.drift||(inp.brake&&inp.gas))||sp<.3||this.off&&Math.abs(u)>1.5)this.endDrift();
    }else this.phi*=Math.exp(-dt*7);
    this.dir=this.drift||this.dir||1;
    // --- lateral: tyres versus centrifugal force, which grows with speed squared
    const grip=Q?12:(this.onIce?1.5:this.off?4.5:this.drift?4.2:9)*(C.grip||1);
    const want=st*Math.min(1,sp*2.6)*(this.drift?.55:1.75)*(this.off?.75:1)+(this.drift?this.drift*this.phi/52*2.05*sp:0);
    this.vx+=(want-this.vx)*Math.min(1,grip*dt);
    this.x+=(this.vx-cur*(Q?.12:.47)*sp*sp)*dt;
    this.slide=Math.abs(cur*sp*sp)>2.7||this.drift||(inp.brake&&sp>.35);
    const lim=g.f>=0&&!g.ch?g.f+2.2:3.2;this.x=clamp(this.x,-lim,lim);
    this.rev=this.gear?.25+.7*sp:.15+1.45*sp;this.score+=this.speed*dt*.05;
  }
  endDrift(){const T=this.tier;if(T){this.boost=this.boostMax=[0,.7,1.25,2][T];const p=[0,1000,3000,8000][T];this.score+=p;this.charge_(T*.08);this.combo++;this.emit('boost',[T,p]);this.maxDrift=Math.max(this.maxDrift,this.charge)}this.drift=0;this.tier=0;this.charge=0}
  advance(dt){
    this.pos+=this.speed*dt;this.view*=Math.exp(-dt*3);const n=(this.pos+PLAYER_Z)/SEG|0;
    for(let i=this.lastSeg+1;i<=n;i++){const g=this.t.s[i];if(!g)break;
      if(g.info&&LANDMARKS[g.info])this.emit('landmark',g.info);
      if(g.commit&&!g.ch)this.commit(g);
      if(g.finish&&this.mode==='race'){this.mode='done';this.splits.push(this.stageT);this.bonus=Math.round(this.time*10)*1000;this.score+=this.bonus+this.near*0;this.emit('finish');}
      if(i===this.nextFrom+24){this.nextFrom=-1;this.checkpoint()}
      if((this.slide||this.off)&&this.speed>1500&&!this.crash){const a=this.dir*Math.min(.16,this.phi/300);(g.sk||(g.sk=[])).push(this.x-.17-a,this.x+.17+a)}
    }
    this.lastSeg=Math.max(this.lastSeg,n);
  }
  commit(g){const side=this.x<0?-1:1;this.choice=side;const nk=this.k+(side>0?1:0);this.t.commit(side,STAGES[this.l+1][nk]);this.x-=side*g.f;this.view=side*2*FORK_K*40*ROAD;const k=this.k+(side>0?1:0);this.path.push(k);this.nextK=k;this.nextFrom=this.t.s.length;this.t.stage(this.l+1,k);this.emit('choose',STAGES[this.l+1][k]);this.forkSign=null}
  checkpoint(){this.splits.push(this.stageT);this.stageT=0;this.l++;this.k=this.nextK;if(this.mode==='over'){this.mode='race';this.outT=0}const add=[0,52,54,55,56][this.l];this.time+=add;this.score+=20000;this.emit('checkpoint',add);while(this.cars.length<this.density())this.cars.push(this.mk(50000+this.rand()*9000));this.cars.length=Math.min(this.cars.length,this.density())}
  traffic(dt){for(let i=0;i<this.cars.length;i++){const c=this.cars[i];if(c.fly){c.fly.t+=dt;c.z+=this.speed*1.25*dt;c.x+=c.fly.s*1.5*dt;if(c.fly.t>1.3)Object.assign(c,this.mk(48000+this.rand()*9000),{fly:null});continue}
      if(this.is('vip')&&c.z>this.pos&&c.z<this.pos+34000){if(!c.vip)c.vip=(c.x||c.side)<0?-1:1;c.tx=c.vip*1.42;c.x+=(c.tx-c.x)*dt*1.6}else if(c.vip){c.tx=c.vip*.62;c.vip=0}
      c.z+=c.sp*(this.mode==='count'?0:1)*dt;c.x+=(c.tx-c.x)*dt*.9;c.hit=Math.max(0,c.hit-dt);
      if(!c.vip&&this.rand()<dt*.12&&c.kind!=='tram'&&c.kind!=='sleigh')c.tx=((this.rand()*3|0)-1)*.62;
      for(const o of this.cars)if(o!==c&&o.z>c.z&&o.z-c.z<1500&&Math.abs(o.x-c.x)<.5)c.z-=Math.max(0,c.sp-o.sp)*dt;
      if(c.z<this.pos-1500||c.z>this.pos+75000)Object.assign(c,this.mk(48000+this.rand()*9000));
      if(this.mode==='race'&&!c.passed&&c.z<this.pos+PLAYER_Z-300){c.passed=true;const d=Math.abs(this.carX(c)-this.x);if(d<this.hw+c.hw+.17&&this.speed>MAX*.6&&!this.crash&&!c.hit){this.near++;this.score+=2500;this.charge_(.08);this.emit('near')}}
    }}
  collide(){const pz=this.pos+PLAYER_Z;
    for(const c of this.cars){const dz=c.z-pz;if(dz>-250&&dz<520&&c.hit<=0){const dx=this.x-this.carX(c);if(Math.abs(dx)<this.hw+c.hw-.05){if(this.is('tank')){this.smash(c,dx);continue}c.hit=1.2;const rel=(this.speed-c.sp)/MAX;c.sp*=1.12;
        if(rel>.36){this.why='car '+c.kind;this.startCrash('spin',dx)}else{this.speed=c.sp*.75;this.x+=Math.sign(dx||1)*.07;this.vx=Math.sign(dx||1)*1.2;this.drift=0;this.emit('bump')}return}}}
    if(Math.abs(this.x)<.95&&this.seg(pz).f<0)return;
    const n=pz/SEG|0;for(let i=n;i<=n+1;i++){const g=this.t.s[i];if(!g||!g.sp)continue;for(const p of[...g.sp]){const m=this.atlas[p.n],[s,c]=sizeOf(p.n);if(!m||!c)continue;const hw=m[2]*s*4.5/2/ROAD*c;if(Math.abs(p.x-this.x)<hw+this.hw*.8){if(this.is('tank')&&!LANDMARKS[p.n]){g.sp.splice(g.sp.indexOf(p),1);this.smash(p,this.x-p.x);continue}this.why=p.n+' x'+this.x.toFixed(2)+' c'+g.curve.toFixed(1);if(this.speed>MAX*.38)this.startCrash('roll',this.x-p.x);else{this.speed*=.2;this.x+=Math.sign(this.x-p.x||1)*.12;this.pos-=60;this.emit('bump')}return}}}
  }
  startCrash(type,dx){this.crash={type,t:0,dir:Math.sign(dx||1),v:this.speed,dur:type==='spin'?1.25:2.5};this.drift=0;this.phi=0;this.charge=0;this.boost=0;this.tier=0;this.emit('crash',type)}
  doCrash(dt){const c=this.crash;c.t+=dt;if(c.type==='spin'){this.speed=Math.max(MAX*.22,c.v*(1-c.t/c.dur*.72));this.x=clamp(this.x+c.dir*.45*dt,-1.5,1.5);if(c.t>c.dur)this.crash=null}
    else{const u=Math.min(1,c.t/1.6);this.speed=c.v*.75*(1-u)**1.4;const s=this.seg(this.pos+PLAYER_Z),tgt=s.f>=0&&!s.ch?Math.sign(this.x)*Math.max(.0,s.f):0;this.air=Math.abs(Math.sin(u*Math.PI*2.5))*(1-u)*70;this.x+=(tgt-this.x)*Math.min(1,dt*2.2);if(c.t>c.dur){this.crash=null;this.air=0;this.x=tgt;this.vx=0;this.speed=0;this.gear=0;this.emit('ready')}}}
  outro(dt){this.outT=(this.outT||0)+dt;this.phi*=Math.exp(-dt*3);this.speed=Math.max(0,this.speed-(this.mode==='done'?.2:.35)*MAX*dt);this.x+=(0-this.x)*Math.min(1,dt);this.rev=.1+this.speed/MAX*.6;this.drift=0;this.crash=null;this.air=0;this.act=0;if(this.mode==='done'&&this.speed<3000&&!this.parked){this.parked=1;this.phi=50;this.dir=1;this.emit('park')}this.advance(dt);this.traffic(dt)}
  // A competent driver: used by the attract mode and by the automated tests
  bot(want=0){const g=this.seg(this.pos+PLAYER_Z),a=this.seg(this.pos+PLAYER_Z+2600),sp=this.speed/MAX;let tgt=0;if(g.f>=0&&!g.ch)tgt=(want||1)*Math.max(.5,g.f);
    let best=1e9,pick=tgt;for(const o of[0,-.7,.7,-.35,.35]){const x=tgt+o;let cost=Math.abs(o)*.6+Math.abs(x-this.x)*.35;for(const c of this.cars){const dz=c.z-this.pos-PLAYER_Z;if(dz>-300&&dz<15000){const d=Math.abs(this.carX(c)-x);if(d<HW+c.hw+.06)cost+=4*(1-dz/16000)}}if(cost<best){best=cost;pick=x}}
    const cv=(g.curve+a.curve)/2,e=pick-this.x+cv*.075*sp,hard=Math.abs(cv)*sp*sp>3;const d=hard&&e*cv>-.15;return{power:this.power>=1&&sp>.5,left:e<-.05,right:e>.05,gas:!(hard&&Math.abs(this.x-tgt)>.75),drift:d&&(this.drift||e*cv>0)&&!(this.x*cv>.35),brake:Math.abs(this.x-tgt)>1.2&&sp>.6}}
}

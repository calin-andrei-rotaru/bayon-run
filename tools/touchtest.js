// Plays the menus and a race with simulated fingers. In the browser, on ?debug=1: (await import('/tools/touchtest.js')).default()
export default async function(){
  const out=[],ok=(n,v)=>out.push((v?'ok   ':'FAIL ')+n),wait=ms=>new Promise(r=>setTimeout(r,ms)),$=s=>document.querySelector(s);
  const at=el=>{const r=el.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]};
  const ev=(t,id,x,y,el)=>{el=el||document.elementFromPoint(x,y);el.dispatchEvent(new PointerEvent(t,{pointerId:id,pointerType:'touch',clientX:x,clientY:y,bubbles:true,cancelable:true,isPrimary:id===11}));return el};
  const tap=(x,y,x2=x,y2=y)=>{const el=ev('pointerdown',11,x,y);ev('pointerup',11,x2,y2,el)};
  const game=(x,y)=>{const r=$('#game').getBoundingClientRect();return[r.left+x/480*r.width,r.top+y/270*r.height]};
  const step=n=>{for(let i=0;i<n;i++)BR.frame(1/60)};
  BR.hold(true);BR.mode='title';step(2);
  tap(4,innerHeight-4);step(1);ok('tap beside the picture starts',BR.mode==='car');ok('driving buttons hidden in menus',$('#touch').classList.contains('off'));
  await wait(260);const car=()=>localStorage.getItem('bayonrun.car');let c=car();const[mx,my]=game(240,130);
  tap(mx+30,my,mx-60,my);ok('swipe changes car',car()!==c);c=car();tap(...game(440,125));ok('arrow changes car',car()!==c);
  tap(mx,my);step(1);ok('tap chooses car',BR.mode==='radio');await wait(300);tap(mx,my);step(1);ok('tap starts race',BR.mode==='race');
  const G=BR.G;for(let i=0;i<260;i++)step(1);ok('car accelerates by itself',G.speed>1500);
  const L=at($('[data-k=left]')),Rr=at($('[data-k=right]')),s=ev('pointerdown',21,...L);ok('left',BR.inp.left===1&&!BR.inp.right);
  ev('pointermove',21,...Rr,s);ok('slide to right without lifting',BR.inp.right===1&&!BR.inp.left);
  G.power=1;const p=ev('pointerdown',22,...at($('#pw')));step(2);ok('POWER while steering',G.act>0&&BR.inp.right===1);ev('pointerup',22,...at($('#pw')),p);
  G.act=0;G.crash=null;G.x=0;G.speed=Math.max(G.speed,9500);G.cars=[];const d=ev('pointerdown',23,...at($('.d')));step(6);ok('DRIFT while steering',!!G.drift);ev('pointerup',23,...at($('.d')),d);
  ev('pointerup',21,...Rr,s);ok('lifting stops steering',!BR.inp.right&&!BR.inp.left);
  const v=G.speed,b=ev('pointerdown',24,...at($('.b')));step(20);ok('BRAKE slows',G.speed<v);ev('pointerup',24,...at($('.b')),b);
  const boxes=['[data-k=left]','[data-k=right]','#pw','.b','.d','#pz'].map(q=>[q,$(q).getBoundingClientRect()]);
  ok('buttons on screen, 44px or more',boxes.every(([,r])=>r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&r.width>=44&&r.height>=44));
  ok('buttons do not overlap',boxes.every(([,a],i)=>boxes.every(([,z],j)=>i>=j||a.right<=z.left||z.right<=a.left||a.bottom<=z.top||z.bottom<=a.top)));
  ev('pointerdown',25,...at($('#pz')));step(1);ok('pause button',BR.mode==='pause');tap(...game(240,86));step(1);ok('continue',BR.mode==='race');
  ev('pointerdown',26,...at($('#pz')));step(1);tap(...game(240,142));step(1);ok('restart',BR.mode==='race'&&BR.G!==G);
  ev('pointerdown',27,...at($('#pz')));step(1);tap(...game(240,198));step(1);ok('quit',BR.mode==='title');
  let t0=performance.now();for(let i=0;i<60;i++)BR.frame(1/60);out.push('ms per frame '+((performance.now()-t0)/60).toFixed(1));
  return[innerWidth+'x'+innerHeight,...out]}

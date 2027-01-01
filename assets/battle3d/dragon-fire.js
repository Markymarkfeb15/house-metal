// House Metal: Ava's dragon breathes green fire (v0.155.0).
// Her second weapon. The battle treats it as any other shot (kind 'fire' in w.shots); this file only draws it: a jet that leaves the dragon's
// mouth, widens on its way and licks up round whoever it finds. Everything comes from the shot itself and the clock, so a paused battle shows a
// still jet and a saved one the same jet again. Nothing here is saved, and nothing here changes the battle.
(()=>{'use strict';
 // Where the jaws are on the picture where she breathes (tools/battle-art/creature.js), at the size the field draws her: metres ahead, to her left, and up.
 const MOUTH={ahead:2.75,left:.75,up:2.1},EMIT=5.8,LINGER=15,PUFFS=70,LICKS=6;
 const noise=n=>{const v=Math.sin(n*127.1+311.7)*43758.5453;return v-Math.floor(v)};
 let art=null;
 // A standing flame with a round belly and a tip that curls over, soft at the edge because it is filled again and again, each time a little smaller.
 // A tongue of flame lying along x with its thick end at the left, laid down as one soft dab after another; and a round glow.
 function paint(){const tongue=(rgb,a,thick)=>{const c=document.createElement('canvas');c.width=128;c.height=64;const g=c.getContext('2d');for(let i=0;i<30;i++){const k=i/29,x=26+84*k,r=Math.max(1.5,thick*(1-k)**.8+1.5),y=32+Math.sin(k*4.2)*5*k,q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba('+rgb+','+a+')');q.addColorStop(.5,'rgba('+rgb+','+a*.5+')');q.addColorStop(1,'rgba('+rgb+',0)');g.fillStyle=q;g.fillRect(x-r,y-r,r*2,r*2)}return c};
  const stand=(rgb,a)=>{const c=document.createElement('canvas');c.width=64;c.height=96;const g=c.getContext('2d');g.fillStyle='rgba('+rgb+','+a+')';for(let i=0;i<9;i++){const k=1-i*.06;g.setTransform(k,0,0,k,32*(1-k),92*(1-k));g.beginPath();g.moveTo(32,92);g.bezierCurveTo(10,92,5,72,13,56);g.bezierCurveTo(19,44,31,37,27,5);g.bezierCurveTo(44,18,45,36,49,48);g.bezierCurveTo(60,68,54,92,32,92);g.fill()}return c};
  const glow=document.createElement('canvas');glow.width=glow.height=64;const g=glow.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(120,255,110,.42)');q.addColorStop(.5,'rgba(70,220,90,.17)');q.addColorStop(1,'rgba(60,200,80,0)');g.fillStyle=q;g.fillRect(0,0,64,64);
  return art={smoke:tongue('34,46,28',.10,26),dark:tongue('10,92,36',.26,27),body:tongue('48,190,58',.30,23),light:tongue('150,240,96',.30,17),core:tongue('248,255,214',.42,11),stand:[null,stand('14,104,40',.13),stand('46,186,56',.2),stand('150,240,96',.2),stand('244,255,206',.18)],glow}}
 // The picture shows her in one of eight directions, the left-hand ones mirrored, so her mouth is looked for the same way. Somebody right in front
 // of her is nearer than the jaws: then the fire starts closer in.
 function mouth(p){const a=Math.atan2(p.y-p.y0,p.x-p.x0),k=Math.round(a/(Math.PI/4))*Math.PI/4,ux=Math.cos(k),uy=Math.sin(k),m=ux<-.01?-1:1,ahead=Math.min(MOUTH.ahead,Math.max(1,Math.hypot(p.x-p.x0,p.y-p.y0)-1.4));return {x:p.x0+ux*ahead+uy*MOUTH.left*m,y:p.y0+uy*ahead-ux*MOUTH.left*m,h:MOUTH.up}}
 const live=(p,clock)=>clock>=p.start&&clock<p.land+LINGER;
 function put(g,cam,im,x,y,h,r,a,turn,long=1){if(a<=.02)return;const q=rtToScreen(x,y,cam,h),R=Math.max(1.5,r*cam.s);g.save();g.globalAlpha*=Math.min(1,a);g.translate(q.x,q.y);g.rotate(turn);g.drawImage(im,-R*.8*long,-R*.75,R*3*long,R*1.5);g.restore()}
 // Its light on the ground, under everybody's feet.
 function ground(g,cam,fires,clock){if(!fires?.length)return;const A=art||paint();g.save();for(const p of fires){const m=mouth(p),f=Math.max(0,Math.min(1,(clock-p.start)/(p.land-p.start))),end=1-Math.max(0,clock-p.land)/LINGER;for(let i=0;i<=4;i++){const k=f*i/4,q=rtToScreen(m.x+(p.x-m.x)*k,m.y+(p.y-m.y)*k,cam),r=(1.2+1.7*k)*cam.s;g.globalAlpha=Math.max(0,.75*(i<4?end-.45:end));if(g.globalAlpha>.02)g.drawImage(A.glow,q.x-r,q.y-r*.6,r*2,r*1.2)}}g.restore()}
 const LAYERS=['smoke','dark','body','light','core'];
 function jet(g,cam,p,clock,pass){const A=art,m=mouth(p),fly=p.land-p.start,dx=p.x-m.x,dy=p.y-m.y,d=Math.hypot(dx,dy)||1,sx=-dy/d,sy=dx/d,seed=(statHash(String(p.from)+':'+p.land)%997)*13,A0=rtToScreen(m.x,m.y,cam,m.h),A1=rtToScreen(p.x,p.y,cam,1.5),along=Math.atan2(A1.y-A0.y,A1.x-A0.x),size=[1.5,1.32,1.05,.76,.56][pass],alpha=[.5,.75,.85,.8,.55][pass];
  for(let i=0;i<PUFFS;i++){if(pass===0&&i%3)continue;const r1=noise(seed+i),r2=noise(seed+i+401),r3=noise(seed+i+907),born=i/PUFFS*EMIT,age=clock-p.start-born,life=fly+1+r3*3.5;if(age<0||age>life)continue;
   const k=Math.min(1,age/fly),u=age/life,past=Math.max(0,age-fly),reach=k*(.80+.17*r1)+past*.012,wide=(.05+1.05*k)*(r2-.5)*2*(pass>3?.55:pass>2?.8:1),x=m.x+dx*reach+sx*wide,y=m.y+dy*reach+sy*wide,h=m.h+(1.35-m.h)*k+past*(.10+.12*r3)+(r3-.5)*.7*k,r=(.30+.72*k)*size*(.8+.4*r1),fade=u<.55?1:(1-u)/.45;
   if(pass===4&&(i%2||past>1))continue;
   // On its way a tongue points where the jet goes; once there it turns up.
   const up=Math.min(1,past/5),bend=Math.atan2(Math.sin(along)*(1-up)-up*1.2,Math.cos(along)*(1-up)+(r2-.5)*.5*up);put(g,cam,A[LAYERS[pass]],x,y,h+(pass?0:.5+u*.8),r,alpha*fade,bend+(r1-.5)*.5*k,1.15)}}
 // The fire that stands round whoever was struck, for a second and a half: the tall flames in the middle, the low ones at the sides, each leaping
 // and dying down in its own time.
 function licks(g,cam,x,y,age,seed,pass,most=LICKS,big=1.75){if(!pass||age<0||age>LINGER)return;const im=(art||paint()).stand[pass],up=Math.min(1,(age+1)/3),out=Math.min(1,1.7*(1-age/LINGER)),wide=[0,1.2,1,.62,.34][pass],high=[0,1.1,1,.66,.38][pass];
  for(let i=0;i<most;i++){const side=(i*.618+.13)%1*2-1,r1=noise(seed+i*3),r2=noise(seed+i*3+77),mid=1-side*side*.55,beat=.78+.22*Math.sin(age*(1.1+.5*r2)+r1*6.3),w=(.85+.3*r1)*big*wide*(.6+.4*mid)*(.6+.4*out),tall=(1.9+.7*r2)*mid*big*high*up*beat*(.3+.7*out),q=rtToScreen(x+side*.62*big,y+.25+.4*i/most,cam,.05),W=w*cam.s,H=tall*cam.s;if(W<1||out<=.02)continue;
   g.save();g.globalAlpha*=out*[0,.8,.9,.85,.5][pass];g.translate(q.x,q.y);g.transform(i%2?-1:1,0,side*.16+Math.sin(age*.8+i*1.7)*.16,1,0,0);g.drawImage(im,-W/2,-H,W,H*1.04);g.restore()}}
 function draw(g,cam,plan){const fires=plan.fires,near=plan.licks;if(!fires?.length&&!near?.length)return;if(!art)paint();const clock=plan.clock;g.save();
  for(let pass=0;pass<5;pass++){g.globalCompositeOperation=pass>3?'lighter':'source-over';for(const p of fires||[]){jet(g,cam,p,clock,pass);if(p.hit!==false)licks(g,cam,p.x,p.y,clock-p.land,statHash(String(p.targetId)+p.land)%991,pass)}for(const e of near||[])licks(g,cam,e.x,e.y,e.age,e.seed,pass,4,1.25)}
  g.restore()}
 globalThis.hmDragonFire={ground,draw,live,mouth,rules:{MOUTH,EMIT,LINGER}};
})();

// House Metal: fights you can read (battle looks 1, Mark, 28 Dec 2026). Drawing only: no rule, save or result depends on this file.
// Fighters in a press stand apart on the screen, a gold or red ring says whose they are, health bars show only when they tell something,
// and a level is a gold chevron instead of words over the fight.
{const L={wide:2.5,deep:2.9,horse:1.35,lord:1.1,capX:1.7,capY:2.2,ease:.25,keep:.8,rounds:6,hurt:.97,mine:'#ffd45c',foe:'#ff5a48'};
 const kept=new WeakMap(),none={x:0,y:0};let inside=false;
 const size=u=>u.kind==='hero'?L.lord:u.type===3?L.horse:1;
 // Where each fighter is shown, as steps from where he really stands. Worked out once a tick from the last answer, so nobody jumps about.
 const solve=(w,k)=>{k.tick=w.tick;const us=w.units.filter(u=>rtFieldOn(u)&&!u.climb&&!u.yielded&&u.kind!=='engine'),n=us.length,P=us.map(u=>{const o=k.goal.get(u.id)||none,held=w.duel&&(u.id===w.duel.a||u.id===w.duel.b);return {u,held,f:size(u),x:u.x+(held?0:o.x*L.keep),y:u.y+(held?0:o.y*L.keep)}});
  for(let r=0;r<L.rounds;r++){let any=false;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){const A=P[a],B=P[b],q=(A.f+B.f)/2,W=L.wide*q,D=L.deep*q;let dx=(B.x-A.x)/W,dy=(B.y-A.y)/D;if(dx>1||dx<-1||dy>1||dy<-1)continue;let d=Math.hypot(dx,dy);if(d>=1||A.held&&B.held)continue;if(d<.02){dx=a%2?.7:-.7;dy=.7;d=1;}const m=(1-Math.min(d,.98))*.5/(d||1),half=A.held||B.held?1:.5;any=true;if(!A.held){A.x-=dx*m*half*W*1.6;A.y-=dy*m*half*D*1.6}if(!B.held){B.x+=dx*m*half*W*1.6;B.y+=dy*m*half*D*1.6}}if(!any)break}
  const goal=new Map();for(const p of P){const u=p.u;let x=Math.max(-L.capX,Math.min(L.capX,p.x-u.x)),y=Math.max(-L.capY,Math.min(L.capY,p.y-u.y));if(Math.abs(x)+Math.abs(y)<.02)continue;
   // Nobody is shown off the field, through a wall, or on the wrong side of the water's edge.
   x=Math.max(1,Math.min(w.W-1,u.x+x))-u.x;y=Math.max(1,Math.min(w.H-1,u.y+y))-u.y;
   if(w.siege){const s=u.x-w.siege.x,r=RT_SIEGE.wallR+u.r+.2;if(Math.abs(s)>=r)x=s>0?Math.max(x,r-s):Math.min(x,-r-s);else x=0}
   if(rtWater(w,u.x+x,u.y+y)!==rtWater(w,u.x,u.y)||rtWet(w,u.x+x,u.y+y)!==rtWet(w,u.x,u.y))continue;goal.set(u.id,{x,y})}
  k.goal=goal};
 const steps=t=>{const w=t.rt;let k=kept.get(w);if(!k)kept.set(w,k={goal:new Map(),now:new Map(),tick:-1,at:0});if(k.tick!==w.tick)solve(w,k);
  const now=performance.now(),e=rtAirMoves()?1-Math.exp(-(now-k.at)/1000/L.ease*(w.speed>1?w.speed:1)):1;k.at=now;
  for(const id of new Set([...k.now.keys(),...k.goal.keys()])){const g=k.goal.get(id)||none,o=k.now.get(id)||none,x=o.x+(g.x-o.x)*e,y=o.y+(g.y-o.y)*e;if(g===none&&Math.abs(x)+Math.abs(y)<.02)k.now.delete(id);else k.now.set(id,{x,y})}
  return k.now};
 globalThis.hmLooks={rules:L,
  // For the length of one picture every fighter stands where he is shown, so his ring, bar, wounds, name and light all go with him.
  // The way back is handed to the caller, who takes it whatever happens: the battle itself never moves.
  apart(t){const w=t?.rt;if(inside||!w||!rtLive(t)||rtDeploying(t))return null;const now=steps(t);if(!now.size)return null;const st=rtDrawCache.get(w),back=[];for(const u of w.units){const o=u.state==='dead'?null:now.get(u.id);if(!o)continue;const p=st?.prev?.get(u.id);back.push([u,u.x,u.y,p,p?.[0],p?.[1]]);u.x+=o.x;u.y+=o.y;if(p){p[0]+=o.x;p[1]+=o.y}}inside=true;
   return()=>{inside=false;for(const [u,x,y,p,a,b] of back){u.x=x;u.y=y;if(p){p[0]=a;p[1]=b}}}},
  // Where a fighter is shown when nothing is being drawn: a tap goes by this.
  shown(t,u){const o=inside?null:u.state==='dead'?null:kept.get(t?.rt)?.now.get(u.id);return o?{x:u.x+o.x,y:u.y+o.y}:u},
  // A gold ring under yours, a red one under the enemy's, white and thicker under whoever you picked.
  rings(g,t,cam,items){const s=cam.s,sel=rtSelection(t),sets=[[],[],[]];for(const it of items){const u=it.u;if(!u||u.climb||u.left||u.yielded||u.state==='dead')continue;const p=rtToScreen(it.pos.x,it.pos.y,cam),r=(u.kind==='engine'?u.r*1.35:u.kind==='hero'?1.12:u.type===3?1.5:.95)*s;(sel.has(u.id)?sets[2]:sets[u.side?1:0]).push([p.x,p.y,r])}
   const path=list=>{g.beginPath();for(const [x,y,r] of list){g.moveTo(x+r,y);g.ellipse(x,y,r,r*.5,0,0,Math.PI*2)}},wide=Math.max(1.5,s*.12);g.save();
   for(const [k,line,fill] of [[0,L.mine,'rgba(255,205,80,.2)'],[1,L.foe,'rgba(205,40,30,.24)'],[2,'#fffbe6','rgba(255,240,190,.42)']]){if(!sets[k].length)continue;path(sets[k]);g.fillStyle=fill;g.fill();g.strokeStyle='rgba(20,14,6,.5)';g.lineWidth=(k===2?wide*1.5:wide)+1.6;g.stroke();g.strokeStyle=line;g.lineWidth=k===2?wide*1.5:wide;g.stroke()}g.restore()},
  // Two gold chevrons rise from whoever gained a level.
  level(g,x,y,s,age){const r=Math.max(6,s*.44);g.save();g.globalAlpha=age<.6?1:Math.max(0,1-(age-.6)*2.4);g.lineJoin='round';for(const k of [0,1]){const path=()=>{g.beginPath();g.moveTo(x-r,y+r*.7-k*r*.75);g.lineTo(x,y-k*r*.75);g.lineTo(x+r,y+r*.7-k*r*.75)};path();g.strokeStyle='#322513';g.lineWidth=r*.62;g.stroke();g.strokeStyle='#ffe27a';g.lineWidth=r*.34;g.stroke()}g.restore()}}}

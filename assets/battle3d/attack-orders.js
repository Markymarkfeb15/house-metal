// House Metal: attack orders given while you set up a real-time battle (Mark, 27 Dec 2026: "I want to be able to give orders for
// who everyone's attacking prior to the battle starting"). Select troops or lords, then tap an enemy, just as during the battle.
// The order is kept on the fighter himself as u.aim, the enemy's id, so it is saved with the battle and copied into auto-resolve.
// Begin turns it into an ordinary attack order. While he can't get at his enemy (a shut gate between them, an enemy he can't see,
// a duel) he follows his plan and tries again every two seconds. When his enemy falls or runs, he goes back to his plan
// (with no plan, to the nearest enemy).
// Any other order you give him during the battle takes its place (see rtOrder).
{const able=u=>u.side===0&&u.kind!=='engine'&&rtFieldOn(u)&&u.state!=='flee';
 const find=(w,id)=>w.units.find(v=>v.id===id);
 const name=(t,u)=>{const n=rtDuelName(t,u);if(n!==unitNames[u.type])return n;const k=soldierTitle(u.type).toLowerCase();return (u.side===0?'Your ':/^[aeiou]/.test(k)?'an ':'a ')+k};
 const chosen=t=>{const sel=rtSelection(t);return t.rt.units.filter(u=>sel.has(u.id)&&able(u))};
 const aimed=w=>w.units.filter(u=>u.aim!=null&&able(u));
 const changed=(t,text)=>{save();rtToolsRefresh(t);rtDeployHint(t,text);rtDrawFrame(t,1)};
 // Can't be reached or seen right now: hidden, in a duel with somebody else, or behind a shut gate and not within an archer's range.
 const waits=(w,u,v,shut)=>{if(rtHidden(w,v)||rtDuelLeft(v,u))return true;if(!shut||rtInside(w,u)===rtInside(w,v))return false;const range=rtRangeAt(w,u,v);return !range||Math.hypot(u.x-v.x,u.y-v.y)>range};
 // Back to the plan: rtThink gives him his job again at its next look; until then he keeps fighting whoever is before him.
 const toPlan=u=>{if(u.byPlayer){u.byPlayer=false;u.ai=null}};
 globalThis.hmAims={
  // A tap on an enemy during setup. The same enemy again takes the order back.
  tap(t,foe){const us=chosen(t);if(!us.length){rtDeployHint(t,rtSelection(t).size?'Siege engines pick their own targets. Select troops or a lord.':'First tap one of yours or Box a group, then tap the enemy.');return}
   const off=us.every(u=>u.aim===foe.id);for(const u of us)if(off)delete u.aim;else u.aim=foe.id;changed(t)},
  // The selected ones if any of them has an order, otherwise everybody.
  clear(){const t=S.tactical;if(!rtDeploying(t))return;const some=chosen(t).filter(u=>u.aim!=null);for(const u of some.length?some:aimed(t.rt))delete u.aim;changed(t)},
  // Brings the enemy army into view, and your own at the next press. Your selection stays.
  look(){const t=S.tactical,st=rtCamState(t);if(!rtDeploying(t)||!st?.cam)return;if(st.aimLook){const {cw,ch}=rtViewSize();st.aimLook=st.follow=false;st.cam=rtOpeningCamera(t.rt,cw,ch);hmAims.tools(t);rtDrawFrame(t,1);return}const foes=t.rt.units.filter(v=>v.side===1&&rtFieldOn(v)&&!rtHidden(t.rt,v));if(!foes.length)return;
   const xs=foes.map(v=>v.x),ys=foes.map(v=>v.y),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),{cw,ch}=rtViewSize(),{lo,hi}=rtZoomLimits(st);
   st.aimLook=true;hmAims.tools(t);st.follow=false;st.cam.s=Math.max(lo,Math.min(hi,cw/(x1-x0+8),ch/((y1-y0+8)*RT_DRAW.depth+RT_DRAW.tree)));st.cam.x=(x0+x1)/2;st.cam.y=(y0+y1)/2;rtClampCamera(t.rt,st.cam);rtDrawFrame(t,1)},
  hint(t){const us=chosen(t),n=aimed(t.rt).length,who=us.length===1?name(t,us[0]):us.length+' selected',ids=new Set(us.map(u=>u.aim??null));
   if(!us.length)return n?n+(n===1?' attack order':' attack orders')+' set. Tap one of yours to change it, or press Begin battle.':'Drag your troops inside the shaded zone. To choose who they attack, tap one or Box a group, then tap an enemy.';
   if(ids.size>1)return who+', with different targets. Tap an enemy to send them all at it.';
   const v=find(t.rt,us[0].aim);if(!v)return who+(us.length===1?' selected':'')+'. Tap the enemy to attack first. Drag to move.';
   return who+(us.length===1?' attacks ':' attack ')+name(t,v)+' first. Tap another enemy to change it, or the same one to undo it.'},
  // Two buttons beside Box and Select all, only while you set up.
  tools(t){const bar=document.getElementById('rtTools');if(!bar)return;let look=document.getElementById('rtAimLook'),clear=document.getElementById('rtAimClear');
   if(!look){const make=(id,call)=>{const b=document.createElement('button');b.id=id;b.type='button';b.onclick=()=>hmAims[call]();bar.insertBefore(b,document.getElementById('rtSelCount'));return b};look=make('rtAimLook','look');clear=make('rtAimClear','clear')}
   const on=rtDeploying(t),all=on?aimed(t.rt).length:0,some=on?chosen(t).filter(u=>u.aim!=null).length:0;look.style.display=on?'':'none';look.textContent=rtCamState(t)?.aimLook?'Show my army':'Show enemy';clear.style.display=all?'':'none';clear.textContent=some?'Undo '+some+(some===1?' target':' targets'):'Undo all targets'},
  // A line with an arrow from everyone who has an order to his enemy, and a ring on the enemy, with the number coming for him when it is more than one.
  draw(g,t,cam){const w=t.rt,sel=rtSelection(t),on=aimed(w).filter(u=>{const v=find(w,u.aim);return rtFieldOn(v)&&!rtHidden(w,v)});if(!on.length)return;const count=new Map();g.save();g.lineCap='round';g.lineJoin='round';
   on.sort((a,b)=>sel.has(a.id)-sel.has(b.id));for(const u of on){const v=find(w,u.aim),a=rtToScreen(u.x,u.y,cam),b=rtToScreen(v.x,v.y,cam),dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1,ux=dx/d,uy=dy/d,gap=Math.min(d*.4,v.r*cam.s*1.5+4),x=b.x-ux*gap,y=b.y-uy*gap,hot=sel.has(u.id),q=hot?9:7;count.set(v,(count.get(v)||0)+1);
    g.globalAlpha=hot||!sel.size?1:.55;for(const [c,wd] of [['rgba(38,12,8,.75)',hot?6:4.5],[hot?'#ffd36b':'#ff8a66',hot?3:2]]){g.strokeStyle=c;g.lineWidth=wd;g.beginPath();g.moveTo(a.x,a.y);g.lineTo(x,y);g.moveTo(x-ux*q-uy*q*.6,y-uy*q+ux*q*.6);g.lineTo(x,y);g.lineTo(x-ux*q+uy*q*.6,y-uy*q-ux*q*.6);g.stroke()}}
   g.globalAlpha=1;g.font='bold 12px system-ui';g.textAlign='center';g.textBaseline='middle';for(const [v,n] of count){const p=rtToScreen(v.x,v.y,cam),r=Math.max(8,v.r*cam.s*1.5);g.strokeStyle='#ff6a4d';g.lineWidth=2.5;g.beginPath();g.ellipse(p.x,p.y,r,r*.5,0,0,Math.PI*2);g.stroke();
    if(n<2)continue;const y=p.y+r*.5+10;g.fillStyle='#7d1f14';g.strokeStyle='#ffd9b0';g.lineWidth=1.2;g.beginPath();g.arc(p.x,y,9,0,Math.PI*2);g.fill();g.stroke();g.fillStyle='#fff3dc';g.fillText(String(n),p.x,y+.5)}g.restore()},
  begin(w){if(aimed(w).length){w.aims=true;hmAims.tick(w)}},
  // Every two seconds, before the armies think.
  tick(w){const shut=!!w.siege&&rtGatesClosed(w),send=new Map();let left=false;
   for(const u of w.units){if(u.aim==null)continue;const v=find(w,u.aim);
    if(!able(u)||u.stanceManual||!rtFieldOn(v)||v.state==='flee'){delete u.aim;toPlan(u);continue}
    left=true;if(u.climb||u.wall!=null||u.duel)continue;const on=u.byPlayer&&u.order?.kind==='attack'&&u.order.targetId===u.aim;
    if(waits(w,u,v,shut)){if(on){toPlan(u);u.order=null;u.targetId=null;u.slot=null;u.path=null}}
    else if(!on)send.set(v.id,[...(send.get(v.id)||[]),u.id])}
   for(const [targetId,ids] of send)rtOrder(w,ids,{kind:'attack',targetId});if(!left)delete w.aims}}}

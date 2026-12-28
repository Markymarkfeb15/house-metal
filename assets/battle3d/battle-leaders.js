// House Metal: who leads the enemy (Mark, 27 Dec 2026: "I want to be able to tell who the enemy leader is").
// The enemy's leader wears a crown and his name over his head, has a crown on the small map, and is named on a button at the
// bottom of the field: it shows him, or sends the troops you selected at him. Other enemy lords carry their name without a crown.
// When nobody leads them, the button says so. Nothing here changes the battle: the order is an ordinary attack order.
{const seen=new WeakMap(),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
 const crownPath=(g,x,y,w)=>{const h=w*.7;g.beginPath();g.moveTo(x-w/2,y);g.lineTo(x-w/2,y-h*.75);g.lineTo(x-w/4,y-h*.38);g.lineTo(x,y-h);g.lineTo(x+w/4,y-h*.38);g.lineTo(x+w/2,y-h*.75);g.lineTo(x+w/2,y);g.closePath()};
 const crown=(g,x,y,w)=>{crownPath(g,x,y,w);g.lineJoin='round';g.lineWidth=Math.max(2,w*.16);g.strokeStyle='#1b1208';g.stroke();g.fillStyle='#ffd04a';g.fill()};
 // Everyone on the enemy's side who is somebody: {lead, names: Map(id, name), name, title}. The leader is the one the game's own rules
 // call the commander: an outlaw captain, a rival lord, or a mission's commander.
 const read=t=>{const w=t.rt,had=seen.get(w);if(had&&had.at===(w.tick>>3)&&had.n===t.units.length)return had;
  const command=battleUnitCommand(t,1),a=rivalBattleArmy(t),names=new Map();let name='',title='';
  // A primary enemy officer is already marked by officerPrepareBattle. A
  // province garrison may have been selected by the combat command rules, but
  // the player should see the named officer, not that anonymous regiment.
  // Do not change those rules or replace an explicit mission/outlaw commander.
  const officer=a?.aiOfficer&&!command?.brigandLeader&&t.mission?.commanderId==null?t.units.find(g=>g.side===1&&g.officerLeader&&g.officerArmyId===a.id):null,c=officer||command;
  for(const g of t.units)if(g.side===1&&(g.brigandLeader||g.hero||(!officer&&g.id===t.rivalCommandId)))names.set(g.id,rtDuelName(t,g));else if(g.side===1&&g.officerLeader){const o=S.armies.find(v=>v.id===g.officerArmyId);if(o?.commander)names.set(g.id,o.commander)}
  if(c){name=names.get(c.id)||'Their commander';names.set(c.id,name);
   if(c.brigandLeader){const h=battleXPActor(t,c)?.h,rank=(h?.rank||S.p[t.target]?.brigandCommander?.rank||'Captain').toLowerCase();title='Outlaw '+rank}else title=a&&a.owner!==NEUTRAL&&houses[a.owner]?'House '+houses[a.owner]:'Leads them'}
  const now={at:w.tick>>3,n:t.units.length,lead:c?.id??null,name,title,names};seen.set(w,now);return now};
 const unit=(t,id)=>id==null?null:t.rt.units.find(u=>u.id===id);
 // Where he stands in the story: here, not in sight, still to come, or out of the fight.
 const state=(t,l)=>{const u=unit(t,l.lead),g=t.units.find(v=>v.id===l.lead);if(!u)return g&&(g.n<=0||g.routed)?'out':'later';if(u.yielded)return 'yield';if(u.state==='dead')return 'dead';if(u.left||u.state==='flee')return 'fled';return rtHidden(t.rt,u)?'hidden':'here'};
 const picked=t=>{const sel=rtSelection(t);return t.rt.units.filter(u=>sel.has(u.id)&&u.side===0&&u.kind!=='engine'&&rtFieldOn(u)&&u.state!=='flee')};
 globalThis.hmLeaders={
  read,state,
  lead(t){const l=t?.rt&&read(t);return l?.lead??null},
  // Over the heads, after the figures: name plate and crown. items holds where each figure is drawn in this picture.
  draw(g,t,cam,items){const l=read(t);if(!l.names.size)return;const {cw,ch}=rtViewSize();
   for(const it of items){const u=it.u,name=u&&l.names.get(u.id);if(!name||u.side!==1)continue;const boss=u.id===l.lead,p=rtToScreen(it.pos.x,it.pos.y,cam),s=cam.s;let top=p.y-(u.type===3?RT_DRAW.rider:RT_DRAW.figure)*(boss?1.12:1)*s*RT_DRAW.art*.8-Math.max(8,.13*s+7);if(p.x<-60||p.x>cw+60||top<-30||top>ch+40)continue;
    const size=boss?13:11;g.save();g.font=(boss?'bold ':'600 ')+size+'px Georgia,serif';const wide=g.measureText(name).width+10,h=size+5,x=Math.max(wide/2+3,Math.min(cw-wide/2-3,p.x)),m=rtMiniRect(t.rt);
    // Under the clock or the small map nobody could read it: there it goes below his feet, and the crown stays with it.
    if(!rtDeploying(t)&&top-h-18<62||top-h-18<m.y+m.h&&x+wide/2>m.x-4)top=p.y+.35*s+h+20;
    g.fillStyle=boss?'rgba(74,16,12,.92)':'rgba(24,18,14,.8)';g.fillRect(x-wide/2,top-h,wide,h);if(boss){g.strokeStyle='#ffd04a';g.lineWidth=1.2;g.strokeRect(x-wide/2,top-h,wide,h)}
    g.fillStyle=boss?'#fff1c9':'#eadfc6';g.textAlign='center';g.textBaseline='middle';g.fillText(name,x,top-h/2+.5);if(boss)crown(g,x,top-h-3,20);g.restore()}},
  // The small map: a crown where the leader is.
  dot(g,t,u,x,y){if(u.side===1&&u.id===read(t).lead)crown(g,x,y+4,12)},
  // The button. Its words follow what a tap does.
  refresh(t){let b=document.getElementById('rtLeader');const field=document.getElementById('rtField'),on=!!(t?.rt&&rtBattle(t)&&field&&!field.hidden&&!t.rt.done);if(!b){if(!on)return;b=document.createElement('button');b.id='rtLeader';b.type='button';b.onclick=()=>hmLeaders.tap();field.parentElement.appendChild(b)}
   const duel=document.getElementById('rtDuel'),hide=!on||!!(duel&&!duel.hidden);if(b.hidden!==hide)b.hidden=hide;if(hide)return;const l=read(t),k=l.lead==null?'none':state(t,l),u=unit(t,l.lead),us=picked(t),setup=rtDeploying(t),aimed=setup&&us.length&&us.every(v=>v.aim===l.lead);
   const say=k==='none'?'':k==='here'?(!us.length?'Tap to see':aimed?'Tap to undo':'Tap to attack')+' · '+campaignHP(u.hp)+'/'+campaignHP(u.maxHp):k==='hidden'?'Not in sight yet':k==='later'?'Not on the field yet':k==='yield'?'Gave up':k==='fled'?'Has fled':'Has fallen';
   const html=k==='none'?'<b>No leader</b><small>Only troops</small>':'<b><i aria-hidden="true">♛</i> '+esc(l.name)+'</b><small>'+esc(l.title)+' · '+say+'</small>';if(b.was!==html){b.was=html;b.innerHTML=html}const off=k!=='here';if(b.disabled!==off)b.disabled=off;b.classList.toggle('gone',['dead','out','fled','yield'].includes(k));
   const top=field.offsetTop+field.clientHeight-b.offsetHeight-7;if(b.at!==top){b.at=top;b.style.top=top+'px'}},
  tap(){const t=S.tactical,l=t?.rt&&read(t);if(!l||l.lead==null||state(t,l)!=='here')return;const v=unit(t,l.lead),us=picked(t),st=rtCamState(t);
   if(us.length&&rtDeploying(t))hmAims.tap(t,v);else if(us.length){rtOrder(t.rt,us.map(u=>u.id),{kind:'attack',targetId:v.id});rtMark(t,{kind:'attack',id:v.id,x:v.x,y:v.y})}
   if(st?.cam&&(!us.length||rtDeploying(t))){st.follow=false;st.goal=null;st.cam.x=v.x;st.cam.y=v.y-(rtViewSize().ch/2-st.cam.cy)/(st.cam.s*RT_DRAW.depth);rtClampCamera(t.rt,st.cam);rtToolsRefresh(t)}hmLeaders.refresh(t);rtDrawFrame(t,1)}};
 const css=document.createElement('style');css.id='battleLeaderStyle';css.textContent=`#rtLeader{position:absolute;right:7px;z-index:3;max-width:54%;min-height:46px;min-width:44px;padding:4px 9px;box-sizing:border-box;text-align:left;background:#4a1a14f2!important;border:1px solid #d9a441!important;border-radius:7px;color:#fff1c9;letter-spacing:0;text-transform:none;line-height:1.2}
#rtLeader[hidden]{display:none!important}#rtLeader b{display:block;font:600 14px/1.25 Georgia,serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#rtLeader i{font-style:normal;color:#ffd04a}#rtLeader small{display:block;font:11px/1.3 system-ui;color:#ecd9b4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#rtLeader:disabled{opacity:1;background:#1c1a17e6!important;border-color:#7d6a45!important;color:#dccfb0}#rtLeader.gone b{text-decoration:line-through}`;document.head.appendChild(css)}

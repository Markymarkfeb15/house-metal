// Keep optional theater and battlefield drawing off the campaign's critical path.
// Core rules, battle controls, actor/atlas metadata, portrait and map dependencies
// remain in the ordinary game script. A missed art download must never cost a turn.
(()=>{
 'use strict';
 const BASE=new URL('../',document.currentScript.src),v=document.querySelector('meta[name="house-metal-version"]')?.content,
  tag=f=>new URL(f+'?v='+encodeURIComponent(v||'0'),BASE).href;
 const groups={
  battle:[['battle3d/battle-looks.js','hmLooks'],['battle3d/battle-land.js','hmLand'],['battle3d/battle-light.js','hmLight'],
   ['battle3d/battle-marks.js','hmMarks'],['battle3d/battle-moves.js','hmMoves'],['battle3d/dragon-fire.js','hmDragonFire']],
  throne:[['scenes/throne-room.css'],['scenes/throne-room.js','hmThroneRoom']],
  houses:[['scenes/choose-house.css'],['scenes/choose-house.js','hmChooseHouse']],
  courts:[['scenes/rival-courts.css'],['scenes/rival-courts.js','hmRivalCourts']],
  tournament:[['scenes/grand-tournament.css'],['scenes/grand-tournament.js','hmGrandTournament']],
  crown:[['scenes/crowning.css'],['scenes/crowning.js','hmCrowning']]
 };
 const files=new Map(),jobs=new Map(),done=new Set();
 function fetchArt([file,api]){
  if(api&&globalThis[api])return Promise.resolve(true);
  if(files.has(file))return files.get(file);
  const q=document.createElement(file.endsWith('.css')?'link':'script');q.dataset.hmLazyArt='1';
  if(q.tagName==='LINK'){q.rel='stylesheet';q.href=tag(file)}else{q.src=tag(file);q.async=true}
  const job=new Promise(resolve=>{const finish=ok=>{q.onload=q.onerror=null;if(!ok)q.remove();resolve(ok)};
   q.onload=()=>finish(!api||!!globalThis[api]);q.onerror=()=>finish(false)});
  files.set(file,job);document.head.append(q);job.then(ok=>{if(!ok&&files.get(file)===job)files.delete(file)});return job
 }
 function load(name){
  if(done.has(name))return Promise.resolve(true);
  if(jobs.has(name))return jobs.get(name);
  const entries=groups[name];if(!entries)return Promise.resolve(false);
  // Install CSS before theater code, so its synchronous DOM hooks can't reveal
  // an unstyled scene. Battlefield drawing modules are independent.
  const job=(async()=>{if(name==='battle')return (await Promise.all(entries.map(fetchArt))).every(Boolean);
   for(const entry of entries)if(!await fetchArt(entry))return false;
   return true})().catch(()=>false);
  jobs.set(name,job);job.then(ok=>{if(jobs.get(name)===job)jobs.delete(name);if(ok)done.add(name)});return job
 }
 const wrap=(name,fn)=>{const old=globalThis[name];if(typeof old==='function')globalThis[name]=function(...a){return fn.call(this,old,a)}},
  el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e},
  drawer=()=>document.getElementById('campaignDrawer'),panel=()=>document.getElementById('panel'),
  extra=()=>document.getElementById('drawerExtra'),
  inRoyal=t=>!drawer().hidden&&!panel().hidden&&typeof tab!=='undefined'&&tab===t,
  currentMenu=()=>!drawer().hidden&&extra().querySelector('.royalCouncilMenu');
 // The ordinary preview cards remain immediately available, even during slow
 // loading or a failed asset. These are their existing styles, shared by all doors.
 let styled=false;
 function entryStyle(){
  if(styled)return;styled=true;const style=el('style');style.textContent=
   '#campaignDrawer :is(.throneDoor,.houseDoor){position:relative;display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;min-height:92px!important;margin:0 0 16px;padding:12px 14px!important;text-align:left;color:#f7e6bd;background-color:#2b2230!important;background-size:cover!important;background-position:center!important;border:1px solid #d2ae69!important;border-radius:6px;box-shadow:0 3px 10px #0007}'+
   '#campaignDrawer .houseDoor{margin:0 0 14px}#campaignDrawer .rivalCourtDoor{margin:10px 0 14px}'+
   ':is(.throneDoor,.houseDoor) strong{display:block;font:700 20px/1.15 Georgia,serif;color:#ffe7b0;text-shadow:0 1px 4px #000}'+
   ':is(.throneDoor,.houseDoor) small{display:block;margin-top:4px;font-size:13px;color:#efe2c8;text-shadow:0 1px 3px #000}.houseChevron{font:400 26px/1 Georgia,serif;text-shadow:0 1px 4px #000}'+
   '#campaignDrawer .rcCrestDoor{display:inline-flex;vertical-align:middle;align-items:center;justify-content:center;min-width:44px!important;min-height:44px!important;padding:2px 3px!important;margin:0 4px 0 0;border:1px solid #bca06a!important;border-radius:6px;background:#2a2933!important}.rcCrestDoor img{width:32px;height:34px;object-fit:contain;pointer-events:none}';
  document.head.append(style)
 }
 function door(name,cls,title,detail,picture,opened,valid=()=>true,gradient='linear-gradient(90deg,#171320e8 0,#171320a6 46%,#17132000 78%)'){
  entryStyle();let b=el('button',cls),words=el('span'),small=el('small','',detail);b.type='button';
  words.append(el('strong','',title),small);b.append(words,el('span',name==='houses'?'houseChevron':'royalChevron','›'));
  if(picture)b.style.setProperty('background-image',gradient+',url("'+tag('scenes/'+picture)+'")','important');
  b.onclick=async()=>{if(b.getAttribute('aria-busy')==='true')return;b.setAttribute('aria-busy','true');small.textContent='Loading the scene…';
   let ok=await load(name);b.removeAttribute('aria-busy');small.textContent=ok?detail:'Could not load the scene · tap to retry';
   // Never reopen a menu or replay a stale scene after the player has left it.
   if(ok&&b.isConnected&&valid())opened()
  };return b
 }
 function throneDoor(){
  const m=currentMenu();if(!m||m.querySelector('.throneDoor'))return;let h=S.playerHouse??0,cap=playerCapital(),
   lv=Math.max(1,Math.min(6,S.p[cap]?.owner===0?S.p[cap].b[0]||1:Math.max(1,...S.p.filter(p=>p.owner===0).map(p=>p.b[0]||1))));
  if(!PLAYABLE_HOUSES.includes(h))return;
  const b=door('throne','throneDoor','Throne room','Your hall at castle level '+lv,'door-'+h+'-'+lv+'.webp',()=>hmThroneRoom.open(),()=>currentMenu()===m);
  m.querySelector('.royalFeature')?.before(b)
 }
 function houseDoor(){
  const e=extra();if(drawer().hidden||!e.querySelector('button[onclick^="switchCampaign("]')||e.querySelector('.houseDoor'))return;
  e.prepend(door('houses','houseDoor','Meet the houses','See each house’s lords and castle','house-door-'+(S.playerHouse??0)+'.webp',()=>hmChooseHouse.open(),
   ()=>!drawer().hidden&&!!e.querySelector('button[onclick^="switchCampaign("]'),'linear-gradient(90deg,#171320e8 0,#171320a6 46%,#17132000 78%)'))
 }
 function courtDoor(){
  if(!inRoyal('Diplomacy')||panel().querySelector('.rivalCourtDoor'))return;
  const living=Array.from({length:NEUTRAL-1},(_,i)=>i+1).filter(h=>S.p.some(p=>p.owner===h)),n=living.length;
  const b=door('courts','throneDoor rivalCourtDoor','Visit the courts',n?n+' rival courts · receive an audience':'No court is open',n?'court-door.webp':null,()=>hmRivalCourts.open(),()=>inRoyal('Diplomacy'),'linear-gradient(90deg,#171320f2 0,#171320b8 53%,#17132033 100%)');b.disabled=!n;
  const rows=[...panel().querySelectorAll(':scope > .line')],first=rows[0];if(first)first.before(b);else panel().append(b);
  // Individual crest taps also remain live while the common audience art loads.
  for(const h of living){let row=rows.find(r=>r.querySelector('button[onclick^="diplomacyAction('+h+',"]')),im=row?.querySelector('.houseHeading img');if(!im||im.closest('button'))continue;
   const crest=el('button','rcCrestDoor');crest.type='button';crest.setAttribute('aria-label','Visit House '+houses[h]+' court');im.replaceWith(crest);crest.append(im);
   crest.onclick=async()=>{if(crest.getAttribute('aria-busy')==='true')return;crest.setAttribute('aria-busy','true');let ok=await load('courts');crest.removeAttribute('aria-busy');
    if(ok&&crest.isConnected&&inRoyal('Diplomacy'))hmRivalCourts.open(h);else if(!ok)crest.title='Could not load the court · tap to retry'}
  }
 }
 function tournamentDoor(){
  if(!inRoyal('Court')||panel().querySelector('.gtDoor'))return;
  let bracket=panel().querySelector('.tourneyBracket'),L=S.tournament?.last;
  if(!bracket||!L?.champion||!Array.isArray(L.field)||!Array.isArray(L.rounds)||L.host!==0&&!L.field.some(e=>e.kind==='player'))return;
  bracket.before(door('tournament','throneDoor gtDoor','Watch it again','Grand tournament · recorded bracket','joust-door.webp',()=>hmGrandTournament.open(),()=>inRoyal('Court')&&S.tournament?.last===L,'linear-gradient(90deg,#24202cf2,#24202c45)'))
 }
 function royalDoor(t){
  if(t==='Court'||t==='Diplomacy')entryStyle();
  if(t==='Diplomacy'&&!done.has('courts')){courtDoor();load('courts')}
  if(t==='Court'&&!done.has('tournament')){tournamentDoor();load('tournament')}
 }
 wrap('openRealmMenu',function(f,a){const r=f.apply(this,a);if(!done.has('throne')){throneDoor();load('throne')}return r});
 wrap('reset',function(f,a){const r=f.apply(this,a);if(r&&!done.has('houses')){houseDoor();load('houses')}return r});
 wrap('openRoyalPanel',function(f,a){const r=f.apply(this,a);royalDoor(a[0]);return r});
 wrap('hostTournament',function(f,a){
  const watch=inRoyal('Court')&&!globalThis.hmGrandTournament,r=f.apply(this,a);
  if(r&&watch){const last=S.tournament?.last;load('tournament').then(ok=>{if(ok&&inRoyal('Court')&&S.tournament?.last===last&&!document.querySelector('.gtScene'))hmGrandTournament.open()})}return r
 });
 // A coronation loads only after the real victory, while its ordinary result
 // remains usable. If the player dismisses that result, never interrupt them later.
 function prepareCrowning(){
  if(globalThis.hmCrowning)return;
  const d=document.getElementById('campaignEnd'),form=d?.querySelector('form'),state=S,crowned=S.crowned,
   leader=(S.playerHouse??0)===0?'Mark':newHouseRoster(S.playerHouse)[0][0];
  if(!d?.open||d.classList.contains('campaignEndDefeat')||!form||d.querySelector('.crAgain')||!S.heroes?.[leader]||recoveryLeft(leader)||prisonersFrom(0).some(q=>q.kind==='lord'&&q.name===leader))return;
  const b=el('button','crAgain','Watch the crowning again');b.type='button';form.after(b);
  const valid=()=>d.open&&b.isConnected&&S===state&&S.crowned===crowned;
  b.onclick=()=>load('crown').then(ok=>{if(ok&&valid())hmCrowning.play()});
  load('crown').then(ok=>{if(ok&&valid())hmCrowning.play()})
 }
 wrap('showCampaignEnd',function(f,a){const r=f.apply(this,a);if(a[0]==='victory')prepareCrowning();return r});
 // A real combat prompt can overlap the fetch with the player's decision.
 // Reloading an in-progress battle is also an entry point. All of these modules
 // are drawing-only; the normal tactical engine and menu are always available.
 let attemptedBattle=null;
 function battle(){
  const t=S?.tactical;if(!t||attemptedBattle===t||done.has('battle'))return;attemptedBattle=t;
  load('battle').then(()=>{if(S.tactical!==t||!document.getElementById('tactical')?.open||!t.rt)return;
   const st=rtDrawCache.get(t.rt);if(st?.groundCache)st.groundCache.key='';rtDrawSoon(t)
  })
 }
 for(const [name,id] of [['showInvasion','invasion'],['showDefense','defensePrompt'],['fieldAttack','fieldPrompt'],['raidWagon','fieldPrompt']])
  wrap(name,function(f,a){const r=f.apply(this,a);if(document.getElementById(id)?.open)load('battle');return r});
 wrap('renderTactical',function(f,a){const r=f.apply(this,a);if(document.getElementById('tactical')?.open)battle();return r});
 if(S?.tactical)battle();
 if(S.crowned!=null)prepareCrowning();
 // If a save/request opened a menu while the inline game was initializing,
 // attach its ordinary entry controls now; the normal page never needs art ahead.
 if(currentMenu()){throneDoor();load('throne')}
 if(!drawer().hidden&&extra().querySelector('button[onclick^="switchCampaign("]')){houseDoor();load('houses')}
 if(typeof tab!=='undefined')royalDoor(tab);
 globalThis.hmLazyArt=Object.freeze({load,state:name=>done.has(name)?'ready':jobs.has(name)?'loading':'idle',groups:Object.freeze(Object.keys(groups))})
})();

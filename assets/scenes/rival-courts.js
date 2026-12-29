// Extra audience scene. Diplomacy remains the source of all data and commands.
// Native rooms / independently removable game-lord cutouts are baked by tools/scene-art/courts.
(()=>{
'use strict';
const BASE=document.currentScript.src.replace(/[^/]*$/,''),VERSION=new URL(document.currentScript.src).search;
const native=/*@courts*/{"3":{"0":{"x":0.42447,"y":0.62422,"w":0.14836,"h":0.24933,"right":0.68771},"1":{"x":0.15383,"y":0.66925,"w":0.14664,"h":0.28609,"right":0.68031},"2":{"x":0.16945,"y":0.62589,"w":0.14071,"h":0.33805,"right":0.69592},"3":{"x":0.16611,"y":0.61772,"w":0.14238,"h":0.34833,"right":0.69259}},"8":{"0":{"x":0.42802,"y":0.63494,"w":0.14476,"h":0.23893,"right":0.69126},"1":{"x":0.18622,"y":0.6358,"w":0.10971,"h":0.31913,"right":0.7127},"2":{"x":0.16128,"y":0.63989,"w":0.15354,"h":0.32553,"right":0.68776},"3":{"x":0.17618,"y":0.5955,"w":0.12116,"h":0.36921,"right":0.70266}},"9":{"0":{"x":0.42194,"y":0.62535,"w":0.1485,"h":0.24871,"right":0.68518},"1":{"x":0.16993,"y":0.56412,"w":0.13466,"h":0.40269,"right":0.69641},"2":{"x":0.16458,"y":0.58013,"w":0.1516,"h":0.38684,"right":0.69106},"3":{"x":0.16401,"y":0.65649,"w":0.14145,"h":0.30671,"right":0.69049}}};
const hall=/*@halls*/{"0":[[0.4756,0.4773,0.049,0.1276],[0.3905,0.675,0.0546,0.1931],[0.5793,0.5639,0.0514,0.1536],[0.3542,0.5906,0.0657,0.1342]],"10":[[0.4794,0.4899,0.0389,0.1138],[0.3855,0.689,0.0539,0.1735],[0.574,0.5327,0.0657,0.189],[0.3631,0.5459,0.0575,0.1791]],"11":[[0.4789,0.5017,0.0401,0.1021],[0.365,0.5741,0.094,0.3054],[0.578,0.5771,0.0539,0.137],[0.3631,0.5414,0.0576,0.1837]],"12":[[0.4821,0.4974,0.0425,0.1067],[0.3796,0.6434,0.0699,0.2308],[0.5787,0.5663,0.0539,0.1526],[0.3663,0.5739,0.0475,0.1454]],"13":[[0.4815,0.5002,0.0372,0.1034],[0.385,0.6866,0.0548,0.176],[0.562,0.5328,0.0693,0.1848],[0.3642,0.566,0.0555,0.1586]],"14":[[0.4815,0.4959,0.0397,0.1083],[0.382,0.6291,0.065,0.2434],[0.5819,0.5692,0.0478,0.1476],[0.3573,0.5188,0.0738,0.2118]]};
const existingHalls=/*@available-halls*/[0,10,11,12,13,14]; // complete six-level hall sets supplied by throne-room
const voices={
 0:['The bear does not forget a challenge.','Our shields stand beside yours.','The time granted by our pact is worth respecting.','Honest commerce strengthens both our halls.','Even a wounded bear defends its den.','We stand on firm ground.','A smaller host can still have a stout heart.','Speak plainly; I will answer in kind.'],
 1:['Your challenge has been heard.','Our banners ride together today.','The truce has its appointed seasons.','Let the markets see our standards together.','Our lances are not broken yet.','Our riders are many, and know their ground.','A fine rider can turn against larger ranks.','Meet my eyes and tell me what you seek.'],
 2:['The ravens already carry word of your war.','For now our wings cast one shadow.','There is time under this pact, but time passes.','A good bargain travels farther than a sword.','The rookery is smaller; its eyes are not fewer.','Our eyes see a broad realm.','A raven makes little of numbers.','What news has the road brought you?'],
 3:['The pass is closed to enemies.','Your banners have a place by our hearth.','The pact holds, and we count its seasons.','Let goods pass through the snow in peace.','Even winter ends. We endure.','Our icebound holdings stand strong.','Stone and ice do not yield to numbers alone.','The cold teaches us to weigh every word.'],
 4:['The thorns will turn against your host.','We shelter those who stand beside us.','A pact gives the forest time to grow.','Our traders welcome an open road.','Roots hold when branches fall.','Our woodland reaches far.','A narrow grove can be hard to take.','Come beneath the boughs and speak.'],
 5:['The sun shines over our battle lines.','Our standards share the same morning.','We reckon the seasons of this pact.','The markets prosper beneath a clear sky.','The sun sets, but it rises again.','Our lands carry the warmth of a wide sun.','There is light even over a small realm.','You enter under the sun. What is your purpose?'],
 6:['Do not mistake a quiet dragon for a tame one.','For now we share the same flame.','The agreed seasons are measured carefully.','Trade feeds the fire without consuming it.','A dragon may lose a scale and still breathe fire.','Our strongholds command a broad reach.','A smaller flame can still burn hot.','Weigh your words before the fire.'],
 7:['The tides turn against those who make war on us.','Our ships sail beneath friendly stars.','The pact endures for its remaining seasons.','The sea carries wealth between our ports.','Even an ebb tide returns.','Our holdings stretch beneath the moon.','The tide may favor even a smaller shore.','Be welcome in the moonlight. What do you bring?'],
 8:['Let your challenge ring across the hall.','Drink by our fire, ally.','Our oath has its seasons, and we keep count.','Our traders have earned a fair hearing.','A wolf hunts even when the pack is thin.','The pack has grown strong.','A few wolves may yet hold the trail.','Come to the hearth and speak your purpose.'],
 9:['You have challenged our sovereign right.','Let our crests stand together in amity.','The pact is bound by its appointed seasons.','Commerce lends dignity to both our realms.','A crown does not cease to be a crown when its lands diminish.','Our realm commands a considerable domain.','The worth of a crown is not measured by acreage.','You stand before the Crown. State your business.'],
 10:['The stone stands against invaders.','Our stronghold welcomes its ally.','The pact is a foundation for its remaining seasons.','Honest trade is a sound foundation.','Our walls have weathered worse.','Our holdings rest on solid foundations.','Small fortresses need not be weak.','Our doors are open to a fair audience.'],
 11:['You will find no welcome in the cinders.','Our fires burn for the same cause today.','Our accord has its stated seasons.','Send your goods through the heat in peace.','From ashes we can rise again.','Our flames spread across a wide realm.','A small ember remains a fire.','Speak before the forge grows cold.'],
 12:['The ash will remember your challenge.','We receive you as a friend of our banners.','Our agreement has its remaining seasons.','There is profit in a safe crossing.','We have lived through lean seasons before.','Our island holdings stand firm.','Few shores can still defend their tides.','What word comes from beyond the sea?'],
 13:['You have chosen to bring steel into the bargain.','Let us see what our alliance makes possible.','We both know how long this pact lasts.','A profitable road is worth keeping open.','Rich veins remain beneath shallow ground.','We hold more ground than you may suppose.','A clever bargain need not come from a large estate.','There is always room for a worthwhile conversation.'],
 14:['You will have to reckon with us.','Stand with us and we will speak as allies.','We will count out the pact as agreed.','A fair trade earns respect.','We do not give up when things get hard.','Our house has considerable ground to defend.','Numbers are only part of the fight.','Say what you mean. I prefer it that way.']
};
const el=(tag,cls,words)=>{let q=document.createElement(tag);if(cls)q.className=cls;if(words!=null)q.textContent=words;return q};
const drawer=()=>document.getElementById('campaignDrawer'),panel=()=>document.getElementById('panel'),room=()=>document.querySelector('.rivalCourtScene');
const here=()=>!drawer().hidden&&!panel().hidden&&typeof tab!=='undefined'&&tab==='Diplomacy';
const living=()=>Array.from({length:NEUTRAL-1},(_,i)=>i+1).filter(h=>S.p.some(p=>p.owner===h));
let selected=null;
function button(cls,words,act){let q=el('button',cls,words);q.type='button';q.onclick=act;return q}
function actualSeat(h){
 const id=actualHouseId(h),layout=S.startLayoutVersion;
 const seat=id===10?(eastStoneLayout(layout)?10:194):id===11?(charWestLayout(layout)?CHAR_WEST_SEAT:179):id===12?ASHBORNE_SEAT:id===13?veinSeatNow():id===14?shadeSeatNow():id===6&&dragonSouthLayout(layout)?DRAGON_SOUTH_SEAT:id===3&&frostSouthLayout(layout)?194:id===2&&eastStoneLayout(layout)?(frostSouthLayout(layout)?15:194):id*5;
 if(S.p[seat]?.owner===h)return seat;
 return S.p.map((p,i)=>p.owner===h?i:-1).filter(i=>i>=0).sort((a,b)=>(S.p[b].b[0]||0)-(S.p[a].b[0]||0)||Number(isCapital(b))-Number(isCapital(a))||a-b)[0]??-1;
}
function level(h){return Math.max(1,Math.min(6,S.p[actualSeat(h)]?.b?.[0]||1))}
function available(l){return !!l&&!(l.capturedUntil>S.turn)&&!(l.recoverUntil>S.turn)&&!l.recoveryContingentPending&&!prisonersFrom(l.house).some(q=>q.kind==='lord'&&(q.id===l.id||q.name===l.name))}
function rulerHere(l,seat){return available(l)&&rivalLordHome(l)===seat}
function audience(h){
 const roster=rivalLordsOf(h),ruler=roster[0],seated=rulerHere(ruler,actualSeat(h));
 const sides=roster.slice(1).filter(available).slice(0,2);
 return {ruler,seated,sides,speaker:seated?ruler:sides[0]||null}
}
function line(h){
 const id=actualHouseId(h),v=voices[id],rel=S.relations[h],pact=Math.max(0,(S.pacts[h]||0)-S.turn),mine=S.p.filter(p=>p.owner===0).length,theirs=S.p.filter(p=>p.owner===h).length;
 if(rel==='War')return v[0];if(rel==='Alliance')return v[1];
 if(pact)return v[2]+' '+pact+' season'+(pact===1?'':'s')+' remaining.';
 if(S.trade[h])return v[3];
 if(theirs*1.5<(S.housePeaks?.[h]||theirs))return v[4];
 return theirs>mine?v[5]:theirs<mine?v[6]:v[7]
}
function listRow(h){return [...panel().querySelectorAll(':scope > .line')].find(r=>r.querySelector('button[onclick^="diplomacyAction('+h+',"]'))}
function clearImages(r){if(!r)return;for(const i of r.querySelectorAll('img')){i.onload=i.onerror=null;i.removeAttribute('src')}r.remove()}
function clear(){const r=room();if(r)clearImages(r);panel()?.classList.remove('hasRivalCourt');drawer()?.classList.remove('overRivalCourt');const t=document.getElementById('drawerTitle');if(t?.dataset.rcWas!=null){if(t.textContent==='Rival courts')t.textContent=t.dataset.rcWas;delete t.dataset.rcWas}selected=null}
function leave(){let d=drawer();clear();install();d.scrollTop=0;panel()?.querySelector('.rivalCourtDoor')?.focus({preventScroll:true})}
function crest(h){let i=el('img','rcCrest');i.alt='';i.draggable=false;i.src=houseHeraldryImage(h);return i}
function addPicture(r,stage,path){
 let i=el('img','rcBackdrop');i.alt='';i.draggable=false;i.decoding='async';i.onload=()=>{if(r.isConnected)r.dataset.ready='1'};i.onerror=()=>{if(r.isConnected)leave()};i.src=BASE+path+VERSION;stage.append(i);
}
function actor(r,stage,src,coords,l,side,portrait=false){
 const i=el('img','rcActor'+(portrait?' rcPortrait':''));i.alt=l.name;i.draggable=false;i.decoding='async';i.dataset.slot=l.slot;i.dataset.name=l.name;i.dataset.side=side;i.style.cssText='left:'+coords.x*100+'%;top:'+coords.y*100+'%;width:'+coords.w*100+'%;height:'+coords.h*100+'%';i.onerror=()=>{if(r.isConnected)leave()};i.src=src;stage.append(i)
}
function draw(r,h){
 const id=actualHouseId(h),lv=level(h),t=Math.ceil(lv/2),a=audience(h),stage=el('div','rcStage');
 r.dataset.house=h;r.dataset.canonical=id;r.dataset.level=lv;r.dataset.tier=t;r.dataset.relation=S.relations[h]||'Neutral';r.dataset.ruler=a.seated?'present':'away';r.dataset.speaker=a.speaker?.name||'';
 if(native[id]){
  stage.classList.add('rcNative');addPicture(r,stage,'court-'+id+'-'+t+'.webp');
  if(a.seated)actor(r,stage,BASE+'ruler-'+id+'-0.webp'+VERSION,native[id][0],a.ruler,'throne');
  a.sides.forEach((l,i)=>{let c=native[id][l.slot];if(!c)return;actor(r,stage,BASE+'ruler-'+id+'-'+l.slot+'.webp'+VERSION,{...c,x:i?c.right:c.x},l,i?'right':'left')});
 }else if(existingHalls.includes(id)&&hall[id]){
  stage.classList.add('rcHall');addPicture(r,stage,'hall-'+id+'-'+lv+'.webp');
  const artSlot=l=>id===0?([0,1,3,2][l.slot]):l.slot;
  const add=(l,side)=>{let i=artSlot(l),c=hall[id][i];if(!c)return;let [x,y,w,ht]=c;
   if(!l.slot)y+=([0,.0196,.0196,.0098,0,-.0098,-.0197][lv]||0);
   else{x=side==='right'?.58-w*.5:.39-w*.5;}
   // The panoramic council hall becomes an audience crop, retaining its own throne and crest.
   actor(r,stage,BASE+'lord-'+id+'-'+i+'.webp'+VERSION,{x:(x-.225)/.55,y:(y-.15)/.85,w:w/.55,h:ht/.85},l,side)
  };
  if(a.seated)add(a.ruler,'throne');a.sides.forEach((l,i)=>add(l,i?'right':'left'));
 }else{
  // S2 has not been drawn (and a future incomplete hall set can also use this reception).
  // These audiences still work, with the exact existing lord portraits or native cutouts,
  // while honestly showing a temporary reception (no invented or substituted ruler).
  stage.classList.add('rcPending');
  const seal=crest(h);seal.className='rcPendingSeal';stage.append(seal,el('div','rcPendingDais'));
  const add=(l,side)=>{let idSlot=id===0?([0,1,3,2][l.slot]):l.slot,nativeCut=!!hall[id],src=nativeCut?BASE+'lord-'+id+'-'+idSlot+'.webp'+VERSION:rivalLordArtFor(l,true),x=side==='throne'?.39:side==='left'?.09:.70;
   actor(r,stage,src,{x,y:side==='throne'?.29:.40,w:.21,h:nativeCut?.55:.32},l,side,!nativeCut)};
  if(a.seated)add(a.ruler,'throne');a.sides.forEach((l,i)=>add(l,i?'right':'left'));
  stage.append(el('small','rcPendingNote','Reception hall · dedicated court artwork pending'));r.dataset.ready='1'
 }
 stage.append(el('div','rcMood'));
 if(id===3&&native[id]&&a.seated)stage.append(el('div','rcBreath'));
 const caption=el('div','rcStageCaption');caption.append(el('strong','',a.seated?a.ruler.name:(a.speaker?a.speaker.name+' · speaking for the house':'The throne stands empty')),el('small','',a.seated?'Ruler of House '+houses[h]:a.speaker?'Ruler absent · House '+houses[h]:'No lord is available to receive you'));
 r.append(stage,caption);
 let words=el('div','rcSpeech');words.append(el('span','rcQuoteMark','“'),el('p','',a.speaker?line(h):'No audience is available. You may still send a diplomatic message.'));r.append(words)
}
function actions(r,h){
 let row=listRow(h),details=el('div','rcDetails'),summary=el('div','rcTreaties');
 const p=row?.querySelector('p.muted');summary.textContent=p?.textContent||'';details.append(summary);
 const intel=row?.querySelector('.kingdomIntel')||[...(row?.querySelectorAll(':scope > p.muted')||[])][1];if(intel){let copy=intel.cloneNode(true);copy.classList.add('rcIntel');details.append(copy)}
 let controls=el('div','rcActions');
 for(const b of row?.querySelectorAll('.tabs button')||[]){
  const id=b.getAttribute('onclick').match(/diplomacyAction\(\d+,'([^']+)'\)/)?.[1];if(!id)continue;
  const q=button('rcAction',b.textContent,()=>{const src=listRow(h)?.querySelector('button[onclick="diplomacyAction('+h+',\''+id+'\')"]');src?.click()});
  q.dataset.action=id;q.disabled=b.disabled;controls.append(q)
 }details.append(controls);r.append(details)
}
function build(h,{keepScroll=false}={}){
 if(!here()||!living().includes(h))return false;
 const old=room(),top=drawer().scrollTop;if(old)clearImages(old);selected=h;const r=el('section','rivalCourtScene');r.setAttribute('aria-label','Visit House '+houses[h]+' court');r.style.setProperty('--rcHouse',colors[h]);
 const all=living(),idx=all.indexOf(h),nav=el('div','rcNav');
 const left=button('rcPrev','‹',()=>build(all[(idx+all.length-1)%all.length]));left.setAttribute('aria-label','Previous court');
 const right=button('rcNext','›',()=>build(all[(idx+1)%all.length]));right.setAttribute('aria-label','Next court');
 const sel=el('select','rcSelect');sel.setAttribute('aria-label','Choose a living rival house');
 all.forEach(i=>{const o=el('option','', 'House '+houses[i]);o.value=i;o.selected=i===h;sel.append(o)});sel.onchange=()=>build(+sel.value);
 nav.append(left,sel,right);r.append(nav);
 const heading=el('div','rcHeading'),text=el('div');text.append(el('strong','','House '+houses[h]),el('small','',S.relations[h]+' · Castle level '+level(h)+' · '+(S.p[actualSeat(h)]?.name||'Court')));heading.append(crest(h),text);r.append(heading);
 let x=null,y=null;r.addEventListener('touchstart',e=>{if(e.target.closest('button,select'))return;x=e.changedTouches[0].clientX;y=e.changedTouches[0].clientY},{passive:true});
 r.addEventListener('touchend',e=>{if(x===null)return;let dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;x=y=null;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.5)build(all[(idx+(dx<0?1:-1)+all.length)%all.length])},{passive:true});
 draw(r,h);actions(r,h);const back=button('rcBack','Back to diplomacy',leave);r.append(back);
 // Leave the real buttons in place, hidden visually and removed from keyboard tab order by display:none.
 panel().prepend(r);panel().classList.add('hasRivalCourt');drawer().classList.add('overRivalCourt');
 // The preview is not kept resident underneath the room.
 panel().querySelector('.rivalCourtDoor')?.style.removeProperty('background-image');
 const title=document.getElementById('drawerTitle');if(title.textContent!=='Rival courts'){title.dataset.rcWas=title.textContent;title.textContent='Rival courts'}
 drawer().scrollTop=keepScroll?top:0;return true
}
function open(h){let a=living();if(!a.length)return false;const first=a.find(i=>native[actualHouseId(i)])??a.find(i=>existingHalls.includes(actualHouseId(i)))??a[0];return build(a.includes(h)?h:first)}
function install(){
 if(!here())return;
 const p=panel(),a=living();if(!p.querySelector('.rivalCourtDoor')){
  const b=button('throneDoor rivalCourtDoor','',()=>open());b.disabled=!a.length;
  if(a.length)b.style.setProperty('background-image','linear-gradient(90deg,#171320f2 0,#171320b8 53%,#17132033 100%),url("'+BASE+'court-door.webp'+VERSION+'")','important');
  const words=el('span');words.append(el('strong','','Visit the courts'),el('small','',a.length?a.length+' living rival houses · receive an audience':'No rival house holds land'));b.append(words,el('span','royalChevron','›'));
  const first=listRow(1)||p.querySelector(':scope > .line');if(first)first.before(b);else p.append(b)
 }
 const door=p.querySelector('.rivalCourtDoor');if(door&&a.length&&!room())door.style.setProperty('background-image','linear-gradient(90deg,#171320f2 0,#171320b8 53%,#17132033 100%),url("'+BASE+'court-door.webp'+VERSION+'")','important');
 for(const h of a){const row=listRow(h),im=row?.querySelector('.houseHeading img');if(!im||im.closest('button'))continue;
   const b=button('rcCrestDoor','',()=>open(h));b.setAttribute('aria-label','Visit House '+houses[h]+' court');im.replaceWith(b);b.append(im)
 }
}
const wrap=(name,fn)=>{const f=globalThis[name];if(typeof f==='function')globalThis[name]=function(...a){return fn.call(this,f,a)}};
wrap('render',function(f,a){
 const h=selected,top=drawer().scrollTop,r=room();if(r)clearImages(r);const result=f.apply(this,a);if(h!=null&&here()&&living().includes(h)){selected=h;install();build(h);drawer().scrollTop=top}
 else {clear();install()}return result
});
for(const name of ['closePanel','openPanel','openRoyalPanel','openExtra','openRealmMenu'])wrap(name,function(f,a){clear();const result=f.apply(this,a);install();return result});
drawer().querySelector('.drawerTop')?.addEventListener('click',e=>{
 if(room()&&e.target.closest('button')?.matches('.drawerTop>button:last-of-type')){e.stopImmediatePropagation();e.preventDefault();leave()}
},true);
install();
globalThis.hmRivalCourts={open,leave,room,living,level,actualSeat,audience,line};
})();

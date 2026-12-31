// Extra audience scene. Diplomacy remains the source of all data and commands.
// Native rooms / independently removable game-lord cutouts are baked by tools/scene-art/courts.
(()=>{
'use strict';
const BASE=document.currentScript.src.replace(/[^/]*$/,''),VERSION=new URL(document.currentScript.src).search;
const native=/*@courts*/{"3":{"0":{"x":0.36472,"y":0.38922,"w":0.2655,"h":0.24933,"right":0.68859},"1":{"x":0.06763,"y":0.45296,"w":0.19939,"h":0.22312,"right":0.71537},"2":{"x":0.08442,"y":0.4202,"w":0.19592,"h":0.26168,"right":0.73215},"3":{"x":0.08236,"y":0.41425,"w":0.19611,"h":0.26905,"right":0.7301}},"8":{"0":{"x":0.3714,"y":0.39994,"w":0.2587,"h":0.23893,"right":0.69527},"1":{"x":0.10174,"y":0.42792,"w":0.15887,"h":0.24787,"right":0.74948},"2":{"x":0.07409,"y":0.43003,"w":0.21321,"h":0.25285,"right":0.72183},"3":{"x":0.09626,"y":0.39734,"w":0.16645,"h":0.28506,"right":0.744}},"9":{"0":{"x":0.35994,"y":0.39035,"w":0.26575,"h":0.24871,"right":0.68381},"1":{"x":0.08719,"y":0.37342,"w":0.18613,"h":0.31039,"right":0.73492},"2":{"x":0.0741,"y":0.38566,"w":0.21545,"h":0.29825,"right":0.72184},"3":{"x":0.07044,"y":0.44301,"w":0.20289,"h":0.23838,"right":0.71817}},"1":{"0":{"x":0.37438,"y":0.38631,"w":0.25221,"h":0.25174,"right":0.69825},"1":{"x":0.08618,"y":0.39778,"w":0.1863,"h":0.28509,"right":0.73392},"2":{"x":0.06613,"y":0.41966,"w":0.21472,"h":0.26277,"right":0.71387},"3":{"x":0.07745,"y":0.43391,"w":0.19351,"h":0.24913,"right":0.72519}},"2":{"0":{"x":0.35984,"y":0.3542,"w":0.26203,"h":0.28407,"right":0.68371},"1":{"x":0.06404,"y":0.45633,"w":0.20577,"h":0.21968,"right":0.71178},"2":{"x":0.07848,"y":0.42927,"w":0.19264,"h":0.25412,"right":0.72621},"3":{"x":0.08529,"y":0.42129,"w":0.19386,"h":0.26051,"right":0.73302}},"4":{"0":{"x":0.3799,"y":0.38296,"w":0.23737,"h":0.25492,"right":0.70377},"1":{"x":0.08805,"y":0.45506,"w":0.18786,"h":0.22111,"right":0.73579},"2":{"x":0.08128,"y":0.41552,"w":0.19284,"h":0.26614,"right":0.72902},"3":{"x":0.08407,"y":0.3868,"w":0.18831,"h":0.29672,"right":0.73181}},"5":{"0":{"x":0.36255,"y":0.34877,"w":0.25596,"h":0.28985,"right":0.68642},"1":{"x":0.0877,"y":0.36147,"w":0.18314,"h":0.32254,"right":0.73543},"2":{"x":0.06236,"y":0.43374,"w":0.2208,"h":0.24831,"right":0.7101},"3":{"x":0.09717,"y":0.41033,"w":0.16665,"h":0.27247,"right":0.74491}},"6":{"0":{"x":0.35985,"y":0.39547,"w":0.26882,"h":0.24356,"right":0.68372},"1":{"x":0.09204,"y":0.40326,"w":0.17784,"h":0.27255,"right":0.73978},"2":{"x":0.08227,"y":0.3712,"w":0.19706,"h":0.31283,"right":0.73001},"3":{"x":0.07097,"y":0.45376,"w":0.20327,"h":0.2273,"right":0.7187}},"7":{"0":{"x":0.38328,"y":0.34844,"w":0.2301,"h":0.27206,"right":0.70715},"1":{"x":0.10171,"y":0.45606,"w":0.15365,"h":0.21933,"right":0.74944},"2":{"x":0.08716,"y":0.39755,"w":0.18625,"h":0.28633,"right":0.7349},"3":{"x":0.0782,"y":0.44287,"w":0.20461,"h":0.2394,"right":0.72594}},"15":{"0":{"x":0.32687,"y":0.3965,"w":0.2843,"h":0.24118,"right":0.32687,"model":"chase","scale":1.16},"1":{"x":0.06646,"y":0.42715,"w":0.20214,"h":0.24955,"right":0.7142,"model":"martha","scale":0.98},"2":{"x":0.07232,"y":0.46685,"w":0.186,"h":0.20679,"right":0.72005,"model":"charlie","scale":0.98},"3":{"x":0.01709,"y":0.47314,"w":0.36118,"h":0.19596,"right":0.61667,"model":"ava","scale":0.7938}}};
const hall=/*@halls*/{"0":[[0.4756,0.4773,0.049,0.1276],[0.3905,0.675,0.0546,0.1931],[0.5793,0.5639,0.0514,0.1536],[0.3542,0.5906,0.0657,0.1342]],"10":[[0.4794,0.4899,0.0389,0.1138],[0.3855,0.689,0.0539,0.1735],[0.574,0.5327,0.0657,0.189],[0.3631,0.5459,0.0575,0.1791]],"11":[[0.4789,0.5017,0.0401,0.1021],[0.365,0.5741,0.094,0.3054],[0.578,0.5771,0.0539,0.137],[0.3631,0.5414,0.0576,0.1837]],"12":[[0.4821,0.4974,0.0425,0.1067],[0.3796,0.6434,0.0699,0.2308],[0.5787,0.5663,0.0539,0.1526],[0.3663,0.5739,0.0475,0.1454]],"13":[[0.4815,0.5002,0.0372,0.1034],[0.385,0.6866,0.0548,0.176],[0.562,0.5328,0.0693,0.1848],[0.3642,0.566,0.0555,0.1586]],"14":[[0.4815,0.4959,0.0397,0.1083],[0.382,0.6291,0.065,0.2434],[0.5819,0.5692,0.0478,0.1476],[0.3573,0.5188,0.0738,0.2118]]};
const RATIO=1080/1900;
const reused=/*@reused*/{"0":[[0.4130634,0.2983544,0.1740733,0.5104],[0.4130634,0.2983544,0.1740733,0.5104],[0.4130634,0.2885544,0.1740733,0.5104],[0.4130634,0.2787544,0.1740733,0.5104],[0.4130634,0.2689544,0.1740733,0.5104],[0.4130634,0.2590544,0.1740733,0.5104]],"10":[[0.4212264,0.3324272,0.1552472,0.4552],[0.4212264,0.3324272,0.1552472,0.4552],[0.4212264,0.3226272,0.1552472,0.4552],[0.4212264,0.3128272,0.1552472,0.4552],[0.4212264,0.3030272,0.1552472,0.4552],[0.4212264,0.2931272,0.1552472,0.4552]],"11":[[0.4293071,0.3624324,0.1392859,0.4084],[0.4293071,0.3624324,0.1392859,0.4084],[0.4293071,0.3526324,0.1392859,0.4084],[0.4293071,0.3428324,0.1392859,0.4084],[0.4293071,0.3330324,0.1392859,0.4084],[0.4293071,0.3231324,0.1392859,0.4084]],"12":[[0.4305694,0.3509748,0.1455613,0.4268],[0.4305694,0.3509748,0.1455613,0.4268],[0.4305694,0.3411748,0.1455613,0.4268],[0.4305694,0.3313748,0.1455613,0.4268],[0.4305694,0.3215748,0.1455613,0.4268],[0.4305694,0.3116748,0.1455613,0.4268]],"13":[[0.4295703,0.3589096,0.1410594,0.4136],[0.4295703,0.3589096,0.1410594,0.4136],[0.4295703,0.3491096,0.1410594,0.4136],[0.4295703,0.3393096,0.1410594,0.4136],[0.4295703,0.3295096,0.1410594,0.4136],[0.4295703,0.3196096,0.1410594,0.4136]],"14":[[0.427478,0.3469852,0.147744,0.4332],[0.427478,0.3469852,0.147744,0.4332],[0.427478,0.3371852,0.147744,0.4332],[0.427478,0.3273852,0.147744,0.4332],[0.427478,0.3175852,0.147744,0.4332],[0.427478,0.3076852,0.147744,0.4332]]}; // portrait crops of the six existing throne rooms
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
 15:['The marsh will not welcome your armies.','Let our banners fly together over the waters.','We will keep the seasons of our pact.','Safe crossings and fair trade enrich both realms.','A diamond does not break so easily.','Our stronghold rises above a wide marsh.','Even a narrow channel may defend a realm.','The waters are still. Tell me why you have come.'],
 14:['You will have to reckon with us.','Stand with us and we will speak as allies.','We will count out the pact as agreed.','A fair trade earns respect.','We do not give up when things get hard.','Our house has considerable ground to defend.','Numbers are only part of the fight.','Say what you mean. I prefer it that way.']
};
const el=(tag,cls,words)=>{let q=document.createElement(tag);if(cls)q.className=cls;if(words!=null)q.textContent=words;return q};
const drawer=()=>document.getElementById('campaignDrawer'),panel=()=>document.getElementById('panel'),room=()=>document.querySelector('.rivalCourtScene');
const here=()=>!drawer().hidden&&!panel().hidden&&typeof tab!=='undefined'&&tab==='Diplomacy';
const living=()=>Array.from({length:NEUTRAL-1},(_,i)=>i+1).filter(h=>S.p.some(p=>p.owner===h));
const visitable=()=>living().filter(h=>native[actualHouseId(h)]||existingHalls.includes(actualHouseId(h)));
let selected=null;
function button(cls,words,act){let q=el('button',cls,words);q.type='button';q.onclick=act;return q}
function actualSeat(h){
 const id=actualHouseId(h),layout=S.startLayoutVersion;
 const seat=id===10?(eastStoneLayout(layout)?10:194):id===11?(charWestLayout(layout)?CHAR_WEST_SEAT:179):id===12?ASHBORNE_SEAT:id===13?veinSeatNow():id===14?shadeSeatNow():id===15?DIAMOND_SEAT:id===6&&dragonSouthLayout(layout)?DRAGON_SOUTH_SEAT:id===3&&frostSouthLayout(layout)?194:id===2&&eastStoneLayout(layout)?(frostSouthLayout(layout)?15:194):id*5;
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
function clearImages(r){if(!r)return;r.rcResize?.disconnect();for(const i of r.querySelectorAll('img')){i.onload=i.onerror=null;i.removeAttribute('src')}r.remove()}
function clear(){const r=room();if(r)clearImages(r);panel()?.classList.remove('hasRivalCourt');drawer()?.classList.remove('overRivalCourt');const t=document.getElementById('drawerTitle');if(t?.dataset.rcWas!=null){if(t.textContent==='Rival courts')t.textContent=t.dataset.rcWas;delete t.dataset.rcWas}selected=null}
function leave(){let d=drawer();clear();install();d.scrollTop=0;panel()?.querySelector('.rivalCourtDoor')?.focus({preventScroll:true})}
function crest(h){let i=el('img','rcCrest');i.alt='';i.draggable=false;i.src=houseHeraldryImage(h);return i}
function addPicture(r,stage,path){
 let i=el('img','rcBackdrop');i.alt='';i.draggable=false;i.decoding='async';i.onload=()=>{if(r.isConnected)r.dataset.ready='1'};i.onerror=()=>{if(r.isConnected)leave()};i.src=BASE+path+VERSION;stage.append(i);
}
function actor(r,stage,src,coords,l,side){
 const i=el('img','rcActor');i.alt=l.name;i.draggable=false;i.decoding='async';i.dataset.anchorX=coords.x;i.dataset.slot=l.slot;i.dataset.name=l.name;i.dataset.side=side;i.style.cssText='left:'+coords.x*100+'%;top:'+coords.y*100+'%;width:'+coords.w*100+'%;height:'+coords.h*100+'%';i.onerror=()=>{if(r.isConnected)leave()};i.src=src;stage.append(i);
 if(+r.dataset.canonical===7){const reflected=el('img','rcReflection');reflected.alt='';reflected.setAttribute('aria-hidden','true');reflected.draggable=false;reflected.decoding='async';reflected.dataset.reflectSlot=l.slot;reflected.style.cssText='left:'+coords.x*100+'%;top:'+(coords.y+coords.h+(side==='throne'?.037:.005))*100+'%;width:'+coords.w*100+'%;height:'+coords.h*.93*100+'%';reflected.src=src;stage.append(reflected)}
}
function draw(r,h){
 const id=actualHouseId(h),lv=level(h),t=Math.ceil(lv/2),a=audience(h),stage=el('div','rcStage');
 r.dataset.house=h;r.dataset.canonical=id;r.dataset.level=lv;r.dataset.tier=t;r.dataset.relation=S.relations[h]||'Neutral';r.dataset.ruler=a.seated?'present':'away';r.dataset.speaker=a.speaker?.name||'';
 if(native[id]){
  stage.classList.add('rcNative');addPicture(r,stage,'court-'+id+'-'+t+'.webp');
  if(a.seated)actor(r,stage,BASE+'ruler-'+id+'-0.webp'+VERSION,native[id][0],a.ruler,'throne');
  a.sides.forEach((l,i)=>{let c=native[id][l.slot];if(!c)return;actor(r,stage,BASE+'ruler-'+id+'-'+l.slot+'.webp'+VERSION,{...c,x:i?c.right:c.x},l,i?'right':'left')});
 }else if(existingHalls.includes(id)&&hall[id]){
  stage.classList.add('rcHall');addPicture(r,stage,'court-hall-'+id+'-'+lv+'.webp');
  const artSlot=l=>id===0?([0,1,3,2][l.slot]):l.slot, crop=reused[id][lv-1];
  const add=(l,side)=>{let i=artSlot(l),c=hall[id][i];if(!c)return;let [x,y,w,ht]=c;
   let coords;
   if(!l.slot){y+=([0,.0196,.0196,.0098,0,-.0098,-.0197][lv]||0);coords={x:(x-crop[0])/crop[2],y:(y-crop[1])/crop[3],w:w/crop[2],h:ht/crop[3]}}
   else { // Stand the original standing pose beside the audience throne; preserve its aspect.
    const proportion=(w/ht)/(RATIO/(1980/1188)),height=Math.min(.285,.31/proportion),width=height*proportion;
    coords={x:(side==='right'?.795:.205)-width*.5,y:.65-height,w:width,h:height};
   }
   actor(r,stage,BASE+'lord-'+id+'-'+i+'.webp'+VERSION,coords,l,side);
  };
  if(a.seated)add(a.ruler,'throne');a.sides.forEach((l,i)=>add(l,i?'right':'left'));
 }
 stage.append(el('div','rcMood'));
 if(id===3&&native[id]&&a.seated){let c=native[id][0],b=el('div','rcBreath');b.style.left=(c.x+c.w*.46)*100+'%';b.style.top=(c.y+c.h*.15)*100+'%';stage.append(b)}
 const caption=el('div','rcStageCaption');caption.append(el('strong','',a.seated?a.ruler.name:(a.speaker?a.speaker.name+' · speaking for the house':'The throne stands empty')),el('small','',a.seated?'Ruler of House '+houses[h]:a.speaker?'Ruler absent · House '+houses[h]:'No lord is available to receive you'));
 const foot=el('div','rcFoot');r.append(stage,foot);foot.append(caption);
 let words=el('div','rcSpeech');words.append(el('span','rcQuoteMark','“'),el('p','',a.speaker?line(h):'No audience is available. You may still send a diplomatic message.'));foot.append(words)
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
 }controls.append(button('rcBack','Back to diplomacy',leave));details.append(controls);r.querySelector('.rcFoot').append(details)
}
// Full-height portrait picture, cropped (not stretched) to the phone. Keep the
// seated ruler's entire layer above the controls even on shorter phones.
function fit(r){
 const d=drawer(),stage=r.querySelector('.rcStage'),head=d.querySelector('.drawerTop'),w=r.clientWidth,h=r.clientHeight;
 if(!w||!h)return;
 r.style.setProperty('--rcTop',(head?.getBoundingClientRect().height||44)+'px');
 const aw=Math.max(w,h*RATIO),ah=aw/RATIO;
 let top=(h-ah)*.42;
 const f=r.querySelector('.rcFoot');r.style.setProperty('--rcFootHeight',(f?.offsetHeight||190)+'px');const a=stage.querySelector('.rcActor[data-slot="0"]');
 if(f&&a){const bottom=(parseFloat(a.style.top)+parseFloat(a.style.height))/100*ah;top=Math.max(h-ah,Math.min(top,h-f.offsetHeight-bottom-5))}
 const left=(w-aw)/2,clip=-left/aw;
 // On the taller phones the portrait is a little wider than the screen.
 // Keep each attendant's existing pose and height, moving only the lateral
 // anchor the few pixels needed to keep their weapon and shoulders visible.
 for(const i of stage.querySelectorAll('.rcActor')){let x=+i.dataset.anchorX,iw=parseFloat(i.style.width)/100;if(i.dataset.side!=='throne')x=Math.max(clip+.008,Math.min(1-clip-iw-.008,x));i.style.left=x*100+'%';const reflection=stage.querySelector('.rcReflection[data-reflect-slot="'+i.dataset.slot+'"]');if(reflection)reflection.style.left=i.style.left}
 stage.style.width=aw+'px';stage.style.height=ah+'px';stage.style.left=left+'px';stage.style.top=top+'px';
}
function build(h){
 if(!here()||!visitable().includes(h))return false;
 const old=room();if(old)clearImages(old);selected=h;const r=el('section','rivalCourtScene');r.setAttribute('aria-label','Visit House '+houses[h]+' court');r.style.setProperty('--rcHouse',colors[h]);
 const all=visitable(),idx=all.indexOf(h),nav=el('div','rcNav');
 const left=button('rcPrev','‹',()=>build(all[(idx+all.length-1)%all.length]));left.setAttribute('aria-label','Previous court');
 const right=button('rcNext','›',()=>build(all[(idx+1)%all.length]));right.setAttribute('aria-label','Next court');
 const sel=el('select','rcSelect');sel.setAttribute('aria-label','Choose a rival court');
 all.forEach(i=>{const o=el('option','', 'House '+houses[i]);o.value=i;o.selected=i===h;sel.append(o)});sel.onchange=()=>build(+sel.value);
 nav.append(left,sel,right);r.append(nav);
 const heading=el('div','rcHeading'),text=el('div');text.append(el('strong','','House '+houses[h]),el('small','',S.relations[h]+' · Castle level '+level(h)+' · '+(S.p[actualSeat(h)]?.name||'Court')));heading.append(crest(h),text);r.append(heading);
 let x=null,y=null;r.addEventListener('touchstart',e=>{if(e.target.closest('button,select'))return;x=e.changedTouches[0].clientX;y=e.changedTouches[0].clientY},{passive:true});
 r.addEventListener('touchend',e=>{if(x===null)return;let dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;x=y=null;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.5)build(all[(idx+(dx<0?1:-1)+all.length)%all.length])},{passive:true});
 draw(r,h);actions(r,h);
 // Leave the real buttons in place, hidden visually and removed from keyboard tab order by display:none.
 panel().prepend(r);panel().classList.add('hasRivalCourt');drawer().classList.add('overRivalCourt');
 // The preview is not kept resident underneath the room.
 panel().querySelector('.rivalCourtDoor')?.style.removeProperty('background-image');
 const title=document.getElementById('drawerTitle');if(title.textContent!=='Rival courts'){title.dataset.rcWas=title.textContent;title.textContent='Rival courts'}
 drawer().scrollTop=0;fit(r);r.rcResize=new ResizeObserver(()=>{if(r.isConnected)fit(r)});r.rcResize.observe(drawer());r.rcResize.observe(r.querySelector('.rcFoot'));return true
}
function open(h){let a=visitable();if(!a.length||h!=null&&!a.includes(h))return false;const first=a.find(i=>native[actualHouseId(i)])??a[0];return build(h??first)}
function install(){
 if(!here())return;
 const p=panel(),a=visitable();if(!p.querySelector('.rivalCourtDoor')){
  const b=button('throneDoor rivalCourtDoor','',()=>open());b.disabled=!a.length;
  if(a.length)b.style.setProperty('background-image','linear-gradient(90deg,#171320f2 0,#171320b8 53%,#17132033 100%),url("'+BASE+'court-door.webp'+VERSION+'")','important');
  const words=el('span');words.append(el('strong','','Visit the courts'),el('small','',a.length?a.length+' rival courts · receive an audience':'No court is open'));b.append(words,el('span','royalChevron','›'));
  const first=listRow(1)||p.querySelector(':scope > .line');if(first)first.before(b);else p.append(b)
 }
 const door=p.querySelector('.rivalCourtDoor');if(door&&a.length&&!room())door.style.setProperty('background-image','linear-gradient(90deg,#171320f2 0,#171320b8 53%,#17132033 100%),url("'+BASE+'court-door.webp'+VERSION+'")','important');
 for(const h of a){const row=listRow(h),im=row?.querySelector('.houseHeading img');if(!im||im.closest('button'))continue;
   const b=button('rcCrestDoor','',()=>open(h));b.setAttribute('aria-label','Visit House '+houses[h]+' court');im.replaceWith(b);b.append(im)
 }
}
const wrap=(name,fn)=>{const f=globalThis[name];if(typeof f==='function')globalThis[name]=function(...a){return fn.call(this,f,a)}};
wrap('render',function(f,a){
 const h=selected,r=room();if(r)clearImages(r);const result=f.apply(this,a);if(h!=null&&here()&&visitable().includes(h)){selected=h;install();build(h);drawer().scrollTop=0}
 else {clear();install()}return result
});
for(const name of ['closePanel','openPanel','openRoyalPanel','openExtra','openRealmMenu'])wrap(name,function(f,a){clear();const result=f.apply(this,a);install();return result});
drawer().querySelector('.drawerTop')?.addEventListener('click',e=>{
 if(room()&&e.target.closest('button')?.matches('.drawerTop>button:last-of-type')){e.stopImmediatePropagation();e.preventDefault();leave()}
},true);
install();
globalThis.hmRivalCourts={open,leave,room,living,visitable,level,actualSeat,audience,line};
})();

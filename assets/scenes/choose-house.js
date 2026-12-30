// Meet the houses: each house's four lords before their own castle. Swipe through them, or tap a crest.
// The list of houses stays as it is, with one new button that opens this. Its buttons press the list's own buttons, so saves, warnings and
// difficulty work exactly as they always have, and leaving leads back to the list. The pictures come from tools/scene-art/choose_house.py.
(()=>{
 'use strict';
 const BASE=document.currentScript.src.replace(/[^/]*$/,''),VERSION=new URL(document.currentScript.src).search,RATIO=1000/1720;
 // Where each lord stands: the middle of his feet and the top of his head, as parts of the picture.
 const LORDS=/*@lords*/{"0":[[0.4925,0.9464,0.4927,0.6139],[0.7721,0.8569,0.7684,0.6499],[0.1593,0.8571,0.1645,0.625],[0.325,0.8035,0.327,0.6294]],"10":[[0.4925,0.945,0.4927,0.6126],[0.7719,0.8461,0.7682,0.565],[0.1598,0.8372,0.1649,0.6057],[0.3255,0.7596,0.3275,0.5865]],"11":[[0.4925,0.9454,0.4927,0.613],[0.7719,0.8492,0.7683,0.568],[0.1597,0.8422,0.1648,0.6105],[0.3254,0.7717,0.3274,0.5983]],"12":[[0.4925,0.9473,0.4927,0.6147],[0.7721,0.8582,0.7684,0.6511],[0.1594,0.8543,0.1646,0.6222],[0.3252,0.7931,0.3272,0.6193]],"13":[[0.4925,0.9464,0.4927,0.6139],[0.772,0.8548,0.7684,0.6479],[0.1594,0.8549,0.1646,0.6228],[0.3251,0.8015,0.3271,0.6274]],"14":[[0.4925,0.9445,0.4927,0.6121],[0.7718,0.8424,0.7681,0.6358],[0.16,0.8293,0.1651,0.598],[0.3256,0.756,0.3276,0.5207]],"15":[[0.29,0.62,0.29,0.38],[0.71,0.62,0.71,0.38],[0.29,0.93,0.29,0.69],[0.71,0.93,0.71,0.69]]};
 const WORDS=['Strength','Speed','Skill','Defense','Leadership'];
 let chosen=null,size=null;
 const el=(tag,css,text)=>{const e=document.createElement(tag);if(css)e.className=css;if(text!=null)e.textContent=text;return e};
 const drawer=()=>document.getElementById('campaignDrawer'),extra=()=>document.getElementById('drawerExtra'),hall=()=>document.querySelector('.houseHall');
 // The picture's order is leader, right, left, back.
 const ORDER={0:['Mark','Braxton','Hannah','Reuben'],10:[0,2,1,3]};
 function roster(h){if(h===0)return ORDER[0].map(n=>[n,heroSeeds[n]]);let r=newHouseRoster(h).map(([n,p])=>[n,p.seed]);return h===10?ORDER[10].map(i=>r[i]):r}
 const cardOf=h=>[...extra().querySelectorAll(':scope>.heroCard')].find(c=>c.querySelector('button[onclick^="switchCampaign('+h+',"]'));
 function info(room,lord){
  let h=PLAYABLE_HOUSES[room.dataset.at],card=cardOf(h),box=room.querySelector('.chInfo'),lines=[...card.querySelectorAll('p')];box.replaceChildren();
  room.querySelector('.chName').textContent='House '+canonicalHouseNames[h];
  if(lord){let [name,s]=lord,row=el('p','chStats');box.append(el('p','chLordName',name+' · '+s[0]));WORDS.forEach((w,i)=>{let q=el('span','',w+' ');q.append(el('b','',s[i+1]));row.append(q)});box.append(row)}
  else{box.append(el('p','chDesc',lines[0].textContent),el('p','chProgress',lines[lines.length-1].textContent))}
  room.querySelectorAll('.chLord').forEach(b=>b.setAttribute('aria-pressed',String(!!lord&&b.dataset.name===lord[0]&&b.closest('.chSlide').dataset.house==h)));
  let act=room.querySelector('.chActions');act.replaceChildren(...[...card.querySelectorAll('.tabs button')].map((b,i)=>{let c=el('button',i?'chSecond':'chMain',b.textContent);c.type='button';c.disabled=b.disabled;c.onclick=()=>b.click();return c}));
  room.querySelectorAll('.chCrest').forEach((b,i)=>b.setAttribute('aria-pressed',String(i==room.dataset.at)))}
 // Only the house in view and its two neighbors hold a picture.
 function pictures(room){let at=+room.dataset.at;room.querySelectorAll('.chSlide').forEach((s,i)=>{let img=s.querySelector('img'),near=Math.abs(i-at)<2;if(near&&!img.src)img.src=img.dataset.src;else if(!near&&img.src){img.removeAttribute('src');s.classList.remove('chReady')}})}
 function go(room,i,smooth=true){let strip=room.querySelector('.chStrip');room.dataset.at=i;chosen=PLAYABLE_HOUSES[i];pictures(room);info(room);strip.scrollTo({left:i*strip.clientWidth,behavior:smooth&&!matchMedia('(prefers-reduced-motion:reduce)').matches?'smooth':'instant'})}
 function fit(room){
  let d=drawer(),head=d.querySelector('.drawerTop'),D=d.getBoundingClientRect();room.style.margin='0';let R=room.getBoundingClientRect(),H=head.getBoundingClientRect(),free=R.top-H.bottom<44,up=free?room.offsetTop:0;
  room.style.margin=-Math.max(0,up)+'px '+-(D.left+d.clientLeft+d.clientWidth-R.right)+'px 0 '+-(R.left-D.left-d.clientLeft)+'px';room.classList.toggle('chUnder',free);room.style.setProperty('--chTop',(free?H.height:0)+'px');
  let h=Math.max(520,Math.min(d.clientHeight-(free?0:R.top-D.top),1040));room.style.height=h+'px';let strip=room.querySelector('.chStrip'),w=strip.clientWidth;if(!w)return;
  // The picture fills the space above the panel, and the lords' boots stand just behind the panel's edge.
  let open=h-room.querySelector('.chPanel').offsetHeight+24,pw=Math.max(w,open*RATIO*.98),ph=pw/RATIO,top=Math.max(open-ph,Math.min(0,open-ph*(h<700?.8:.89)));
  for(const a of room.querySelectorAll('.chArt')){if(a.closest('.chSlide').dataset.house==='15'){let size=Math.min(w,Math.max(184,open-94));a.style.cssText='width:'+size+'px;height:'+size+'px;left:'+(w-size)/2+'px;top:56px'}else a.style.cssText='width:'+pw+'px;height:'+ph+'px;left:'+(w-pw)/2+'px;top:'+top+'px'}
  strip.scrollLeft=+room.dataset.at*w;titled()}
 function build(){
  let room=el('div','houseHall'),strip=el('div','chStrip'),panel=el('div','chPanel'),crests=el('div','chCrests');strip.setAttribute('role','group');strip.setAttribute('aria-label','The houses. Swipe left or right.');
  let first=PLAYABLE_HOUSES.indexOf(chosen??S.playerHouse??0);room.dataset.at=Math.max(0,first);
  PLAYABLE_HOUSES.forEach((h,i)=>{
   let s=el('div','chSlide'),art=el('div','chArt'),img=el('img');s.dataset.house=h;img.alt='The lords of House '+canonicalHouseNames[h]+' before their castle';img.draggable=false;img.decoding='async';img.dataset.src=BASE+'house-'+h+'.webp'+VERSION;img.onload=()=>s.classList.add('chReady');img.onerror=()=>{if(img.src&&room.isConnected)clear()};art.append(img);
   roster(h).forEach((lord,k)=>{let p=(LORDS[h]||[])[k];if(!p)return;let b=el('button','chLord'),tall=p[1]-p[3];b.type='button';b.dataset.name=lord[0];b.setAttribute('aria-label',lord[0]+', '+lord[1][0]);b.style.cssText='left:'+p[0]*100+'%;top:'+(p[3]-.012)*100+'%;height:'+tall*100+'%;width:'+(h===15?24:tall*46/RATIO)+'%';b.append(el('b','',lord[0].split(' ')[0]));b.onclick=()=>{let on=b.getAttribute('aria-pressed')==='true';info(room,on?null:lord)};art.append(b)});
   s.append(art);strip.append(s);
   let c=el('button','chCrest');c.type='button';c.innerHTML=houseEmblemMarkup(h,true);c.setAttribute('aria-label','House '+canonicalHouseNames[h]);c.onclick=()=>go(room,i);crests.append(c)});
  let level=el('div','chLevels');for(const b of extra().querySelectorAll('button[onclick^="setNewCampaignDifficulty"]')){let c=el('button','',b.textContent);c.type='button';c.setAttribute('aria-pressed',b.getAttribute('aria-pressed'));c.onclick=()=>b.click();level.append(c)}
  let back=el('button','chBack','Back to the list');back.type='button';back.onclick=()=>leave();level.prepend(back);panel.append(crests,el('h3','chName'),el('div','chInfo'),el('div','chActions'),level);room.append(strip,panel);extra().prepend(room);extra().classList.add('hasHouseHall');
  let wait=0;strip.addEventListener('scroll',()=>{if(wait)return;wait=requestAnimationFrame(()=>{wait=0;if(!room.isConnected||!strip.clientWidth)return;let i=Math.round(strip.scrollLeft/strip.clientWidth);if(i!==+room.dataset.at&&Math.abs(strip.scrollLeft/strip.clientWidth-i)<.2){room.dataset.at=i;chosen=PLAYABLE_HOUSES[i];pictures(room);info(room)}})},{passive:true});
  info(room);pictures(room);fit(room);size?.disconnect();size=new ResizeObserver(()=>{if(room.isConnected&&!drawer().hidden)fit(room)});size.observe(drawer());return room}
 // The title lies over the picture and names it.
 function titled(){let r=hall(),t=document.getElementById('drawerTitle');drawer().classList.toggle('overHouses',!!r?.classList.contains('chUnder'));if(r&&t.textContent!=='Meet the houses'){t.dataset.was=t.textContent;t.textContent='Meet the houses'}else if(!r&&t.dataset.was!=null){if(t.textContent==='Meet the houses')t.textContent=t.dataset.was;delete t.dataset.was}}
 // The way in, first in the list, with a glimpse of the house you play.
 function door(){if(extra().querySelector('.houseDoor'))return;let b=el('button','houseDoor');b.type='button';b.style.setProperty('background-image','linear-gradient(90deg,#171320e8 0,#171320a6 46%,#17132000 78%),url("'+BASE+'house-door-'+(S.playerHouse??0)+'.webp'+VERSION+'")','important');let words=el('span');words.append(el('strong','','Meet the houses'),el('small','','See each house’s lords and castle'));b.append(words,el('span','houseChevron','›'));b.onclick=()=>open();extra().prepend(b)}
 function open(){if(hall())return true;if(!extra().querySelector('.houseDoor')||drawer().hidden)return false;try{build()}catch(e){clear();console.error(e);return false}drawer().scrollTop=0;return true}
 function leave(){clear();chosen=null;drawer().scrollTop=0;extra().querySelector('.houseDoor')?.focus({preventScroll:true})}
 function clear(){size?.disconnect();size=null;let room=hall();if(room){for(const i of room.querySelectorAll('img')){i.onload=i.onerror=null;i.removeAttribute('src')}room.remove()}extra().classList.remove('hasHouseHall');titled()}
 const wrap=(name,fn)=>{let f=globalThis[name];if(typeof f==='function')globalThis[name]=function(...a){return fn.call(this,f,a)}};
 // Setting the difficulty draws the list again: whoever was in the picture stays in it.
 wrap('reset',function(f,a){let was=!!hall(),keep=chosen,ok=f.apply(this,a);if(ok){door();if(was){chosen=keep;open()}}return ok});
 for(const name of ['closePanel','openPanel','openRoyalPanel','openExtra','openRealmMenu','render'])wrap(name,function(f,a){let r=f.apply(this,a);if(hall()&&(drawer().hidden||!hall().offsetParent))clear();return r});
 // The drawer's own ✕ leaves the picture first, back to the list.
 drawer().querySelector('.drawerTop').addEventListener('click',e=>{if(hall()&&e.target.closest('button')?.matches('.drawerTop>button:last-of-type')){e.stopImmediatePropagation();e.preventDefault();leave()}},true);
 globalThis.hmChooseHouse={room:hall,go:h=>{let room=hall(),i=PLAYABLE_HOUSES.indexOf(h);if(room&&i>=0)go(room,i,false);return !!room},open,leave,clear};
})();

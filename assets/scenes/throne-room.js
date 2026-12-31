// The throne room: a place to visit from the royal council's menu. The menu itself stays as it is (Mark, Dec 29: "I also still want the
// council menu"), with one new button that opens the hall. Every place in the hall presses the menu's own button and takes that button's
// words and count, so the two can't disagree, and leaving the hall leads back to the menu.
// The hall grows with the capital's castle, level 1 to 6. The pictures come from tools/scene-art (throne_room.py, throne_lords.py).
(()=>{
 'use strict';
 const BASE=document.currentScript.src.replace(/[^/]*$/,''),VERSION=new URL(document.currentScript.src).search;
 const RATIO=5/3;
 // Where each place is, as parts of the picture's width and height, and the menu button it presses.
 const PLACES=[
  ['crown','Claim to the crown',.5,.405],['armies','Field armies',.5,.70],['court','Court',.5,.80],['command','Command',.62,.705],['heroes','Heroes & family',.386,.59],['diplomacy','Diplomacy',.619,.452],
  ['research','Research',.179,.65],['treasury','Chronicle & treasury',.3,.565],['dynasties','Dynasties',.281,.41],['advisor','Wizard advisor',.1316,.552],['governors','Governors',.223,.775],
  ['bounties','Bounty board',.886,.548],['officers','Officers',.778,.69],['navy','Navy',.715,.548],['veterans','Named veterans',.7205,.405],['prisoners','Prisoners',.785,.475]];
 // Short words for the tag where the button's own are long.
 const SHORT={'Chronicle & treasury':'Treasury','Named veterans':'Veterans','Heroes & family':'Your lords','Wizard advisor':'Wizard'};
 // His place at the war table, the hearth or the throne: x, y, width and height in the picture. The throne stands higher at each level.
 const LORDS=/*@lords*/{"0":[[0.4756,0.4773,0.049,0.1276],[0.3905,0.675,0.0546,0.1931],[0.5793,0.5639,0.0514,0.1536],[0.3542,0.5906,0.0657,0.1342]],"10":[[0.4794,0.4899,0.0389,0.1138],[0.3855,0.689,0.0539,0.1735],[0.574,0.5327,0.0657,0.189],[0.3631,0.5459,0.0575,0.1791]],"11":[[0.4789,0.5017,0.0401,0.1021],[0.365,0.5741,0.094,0.3054],[0.578,0.5771,0.0539,0.137],[0.3631,0.5414,0.0576,0.1837]],"12":[[0.4821,0.4974,0.0425,0.1067],[0.3796,0.6434,0.0699,0.2308],[0.5787,0.5663,0.0539,0.1526],[0.3663,0.5739,0.0475,0.1454]],"13":[[0.4815,0.5002,0.0372,0.1034],[0.385,0.6866,0.0548,0.176],[0.562,0.5328,0.0693,0.1848],[0.3642,0.566,0.0555,0.1586]],"14":[[0.4815,0.4959,0.0397,0.1083],[0.382,0.6291,0.065,0.2434],[0.5819,0.5692,0.0478,0.1476],[0.3573,0.5188,0.0738,0.2118]],"15":[[0.4707,0.4916,0.0488,0.1128],[0.3821,0.6688,0.0604,0.195],[0.582,0.5649,0.0488,0.1207],[0.1994,0.6039,0.1056,0.1572]]};
 const SEAT=/*@seat*/{"1":0.0196,"2":0.0196,"3":0.0098,"4":-0.0,"5":-0.0098,"6":-0.0197};
 // How high the tags of the throne, the family tree and the shields hang at each level.
 const TAGS=/*@tags*/{"1":[0.4595,0.4405,0.4776],"2":[0.4303,0.4155,0.4756],"3":[0.3942,0.4072,0.4197],"4":[0.3512,0.3946,0.3988],"5":[0.3121,0.3904,0.3946],"6":[0.2591,0.3862,0.3904]};
 // The fires that flicker: x, y and size.
 const FIRES=/*@fires*/{"1":[[0.5,0.8187,0.0222],[0.3846,0.4632,0.007],[0.1939,0.4632,0.007],[0.6154,0.4632,0.0071],[0.8061,0.4632,0.007]],"2":[[0.5,0.8187,0.0222],[0.3846,0.4632,0.007],[0.1939,0.4632,0.007],[0.6154,0.4632,0.0071],[0.8061,0.4632,0.007]],"3":[[0.3985,0.5538,0.0155],[0.6015,0.5538,0.0156],[0.3846,0.4632,0.007],[0.1939,0.4632,0.007],[0.6154,0.4632,0.0071],[0.8061,0.4632,0.007]],"4":[[0.0131,0.4772,0.0107],[0.1073,0.4477,0.0086],[0.9869,0.4772,0.0106],[0.8927,0.4477,0.0086],[0.3962,0.5476,0.0156],[0.6038,0.5476,0.0156],[0.3379,0.4743,0.0096],[0.3694,0.4452,0.0078],[0.1902,0.434,0.0071],[0.6621,0.4743,0.0097],[0.6306,0.4452,0.0077],[0.8098,0.434,0.007]],"5":[[0.0131,0.4772,0.0107],[0.1073,0.4477,0.0086],[0.9869,0.4772,0.0106],[0.8927,0.4477,0.0086],[0.3913,0.5473,0.016],[0.6087,0.5473,0.0161],[0.3379,0.4743,0.0096],[0.3694,0.4452,0.0078],[0.1902,0.434,0.0071],[0.6621,0.4743,0.0097],[0.6306,0.4452,0.0077],[0.8098,0.434,0.007]],"6":[[0.0131,0.4772,0.0107],[0.1073,0.4477,0.0086],[0.9869,0.4772,0.0106],[0.8927,0.4477,0.0086],[0.3864,0.5469,0.0165],[0.6136,0.5469,0.0165],[0.3379,0.4743,0.0096],[0.3694,0.4452,0.0078],[0.1902,0.434,0.0071],[0.6621,0.4743,0.0097],[0.6306,0.4452,0.0077],[0.8098,0.434,0.007]]};
 const VIEWS=[.215,.5,.79];
 let at=null,watch=null,size=null;
 const el=(tag,css,text)=>{const e=document.createElement(tag);if(css)e.className=css;if(text!=null)e.textContent=text;return e};
 const drawer=()=>document.getElementById('campaignDrawer'),menuOf=()=>document.querySelector('#drawerExtra .royalCouncilMenu');
 function castle(){let c=playerCapital(),own=i=>S.p[i]?.owner===0;let b=own(c)?S.p[c].b[0]:Math.max(1,...S.p.filter(p=>p.owner===0).map(p=>p.b[0]||1));return Math.max(1,Math.min(6,b||1))}
 // Taken lords, and those still healing, leave their place in the hall empty.
 const present=name=>!!S.heroes?.[name]&&!recoveryLeft(name)&&!prisonersFrom(0).some(q=>q.kind==='lord'&&q.name===name);
 const buttonFor=(menu,name)=>[...menu.querySelectorAll('.royalTile,.royalFeature')].find(b=>b.querySelector('strong')?.textContent===name);
 const countOf=b=>+(b?.dataset.actionCount||0);
 const label=n=>n>99?'99+':String(n);
 function fit(room){
  // The hall fills the drawer, from edge to edge and up behind its title.
  let d=drawer(),view=room.querySelector('.trView'),stage=room.querySelector('.trStage'),head=d.querySelector('.drawerTop'),D=d.getBoundingClientRect();
  // Something else at the drawer's top, like the wizard's lesson, stays above the hall.
  room.style.margin='0';let R=room.getBoundingClientRect(),H=head?.getBoundingClientRect(),free=!H||R.top-H.bottom<44,up=free?R.top-D.top+d.scrollTop:0;if(d.scrollTop)up=free?room.offsetTop:0;
  room.style.margin=-Math.max(0,up)+'px '+-(D.left+d.clientLeft+d.clientWidth-R.right)+'px 0 '+-(R.left-D.left-d.clientLeft)+'px';room.classList.toggle('trUnder',free);room.style.setProperty('--trTop',(free&&H?H.height:0)+'px');
  let w=view.clientWidth,h=Math.max(430,Math.min(d.clientHeight-(free?0:R.top-D.top),1040));
  if(!w)return;let sw=Math.max(w,h*RATIO),keep=at??.5;view.style.height=h+'px';stage.style.width=sw+'px';stage.style.height=h+'px';
  // On a very wide window the picture is cut above and below, not stretched.
  let ph=sw/RATIO,art=room.querySelector('.trArt');art.style.height=ph+'px';art.style.top=(h-ph)*.6+'px';view.scrollLeft=keep*sw-w/2;edges(room)}
 function edges(room){
  let view=room.querySelector('.trView'),w=view.clientWidth,sw=view.scrollWidth,mid=(view.scrollLeft+w/2)/sw,l=view.scrollLeft/sw,r=(view.scrollLeft+w)/sw;at=mid;
  for(const [side,css] of [[-1,'.trLeft'],[1,'.trRight']]){let b=room.querySelector(css),n=0;for(const t of room.querySelectorAll('.trTag')){let x=+t.dataset.x;if(side<0?x<l:x>r)n+=+(t.dataset.count||0)}
   b.disabled=side<0?view.scrollLeft<w*.12:sw-w-view.scrollLeft<w*.12;let p=b.querySelector('.trCount');p.hidden=!n;p.textContent=label(n)}
  let near=VIEWS.map(v=>Math.abs(Math.max(w/2/sw,Math.min(1-w/2/sw,v))-mid)),best=near.indexOf(Math.min(...near));room.querySelectorAll('.trDots i').forEach((d,i)=>d.classList.toggle('on',i===best));room.dataset.view=best}
 function step(room,d){let view=room.querySelector('.trView'),i=Math.max(0,Math.min(2,(+room.dataset.view||0)+d)),sw=view.scrollWidth,w=view.clientWidth;view.scrollTo({left:VIEWS[i]*sw-w/2,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
 function sync(room,menu){
  let total=0;
  for(const t of room.querySelectorAll('.trTag')){let b=buttonFor(menu,t.dataset.name),n=countOf(b);t.hidden=!b;if(!b)continue;total+=n;t.dataset.count=n;
   let small=b.querySelector('small')?.textContent||'',p=t.querySelector('.trCount');if(t.title!==small)t.title=small;p.hidden=!n;p.textContent=label(n);t.classList.toggle('trWaiting',!!n);t.setAttribute('aria-label',t.dataset.name+' · '+small+(n?' · '+n+' pending':''))}
  let inbox=menu.querySelector('.royalActionInboxHead strong')?.textContent||'',m=room.querySelector('.trMatters');m.hidden=!inbox;if(m.textContent!==inbox)m.textContent=inbox;
  edges(room)}
 function build(menu){
  let lv=castle(),house=S.playerHouse??0,room=el('div','throneRoom');room.dataset.level=lv;room.dataset.house=house;
  let view=el('div','trView'),stage=el('div','trStage'),art=el('div','trArt');view.setAttribute('role','group');view.setAttribute('aria-label','Your throne room at castle level '+lv+'. Swipe left or right.');
  let hall=el('img','trHall');hall.alt='';hall.draggable=false;hall.decoding='async';hall.onload=()=>room.classList.add('trReady');hall.onerror=()=>{if(room.isConnected)clear()};hall.src=BASE+'hall-'+house+'-'+lv+'.webp'+VERSION;art.append(hall);
  for(const [x,y,r] of FIRES[lv]||[]){let g=el('i','trFire');g.style.cssText='left:'+x*100+'%;top:'+y*100+'%;width:'+Math.max(5,r*620)+'%;animation-delay:-'+(x*7.3%2.4).toFixed(2)+'s';art.append(g)}
  let names=house===0?['Mark','Hannah','Braxton','Reuben']:newHouseRoster(house).map(v=>v[0]);
  (LORDS[house]||[]).forEach(([x,y,w,h],i)=>{let name=names[i];if(!name||!present(name))return;if(!i)y+=SEAT[lv]||0;
   let b=el('button','trLord');b.type='button';b.setAttribute('aria-label',name+', lord of your house');b.dataset.name=name;b.style.cssText='left:'+x*100+'%;top:'+y*100+'%;width:'+w*100+'%;height:'+h*100+'%';
   let im=el('img');im.alt='';im.draggable=false;im.decoding='async';im.src=BASE+'lord-'+house+'-'+i+'.webp'+VERSION;b.append(im);b.onclick=()=>focusHero(name);if(i)art.append(el('i','trShade')),art.lastChild.style.cssText='left:'+(x+w*.5)*100+'%;top:'+(y+h*.95)*100+'%;width:'+w*140+'%';art.append(b)});
  let high=TAGS[lv]||[];for(let [key,name,x,y] of PLACES){y=Math.max(.17,{crown:high[0],dynasties:high[1],veterans:high[2],heroes:Math.min(y,(LORDS[house]?.[3]?.[1]??y)+.006)}[key]??y);let t=el('button','trTag trTag-'+key);t.type='button';t.dataset.name=name;t.dataset.x=x;t.style.left=x*100+'%';t.style.top=y*100+'%';t.append(el('b','',SHORT[name]||name),el('span','trCount'));t.onclick=()=>buttonFor(menuOf(),name)?.click();art.append(t)}
  stage.append(art);view.append(stage);room.append(view);
  let matters=el('button','trMatters');matters.type='button';matters.onclick=()=>leave();room.append(matters);
  let edge=[];for(const [css,sign,d,words] of [['trLeft','‹',-1,'Look to the left of the hall'],['trRight','›',1,'Look to the right of the hall']]){let b=el('button','trEdge '+css);b.type='button';b.setAttribute('aria-label',words);b.append(el('b','',sign),el('span','trCount'));b.onclick=()=>step(room,d);edge.push(b)}
  let foot=el('div','trFoot'),row=el('div','trRow'),dots=el('div','trDots'),all=el('button','trList','Back to the council');for(const v of VIEWS)dots.append(el('i'));all.type='button';all.onclick=()=>leave();row.append(edge[0],all,edge[1]);foot.append(dots,row);room.append(foot);
  let wait=0;view.addEventListener('scroll',()=>{if(!wait)wait=requestAnimationFrame(()=>{wait=0;if(room.isConnected)edges(room)})},{passive:true});
  menu.prepend(room);menu.classList.add('hasThroneRoom');sync(room,menu);fit(room);titled();
  watch?.disconnect();watch=new MutationObserver(list=>{if(list.some(m=>!room.contains(m.target)))sync(room,menu)});watch.observe(menu,{childList:true,subtree:true,attributes:true,attributeFilter:['data-action-count']});
  size?.disconnect();size=new ResizeObserver(()=>{if(room.isConnected&&!drawer().hidden)fit(room)});size.observe(drawer());return room}
 // The way in: one button in the menu, with a glimpse of the hall as it stands today.
 function door(menu){
  let lv=castle(),house=S.playerHouse??0,b=el('button','throneDoor');b.type='button';b.style.setProperty('background-image','linear-gradient(90deg,#171320e8 0,#171320a6 46%,#17132000 78%),url("'+BASE+'door-'+house+'-'+lv+'.webp'+VERSION+'")','important');
  let words=el('span');words.append(el('strong','','Throne room'),el('small','','Your hall at castle level '+lv));b.append(words,el('span','royalChevron','›'));b.onclick=()=>open();
  menu.querySelector('.royalFeature')?.before(b)}
 function open(){let menu=menuOf();if(!menu||drawer().hidden||!LORDS[S.playerHouse??0])return false;if(room())return true;try{build(menu)}catch(e){clear();console.error(e);return false}drawer().scrollTop=0;return true}
 function leave(){clear();drawer().scrollTop=0;menuOf()?.querySelector('.throneDoor')?.focus({preventScroll:true})}
 const room=()=>document.querySelector('.throneRoom');
 // The title lies over the hall and names it.
 function titled(){let r=room(),t=document.getElementById('drawerTitle');drawer().classList.toggle('overThrone',!!r?.classList.contains('trUnder'));if(r&&t.textContent!=='Throne room'){t.dataset.was=t.textContent;t.textContent='Throne room'}else if(!r&&t.dataset.was!=null){if(t.textContent==='Throne room')t.textContent=t.dataset.was;delete t.dataset.was}}
 // A hall nobody looks at keeps no picture in memory.
 function clear(){watch?.disconnect();size?.disconnect();watch=size=null;for(const room of document.querySelectorAll('.throneRoom')){for(const i of room.querySelectorAll('img')){i.onload=i.onerror=null;i.removeAttribute('src')}room.remove()}menuOf()?.classList.remove('hasThroneRoom');titled()}
 const wrap=(name,fn)=>{let f=globalThis[name];if(typeof f==='function')globalThis[name]=function(...a){return fn.call(this,f,a)}};
 wrap('openRealmMenu',function(f,a){let r=f.apply(this,a),menu=menuOf();if(menu&&!drawer().hidden&&LORDS[S.playerHouse??0]&&!menu.querySelector('.throneDoor'))door(menu);return r});
 // Whatever opens or closes the drawer next takes the menu's place: let the pictures go.
 for(const name of ['closePanel','openPanel','openRoyalPanel','openExtra','render'])wrap(name,function(f,a){let r=f.apply(this,a);if(document.querySelector('.throneRoom')&&(drawer().hidden||!menuOf()?.offsetParent))clear();return r});
 // The drawer's own ✕ leaves the hall first, back to the menu.
 drawer().querySelector('.drawerTop').addEventListener('click',e=>{if(room()&&e.target.closest('button')?.matches('.drawerTop>button:last-of-type')){e.stopImmediatePropagation();e.preventDefault();leave()}},true);
 globalThis.hmThroneRoom={castle,present,places:PLACES.map(p=>p[1]),clear,room,open,leave,show:name=>{let room=document.querySelector('.throneRoom'),t=[...(room?.querySelectorAll('.trTag')||[])].find(t=>t.dataset.name===name);if(!t)return null;let v=room.querySelector('.trView'),x=+t.dataset.x*v.scrollWidth;if(x<v.scrollLeft+50||x>v.scrollLeft+v.clientWidth-50)v.scrollLeft=x-v.clientWidth/2;return t}};
})();

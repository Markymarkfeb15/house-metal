// The crowning: when the royal council crowns your house, you see it happen before the window that has always told you so.
// First your second in command holds the crown over your leader, then your leader stands crowned and the hall cheers. The window stays as it
// is underneath, with a button to watch the moment again. The pictures come from tools/scene-art/crowning.py.
(()=>{
 'use strict';
 const BASE=document.currentScript.src.replace(/[^/]*$/,''),VERSION=new URL(document.currentScript.src).search;
 // Where the crown is in the first picture, for the light that gathers on it.
 const CROWN=/*@crown*/{"0":[0.5293,0.5411],"10":[0.5149,0.566],"11":[0.5191,0.5655],"12":[0.5212,0.5571],"13":[0.52,0.5641],"14":[0.5092,0.5305],"15":[0.5218,0.5452]};
 const el=(tag,css,text)=>{const e=document.createElement(tag);if(css)e.className=css;if(text!=null)e.textContent=text;return e};
 const still=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
 let timer=0;
 const leader=()=>{let h=S.playerHouse??0;return h===0?'Mark':newHouseRoster(h)[0][0]};
 // A leader who is captured or healing cannot be crowned in the hall: the window alone tells it then.
 const home=name=>!!S.heroes?.[name]&&!recoveryLeft(name)&&!prisonersFrom(0).some(q=>q.kind==='lord'&&q.name===name);
 function close(){clearTimeout(timer);let d=document.getElementById('crowning');if(!d)return;for(const i of d.querySelectorAll('img')){i.onload=i.onerror=null;i.removeAttribute('src')}if(d.open)d.close();d.remove();document.querySelector('#campaignEnd[open] .campaignEndPrimary')?.focus()}
 function crowned(d){if(d.dataset.act==='b')return;clearTimeout(timer);d.dataset.act='b';d.querySelector('.crRule').focus({preventScroll:true})}
 function play(){
  let h=S.playerHouse??0,name=leader();if(S.crowned==null||!home(name)||document.getElementById('crowning'))return false;
  let c=crownStatus(),r=S.houseRecords?.[0]||{},d=el('dialog','crowning');d.id='crowning';d.dataset.act='a';d.setAttribute('aria-label','The crowning of '+name);try{d.style.setProperty('--cr-house',colors[0])}catch{}
  let art=el('div','crArt'),a=el('img','crA'),b=el('img','crB');a.alt=name+' kneels before the realm';b.alt=name+' stands crowned';for(const [i,f] of [[a,'a'],[b,'b']]){i.draggable=false;i.decoding='async';i.onerror=close;i.src=BASE+'crown-'+h+'-'+f+'.webp'+VERSION}
  let glow=el('i','crGlow'),p=CROWN[h]||[.5,.56];glow.style.left=p[0]*100+'%';glow.style.top=p[1]*100+'%';art.append(a,b,glow);d.append(art,el('i','crFlash'));
  let rain=el('div','crRain');for(let k=0;k<26;k++){let q=el('i');q.style.cssText='left:'+(k*37%100)+'%;animation-delay:-'+(k*.73%7).toFixed(2)+'s;animation-duration:'+(5+k*1.7%4).toFixed(2)+'s;--d:'+((k%2?1:-1)*(12+k*5%30))+'px';if(k%3===0)q.className='crWhite';rain.append(q)}d.append(rain);
  let vow=el('div','crVow');vow.append(el('span','crOver','The royal council'),el('p','','“Kneel as the lord of House '+houses[0]+'. Rise as the ruler of the realm.”'));
  let panel=el('div','crPanel'),stats=el('div','crStats');for(const [v,k] of [[S.crowned,'Seasons'],[c.held,'Provinces'],[r.won||0,'Battles won']]){let q=el('div');q.append(el('b','',String(v)),el('small','',k));stats.append(q)}
  let rule=el('button','crRule','Rule the realm');rule.type='button';rule.onclick=e=>{e.stopPropagation();close()};panel.append(el('span','crOver',seasonName(S.crowned)),el('h2','',name.split(' ')[0]+' is crowned'),stats,rule);d.append(vow,panel);
  d.addEventListener('cancel',e=>{e.preventDefault();close()});d.addEventListener('click',()=>crowned(d));document.body.append(d);d.showModal();
  // The second picture is ready before the moment comes, so nothing flickers.
  let start=Date.now();Promise.all([a,b].map(i=>i.decode().catch(()=>{}))).then(()=>{if(!d.isConnected)return;d.classList.add('crReady');timer=setTimeout(()=>crowned(d),still()?1600:4200)});return true}
 const old=globalThis.showCampaignEnd;
 globalThis.showCampaignEnd=function(kind,...rest){let r=old.call(this,kind,...rest);if(kind==='victory'){let d=document.getElementById('campaignEnd'),first=d?.querySelector('form');if(first&&home(leader())&&!d.querySelector('.crAgain')){let b=el('button','crAgain','Watch the crowning again');b.type='button';b.onclick=()=>play();first.after(b)}try{play()}catch(e){close();console.error(e)}}return r};
 globalThis.hmCrowning={play,close};
})();

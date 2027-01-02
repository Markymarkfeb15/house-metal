// House Metal: a lord's second weapon in real-time battles (v0.131.0).
// Every named lord has two weapons. On the grid he could switch once a round; real-time battles had no way to, so the second one and the
// quest steps that ask for it were out of reach. Select your lord by himself and both weapons stand on the field: tap the other one and he takes it.
// It is no battle order: he goes on with whatever he was doing. He starts the next battle with the weapon you left him with, and the
// lord's page has the same choice. A rival's lord starts with the one that suits your army better, and takes a hand weapon when you reach
// him, or his bow or spell when you are far off.
// u.arm is the weapon in hand (0 or 1) on the battle's unit, g.lordWeaponSlot the same on the battle's own record, and h.arm what your
// lord carries between battles. The second weapon's kind, reach and pace sit beside u.arm, so nothing else about him changes.
(()=>{'use strict';const SEC=10,WAIT=5,DRAW=1,CLOSE=3.5,FAR=14;
 // How far a second weapon shoots or throws, in meters, and what a long hand weapon adds to an arm's length.
 const FARS={2:24,4:20,6:18},NEAR={Ava:12},far=(who,w)=>NEAR[who]||FARS[w[2]],LONG={Tyler:3,'Gerald Whitlock':1.5};
 const pair=name=>lordWeaponSets[name]||null,shoots=w=>w[4]>1&&[2,4,6].includes(w[2]);
 const lords=(w,t)=>globalThis.hmPowers?hmPowers.lords(w,t):[];
 function hold(l,slot){const {u,g,name}=l,w=pair(name)?.[slot];if(!w)return;g.lordWeaponSlot=slot;u.arm=slot;rt3dIds.delete(u);if(slot){u.armType=w[2];u.armRange=shoots(w)?far(name,w):0;u.armReach=shoots(w)?0:LONG[name]||0}else{delete u.armType;delete u.armRange;delete u.armReach}}
 // What a weapon is worth against these enemies: its strength, whom it beats, and whether it hits more than one.
 function worth(l,slot,foes){const w=pair(l.name)[slot],sweep=[0,0];l.g.lordWeaponSlot=slot;const extra=weaponSweepRate({lordWeaponVersion:1},l.g);sweep[slot]=extra;l.g.lordWeaponSlot=l.u.arm||0;const mean=foes.length?foes.reduce((n,v)=>n+weaponFactor(w[2],v.type),0)/foes.length:1;return w[5]*mean*(1+extra*1.2+(shoots(w)?.15:0))}
 function begin(w,t){for(const l of lords(w,t)){if(!pair(l.name))continue;if(l.u.side===0){hold(l,l.h.arm===1?1:0);continue}const foes=w.units.filter(v=>v.side===0&&v.kind!=='engine');hold(l,worth(l,1,foes)>worth(l,0,foes)?1:0)}}
 const ready=(w,u)=>(u.armAt||0)<=w.tick;
 function change(w,l,slot,free=false){if((l.u.arm||0)===slot||!pair(l.name))return false;hold(l,slot);if(!free){l.u.armAt=w.tick+WAIT*SEC;l.u.cd=rtR3(Math.max(l.u.cd||0,DRAW));l.u.slot=null;l.u.path=null;l.u.pathFor=null;rtEvent(w,{kind:'power',id:l.u.id,name:pair(l.name)[slot][0]})}return true}
 // Once a second a rival's lord looks how near your troops are.
 function tick(w,t){if(w.tick%SEC)return;for(const l of lords(w,t)){const u=l.u,p=pair(l.name);if(u.side!==1||!p||!rtFieldOn(u)||u.state==='flee'||u.duel||!ready(w,u)||shoots(p[0])===shoots(p[1]))continue;const far=shoots(p[0])?0:1,n=rtNearestEnemy(w,u,Infinity),d=n?Math.hypot(n.x-u.x,n.y-u.y)-n.r-u.r:Infinity;
   if((u.arm||0)===far&&d<CLOSE)change(w,l,1-far);else if((u.arm||0)!==far&&d>FAR&&n)change(w,l,far)}}
 const shot=a=>{if(!a.arm)return (a.hero==='Chase'||a.side===1&&a.id===S.tactical?.rivalCommandId&&name(a)==='Chase')?{speed:32,kind:'boomerang'}:null;if(!a.armRange)return null;const code=pair(name(a))?.[1][1];return code==='DF'?{speed:16,kind:'fire'}:code==='LT'&&name(a)==='Charlie'?{speed:18,kind:'lightning'}:a.armType===4?{speed:18,kind:'bolt'}:a.armType===6?{speed:18,kind:'rock'}:{speed:32,kind:code==='SL'?'rock':'arrow'}};
 const name=a=>{const t=S.tactical;return a.hero||(t?lordBattleRecord(t,t.units.find(g=>g.id===a.id))?.name:'')};
 const words=(who,slot)=>{const w=pair(who)[slot];return shoots(w)||w[4]>1&&!LONG[who]?(slot?far(who,w):RT_RANGE[w[2]]||FARS[w[2]])+' m':LONG[who]&&slot?'Long':'By hand'};

 // ---------- Your choice ----------
 // The lord whose weapons stand on the field: yours, selected by himself, so they never cover the field while you command the army.
 function mine(t){if(!t?.rt||!rtBattle(t))return null;const sel=rtSelection(t);return sel.size!==1?null:lords(t.rt,t).find(l=>l.u.side===0&&sel.has(l.u.id)&&pair(l.name)&&rtFieldOn(l.u)&&l.u.state!=='flee')||null}
 function take(slot){const t=S.tactical,l=mine(t);if(!l||t.rt.done)return;const setup=rtDeploying(t);if(!setup&&!ready(t.rt,l.u)||!change(t.rt,l,slot,setup))return;if(S.heroes[l.name])S.heroes[l.name].arm=slot;save();refresh(t);rtDrawFrame(t,1)}
 function refresh(t){let b=document.getElementById('rtArms');const field=document.getElementById('rtField'),l=field&&!field.hidden&&!t?.rt?.done?mine(t):null;if(!b){if(!l)return;b=document.createElement('div');b.id='rtArms';b.setAttribute('role','group');b.innerHTML='<small></small><button type="button"></button><button type="button"></button>';[...b.querySelectorAll('button')].forEach((k,i)=>k.onclick=()=>take(i));field.parentElement.appendChild(b)}
  const duel=document.getElementById('rtDuel'),hide=!l||!!(duel&&!duel.hidden);if(b.hidden!==hide)b.hidden=hide;if(hide)return;const p=pair(l.name),arm=l.u.arm||0,wait=!rtDeploying(t)&&!ready(t.rt,l.u),look=[l.name,arm,wait].join('|');
  if(b.look!==look){b.look=look;b.setAttribute('aria-label',l.name+'’s weapon');b.querySelector('small').textContent=p[arm][6];[...b.querySelectorAll('button')].forEach((k,i)=>{k.textContent=p[i][0];k.setAttribute('aria-pressed',String(i===arm));k.disabled=wait&&i!==arm})}
  const leader=document.getElementById('rtLeader'),low=leader&&!leader.hidden?leader.offsetHeight+14:rtDeploying(t)?8:48,top=field.offsetTop+field.clientHeight-b.offsetHeight-low;if(b.at!==top){b.at=top;b.style.top=top+'px'}}
 // On the lord's page: which of the two he carries into his next battle.
 function carry(who,slot){const h=S.heroes[who];if(!h||S.tactical||!pair(who))return;h.arm=slot;save();render()}
 const action=(h,slot)=>S.heroes[h.name]!==h?'':(h.arm===1?1:0)===slot?'':'<button onclick="hmArms.carry(\''+h.name.replace(/'/g,"\\'")+'\','+slot+')">Carry this one</button>';
 // The pictures of a lord with his other weapon, fetched before the fight so he never waits for them when he changes.
 const sheet=id=>{if(!id?.startsWith('lord-'))return null;const other=id.endsWith('-second')?id.slice(0,-7):id+'-second';return globalThis.hmBattle3d?.sheets.includes(other)?other:null};
 globalThis.hmArms={sheet,begin,tick,shot,refresh,take,carry,action,words,change,lords};
 const css=document.createElement('style');css.id='secondWeaponStyle';css.textContent=`#rtArms{position:absolute;left:7px;z-index:3;max-width:min(330px,calc(100% - 14px));display:grid;grid-template-columns:auto auto;gap:0;background:#1c1713ee;border:1px solid #a68b50;border-radius:7px;overflow:hidden}#rtArms[hidden]{display:none!important}
#rtArms small{grid-column:1/-1;padding:5px 9px;font:12px/1.3 system-ui;color:#e8d9b8}#rtArms button{min-height:46px;min-width:88px;margin:0!important;padding:4px 10px!important;border:0!important;border-top:1px solid #a68b5066!important;border-radius:0!important;background:#2b2620!important;color:#cdbf9d!important;font:600 14px/1.15 Georgia,serif!important;letter-spacing:0;text-transform:none}
#rtArms button+button{border-left:1px solid #a68b5066!important}#rtArms button[aria-pressed=true]{background:#7a6a3f!important;color:#fff5d6!important}#rtArms button:disabled{opacity:.55}`;document.head.appendChild(css)})();

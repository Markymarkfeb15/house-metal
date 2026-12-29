// House Metal: the battle screen (Mark, 27 Dec 2026: the field fills the phone, the view follows the fight, and what you need is in reach).
// The field takes all the room between a thin bar at the top (time, both strengths, menu, Retreat) and your troops and buttons at the bottom.
// The view keeps to the fighting by itself. A drag, a pinch or a tap on the small map gives it to you; Follow gives it back.
{const F={near:14,pad:5,settle:1.1,again:.5,hold:1500,dead:.1,zoom:1.18,min:12.4,wide:24,stay:.8};
 const field=()=>document.getElementById('rtField');
 // The part of the field that the clock, the small map and the banners leave free.
 const free=(t,cw,ch)=>({top:Math.min(ch*.22,rtMiniRect(t.rt).h*.55+10),bottom:26});
 // Where the fighting is: yours with an enemy close by, those enemies, and whoever you selected. Before that, your army and the nearest enemies.
 const watch=t=>{const w=t.rt,on=u=>rtFieldOn(u)&&u.kind!=='engine'&&u.state!=='flee',mine=w.units.filter(u=>u.side===0&&on(u)),foes=w.units.filter(u=>u.side===1&&on(u)&&!rtHidden(w,u));if(!mine.length)return foes;if(!foes.length)return mine;
  const hot=new Set();for(const u of mine)for(const v of foes)if(Math.hypot(u.x-v.x,u.y-v.y)<=F.near){hot.add(u);hot.add(v)}
  for(const u of [...mine,...foes])if(u.state==='fight'||u.climb)hot.add(u);
  if(!hot.size){for(const u of mine)hot.add(u);const cx=mine.reduce((a,u)=>a+u.x,0)/mine.length,cy=mine.reduce((a,u)=>a+u.y,0)/mine.length;for(const v of foes.sort((a,b)=>Math.hypot(a.x-cx,a.y-cy)-Math.hypot(b.x-cx,b.y-cy)).slice(0,3))hot.add(v)}
  return [...hot]};
 // The view that holds them. When they are too far apart to be seen well together, it goes where most of them are.
 const frame=(t,us,cw,ch)=>{const w=t.rt,st=rtCamState(t),{lo,hi}=rtZoomLimits(st),f=free(t,cw,ch),h=ch-f.top-f.bottom,least=Math.max(lo,Math.min(F.min,hi)),most=Math.max(least,Math.min(hi,cw/F.wide));
  let x0=Math.min(...us.map(u=>u.x))-F.pad,x1=Math.max(...us.map(u=>u.x))+F.pad,y0=Math.min(...us.map(u=>u.y))-F.pad,y1=Math.max(...us.map(u=>u.y))+F.pad,s=Math.min(cw/(x1-x0),h/((y1-y0)*RT_DRAW.depth+RT_DRAW.tree));
  if(s<least){s=least;const hw=cw/s/2-F.pad*.5,hh=h/(s*RT_DRAW.depth)/2-F.pad*.5;let best=null,most=-1;for(const u of us){const n=us.filter(v=>Math.abs(v.x-u.x)<=hw&&Math.abs(v.y-u.y)<=hh),k=n.reduce((q,v)=>q+(rtStat(v.type,'range',v)?.35:1),0)+(n.some(v=>v.kind==='hero'&&v.side===0)?.5:0)+(Math.abs(u.x-st.cam.x)<=hw*.7&&Math.abs(u.y-st.cam.y)<=hh*.7?F.stay:0);if(k>most){most=k;best=n}}us=best;x0=Math.min(...us.map(u=>u.x));x1=Math.max(...us.map(u=>u.x));y0=Math.min(...us.map(u=>u.y));y1=Math.max(...us.map(u=>u.y))}
  s=Math.min(s,most);const mid=f.top+h/2;return {x:(x0+x1)/2,y:(y0+y1)/2-(mid-st.cam.cy)/(s*RT_DRAW.depth),s}};
 const quiet=t=>{const st=rtCamState(t);return performance.now()-(st.touchAt??-1e9)<F.hold||st.boxMode||st.box};
 globalThis.hmView={
  // Called for every picture of a battle that runs. Moves st.cam a little towards the fight.
  follow(t,cw,ch){const st=rtCamState(t),w=t.rt,now=performance.now();if(st&&st.follow===undefined&&rtLive(t))st.follow=true;if(st&&st.followShown!==st.follow){st.followShown=st.follow;document.getElementById('rtFollow')?.setAttribute('aria-pressed',String(!!st.follow))}if(!st?.follow||!st.cam||!rtLive(t)||w.done)return;const dt=Math.min(.1,(now-(st.viewAt||now))/1000);st.viewAt=now;if(w.paused||w.duel&&st.duelView||quiet(t))return;
   if(!st.goal||now-st.goalAt>F.again*1000){const us=watch(t);if(!us.length)return;const g=frame(t,us,cw,ch),c=st.goal||{x:st.cam.x,y:st.cam.y,s:st.cam.s};st.goalAt=now;rtClampCamera(w,Object.assign({cx:st.cam.cx,cy:st.cam.cy},g));
    if(!st.goal||Math.abs(g.x-c.x)*c.s>cw*F.dead||Math.abs(g.y-c.y)*c.s*RT_DRAW.depth>ch*F.dead||g.s>c.s*F.zoom||g.s<c.s/F.zoom*1.06)st.goal=g}
   const k=rtAirMoves()?1-Math.exp(-dt/F.settle*1.6):1,g=st.goal,a=st.cam;a.x+=(g.x-a.x)*k;a.y+=(g.y-a.y)*k;a.s=Math.exp(Math.log(a.s)+(Math.log(g.s)-Math.log(a.s))*k);rtClampCamera(w,a)},
  // The Follow button.
  set(on){const t=S.tactical,st=rtCamState(t);if(!st)return;st.follow=on;st.goal=null;st.touchAt=-1e9;if(on&&t.rt.paused&&st.cam&&rtLive(t)){const {cw,ch}=rtViewSize(),us=watch(t);if(us.length){Object.assign(st.cam,frame(t,us,cw,ch));rtClampCamera(t.rt,st.cam)}}rtToolsRefresh(t);rtDrawFrame(t,1)},
  touch(t){const st=rtCamState(t);if(st)st.touchAt=performance.now()},
  begin(t){const st=rtCamState(t);if(st){st.follow=true;st.goal=null}},
  // Which bar and buttons belong to the moment.
  layout(t){const d=document.getElementById('tactical'),on=!!(t&&rtBattle(t)&&t.rt);d.classList.toggle('rtScreen',on);if(!on)return;const setup=rtDeploying(t),st=rtCamState(t),n=rtSelection(t).size,all=t.rt.units.filter(u=>u.side===0&&rtFieldOn(u)&&u.state!=='flee').length,
    say=(id,text,off)=>{const b=document.getElementById(id);if(!b)return;if(text!=null&&b.textContent!==text)b.textContent=text;if(off!=null&&b.disabled!==off)b.disabled=off};
   say('rtPickAll',null,n>=all);say('rtPickNone',null,!n);const f=document.getElementById('rtFollow');if(f){f.hidden=setup;f.setAttribute('aria-pressed',String(!!st?.follow))}},
  menu(open){const m=document.getElementById('rtMenu'),b=document.getElementById('rtMenuButton');if(!m)return;m.hidden=open==null?!m.hidden:!open;b?.setAttribute('aria-expanded',String(!m.hidden))}};
 addEventListener('pointerdown',e=>{const m=document.getElementById('rtMenu');if(m&&!m.hidden&&!e.target.closest?.('#rtMenu,#rtMenuButton'))hmView.menu(false)});
 const css=document.createElement('style');css.id='battleScreenStyle';css.textContent=`
#tactical.rtScreen[open]{gap:0!important;padding:max(4px,env(safe-area-inset-top)) env(safe-area-inset-right) max(4px,env(safe-area-inset-bottom)) env(safe-area-inset-left)!important}
#tactical.rtScreen :is(.battleMapTools,#battlePhaseStrip,#battleTowerSupport,#battleTileInfo,#battlePan,#battleWatchBar,#battleClash,#battleTerrainGuide,.battleLegend,.battleConsole,#battleForecast,.battleEyebrow,#battleRound){display:none!important}
#tactical.rtScreen .battleHeader{padding:2px 6px 4px!important;gap:6px;min-height:46px;border-bottom:0!important;flex:none}
#tactical.rtScreen .battleHeader>div:not(.battleRound){flex:1 1 0;min-width:0;overflow:hidden}
#tactical.rtScreen .battleHeader h2{font:600 15px/1.2 Georgia,serif!important;margin:0!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#tactical.rtScreen #tacticalStats{margin:1px 0 0!important;font:12px/1.25 system-ui!important;color:#d8cba9!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#tactical.rtScreen #advisorBattleAvatar{width:38px;height:38px;margin:0;align-self:center}
#rtMenuButton,#tactical .battleHeader .battleRetreat{display:none}
#tactical.rtScreen #rtMenuButton,#tactical.rtScreen .battleHeader .battleRetreat{display:block;flex:none;min-height:46px!important;min-width:46px!important;padding:4px 10px!important;font:600 14px system-ui!important;border-radius:6px}
#tactical.rtScreen #rtMenuButton{font-size:20px!important;line-height:1}
#rtMenu{position:absolute;z-index:70;right:8px;top:calc(max(4px,env(safe-area-inset-top)) + 50px);width:min(320px,calc(100vw - 16px));max-height:70dvh;overflow:auto;box-sizing:border-box;padding:10px;background:#1b272bf7;border:1px solid #b89a5a;border-radius:8px;box-shadow:0 10px 30px #000b;color:#ecdfc0;font:13px/1.45 system-ui}
#rtMenu[hidden]{display:none!important}#rtMenu strong{display:block;margin:8px 0 4px;color:#ffe3a6;font:600 14px Georgia,serif}#rtMenu p{margin:2px 0;font-size:13px}#rtMenu .rtMenuRow{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}#rtMenu .rtMenuRow button,#rtMenu .rtMenuRow #battleSoundToggle{min-height:44px!important;min-width:44px!important;margin:0!important;padding:4px 6px!important;font:13px system-ui!important}#rtMenu button[aria-pressed=true]{background:#7a6a3f!important;color:#fff5d6!important}
#tactical.rtScreen #battleObjectiveBrief{flex:none;margin:0!important;padding:3px 8px!important;border-left:0;font:12px/1.3 system-ui!important;max-height:76px;overflow:auto}
#tactical.rtScreen #battleObjectiveBrief:not(:has(.supplyLocate)):not(.questBrief){display:none}
#tactical.rtScreen #battleObjectiveBrief .supplyObjectiveButtons{margin-top:3px;flex-wrap:nowrap;overflow-x:auto}#tactical.rtScreen #battleObjectiveBrief .supplyObjectiveButtons button{flex:none}#tactical.rtScreen .supplyObjectiveHint{display:none}
#tactical.rtScreen .battleWorkspace{flex:1 1 0;min-height:0;display:flex!important;flex-direction:column;overflow:hidden!important;padding:0!important;margin:0!important;gap:0}
#tactical.rtScreen .battleViewport{flex:1 1 0;min-height:0;display:flex!important;flex-direction:column;overflow:hidden!important;width:100%;padding:0!important}
#tactical.rtScreen .battleFieldFrame{flex:1 1 0;min-height:0;border:0;border-radius:0;overflow:hidden}
#tactical.rtScreen #rtField{flex:1 1 0;min-height:120px!important;height:auto!important}
#tactical.rtScreen #rtClock{grid-template-columns:76px repeat(4,44px);gap:3px}#tactical.rtScreen #rtClock .rtSpeedTitle{display:none}#tactical.rtScreen #rtClock .rtPauseBig{grid-column:auto;min-width:0;font:bold 15px system-ui;border-radius:8px}
#tactical.rtScreen #rtArmyBar{flex:none;border:0;border-radius:0;padding:4px 6px 2px;gap:3px}#tactical.rtScreen #rtArmyCards{padding:0 0 2px;scrollbar-width:none}#tactical.rtScreen #rtArmyCards::-webkit-scrollbar{display:none}#tactical.rtScreen #rtArmyCards button{min-height:54px!important;flex-basis:98px}
#tactical.rtScreen #rtTools{flex:none;margin:0!important;flex-wrap:nowrap;gap:5px;padding:4px 6px}#tactical.rtScreen #rtTools button{flex:1 1 0;min-width:0!important;min-height:46px!important;padding:3px 2px!important;font:600 13px/1.15 system-ui!important;white-space:normal}#tactical.rtScreen #rtTools button:disabled{opacity:.45}#tactical.rtScreen #rtTools button[aria-pressed=true]{background:#7a6a3f!important;color:#fff5d6!important;border-color:#e3c887!important}#tactical.rtScreen #rtSelCount{display:none}
#tactical.rtScreen.rtDeployPhase #rtTools{order:0}#tactical.rtScreen.rtDeployPhase #rtArmyBar{order:0}#tactical.rtScreen #rtDeployHint{flex:none;border-top:0;height:34px;overflow:hidden;box-sizing:content-box}
#tactical.rtScreen .battleCommandBar{flex:none;display:block!important;padding:2px 6px 0!important;margin:0!important;border:0!important;background:none!important}#tactical.rtScreen:not(.rtDeployPhase) .battleCommandBar{display:none!important}#tactical.rtScreen .battleCommandBar .battleEndTurn{width:100%;min-height:48px!important;font:700 17px system-ui!important}#tactical.rtScreen .battleCommandBar button:first-child:not(.battleEndTurn){display:none!important}
#tactical.rtScreen #advisorBattleCard{margin:0;border-radius:0;max-height:26dvh}
@media(orientation:landscape) and (max-height:520px){#tactical.rtScreen #rtArmyStrength{display:none}#tactical.rtScreen #rtArmyCards button{min-height:44px!important}#tactical.rtScreen #rtArmyCards button small{font-size:10px}#tactical.rtScreen .battleHeader{min-height:44px}#tactical.rtScreen #rtDeployHint{padding:2px 9px;height:17px}}`;document.head.appendChild(css)}

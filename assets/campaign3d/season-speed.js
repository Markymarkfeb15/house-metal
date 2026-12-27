// Season planning caches: only live inside explicitly read-only synchronous
// calculations. Never carry positions, strength or routes across a march, raid,
// recovery, battle, recruitment, house switch, save reload or a new season.
// Unscoped calls retain their original behavior, including editor/test mutations.
let hmSeasonActive=0,hmSeasonReading=null,hmSeasonRoster=null;
const hmSeasonWork={enabled:false,reads:0,lordLookups:0,lordHits:0,lords:0,lordPasses:0,mass:0,massBuilds:0,at:0,atBuilds:0,passes:0,passBuilds:0,threat:0,threatBuilds:0,need:0,needBuilds:0,power:0,powerBuilds:0,routes:0,routeBuilds:0,costs:0,costBuilds:0};
function hmSeasonCount(k){if(hmSeasonWork.enabled)hmSeasonWork[k]++}
function hmSeasonRun(f){hmSeasonActive++;try{return f()}finally{hmSeasonActive--;if(!hmSeasonActive)hmSeasonReading=hmSeasonRoster=null}}
function hmSeasonRead(f){
 if(!hmSeasonActive||hmSeasonReading||legacyBoot)return f();
 hmSeasonCount('reads');hmSeasonReading={world:S,turn:S.turn,mass:new WeakMap(),power:new WeakMap(),routes:new WeakMap(),costs:new WeakMap(),threat:new Map(),need:new Map(),needArmy:new WeakMap()};
 try{return f()}finally{hmSeasonReading=null}
}
function hmSeasonMemo(){let c=hmSeasonReading;return c&&c.world===S&&c.turn===S.turn?c:null}
function hmSeasonLords(){
 hmSeasonCount('lords');let c=hmSeasonMemo();
 if(c&&c.lords&&c.lords===S.rivalLords)return c.lords;
 hmSeasonCount('lordPasses');let l=hmRawEnsureRivalLords();if(c)c.lords=l;if(hmSeasonActive)hmSeasonRoster={world:S,turn:S.turn,house:S.playerHouse,lords:l};return l
}
// The turn initializes the whole roster on its first original ensure call.
// Lookups return the current live lord object (growth and wounds are not cached).
// The only normalized fields are role, speed and skill. Check the requested
// lord itself, and discard on any campaign, roster, turn or house change.
function hmSeasonLordFor(a){
 if(!(a?.owner>0&&a.owner<NEUTRAL&&a.lordId))return null;
 hmSeasonCount('lordLookups');
 if(rtLordsReady&&rtLordsReady===S.rivalLords)return rtLordsReady[a.lordId]||null;
 let c=hmSeasonRoster,l;
 if(hmSeasonActive&&c?.world===S&&c.turn===S.turn&&c.house===S.playerHouse&&c.lords===S.rivalLords&&(l=c.lords[a.lordId])&&
    Number.isFinite(l.speed)&&Number.isFinite(l.skill)&&l.role===(newHouseRoster(actualHouseId(l.house))[l.slot]?.[1].role||rivalLordRoles[l.slot])){
  hmSeasonCount('lordHits');return l
 }
 return ensureRivalLords()[a.lordId]||null
}
function hmSeasonMass(a){
 hmSeasonCount('mass');let c=hmSeasonMemo(),can=!!(c&&a&&typeof a==='object');
 if(can&&c.mass.has(a))return c.mass.get(a);
 hmSeasonCount('massBuilds');
 if(legacyBoot)return aiRegimentTypes(a).reduce((v,n)=>v+n*AI_REGIMENT_BASE,0)/AI_REGIMENT_BASE;
 // Keep the original floating arithmetic order: n/40 then *40 for each
 // separately rounded type, then one final division. No new rounding.
 let w=forceTypeWeights(a),sum=0;for(let k=0;k<w.length;k++)sum+=(w[k]/AI_REGIMENT_BASE)*AI_REGIMENT_BASE;
 let n=sum/AI_REGIMENT_BASE;if(can)c.mass.set(a,n);return n
}
function hmSeasonArmiesAt(i){
 hmSeasonCount('at');let c=hmSeasonMemo();
 if(!c){hmSeasonCount('atBuilds');return S.armies.filter(a=>a.loc===i)}
 if(!c.at){hmSeasonCount('atBuilds');c.at=new Map();for(let a of S.armies){let list=c.at.get(a.loc);if(!list)c.at.set(a.loc,list=[]);list.push(a)}}
 // The old filter returned a new array. Callers may sort it.
 return (c.at.get(i)||[]).slice()
}
function hmSeasonPassNetwork(){
 hmSeasonCount('passes');let c=hmSeasonMemo();
 if(c?.network)return c.network;
 hmSeasonCount('passBuilds');let n=hmRawMountainPassNetwork();if(c)c.network=n;return n
}
function hmSeasonThreat(i,h){
 hmSeasonCount('threat');let c=hmSeasonMemo(),key=i+':'+h;if(c?.threat.has(key))return c.threat.get(key);
 hmSeasonCount('threatBuilds');let v=hmSeasonActive&&!legacyBoot?hmFastRivalThreat(i,h):hmRawRivalThreat(i,h);if(c)c.threat.set(key,v);return v
}
// In a live season most armies are nowhere near this province. Reject
// those before calculating regiment health. Preserve original army order,
// comparison and sum, and its initialization of any missing roster.
function hmFastRivalThreat(i,h){
 let c=hmSeasonMemo(),source=S.armies;
 // Fixed for this read calculation only, never retained across army moves
 // or siege creation/removal. Candidate arrays retain S.armies order.
 if(c){
  if(c.near===undefined){
   c.near=null;
   if(S.armies.every(a=>Array.isArray(a.regiments))&&S.kingdoms?.pacts&&S.kingdoms?.warSince&&S.kingdoms?.playerTruce&&S.kingdoms?.projects){
    c.near=new Map();
    for(let a of S.armies){let sites=new Set([a.loc,...neighbors(a.loc)]),siege=armySiege(a);if(siege)sites.add(siege.target);
     for(let j of sites){let list=c.near.get(j);if(!list)c.near.set(j,list=[]);list.push(a)}}
   }
  }
  if(c.near)source=c.near.get(i)||[];
 }
 let list=[],wars=new Map();
 for(let a of source){
  if(a.owner===h)continue;
  let checked=!Array.isArray(a.regiments);
  if(checked&&!(aiRegimentMass(a)>=.5))continue;
  let hostile;
  if(a.outlawHost)hostile=a.outlawTarget===i&&S.p[i].owner===h;
  else{if(!wars.has(a.owner))wars.set(a.owner,a.owner!==NEUTRAL&&kingdomAtWar(a.owner,h));hostile=wars.get(a.owner)}
  if(!hostile)continue;
  if(!c?.near&&!(a.loc===i||neighbors(a.loc).includes(i)||armySiege(a)?.target===i))continue;
  if(!checked&&!(aiRegimentMass(a)>=.5))continue;
  list.push(a)
 }
 return list.reduce((n,a)=>n+armyPower(a)*(armySiege(a)?.target===i?1.20:1),0)
}
function hmSeasonNeed(i,h,a){
 hmSeasonCount('need');let c=hmSeasonMemo(),key=i+':'+h,m=c?.need;
 if(c&&a){m=c.needArmy.get(a);if(!m)c.needArmy.set(a,m=new Map())}
 if(m?.has(key))return m.get(key);hmSeasonCount('needBuilds');let v=hmRawRivalNeed(i,h,a);if(m)m.set(key,v);return v
}
function hmSeasonPower(a,vs){
 hmSeasonCount('power');let c=hmSeasonMemo();
 if(!c||vs!=null||!a){hmSeasonCount('powerBuilds');return hmRawArmyPower(a,vs)}
 if(c.power.has(a))return c.power.get(a);
 hmSeasonCount('powerBuilds');let v=hmRawArmyPower(a,vs);c.power.set(a,v);return v
}
function hmSeasonMoveCost(i,j,a,assault){
 hmSeasonCount('costs');let c=hmSeasonMemo();
 if(!c||!a||a.owner<=0||a.owner>=NEUTRAL){hmSeasonCount('costBuilds');return hmRawMoveCost(i,j,a,assault)}
 let m=c.costs.get(a);if(!m)c.costs.set(a,m=new Map());let key=i+':'+j+':'+(assault?1:0);
 if(m.has(key))return m.get(key);hmSeasonCount('costBuilds');let v=hmRawMoveCost(i,j,a,assault);m.set(key,v);return v
}
function hmSeasonRoute(a,target){
 hmSeasonCount('routes');let c=hmSeasonMemo();if(!c){hmSeasonCount('routeBuilds');return hmRawRivalRoute(a,target)}
 if(a.loc===target)return [];
 let r=c.routes.get(a);
 if(!r){
  hmSeasonCount('routeBuilds');
  // Original Dijkstra tie is distance then province index, with strict
  // improvement. Siege destinations may be reached but never crossed. This
  // computes the same shortest path to every target in this unchanged view.
  let h=a.owner,dist=new Map([[a.loc,0]]),paths=new Map([[a.loc,[]]]),open=[a.loc];
  while(open.length){open.sort((i,j)=>dist.get(i)-dist.get(j)||i-j);let i=open.shift();
   if(i!==a.loc&&siegeAt(i))continue;
   for(let j of neighbors(i)){if(S.p[j].owner!==h||armiesAt(j).some(v=>v.owner!==h))continue;
    let cost=moveCost(i,j,a);if(cost>2)continue;let d=dist.get(i)+cost;if(d>=(dist.get(j)??Infinity))continue;
    dist.set(j,d);paths.set(j,[...paths.get(i),j]);if(!open.includes(j))open.push(j)}
  }
  c.routes.set(a,r=paths)
 }
 return r.has(target)?r.get(target).slice():null
}

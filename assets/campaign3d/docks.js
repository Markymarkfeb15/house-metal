// Buildable ferry infrastructure, separate from decorative harbors and from inland building slots.
// Ordinary sea lane: 2 MP. One friendly wharf: 1 MP. Both shores: 0.5 MP, like a land highway.
// Same-owner existing sea links only; naval blockades and hostile invasions continue to use their existing rules.
const HM_DOCK_RULES=Object.freeze({cost:250,seasons:1,ordinary:2,one:1,both:.5});
function hmDockBuilt(p){return p?.dock===true}
function hmDockJob(p){return p?.dockJob&&p.dockJob.owner===p.owner&&p.dockJob.left>0?p.dockJob:null}
function hmConstructionCount(p){return p.jobs.length+Number(!!hmDockJob(p))}
function hmDockMoveCost(i,j,owner){
 if(owner==null||owner===NEUTRAL||!seaCrossing(i,j)||S.p[i]?.owner!==owner||S.p[j]?.owner!==owner)return HM_DOCK_RULES.ordinary;
 let n=Number(hmDockBuilt(S.p[i]))+Number(hmDockBuilt(S.p[j]));
 return n===2?HM_DOCK_RULES.both:n===1?HM_DOCK_RULES.one:HM_DOCK_RULES.ordinary
}
function hmDockCrossingKind(i,j){
 let n=hmDockMoveCost(i,j,S.p[i]?.owner);
 return n===HM_DOCK_RULES.both?'Sea highway':n===HM_DOCK_RULES.one?'Dock crossing':'Sea crossing'
}
function hmDockNeighbors(i){return seaLinks.filter(e=>e.includes(i)).map(e=>e[0]===i?e[1]:e[0])}
function hmDockBlockers(p){
 let i=S.p.indexOf(p),why=[];
 if(i<0||!militaryPort(i))why.push('Requires a port on an established sea lane');
 if(!own(p))why.push('Requires a settlement you control');
 if(hmDockBuilt(p))why.push('Dock already complete');
 if(hmDockJob(p))why.push('Dock already under construction');
 if(S.tactical||siegeAt(i)||occupiedProvince(p))why.push('Unavailable during battle, siege or occupation');
 if(hmConstructionCount(p)>=capacity(p))why.push('Construction queue full');
 if(S.gold<HM_DOCK_RULES.cost)why.push('Need '+Math.ceil(HM_DOCK_RULES.cost-S.gold)+' more gold');
 return why
}
function hmBuildDock(i){
 let p=S.p[i];if(!p||i!==sel||hmDockBlockers(p).length)return false;
 S.gold-=HM_DOCK_RULES.cost;p.dockJob={owner:p.owner,left:HM_DOCK_RULES.seasons};save();render();return true
}
function hmDockCapture(i){let p=S.p[i];if(p?.dockJob&&p.dockJob.owner!==p.owner)delete p.dockJob}
function hmDockSeason(p){
 let job=hmDockJob(p);if(!job){if(p.dockJob)delete p.dockJob;return}
 // Construction uses the same completed-on-season-end timing as other settlement works.
 if(--job.left<=0){p.dock=true;delete p.dockJob;governorAchievement(S.p.indexOf(p),'build','dock completed');note(p.name+': Dock completed.')}
}
function hmDockLaneText(i,j,owner){
 let p=S.p[j],n=hmDockMoveCost(i,j,owner),friendly=p.owner===owner&&owner!==NEUTRAL;
 return '<small class="buildRequirement">'+bountyEsc(p.name)+' · '+(friendly?n+' MP'+(n===.5?' · Sea highway':hmDockBuilt(p)?' · Dock ready':''): '2 MP · Not controlled')+'</small>'
}
function hmDockBuildRow(p){
 let i=S.p.indexOf(p);if(i<0||!militaryPort(i)||!own(p))return '';
 let job=hmDockJob(p),built=hmDockBuilt(p),why=hmDockBlockers(p),routes=hmDockNeighbors(i).map(j=>hmDockLaneText(i,j,p.owner)).join('');
 let status=built?'Complete · waterfront infrastructure':job?'Under construction · '+job.left+' season left':'Not built · 250 G · 1 season',detail=built?'Your dock lowers friendly crossings to 1 MP; a dock on both shores makes a 0.5 MP sea highway.':'Build at either friendly shore for 1 MP instead of 2; both docks reduce travel to 0.5 MP. Uses a construction project, not a land building slot.';
 return '<div class="provinceBuildings hmDockBuild" data-dock-province="'+i+'"><div class="provinceBuilding upgradeBuilding"><span class="buildingGlyph" aria-hidden="true">⚓</span><div class="buildingCopy"><strong>Dock</strong><small>'+status+'</small><small class="buildRequirement">'+detail+'</small>'+routes+(!built&&!job&&why.length?'<div class="buildBlockers">'+why.map(t=>'<small>! '+t+'</small>').join('')+'</div>':'')+'</div><button class="dockBuildAction" style="min-height:48px!important;min-width:68px;flex:none;white-space:nowrap;margin-top:3px" '+(why.length?'disabled':'')+' aria-label="Build dock at '+bountyEsc(p.name)+'" onclick="hmBuildDock('+i+')">'+(built?'Built':job?'Building':'250 G')+'</button></div></div>'
}

// The ferry marks are a small live overlay, not new map geometry or a new paint-cache dependency.
// Native campaignSolid wharves share the existing shore model's materials, projection and house palette.
function hmDockSites(){
 let sites=[];
 for(let [i,j] of seaLinks){
  if(!hmDockBuilt(S.p[i])&&!hmDockBuilt(S.p[j]))continue;
  let lane=seaLane(i,j);
  for(let [k,l] of [[i,lane],[j,lane.slice().reverse()]]){
   if(!hmDockBuilt(S.p[k]))continue;
   let shore=l[0],water=l.find(p=>Math.hypot(p.x-shore.x,p.y-shore.y)>=3)||l.at(-1),dx=water.x-shore.x,dy=water.y-shore.y,d=Math.hypot(dx,dy);
   if(d<.1||sites.some(q=>q.i===k&&Math.hypot(q.x-shore.x,q.y-shore.y)<3))continue;
   let span=Math.hypot(l.at(-1).x-shore.x,l.at(-1).y-shore.y),decor=coastalFeatures().find(q=>q.i===k),close=!!decor&&Math.hypot(decor.x-shore.x,decor.y-shore.y)<7;
   sites.push({i:k,x:shore.x,y:shore.y,dx:dx/d,dy:dy/d,span,close})
  }
 }
 return sites
}
function hmDrawDockWharf(q){
 let p=S.p[q.i],art=realmArt[islandArtHouse(p.owner)]||realmArt[10],z=Math.min(.38,2.05/mapZoom,Math.max(.09,q.span/52)),a=Math.atan2(q.dy/.56,q.dx-q.dy*.34/.56)-Math.PI/2,angle=Math.round(a*16)/16,variant=q.i%3,roof=art.roof,stone=art.stone,trim=art.trim,wood='#94734c';
 ctx.save();ctx.translate(q.x+q.dx*(q.close?2:0),q.y+q.dy*(q.close?2:0));ctx.scale(z,z);
 cachedModel(ctx,'harbor:dock:'+p.owner+':'+variant+':'+q.close+':'+angle,126,126,63,63,g=>campaignSolid(g,({box,face,cone})=>{
   // Stone abutment; plank jetty with a proper T-berth, visible pilings, loading crane and cargo.
   box(0,0,-2,18,8,4,stone);
   for(let y=2;y<=27;y+=6)for(let x of [-4,4])box(x,y,-5,1.7,1.7,8,'#584b3b');
   box(0,12,0,11,29,3,wood);box(0,25,0,variant===1?28:23,6,3,wood);
   for(let y=-1;y<=25;y+=3)box(0,y,3,10.7,.24,.12,'#b09869');
   for(let x of [-9,0,9]){box(x,25,-4,1.9,2,9,trim);box(x,25,5,2.4,2.5,.8,'#d0ba7a')}
   // Timber mast, crossbeam and pulley above two loading crates.
   box(-8,16,3,1.4,1.4,12,trim);box(-3,16,14,11,1.2,1.4,wood);box(2,16,7,.45,.45,7,'#3f362c');box(2,16,5,2.8,2,2.4,'#a4885f');
   for(let [x,y] of [[3,6],[3,10],[-3,18]])box(x,y,3,2.6,2.4,2.3,'#ad8c58');
   // Harbor master's cabin on land, omitted when an existing decorative harbor is next to it.
   if(!q.close){box(-5,-6,0,10,9,7,stone);let X=6,Y=5.4,H=7,R=11.3;
    let f=[[ -5-X,-6-Y,H],[-5+X,-6-Y,H],[-5+X,-6,R],[-5-X,-6,R]];face(f,roof);face(f.slice().reverse(),roof);
    f=[[-5-X,-6,R],[-5+X,-6,R],[-5+X,-6+Y,H],[-5-X,-6+Y,H]];face(f,roof);face(f.slice().reverse(),roof);
    box(-5,-1.4,0,2.7,.45,4.6,trim);
   }
   // A navy house-color pennant and lantern signal identify a working transfer dock.
   box(7,5,1,.8,.8,15,trim);box(7,5,16,1.8,1.8,1.7,'#dbc483');
   let f=[[7,5,14],[14,5,12.9],[14,5,9],[7,5,10]];face(f,colors[p.owner]||roof);face(f.slice().reverse(),colors[p.owner]||roof);
   // A moored transport with a sail furled around the mast: visually distinct from passing fishing boats.
   let side=variant===2?-1:1,X=side*10.5,shape=[[X-2,8,-1],[X+2,8,-1],[X+3,11,0],[X+3,20,0],[X,25,0],[X-3,20,0],[X-3,11,0]];
   face(shape,'#61442c');face(shape.slice().reverse(),'#61442c');
   box(X,15.6,-1,4.7,11,2,'#946e46');box(X,15.6,1,4.1,10,1,'#b79a68');box(X,15.6,2,.7,.7,12,'#735139');box(X+1,15.6,9,2,1.6,5,'#d3c8a6')
  },angle));
 ctx.restore();
}
function hmDockTapped(x,y){if(mapZoom<2.5)return -1;let px=MAPW/Math.max(1,c.clientWidth),hit=hmDockSites().map(q=>({i:q.i,d:Math.hypot(x-q.x-q.dx*4,y-q.y-q.dy*4)})).filter(q=>q.d<14*px).sort((a,b)=>a.d-b.d)[0];return hit?.i??-1}
function hmDrawDockNetwork(){
 if(!S.p.some(hmDockBuilt))return;
 ctx.save();ctx.lineCap='round';ctx.lineJoin='round';let w=Math.max(.22,1.8/mapZoom);
 for(let [i,j] of seaLinks){
  let n=hmDockMoveCost(i,j,S.p[i]?.owner);if(n===2||(!inView(i)&&!inView(j)))continue;
  let l=seaLane(i,j);ctx.setLineDash([]);linePoints(l);ctx.strokeStyle='#163e48bd';ctx.lineWidth=w*2.8;ctx.stroke();linePoints(l);
  ctx.lineWidth=w*1.25;ctx.setLineDash(n===.5?[w*5,w*2]:[w*2.3,w*3]);ctx.strokeStyle=n===.5?'#f7dfa3':'#9ad3cc';ctx.stroke();
 }
 ctx.setLineDash([]);ctx.restore();
 for(let q of hmDockSites())if(inView(q.i))hmDrawDockWharf(q)
}

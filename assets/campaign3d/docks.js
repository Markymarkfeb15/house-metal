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
 let status=built?'Complete · waterfront infrastructure':job?'Under construction · '+job.left+' season left':'Not built · 250 G · 1 season',detail=built?'Your crossings from here cost 1 MP, or 0.5 MP with a dock on both shores.':'Your crossings from here cost 1 MP instead of 2, or 0.5 MP with a dock on both shores. It takes no building slot.';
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
// Where the ship can lie: on the side of the jetty with open water, and further out where the shore bends round it.
const hmDockBerths=new Map();
function hmDockBerth(q,angle,first){
 let key=[q.x,q.y,angle,q.close].join(':');if(hmDockBerths.has(key))return hmDockBerths.get(key);
 let cs=Math.cos(angle),sn=Math.sin(angle),z=Math.min(.55,q.span/65),out=q.close?2:0,best=null;
 for(let far of [0,9,17])for(let side of [first,-first]){
  let dry=0;for(let [x,y] of [[-5,4],[5,4],[-5,16],[5,16],[0,29]]){let u=(side*17+x)*cs-(y+far)*sn,v=(side*17+x)*sn+(y+far)*cs,X=q.x+q.dx*out+(u+v*.34)*z,Y=q.y+q.dy*out+v*.56*z;if(geom.polys.some(poly=>pointInPoly(X,Y,poly)))dry++}
  if(!best||dry<best.dry)best={side,far,dry};
 }
 hmDockBerths.set(key,best);return best
}
function hmDrawDockWharf(q){
 let p=S.p[q.i],art=realmArt[islandArtHouse(p.owner)]||realmArt[10],z=Math.min(.38,2.05/mapZoom,Math.max(.09,q.span/52))*(1+.5*Math.min(1,Math.max(0,(mapZoom-2)/4))),a=Math.atan2(q.dy/.56,q.dx-q.dy*.34/.56)-Math.PI/2,angle=Math.round(a*16)/16,variant=q.i%3,roof=art.roof,stone=art.stone,trim=art.trim,wood='#9d794e',dark='#554638',{side,far}=hmDockBerth(q,angle,variant===2?-1:1);
 // The projected waterward axis is aligned with the actual first segment of the sea lane.
 // Short channels retain clearance between opposite berths; no change to the authored sites or taps.
 z=Math.min(z,q.span/65);
 ctx.save();ctx.translate(q.x+q.dx*(q.close?2:0),q.y+q.dy*(q.close?2:0));ctx.scale(z,z);
 cachedModel(ctx,'harbor:dock:'+p.owner+':'+variant+':'+q.close+':'+angle+':'+side+':'+far,126,126,63,63,g=>{
   const cs=Math.cos(angle),sn=Math.sin(angle),project=(x,y)=>{let u=x*cs-y*sn,v=x*sn+y*cs;return [u+v*.34,v*.56]};
   // Soft shore contact, separate from the cold blue waterline beneath the piles.
   g.save();g.translate(...project(0,-4));modelShadow(g,q.close?9:15,5);g.restore();
   let berth=variant===1?24:20,end=berth/2-1,X=side*17,piles=[[-4.5,5],[4.5,5],[-4.5,15],[4.5,15],[-end,26],[end,26]];
   for(let [x,y] of piles){
    g.save();g.translate(...project(x,y));g.scale(1,.52);g.beginPath();g.ellipse(0,0,2.8,2.8,0,0,Math.PI*2);g.fillStyle='#204a53a8';g.fill();g.strokeStyle='#a4ccc2b8';g.lineWidth=.8;g.stroke();g.restore();
   }
   // The moored ship sits in its own dark water with a pale edge, a clear gap away from the jetty.
   g.beginPath();[[-3,5],[0,3],[3,5],[4.6,11],[4.6,20],[0,29],[-4.6,20],[-4.6,11]].forEach(([x,y],k)=>g[k?'lineTo':'moveTo'](...project(X+x,y+far)));g.closePath();g.fillStyle='#1d454e9c';g.fill();g.strokeStyle='#a4ccc270';g.lineWidth=.6;g.stroke();
   campaignSolid(g,({box,face,cone})=>{
    const two=(f,c)=>{face(f,c);face(f.slice().reverse(),c)};
    // A massive stone landing and broad, individually visible timber deck boards.
    box(0,-2,-1,14,8,4,stone);
    // Piles stop at the water, where their rings are; the deck's beams go board by board, so none hides a board.
    for(let [x,y] of piles){box(x,y,0,2.4,2.4,5,dark);box(x,y,5,2.9,2.9,.8,'#c7ab77')}
    for(let y of [1,5,9,13,17,21]){box(0,y,1.4,10.6,3.9,1.6,dark);box(0,y,3,11.8,3.6,.8,y%8===1?'#c3a16b':wood)}
    for(let x=-berth/2+2;x<berth/2;x+=4){box(x,26,1.4,3.9,6.2,1.6,dark);box(x,26,3,3.6,7.2,.8,(x+berth/2)%8===2?'#c3a16b':'#b09261')}
    // The crane stands on the far end, on the other side from the ship, and swings out over the sea.
    let cx=-side*5.5;
    box(cx,26,3.8,2,2,14,dark);
    box(cx-side*4,26,17,12,1.8,1.8,wood);
    two([[cx,26,10],[cx,26,12.4],[cx-side*5.4,26,17],[cx-side*7.4,26,17]],'#b08a54');
    box(cx-side*9,26,10,.6,.6,7,'#392f29');box(cx-side*9,26,7.4,2.9,2.6,2.6,'#c9a873');
    box(side*3.4,8,3.8,3.6,3.2,3,'#c9ad78');box(side*3.2,24.5,3.8,3.4,3,2.6,'#a88858');
    // A small trading ship: dark flared hull, pale rail, one square sail and a foresail, so it reads as a ship from every side.
    let Y=16+far,outline=[[-2.2,6],[2.2,6],[3.8,11],[3.6,19],[0,28],[-3.6,19],[-3.8,11]];
    let rim=outline.map(([x,y])=>[X+x,y+far,4]),keel=outline.map(([x,y])=>[X+x*.62,16.5+far+(y-16.5)*.86,0]);
    for(let k=0;k<rim.length;k++){
     let n=(k+1)%rim.length,u=rim[k],v=rim[n];face([keel[k],keel[n],v,u],'#5a3a28');
     two([u,v,[v[0],v[1],5],[u[0],u[1],5]],'#dcc48e');
    }
    face(rim.map(([x,y])=>[x,y,4]),'#94724a');
    box(X,Y,4,1,1,18,'#6b4c33');box(X,Y,19,10.6,.9,.9,'#7d5c3f');
    two([[X-5,Y+0.4,19],[X+5,Y+0.4,19],[X+4.3,Y+1.6,13.6],[X+3.7,Y+1,9],[X-3.7,Y+1,9],[X-4.3,Y+1.6,13.6]],'#f1e8cf');
    two([[X,Y+1,18.6],[X,Y+11,6],[X,Y+2.2,8]],'#e2d6b6');
    two([[X,Y,25.4],[X+side*6.6,Y,23.9],[X,Y,21.8]],colors[p.owner]||roof);box(X,Y,21,.55,.55,4.8,'#6b4c33');
    // The mooring rope, from the ship to the end of the jetty.
    two([[X-side*3.2,Y+4,4.6],[side*end,26,5.6],[side*end,26,6.1],[X-side*3.2,Y+4,5.1]],'#cbb88c');
    // A roofed storehouse on land only; the adjacent scenic harbor already has its own buildings.
    if(!q.close){
     let X=0,Y=-8,W=7,D=6,H=9,R=15;
     box(X,Y,0,12.8,10.8,H,stone);
     two([[X-W,Y-D,H],[X+W,Y-D,H],[X+W,Y,R],[X-W,Y,R]],roof);
     two([[X-W,Y,R],[X+W,Y,R],[X+W,Y+D,H],[X-W,Y+D,H]],roof);
     two([[X-W,Y-D,H],[X-W,Y+D,H],[X-W,Y,R]],trim);
     two([[X+W,Y-D,H],[X+W,Y+D,H],[X+W,Y,R]],trim);
     box(X,Y+D-.5,0,3.5,1,6,dark);
     for(let x of [-4.5,4.5])box(x,Y+D-.5,4,1.7,.8,2.4,'#d4b889');
    }
   },angle);
 });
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

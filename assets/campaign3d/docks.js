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
function hmDrawDockWharf(q){
 let p=S.p[q.i],art=realmArt[islandArtHouse(p.owner)]||realmArt[10],z=Math.min(.38,2.05/mapZoom,Math.max(.09,q.span/52))*(1+.5*Math.min(1,Math.max(0,(mapZoom-2)/4))),a=Math.atan2(q.dy/.56,q.dx-q.dy*.34/.56)-Math.PI/2,angle=Math.round(a*16)/16,variant=q.i%3,roof=art.roof,stone=art.stone,trim=art.trim,wood='#9d794e',dark='#554638',side=variant===2?-1:1;
 // The projected waterward axis is aligned with the actual first segment of the sea lane.
 // Short channels retain clearance between opposite berths; no change to the authored sites or taps.
 z=Math.min(z,q.span/65);
 ctx.save();ctx.translate(q.x+q.dx*(q.close?2:0),q.y+q.dy*(q.close?2:0));ctx.scale(z,z);
 cachedModel(ctx,'harbor:dock:'+p.owner+':'+variant+':'+q.close+':'+angle,126,126,63,63,g=>{
   const cs=Math.cos(angle),sn=Math.sin(angle),project=(x,y)=>{let u=x*cs-y*sn,v=x*sn+y*cs;return [u+v*.34,v*.56]};
   // Soft shore contact, separate from the cold blue waterline beneath the piles.
   g.save();g.translate(...project(0,-4));modelShadow(g,q.close?9:15,5);g.restore();
   for(let y of [5,15,25])for(let x of [-4.5,4.5]){
    g.save();g.translate(...project(x,y));g.scale(1,.52);g.beginPath();g.ellipse(0,0,2.8,2.8,0,0,Math.PI*2);g.fillStyle='#204a53a8';g.fill();g.strokeStyle='#a4ccc2b8';g.lineWidth=.8;g.stroke();g.restore();
   }
   campaignSolid(g,({box,face,cone})=>{
    const two=(f,c)=>{face(f,c);face(f.slice().reverse(),c)};
    // A massive stone landing and broad, individually visible timber deck boards.
    box(0,-2,-2,14,8,4,stone);
    for(let y of [5,15,25])for(let x of [-4.5,4.5]){
     box(x,y,-5,2.5,2.5,10,dark);box(x,y,5,2.9,2.9,.8,'#c7ab77');
    }
    box(0,13,1,11,28,2,dark);
    for(let y of [1,5,9,13,17,21,25])box(0,y,3,11.8,3.7,.8,y%8===1?'#c3a16b':wood);
    let berth=variant===1?24:20;
    box(0,26,1,berth,7,2,dark);
    for(let x=-berth/2+2;x<berth/2;x+=4)box(x,26,3,3.7,7.4,.8,'#b09261');
    for(let x of [-berth/2+1,berth/2-1]){box(x,26,-5,2.5,2.5,11,dark);box(x,26,6,2.9,2.9,1,'#c7ab77')}
    // Open triangular crane, raised horizontal jib, cable and hook clear of the deck.
    let cx=-side*4.2;
    box(cx,17,2,2.2,2.2,15,dark);
    box(cx+side*5,17,16,13,2,2,wood);
    two([[cx,16,7],[cx,16,12],[cx+side*5,16,17],[cx+side*7,16,17]],'#b08a54');
    box(cx+side*10,17,8,.65,.65,9,'#392f29');
    box(cx+side*10,17,7,1.9,1.5,1.4,'#544d40');
    box(-side*3,8,4,3.6,3,3,'#b49b6a');
    box(side*3,25,4,3.6,3.3,2.5,'#a88858');
    // A proper small clinker-built vessel: narrow keel, flared sides and pointed bow.
    let X=side*12.5,outline=[[-2,7],[2,7],[3.5,11],[3.5,20],[0,27],[-3.5,20],[-3.5,11]];
    let rim=outline.map(([x,y])=>[X+x,y,3]),keel=outline.map(([x,y])=>[X+x*.54,16+(y-16)*.85,-2]);
    for(let k=0;k<rim.length;k++){
     let n=(k+1)%rim.length;face([keel[k],keel[n],rim[n],rim[k]],'#68482f');
     let u=rim[k],v=rim[n];two([u,v,[v[0],v[1],4.1],[u[0],u[1],4.1]],'#b28f5a');
    }
    face(rim.map(([x,y])=>[x,y,2.8]),'#a68a60');
    box(X,11.5,3,5.4,1.5,1.3,'#d0b080');box(X,21,3,4.4,1.5,1.3,'#d0b080');
    box(X,16,3,.95,.95,15,'#70543b');
    box(X,16,16,9,1,1,'#856647');
    // Furled cream canvas still has the unmistakable silhouette of a sailing ship.
    box(X,16,14.4,8.1,1.65,1.5,'#e1d6b6');
    // A partly gathered square sail leaves the hull and deck visible from the front or side.
    two([[X-4,16,15.4],[X+4,16,15.4],[X+2.6,16.8,10.2],[X-1.4,16.9,10.9]],'#d7c7a2');
    two([[X-1.4,16.9,10.9],[X+2.6,16.8,10.2],[X+1.3,17,8.8],[X-.8,17,9.5]],'#baad8b');
    two([[X-side*3.4,10,3],[side*4.5,5,4.9],[side*4.5,5,5.6],[X-side*3.4,10,3.7]],'#8b7452');
    two([[X,16,18],[X+side*4,16,17],[X+side*2,16,15.5],[X,16,16]],colors[p.owner]||roof);
    two([[X,16,17],[X+side*1.2,11,3],[X+side*1.5,11,3],[X+.25,16,17]],'#77654b');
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

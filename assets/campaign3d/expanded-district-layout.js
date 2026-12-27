// Coordinated visual settlement reservation/reflow on the expanded campaign.
// Native civic halls and their masonry corridors have first choice of land;
// geography, gameplay links and province ownership remain authoritative.
function hmDistrictPlanData(i){let d=globalThis.hmExpandedDistrictPlans,w=typeof WORLD_WIDEN==='undefined'?0:WORLD_WIDEN;if(d?.factor!==WORLD_EXPANSION||(d.widen??0)!==w)return null;let q=d.plans?.[i];try{let p=S?.p?.[i];if(p&&(p.name!==q?.name||p.terrain!==q?.terrain))return null}catch{}return q||null}
// A flat visual shelf accommodates the same approved full districts on a mountainous seat.
// Only procedural decorative height is tapered; province terrain, roads, MP and battle rules remain unchanged.
let hmTerraceRowsCache=null;function hmDistrictTerraceSlope(i,x,y){let d=globalThis.hmExpandedDistrictPlans;if(!hmTerraceRowsCache||hmTerraceRowsCache.d!==d)hmTerraceRowsCache={d,rows:Object.values(d?.plans||{}).filter(q=>q.terrace)};let rows=i>=0?[hmDistrictPlanData(i)]:hmTerraceRowsCache.rows;let best=1;for(let q of rows){if(!q?.terrace||!q.terraceGround?.length||Math.hypot(x-q.site[0],y-q.site[1])>75||!pointInPoly(x,y,geom.polys[q.i]))continue;for(let b of q.terraceGround){let n=Math.hypot(Math.max(b.l-x,0,x-b.r),Math.max(b.t-y,0,y-b.b));if(n>=4)continue;let t=n/4;best=Math.min(best,t*t*(3-2*t));if(best===0)return 0}}return best}
function hmDistrictRoles(i){return Object.values(hmDistrictPlanData(i)?.roles||{})}
function hmDistrictParts(i,key='visual'){return hmDistrictRoles(i).flatMap(p=>(p.parts||[]).map(q=>q[key]).filter(Boolean))}
function hmDistrictClearance(i,q,key='visual'){let d=Infinity;for(let b of hmDistrictParts(i,key))d=Math.min(d,Math.hypot(Math.max(b.l-q.x,0,q.x-b.r),Math.max(b.t-q.y,0,q.y-b.b)));return d}
function hmDistrictTreeReservations(i){return hmDistrictParts(i).map(b=>({x:(b.l+b.r)/2,y:(b.t+b.b)/2,r:Math.hypot(b.r-b.l,b.b-b.t)/2+.45}))}
const hmRoadBoxCache=new WeakMap();
function hmDistrictRoadBoxes(i){let row=hmDistrictPlanData(i);if(!row)return [];if(hmRoadBoxCache.has(row))return hmRoadBoxCache.get(row);let boxes=Object.values(row.roles).flatMap(p=>p.parts.map((v,k)=>{let b=v.ground,hull=k===0?p.hallHull:p.roadHull,poly=hull?.map(([x,y])=>({x,y}));return {l:b.l-.6,r:b.r+.6,t:b.t-.6,b:b.b+.6,poly,pad:.6}}));hmRoadBoxCache.set(row,boxes);return boxes}
function hmPointInBox(q,b){if(q.x<=b.l||q.x>=b.r||q.y<=b.t||q.y>=b.b)return false;if(!b.poly)return true;return pointInPoly(q.x,q.y,b.poly)||b.poly.some((v,i)=>reliefSegmentDistance(q.x,q.y,v,b.poly[(i+1)%b.poly.length])<b.pad)}
function hmSegmentBox(a,b,r){let t0=0,t1=1,dx=b.x-a.x,dy=b.y-a.y;for(let [p,d,l,h] of [[a.x,dx,r.l,r.r],[a.y,dy,r.t,r.b]]){if(Math.abs(d)<1e-9){if(p<l||p>h)return false;continue}let u=(l-p)/d,v=(h-p)/d;if(u>v)[u,v]=[v,u];t0=Math.max(t0,u);t1=Math.min(t1,v);if(t0>t1)return false}if(t1<0||t0>1)return false;if(!r.poly)return true;if(hmPointInBox(a,r)||hmPointInBox(b,r))return true;return r.poly.some((v,i)=>{let w=r.poly[(i+1)%r.poly.length];return !!segmentCross(a,b,v,w)||Math.min(reliefSegmentDistance(v.x,v.y,a,b),reliefSegmentDistance(w.x,w.y,a,b),reliefSegmentDistance(a.x,a.y,v,w),reliefSegmentDistance(b.x,b.y,v,w))<r.pad})}

const hmRoadReflowStats={changed:0,failures:[]};
function hmRoadJunction(i,q,center,gate){let boxes=hmDistrictRoadBoxes(i);if(!boxes.some(b=>hmPointInBox(q,b)))return q;for(let n=1;n<=20;n++){for(let sign of [-1,1]){let t=.05*n*sign,u={x:q.x+(gate.x-center.x)*t,y:q.y+(gate.y-center.y)*t};if(pointInPoly(u.x,u.y,geom.polys[i])&&!boxes.some(b=>hmPointInBox(u,b)))return u}}return center}
function hmReflowRoad(i,pts,optional=false){
 let boxes=hmDistrictRoadBoxes(i);if(!boxes.length||pts.length<2)return pts;
 if(!pts.slice(1).some((q,j)=>boxes.some(b=>hmSegmentBox(pts[j],q,b))))return pts;
 let a=pts[0],b=pts.at(-1),poly=geom.polys[i],nodes=[a,b],used=new Set([a.x.toFixed(3)+','+a.y.toFixed(3),b.x.toFixed(3)+','+b.y.toFixed(3)]);
 const inside=q=>pointInPoly(q.x,q.y,poly)&&!boxes.some(b=>hmPointInBox(q,b)),add=q=>{let k=q.x.toFixed(3)+','+q.y.toFixed(3);if(!used.has(k)&&inside(q)){used.add(k);nodes.push(q)}};
 const clear=(u,v)=>{if(boxes.some(r=>hmSegmentBox(u,v,r)))return false;let d=Math.hypot(v.x-u.x,v.y-u.y),n=Math.max(2,Math.ceil(d/1.1));for(let j=1;j<n;j++){let t=j/n;if(t*d<.55||(1-t)*d<.55)continue;if(!pointInPoly(u.x+(v.x-u.x)*t,u.y+(v.y-u.y)*t,poly))return false}return true};
 if(clear(a,b)){hmRoadReflowStats.changed++;return [a,b]}
 // Original legal road samples preserve routes around narrow/concave land;
 // nearby offset obstacle vertices allow the walk to take a masonry detour.
 for(let q of pts.slice(1,-1))add(q);
 for(let r of boxes){for(let x of [r.l-.16,(r.l+r.r)/2,r.r+.16])for(let y of [r.t-.16,(r.t+r.b)/2,r.b+.16])add({x,y});if(r.poly){let c={x:r.poly.reduce((n,p)=>n+p.x,0)/r.poly.length,y:r.poly.reduce((n,p)=>n+p.y,0)/r.poly.length};for(let v of r.poly){let dx=v.x-c.x,dy=v.y-c.y,d=Math.hypot(dx,dy)||1;add({x:v.x+dx/d*.95,y:v.y+dy/d*.95})}}}
 for(let q of provinceAnchorCandidates(i).filter(q=>q.margin>1.1).slice(0,35))add(q);
 function search(){let dist=Array(nodes.length).fill(Infinity),prev=Array(nodes.length).fill(-1),seen=new Set();dist[0]=0;
  while(seen.size<nodes.length){let n=-1;for(let j=0;j<nodes.length;j++)if(!seen.has(j)&&(n<0||dist[j]<dist[n]))n=j;if(n<0||!Number.isFinite(dist[n]))break;if(n===1){let p=[],j=1;while(j>=0){p.unshift(nodes[j]);j=prev[j]}return p}seen.add(n);for(let j=1;j<nodes.length;j++){if(seen.has(j))continue;let d=dist[n]+Math.hypot(nodes[n].x-nodes[j].x,nodes[n].y-nodes[j].y);if(d<dist[j]&&clear(nodes[n],nodes[j])){dist[j]=d;prev[j]=n}}}return null}
 let path=search();
 if(!path&&!boxes.some(r=>hmPointInBox(a,r)||hmPointInBox(b,r))){
  // Second pass: distributed polygon-boundary waypoints and a bounded native
  // lattice, not merely the 35 points clustered in the broadest part of land.
  const rank=q=>Math.min(...pts.slice(1).map((v,j)=>reliefSegmentDistance(q.x,q.y,pts[j],v)));
  for(let q of provinceAnchorCandidates(i).filter(q=>q.margin>.4).sort((a,b)=>rank(a)-rank(b)).slice(0,100))add(q);
  for(let q of poly){for(let k=0;k<8;k++){let angle=k*Math.PI/4,v={x:q.x+.9*Math.cos(angle),y:q.y+.9*Math.sin(angle)};if(inside(v)){add(v);break}}if(nodes.length>230)break}
  path=search();
 }
 if(path){hmRoadReflowStats.changed++;return path}
 // A purely ornamental local footpath can be omitted, unlike a true campaign
 // route whose unchanged adjacency still requires its visible path.
 if(optional)return [];
 if(hmRoadReflowStats.failures.length<100)hmRoadReflowStats.failures.push({i,a,b,endpoint:boxes.some(r=>hmPointInBox(a,r)||hmPointInBox(b,r)),nodes:nodes.length});return pts
}

// An existing territorial tower remains its own building and province. Only
// its decorative point is selected away from a fully developed civic site.
function hmCivicTowerPoint(i,site,desired){
 if(!hmDistrictPlanData(i))return null;let p=S.p[i],poly=geom.polys[i],parts=hmDistrictParts(i),reserved=[{l:site.x-18,r:site.x+18,t:site.y-22,b:site.y+9},...parts],points=[];
 if(specialtyOf(i)){let q=specialtySite(i);points.push([q,SPECIALTY_MAP.room])}points.push([beaconSite(i),4]);for(let q of strategicSites())if(q.i===i)points.push([q,3.5]);for(let l of landmarks){let q=landmarkPosition(l);if(q.i===i)points.push([q,8])}
 for(let q of geographicFieldSites(i))points.push([q,8.7*q.z+1]);for(let q of provinceScenery(i))points.push([q,7]);for(let q of regionalSites(i))points.push([q,7]);for(let q of marketPlaces(i,site,.38))points.push([q,MARKET.wide*.38*.8]);
 let candidates=[...provinceAnchorCandidates(i),...detailSites(i)].sort((a,b)=>Math.hypot(a.x-desired.x,a.y-desired.y)-Math.hypot(b.x-desired.x,b.y-desired.y)),best=null,score=Infinity;
 const search=list=>{for(let q of list){let box={l:q.x-3.6,r:q.x+3.6,t:q.y-12,b:q.y+3};if(reserved.some(b=>civicOverlap(box,b,.75))||points.some(([v,r])=>civicDist(v,box)<r+.6)||provinceClearance(q,poly)<3.7||sceneWaterDistance(i,q)<3.5||artRoadDistance(i,q)<3.5||massifHeight(q.x,q.y)>2||ashborneRidgeFootprint(q,2)||ashborneVolcanoSample(q.x,q.y,ashborneVolcanoSite()).z>1.4)continue;let z=p.terrain==='mountain'?mountainRelief(i).elevation(q.x,q.y):0,val=Math.hypot(q.x-desired.x,q.y-desired.y)+z*3;if(val<score){score=val;best={x:q.x,y:q.y};if(z<1)break}}};search(candidates);if(!best){let b=provinceBounds[i],fine=[];for(let y=b.y0+1;y<b.y1;y+=1.6)for(let x=b.x0+1;x<b.x1;x+=1.6)if(pointInPoly(x,y,poly))fine.push({x,y});fine.sort((a,b)=>Math.hypot(a.x-desired.x,a.y-desired.y)-Math.hypot(b.x-desired.x,b.y-desired.y));search(fine)}
 return best;
}

// Existing land approaches retain original fast/direct way. If a widened
// concave coast needs finer bends, the fallback samples all actual border
// vertices in a shallow inward strip and finds a true inside-land path.
function hmLandWay(a,b,i){
 let poly=geom.polys[i],inside=(p,q)=>{let l=Math.hypot(q.x-p.x,q.y-p.y),n=Math.max(2,Math.ceil(l/1.2));for(let k=1;k<n;k++){let t=k/n;if(t*l<.6||(1-t)*l<.6)continue;if(!pointInPoly(p.x+(q.x-p.x)*t,p.y+(q.y-p.y)*t,poly))return false}return true};if(inside(a,b))return [a,b];
 let nodes=[a],n=poly.length;
 function addBorder(step,offsets){for(let k=0;k<n;k+=step){let p=poly[(k+n-1)%n],v=poly[k],q=poly[(k+1)%n],dx=q.x-p.x,dy=q.y-p.y,l=Math.hypot(dx,dy)||1;for(let s of offsets){let c={x:v.x-dy/l*s,y:v.y+dx/l*s};if(pointInPoly(c.x,c.y,poly)){nodes.push(c);break}}}}
 function search(){let list=[...nodes,b],far=list.map(()=>Infinity),from=list.map(()=>-1),done=new Set();far[0]=0;for(;;){let u=-1;for(let k=0;k<list.length;k++)if(!done.has(k)&&far[k]<Infinity&&(u<0||far[k]<far[u]))u=k;if(u<0)return null;if(u===list.length-1)break;done.add(u);for(let k=0;k<list.length;k++){if(done.has(k))continue;let d=far[u]+Math.hypot(list[k].x-list[u].x,list[k].y-list[u].y)+.4;if(d<far[k]&&inside(list[u],list[k])){far[k]=d;from[k]=u}}}let way=[];for(let k=list.length-1;k>=0;k=from[k])way.unshift(list[k]);return way}
 addBorder(Math.max(1,Math.floor(n/44)),[-2.4,2.4]);let way=search();
 if(!way){addBorder(1,[-.8,.8,-1.6,1.6,-2.4,2.4,-4,4]);for(let q of provinceAnchorCandidates(i).filter(q=>q.margin>.5).slice(0,60))nodes.push(q);way=search()}
 if(!way)return [a,b];let soft=sampleWaterCurve(way);return soft.every((p,k)=>!k||k===soft.length-1||pointInPoly(p.x,p.y,poly))&&soft.slice(1).every((p,k)=>inside(soft[k],p))?soft:way
}

// Some historical painted border chains are not exact polygon edges. The
// expansion makes their old discrepancy visible. A roadless approach must
// cross at a vertex genuinely shared by both provinces, rather than stray
// into the next province early. Exact original gates are left untouched.
function hmSharedTrackGate(i,j,g){let a=geom.polys[i],b=geom.polys[j],gap=poly=>Math.min(...poly.map((p,k)=>reliefSegmentDistance(g.x,g.y,p,poly[(k+1)%poly.length])));if(gap(a)<.6&&gap(b)<.6)return g;let best=null,d=Infinity;for(let p of a){let dd=Math.hypot(p.x-g.x,p.y-g.y);if(dd<d&&b.some(q=>Math.hypot(q.x-p.x,q.y-p.y)<.002)){best=p;d=dd}}return best||g}

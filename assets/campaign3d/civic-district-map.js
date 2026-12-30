// Campaign civic buildings are entirely decorative. All geometry is in the
// existing castle painter coordinate system, and every external anchor is a
// prevalidated geographic point. An invalid/missing asset uses the old castle.
const CIVIC_ROLES=['barracks','armory','stables','magetower'];
const CIVIC_SCALE={barracks:1.95*1.15,armory:2.05*1.15,stables:1.84*1.15,magetower:1.65*1.15};
const CIVIC_C=Math.cos(-24*Math.PI/180),CIVIC_S=Math.sin(-24*Math.PI/180);
const civicP=(x,z,h=0)=>({x:CIVIC_C*x+CIVIC_S*z,y:.6*(-CIVIC_S*x+CIVIC_C*z)-.8*h});
const civicUnproject=(x,y)=>({x:CIVIC_C*x-CIVIC_S*y/.6,z:CIVIC_S*x+CIVIC_C*y/.6});
function civicBounds(points){return {l:Math.min(...points.map(p=>p.x)),r:Math.max(...points.map(p=>p.x)),t:Math.min(...points.map(p=>p.y)),b:Math.max(...points.map(p=>p.y))}}
function civicBox(box,scale,origin,h=0){let [l,r,t,b]=box,points=[];for(let x of [l,r])for(let z of [t,b])for(let y of [0,h]){let p=civicP(x,z,y);points.push({x:origin.x+p.x*scale,y:origin.y+p.y*scale})}return civicBounds(points)}
function civicDist(p,r){return Math.hypot(Math.max(r.l-p.x,0,p.x-r.r),Math.max(r.t-p.y,0,p.y-r.b))}
function civicReservedOverlap(a,b,pad=0){return b.l!=null?civicOverlap(a,b,pad):civicDist(b,a)<b.r+pad}
function civicOverlap(a,b,pad=0){return a.l<b.r+pad&&a.r>b.l-pad&&a.t<b.b+pad&&a.b>b.t-pad}
function civicHouse(p){return p.owner!==NEUTRAL&&CASTLE_STILL[actualHouseId(p.owner)]||'free'}
function civicLevel(p,role){return Math.max(0,Math.min(6,Math.floor(p.b?.[3+CIVIC_ROLES.indexOf(role)]||0)))}
function civicMaxHall(role,side,variant='full'){let data=globalThis.hmCivicData;if(!data)return null;let all=Object.values(variant==='narrow'?data.compactHall:data.hall).flatMap(h=>Object.values(h[role])),u=CIVIC_SCALE[role],x=Math.max(...all.map(b=>b.width))*u/2+.45,z=Math.max(...all.map(b=>b.length))*u/2+.45,h=Math.max(...all.map(b=>b.height))*u;return variant==='full'&&(side==='right'||side==='left')?{x:z,z:x,h}:{x,z,h}}
function civicPlanCandidate(i,role,side,kmax,site,origin,shift=0,variant='full'){
 let data=hmCivicData,env=civicMaxHall(role,side,variant),[mx,mz]=data.maxWall,lateral=side==='right'||side==='left',rear=side.startsWith('rear'),x=lateral?(side==='right'?1:-1)*(mx+3.15+env.x):(side.endsWith('left')?-8.4:8.4)+shift,z=lateral?3.4+shift:(rear?-1:1)*(mz+3.15+env.z),d=civicP(x,z),anchor={x:origin.x+d.x*kmax,y:origin.y+d.y*kmax},box=[-env.x,env.x,-env.z,env.z],ground=civicBox(box,kmax,anchor),visual=civicBox(box,kmax,anchor,env.h);
 // The outside corridor follows the visible terrace corner. The earlier part
 // stays inside the castle's existing reservation; only its exterior is new.
 let t=lateral?z+env.z-1.9:x+env.x-1.9,w=1.67,road=lateral?(side==='right'?[mx,x-env.x,t-w,t+w]:[x+env.x,-mx,t-w,t+w]):(rear?[t-w,t+w,z+env.z,-mz]:[t-w,t+w,mz,z-env.z]),rbox=civicBox(road,kmax,origin,1.915),rground=civicBox(road,kmax,origin);
 let parts=[{ground,visual},{ground:rground,visual:rbox}];ground={l:Math.min(ground.l,rground.l),r:Math.max(ground.r,rground.r),t:Math.min(ground.t,rground.t),b:Math.max(ground.b,rground.b)};
 visual={l:Math.min(visual.l,rbox.l),r:Math.max(visual.r,rbox.r),t:Math.min(visual.t,rbox.t),b:Math.max(visual.b,rbox.b)};
 // Samples are native rotated ground quads, not a rectangular pixel false fit.
 let samples=[];for(let [rect,at] of [[box,anchor],[road,origin]]){let [l,r,t,b]=rect;for(let x=l;x<=r+.001;x+=.6)for(let z=t;z<=b+.001;z+=.6){let p=civicP(x,z);samples.push({x:at.x+p.x*kmax,y:at.y+p.y*kmax})}for(let x of [l,r])for(let z of [t,b]){let p=civicP(x,z);samples.push({x:at.x+p.x*kmax,y:at.y+p.y*kmax})}}
 return {i,role,side,anchor:[anchor.x,anchor.y],site:[site.x,site.y],ground,visual,parts,samples,maxScale:kmax,env,shift,variant};
}
function civicGroundReliefClear(i,q){return massifHeight(q.x,q.y)<1.4&&!ashborneRidgeFootprint(q,.45)&&!(S.p[i].terrain==='mountain'&&mountainRelief(i).elevation(q.x,q.y)>1.3)}
function civicCandidateSafe(plan,res,marketRes,neighbors,labels){
 let {i,ground,visual,samples,site,parts}=plan,poly=geom.polys[i];
 if(res.some(o=>parts.some(q=>civicReservedOverlap(q.ground,o,.18)||civicReservedOverlap(q.visual,o,.18)))){plan.rejection='scenery';return null}if(marketRes.some(o=>parts.some(q=>civicReservedOverlap(q.visual,o,.18)))){plan.rejection='market';return null}if(neighbors.some(o=>parts.some(q=>civicOverlap(q.visual,o,.25)))){plan.rejection='neighbor';return null}
 let clear=plan.baseClear??Infinity;
 if(plan.baseClear==null)for(let s of samples){if(!pointInPoly(s.x,s.y,poly)||!civicGroundReliefClear(plan.i,s)){plan.rejection='province';return null}let q=Math.min(provinceClearance(s,poly),sceneWaterDistance(i,s),artRoadDistance(i,s),farmRoadDistance(i,s));if(q<.48){plan.rejection='water/road/boundary';return null}clear=Math.min(clear,q)}
 // Nameplate remains close to its original castle. The chosen offset is
 // fixed, independent of building levels, capture and zoom. Only accept a
 // move if it introduces no new reserved-object/name/neighbor collision.
 let options=plan.labelOffset?[plan.labelOffset]:[[0,0],[-2,0],[2,0],[-4,0],[4,0],[0,2],[-2,2],[2,2],[-4,2],[4,2],[0,3]];
 let shifted=null;for(let [dx,dy] of options){if(labels.some(label=>{let b={l:label.l+dx,r:label.r+dx,t:label.t+dy,b:label.b+dy};return parts.some(q=>civicOverlap(q.visual,b,.18))||((dx||dy)&&(res.some(o=>civicReservedOverlap(b,o)&&!civicReservedOverlap(label,o))||neighbors.some(o=>civicOverlap(b,o)&&!civicOverlap(label,o))||marketRes.some(o=>civicReservedOverlap(b,o)&&!civicReservedOverlap(label,o))))}))continue;shifted=[dx,dy];break}
 if(!shifted){plan.rejection='label';return null}plan.labelOffset=shifted;plan.baseClear=clear;return clear;
}
function civicFarmClass(n){n=Math.max(0,Math.min(6,n||0));return n<=1?n:Math.floor(n/2)*2}
function civicMarketClass(n){return Math.min(6,n||0)>=6?6:Math.min(3,n||0)}
function civicPlan(i,p=S.p[i]){
 let d=globalThis.hmCivicData,plan=d?.plans?.[i];if(!globalThis.hmCivicCompact||!globalThis.hmCivicAssignment||!plan||p?.name!==plan.name||!isCapital(i)||p.terrain!==plan.terrain||regionalLandscape(i)!==plan.region||!plan.safeStates.includes(civicFarmClass(p.b[1])+':'+civicMarketClass(p.b[2])))return null;
 let q=drySettlementSite(i);if(Math.hypot(q.x-plan.site[0],q.y-plan.site[1])>.05)return null;
 if(towerAt(i))return null;for(let [j,v] of S.p.entries())if(j!==i&&v.extraCastle){let a=drySettlementSite(j);if(civicOverlap(plan.visual,{l:a.x-17,r:a.x+17,t:a.y-21,b:a.y+8},.3))return null}
 return plan;
}
function civicPlans(i,p=S.p[i]){let expanded=hmDistrictPlanData(i);if(expanded&&p.name===expanded.name&&p.terrain===expanded.terrain&&isCapital(i))return Object.values(expanded.roles||{});let single=civicPlan(i,p);return single?[single]:[]}
function civicExternalReservation(i){if(startupOverview||mapZoom<4.5)return null;let p=S.p[i],plan=civicPlan(i,p);if(!plan||!civicLevel(p,plan.role))return null;let b=plan.ground;return {x:(b.l+b.r)/2,y:(b.t+b.b)/2,r:Math.hypot(b.r-b.l,b.b-b.t)/2+.12}}
// Each donor's largest level controls its interior fit. The cell and role
// assignment are fixed for a castle layout, even when its buildings are empty.
const civicClipped=new Map();let civicClippedBytes=0;
function civicCompactData(art){return globalThis.hmCivicCompact?.layouts?.[art.variant]?.[art.stage]}
function civicFit(h,role,cell){
 let models=Object.values(hmCivicData.hall[h][role]),[l,t,r,b]=cell.box;
 return Math.min((r-l)/Math.max(...models.map(v=>v.width)),(b-t)/Math.max(...models.map(v=>v.length)),cell.height/Math.max(...models.map(v=>v.height)))*.95;
}
function civicInteriorOrder(layout,h){
 // Give the broad flat courtyards to the yard buildings and the taller cell
 // to the tower, using a fixed maximum-tier envelope rather than current rank.
 let cells=layout.cells,remaining=[0,1,2,3],assignment={};for(let role of ['magetower','stables','barracks','armory']){
  remaining.sort((a,b)=>civicFit(h,role,cells[b])-civicFit(h,role,cells[a])||a-b);
  assignment[role]=remaining.shift()
 }return assignment;
}
function civicClippedDonor(art,h,role,level,cell,baseId,choice,tint){
 let idx=choice.cell,source=choice.source==='compact'?'compact':'halls',view=choice.facing,u=choice.scale,
  models=source==='compact'?hmCivicData.compactHall:hmCivicData.hall,d=models[h][role][level],cx=d.center[0],cz=d.center[2];
 // Newly conquered frontier keeps retain their seeded regional court. Fit the
 // Diamond donor uniformly at all tiers inside that original cell (no tapering).
 if(h==='diamond'&&art.variant.includes('-free-')){let all=Object.values(models[h][role]),[l,t,r,b]=cell.box;u=Math.min(u,(r-l-.08)/Math.max(...all.map(v=>view?v.length:v.width)),(b-t-.08)/Math.max(...all.map(v=>view?v.width:v.length)),(cell.height-.04)/Math.max(...all.map(v=>v.height)))}
 if(view)[cx,cz]=[cz,-cx];
 let o=civicP(cell.center[0]-cx*u,cell.center[1]-cz*u,(cell.groundY||0)-d.min[1]*u),
  key=[art.variant,art.stage,h,role,level,idx,source,view,tint].join('|'),hit=civicClipped.get(key);
 if(hit){civicClipped.delete(key);civicClipped.set(key,hit);return hit}
 let donor=stillPic('castle-campaign-civic-'+source+'-'+h,role+'-'+level+'-'+view,tint),oc=stillPic(baseId,cell.view||art.stage+'-occlude-'+idx);if(!donor||!oc)return null;
 // A compact hall retains a tiny stone-paved civic court inside its exact
 // original decorative envelope. If the measured cell has unused depth in
 // front of the largest tier, a short pair of capped walls frames its entry.
 // Native foreground masking applies to both court and donor.
 let pp=donor.ppm/u,[l,t,r,b]=cell.box,y=cell.groundY||0,m=.04;
 let court=civicBox([l+m,r-m,t+m,b-m],1,{x:0,y:0},.32),L=Math.floor(Math.min(court.l*pp,o.x*pp-donor.ox))-1,T=Math.floor(Math.min(court.t*pp,o.y*pp-donor.oy))-1,
  R=Math.ceil(Math.max(court.r*pp,o.x*pp-donor.ox+donor.w))+1,B=Math.ceil(Math.max(court.b*pp,o.y*pp-donor.oy+donor.h))+1;
 let cv=document.createElement('canvas');cv.width=R-L;cv.height=B-T;let a=cv.getContext('2d');if(!a)return null;
 let pal=hmCivicData.palette[h],poly=(points,color)=>{a.beginPath();for(let [n,[x,z,h]] of points.entries()){let v=civicP(x,z,h);if(n)a.lineTo(v.x*pp-L,v.y*pp-T);else a.moveTo(v.x*pp-L,v.y*pp-T)}a.closePath();a.fillStyle=color;a.fill()};
 poly([[l+m,t+m,y+.025],[r-m,t+m,y+.025],[r-m,b-m,y+.025],[l+m,b-m,y+.025]],pal.stone);
 let maxD=Math.max(...Object.values(models[h][role]).map(v=>view?v.width:v.length))*u,margin=(b-t-maxD)/2-.06,center=cell.center[0],w=Math.min((r-l)*.46,1.22);
 // Pavers run down the open approach only; low paired rails stay well inside
 // original cell and clear the donor's maximum projected footprint.
 if(margin>.22&&w>.35){let front=b-.06,start=b-margin;if(front>start+.08){
   poly([[center-w,start,y+.04],[center+w,start,y+.04],[center+w,front,y+.04],[center-w,front,y+.04]],pal.light);
   let ww=Math.min(.12,(r-l)*.045),height=Math.min(.28,cell.height*.12);
   for(let x of [center-w-ww,center+w]){if(x<l+.04||x+ww>r-.04)continue;poly([[x,start,y+.04],[x+ww,start,y+.04],[x+ww,front,y+.04],[x,front,y+.04]],pal.stone);
    poly([[x,front,y+.04],[x+ww,front,y+.04],[x+ww,front,y+height],[x,front,y+height]],pal.dark);
    poly([[x,start,y+height],[x+ww,start,y+height],[x+ww,front,y+height],[x,front,y+height]],pal.light);
   }
 }}
 a.drawImage(donor.cv,o.x*pp-donor.ox-L,o.y*pp-donor.oy-T);a.globalCompositeOperation='destination-out';
 a.drawImage(oc.cv,-oc.ox/oc.ppm*pp-L,-oc.oy/oc.ppm*pp-T,oc.w/oc.ppm*pp,oc.h/oc.ppm*pp);
 a.globalCompositeOperation='source-over';hit={...donor,w:cv.width,h:cv.height,ox:-L,oy:-T,cv,origin:{x:0,y:0},u,bytes:cv.width*cv.height*4};
 civicClipped.set(key,hit);civicClippedBytes+=hit.bytes;
 while(civicClippedBytes>8e6&&civicClipped.size>1){let [k,v]=civicClipped.entries().next().value;civicClipped.delete(k);civicClippedBytes-=v.bytes}
 return hit;
}
const civicWallEntries=new WeakMap();function civicClosestWall(field,tangent,range=true){let entries=civicWallEntries.get(field);if(!entries){entries=Object.entries(field).filter(([,v])=>!range||v?.length).map(([t,v])=>[+t,v]);civicWallEntries.set(field,entries)}let best=null,dist=Infinity;for(let e of entries){let d=Math.abs(e[0]-tangent);if(d<dist){dist=d;best=e}}return best}
function civicFacePoint(layout,house,stage,side,tangent){
 let d=layout?.wallFaces,field=side==='right'||side==='left'?d?.xAtZ:d?.zAtX;if(field){let v=civicClosestWall(field,tangent);if(v)return {face:side==='left'||side.startsWith('rear')?v[1][0]+.25:v[1][1]-.25,tangent:v[0]}}
 const fallback=hmCivicData.walls[house][+stage-1].faces[side]||{},v=civicClosestWall(fallback,tangent,false);return {face:v?.[1]-.06,tangent:v?.[0]};
}
function civicFace(layout,h,stage,side,tangent){return civicFacePoint(layout,h,stage,side,tangent).face}
// Where an exactly fixed geographic hall lies beyond the changing wall's end,
// the enclosed stone walk meets an actual native wall face diagonally.
function civicAngledWalk(side,hall,face,fromTan,toTan){let lateral=side==='left'||side==='right',rear=side.startsWith('rear'),A=lateral?[side==='left'?hall[1]:hall[0],fromTan]:[fromTan,rear?hall[3]:hall[2]],B=lateral?[face,toTan]:[toTan,face],dx=B[0]-A[0],dz=B[1]-A[1],n=Math.hypot(dx,dz);if(n<.3)return null;let u=[dx/n,dz/n],v=[-u[1],u[0]],P=(t,w)=>[A[0]+u[0]*t+v[0]*w,A[1]+u[1]*t+v[1]*w],points=[P(0,-1.67),P(n,-1.67),P(n,1.67),P(0,1.67)];return {A,B,n,P,points}}
function civicExterior(art,layout,p,i,role,level,plan,h,geometryOnly=false){
 let z=settlementMapScale(i),k=art.k*z,site=drySettlementSite(i),origin={x:site.x,y:site.y-8*mapIconScale()+2*z},a=civicUnproject((plan.anchor[0]-origin.x)/k,(plan.anchor[1]-origin.y)/k),side=plan.side,lateral=side==='right'||side==='left',narrow=plan.variant==='narrow',rot=!narrow&&lateral,rear=side.startsWith('rear'),d=(narrow?hmCivicData.compactHall:hmCivicData.hall)[h][role][level],u=CIVIC_SCALE[role],
  wx=(rot?d.length:d.width)*u/2+.45,wz=(rot?d.width:d.length)*u/2+.45,tx=a.x+wx-1.9,tz=a.z+wz-1.9,
  hall=[a.x-wx,a.x+wx,a.z-wz,a.z+wz],tangent=lateral?tz:tx,contact=civicFacePoint(layout,h,art.stage,side,tangent),face=contact.face,
  straight=lateral?(side==='right'?[face,hall[0],tz-1.24,tz+1.24]:[hall[1],face,tz-1.24,tz+1.24]):(rear?[tx-1.24,tx+1.24,hall[3],face]:[tx-1.24,tx+1.24,face,hall[2]]),pic=geometryOnly?null:stillPic('castle-campaign-civic-'+(narrow?'compact-':'halls-')+h,role+'-'+level+'-'+(rot?1:0),art.tint);
 if(!geometryOnly&&!pic||!Number.isFinite(face)||straight[1]-straight[0]<.14||straight[3]-straight[2]<.14)return null;
 let angled=Math.abs(tangent-contact.tangent)>1.5?civicAngledWalk(side,hall,face,tangent,contact.tangent):null,road=angled?[Math.min(...angled.points.map(p=>p[0])),Math.max(...angled.points.map(p=>p[0])),Math.min(...angled.points.map(p=>p[1])),Math.max(...angled.points.map(p=>p[1]))]:straight;
 // The hall's physical footing stays centered on the same geographic point
 // even when a level adds a wing or the occupying house changes architecture.
 let cx=rot?d.center[2]:d.center[0],cz=rot?-d.center[0]:d.center[2],at=civicP(a.x-cx*u,a.z-cz*u);
 return {side,role,level,hall,road,at,pic,u,house:h,k,origin,angled,wallTangent:angled?contact.tangent:tangent};
}
function civicPoly(g,k,points,color){g.fillStyle=color;g.beginPath();points.forEach(([x,z,h=0],i)=>{let v=civicP(x,z,h);if(i)g.lineTo(v.x*k,v.y*k+2);else g.moveTo(v.x*k,v.y*k+2)});g.closePath();g.fill()}
function civicDecorBox(g,k,l,r,t,b,y,height,pal){
 if(r<=l||b<=t)return;let top=y+height;
 // Fixed native camera looks from the front/right; dark side and light cap
 // match the stone/material family of the actual house castle.
 civicPoly(g,k,[[l,b,y],[r,b,y],[r,b,top],[l,b,top]],pal.stone);
 civicPoly(g,k,[[r,t,y],[r,b,y],[r,b,top],[r,t,top]],pal.dark);
 civicPoly(g,k,[[l,t,top],[r,t,top],[r,b,top],[l,b,top]],pal.light);
}
function civicWalkPrism(g,k,points,y,h,pal){let top=y+h,edges=points.map((a,j)=>{let b=points[(j+1)%points.length];return {a,b,d:civicP((a[0]+b[0])/2,(a[1]+b[1])/2).y}}).sort((a,b)=>a.d-b.d);for(let {a,b,d} of edges)civicPoly(g,k,[[a[0],a[1],y],[b[0],b[1],y],[b[0],b[1],top],[a[0],a[1],top]],d>0?pal.stone:pal.dark);civicPoly(g,k,points.map(p=>[p[0],p[1],top]),pal.light)}
function civicRoadNativePoints(e){if(e.angled)return e.angled.points;let [l,r,t,b]=e.road,w=.425;return e.side==='left'||e.side==='right'?[[l,t-w],[r,t-w],[r,b+w],[l,b+w]]:[[l-w,t],[r+w,t],[r+w,b],[l-w,b]]}
function civicPaintExterior(g,k,e,part='all'){
 if(part==='hall'){stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);return}
 let pal=hmCivicData.palette[e.house],paint=(l,r,t,b,y,h)=>civicDecorBox(g,k,l,r,t,b,y,h,pal),[l,r,t,b]=e.hall,[L,R,T,B]=e.road,rot=e.side==='right'||e.side==='left',rear=e.side.startsWith('rear');
 paint(l,r,t,b,0,.075);if(e.angled){let {P,n}=e.angled,Q=(a,b,l,r)=>[P(a,l),P(b,l),P(b,r),P(a,r)],prism=(a,b,l,r,y,h)=>civicWalkPrism(g,k,Q(a,b,l,r),y,h,pal);prism(0,n,-1.24,1.24,0,.075);for(let t=.12;t<n-.10;t+=.35)civicPoly(g,k,Q(t,Math.min(t+.30,n),-1.18,1.18).map(p=>[p[0],p[1],.09]),pal.stone);for(let [l,r] of [[-1.58,-1.24],[1.24,1.58]]){prism(0,n,l,r,.065,1.42);prism(0,n,l-.065,r+.065,1.485,.16);prism(0,Math.min(.46,n),l-.03,r+.03,.065,1.69);prism(0,Math.min(.51,n),l-.085,r+.085,1.755,.16)}if(part!=='floor')stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);return}paint(L,R,T,B,0,.075);
 // Subtle alternating flagstones, two matching capped low walls, paired end
 // piers; geometry is purely decorative and does not extend military walls.
 if(rot){for(let x=L+.12;x<R-.10;x+=.35)civicPoly(g,k,[[x,T+.06,.09],[Math.min(x+.30,R),T+.06,.09],[Math.min(x+.30,R),B-.06,.09],[x,B-.06,.09]],pal.stone);
   for(let z of [T-.34,B]){paint(L,R,z,z+.34,.065,1.42);paint(L,R,z-.065,z+.405,1.485,.16);let end=e.side==='left'?L:R-.46;paint(end,end+.46,z-.03,z+.37,.065,1.69);paint(end-.05,end+.51,z-.085,z+.425,1.755,.16)}
 }else{for(let z=T+.12;z<B-.10;z+=.35)civicPoly(g,k,[[L+.06,z,.09],[R-.06,z,.09],[R-.06,Math.min(z+.30,B),.09],[L+.06,Math.min(z+.30,B),.09]],pal.stone);
   for(let x of [L-.34,R]){paint(x,x+.34,T,B,.065,1.42);paint(x-.065,x+.405,T,B,1.485,.16);let end=rear?T:B-.46;paint(x-.03,x+.37,end,end+.46,.065,1.69);paint(x-.085,x+.425,end-.05,end+.51,1.755,.16)}
 }
 if(part!=='floor')stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);
}
function civicNearHall(e){let [l,r,t,b]=e.hall;return e.side.startsWith('front')||!e.side.startsWith('rear')&&civicP((l+r)/2,(t+b)/2).y>0}
function civicDrawCastle(g,p,i,detail,art,original,court){
 if(hmDistrictPlanData(i)?.campus)return civicCampusDraw(g,p,i,detail,art);
 if(mapZoom<4.5||startupOverview||!globalThis.hmCivicData||!globalThis.hmCivicCompact)return false;
 let levels=Object.fromEntries(CIVIC_ROLES.map(r=>[r,civicLevel(p,r)]));if(!Object.values(levels).some(Boolean))return false;
 let layout=civicCompactData(art),h=civicHouse(p),baseId=art.variant.replace('castle-campaign-','castle-campaign-civic-');if(!layout||!hmCivicData.hall[h])return false;
 let base=stillPic(baseId,art.stage+'-base',art.tint);if(!base)return false;
 let assignment=globalThis.hmCivicAssignment?.layouts?.[art.variant]?.[art.stage];if(!assignment||assignment.length!==4)return false;let plans=civicPlans(i,p),exts=plans.filter(plan=>levels[plan.role]).map(plan=>civicExterior(art,layout,p,i,plan.role,levels[plan.role],plan,h)).filter(Boolean);
 let built=new Set(),donors=[];
 for(let role of CIVIC_ROLES){let level=levels[role];if(!level||exts.some(e=>e.role===role))continue;let choice=assignment.find(a=>a.role===role),idx=choice.cell,cell=layout.cells[idx],d=civicClippedDonor(art,h,role,level,cell,baseId,choice,art.tint);if(!d)return false;donors.push({d,depth:civicP(...cell.center).y});built.add(idx)}
 let slots=[];for(let j=0;j<layout.slots.length;j++)if(!layout.slots[j].cells.some(c=>built.has(c))){let pic=stillPic(baseId,art.stage+'-slot-'+j,art.tint);if(!pic)return false;let [l,t,r,b]=layout.slots[j].box;slots.push({pic,depth:civicP((l+r)/2,(t+b)/2).y})}
 const paint=a=>{settlementCourt(a,court,art.k,'#a3936ecc');a.imageSmoothingQuality='high';
  let ordered=exts.slice().sort((a,b)=>a.at.y-b.at.y);for(let ext of ordered)civicPaintExterior(a,art.k,ext,'floor');for(let ext of ordered)if(!civicNearHall(ext))civicPaintExterior(a,art.k,ext,'hall');
  stillDraw(a,base,0,2,art.k/base.ppm);
  for(let layer of [...slots,...donors].sort((a,b)=>a.depth-b.depth)){if(layer.pic)stillDraw(a,layer.pic,0,2,art.k/layer.pic.ppm);else{let d=layer.d;stillDraw(a,d,d.origin.x*art.k,d.origin.y*art.k+2,art.k*d.u/d.ppm)}}
  for(let ext of ordered)if(civicNearHall(ext))civicPaintExterior(a,art.k,ext,'hall');
 };
 // World-fixed exterior coordinates depend on zoom; do not cache a canvas
 // with an outdated connection. Compact castles are reusable, bounded in the
 // pre-existing castle model LRU.
 if(exts.length){paint(g);if(globalThis.hmCaptureCivicProof)globalThis.hmCaptureCivicProof[i]=exts.map(e=>({role:e.role,side:e.side}));return true}
 cachedModel(g,'village:civic:'+art.variant+':'+art.stage+':'+p.owner+':'+detail+':'+art.k+':'+CIVIC_ROLES.map(r=>levels[r]).join(','),190,174,95,120,paint);return true;
}

function civicCaptionRect(i,offset){let p=S.p[i],{site:q,z}=campaignSeat(i),u=MAPW/Math.max(1,c.clientWidth||MAPW),size=Math.max(12*mapIconScale(),11*u),x=q.x+offset[0],y=q.y+Math.max(24*mapIconScale(),14*z)+8*u+offset[1],half=size*(p.name.length*.315+.16);return {l:x-half,r:x+half,t:y-size*.7,b:y+size*1.8}}
function civicCaptionBadges(i){let u=MAPW/Math.max(1,c.clientWidth),r=Math.min(15,9+Math.log2(mapZoom/SPECIALTY_MAP.badgeZoom)*2.6)*u,lift=stillKnown('campaign-specialties')&&mapZoom>=SPECIALTY_MAP.artZoom?specialtyArtScale()*3.2:0;return [i,...neighbors(i)].filter(v=>specialtyOf(v)).map(v=>{let q=specialtySite(v);return {x:q.x,y:q.y-(lift?lift+r:0),r:r+u}})}
function civicCaptionBadgeOverlap(rect,badges){return badges.some(a=>Math.hypot(a.x-Math.max(rect.l,Math.min(rect.r,a.x)),a.y-Math.max(rect.t,Math.min(rect.b,a.y)))<a.r)}
// Follow current completed native hall sizes, not the whole potential campus.
// A side hall leaves the name in its original place unless its real art or a
// specialty badge overlaps the caption. A hall in front moves it just below.
function civicCaptionHalls(i,p=S.p[i],row=hmDistrictPlanData(i)){if(!row?.campus)return [];let art=campaignCastleArt(p,i);return CIVIC_ROLES.flatMap(role=>{let level=civicLevel(p,role),e=level&&civicCampusHall(p,i,art,role,level,row.roles[role],row.campus,true);return e?.visual?[{role,...e.visual}]:[]})}
function civicLabelOffset(i){if(startupOverview||mapZoom<4.5)return [0,0];let p=S.p[i],expanded=hmDistrictPlanData(i),plan=civicPlans(i,p).find(v=>civicLevel(p,v.role));if(!expanded?.campus)return plan?(expanded?.labelOffset||plan.labelOffset):[0,0];
 let halls=civicCaptionHalls(i,p,expanded),badges=civicCaptionBadges(i),u=MAPW/Math.max(1,c.clientWidth),pol=geom.polys[i],core=expanded.campus.coreVisual,base=[0,0],initial=civicCaptionRect(i,base),pad=.22,blocked=box=>halls.some(b=>civicOverlap(box,b,pad))||civicCaptionBadgeOverlap(box,badges);
 if(!blocked(initial))return base;
 let front=halls.filter(b=>b.b>core.b&&b.l<core.r&&b.r>core.l&&civicOverlap(initial,b,pad));if(front.length)base=[0,Math.max(...front.map(b=>b.b))-initial.t+pad];
 let safe=box=>[box.l,box.r].every(x=>[box.t,box.b].every(y=>pointInPoly(x,y,pol)))&&!blocked(box)&&(!core||!civicOverlap(box,core,.15));
 if(safe(civicCaptionRect(i,base)))return base;
 // Prefer lateral clearance for side annexes; only a real front hall sets
 // the downward offset. Badge avoidance may choose any nearby clear point.
 let dirs=front.length?[[0,1],[-1,0],[1,0],[0,-1],[-1,1],[1,1],[-1,-1],[1,-1]]:[[-1,0],[1,0],[0,-1],[0,1],[-1,-1],[1,-1],[-1,1],[1,1]];
 for(let n of [2,4,8,12,16,20,24,28,32,40,48])for(let [dx,dy] of dirs){let q=[base[0]+dx*n*u,base[1]+dy*n*u];if(safe(civicCaptionRect(i,q)))return q}return base
}

function civicLordAvoidRect(i){if(startupOverview||mapZoom<4.5)return null;let p=S.p[i],plans=civicPlans(i,p).filter(v=>civicLevel(p,v.role));if(!plans.length)return null;let b=plans.map(v=>v.visual);return {x0:Math.min(...b.map(v=>v.l)),x1:Math.max(...b.map(v=>v.r)),y0:Math.min(...b.map(v=>v.t)),y1:Math.max(...b.map(v=>v.b))}}

// A unique, staged native castle at its original map scale, with
// individually enlarged civic buildings opening onto one shared paved street.
// All paths, towers and yards are decorative campaign artwork.
function civicCampusRot(u,v,t){return t===0?[u,v]:t===1?[v,-u]:t===2?[-u,-v]:[-v,u]}
function civicCampusUV(x,z,t){return t===0?[x,z]:t===1?[-z,x]:t===2?[-x,-z]:[z,-x]}
// Site-local architectural family is static; current owner only supplies tint.
function civicCampusMotif(c){let v=c?.siteMotif;if(!v)return null;let m=v.family?hmExpandedDistrictPlans.motifFamilies?.[v.family]:v;return m?.house===c.siteArt?.house?m:null}
function civicCampusHall(p,i,art,role,level,plan,c,geometryOnly=false){
 let z=settlementMapScale(i),k=art.k*z,site=drySettlementSite(i),origin={x:site.x,y:site.y-8*mapIconScale()+2*z},a=civicUnproject((plan.anchor[0]-origin.x)/k,(plan.anchor[1]-origin.y)/k),motif=civicCampusMotif(c),h=motif?.house||c.nativeHouse||civicHouse(p),special=plan.special&&hmExpandedDistrictPlans.specialBounds?.houses?.[h]?.[plan.special]?.[level],d=motif?.bounds?.[plan.special||role]?.[level]||special||hmCivicData.hall[h][role][level],u=CIVIC_SCALE[role]*(c.hallScale||1.275),rot=plan.rot,wx=(rot?d.length:d.width)*u/2+.45,wz=(rot?d.width:d.length)*u/2+.45,cx=rot?d.center[2]:d.center[0],cz=rot?-d.center[0]:d.center[2],at=civicP(a.x-cx*u,a.z-cz*u),frame=(special?plan.special:role)+'-'+level+'-'+(rot?1:0),local=special?motif?.special:motif?.full,base=special?'castle-campaign-civic-special-'+h:'castle-campaign-civic-halls-'+h,localPic=!geometryOnly&&local?stillPic(local,frame,art.tint):null,pic=geometryOnly?null:localPic||stillPic(base,frame,art.tint);if(!geometryOnly&&!pic)return null;
 let corners=[[a.x-wx,a.z-wz],[a.x+wx,a.z-wz],[a.x+wx,a.z+wz],[a.x-wx,a.z+wz]],uv=corners.map(q=>civicCampusUV(...q,c.turn)),center=civicCampusUV(a.x,a.z,c.turn),b={l:Math.min(...uv.map(q=>q[0])),r:Math.max(...uv.map(q=>q[0])),t:Math.min(...uv.map(q=>q[1])),b:Math.max(...uv.map(q=>q[1]))};let sheet=hmStill.sheets[local]?.pics[frame]?hmStill.sheets[local]:hmStill.sheets[base],f=sheet?.pics[frame],unit=f?u*k/sheet.ppm:0,px=origin.x+at.x*k,py=origin.y+at.y*k,visual=f?{l:px-f[4]*unit,r:px+(f[2]-f[4])*unit,t:py-f[5]*unit,b:py+(f[3]-f[5])*unit}:null;return {role,level,at,pic,u,k,origin,center,b,height:d.height*u,depth:civicP(a.x,a.z).y,motif:localPic?local:null,visual};
}
function civicCampusNetwork(p,i,art,c,halls){
 if(c.nativeHouse&&!c.siteArt?.stageGatePoints&&typeof hmHouseSeat==='function'&&hmHouseSeat(i))c=hmHouseCampus(i,hmHouseSeat(i));
 if(!halls.length)return {roads:[],mouths:[]};let e=halls[0],k=e.k,origin=e.origin,layout=civicCompactData(art),h=c.nativeHouse||civicHouse(p),turn=c.turn,side=turn===0?'frontleft':turn===1?'right':turn===2?'rearleft':'left',face=c.siteArt?.stageGatePoints?.[art.stage]?0:civicFacePoint(layout,h,art.stage,side,0).face,gate=Math.abs(face),w=1.2,roads=[],mouths=[],B=(l,r,t,b)=>({l:Math.min(l,r),r:Math.max(l,r),t:Math.min(t,b),b:Math.max(t,b)});
 const at=(u,v)=>{let q=civicP(...civicCampusRot(u,v,turn)),x=c.origin[0]+q.x*c.peak,y=c.origin[1]+q.y*c.peak,a=civicUnproject((x-origin.x)/k,(y-origin.y)/k);return civicCampusUV(a.x,a.z,turn)};
 let gateU=0,siteGate=c.siteArt?.stageGatePoints?.[art.stage];if(siteGate){[gateU,gate]=civicCampusUV(...siteGate,turn)}if(!Number.isFinite(gate))gate=c.coreV;
 if(c.mode==='row'){let lane=at(0,c.main.lane)[1],xs=[gateU,...halls.map(q=>q.center[0])];roads.push({...B(Math.min(...xs)-w,Math.max(...xs)+w,lane-w,lane+w),kind:'shared'},{...B(gateU-w,gateU+w,gate,lane),kind:'gate'});mouths.push({axis:'v',v:gate,l:gateU-w,r:gateU+w});for(let q of halls){let u=q.center[0],v=q.center[1]>lane?q.b.t:q.b.b;roads.push({...B(u-w,u+w,lane,v),kind:q.role});mouths.push({axis:'v',v,l:u-w,r:u+w})}}
 else{let lane=at(c.main.lane,0)[0],ys=halls.map(q=>q.center[1]),end=Math.max(...ys)+w;roads.push({...B(lane-w,lane+w,gate,end),kind:'shared'});if(Math.abs(lane-gateU)>0.04)roads.push({...B(Math.min(gateU,lane)-w,Math.max(gateU,lane)+w,gate,gate+w*2),kind:'gate'});mouths.push({axis:'v',v:gate,l:gateU-w,r:gateU+w});for(let q of halls){let v=q.center[1],u=q.center[0]>lane?q.b.l:q.b.r;roads.push({...B(lane,u,v-w,v+w),kind:q.role});mouths.push({axis:'u',v:u,l:v-w,r:v+w})}}
 return {roads:roads.filter(b=>b.r-b.l>.04&&b.b-b.t>.04),mouths};
}
function civicCampusPaintStreet(g,k,turn,roads,mouths,pal){
 if(!roads.length)return;let X=[...new Set(roads.flatMap(b=>[b.l,b.r]))].sort((a,b)=>a-b),Y=[...new Set(roads.flatMap(b=>[b.t,b.b]))].sort((a,b)=>a-b),inside=(x,y)=>roads.some(b=>x>b.l-.0001&&x<b.r+.0001&&y>b.t-.0001&&y<b.b+.0001),rot=(u,v)=>civicCampusRot(u,v,turn),quad=(l,r,t,b)=>[rot(l,t),rot(r,t),rot(r,b),rot(l,b)],edge=[],open=(axis,v,a,b)=>mouths.some(q=>q.axis===axis&&Math.abs(q.v-v)<.05&&(a+b)/2>=q.l-.04&&(a+b)/2<=q.r+.04);
 for(let i=0;i<X.length-1;i++)for(let j=0;j<Y.length-1;j++){let l=X[i],r=X[i+1],t=Y[j],b=Y[j+1],x=(l+r)/2,y=(t+b)/2;if(!inside(x,y))continue;civicWalkPrism(g,k,quad(l,r,t,b),0,.075,pal);for(let u=l+.08;u<r-.04;u+=.68)for(let v=t+.07;v<b-.04;v+=.55)civicPoly(g,k,quad(u,Math.min(r-.02,u+.59),v,Math.min(b-.02,v+.46)).map(q=>[...q,.085]),((Math.floor(u*1.9)+Math.floor(v*2.3))&1)?pal.stone:pal.light);
  for(let [axis,v,a,z,out] of [['u',l,t,b,-1],['u',r,t,b,1],['v',t,l,r,-1],['v',b,l,r,1]]){let test=axis==='u'?inside(v+out*.01,(a+z)/2):inside((a+z)/2,v+out*.01);if(!test&&!open(axis,v,a,z)){let w=.31,q=axis==='u'?quad(v-w/2,v+w/2,a,z):quad(a,z,v-w/2,v+w/2);edge.push({q,depth:q.reduce((s,p)=>s+civicP(...p).y,0)/4})}}
 }
 for(let {q} of edge.sort((a,b)=>a.depth-b.depth)){civicWalkPrism(g,k,q,.07,1.42,pal);civicWalkPrism(g,k,q,1.49,.16,{...pal,light:'#d1c7b4'})}
}
// All 54 real native architectures share a low-resolution fit atlas. Do not
// enqueue 54 large individual stage sheets on the initial overview; the
// exact full-resolution native model pictures remain used at local zoom.
const CIVIC_SITE_OVERVIEW='castle-campaign-site-overview';
function civicSiteOverview(){return (startupOverview||mapZoom<2.7)&&!!globalThis.hmStill?.sheets?.[CIVIC_SITE_OVERVIEW]&&!stillSheets.get(CIVIC_SITE_OVERVIEW)?.failed}
function civicCampusDraw(g,p,i,detail,art){
 let row=hmDistrictPlanData(i),c=row?.campus,h=civicHouse(p);if(!c)return false;let id=c.siteArt?.id||art.variant,o=!!c.siteArt&&civicSiteOverview(),source=o?CIVIC_SITE_OVERVIEW:id,frame=o?id+'-'+art.stage:art.stage,pic=stillPic(source,frame,art.tint);
 // The shared overview already contains this site's exact architectural identity.
 // Retain it while its sharper individual atlas decodes; never swap to a different old castle.
 if(!pic&&c.siteArt&&!o){source=CIVIC_SITE_OVERVIEW;frame=id+'-'+art.stage;pic=stillPic(source,frame,art.tint)}
 if(!pic){if(c.siteArt){castle(g,0,0,Math.max(2,p.b[0]||1),p.owner);return true}return false}
 let halls=[];if(mapZoom>=3.2&&!startupOverview)for(let role of CIVIC_ROLES){let level=civicLevel(p,role);if(!level)continue;let e=civicCampusHall(p,i,art,role,level,row.roles[role],c);if(e)halls.push(e)}let pal=hmCivicData.palette[civicCampusMotif(c)?.house||h],network=civicCampusNetwork(p,i,art,c,halls),turn=c.turn,k=art.k;if(!halls.length){cachedModel(g,'village:still:'+id+':'+source+':'+art.stage+':'+p.owner+':'+detail+':'+k,190,174,95,120,a=>{settlementCourt(a,{w:pic.w,ppm:pic.ppm},k,'#a3936ecc');a.imageSmoothingQuality='high';stillDraw(a,pic,0,2,k/pic.ppm)});if(globalThis.hmCaptureCampusProof)globalThis.hmCaptureCampusProof[i]={native:id,source,stage:art.stage,roles:[],links:0,shared:false,motifs:[]};return true}
 settlementCourt(g,{w:pic.w,ppm:pic.ppm},k,'#a3936ecc');g.imageSmoothingQuality='high';
 for(let e of halls){let b=e.b,q=[[b.l,b.t],[b.r,b.t],[b.r,b.b],[b.l,b.b]].map(v=>civicCampusRot(...v,turn));civicWalkPrism(g,k,q,0,.075,pal)}
 civicCampusPaintStreet(g,k,turn,network.roads,network.mouths,pal);
 for(let e of halls.filter(q=>q.depth<0).sort((a,b)=>a.depth-b.depth))stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);
 stillDraw(g,pic,0,2,k/pic.ppm);
 for(let e of halls.filter(q=>q.depth>=0).sort((a,b)=>a.depth-b.depth))stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);
 if(globalThis.hmCaptureCampusProof)globalThis.hmCaptureCampusProof[i]={native:id,source,stage:art.stage,roles:halls.map(q=>q.role),links:network.roads.length,shared:network.roads.length>1,motifs:halls.map(q=>q.motif)};if(globalThis.hmCaptureCivicProof)globalThis.hmCaptureCivicProof[i]=halls.map(q=>({role:q.role,side:row.roles[q.role].side}));return true;
}

function civicCampusTapped(x,y){if(mapZoom<3.2||startupOverview)return -1;let pad=11*MAPW/Math.max(1,c.clientWidth),best=null;for(let i of Object.keys(hmExpandedDistrictPlans.plans).map(Number)){let row=hmDistrictPlanData(i),p=S.p[i],campus=row?.campus;if(!campus||!visible(i))continue;let art=campaignCastleArt(p,i);for(let role of CIVIC_ROLES){let level=civicLevel(p,role),plan=row.roles[role],b=plan.parts[0].visual;if(!level||x<b.l-pad||x>b.r+pad||y<b.t-pad||y>b.b+pad)continue;let e=civicCampusHall(p,i,art,role,level,plan,campus);if(!e?.pic)continue;let a={x:e.origin.x+e.at.x*e.k,y:e.origin.y+e.at.y*e.k},u=e.u*e.k/e.pic.ppm,l=a.x-e.pic.ox*u,t=a.y-e.pic.oy*u,r=l+e.pic.w*u,bottom=t+e.pic.h*u,dx=Math.max(l-x,0,x-r),dy=Math.max(t-y,0,y-bottom);if(Math.hypot(dx,dy)>pad)continue;let score=Math.hypot(dx,dy)*4+Math.hypot(x-(l+r)/2,y-(t+bottom)/2);if(!best||score<best.score)best={i,score}}}return best?.i??-1}

function civicCampusAssets(i,art,h){let row=hmDistrictPlanData(i),c=row?.campus;if(!c)return [];if(c.nativeHouse&&typeof hmHouseSeat==='function'&&hmHouseSeat(i)){let n=S.p[i].name.toLowerCase().replaceAll(' ','-'),k=hmHouseLook(hmHouseSeat(i),art),snow=hmHouseCold(i)?'-snow':'',id='castle-campaign-seat-'+n+'-'+k+snow;return [id,'castle-campaign-civic-halls-'+c.nativeHouse]}let ids=[c.siteArt?.id||art.variant],motif=civicCampusMotif(c);if(motif?.full)ids.push(motif.full);if(Object.values(row.roles).some(q=>q.special))ids.push(motif?.special||'castle-campaign-civic-special-'+(motif?.house||h));return ids}

// Native browser proof of the expanded fixed civic sites. Measures the same
// renderer and art registry used on the campaign, not a separate diagram.
export function verifyExpandedCivicGeometry(){
 const original=JSON.stringify(S),old=mapZoom,sites=S.p.map((p,i)=>({p,i})).filter(v=>territoryOf(v.i)?.seat===v.i),errors=[],counts={sites:sites.length,roles:0,geometry:0,bent:0,pairs:0,pairExact:0,geo:0,roads:0,decor:0},bad=(m,d={})=>{if(errors.length<45)errors.push({m,...d})};
 const contains=(a,b,e=.13)=>a.l>=b.l-e&&a.r<=b.r+e&&a.t>=b.t-e&&a.b<=b.b+e;
 const hull=p=>{p=p.slice().sort((a,b)=>a.x-b.x||a.y-b.y);let cr=(a,b,c)=>(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x),a=[],b=[];for(let q of p){while(a.length>1&&cr(a.at(-2),a.at(-1),q)<=0)a.pop();a.push(q)}for(let q of p.slice().reverse()){while(b.length>1&&cr(b.at(-2),b.at(-1),q)<=0)b.pop();b.push(q)}return a.slice(0,-1).concat(b.slice(0,-1))};
 const sat=(a,b)=>{for(let ps of [a,b])for(let j=0;j<ps.length;j++){let u=ps[j],v=ps[(j+1)%ps.length],dx=v.x-u.x,dy=v.y-u.y,d=Math.hypot(dx,dy)||1,proj=q=>(q.x*-dy+q.y*dx)/d,A=a.map(proj),B=b.map(proj);if(Math.max(...A)<=Math.min(...B)+.05||Math.max(...B)<=Math.min(...A)+.05)return false}return true};
 const rect=([l,r,t,b])=>[[l,t],[r,t],[r,b],[l,b]],world=(e,[x,z],h=0)=>{let p=civicP(x,z,h);return{x:e.origin.x+p.x*e.k,y:e.origin.y+p.y*e.k}},prism=(e,poly,h)=>poly.flatMap(p=>[world(e,p),world(e,p,h)]);
 const sample=(q,u,v)=>[q[0][0]*(1-u)*(1-v)+q[1][0]*u*(1-v)+q[2][0]*u*v+q[3][0]*(1-u)*v,q[0][1]*(1-u)*(1-v)+q[1][1]*u*(1-v)+q[2][1]*u*v+q[3][1]*(1-u)*v];
 const planMap=globalThis.hmExpandedDistrictPlans?.plans||{};
 for(let {p,i} of sites){
  const row=hmDistrictPlanData(i),own=p.owner,levels=p.b.slice(),info={i,name:p.name};if(!row||Object.keys(row.roles).length!==4||!row.settlementSite||!CIVIC_ROLES.every(r=>row.roles[r]?.variant==='full')){bad('missing full four-role fixed layout',info);continue}counts.roles+=4;
  if(JSON.stringify(row.site)!==JSON.stringify(row.settlementSite))bad('inconsistent actual anchor',info);
  for(let z of [6,10]){mapZoom=z;let q=drySettlementSite(i),hit=hitCastle(q.x,q.y-6*mapIconScale());if(hit!==i)bad('actual castle hit no longer selects its province',{...info,zoom:z,hit})}mapZoom=old;
  try{for(let h=0;h<=NEUTRAL;h++){p.owner=h;for(let castle of [1,3,6]){p.b[0]=castle;let art=campaignCastleArt(p,i),layout=civicCompactData(art),house=civicHouse(p);if(!layout){bad('missing native castle',info);continue}
   for(let zoom of [4.5,5,6,8,10,14,20,32]){mapZoom=zoom;let shapes=[];
    for(let role of CIVIC_ROLES){let plan=row.roles[role],hall=[],road=[],tiers=[];
     for(let level=1;level<=6;level++){let e=civicExterior(art,layout,p,i,role,level,plan,house,true);counts.geometry++;const d={...info,role,h,castle,zoom,level};if(!e){bad('no actual native corridor',d);continue}if(e.angled)counts.bent++;
      const face=layout.wallFaces[e.side==='left'||e.side==='right'?'xAtZ':'zAtX'],range=Object.keys(face).filter(k=>face[k]?.length).map(Number),nearest=Math.min(...range.map(x=>Math.abs(x-e.wallTangent)));if(nearest>1.5)bad('corridor misses actual native wall',d);
      let hp=rect(e.hall),rp=civicRoadNativePoints(e);if(!contains(civicBox(e.hall,e.k,e.origin),plan.parts[0].ground))bad('hall outside fixed native maximum',d);
      let hg=hp.map(q=>world(e,q)),rg=rp.map(q=>world(e,q));hall.push(...hg);road.push(...rg);tiers.push({hall:hg,road:rg});
      if([0,NEUTRAL,own].includes(h)&&[4.5,6,10,14,32].includes(zoom)&&(level===1||level===6)){
       let [low,high]=layout.structureBounds;for(let poly of [hp,rp])for(let u of [0,.25,.5,.75,1])for(let v of [0,.25,.5,.75,1]){
        let [x,z]=sample(poly,u,v);if(x>=low[0]-.2&&x<=high[0]+.2&&z>=low[2]-.2&&z<=high[2]+.2)continue;
        let pt=world(e,[x,z]);counts.geo++;if(!pointInPoly(pt.x,pt.y,geom.polys[i])||!civicGroundReliefClear(i,pt)||ashborneVolcanoSample(pt.x,pt.y,ashborneVolcanoSite()).z>1.4||Math.min(sceneWaterDistance(i,pt),artRoadDistance(i,pt),farmRoadDistance(i,pt),provinceClearance(pt,geom.polys[i]))<.40)bad('actual hall/corridor intersects real geography or route',{...d,pt});
       }
      }
     }
     if(hall.length&&road.length)shapes.push({role,hall:hull(hall),road:hull(road),tiers});
    }
    for(let a=0;a<shapes.length;a++)for(let b=a+1;b<shapes.length;b++){let A=shapes[a],B=shapes[b];counts.pairs++;if(!sat(A.hall,B.hall)&&!sat(A.hall,B.road)&&!sat(B.hall,A.road)&&!sat(A.road,B.road))continue;for(let ta of A.tiers)for(let tb of B.tiers){counts.pairExact++;if(sat(ta.hall,tb.hall)||sat(ta.hall,tb.road)||sat(tb.hall,ta.road)||sat(ta.road,tb.road))bad('actual independently completed native ground intersection',{...info,h,castle,zoom,a:A.role,b:B.role})}}
   }
  }}}finally{p.owner=own;p.b.splice(0,p.b.length,...levels);mapZoom=old}
  // All actual location-count breakpoints for farm/market, and the actual
  // latest route geometry, including painted roadless tracks.
  let g=mergedRoadGeometry(),boxes=hmDistrictRoadBoxes(i),segments=g.segments.filter(s=>s.edges.some(e=>e.i===i||e.j===i)).concat(g.trackLines.filter(s=>s.i===i));for(let s of segments)for(let j=1;j<s.pts.length;j++){counts.roads++;if(boxes.some(b=>hmSegmentBox(s.pts[j-1],s.pts[j],b)))bad('real painted route crosses reserved district',info)}
  try{mapZoom=6;for(let f of [0,1,2,4,6])for(let m of [0,1,2,3,6]){p.b[1]=f;p.b[2]=m;let at=drySettlementSite(i),z=settlementMapScale(i),fields=geographicFieldSites(i),markets=marketPlaces(i,at,z);for(let q of markets){counts.decor++;if(hmDistrictClearance(i,q)<MARKET.wide*z*.6)bad('real market overlaps district',{...info,f,m})}for(let q of fields){counts.decor++;if(hmDistrictClearance(i,q)<8.4*q.z)bad('real farm overlaps district',{...info,f,m})}for(let q of provinceScenery(i)){counts.decor++;if(hmDistrictClearance(i,q)<7)bad('real scenery overlaps district',{...info,f,m})}for(let q of regionalSites(i)){counts.decor++;if(hmDistrictClearance(i,q)<7)bad('real regional art overlaps district',{...info,f,m})}}let site=drySettlementSite(i),q=towerMapPoint(i,.25),rect={l:q.x-3.6,r:q.x+3.6,t:q.y-12,b:q.y+3};counts.decor++;if(!pointInPoly(q.x,q.y,geom.polys[i])||hmDistrictParts(i).some(b=>civicOverlap(rect,b,.75)))bad('existing regional tower cannot coexist with full civic estate',info)}finally{p.b.splice(0,p.b.length,...levels);mapZoom=old}
 }
 const rowCount=Object.keys(planMap).length;return {counts,rowCount,errors,unchanged:original===JSON.stringify(S),reflow:hmRoadReflowStats}
}
export async function verifyExpandedCivicVisibility(){
 const old=mapZoom,original=JSON.stringify(S),results=[],errors=[];let W=384,H=340;
 const make=()=>{let cv=document.createElement('canvas');cv.width=W;cv.height=H;return cv},cv=make(),g=cv.getContext('2d',{willReadFrequently:true}),mask=make(),mg=mask.getContext('2d',{willReadFrequently:true}),clear=(q,scale,e,art)=>{q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,W,H);q.translate(W/2-(e?.at.x||0)*(art?.k||0)*scale,H*.58-((e?.at.y||0)*(art?.k||0)+(e?2:0))*scale);q.scale(scale,scale)};
 for(let i of Object.keys(hmExpandedDistrictPlans.plans).map(Number)){let p=S.p[i],L=p.b.slice();try{for(let k of [3,4,5,6])p.b[k]=6;p.b[0]=6;let art=campaignCastleArt(p,i),house=civicHouse(p),layout=civicCompactData(art),ids=[art.variant,art.variant.replace('castle-campaign-','castle-campaign-civic-'),'castle-campaign-civic-halls-'+house,'castle-campaign-civic-compact-'+house];for(let j=0;j<300&&!ids.every(id=>stillSheet(id));j++)await hm.wait(25);
  for(let zoom of [6,10]){mapZoom=zoom;let scale=settlementMapScale(i)*baseMapWidth()*zoom*hmCameraBoost(zoom)/MAPW*2,court={w:hmStill.sheets[art.base].pics[art.stage][2],ppm:13};for(let role of CIVIC_ROLES){let plan=hmDistrictPlanData(i).roles[role],e=civicExterior(art,layout,p,i,role,6,plan,house);if(!e){errors.push({i,zoom,role,error:'native role did not render'});continue}clear(g,scale,e,art);if(!civicDrawCastle(g,p,i,true,art,null,court)){errors.push({i,zoom,role,error:'native full castle did not render'});continue}let all=g.getImageData(0,0,W,H).data;clear(mg,scale,e,art);civicPaintExterior(mg,art.k,e,'hall');let a=mg.getImageData(0,0,W,H).data,k=3+CIVIC_ROLES.indexOf(role);p.b[k]=0;clear(g,scale,e,art);civicDrawCastle(g,p,i,true,art,null,court);let off=g.getImageData(0,0,W,H).data;p.b[k]=6;
    let pixels=0,vis=0;for(let n=0;n<a.length;n+=4){if(a[n+3]<80)continue;pixels++;if(Math.abs(all[n]-off[n])+Math.abs(all[n+1]-off[n+1])+Math.abs(all[n+2]-off[n+2])+Math.abs(all[n+3]-off[n+3])>28)vis++}results.push({i,name:p.name,house,role,zoom,pixels,visible:vis,fraction:vis/Math.max(1,pixels)});if(vis<12||vis/Math.max(1,pixels)<.08)errors.push({i,name:p.name,zoom,role,pixels,visible:vis,error:'hall not legible at actual detailed scale'});
   }
  }
 }finally{p.b.splice(0,p.b.length,...L);mapZoom=old}}
 return {results,errors,unchanged:original===JSON.stringify(S)}
}

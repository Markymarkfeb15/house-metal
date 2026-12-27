// Validate the measured actual native castle footprints against the real campaign
// geography at the same original map scale. Tall vertical architecture does
// not change its physical ground occupancy or tactical/gameplay definitions.
export function verifySiteNativeGround(options={}){
 const ids=options.ids||Object.keys(hmExpandedDistrictPlans.plans).map(Number),old=mapZoom,saved=JSON.stringify(S),errors=[],sites=[],counts={sites:0,states:0,points:0,ownerCases:0};
 const inside=(x,y,hull)=>pointInPoly(x,y,hull.map(([x,y])=>({x,y}))); // hull is already conservative native ground geometry
 for(let i of ids){let p=S.p[i],row=hmDistrictPlanData(i),campus=row?.campus,A=options.siteMetadata?.[campus?.siteArt?.id]||campus?.siteArt;if(!A){errors.push({i,name:p.name,m:'missing site-native structure'});continue}let L=p.b[0],owner=p.owner,minLand=Infinity,minWater=Infinity,seen=new Set();counts.sites++;
  try{
   for(let level of [1,3,6]){p.b[0]=level;let art=campaignCastleArt(p,i),hull=A.groundHull[art.stage],gate=A.stageGatePoints[art.stage];if(!hull?.length||!gate){errors.push({i,name:p.name,m:'native staged geometry or gate missing',stage:art.stage});continue}
    for(let own of [owner,0,1,10,NEUTRAL]){p.owner=own;let art=campaignCastleArt(p,i),id=civicCampusAssets(i,art,civicHouse(p))[0];if(id!==A.id)errors.push({i,name:p.name,m:'ownership changes castle structure',own,id});counts.ownerCases++}p.owner=owner;
    for(let zoom of [3.5,4.5,6,10,14,20,32]){mapZoom=zoom;let z=settlementMapScale(i),k=art.k*z,site=drySettlementSite(i),o={x:site.x,y:site.y-8*mapIconScale()+2*z},wx=(x,t)=>{let q=civicP(x,t);return{x:o.x+q.x*k,y:o.y+q.y*k}},test=(x,t)=>{let pt=wx(x,t),lc=provinceClearance(pt,geom.polys[i]),wd=sceneWaterDistance(i,pt);counts.points++;minLand=Math.min(minLand,lc);minWater=Math.min(minWater,wd);if(!pointInPoly(pt.x,pt.y,geom.polys[i])||lc<.25||wd<.25){let key=art.stage+':'+zoom;if(!seen.has(key)){seen.add(key);errors.push({i,name:p.name,m:'native castle footprint exceeds dry province ground',level,zoom,pt,lc,wd})}}};
     let l=Math.min(...hull.map(a=>a[0])),r=Math.max(...hull.map(a=>a[0])),t=Math.min(...hull.map(a=>a[1])),b=Math.max(...hull.map(a=>a[1]));
     for(let [n,a]of hull.entries()){let v=hull[(n+1)%hull.length];for(let f=0;f<=1.001;f+=.125)test(a[0]+(v[0]-a[0])*f,a[1]+(v[1]-a[1])*f)}
     // Actual native convex ground outline; sample the interior too, not
     // just four bounding-box corners or a transparent stamp rectangle.
     for(let x=l;x<=r;x+=1.3)for(let y=t;y<=b;y+=1.3)if(inside(x,y,hull))test(x,y);
     counts.states++;
    }
   }
  }finally{p.owner=owner;p.b[0]=L;mapZoom=old}
  sites.push({i,name:p.name,id:A.id,terrain:p.terrain,minLand,minWater,stageCount:Object.keys(A.stageBounds).length});
 }
 return {counts,sites,errors,unchanged:JSON.stringify(S)===saved};
}

// Exact native Bluecross decorative clearing. The original reservation and
// geography-facing heights remain unchanged; only the painted local mountain
// closes around the actual castle and completed buildings.
export function verifyBluecrossClearing(meta){
 const i=131,p=S.p[i],row=hmDistrictPlanData(i),old=JSON.stringify(S),levels=p.b.slice(),oldZoom=mapZoom,errors=[],q=(ok,m)=>{if(!ok&&errors.length<30)errors.push(m)},roles=['barracks','armory','stables','magetower'],points=[],cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]),hull=ps=>{ps.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let a=[],b=[];for(let v of ps){while(a.length>1&&cross(a.at(-2),a.at(-1),v)<=1e-9)a.pop();a.push(v)}for(let v of ps.slice().reverse()){while(b.length>1&&cross(b.at(-2),b.at(-1),v)<=1e-9)b.pop();b.push(v)}return a.slice(0,-1).concat(b.slice(0,-1))};
 let masks=[],groundChecks=0,otherChecks=0,flatOld=0,released=0,raised=0,staticChecks=0,gridVersions=new Set(),gridHashes=new Set();
 const samples=poly=>[...poly,...poly.map((v,n)=>{let w=poly[(n+1)%poly.length];return [(v[0]+w[0])/2,(v[1]+w[1])/2]}),[poly.reduce((n,v)=>n+v[0],0)/poly.length,poly.reduce((n,v)=>n+v[1],0)/poly.length]];
 try{
  for(let level of [1,2,3,6]){p.b[0]=level;let a=campaignCastleArt(p,i),u=meta[row.campus.siteArt.id];for(let zoom of [1,2,2.5,3.2,3.5,4.5,5,6,8,10,14,20,32]){mapZoom=zoom;let seat=campaignSeat(i),k=a.k*seat.z;for(let [x,z]of u.groundHull[a.stage]){let v=civicP(x,z);points.push([seat.site.x+v.x*k,seat.site.y+v.y*k+2*seat.z])}}}
  const measured=hull(points.slice());q(JSON.stringify(measured)===JSON.stringify(row.terraceVisualCoreHull),'recorded clearing no longer equals measured native all-stage/zoom swept foundation');
  mapZoom=6;p.b[0]=levels[0];for(let k=3;k<7;k++)p.b[k]=0;
  let b={l:Math.min(...row.terraceGround.map(v=>v.l)),r:Math.max(...row.terraceGround.map(v=>v.r)),t:Math.min(...row.terraceGround.map(v=>v.t)),b:Math.max(...row.terraceGround.map(v=>v.b))},sample=[];
  for(let y=b.t;y<=b.b;y+=1)for(let x=b.l;x<=b.r;x+=1)if(pointInPoly(x,y,geom.polys[i])){let full=hmDistrictTerraceSlope(i,x,y),paint=hmDistrictTerraceSlope(i,x,y,true),m=massifHeight(x,y),v=massifHeight(x,y,true),z=mountainRelief(i).elevation(x,y);sample.push({x,y,m,z,full});if(full===0){flatOld++;if(paint>.70)released++;if(v-m>1.3)raised++}}
  q(flatOld>100&&released/flatOld>.25&&raised>40,'undeveloped clearing did not visibly let mountain return '+[flatOld,released,raised]);
  for(let mask=0;mask<16;mask++){for(let n=0;n<4;n++)p.b[n+3]=mask&(1<<n)?6:0;let shapes=[row.terraceVisualCoreHull,...roles.flatMap((r,n)=>mask&(1<<n)?[row.roles[r].hallHull,row.roles[r].roadHull]:[]),...(mask?row.campus.parts.map(v=>v.hull):[])];for(let h of shapes)for(let [x,y] of samples(h)){groundChecks++;q(hmDistrictTerraceSlope(i,x,y,true)<1e-8,'completed native foundation not flat mask '+mask+' '+[x,y])}
   let mesh=mountainRelief(i),hash=0;for(let v of mesh.grid.z)hash=Math.imul(31,hash)+Math.round(v*1000)|0;gridVersions.add(mesh.version);gridHashes.add(hash);q(hmBluecrossVisualMask()===mask,'completed role mask changed');masks.push({mask,version:mesh.version,hash});
   // Gameplay/placement-facing geometry reads the old full reservation.
   for(let v of sample){staticChecks++;q(massifHeight(v.x,v.y)===v.m&&mesh.elevation(v.x,v.y)===v.z&&hmDistrictTerraceSlope(i,v.x,v.y)===v.full,'geometry-facing mountain height changed '+[mask,v.x,v.y])}
  }
  q(gridVersions.size===16&&gridHashes.size>1,'visual mountain mesh cache did not follow completed roles');
  for(let r of Object.values(hmExpandedDistrictPlans.plans).filter(v=>v.terrace&&v.i!==i))for(let b of r.terraceGround)for(let [x,y] of [[b.l,b.t],[b.r,b.b],[(b.l+b.r)/2,(b.t+b.b)/2],[b.l-3,b.t-3],[b.r+3,b.b+3]]){otherChecks++;q(hmDistrictTerraceSlope(r.i,x,y,true)===hmDistrictTerraceSlope(r.i,x,y),'other mountain clearing changed '+r.name)}
 }finally{p.b.splice(0,p.b.length,...levels);mapZoom=oldZoom}
 return {i,points:points.length,groundChecks,staticChecks,otherChecks,flatOld,released,raised,masks,errors,unchanged:JSON.stringify(S)===old};
}

// House Metal: the campaign's farms and boulders. Loaded with the map's other scripts, on the page and in the map's painter.
// Every farm covers the same ground, at every zoom and in every season. Only the barn, crops and animals differ.
const HM_FARM={size:.85,w:5.65,h:3.95,room:7.05,rim:[[-1,-1],[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[-.5,-1],[.5,-1],[-.5,1],[.5,1]]};
// Free ground between the farmyard at q and a round thing of size r.
function hmFarmGap(q,v,r=0){return Math.hypot(Math.max(0,Math.abs(q.x-v.x)-HM_FARM.w),Math.max(0,Math.abs(q.y-v.y)-HM_FARM.h))-r}
function hmFarmsApart(a,b){return Math.abs(a.x-b.x)>=2*HM_FARM.w+.5||Math.abs(a.y-b.y)>=2*HM_FARM.h+.5}
// The whole yard keeps this far from a line or shore measured by "distance".
function hmFarmRim(q,distance,least){let d=distance(q);if(d>=HM_FARM.room+least)return true;if(d<HM_FARM.h+least)return false;return HM_FARM.rim.every(([x,y])=>distance({x:q.x+x*HM_FARM.w,y:q.y+y*HM_FARM.h})>=least)}
// Does a whole farm stand clear at q? Nothing may touch it: shore, water, roads, castle and halls, landmarks, other farms.
function hmFarmFits(i,q,others,farms,trails){
 let poly=geom.polys[i];if(!pointInPoly(q.x,q.y,poly)||provinceClearance(q,poly)<HM_FARM.h+.4||farms.some(v=>!hmFarmsApart(q,v))||others.some(v=>hmFarmGap(q,v,v.r)<.5))return false;
 if(hmFarmGap(q,drySettlementSite(i),isCapital(i)?9:6)<1||specialtyOf(i)&&hmFarmGap(q,specialtySite(i),6)<.5||hmFarmGap(q,hmBeaconFoot(i),3)<.5)return false;
 if(!hmFarmRim(q,p=>pointInPoly(p.x,p.y,poly)?provinceClearance(p,poly):-1,.4)||hmDistrictClearance(i,q)<8.4*HM_FARM.size+.05||!hmFarmRim(q,p=>sceneWaterDistance(i,p),.6))return false;
 if(!hmFarmRim(q,p=>hmFarmRoads(i,p,HM_FARM.room+.5),.5)||trails&&!hmFarmRim(q,p=>artRoadDistance(i,p,HM_FARM.room+.5),.5))return false;
 return !ashborneRidgeFootprint(q,HM_FARM.room)&&!(S.p[i].terrain==='mountain'&&hmFarmSteep(i,q));
}
function hmFarmRoads(i,q,limit=Infinity){return hmRoadMinPaths(q.x,q.y,farmSiteCache(i).roads,limit)}
const hmBeaconFoot=i=>{let q=beaconSite(i);return {x:q.x,y:q.y-2}};
function hmFarmSteep(i,q){let r=mountainRelief(i);for(let [x,y] of [[0,0],[-6,0],[6,0],[0,-4],[0,5]])if(r.elevation(q.x+x,q.y+y)>1.2)return true;return false}
// The nearest spot with room for a whole farm, starting at q; none is better than a small one.
const hmFarmRings=Array.from({length:6},(_,ring)=>Array.from({length:ring?8:1},(_,k)=>{let a=(k+ring*.5)*Math.PI/4;return [Math.cos(a)*ring*3,Math.sin(a)*ring*3]}));
function hmFarmSpot(i,q,others,farms,trails=true,reach=4,first=0){
 for(let ring=first;ring<=reach;ring++)for(let [dx,dy] of hmFarmRings[ring]){let p=ring?{...q,home:q.x,x:q.x+dx,y:q.y+dy}:q;if(hmFarmFits(i,p,others,farms,trails))return p}
 return null;
}
const hmLandmarkRoom=5;
function hmFarmOthers(i){return provinceScenery(i).filter(v=>v.type!=='farm').map(v=>({x:v.x,y:v.y,r:hmLandmarkRoom}))}
// Fields of farm country grow with the farms built there. Elsewhere one farm appears once farms are built.
// The places are settled for the largest number at once, so no farm moves when another is built.
function hmFarmFields(i){
 const p=S.p[i],open=['plains','river'].includes(p.terrain),key=i+':'+p.terrain;if(fieldLayoutCache.has(key))return fieldLayoutCache.get(key);
 let ash=ashborneTreeProvince(i),want=open&&!ash?3:1,sites=[],a=geom.centers[i],pool=detailSites(i).filter(q=>Math.hypot(q.x-a.x,q.y-a.y)>9),others=hmFarmOthers(i),farms=provinceScenery(i).filter(hmIsFarm),old=[],
  add=(q,n,reach,first=0)=>{let s=hmFarmSpot(i,q,others,farms,true,reach,first);if(s){sites[n]={...s,n,z:HM_FARM.size};farms.push(s)}return s};
 // The places where farms have always stood come first, then any other with room.
 for(let q of open?pool:[]){if(old.length>=want)break;let v=drySettlementSite(i),clear=hmDistrictClearance(i,q);if(clear<8.7*.88+1||Math.hypot(q.x-v.x,q.y-v.y)<10||old.some(o=>Math.hypot(q.x-o.q.x,q.y-o.q.y)<8.7*o.z+6)||specialtyNear(i,q,10)||provinceScenery(i).some(o=>Math.hypot(q.x-o.x,q.y-o.y)<10))continue;
  let z=Math.min(ash?.55:.88,(clear-.45)/8.4,(artRoadDistance(i,q)-.85)/8.4,(provinceClearance(q,geom.polys[i])-.45)/8.4,(sceneWaterDistance(i,q)-.6)/8.4,Math.hypot(q.x-a.x,q.y-a.y)/17);if(z>=.40)old.push({q,z,n:old.length})}
 for(let o of old.slice().sort((a,b)=>b.z-a.z))add(o.q,o.n,5);
 // If the entire radius-one search failed, those same points cannot become free before radius four.
 for(let n=0;n<Math.min(want,2);n++)for(let reach of [1,4])for(let q of pool){if(sites[n])break;add(q,n,reach,reach===4?2:0)}
 sites=sites.filter(Boolean);sites.forEach((q,n)=>{q.n=n});fieldLayoutCache.set(key,sites);return sites;
}
function geographicFieldSites(i){let p=S.p[i],level=p.b[1]||0;return hmFarmFields(i).slice(0,['plains','river'].includes(p.terrain)?ashborneTreeProvince(i)?1:Math.min(3,1+Math.max(1,level)+(i%5===0?1:0)):level?1:0)}
// A farm among a province's landmarks takes the nearest spot with room, or leaves the list.
function hmFarmLandmarks(i,list){let out=[];for(let q of list){if(q.type==='orchard')continue;if(q.type!=='farm'){out.push(hmClearOfBeacon(i,q,list));continue}let s=hmFarmSpot(i,q,list.filter(v=>v!==q&&v.type!=='orchard').map(v=>({x:v.x,y:v.y,r:hmLandmarkRoom})),[],false);if(s)out.push(s)}return out}
// A mill, shrine or hamlet that stood on the signal fire steps aside.
function hmClearOfBeacon(i,q,list){
 let b=hmBeaconFoot(i),far=v=>Math.hypot(v.x-b.x,v.y-b.y)>=8;if(far(q))return q;
 for(let d=2;d<=12;d+=2)for(let k=0;k<12;k++){let v={...q,x:q.x+Math.cos(k*Math.PI/6)*d,y:q.y+Math.sin(k*Math.PI/6)*d};if(far(v)&&provinceClearance(v,geom.polys[i])>=3.2&&pointInPoly(v.x,v.y,geom.polys[i])&&hmDistrictClearance(i,v)>=9&&!specialtyNear(i,v,SPECIALTY_MAP.room+2)&&sceneWaterDistance(i,v)>=4.2&&farmRoadDistance(i,v)>=3.2&&!list.some(o=>o!==q&&Math.hypot(o.x-v.x,o.y-v.y)<8))return v}
 return q;
}
function hmFarmRegion(i,list){let b=hmBeaconFoot(i),farms=hmFarmFields(i).concat(provinceScenery(i).filter(hmIsFarm)),out=list.filter(q=>!hmIsFarm(q)&&Math.hypot(q.x-b.x,q.y-b.y)>=8&&!farms.some(v=>hmFarmGap(v,q,4.5)<0)),fixed=hmFarmOthers(i).concat(out.map(v=>({x:v.x,y:v.y,r:4.5})));
 for(let q of list){if(!hmIsFarm(q))continue;let s=hmFarmSpot(i,q,fixed,farms);if(s){out.push(s);farms.push(s)}}return out}

const hmIsFarm=q=>q.type==='farm'||q.kind==='field'||q.kind==='pasture';
// Every farm of one province, with the seed that picks its barn, crop and animals.
function hmFarmsOf(i){return geographicFieldSites(i).map(q=>({...q,seed:i*37+q.n*19})).concat(provinceScenery(i).filter(hmIsFarm).map(q=>({...q,seed:i*37})),regionalSites(i).filter(hmIsFarm).map(q=>({...q,seed:hmFarmSeed(i,q)})))}
function hmFarmSeed(i,q){return i*79+Math.floor((q.home??q.x)*7)}

// Boulders: half sunk in the turf, away from everything that is built or farmed.
const hmBoulderCache=new Map();
function hmBoulders(i){
 let p=S.p[i];if(p.terrain!=='mountain'&&p.terrain!=='plains')return [];let key=i+':'+p.terrain+':'+(p.b[1]>>1)+':'+(p.b[2]||0)+':'+(towerAt(i)?1:0),kept=hmBoulderCache.get(key);if(kept)return kept;
 let c=geom.centers[i],mountain=p.terrain==='mountain',out=[],others=hmFarmOthers(i).concat(regionalSites(i).filter(v=>!hmIsFarm(v)).map(v=>({x:v.x,y:v.y,r:5}))),farms=hmFarmFields(i).concat(provinceScenery(i).filter(hmIsFarm),regionalSites(i).filter(hmIsFarm));
 if(towerAt(i))others.push({...towerMapPoint(i,.25),r:6});
 for(let q of detailSites(i).filter(q=>q.k>.82&&Math.hypot(q.x-c.x,q.y-c.y)>16).slice(0,mountain?7:2)){
  let r=1.9+jx(i,Math.floor(q.x))*1.3;if(mountain&&mountainRelief(i).elevation(q.x,q.y)>3)continue;
  if(artRoadDistance(i,q)<r+2||provinceClearance(q,geom.polys[i])<r+.8||sceneWaterDistance(i,q)<r+1||hmDistrictClearance(i,q)<r+1||specialtyNear(i,q,r+7)||Math.hypot(q.x-beaconSite(i).x,q.y-beaconSite(i).y)<r+4||others.some(v=>Math.hypot(q.x-v.x,q.y-v.y)<v.r+r)||farms.some(v=>hmFarmGap(v,q,r)<1))continue;
  out.push({x:q.x,y:q.y,r,seed:Math.floor(jx(i,Math.floor(q.y))*6)});others.push({x:q.x,y:q.y,r:r+2})}
 if(hmBoulderCache.size>600)hmBoulderCache.clear();hmBoulderCache.set(key,out);return out;
}
// Six groups of stones, each worked out once as a small height map: light from the upper left, cracks, lichen, turf at the foot, snow on top in the cold.
const hmBoulderPics=new Map();
function hmBoulderPic(seed,cold){
 let key=seed+(cold?'s':''),kept=hmBoulderPics.get(key);if(kept)return kept;
 const W=272,H=184,s=1/42,z=new Float32Array(W*H),rnd=k=>jx(seed*31+k,4177),stones=[];
 for(let k=0,n=2+seed%3;k<n;k++){let big=k?.42+rnd(k)*.35:1;stones.push({x:3+(k?(k%2?1:-1)*(1.05+rnd(k+9)*.75):0),y:2.75+(k?.10+rnd(k+17)*.55:0),r:big*1.22,h:big*(1.05+rnd(k+23)*.35),a:rnd(k+31)*3,f:.62+rnd(k+37)*.2,cut:Array.from({length:9},(_,j)=>[rnd(k*9+j+50)*6.283,.55+rnd(k*9+j+70)*.38])})}
 const noise=(x,y)=>reliefNoiseAt(x*8+seed*40,y*8);
 // Each stone is a dome with flat faces broken off it.
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){let X=x*s,Y=y*s,top=0;for(let q of stones){let u=(X-q.x)/q.r,v=(Y-q.y)/q.r/q.f,an=Math.atan2(v,u),d=(u*u+v*v)*(1+.22*Math.sin(an*2+q.a)+.14*Math.sin(an*3+q.a*5));if(d>1.3)continue;let h=1.18-d*.62;for(let [a,w] of q.cut)h=Math.min(h,(w+.42-(u*Math.cos(a)+v*Math.sin(a)))*1.55);h+=(noise(X*2.6,Y*2.6)-.5)*.16+(noise(X*8,Y*8)-.5)*.09;h-=Math.max(0,d-.72)*2.6;top=Math.max(top,h*q.h)}z[y*W+x]=Math.max(0,top)}
 let cv=document.createElement('canvas');cv.width=W;cv.height=H;let g=cv.getContext('2d');if(!g?.createImageData)return null;
 // Soft shade on the ground, down and to the right.
 for(let q of stones){let r=q.r*1.25;g.save();g.translate((q.x+.38)/s,(q.y+.40)/s);g.scale(r/s,r*q.f*.8/s);let c=g.createRadialGradient(0,0,.2,0,0,1);c.addColorStop(0,cold?'#3a475a88':'#1f2e2288');c.addColorStop(.65,cold?'#3a475a44':'#1f2e2244');c.addColorStop(1,'#1f2e2200');g.fillStyle=c;g.fillRect(-1,-1,2,2);g.restore()}
 let im=g.getImageData(0,0,W,H),o=im.data,lift=.62,row=new Float32Array(W*H).fill(-1),at=(x,y)=>z[Math.max(0,Math.min(H-1,y))*W+Math.max(0,Math.min(W-1,x))];
 // Farther rows first: height lifts a point up the picture and nearer stone covers it.
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){let h=z[y*W+x];if(h<.05)continue;let dx=(at(x+1,y)-at(x-1,y))/(2*s),dy=(at(x,y+1)-at(x,y-1))/(2*s),l=1/Math.hypot(dx,dy,1),light=(dx*.56+dy*.40+.72)*l,n=noise(x*s*5,y*s*5),m=noise(x*s*1.7+7,y*s*1.7),t=Math.max(.42,Math.min(1.12,.50+light*.62))+(n-.5)*.15,base=[176,172,160];
  if(m>.60&&light>.3){let k=Math.min(1,(m-.60)*5)*.45;base=base.map((v,j)=>v+([140,148,104][j]-v)*k)}
  let c=[base[0]*t+6*light,base[1]*t+4*light,base[2]*t+(1-t)*22];
  if(cold){let k=massifSmooth((l-.50+(n-.5)*.25)/.22)*massifSmooth((h-.18)/.25);c=c.map((v,j)=>v+([232,238,244][j]*(.72+.30*Math.max(0,light))-v)*k)}
  else if(h<.34){let k=(1-h/.34)*.62;c=c.map((v,j)=>v+([78,96,58][j]-v)*k)}
  let Y0=Math.min(Math.round(y-h*lift/s),y);for(let Y=Math.max(0,Y0);Y<=y;Y++){let k=Y*W+x,p=k*4,a=Math.min(1,(h-.05)/.10);if(a<1&&row[k]>=0)a=1;for(let j=0;j<3;j++)o[p+j]=o[p+3]?o[p+j]*(1-a)+c[j]*a:c[j];o[p+3]=Math.max(o[p+3],a*255);row[k]=h}}
 g.putImageData(im,0,0);hmBoulderPics.set(key,cv);return cv;
}
function hmDrawBoulder(g,x,y,r,seed,cold){let pic=hmBoulderPic(seed%6,cold);if(!pic)return;let w=r*2.35;g.imageSmoothingQuality='high';g.drawImage(pic,x-w/2,y-w*.42,w,w*pic.height/pic.width)}
function drawNaturalOutcrops(onlyVisible=false){
 if(mapZoom<4)return;let winter=landscapeSeason()===3;
 for(let i=0;i<S.p.length;i++){if(onlyVisible&&!inView(i))continue;let cold=winter||climateAt(i)==='tundra';for(let q of hmBoulders(i))hmDrawBoulder(ctx,q.x,q.y,q.r,q.seed,cold)}
}

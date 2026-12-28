// Expanded campaign world. Canonical geography is retained for fresh gameplay rules.
const WORLD_EXPANSION=2.5;
// Optional local radial widening. f(r)=r(1+a exp(-r²/R²)) has positive derivative for a<=1; shared vertices remain continuous and topology stays exact.
const WORLD_WIDEN=1;
const hmWidenCenters=WORLD_WIDEN?[{"x":102.89,"y":327.401,"a":0.72,"r":30},{"x":374.035,"y":679.689,"a":0.72,"r":34.67},{"x":126.602,"y":510.419,"a":0.65,"r":24.58},{"x":225.482,"y":148.503,"a":0.55,"r":24},{"x":191.417,"y":733.179,"a":0.55,"r":24.05},{"x":198.005,"y":604.446,"a":0.55,"r":24},{"x":344.8133126,"y":620.175941,"a":0.55,"r":38.56},{"x":233.1398817,"y":217.9439949,"a":0.55,"r":39.51},{"x":132.384,"y":946.403,"a":0.55,"r":43},{"x":140.6090067,"y":184.1654174,"a":0.37,"r":24},{"x":393.631,"y":323.564,"a":0.37,"r":24},{"x":311.1244651,"y":728.0452529,"a":0.37,"r":25.71},{"x":267.6593067,"y":769.2512349,"a":0.37,"r":30.79},{"x":360.3766964,"y":762.8433141,"a":0.37,"r":43},{"x":229.314,"y":425.135,"a":0.37,"r":43},{"x":142.4279995,"y":74.4719992,"a":0.37,"r":32.93},{"x":493.51934,"y":442.28501,"a":0.37,"r":37.48},{"x":598.93866,"y":872.35571,"a":0.37,"r":36.44}]:[];
function hmWorldPoint(p){let x=p.x,y=p.y;for(let c of hmWidenCenters){let dx=x-c.x,dy=y-c.y,t=1+c.a*Math.exp(-(dx*dx+dy*dy)/(c.r*c.r));x=c.x+dx*t;y=c.y+dy*t}return{x:x*WORLD_EXPANSION,y:y*WORLD_EXPANSION}}
function hmGeoPoint(p){let x=p.x/WORLD_EXPANSION,y=p.y/WORLD_EXPANSION;for(let k=hmWidenCenters.length-1;k>=0;k--){let c=hmWidenCenters[k],dx=x-c.x,dy=y-c.y,dd=dx*dx+dy*dy,R=c.r*c.r;if(dd<1e-20||dd>36*R)continue;let target=Math.sqrt(dd),r=target/(1+c.a);for(let j=0;j<8;j++){let q=r*r/R,e=c.a*Math.exp(-q),step=(r*(1+e)-target)/(1+e*(1-2*q));r=Math.max(0,Math.min(target,r-step));if(Math.abs(step)<1e-9)break}let t=r/target;x=c.x+dx*t;y=c.y+dy*t}return{x,y}}
function hmWorldBounds(b){let ps=[];for(let j=0;j<=16;j++){let t=j/16,x=b.x0+(b.x1-b.x0)*t,y=b.y0+(b.y1-b.y0)*t;ps.push(hmWorldPoint({x,y:b.y0}),hmWorldPoint({x,y:b.y1}),hmWorldPoint({x:b.x0,y}),hmWorldPoint({x:b.x1,y}))}return{x0:Math.min(...ps.map(p=>p.x)),x1:Math.max(...ps.map(p=>p.x)),y0:Math.min(...ps.map(p=>p.y)),y1:Math.max(...ps.map(p=>p.y))}}
// Two almost touching southern coast segments need the actual continuous
// warp sampled along their curves, not one stretched chord. The same
// interpolants (rounded canonically before the warp) enter both polygon
// borders and geo-edge paths, so shared vertices stay coincident.
function hmWorldChain(points,closed=false){let out=[],n=closed?points.length:points.length-1;for(let i=0;i<n;i++){let a=points[i],b=points[(i+1)%points.length];out.push(hmWorldPoint(a));if(!WORLD_WIDEN||Math.max(a.x,b.x)<218||Math.min(a.x,b.x)>226||Math.max(a.y,b.y)<950||Math.min(a.y,b.y)>955)continue;let steps=Math.max(1,Math.ceil(Math.hypot(b.x-a.x,b.y-a.y)/.12));for(let j=1;j<steps;j++){let t=j/steps;out.push(hmWorldPoint({x:Number((a.x+(b.x-a.x)*t).toFixed(9)),y:Number((a.y+(b.y-a.y)*t).toFixed(9))}))}}if(!closed&&points.length)out.push(hmWorldPoint(points[points.length-1]));return out}
function hmExpandWorld(g){let original=g.centers.map(p=>({...p}));g.polys=g.polys.map(poly=>hmWorldChain(poly,true));g.centers=g.centers.map(hmWorldPoint);g.edges=g.edges.map(e=>{let points=hmWorldChain(e.points);return {...e,points,length:points.slice(1).reduce((sum,p,i)=>sum+Math.hypot(p.x-points[i].x,p.y-points[i].y),0)}});g.coast=g.edges.filter(e=>e.owners.length===1);return original}
function hmCameraBoost(z){return 1+(WORLD_EXPANSION-1)*Math.max(0,Math.min(1,(z-1)/3.5))}
// The camera boost makes the land on screen much larger than the zoom says. Names, armies and castles
// move to the sharp close layer once the big picture has about one painted pixel for each screen point;
// the land itself is painted live a little later, because that costs more.
function hmCloseView(z=mapZoom){return z*hmCameraBoost(z)>=4.5}
function hmCloseLand(z=mapZoom){return z*hmCameraBoost(z)>=6.3}
function hmWorldRasterScale(z){let dpr=typeof window==='undefined'?1:Math.min(2,window.devicePixelRatio||1),target=Math.min(hmCloseLand(z)?2:3,Math.max(1,Math.ceil(baseMapWidth()*z*dpr/710)));return target/WORLD_EXPANSION}
// Each control point is [world x, world y, ridge elevation, cross-slope width].
const MASSIF_BOUNDS=hmWorldBounds({x0:300,y0:590,x1:483,y1:775}),MASSIF_DRAW_BOUNDS=hmWorldBounds({x0:300,y0:540,x1:483,y1:775});
const massifRidges=[
 [[335,633,0,12],[349,642,10,15],[363,650,25,21],[375,660,42,25],[388,673,59,28],[397,682,51,27],[411,691,43,26],[425,706,31,23],[434,720,17,19],[440,735,0,12]],
 [[389,675,49,22],[399,659,34,19],[411,650,25,19],[416,637,14,15],[427,625,0,11]],
 [[379,665,37,19],[367,678,27,20],[363,691,21,17],[351,703,12,13],[342,718,0,10]],
 [[397,684,43,22],[418,675,28,18],[432,679,22,18],[447,689,13,15],[464,692,0,9]],
 [[408,693,37,20],[397,708,26,18],[393,722,16,17],[382,738,9,12],[380,756,0,10]],
 [[366,653,22,16],[350,656,15,13],[340,664,11,12],[324,678,0,9]],
 [[421,707,21,17],[439,710,14,13],[448,721,8,11],[464,730,0,9]],
 [[360,692,16,14],[347,686,10,12],[334,690,5,10],[324,705,0,8]]
];
function massifSmooth(t){t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)}
function massifHeight(x,y,visual=false){
 const b=MASSIF_BOUNDS;if(x<=b.x0||x>=b.x1||y<=b.y0||y>=b.y1)return 0;const shelf=hmDistrictTerraceSlope(-1,x,y,visual);if(!shelf)return 0;({x,y}=hmGeoPoint({x,y}));
 // Domain warp gives the ridges branching rock faces and asymmetric, scalloped foothills.
 let wx=x+2.2*Math.sin(y*.139+x*.053)+1.2*Math.sin(x*.287-y*.095),wy=y+2.5*Math.cos(x*.122-y*.071)+1.0*Math.sin(y*.24+x*.17),first=0,second=0,third=0;
 for(const ridge of massifRidges){let h=0;for(let i=1;i<ridge.length;i++){let a=ridge[i-1],b=ridge[i],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((wx-a[0])*dx+(wy-a[1])*dy)/(dx*dx+dy*dy))),px=a[0]+dx*t,py=a[1]+dy*t,w=a[3]+(b[3]-a[3])*t,d=Math.hypot(wx-px,wy-py)/w;if(d>=1)continue;let crown=a[2]+(b[2]-a[2])*t,s=Math.max(0,1-d);h=Math.max(h,crown*Math.pow(s,1.48))}if(h>first){third=second;second=first;first=h}else if(h>second){third=second;second=h}else if(h>third)third=h}
 let rock=1+.045*Math.sin(x*.72+y*.91)+.035*Math.sin(x*1.48-y*.69)+.025*Math.cos(x*.31-y*.38);
 return Math.max(0,(first+second*.15+third*.06)*rock*shelf);
}
function massifFaceColor(f,winter){return landscapeStoneColor(f,[142,146,143],winter?[158,165,150]:[106,133,92],winter?15:34,winter?17:19,3.5,20,winter)}
// Detailed relief is painted only over a quantised, padded viewport. This
// preserves the original native per-world-unit detail while the overview
// remains one bounded raster, rather than allocating a 2.5x-wide mountain.
const hmReliefWindows=new Map();
function hmReliefWindow(kind,b,step,fn){if(!hmCloseLand()||!frameBounds)return null;if(mapZoom<4.5){step*=2;kind+='-wide'}let q=frameBounds,unit=step*20,edge=(v,o,up)=>o+(up?Math.ceil((v-o)/unit):Math.floor((v-o)/unit))*unit,r={x0:Math.max(b.x0,edge(q.x0-8,b.x0,false)),x1:Math.min(b.x1,edge(q.x1+8,b.x0,true)),y0:Math.max(b.y0,edge(q.y0-8,b.y0,false)),y1:Math.min(b.y1,edge(q.y1+48,b.y0,true))};if(r.x1<=r.x0||r.y1<=r.y0)return null;let key=kind+':'+Object.values(r).map(v=>v.toFixed(3)).join(':'),grid=hmReliefWindows.get(key);if(!grid){grid=reliefGrid(r,step,fn);hmReliefWindows.set(key,grid);while(hmReliefWindows.size>12)hmReliefWindows.delete(hmReliefWindows.keys().next().value)}return {key,grid}}
let massifGrid=null,massifGridMask=-1;
function drawMetalMassif(){
 let b=MASSIF_DRAW_BOUNDS,winter=landscapeSeason()===3,ppu=Math.min(6,reliefDetail());if(hmCloseLand()&&frameBounds&&(frameBounds.x1<b.x0||frameBounds.x0>b.x1||frameBounds.y1<b.y0||frameBounds.y0>b.y1))return;
 ctx.save();ctx.beginPath();for(let i=0;i<geom.polys.length;i++){let p=provinceBounds[i];if(p.x1<b.x0||p.x0>b.x1||p.y1<b.y0||p.y0>b.y1)continue;geom.polys[i].forEach((q,k)=>k?ctx.lineTo(q.x,q.y):ctx.moveTo(q.x,q.y));ctx.closePath()}ctx.clip();
 let mask=hmBluecrossVisualMask(),height=(x,y)=>massifHeight(x,y,true),tile=hmReliefWindow('massif-'+mask,MASSIF_BOUNDS,1.4,height);if(tile)drawReliefPicture(reliefPicture(tile.key+':'+ppu+':'+winter,ppu,tile.grid,f=>massifFaceColor(f,winter),4));else{if(!massifGrid||mask!==massifGridMask){massifGrid=reliefGrid(MASSIF_BOUNDS,1.4*WORLD_EXPANSION,height);massifGridMask=mask}drawReliefPicture(reliefPicture('massif:'+mask+':'+ppu+':'+winter,ppu,massifGrid,f=>massifFaceColor(f,winter),4))}
 ctx.restore();
}

// DEV-037 — the slender western Ashenhold ridge. Presentation only; no mountain terrain flag,
// movement penalty, road, elevation-dependent settlement placement or province changes.
const ASHBORNE_RIDGE_BOUNDS=hmWorldBounds({x0:607,y0:158,x1:644,y1:240}),ASHBORNE_RIDGE_DRAW_BOUNDS=hmWorldBounds({x0:607,y0:142,x1:644,y1:240});
const ashborneRidgeSpines=[
 [[625,161,0,6],[621,173,8,8],[624,183,25,11],[621,192,15,9],[624,204,28,11],[621,214,17,9],[623,222,12,8],[629,235,0,7]],
 [[624,184,20,9],[631,177,13,7],[635,169,5,6],[639,163,0,5]],
 [[624,204,21,8],[630,211,13,7],[632,220,8,6],[634,229,0,5]],
 [[622,214,13,7],[616,219,6,6],[616,226,0,4]]
];
function ashborneRidgeHeight(x,y){
 const b=ASHBORNE_RIDGE_BOUNDS;if(x<=b.x0||x>=b.x1||y<=b.y0||y>=b.y1)return 0;const X=x,Y=y;({x,y}=hmGeoPoint({x,y}));
 // Asymmetric, organically scalloped spurs, like the original Metal massif.
 const wx=x+1.25*Math.sin(y*.28+x*.09)+.62*Math.cos(x*.77-y*.19),wy=y+1.65*Math.cos(x*.21-y*.13)+.65*Math.sin(y*.51+x*.23);
 let first=0,second=0,third=0;
 for(const ridge of ashborneRidgeSpines){let h=0;
  for(let i=1;i<ridge.length;i++){const a=ridge[i-1],b=ridge[i],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((wx-a[0])*dx+(wy-a[1])*dy)/(dx*dx+dy*dy))),px=a[0]+dx*t,py=a[1]+dy*t,w=a[3]+(b[3]-a[3])*t,d=Math.hypot(wx-px,wy-py)/w;if(d>=1)continue;const z=a[2]+(b[2]-a[2])*t;h=Math.max(h,z*Math.pow(1-d,1.34))}
  if(h>first){third=second;second=first;first=h}else if(h>second){third=second;second=h}else if(h>third)third=h;
 }
 if(first<.025)return 0;
 const coast=provinceClearance({x:X,y:Y},geom.polys[ASHBORNE_SEAT])/WORLD_EXPANSION;if(coast<=0)return 0;
 const castle=geographicCenters[ASHBORNE_SEAT],clear=massifSmooth((Math.hypot(x-castle.x,y-castle.y)-10)/11);
 const rock=1+.055*Math.sin(x*.94+y*.91)+.038*Math.sin(x*1.58-y*.83)+.025*Math.cos(x*.56-y*.47);
 return Math.max(0,(first+.14*second+.045*third)*rock*massifSmooth(coast/3.5)*clear);
}
// Ground and projected rock footprints keep trees and decorative sites off the scree.
function ashborneRidgeFootprint(q,pad=0){
 const b=ASHBORNE_RIDGE_DRAW_BOUNDS;if(q.x<b.x0-pad||q.x>b.x1+pad||q.y<b.y0-pad||q.y>b.y1+pad)return false;
 for(const x of pad?[q.x-pad,q.x,q.x+pad]:[q.x]){
  if(ashborneRidgeHeight(x,q.y)>2.8)return true;
  for(let y=q.y;y<=q.y+19;y+=2.5){const z=ashborneRidgeHeight(x,y);if(z>3&&Math.abs(y-z*.60-q.y)<2.0+pad*.5)return true}
 }
 return false;
}
function ashborneRidgeColor(f,winter){return landscapeStoneColor(f,[130,131,130],winter?[153,160,142]:[110,128,95],winter?10:22,winter?13:9,2.4,12,winter)}
let ashborneRidgeGrid=null;
function drawAshborneWesternRidge(){
 const b=ASHBORNE_RIDGE_DRAW_BOUNDS;if(frameBounds&&(frameBounds.x1<b.x0||frameBounds.x0>b.x1||frameBounds.y1<b.y0||frameBounds.y0>b.y1))return;
 const winter=landscapeSeason()===3,ppu=reliefDetail(),tile=hmReliefWindow('west',ASHBORNE_RIDGE_BOUNDS,.9,ashborneRidgeHeight);
 ctx.save();pathProvince(geom.polys[ASHBORNE_SEAT]);ctx.clip();if(tile)drawReliefPicture(reliefPicture(tile.key+':'+ppu+':'+winter,ppu,tile.grid,f=>ashborneRidgeColor(f,winter),2.6));else{ashborneRidgeGrid=ashborneRidgeGrid||reliefGrid(ASHBORNE_RIDGE_BOUNDS,.9*WORLD_EXPANSION,ashborneRidgeHeight);drawReliefPicture(reliefPicture('west:'+ppu+':'+winter,ppu,ashborneRidgeGrid,f=>ashborneRidgeColor(f,winter),2.6))}ctx.restore();
}

// DEV-036: Ashenhold's volcanic landmark uses the same projected terrain mesh as the Metal massif.
// This is presentation only: the underlying province terrain, roads and movement never change.
let volcanoGrid=null;
function ashborneVolcanoSite(){
 const p=geom.centers[212]; // Volcano-band castle: Saltfang in layouts 6 and 7, Vesperhold in earlier layouts.
 // Fixed geographic landmark west of the territory seat.
 return {x:p.x-30*WORLD_EXPANSION,y:p.y+29*WORLD_EXPANSION};
}
function ashborneVolcanoSample(x,y,site){
 const u=(x-site.x)/((x>site.x?31:38)*WORLD_EXPANSION),v=(y-site.y)/(31*WORLD_EXPANSION),a=Math.atan2(v,u);
 const r=Math.hypot(u,v)/(1+.075*Math.sin(a*5+.8)+.045*Math.cos(a*9-1)+.035*Math.sin(a*13));
 if(r>=1)return {z:0,r,a};
 // Broad, branching basalt slopes and a recessed caldera with a very high rocky rim.
 let flutes=.88+.12*Math.cos(a*9+3*r)+.055*Math.cos(a*17-4*r);
 let z=r<.255?53+9*massifSmooth((r-.13)/.125):62*Math.pow(1-(r-.255)/.745,1.38)*flutes;
 ({x,y}=hmGeoPoint({x,y}));z*=1+.018*Math.sin(x*1.14+y*.82)+.022*Math.cos(x*.57-y*1.13);
 return {z:Math.max(0,z),r,a};
}
function ashborneVolcanoColor(f,winter){
 const r=f.r,a=f.a,rock=massifSmooth(f.z/14),ground=winter?[147,151,132]:[108,123,88];
 const basalt=[104,96,90],shade=.67+.48*f.light+f.variation*1.8;
 let rgb=ground.map((v,i)=>(v+(basalt[i]-v)*rock)*shade);
 // Molten caldera, dark crust around its lip, and two narrow cooling lava runs.
 const angleGap=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));
 const runA=angleGap(a,.92+.23*Math.sin(r*11)),runB=angleGap(a,2.42+.17*Math.cos(r*13));
 const channelA=massifSmooth((.095-runA)/.055)*massifSmooth((.84-r)/.10),channelB=massifSmooth((.080-runB)/.05)*massifSmooth((.66-r)/.13);
 const lava=r<.135?1:r<.235?0:Math.max(channelA,channelB)*(.82+.13*Math.sin(r*54+a*3));
 const scorch=r<.255?1:r<.83&&Math.min(runA,runB)<.13? .30:0;
 if(scorch)rgb=rgb.map((v,i)=>v*(1-scorch*.3)+[83,42,29][i]*scorch*.22);
 if(lava){let hot=r<.135?[247,142+24*Math.sin(a*9+r*40),37]:[212,91+29*Math.sin(r*45),23];rgb=rgb.map((v,i)=>v*(1-lava)+hot[i]*lava)}
 return rgb.map(v=>Math.max(0,Math.min(255,Math.round(v))));
}
function drawAshborneVolcano(){
 const site=ashborneVolcanoSite();
 const bounds={x0:site.x-42*WORLD_EXPANSION,x1:site.x+42*WORLD_EXPANSION,y0:site.y-66*WORLD_EXPANSION,y1:site.y+36*WORLD_EXPANSION};
 if(frameBounds&&(frameBounds.x1<bounds.x0||frameBounds.x0>bounds.x1||frameBounds.y1<bounds.y0||frameBounds.y0>bounds.y1))return;
 const winter=landscapeSeason()===3,ppu=reliefDetail(),volBounds={x0:site.x-42*WORLD_EXPANSION,y0:site.y-36*WORLD_EXPANSION,x1:site.x+42*WORLD_EXPANSION,y1:site.y+36*WORLD_EXPANSION},height=(x,y)=>ashborneVolcanoSample(x,y,site).z,tile=hmReliefWindow('volcano:'+site.x+':'+site.y,volBounds,.8,height);if(!tile&&(!volcanoGrid||volcanoGrid.site!==site.x+':'+site.y))volcanoGrid={...reliefGrid(volBounds,.8*WORLD_EXPANSION,height),site:site.x+':'+site.y};
 ctx.save();ctx.beginPath();for(let i=202;i<=226;i++){const b=provinceBounds[i];if(b.x1<bounds.x0||b.x0>bounds.x1||b.y1<bounds.y0||b.y0>bounds.y1)continue;geom.polys[i].forEach((p,k)=>k?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.closePath()}ctx.clip();
 drawReliefPicture(reliefPicture([tile?.key||'volcano:'+volcanoGrid.site,ppu,winter].join(':'),ppu,tile?.grid||volcanoGrid,f=>{let v=ashborneVolcanoSample(f.x,f.y,site);f.r=v.r;f.a=v.a;return ashborneVolcanoColor(f,winter)},4));
 ctx.restore();
}

function hmGeoDistance(a,b){let p=hmGeoPoint(a),q=hmGeoPoint(b);return Math.hypot(p.x-q.x,p.y-q.y)}
function hmZoomForSpan(span){let lo=1,hi=4;for(let i=0;i<14;i++){let m=(lo+hi)/2;if(m*hmCameraBoost(m)<span)lo=m;else hi=m}return (lo+hi)/2}
function hmLineBoxesOverlap(a,b){return Math.max(a.a.x,a.b.x)>=Math.min(b.a.x,b.b.x)&&Math.max(b.a.x,b.b.x)>=Math.min(a.a.x,a.b.x)&&Math.max(a.a.y,a.b.y)>=Math.min(b.a.y,b.b.y)&&Math.max(b.a.y,b.b.y)>=Math.min(a.a.y,a.b.y)}

function hmFigureReadability(){return 1.25}
function hmGroundReadability(){return 1.5}
// Existing village anchors and all nearby reservations remain authoritative.
// Request a larger true world-space settlement only where the additional
// projected footprint fits clear of the native land, water and other props.
const hmVillageRoom=new Map();
function hmVillageReadability(i,z){
 if(mapZoom<3.2||startupOverview)return z;let p=S.p[i],site=drySettlementSite(i),key=[i,p.b[1]||0,p.b[2]||0,site.x,site.y,towerAt(i)?1:0].join(':'),room=hmVillageRoom.get(key);
 if(room===undefined){let at={x:site.x,y:site.y-2.4},dist=q=>Math.hypot(q.x-at.x,q.y-at.y);room=Math.min(provinceClearance(at,geom.polys[i]),sceneWaterDistance(i,at))-1.4;
  for(let q of geographicFieldSites(i))room=Math.min(room,dist(q)-8.7*q.z-.6);
  for(let q of provinceScenery(i))room=Math.min(room,dist(q)-5.6);
  for(let q of regionalSites(i))room=Math.min(room,dist(q)-8.2);
  if(specialtyOf(i))room=Math.min(room,dist(specialtySite(i))-SPECIALTY_MAP.room);
  room=Math.min(room,dist(beaconSite(i))-4.5);if(towerAt(i))room=Math.min(room,dist(towerMapPoint(i,.25))-8);if(hmVillageRoom.size>=512)hmVillageRoom.clear();hmVillageRoom.set(key,room);
 }return Math.max(z,Math.min(z*1.5,Math.max(0,room)/32))
}

// Larger farm art still fits neighboring visual holdings. Each site receives
// half the real separation at most (with the original 8.4-unit radius bound).
function hmFarmNeighborScale(i,q){let a=farmSiteCache(i),p=S.p[i],key=(p.b[1]||0)+":"+(p.b[2]||0);if(a.neighborFit?.key!==key){let sites=[...geographicFieldSites(i),...provinceScenery(i).filter(v=>v.type==="farm"),...regionalSites(i).filter(v=>v.kind==="field"||v.kind==="pasture")],fit=new Map();for(let x of sites){let d=Infinity;for(let y of sites)if(x!==y&&Math.hypot(x.x-y.x,x.y-y.y)>.001)d=Math.min(d,Math.hypot(x.x-y.x,x.y-y.y));fit.set(x.x+","+x.y,Math.max(.01,(d-.15)/16.8))}a.neighborFit={key,fit}}return a.neighborFit.fit.get(q.x+","+q.y)??Infinity}

// A phone short of memory can empty a picture the game keeps, without a word: drawing it then paints nothing, and a pattern
// made from it leaves the last plain color in its place (a green sea on an iPhone, v0.127.1). So the kept pictures are looked
// at before the land is painted, and a finished land picture has to show blue water before it is shown or stored.
let hmPictureWitness=null,hmPictureLosses=0,hmDeepWaterCache=null;
function hmPictureProof(){let cv=document.createElement('canvas');cv.width=cv.height=16;return cv.getContext?.('2d',{willReadFrequently:true})||null}
function hmPictureEmpty(proof,cv){if(!cv||!(cv.width>1))return false;proof.clearRect(0,0,16,16);proof.drawImage(cv,0,0,cv.width,cv.height,0,0,16,16);let d=proof.getImageData(0,0,16,16).data;for(let i=3;i<d.length;i+=4)if(d[i])return false;return true}
function hmPicturesHeld(){try{let proof=hmPictureProof();if(!proof?.getImageData)return true;if(!hmPictureWitness){hmPictureWitness=document.createElement('canvas');hmPictureWitness.width=hmPictureWitness.height=64;let g=hmPictureWitness.getContext('2d');g.fillStyle='#2f5a6c';g.fillRect(0,0,64,64)}
 return ![hmPictureWitness,oceanFieldCache,swellTile,groundRollTile,regionalShadeCache?.canvas,groundTextureCache?.canvas,landWashPic?.cv,[...stillPics.values()].at(-1)?.cv].some(cv=>hmPictureEmpty(proof,cv))}catch(e){return true}}
function hmForgetPictures(){hmPictureLosses++;hmPictureWitness=oceanFieldCache=swellTile=groundRollTile=regionalShadeCache=groundTextureCache=landWashPic=campaignAtmosphereCache=null;landUnder=landOver=mapFrameCache=liveReliefCache=null;for(let m of [campaignModels,castleModels]){m.clear();m.bytes=0}stillPics.clear();RELIEF.kept.clear();RELIEF.bytes=0;hmReliefWindows.clear()}
function hmHoldPictures(){if(hmPicturesHeld())return true;hmForgetPictures();return false}
// Up to six places in open water, well away from every shore and the edge of the map.
function hmDeepWater(){if(hmDeepWaterCache?.geom===geom)return hmDeepWaterCache.spots;let spots=[],shore=geom.coast.flatMap(e=>e.points);for(let y=140;y<MAPH-120;y+=90)for(let x=140;x<MAPW-120;x+=90)if(!shore.some(p=>Math.hypot(p.x-x,p.y-y)<62)&&!geom.polys.some(q=>pointInPoly(x,y,q)))spots.push({x,y});let n=Math.min(6,spots.length);spots=Array.from({length:n},(_,k)=>spots[Math.floor((k+.5)*spots.length/n)]);hmDeepWaterCache={geom,spots};return spots}
function hmSeaSound(picture){try{let spots=hmDeepWater(),proof=hmPictureProof();if(!spots.length||!proof?.getImageData||!(picture?.width>200))return true;let k=picture.width/MAPW,good=0;for(let q of spots){proof.clearRect(0,0,16,16);proof.drawImage(picture,Math.round(q.x*k)-4,Math.round(q.y*k)-4,8,8,0,0,16,16);let d=proof.getImageData(0,0,16,16).data,s=[0,0,0,0];for(let i=0;i<d.length;i++)s[i&3]+=d[i];if(s[3]>6e4&&s[2]>s[1]&&s[2]>s[0]*1.3)good++}return good>=spots.length-1}catch(e){return true}}

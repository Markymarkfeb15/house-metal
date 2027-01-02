// The places round the castles: their buildings, at six levels each.
// Castles whose buildings are set out for their own ground (HOUSE_HALLS.md, "Every castle its own place"; tools/campaign-art/hall_sites.py), some of them
// tied to the castle by a street, a railway, a bridge or a stream of iron.
// Every picture is drawn at the castle's own foot point: castle-campaign-place-<name>-<part>-<level>[_snow]. Numbers are castle units on the map,
// x to the right and y toward the viewer. parts: the ground a building takes: left, right, back, front. keep: ground the land's own roads go round.
// roads: the buildings with a street of their own, drawn at that building's level. ground and front: pieces under and over the castle that grow with a building.
const HM_PLACES={
 Metalhold:{label:[13.5,10.6],parts:{armory:[20,39,-1,19],barracks:[-45,-29,17,33],stables:[7,23,47,61],magetower:[-35,-25,-9,1],market:[-25,0,45,60]},ground:{ground:'armory'},roads:['barracks','stables'],
  keep:[[-34,-22,36,47],[-22,-12,30,38],[-12,0,29,37],[0,10,29,38],[10,18,24,35],[17,25,17,29]]},
 Coldwater:{label:[-15,11.5],parts:{armory:[35,55,-7,11],barracks:[31,51,26,45],stables:[-54,-32,-10,8],magetower:[-32,2,42,76],market:[13,43,60,80]},ground:{ground:'armory'},front:{front:'armory'},roads:['barracks'],
  keep:[[-38,-28,-15,20],[-32,-14,14,31],[-14,8,26,34],[8,28,16,32],[26,37,-14,18],[-32,-12,-38,-18],[-12,14,-40,-31],[14,33,-36,-18],[-40,-30,27,37]]},
 Highmere:{label:[-1,10.6],parts:{barracks:[-20,16,33,45],armory:[20,37,1,19],stables:[-41,-19,44,66],magetower:[17,29,-33,-21],market:[-31,-18,-10,17]},roads:['armory','barracks'],keep:[]},
 Pinebarrow:{label:[4,11.4],parts:{armory:[20,47,24,44],barracks:[-48,-24,5,31],stables:[-29,8,42,55],magetower:[33,53,-8,2],market:[11,40,51,67]},roads:['barracks','magetower'],keep:[]},
 Gullwatch:{label:[1,15.4],parts:{armory:[16,46,19,37],barracks:[-45,-22,9,24],stables:[-36,-12,48,63],magetower:[31,42,-27,-20],market:[-3,19,43,58]},roads:['barracks','armory'],keep:[]},
 Southwatch:{label:[-15,15],parts:{armory:[5,27,43,57],barracks:[24,47,-4,11],stables:[36,58,-42,-28],magetower:[-32,-17,-33,-23],market:[-15,0,39,49]},roads:['barracks','armory'],keep:[]},
 Crowfield:{label:[5,13.2],parts:{armory:[16,40,12,27],barracks:[-14,8,57,71],stables:[14,33,57,69],magetower:[30,45,-30,-20],market:[1,17,36,47]},roads:['barracks','armory'],keep:[]},
 Charhold:{label:[-22,21.6],parts:{armory:[-3,26,57,76],barracks:[-40,-21,20,32],stables:[-40,-20,-22,-9],magetower:[15,28,-28,-20],market:[-29,-11,50,62]},roads:['barracks','armory'],keep:[]},
 Thornwall:{label:[12,34],parts:{armory:[29,51,31,44],barracks:[-13,19,26,46],stables:[-44,-25,-17,-5],magetower:[26,41,-20,-11],market:[11,25,44,53]},roads:['barracks'],keep:[]},
 Stormhaven:{label:[-2,13],parts:{armory:[21,45,16,31],barracks:[-45,-21,13,29],stables:[-43,-17,-26,-9],magetower:[15,27,-28,-20],market:[-3,11,44,54]},roads:['barracks','armory'],keep:[]},
 Kingsrest:{label:[-13,11.5],parts:{armory:[24,44,15,28],barracks:[4,21,26,38],stables:[-1,13,-67,-51],magetower:[-29,-16,1,10],market:[-18,-6,36,44]},roads:['barracks','armory'],keep:[]},
 Windmere:{label:[4,27],parts:{armory:[17,39,4,18],barracks:[-31,-12,12,25],stables:[-39,-17,-10,4],magetower:[12,29,-27,-17],market:[-38,-22,40,51]},roads:['barracks','armory'],keep:[]},
 // House Moon: the full moon stands on the mage's tower, and the forge road crosses the river
 Elderwood:{label:[21,10],parts:{armory:[13,32,62,75],barracks:[-33,-12,38,51],stables:[-36,-18,96,108],magetower:[-40,-29,6,13],market:[-29,-10,57,70]},roads:['barracks','armory'],keep:[]},
 // House Stone: an old stone gate with the crystal hanging in it
 Stonehold:{label:[17,8],parts:{armory:[-42,-25,-14,-2],barracks:[-27,-3,46,62],stables:[10,32,35,49],magetower:[-52,-34,56,68],market:[-5,14,66,79]},roads:['barracks','stables'],keep:[]},
 // House Ashborne: a hooded figure holds up the crystal for a lantern
 Ashenhold:{label:[-30,-6],parts:{armory:[22,44,34,49],barracks:[-9,14,68,83],stables:[27,50,-21,-6],magetower:[-31,-16,40,50],market:[-34,-14,64,77]},roads:['armory','magetower'],keep:[]},
 // House Metal: a giant's smithy, the hammer hangs over the anvil the stables are in
 Oakford:{label:[20,24],parts:{armory:[-50,-18,31,56],stables:[-18,11,50,69],barracks:[-22,6,92,114],magetower:[-44,-32,-14,-4],market:[-41,-20,74,92]},roads:['armory','stables'],keep:[]},
 // House Frost: the fleet that froze behind its flagship
 Breakwater:{label:[30,4],parts:{barracks:[-53,-21,18,40],armory:[-7,25,40,62],stables:[-47,-15,56,82],magetower:[-53,-33,-16,-3],market:[21,40,27,45]},roads:['barracks','armory'],keep:[]},
 // House Shade: a bronze chain runs out to sea, and something pulls
 Barleydale:{label:[-34,-12],parts:{armory:[-19,8,35,57],barracks:[-51,-23,20,45],stables:[-57,-29,58,79],magetower:[30,44,26,39],market:[-21,-3,60,77]},roads:['barracks','armory'],front:{chain:'armory'},keep:[]},
 // House Ashborne: a lighthouse that is dark toward the land
 Northgale:{label:[22,10],parts:{armory:[-45,-17,18,37],barracks:[-13,11,42,61],stables:[-51,-25,-27,-5],magetower:[17,31,-67,-56],market:[-42,-17,41,54]},roads:['armory','barracks'],keep:[]},
 // House Metal: an iron clock in the snow, its buildings are the hours
 Ashenbank:{label:[26,16],parts:{armory:[-20,2,41,60],barracks:[-45,-21,75,93],stables:[-72,-48,51,68],magetower:[-42,-30,19,28],market:[-14,3,73,90]},ground:{dial:'armory'},roads:['magetower','armory'],keep:[]},
 // House Frost: a frozen sea, and the buildings ride its waves
 Redwater:{label:[-30,0],parts:{armory:[-46,-14,32,54],barracks:[-12,21,41,63],stables:[21,53,27,50],magetower:[46,69,-20,-4],market:[-37,-20,60,77]},roads:['armory','barracks'],keep:[]},
 // House Ashborne: nothing to see but doors in the grass, and one chimney
 Gloamwatch:{label:[-35,1],parts:{armory:[-28,-2,22,40],barracks:[5,33,22,41],stables:[-4,22,48,64],magetower:[18,38,-15,0],market:[-26,-9,46,63]},roads:['armory','barracks'],keep:[]},
 // House Shade: four buildings round a ring of sand, like four fighters
 Vesperhold:{label:[-32,12],parts:{armory:[-21,1,49,67],barracks:[31,52,49,67],stables:[3,29,77,95],magetower:[25,34,24,32],market:[37,54,91,108]},ground:{ring:'armory'},roads:['armory'],keep:[]},
 // The moon stands over its pool, and every building wears a piece of the night.
 Marshgate:{label:[46,26],parts:{armory:[-49,-29,-2,14],barracks:[8,33,50,68],stables:[-39,-15,27,44],magetower:[-14,6,26,45],market:[-10,7,56,74]},roads:['magetower','armory'],keep:[]},
 // Everything came out of the sea: a coiled shell for a forge, a scallop over the barracks, and an oyster whose pearl is the crystal.
 Pearlstrand:{label:[-6,26],parts:{armory:[4,32,25,43],barracks:[-66,-41,21,42],stables:[38,63,28,44],magetower:[-39,-22,17,31],market:[32,48,54,70]},roads:['magetower','armory'],keep:[]},
 // The sun's chariot comes down the hill from the gate with the stables in its car.
 Glenwatch:{label:[-12,26],parts:{armory:[-45,-21,12,29],barracks:[14,39,-7,10],stables:[3,46,26,46],magetower:[-61,-48,19,31],market:[1,17,46,62]},roads:['stables','armory'],keep:[]},
 // A giant's drinking horn lies on the forge and pours copper.
 Copperhill:{label:[-14,50],parts:{armory:[-47,-14,14,36],barracks:[-2,23,29,48],stables:[-56,-32,44,61],magetower:[-72,-54,21,35],market:[7,22,56,72]},roads:['armory','barracks'],keep:[]}
};
function hmPlace(i){let n=S?.p?.[i]?.name;return n&&hmExpandedDistrictPlans.plans[i]?HM_PLACES[n]||null:null}
function hmPlaceSheet(i,part,level){let id='castle-campaign-place-'+S.p[i].name.toLowerCase()+'-'+part+'-'+level,s=globalThis.hmStill?.sheets;return !s?.[id]&&!s?.[id+'_snow']?null:hmHallCold(i)&&s[id+'_snow']||!s[id]?id+'_snow':id}
// The land, the roads and the trees make room for what stands there: the plan's fixed plots are moved to the new ones.
for(let row of Object.values(hmExpandedDistrictPlans.plans)){let q=HM_PLACES[row.name];if(!q)continue;let c=row.campus,k=c.peak,[ox,oy]=c.origin,box=([l,r,t,b],up=0)=>({l:ox+l*k,r:ox+r*k,t:oy+(t*.6-up)*k,b:oy+b*.6*k}),none={l:-9e4,r:-9e4+1,t:-9e4,b:-9e4+1},hull=b=>[[b.l,b.b],[b.l,b.t],[b.r,b.t],[b.r,b.b]];
 for(let r of Object.values(row.roles)){let a=q.parts[r.role],g=box(a),v=box(a,r.role==='magetower'?16:9);r.anchor=[(g.l+g.r)/2,(g.t+g.b)/2];r.parts=[{ground:g,visual:v},{ground:none,visual:none}];r.ground=g;r.visual=v;r.hallHull=hull(g);r.roadHull=hull(none);r.special=null;r.rot=false}
 c.parts=[...q.keep,q.parts.market].map(b=>({role:'shared',ground:none,visual:box(b)}));c.place=true;delete c.towerAnchor}
{const older=civicCampusHall;civicCampusHall=function(p,i,art,role,level,plan,c,geometryOnly){let q=hmPlace(i),id=q&&hmPlaceSheet(i,role,level),sheet=id?hmStill.sheets[id]:null,f=sheet?.pics.still;if(!f)return older(p,i,art,role,level,plan,c,geometryOnly);
 let pic=geometryOnly?null:stillPic(id,'still',art.tint);if(!geometryOnly&&!pic)return null;let k=art.k*settlementMapScale(i),o=hmHouseSite(i),u=k/sheet.ppm,v={l:o.x-f[4]*u,r:o.x+(f[2]-f[4])*u,t:o.y-f[5]*u,b:o.y+(f[3]-f[5])*u};
 return {role,level,at:{x:0,y:0},pic,u:1,k,origin:o,center:[0,0],b:{l:0,r:0,t:0,b:0},height:0,depth:q.parts[role][3],motif:id,visual:v}}}
{const older=civicCampusDraw;civicCampusDraw=globalThis.civicCampusDraw=function(g,p,i,detail,art){let q=hmPlace(i),near=q&&mapZoom>=3.2&&!startupOverview;if(!near||!CIVIC_ROLES.some(r=>civicLevel(p,r))&&!(p.b[2]>0))return older(g,p,i,detail,art);
 let k=art.k,kept=p.b.slice(),lv=r=>r==='market'?Math.min(3,p.b[2]||0):civicLevel(p,r),put=(part,level)=>{let id=level&&hmPlaceSheet(i,part,level),pic=id&&stillPic(id,'still',art.tint);if(pic)stillDraw(g,pic,0,2,k/pic.ppm)},
  halls=[...CIVIC_ROLES,'market'].filter(lv).sort((a,b)=>q.parts[a][3]-q.parts[b][3]),all=s=>Object.entries(s||{}).forEach(([part,r])=>put(part,lv(r)));
 g.imageSmoothingQuality='high';q.roads.slice().sort((a,b)=>lv(a)-lv(b)).forEach(r=>put('road_'+r,lv(r)));all(q.ground);halls.filter(r=>q.parts[r][3]<4).forEach(r=>put(r,lv(r)));
 try{for(let n=3;n<7;n++)p.b[n]=0;older(g,p,i,detail,art)}finally{for(let n=3;n<7;n++)p.b[n]=kept[n]}
 all(q.front);halls.filter(r=>q.parts[r][3]>=4).forEach(r=>put(r,lv(r)));
 if(globalThis.hmCaptureCampusProof?.[i])globalThis.hmCaptureCampusProof[i].roles=halls.filter(r=>r!=='market');
 if(globalThis.hmCaptureCivicProof)globalThis.hmCaptureCivicProof[i]=halls.filter(r=>r!=='market').map(role=>({role,side:hmDistrictPlanData(i).roles[role].side}));
 return true}}
// A tap may land high on a tower: what counts is the picture, at the size it has at this zoom, not the ground it takes.
{const older=civicCampusTapped,all=Object.entries(hmExpandedDistrictPlans.plans).filter(([,row])=>HM_PLACES[row.name]);civicCampusTapped=function(x,y){let kept=[];for(let [i,row] of all){let o=hmHouseSite(+i),k=hmHouseScale(+i),q=HM_PLACES[row.name].parts;for(let r of Object.values(row.roles)){let [l,e,t,b]=q[r.role];kept.push([r.parts[0],r.parts[0].visual]);r.parts[0].visual={l:o.x+l*k,r:o.x+e*k,t:o.y+(t*.6-44)*k,b:o.y+b*.6*k}}}try{return older(x,y)}finally{for(let [part,v] of kept)part.visual=v}}}
{const older=hmHallMarket;hmHallMarket=function(i,site,z){return hmPlace(i)&&mapZoom>=3.2?true:older(i,site,z)}}
{const older=civicLabelOffset;civicLabelOffset=function(i){let q=!startupOverview&&mapZoom>=4.5&&hmPlace(i);if(!q)return older(i);let b=civicCaptionRect(i,[0,0]),k=hmHouseScale(i);return [q.label[0]*k,hmHouseSite(i).y+q.label[1]*k-b.t]}}
// Townsfolk who walk behind a hall of a place are not drawn on its roof: they come out on the other side.
globalThis.document?.addEventListener('DOMContentLoaded',()=>{if(typeof mapFolkDraw!=='function')return;const older=mapFolkDraw;mapFolkDraw=function(g,q){for(let i=0;i<S.p.length;i++){let v=hmPlace(i);if(!v)continue;let o=hmHouseSite(i),k=hmHouseScale(i),x=(q.x-o.x)/k,y=(q.y-o.y)/k,p=S.p[i];
 for(let [r,[l,e,t,b]] of Object.entries(v.parts))if((r==='market'?p.b[2]>0:civicLevel(p,r)>0)&&x>l-1&&x<e+1&&y>t*.6-(r==='magetower'?34:14)&&y<b*.6+.5)return}
 return older(g,q)}});
// A castle carved into its mountain (HM_CRAG, landscape.js) keeps one size at every zoom, so its place does too, and the rock stays off its ground.
function hmCragPlace(i){return hmCragSeat(i)?hmPlace(i):null}
{const older=hmHouseScale;hmHouseScale=function(i){return hmCragPlace(i)?hmDistrictPlanData(i).campus.peak*.97*hmOverviewSize():older(i)}}
{const older=hmHouseSite;hmHouseSite=function(i){if(!hmCragPlace(i))return older(i);let [x,y]=hmDistrictPlanData(i).campus.origin;return {x,y}}}
function hmCragPlaceBoxes(i){let q=hmCragPlace(i),{campus:c}=hmDistrictPlanData(i),k=c.peak,[x,y]=c.origin;return [...Object.entries(q.parts)].map(([role,[l,r,t,b]])=>({role,l:x+l*k,r:x+r*k,t:y+t*.6*k,b:y+b*.6*k}))}
{const older=hmCragHalls;hmCragHalls=function(i){if(!hmCragPlace(i))return older(i);return hmCragPlaceBoxes(i).flatMap(q=>{let n=Math.max(1,Math.round((q.r-q.l)/9));return Array.from({length:n},(_,j)=>({role:q.role,x:q.l+(q.r-q.l)*(j+.5)/n,y:(q.t+q.b)/2+2}))})}}
{const older=hmDistrictRoadBoxes;globalThis.hmDistrictRoadBoxes=function(i){return hmCragPlace(i)?older(i).concat(hmCragPlaceBoxes(i).map(q=>({...q,t:q.t+(q.b-q.t)*.5}))):older(i)}}
{const older=hmDistrictParts;globalThis.hmDistrictParts=function(i,key){return hmCragPlace(i)?older(i,key).slice(0,1).concat(hmCragPlaceBoxes(i).map(q=>({l:q.l-1,r:q.r+1,t:q.t-6,b:q.b+1}))):older(i,key)}}
{const older=drawHmCragHalls;drawHmCragHalls=function(i){let q=hmCragPlace(i);if(!q)return older(i);if(mapZoom<3.2||startupOverview||!globalThis.hmCivicData)return;
 let p=S.p[i],art=campaignCastleArt(p,i),o=hmHouseSite(i),k=hmHouseScale(i),lv=r=>r==='market'?Math.min(3,p.b[2]||0):civicLevel(p,r),put=(part,level)=>{let id=level&&hmPlaceSheet(i,part,level),pic=id&&stillPic(id,'still',art.tint);if(pic)stillDraw(ctx,pic,0,0,k/pic.ppm)};
 ctx.save();ctx.translate(o.x,o.y);ctx.imageSmoothingQuality='high';q.roads.slice().sort((a,b)=>lv(a)-lv(b)).forEach(r=>put('road_'+r,lv(r)));Object.entries(q.ground||{}).forEach(([part,r])=>put(part,lv(r)));
 [...CIVIC_ROLES,'market'].filter(lv).sort((a,b)=>q.parts[a][3]-q.parts[b][3]).forEach(r=>put(r,lv(r)));ctx.restore()}}

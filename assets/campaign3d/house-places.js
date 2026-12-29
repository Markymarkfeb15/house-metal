// CONCEPT, not loaded by the game yet: index.html has no line for this file, and its pictures are not in the repository. It waits for Mark's word.
// Castles whose buildings are set out for their own ground (HOUSE_HALLS.md, "Every castle its own place"; tools/campaign-art/hall_sites.py).
// Every picture of a place is drawn at the castle's own foot point: castle-campaign-place-<name>-<part>[_snow]. Numbers are castle units on the
// map, x to the right and y toward the viewer, the castle's middle at 0,0. `at` is the ground a building takes: left, right, back, front.
const HM_PLACES={
 Metalhold:{label:12,parts:{ground:[],armory:[20,39,-1,19],barracks:[-45,-29,17,33],stables:[7,23,47,61],magetower:[-35,-25,-9,1],market:[-25,0,45,60]},keep:[[-34,-22,36,47],[-22,-12,30,38],[-12,0,29,37],[0,10,29,38],[10,18,24,35],[17,25,17,29]]},
 Coldwater:{label:11.6,parts:{ground:[],front:[],armory:[35,55,-7,11],barracks:[31,51,26,45],stables:[-54,-32,-10,8],magetower:[-32,2,42,76],market:[13,43,60,80]},keep:[[-38,-28,-15,20],[-32,-14,14,31],[-14,8,26,34],[8,28,16,32],[26,37,-14,18],[-32,-12,-38,-18],[-12,14,-40,-31],[14,33,-36,-18],[-40,-30,27,37]]},
 Highmere:{label:10.6,parts:{ground:[],barracks:[-20,16,33,45],armory:[20,37,1,19],stables:[-41,-19,44,66],magetower:[17,29,-33,-21],market:[-31,-18,-10,17]},keep:[]},
 Pinebarrow:{label:11,parts:{ground:[],armory:[20,47,24,44],barracks:[-48,-24,5,31],stables:[-29,8,42,55],magetower:[33,53,-8,2],market:[11,40,51,67]},keep:[]}
};
function hmPlace(i){let n=S?.p?.[i]?.name;return n&&hmExpandedDistrictPlans.plans[i]?HM_PLACES[n]||null:null}
function hmPlaceSheet(i,part){let id='castle-campaign-place-'+S.p[i].name.toLowerCase()+'-'+part,s=globalThis.hmStill?.sheets;return !s?.[id]&&!s?.[id+'_snow']?null:hmHallCold(i)&&s[id+'_snow']||!s[id]?id+'_snow':id}
// The land, the roads and the trees make room for what stands there: the plan's fixed plots are moved to the new ones.
for(let row of Object.values(hmExpandedDistrictPlans.plans)){let q=HM_PLACES[row.name];if(!q)continue;let c=row.campus,k=c.peak,[ox,oy]=c.origin,box=([l,r,t,b],up=0)=>({l:ox+l*k,r:ox+r*k,t:oy+(t*.6-up)*k,b:oy+b*.6*k}),none={l:-9e4,r:-9e4+1,t:-9e4,b:-9e4+1},hull=b=>[[b.l,b.b],[b.l,b.t],[b.r,b.t],[b.r,b.b]];
 for(let r of Object.values(row.roles)){let a=q.parts[r.role],g=box(a),v=box(a,r.role==='magetower'?16:9);r.anchor=[(g.l+g.r)/2,(g.t+g.b)/2];r.parts=[{ground:g,visual:v},{ground:none,visual:none}];r.ground=g;r.visual=v;r.hallHull=hull(g);r.roadHull=hull(none);r.special=null;r.rot=false}
 c.parts=[...q.keep,...(q.parts.market?[q.parts.market]:[])].map(b=>({role:'shared',ground:none,visual:box(b)}));c.place=true}
{const older=civicCampusHall;civicCampusHall=function(p,i,art,role,level,plan,c,geometryOnly){let q=hmPlace(i),a=q?.parts[role],id=a&&hmPlaceSheet(i,role),sheet=id?hmStill.sheets[id]:null,f=sheet?.pics.still;if(!f)return older(p,i,art,role,level,plan,c,geometryOnly);
 let pic=geometryOnly?null:stillPic(id,'still',art.tint);if(!geometryOnly&&!pic)return null;let k=art.k*settlementMapScale(i),at=hmHouseSite(i),u=k/sheet.ppm,v={l:at.x-f[4]*u,r:at.x+(f[2]-f[4])*u,t:at.y-f[5]*u,b:at.y+(f[3]-f[5])*u};
 return {role,level,at:{x:0,y:0},pic,u:1,k,origin:at,center:[0,0],b:{l:0,r:0,t:0,b:0},height:0,depth:a[3],motif:id,visual:v}}}
{const older=civicCampusDraw;civicCampusDraw=globalThis.civicCampusDraw=function(g,p,i,detail,art){let q=hmPlace(i),halls=q&&mapZoom>=3.2&&!startupOverview?CIVIC_ROLES.filter(r=>civicLevel(p,r)):[];if(!halls.length)return older(g,p,i,detail,art);
 let k=art.k,row=hmDistrictPlanData(i),put=part=>{let id=hmPlaceSheet(i,part),pic=id&&stillPic(id,'still',art.tint);if(pic)stillDraw(g,pic,0,2,k/pic.ppm)},list=halls.concat(p.b[2]>0?['market']:[]).sort((a,b)=>q.parts[a][3]-q.parts[b][3]),kept=p.b.slice();
 g.imageSmoothingQuality='high';put('ground');list.filter(r=>q.parts[r][3]<4).forEach(put);
 try{for(let n=3;n<7;n++)p.b[n]=0;older(g,p,i,detail,art)}finally{for(let n=3;n<7;n++)p.b[n]=kept[n]}
 if(q.parts.front)put('front');list.filter(r=>q.parts[r][3]>=4).forEach(put);return true}}
{const older=hmHallMarket;hmHallMarket=function(i,site,z){return hmPlace(i)&&mapZoom>=3.2?true:older(i,site,z)}}
{const older=civicLabelOffset;civicLabelOffset=function(i){let q=!startupOverview&&mapZoom>=4.5&&hmPlace(i);if(!q)return older(i);let b=civicCaptionRect(i,[0,0]);return [0,hmHouseSite(i).y+q.label*hmHouseScale(i)-b.t]}}

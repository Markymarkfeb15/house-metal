// CONCEPT, not loaded by the game yet: index.html has no line for this file, and its pictures are not in the repository. It waits for Mark's word.
// Castles whose buildings are made for their own ground and joined to the castle (HOUSE_HALLS.md, "Every castle its own place"; hall_sites.py).
// Every picture is drawn at the castle's own foot point: castle-campaign-place-<name>-<part>-<level>[_snow]. Numbers are castle units on the map,
// x to the right and y toward the viewer. at: the ground a building takes at its fullest: left, right, back, front.
// A building levels up on its own, and so does the castle. So the joins hold: move says how a building follows the castle's walls when they are
// nearer than at level 6 (sideways, forward, in the castle's own directions), and wide and deep are half the castle's size at levels 1 to 6.
// follow: how far a part comes in toward the castle with the level of the building it stands beside, 0 to 6.
// open: a building the road runs through, like a bridge.
// A shared piece (rail, melted iron) has a level of its own to follow: with is the building it grows with, from is the castle level it needs.
const HM_PLACES={
 Metalhold:{label:[0,14.2],wide:[6.3,9.5,11.6,14.1,15.4,16.4],deep:[4.8,7.6,9.2,10.7,11.7,12.4],back:['magetower','barracks'],front:['front','armory','stables','market'],
  at:{armory:[9,35,1,28],barracks:[-30,-12.5,-18,-1],stables:[-37,-19,-5,10],magetower:[-22,-9.5,-27,-14],market:[-20,6,5,22]},move:{armory:[-1,0],barracks:[1,0],stables:[1,.6],magetower:[1,-.6],market:[0,1]},shared:{front:{with:'armory',level:6,from:4}}},
 Coldwater:{label:[0,21],wide:[6.2,8,10,12.5,13.6,14.5],deep:[5,6.4,7.4,9.2,10,10.7],back:['ground','stables','armory'],front:['front','magetower','barracks','market'],
  at:{armory:[11,36,-2,20],barracks:[5,26,12,33],stables:[-30,-9,-28,-9],magetower:[-35,-9,6,37],market:[28,44,6,29]},move:{armory:[-1,0],barracks:[-.4,1],stables:[1,-.4],magetower:[1,1],market:[-1,0]},follow:{market:{with:'armory',by:[20,7.7,6.5,4.9,2.8,1.2,0]}},shared:{ground:{with:'armory',level:6,from:4},front:{with:'armory',level:6,from:4}}},
 Highmere:{label:[9,18.6],wide:[6.6,8,9.6,11.3,12.4,13.2],deep:[4,5,5.8,6.6,7.2,7.6],back:['magetower','armory'],front:['market','stables','barracks'],
  at:{armory:[11,29,-1,18],barracks:[-26,10,6,27],stables:[-35,-6,-24,6],magetower:[8,20,-15,-3],market:[-5,3,26,43]},move:{armory:[-1,0],barracks:[0,0],stables:[1,0],magetower:[-.6,-1],market:[0,0]},shared:{},open:['barracks']},
 Pinebarrow:{label:[0,16.6],wide:[5.8,7.6,9.4,11.2,12.2,13],deep:[5.2,6.8,8.4,10.3,11.3,12],back:['magetower','barracks'],front:['stables','market','armory'],
  at:{armory:[7,34,6,28],barracks:[-33,-9,-29,-6],stables:[-46,-11,-9,14],magetower:[32,42,-12,0],market:[-19,2,5,26]},move:{armory:[-1,.6],barracks:[1,-.3],stables:[1,1],magetower:[0,0],market:[0,1]},shared:{}}
};
function hmPlace(i){let n=S?.p?.[i]?.name;return n&&hmExpandedDistrictPlans.plans[i]?HM_PLACES[n]||null:null}
function hmPlaceSheet(i,part,level){let id='castle-campaign-place-'+S.p[i].name.toLowerCase()+'-'+part+'-'+level,s=globalThis.hmStill?.sheets;return !s?.[id]&&!s?.[id+'_snow']?null:hmHallCold(i)&&s[id+'_snow']||!s[id]?id+'_snow':id}
// How far a part stands from its level 6 place, on the map, in castle units: right and down.
function hmPlaceShift(i,part){let q=hmPlace(i),m=q.move[part],L=Math.max(1,Math.min(6,S.p[i].b[0]||1))-1;if(!m)return [0,0];let x=(q.wide[5]-q.wide[L])*m[0],z=-(q.deep[5]-q.deep[L])*m[1],f=q.follow?.[part];if(f)x-=f.by[civicLevel(S.p[i],f.with)]||0;let at=civicP(x,z);return [at.x,at.y]}
// The level a shared piece is drawn at, 0 when it isn't there yet.
function hmPlaceShared(i,part){let q=hmPlace(i),s=q.shared[part],p=S.p[i];return (p.b[0]||1)>=s.from&&civicLevel(p,s.with)>=s.level?s.level:0}
// The land, the roads and the trees make room for what stands there: the plan's fixed plots are moved to the new ones.
for(let row of Object.values(hmExpandedDistrictPlans.plans)){let q=HM_PLACES[row.name];if(!q)continue;let c=row.campus,k=c.peak,[ox,oy]=c.origin,box=([l,r,t,b],up=0)=>({l:ox+l*k,r:ox+r*k,t:oy+(t*.6-up)*k,b:oy+b*.6*k}),none={l:-9e4,r:-9e4+1,t:-9e4,b:-9e4+1},hull=b=>[[b.l,b.b],[b.l,b.t],[b.r,b.t],[b.r,b.b]];
 for(let r of Object.values(row.roles)){let a=q.at[r.role],g=box(a),v=box(a,r.role==='magetower'?16:9);let free=q.open?.includes(r.role);r.anchor=[(g.l+g.r)/2,(g.t+g.b)/2];r.parts=[{ground:free?none:g,visual:v},{ground:none,visual:none}];r.ground=g;r.visual=v;r.hallHull=hull(free?none:g);r.roadHull=hull(none);r.special=null;r.rot=false}
 c.parts=[{role:'shared',ground:none,visual:box(q.at.market)}];c.place=true}
{const older=civicCampusHall;civicCampusHall=function(p,i,art,role,level,plan,c,geometryOnly){let q=hmPlace(i),id=q&&hmPlaceSheet(i,role,level),sheet=id?hmStill.sheets[id]:null,f=sheet?.pics.still;if(!f)return older(p,i,art,role,level,plan,c,geometryOnly);
 let pic=geometryOnly?null:stillPic(id,'still',art.tint);if(!geometryOnly&&!pic)return null;let k=art.k*settlementMapScale(i),o=hmHouseSite(i),[dx,dy]=hmPlaceShift(i,role),x=o.x+dx*k,y=o.y+dy*k,u=k/sheet.ppm,v={l:x-f[4]*u,r:x+(f[2]-f[4])*u,t:y-f[5]*u,b:y+(f[3]-f[5])*u};
 return {role,level,at:{x:dx,y:dy},pic,u:1,k,origin:o,center:[0,0],b:{l:0,r:0,t:0,b:0},height:0,depth:q.back.includes(role)?-1:1,motif:id,visual:v}}}
{const older=civicCampusDraw;civicCampusDraw=globalThis.civicCampusDraw=function(g,p,i,detail,art){let q=hmPlace(i),near=q&&mapZoom>=3.2&&!startupOverview;if(!near||!CIVIC_ROLES.some(r=>civicLevel(p,r))&&!(p.b[2]>0))return older(g,p,i,detail,art);
 let k=art.k,kept=p.b.slice(),put=part=>{let shared=q.shared[part],level=shared?hmPlaceShared(i,part):part==='market'?Math.min(3,p.b[2]||0):civicLevel(p,part);if(!level)return;let id=hmPlaceSheet(i,part,level),pic=id&&stillPic(id,'still',art.tint);if(!pic)return;let [dx,dy]=shared?[0,0]:hmPlaceShift(i,part),s=shared?q.wide[p.b[0]-1]/q.wide[5]:1;stillDraw(g,pic,dx*k,dy*k+2,k*s/pic.ppm)};
 g.imageSmoothingQuality='high';q.back.forEach(put);
 try{for(let n=3;n<7;n++)p.b[n]=0;older(g,p,i,detail,art)}finally{for(let n=3;n<7;n++)p.b[n]=kept[n]}
 q.front.forEach(put);return true}}
{const older=hmHallMarket;hmHallMarket=function(i,site,z){return hmPlace(i)&&mapZoom>=3.2?true:older(i,site,z)}}
{const older=civicLabelOffset;civicLabelOffset=function(i){let q=!startupOverview&&mapZoom>=4.5&&hmPlace(i);if(!q)return older(i);let b=civicCaptionRect(i,[0,0]),k=hmHouseScale(i),r=q.wide[Math.max(1,Math.min(6,Math.max(S.p[i].b[0]||1,...CIVIC_ROLES.map(r=>q.front.includes(r)?civicLevel(S.p[i],r):0))))-1]/q.wide[5];return [q.label[0]*k,hmHouseSite(i).y+(q.label[1]-(1-r)*7)*k-b.t]}}
// Lords wait below the castle's name, not on it.
{const older=civicLordAvoidRect;civicLordAvoidRect=function(i){let r=older(i);if(!r||!hmPlace(i))return r;let b=civicCaptionRect(i,civicLabelOffset(i));return {...r,y1:Math.max(b.b,Math.min(r.y1,b.b))}}}

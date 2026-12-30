// House Metal: the regular castles, every one an original in the building style of its house (HOUSE_CASTLES.md). Mark picked the look on Dec 28.
// The pictures are made in Blender (tools/campaign-art/house_castles.py) and listed in house-castles-art.js. The style belongs to the place;
// roofs and banners carry the color of whoever holds it. Loaded after landscape.js. A castle that isn't in the list keeps the look it had.
{let q=globalThis.hmHouseCastles,s=globalThis.hmStill?.sheets;if(q&&s){let one=([w,h,ox,oy])=>[0,0,w,h,ox,oy],id=n=>'castle-campaign-seat-'+n.toLowerCase().replaceAll(' ','-');
 for(let [k,[w,h]] of Object.entries(q.far))s['castle-campaign-seats-far-'+k[0]+(k[1]?'-snow':'')]={v:1,ppm:4,w,h,pics:Object.fromEntries(Object.entries(q.seats).filter(([,c])=>c.at[k]).map(([n,c])=>[n,c.at[k][2]]))};
 for(let [n,c] of Object.entries(q.seats))for(let [k,[full,half]] of Object.entries(c.at)){let base=id(n)+'-'+k[0]+(k[1]?'-snow':'');s[base]={v:1,ppm:16,w:full[0],h:full[1],pics:{[k]:one(full)}};s[base+'-half']={v:1,ppm:8,w:half[0],h:half[1],pics:{[k]:one(half)}}}
 hmStill.v+='-'+q.v}}
// Is this castle in the list? The castles built into mountains have their own (landscape.js).
function hmHouseSeat(i){let p=S.p[i],q=globalThis.hmHouseCastles?.seats[p?.name];return q&&isCapital(i)&&!hmCragSeat(i)&&hmDistrictPlanData(i)?.campus?q:null}
// Which of its pictures: one for each castle level, from a homestead at 1 to the grand castle at 6.
function hmHouseLook(q,art){return String(Math.max(1,Math.min(6,art.level||1)))}
function hmHouseCold(i){return landscapeSeason()===3||climateAt(i)==='tundra'}
function hmHouseScale(i){return campaignCastleArt(S.p[i],i).k*settlementMapScale(i)*hmOverviewSize()}
// The castle's foot point on the map: its middle, on the ground.
function hmHouseSite(i){let {site,z}=campaignSeat(i);return {x:site.x,y:site.y+2*z}}
// Three sizes: every castle on one small sheet for the far map, a half picture for the middle, the full one up close. Until the right one
// has arrived the nearest that is there stands in, so a castle never changes into another.
function hmHousePic(i,art,mapLook=true){let n=S.p[i].name,q=hmHouseCastles.seats[n],look=hmHouseLook(q,art),k=look+(hmHouseCold(i)?'s':'');if(!q.at[k])k=look;let snow=k[1]?'-snow':'',id='castle-campaign-seat-'+n.toLowerCase().replaceAll(' ','-')+'-'+look+snow,far=['castle-campaign-seats-far-'+look+snow,n],half=[id+'-half',k],full=[id,k];
 let size=startupOverview||mapZoom<2.7?0:mapZoom<4.5?1:2,want=[far,half,full].slice(0,size+1).reverse();for(let [sheet,name] of want){let pic=stillPic(sheet,name,art.tint);if(pic)return {...pic,k,source:sheet}}
 return null}
function hmHouseFailed(i,art){let s=stillSheets.get('castle-campaign-seats-far-'+hmHouseLook(hmHouseCastles.seats[S.p[i].name],art)+(hmHouseCold(i)?'-snow':''));return !!s?.failed}
// The street starts at this castle's own gate.
const hmHouseCampusKept=new Map();
function hmHouseCampus(i,q){let c=hmDistrictPlanData(i).campus,kept=hmHouseCampusKept.get(i),g=q.gates[hmHouseLook(q,campaignCastleArt(S.p[i],i))];if(kept?.of===c&&kept.g===g)return kept.c;let own={...c,siteArt:{...c.siteArt,stageGatePoints:{1:g,2:g,3:g}}};hmHouseCampusKept.set(i,{of:c,g,c:own});return own}
// The shadow it throws on the grass, no brown yard. The open yards of levels 1 and 2 keep their green.
function hmHouseShade(g,q,k,look){let w=5;for(let n=0;n<16;n++)w=Math.max(w,Math.abs(q.side[look][n]));w*=k;g.save();if(look<3)g.globalAlpha*=.5;g.translate(w*.07,w*.04);g.scale(1,.62);let s=g.createRadialGradient(0,0,w*.45,0,0,w*1.12);s.addColorStop(0,'#16261fb0');s.addColorStop(.55,'#16261f70');s.addColorStop(1,'#16261f00');g.fillStyle=s;g.beginPath();g.arc(0,0,w*1.12,0,7);g.fill();g.restore()}
globalThis.civicCampusDraw=(draw=>(g,p,i,detail,art)=>{let q=hmHouseSeat(i);if(!q||hmHouseFailed(i,art))return draw(g,p,i,detail,art);
 let pic=hmHousePic(i,art),k=art.k;if(!pic)return true;let row=hmDistrictPlanData(i),c=hmHouseCampus(i,q),halls=[];
 if(mapZoom>=3.2&&!startupOverview)for(let role of CIVIC_ROLES){let level=civicLevel(p,role),e=level&&civicCampusHall(p,i,art,role,level,row.roles[role],c);if(e)halls.push(e)}
 g.imageSmoothingQuality='high';hmHouseShade(g,q,k,hmHouseLook(q,art));let near=[],proof=globalThis.hmCaptureCampusProof;
 if(halls.length){let pal=hmCivicData.palette[civicCampusMotif(c)?.house||c.nativeHouse||civicHouse(p)],net=civicCampusNetwork(p,i,art,c,halls),hall=e=>stillDraw(g,e.pic,e.at.x*k,e.at.y*k+2,k*e.u/e.pic.ppm);
  for(let {b} of halls)civicWalkPrism(g,k,[[b.l,b.t],[b.r,b.t],[b.r,b.b],[b.l,b.b]].map(v=>civicCampusRot(...v,c.turn)),0,.075,pal);
  civicCampusPaintStreet(g,k,c.turn,net.roads,net.mouths,pal);halls.sort((a,b)=>a.depth-b.depth);halls.filter(e=>e.depth<0).forEach(hall);near=halls.filter(e=>e.depth>=0);stillDraw(g,pic,0,2,k/pic.ppm);near.forEach(hall);
  if(proof)proof[i]={native:pic.source,source:pic.source,stage:art.stage,roles:halls.map(e=>e.role),links:net.roads.length,shared:net.roads.length>1,motifs:halls.map(e=>e.motif)};if(globalThis.hmCaptureCivicProof)globalThis.hmCaptureCivicProof[i]=halls.map(e=>({role:e.role,side:row.roles[e.role].side}))}
 else{stillDraw(g,pic,0,2,k/pic.ppm);if(proof)proof[i]={native:pic.source,source:pic.source,stage:art.stage,roles:[],links:0,shared:false,motifs:[]}}
 return true})(civicCampusDraw);
// Where it stands on the map, to its highest tower: for lords, for people walking behind it, and for taps.
function hmHouseBox(i){let q=hmHouseSeat(i);if(!q)return null;let art=campaignCastleArt(S.p[i],i),k=hmHouseScale(i),at=hmHouseSite(i),[w,h,ox,oy]=q.at[hmHouseLook(q,art)][0];return {q,art,k,at,x0:at.x-ox/16*k,x1:at.x+(w-ox)/16*k,y0:at.y-oy/16*k,y1:at.y+(h-oy)/16*k}}
function hmHousePlace(i){let b=hmHouseBox(i);return b&&{x0:b.x0,x1:b.x1,y0:b.y0+(b.y1-b.y0)*.22,y1:b.y1}}
function hmHouseGap(i){let b=inView(i)&&hmHouseBox(i);return b&&{x:b.at.x,y:(b.y0+b.y1)/2,rx:(b.x1-b.x0)*.5,ry:(b.y1-b.y0)*.55}}
// A tap on its walls or towers means this castle.
function hmHouseTap(x,y){if(mapZoom<1.7)return -1;let best=-1,low=-Infinity;for(let i=0;i<S.p.length;i++){if(!globalThis.hmHouseCastles?.seats[S.p[i].name])continue;let c=drySettlementSite(i);if(Math.abs(c.x-x)>70||y>c.y+40||y<c.y-140)continue;let b=hmHouseBox(i);if(!b||x<b.x0||x>b.x1||y<b.y0||y>b.y1)continue;let n=Math.min(7,Math.floor((b.y1-y)/(b.y1-b.y0)*8)),s=b.q.side[hmHouseLook(b.q,b.art)],u=(x-b.at.x)/b.k;if(u>=s[2*n]&&u<=s[2*n+1]&&b.y1>low){best=i;low=b.y1}}return best}
globalThis.hmCragTap=(tap=>(x,y)=>{let i=tap(x,y);return i>=0?i:hmHouseTap(x,y)})(hmCragTap);
// The house's flag flies from a tower on its left.
function hmHouseFlagSite(i,site,z){let q=hmHouseSeat(i),f=q?.flag[hmHouseLook(q,campaignCastleArt(S.p[i],i))];if(!f)return site;let k=hmHouseScale(i),size=Math.min(.83,1.15/mapZoom)*hmOverviewSize();return {x:site.x+f[0]*k+25*z,y:site.y+2*z-f[1]*k+20*z-7*size}}
// Its name stands below its walls, clear of the halls.
globalThis.civicLabelOffset=(offset=>i=>{let at=offset(i),b=mapZoom>=4.5&&!startupOverview&&hmHouseBox(i);if(!b)return at;let s=b.q.side[hmHouseLook(b.q,b.art)],step=(b.y1-b.y0)/8,foot=(l,r)=>{for(let n=0;n<8;n++)if(l<b.at.x+s[2*n+1]*b.k&&r>b.at.x+s[2*n]*b.k)return b.y1-step*n;return -Infinity},pad=.3,
 box=civicCaptionRect(i,at),over=foot(box.l,box.r)+pad-box.t;if(over<=0||box.t<b.y0)return at;let halls=civicCaptionHalls(i),poly=geom.polys[i],wide=box.r-box.l;
 for(let dx of [0,-.25,.25,-.5,.5,-.75,.75,-1,1]){let x=dx*wide,dy=Math.max(0,foot(box.l+x,box.r+x)+pad-box.t),q={l:box.l+x,r:box.r+x,t:box.t+dy,b:box.b+dy};if(dy<12&&!halls.some(h=>civicOverlap(q,h,.2))&&pointInPoly((q.l+q.r)/2,q.b,poly))return [at[0]+x,at[1]+dy]}
 return [at[0],at[1]+over]})(civicLabelOffset);

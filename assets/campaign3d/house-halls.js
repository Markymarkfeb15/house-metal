// The barracks, armory, stables, mage tower and market stalls round a castle, drawn in the style of the house that built the castle
// (HOUSE_HALLS.md, tools/campaign-art/house_halls.py). A house without pictures of its own keeps the older buildings.
// One small file for each building, level and season, castle-campaign-hall-<house>-<building>-<level>[_snow], so only the one on show is opened.
// Sizes are in castle units: how far the ground reaches to each side of the middle, and to front and back.
const HM_HALLS={ground:{barracks:[5.77,6.17],armory:[6.37,4.97],stables:[6.17,4.87],magetower:[3.87,3.12]},market:1.02};
function hmHallHouse(i){let c=hmDistrictPlanData(i)?.campus?.siteArt;return c?.house&&c.house!=='free'?c.house:null}
function hmHallCold(i){return typeof hmLandCold==='function'?hmLandCold(i):landscapeSeason()===3||typeof climateAt==='function'&&climateAt(i)==='tundra'}
function hmHallSheet(i,what){let h=hmHallHouse(i),id=h&&'castle-campaign-hall-'+h+'-'+what,S2=globalThis.hmStill?.sheets;if(!id||!S2?.[id])return null;return hmHallCold(i)&&S2[id+'_snow']?id+'_snow':id}
// Seen from further out everything on the map stands closer together, so the buildings give the castle some room.
function hmHallSize(){return mapZoom>=9?1:mapZoom<=5?.86:.86+(mapZoom-5)*.035}
function hmHouseHall(p,i,art,role,level,plan,c,geometryOnly){
 let id=!plan.special&&!plan.rot&&hmHallSheet(i,role+'-'+level),sheet=id?hmStill.sheets[id]:null,f=sheet?.pics.still;if(!f)return null;
 let pic=geometryOnly?null:stillPic(id,'still',art.tint);if(!geometryOnly&&!pic)return null;
 let z=settlementMapScale(i),k=art.k*z,u=hmHallSize(),site=drySettlementSite(i),origin={x:site.x,y:site.y-8*mapIconScale()+2*z},a=civicUnproject((plan.anchor[0]-origin.x)/k,(plan.anchor[1]-origin.y)/k),[wx,wz]=HM_HALLS.ground[role].map(v=>v*u),at=civicP(a.x,a.z),uv=[[a.x-wx,a.z-wz],[a.x+wx,a.z-wz],[a.x+wx,a.z+wz],[a.x-wx,a.z+wz]].map(q=>civicCampusUV(...q,c.turn)),b={l:Math.min(...uv.map(q=>q[0])),r:Math.max(...uv.map(q=>q[0])),t:Math.min(...uv.map(q=>q[1])),b:Math.max(...uv.map(q=>q[1]))},unit=k*u/sheet.ppm,px=origin.x+at.x*k,py=origin.y+at.y*k;
 return {role,level,at,pic,u,k,origin,center:civicCampusUV(a.x,a.z,c.turn),b,height:f[5]/sheet.ppm/.8*u,depth:at.y,motif:id,visual:{l:px-f[4]*unit,r:px+(f[2]-f[4])*unit,t:py-f[5]*unit,b:py+(f[3]-f[5])*unit}};
}
{const older=civicCampusHall;civicCampusHall=function(...a){let own=hmHouseHall(...a);if(!a[7])HM_HALLS.on=!!own;return own||older(...a)}}
// The stalls of a castle's market. False when this house has none of its own, or when they are still on their way.
function hmHallMarket(i,site,z){let id=isCapital(i)&&hmHallSheet(i,'market');if(!id)return false;let owner=S.p[i].owner,tint=owner===NEUTRAL?'#9a7a52':colors[owner],k=campaignCastleArt(S.p[i],i).k*z*HM_HALLS.market*hmHallSize(),list=marketPlaces(i,site,z),pics=list.map(q=>stillPic(id,q.kind+'-'+q.flip,tint));if(pics.some(p=>!p))return false;
 list.forEach((q,n)=>{stillDraw(ctx,pics[n],q.x,q.y-2*k,k/pics[n].ppm);if(mapLife.on)mapLife.stalls.push({...q,z,i})});return true}
// The street between buildings of this kind: worn cobbles in many greys between low curbs, instead of flat slabs.
function hmHallStreet(g,k,turn,roads,mouths){if(!roads.length)return;let inside=(u,v)=>roads.some(b=>u>b.l&&u<b.r&&v>b.t&&v<b.b),rot=(u,v,h)=>[...civicCampusRot(u,v,turn),h],quad=(l,r,t,b,h)=>[rot(l,t,h),rot(r,t,h),rot(r,b,h),rot(l,b,h)],tone=['#7b7c83','#878890','#92939a','#80807f','#9b9a98','#73757e'],open=(axis,v,m)=>mouths.some(q=>q.axis===axis&&Math.abs(q.v-v)<.05&&m>=q.l-.04&&m<=q.r+.04),rand=(a,b)=>{let v=Math.sin(a*127.1+b*311.7)*43758.5453;return v-Math.floor(v)};
 for(let b of roads)civicPoly(g,k,quad(b.l,b.r,b.t,b.b,.05),'#4c4e55');
 let L=Math.min(...roads.map(b=>b.l)),R=Math.max(...roads.map(b=>b.r)),T=Math.min(...roads.map(b=>b.t)),B=Math.max(...roads.map(b=>b.b)),su=.62,sv=.46;
 for(let n=0,v=T;v<B;v+=sv,n++)for(let m=-1,u=L-(n%2)*su/2;u<R;u+=su,m++){if(!inside(u+su/2,v+sv/2))continue;let a=rand(n,m),e=.05+a*.05;civicPoly(g,k,quad(u+e,u+su-.05,v+.05,v+sv-e,.08),tone[Math.floor(a*6)])}
 let X=[...new Set(roads.flatMap(b=>[b.l,b.r]))].sort((a,b)=>a-b),Y=[...new Set(roads.flatMap(b=>[b.t,b.b]))].sort((a,b)=>a-b),pal={stone:'#8d8e95',dark:'#5d5f67',light:'#b9b9bb'},curb=[];
 for(let i=0;i<X.length-1;i++)for(let j=0;j<Y.length-1;j++){let l=X[i],r=X[i+1],t=Y[j],b=Y[j+1],x=(l+r)/2,y=(t+b)/2;if(!inside(x,y))continue;for(let [axis,v,a,z,out] of [['u',l,t,b,-1],['u',r,t,b,1],['v',t,l,r,-1],['v',b,l,r,1]]){let mid=(a+z)/2;if((axis==='u'?inside(v+out*.02,mid):inside(mid,v+out*.02))||open(axis,v,mid))continue;let w=.17,n=Math.max(1,Math.round((z-a)/1.1));for(let q=0;q<n;q++){let s=a+(z-a)*q/n+.03,e=a+(z-a)*(q+1)/n-.03;curb.push(axis==='u'?quad(v-w,v+w,s,e,0):quad(s,e,v-w,v+w,0))}}}
 for(let q of curb.map(q=>({q,d:q.reduce((s,p)=>s+civicP(...p).y,0)})).sort((a,b)=>a.d-b.d))civicWalkPrism(g,k,q.q,0,.34,pal)}
{const older=civicCampusPaintStreet;civicCampusPaintStreet=function(g,k,turn,roads,mouths,pal){return HM_HALLS.on?hmHallStreet(g,k,turn,roads,mouths):older(g,k,turn,roads,mouths,pal)}}
// The castle's name goes below every building it would cover, not only the nearest.
{const older=civicLabelOffset;civicLabelOffset=function(i){let at=older(i);if(!hmHallHouse(i))return at;let halls=civicCaptionHalls(i);for(let n=0;n<4;n++){let box=civicCaptionRect(i,at),hit=halls.filter(b=>civicOverlap(box,b,.1));if(!hit.length)return at;at=[at[0],at[1]+Math.max(...hit.map(b=>b.b))-box.t+.25]}return at}}

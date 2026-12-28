// House Metal: the campaign's mountains as one landscape. Loaded after world-geometry.js, on the page and in the map's painter.
//
// Every range is one field of heights over the whole map (HM_LAND.step map units apart). It starts from how far a point is from
// the nearest road, river, town or edge of the range, so valleys always run where people walk and peaks stand between them. Running
// water then cuts it (a few rounds of stream erosion), which gives crests, spurs and side valleys. Looks only: provinces, borders,
// movement and terrain rules never read it.
const HM_LAND={step:1.5,tile:96,style:(()=>{try{return new URLSearchParams(typeof paperBase!=='undefined'&&paperBase?new URL(paperBase).search:location.search).get('land')||'a'}catch(e){return 'a'}})(),light:[-.56,-.52,.645],cut:.42,rise:3.4};
// The great mountain northwest of Metalhold (Mark's own map sketch has one): paths and the river climb its shoulders instead of cutting it into hills.
const HM_GREAT={x:1006,y:1700,rx:225,ry:160,path:70,road:32,river:18,crown:135,rise:1.1,farm:32,town:14,ruin:68,on:(()=>{try{return new URLSearchParams(typeof paperBase!=='undefined'&&paperBase?new URL(paperBase).search:location.search).get('peak')!=='small'}catch(e){return true}})()};
function hmGreat(x,y){if(!HM_GREAT.on)return 0;let d=Math.hypot((x-HM_GREAT.x)/HM_GREAT.rx,(y-HM_GREAT.y)/HM_GREAT.ry);return d>=1?0:1-d}
const hmLandNew=HM_LAND.style!=='old';
let hmLandFieldCache=null;
const hmLandNoise=(x,y)=>reliefNoiseAt(x*8,y*8); // one bump for each unit given
function hmLandKeyOf(){return S.p.map(p=>p.terrain[0]).join('')+':'+S.startLayoutVersion}
// Sizes of castles and scenery follow the zoom; the ground and its trees are laid out once, at one fixed zoom.
function hmSteady(f){let z=mapZoom,o=startupOverview;mapZoom=6;startupOverview=false;try{return f()}finally{mapZoom=z;startupOverview=o}}
function hmLandField(){return hmLandFieldCache?.key===hmLandKeyOf()?hmLandFieldCache:hmSteady(hmLandFieldMake)}
function hmLandFieldMake(){
 let key=hmLandKeyOf();if(hmLandFieldCache?.key===key)return hmLandFieldCache;
 let t0=performance.now(),s=HM_LAND.step,W=Math.ceil(MAPW/s)+1,H=Math.ceil(MAPH/s)+1,n=W*H,mask=new Uint8Array(n);
 // Where rock may stand: the mountain provinces, House Metal's massif and the western ridge.
 for(let i=0;i<S.p.length;i++){if(S.p[i].terrain!=='mountain')continue;hmLandFill(geom.polys[i],s,W,H,k=>{mask[k]=1})}
 let wild=(b,f,least)=>{for(let y=Math.floor(b.y0/s);y<=b.y1/s;y++)for(let x=Math.floor(b.x0/s);x<=b.x1/s;x++)if(!mask[y*W+x]&&f(x*s,y*s)>least)mask[y*W+x]=2};
 wild(MASSIF_BOUNDS,hmMassifShape,5);if(HM_GREAT.on)wild({x0:HM_GREAT.x-HM_GREAT.rx,x1:HM_GREAT.x+HM_GREAT.rx,y0:HM_GREAT.y-HM_GREAT.ry,y1:HM_GREAT.y+HM_GREAT.ry},hmGreat,.3);wild(ASHBORNE_RIDGE_BOUNDS,ashborneRidgeHeight,2);
 let land=new Uint8Array(n);for(let i=0;i<geom.polys.length;i++)hmLandFill(geom.polys[i],s,W,H,k=>{land[k]=i+1});for(let k=0;k<n;k++)if(!land[k])mask[k]=0;
 // Low ground: the distance (in map units) to the nearest road, river, town or foot of the range.
 let far=new Float32Array(n).fill(1e9),low=(x,y,r,rise=0)=>{let X0=Math.max(0,Math.floor((x-r)/s)),X1=Math.min(W-1,Math.ceil((x+r)/s)),Y0=Math.max(0,Math.floor((y-r)/s)),Y1=Math.min(H-1,Math.ceil((y+r)/s));for(let Y=Y0;Y<=Y1;Y++)for(let X=X0;X<=X1;X++){let d=Math.max(0,Math.hypot(X*s-x,Y*s-y)-r);if(d<=s)far[Y*W+X]=Math.min(far[Y*W+X],(d*d+rise*rise)/s/s)}},
  line=(pts,r,rise=0,climb=0)=>{for(let k=1;k<pts.length;k++){let a=pts[k-1],b=pts[k],l=Math.hypot(b.x-a.x,b.y-a.y),m=Math.max(1,Math.ceil(l/s*1.4));for(let j=0;j<=m;j++){let x=a.x+(b.x-a.x)*j/m,y=a.y+(b.y-a.y)*j/m,g=climb&&hmGreat(x,y);low(x,y,(typeof r==='function'?r(k):r)*(1-g),Math.max(rise,climb*g))}}};
 let roads=mergedRoadGeometry();for(let q of roads.segments)line(q.pts,q.major?2:1.2,0,HM_GREAT.road);for(let q of roads.trackLines)line(q.pts,.8,0,HM_GREAT.path);
 for(let r of terrainLandscape().rivers)line(riverShape(r),k=>riverShape(r)[k].w*.35+.6,0,HM_GREAT.river);
 for(let i=0;i<S.p.length;i++){let c=drySettlementSite(i);
  let crag=hmCragSeat(i);if(crag&&hmGreat(c.x,c.y))line([{x:c.x,y:c.y+8},{x:c.x-22,y:c.y+45},{x:c.x-50,y:c.y+85}],k=>5+k*2);if(crag)for(let q of hmCragHalls(i))for(let x of [-4,0,4])for(let y of [-4,0])low(q.x+x,q.y+y,3);low(c.x,crag?c.y+7:c.y-2,crag?5:isCapital(i)?13:7,crag?0:HM_GREAT.town*hmGreat(c.x,c.y));if(!crag)for(let q of hmDistrictPlanData(i)?.terraceGround||[])for(let x=q.l;x<=q.r;x+=3)for(let y=q.t;y<=q.b;y+=3)low(x,y,3);
  for(let q of hmFarmFields(i).concat(hmFarmsOf(i))){let g=hmGreat(q.x,q.y);low(q.x,q.y+1,7.5-2.5*Math.min(1,g*3),HM_GREAT.farm*g)}
  for(let t of provinceLocalTrails(i))line(t,.6,4.5,HM_GREAT.path);if(specialtyOf(i)){let q=specialtySite(i),g=hmGreat(q.x,q.y);low(q.x,q.y,5*(1-g),HM_GREAT.ruin*g)}}
 let room=far.slice();for(let k=0;k<n;k++){if(!land[k])room[k]=0;if(!mask[k])far[k]=0}
 hmLandDistance(room,W,H);for(let k=0;k<n;k++)room[k]=Math.sqrt(room[k])*s;
 hmLandDistance(far,W,H);
 // Valley floors are wide in some places and narrow in others.
 for(let k=0;k<n;k++){if(!far[k])continue;let x=k%W*s,y=(k/W|0)*s,wide=massifSmooth(hmLandNoise(x/34+3,y/34)*1.9-.72)*(1-Math.min(1,hmGreat(x,y)*3));far[k]=Math.max(0,Math.sqrt(far[k])*s-.8-wide*5.5-hmLandNoise(x/7,y/7)*2.2)}
 // The cells that carry rock, and how fast each is raised.
 let at=new Int32Array(n).fill(-1),cells=[];for(let k=0;k<n;k++)if(far[k]>.01){at[k]=cells.length;cells.push(k)}
 let m=cells.length,z=new Float32Array(m),up=new Float32Array(m),recv=new Int32Array(m),run=new Float32Array(m),area=new Float32Array(m),order=new Int32Array(m),first=new Int32Array(m+1),next=new Int32Array(m),near=[[-1,-1],[0,-1],[1,-1],[-1,0],[1,0],[-1,1],[0,1],[1,1]].map(([x,y])=>[y*W+x,Math.hypot(x,y)*s]);
 for(let j=0;j<m;j++){let k=cells[j],x=k%W*s,y=(k/W|0)*s,big=hmLandNoise(x/46,y/46),mid=hmLandNoise(x/17+9,y/17+4);up[j]=(.55+big*.75+mid*.25)*(1+HM_GREAT.rise*hmGreat(x,y));z[j]=far[k]*(.32+.30*mid+.22*hmLandNoise(x/6,y/6)+.12*hmLandNoise(x/3+5,y/3))}
 for(let round=0;round<14;round++){
  // The great mountain is heaped up before the last rounds, so water cuts its slopes into spurs and gullies too.
  if(round===10&&HM_GREAT.on)for(let j=0;j<m;j++){let x=cells[j]%W*s,y=(cells[j]/W|0)*s,g=hmGreat(x,y);if(g)z[j]+=HM_GREAT.crown*Math.pow(g,1.8)*massifSmooth(far[cells[j]]/16)*(.85+.3*hmLandNoise(x/9+8,y/9))}
  first.fill(-1);
  for(let j=0;j<m;j++){let k=cells[j],h=z[j],best=0,to=-1,len=1;for(let q=0;q<8;q++){let v=k+near[q][0];if(v<0||v>=n)continue;let a=at[v],fall=(h-(a<0?0:z[a]))/near[q][1];if(fall>best){best=fall;to=a<0?-2:a;len=near[q][1]}}recv[j]=to;run[j]=len;area[j]=1}
  for(let j=0;j<m;j++)if(recv[j]>=0){next[j]=first[recv[j]];first[recv[j]]=j}
  let c=0;for(let j=0;j<m;j++)if(recv[j]<0){let from=c;order[c++]=j;for(;from<c;from++)for(let d=first[order[from]];d>=0;d=next[d])order[c++]=d}
  for(let o=c-1;o>=0;o--){let j=order[o];if(recv[j]>=0)area[recv[j]]+=area[j]}
  for(let o=0;o<c;o++){let j=order[o],r=recv[j];if(r===-1){z[j]+=.4;continue}let f=HM_LAND.cut*Math.sqrt(area[j]*s*s)/run[j];z[j]=(z[j]+HM_LAND.rise*up[j]+f*(r<0?0:z[r]))/(1+f)}
 }
 // No crest rises more than its own distance from the valley: nothing leans over a road behind it.
 let fire=ashborneVolcanoSite();let out=new Float32Array(n),top=0,crags=S.p.map((p,i)=>i).filter(hmCragSeat).map(drySettlementSite);for(let j=0;j<m;j++){let d=far[cells[j]],cap=d*1.3+.6,h=z[j];for(let c of crags){let x=cells[j]%W*s-c.x,y=(cells[j]/W|0)*s-c.y+13,r=Math.hypot(x/34,y/16);if(r<1)h=Math.max(h,26*Math.pow(1-r,1.2)*(.7+.6*hmLandNoise(x/7+50,y/7+50)))}{let g=hmGreat(cells[j]%W*s,(cells[j]/W|0)*s);if(g)cap*=1+.7*g}h*=(.10+.90*massifSmooth(d/11));h=h<cap*.55?h:cap*(1-.45*Math.exp(-(h/cap-.55)/.45));out[cells[j]]=h;if(h>top)top=h}
 // The volcano stands on its own: a steep cone with a crater, its flanks cut by the same kind of gullies.
 {let R=40*WORLD_EXPANSION,vx=fire.x,vy=fire.y;for(let y=Math.floor((vy-R)/s);y<=(vy+R)/s;y++)for(let x=Math.floor((vx-R)/s);x<=(vx+R)/s;x++){let k=y*W+x;if(!land[k]||land[k]<203||land[k]>227)continue;let q=ashborneVolcanoSample(x*s,y*s,fire);if(q.z<=0)continue;let g=1+.34*(reliefNoiseAt(q.a*9+Math.sin(q.r*7)*.6+200,q.r*5+40)-.5)*massifSmooth((q.r-.24)/.2)+.10*(hmLandNoise(x*s/6,y*s/6)-.5),h=q.z*.80*g;if(h>out[k])out[k]=h;if(h>top)top=h}}
 return hmLandFieldCache={key,s,W,H,z:out,far,room,land,mask,fire,hot:(42*WORLD_EXPANSION)**2,top,ms:Math.round(performance.now()-t0),cells:m}
}
// Metal's massif without the square shelves that used to be cut for its castles.
function hmMassifShape(x,y){let keep=globalThis.hmDistrictTerraceSlope;globalThis.hmDistrictTerraceSlope=()=>1;try{return massifHeight(x,y)}finally{globalThis.hmDistrictTerraceSlope=keep}}
function hmLandFill(poly,s,W,H,paint){let y0=1e9,y1=-1e9;for(let p of poly){y0=Math.min(y0,p.y);y1=Math.max(y1,p.y)}for(let y=Math.max(0,Math.ceil(y0/s));y<=Math.min(H-1,y1/s);y++){let Y=y*s,xs=[];for(let k=0,j=poly.length-1;k<poly.length;j=k++){let a=poly[k],b=poly[j];if(a.y>Y!==b.y>Y)xs.push(a.x+(b.x-a.x)*(Y-a.y)/(b.y-a.y))}xs.sort((a,b)=>a-b);for(let k=0;k+1<xs.length;k+=2)for(let x=Math.max(0,Math.ceil(xs[k]/s));x<=Math.min(W-1,xs[k+1]/s);x++)paint(y*W+x)}}
// Exact squared distances, in cells.
function hmLandDistance(f,W,H){let m=Math.max(W,H),v=new Int32Array(m),e=new Float64Array(m+1),line=new Float64Array(m),one=(get,put,n)=>{let k=-1;for(let q=0;q<n;q++){line[q]=get(q);if(line[q]>=1e8)continue;let s=-1e20;while(k>=0){let p=v[k];s=(line[q]+q*q-line[p]-p*p)/(2*q-2*p);if(s<=e[k])k--;else break}if(k<0)s=-1e20;v[++k]=q;e[k]=s;e[k+1]=1e20}if(k<0)return;for(let q=0,j=0;q<n;q++){while(e[j+1]<q)j++;let p=v[j];put(q,(q-p)*(q-p)+line[p])}};
 for(let x=0;x<W;x++)one(y=>f[y*W+x],(y,d)=>{f[y*W+x]=d},H);for(let y=0;y<H;y++){let o=y*W;one(x=>f[o+x],(x,d)=>{f[o+x]=d},W)}}
// Height at one point, for trees and castles that stand on the slopes.
function hmLandHeight(x,y){let f=hmLandField(),u=x/f.s,v=y/f.s,i=u|0,j=v|0;if(i<0||j<0||i>=f.W-1||j>=f.H-1)return 0;u-=i;v-=j;let k=j*f.W+i,z=f.z;return (z[k]*(1-u)+z[k+1]*u)*(1-v)+(z[k+f.W]*(1-u)+z[k+f.W+1]*u)*v}
const HM_LIFT=.62;

// One square of mountains, painted point by point: light from the upper left, shadows across the valleys, height lifting each point up the map.
const hmLandTiles=new Map();let hmLandBytes=0;
function hmLandTile(tx,ty,ppu,season){
 let key=[tx,ty,ppu,season,HM_LAND.style,hmLandKeyOf().length,S.startLayoutVersion].join(':'),kept=hmLandTiles.get(key);if(kept){hmLandTiles.delete(key);hmLandTiles.set(key,kept);return kept.cv?kept:null}
 let F=hmLandField(),T=HM_LAND.tile,s=F.s,x0=tx*T,y0=ty*T,most=0,near=0;
 for(let y=Math.max(0,Math.floor((y0-14)/s));y<=Math.min(F.H-1,(y0+T+46)/s);y+=1)for(let x=Math.max(0,Math.floor((x0-14)/s));x<=Math.min(F.W-1,(x0+T+4)/s);x+=1){let h=F.z[y*F.W+x];if(h>most)most=h}
 if(most<.4){hmLandTiles.set(key,{});return null}
 let left=14,above=14,below=Math.ceil(most*HM_LIFT*1.15)+3,right=2,N=Math.round(T*ppu),L=Math.round(left*ppu),A=Math.round(above*ppu),W=N+L+Math.round(right*ppu),H=N+A+Math.round(below*ppu),z=hmLandSample(F,x0-L/ppu,y0-A/ppu,W,H,ppu),rib=new Float32Array(W*H);
 // Gullies and broken rock, finer than the field: they run down the slope, so they cut the crests into spurs.
 let gx0=x0-L/ppu,gy0=y0-A/ppu,fine=ppu>=2?1:.55;
 {let base=z.slice(),d=Math.max(1,Math.round(1.1*ppu));for(let y=0;y<H;y++)for(let x=0;x<W;x++){let i=y*W+x,h=base[i];if(h<.25)continue;let X=gx0+x/ppu,Y=gy0+y/ppu,a=base[y*W+Math.max(0,x-d)],b=base[y*W+Math.min(W-1,x+d)],c=base[Math.max(0,y-d)*W+x],e=base[Math.min(H-1,y+d)*W+x],sx=(b-a)/(2*d)*ppu,sy=(e-c)/(2*d)*ppu,l=Math.hypot(sx,sy)+.08,ux=-sy/l,uy=sx/l,across=X*ux+Y*uy;
  // Noise stretched along the fall line.
  let g1=reliefNoiseAt((X+ux*0)*1.7+hmLandNoise(X/9,Y/9)*3,Y*1.7)-.5,g2=reliefNoiseAt(X*4.1+31,Y*4.1+7)-.5,g3=reliefNoiseAt(X*9+3,Y*9+60)-.5,r=(g1*.9+g2*.55+g3*.28)*fine;rib[i]=r;z[i]=Math.max(0,h+r*Math.min(1.7+1.1*hmGreat(X,Y),h*.16)*Math.min(1,l*1.3))}}
 let [lx,ly,lz]=HM_LAND.light,cv=document.createElement('canvas');cv.width=cv.height=N;let g=cv.getContext('2d'),im=g.createImageData(N,N),d=im.data,tone=hmLandTones(),rgb=[0,0,0],taps=[1,2,3.4,5.2,7.6,10.4,13.4].map(v=>[Math.max(1,Math.round(v*ppu*.755)),Math.max(1,Math.round(v*ppu*.655)),v*.77]),lift=HM_LIFT*ppu,any=0;
 for(let x=L;x<L+N;x++){let last=1e9;
  // From the front (south) to the back: whatever a nearer slope already covers stays hidden.
  for(let y=H-2;y>=1;y--){let i=y*W+x,h=z[i],top=Math.round(y-h*lift)-A;if(y-A<0&&top<0)break;if(top>=last&&h>0.02){continue}
   let bottom=Math.min(last,N);if(h<=.02&&!0)bottom=Math.min(last,top+1);if(top>=N){last=Math.min(last,top);continue}
   let shade=0;for(let q=0;q<taps.length;q++){let t=taps[q],px=x-t[0],py=y-t[1];if(px<0||py<0)break;let over=z[py*W+px]-h-t[2];if(over>0){let v=over/5;if(v>shade)shade=v}}if(shade>1)shade=1;
   let alpha=massifSmooth((h-.2-rib[i]*.8)/4.2),r,gg,b,a;
   // On the grass the mountain's shadow lies alone; up the first slope it passes into the rock.
   let dim=shade*.30*(1-alpha);if(alpha<.01){if(shade<.03){last=Math.min(last,top);continue}r=34;gg=50;b=62;a=shade*.30}
   else{let sx=(z[i+1]-z[i-1])*ppu*.5,sy=(z[i+W]-z[i-W])*ppu*.5,l=Math.sqrt(sx*sx+sy*sy+1),light=(-sx*lx-sy*ly+lz)/l;
    // Hollows lie darker than crests.
    let w=Math.max(1,Math.round(2.4*ppu)),hollow=(z[i-Math.min(w,x)]+z[i+Math.min(w,W-1-x)]+z[Math.max(0,y-w)*W+x]+z[Math.min(H-1,y+w)*W+x])/4-h;
    hmLandColor(rgb,tone,gx0+x/ppu,gy0+y/ppu,h,Math.sqrt(sx*sx+sy*sy),light,shade,hollow,rib[i],season);let vx=gx0+x/ppu-F.fire.x,vy=gy0+y/ppu-F.fire.y;if(vx*vx+vy*vy<F.hot)hmLavaColor(rgb,gx0+x/ppu,gy0+y/ppu,light,shade,F.fire);a=alpha+dim;r=(rgb[0]*alpha+34*dim)/a;gg=(rgb[1]*alpha+50*dim)/a;b=(rgb[2]*alpha+62*dim)/a}
   for(let yy=Math.max(0,top);yy<bottom&&yy<N;yy++){let o=(yy*N+x-L)*4;d[o]=r;d[o+1]=gg;d[o+2]=b;d[o+3]=a*255}any+=bottom-Math.max(0,top);if(top<last)last=top}}
 let tile=any?{cv,x:x0,y:y0,w:T,h:T,full:any>N*N*.15}:{};if(any){g.putImageData(im,0,0);hmLandBytes+=N*N*4}hmLandTiles.set(key,tile);
 for(let [k,v] of hmLandTiles){if(hmLandBytes<=80e6||k===key)break;if(v.cv){hmLandBytes-=v.cv.width*v.cv.height*4;v.cv.width=v.cv.height=1}hmLandTiles.delete(k)}
 return any?tile:null}
// The field read smoothly (Catmull-Rom) on a finer grid.
function hmLandSample(F,x0,y0,W,H,ppu){let s=F.s,cub=(t,o)=>{let a=t*t,b=a*t;o[0]=.5*(-b+2*a-t);o[1]=.5*(3*b-5*a+2);o[2]=.5*(-3*b+4*a+t);o[3]=.5*(b-a)},o=[0,0,0,0],out=new Float32Array(W*H),j0=Math.floor(y0/s)-1,j1=Math.floor((y0+H/ppu)/s)+3,R=j1-j0+1,mid=new Float32Array(W*R),cl=(v,m)=>v<0?0:v>m?m:v;
 for(let x=0;x<W;x++){let f=(x0+x/ppu)/s,i=Math.floor(f);cub(f-i,o);let a=cl(i-1,F.W-1),b=cl(i,F.W-1),c=cl(i+1,F.W-1),d=cl(i+2,F.W-1);for(let r=0;r<R;r++){let k=cl(j0+r,F.H-1)*F.W;mid[r*W+x]=F.z[k+a]*o[0]+F.z[k+b]*o[1]+F.z[k+c]*o[2]+F.z[k+d]*o[3]}}
 for(let y=0;y<H;y++){let f=(y0+y/ppu)/s,j=Math.floor(f);cub(f-j,o);let a=(j-1-j0)*W,b=a+W,c=b+W,d=c+W,q=y*W;for(let x=0;x<W;x++){let v=mid[a+x]*o[0]+mid[b+x]*o[1]+mid[c+x]*o[2]+mid[d+x]*o[3];out[q+x]=v>0?v:0}}return out}
// The region's rock and grass, and how far south or north a point lies, on one coarse grid for the whole map.
let hmLandToneGrid=null;
function hmLandTones(){if(hmLandToneGrid?.geom===geom)return hmLandToneGrid;let s=25,W=Math.ceil(MAPW/s)+3,H=Math.ceil(MAPH/s)+3,v=new Float32Array(W*H*8);for(let y=0;y<H;y++)for(let x=0;x<W;x++){let q=regionalArtAt(x*s,y*s),p=hmGeoPoint({x:x*s,y:y*s});v.set([...q.rock,...q.ground,massifSmooth((p.y-(LAND_ZONE.snow-40))/60),massifSmooth((LAND_ZONE.gold+30-p.y)/70)],(y*W+x)*8)}return hmLandToneGrid={geom,s,W,H,v}}
const hmTone=new Float32Array(8);
function hmLandTone(q,x,y){let u=Math.max(0,Math.min(q.W-2,x/q.s)),v=Math.max(0,Math.min(q.H-2,y/q.s)),i=u|0,j=v|0;u-=i;v-=j;let k=(j*q.W+i)*8,d=q.W*8,a=(1-u)*(1-v),b=u*(1-v),c=(1-u)*v,e=u*v;for(let n=0;n<8;n++)hmTone[n]=q.v[k+n]*a+q.v[k+8+n]*b+q.v[k+d+n]*c+q.v[k+d+8+n]*e;return hmTone}
function hmLandColor(out,tones,x,y,h,slope,light,shade,hollow,rib,season){
 let t=hmLandTone(tones,x,y),south=t[6],gold=t[7],winter=season===3?1:0,cold=Math.max(south,winter);
 let steep=massifSmooth((slope-.50-rib*.35)/.6),high=massifSmooth((h-6-rib*6)/10),rock=Math.max(steep*.9*massifSmooth((h-1)/5),high),lit=Math.max(0,light),n=hmLandNoise(x/5,y/5);
 // Snow lies on the high ground, thinner on steep and sunny faces.
 let line=cold?1.5+(1-cold)*12:17+n*4,snow=massifSmooth((h-line-rib*4)/(cold?4:6))*(1-massifSmooth((slope-1.25-rib*.6)/.8)*(cold?.5:.6));
 let sun=.60+.62*lit,cool=1-Math.min(1,lit*1.45);sun*=1-shade*.26;sun*=1-Math.max(0,Math.min(.26,hollow*.05))+Math.max(0,Math.min(.18,-hollow*.05));
 let bed=Math.sin(h*1.5+x*.10+rib*3)*.035+rib*.12;
 for(let k=0;k<3;k++){let R=t[k]*.55+[160,158,154][k]*.45+gold*[24,8,-14][k],G=t[3+k]*.5+[98,128,76][k]*.5+gold*[30,12,-10][k];G*=1.04-.12*n;
  let col=G+(R*(1.08+bed)-G)*rock;col+=([240,244,247][k]-col)*snow;
  col*=sun;col+=([78,94,128][k]-col)*cool*(.34+.12*shade)*(snow>.5?.75:1);col+=[18,11,-5][k]*Math.max(0,lit-.55)*1.6;
  out[k]=col<0?0:col>255?255:col}}
function drawHmRanges(){let ppu=mapZoom>=10?6:mapZoom>=4.5?4.5:hmCloseLand()?3:Math.max(1,rasterScale),T=HM_LAND.tile,b=frameBounds||{x0:0,y0:0,x1:MAPW,y1:MAPH},season=landscapeSeason()===3?3:0;ctx.save();clipToLand();ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
 for(let y=Math.max(0,Math.floor(b.y0/T));y<=Math.min(MAPH,b.y1)/T;y++)for(let x=Math.max(0,Math.floor(b.x0/T));x<=Math.min(MAPW,b.x1)/T;x++){let q=hmLandTile(x,y,ppu,season);if(q)ctx.drawImage(q.cv,q.x,q.y,q.w,q.h)}ctx.restore()}

// Woods. Trees stand in groves and forests that follow the land, thick where the province is a forest, in belts up the lower slopes of the
// mountains, and never on a road, a river, a field or a town. A tree is as tall as a house, not as a castle.
const HM_WOOD={cell:3.1,kept:new Map(),pics:new Map()};
const HM_TREE_TALL={pine:37,fir:37,birch:37,poplar:37,barebirch:50,bareoak:50};
function hmTreeKind(x,y,seed,terrain,season,h){
 let p=hmGeoPoint({x,y}),south=massifSmooth((p.y-470)/300),r=jx(seed,7711),g=hmLandNoise(x/22+40,y/22+11),high=h>1.5||terrain==='mountain',pine=.10+south*.72+(high?.45:0)+(g-.5)*.9;
 if(r<pine)return jx(seed,7713)<.5?'fir':jx(seed,7728)<.12?'cedar':'pine';
 if(season===3&&jx(seed,7719)<.72)return jx(seed,7712)<.4?'barebirch':'bareoak';
 let q=jx(seed,7726),autumn=season===2;if(terrain==='river'&&q<.22)return 'willow';if(q<.13)return 'poplar';if(south>.3&&q<.42)return 'birch';
 if(q<.62)return autumn?'autumn':'oak';if(q<.80)return autumn?'maple-autumn':'maple';return 'beech'}
// All the trees of one province, the same at every zoom.
function hmWoods(i,season){
 let key=[hmLandKeyOf().length,S.startLayoutVersion,i,season,S.p[i].b.join('.'),towerAt(i)?1:0].join(':'),kept=HM_WOOD.kept.get(key);if(kept)return kept;return hmSteady(()=>hmWoodsMake(i,season,key))}
function hmWoodsMake(i,season,key){
 let F=hmLandField(),b=provinceBounds[i],c=HM_WOOD.cell,terrain=S.p[i].terrain,cl=climateAt(i),out=[],keep=sceneTreeReservations(i).filter(q=>q.r<40),wood=terrain==='forest',ash=cl==='ashland',sites=drySettlementSite(i);
 for(let v=Math.floor(b.y0/c);v<=b.y1/c;v++)for(let u=Math.floor(b.x0/c);u<=b.x1/c;u++){
  let seed=u*7919+v*104729&0xfffffff,x=(u+.12+jx(seed,31)*.76)*c,y=(v+.12+jx(seed,37)*.76)*c,X=Math.round(x/F.s),Y=Math.round(y/F.s),k=Y*F.W+X;if(F.land[k]!==i+1)continue;
  let free=F.room[k];if(free<2)continue;let h=F.z[k],lift0=h*HM_LIFT,rock=F.far[k],n=hmLandNoise(x/30,y/30)*.62+hmLandNoise(x/11+20,y/11)*.38,want;
  if(rock>0&&h>.8){if(h>9.5)continue;want=massifSmooth((n-.44)*4.2)*.8*(1-massifSmooth((h-5)/4.5))}
  else want=wood?massifSmooth((n-.24)*4)*.93:massifSmooth((n-(terrain==='river'?.55:.585))*7)*.86+.012;
  if(cl==='drylands')want*=.45;if(ash)want*=.4;if(cl==='tundra')want*=.8;
  if(jx(seed,41)>want)continue;
  if(hmCragSeat(i)&&Math.hypot((x-sites.x)/17,(y-lift0-sites.y+7)/13)<1)continue;
  if(keep.some(q=>Math.hypot(x-q.x,y-1.5-q.y)<q.r*.82+1.6))continue;
  let kind=hmTreeKind(x,y,seed,terrain,season,h),tall=HM_TREE_TALL[kind]||32,size=(3.5+jx(seed,43)*1.9+(want>.5?.5:0))*(kind.startsWith('bare')?.95:1)*(['pine','fir'].includes(kind)?1.18:1),lift=h*HM_LIFT;
  // A crest in front hides what stands behind it.
  if(h>.5||rock>0){let hid=false;for(let d=2;d<26;d+=2){let q=Math.min(F.H-1,Math.round((y+d)/F.s))*F.W+X;if(F.z[q]*HM_LIFT-d>lift+size*.35){hid=true;break}}if(hid)continue}
  out.push({x,y:y-lift,at:y,z:size/tall,kind,seed:seed%11,cold:season===3||cl==='tundra'})}
 out.sort((a,b)=>a.at-b.at);if(HM_WOOD.kept.size>600)HM_WOOD.kept.clear();HM_WOOD.kept.set(key,out);return out}
// One picture for each kind, shape and size on screen, drawn once.
function hmTreePic(t,scale){let px=t.z*scale,size=Math.max(.05,Math.pow(1.19,Math.ceil(Math.log(px)/Math.log(1.19)))),key=t.kind+':'+t.seed+':'+(t.cold?1:0)+':'+size.toFixed(3),pic=HM_WOOD.pics.get(key);if(pic)return pic;
 let cv=document.createElement('canvas');cv.width=Math.ceil(62*size);cv.height=Math.ceil(80*size);let g=cv.getContext('2d');
 // Each tree stands on its own soft shade; together they make a forest floor.
 if(size>=.45)g.drawImage(hmGroveShade(),(31-16.5)*size,(55-12.6)*size,40*size,28*size);
 if(size<.45){let big=hmTreePic({...t,z:.9/scale},scale);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(big.cv,0,0,62*size,80*size)}else{g.scale(size,size);g.translate(31,55);let live=closeViewActive;closeViewActive=false;try{reliefTree(g,t.seed,t.cold,t.kind,false)}finally{closeViewActive=live}}
 pic={cv,k:size};if(HM_WOOD.pics.size>1500)HM_WOOD.pics.clear();HM_WOOD.pics.set(key,pic);return pic}
function drawHmWoods(onlyVisible){let season=landscapeSeason(),b=frameBounds,m=typeof ctx.getTransform==='function'?ctx.getTransform():null,scale=m?Math.hypot(m.a,m.b):rasterScale,all=[];
 for(let i=0;i<S.p.length;i++){if(onlyVisible&&!inView(i)||ashborneTreeProvince(i))continue;for(let t of hmWoods(i,season))if(!b||t.x>b.x0-4&&t.x<b.x1+4&&t.y>b.y0-2&&t.y<b.y1+8)all.push(t)}
 ctx.save();ctx.imageSmoothingEnabled=true;all.sort((a,b)=>a.at-b.at);for(let t of all){let q=hmTreePic(t,scale),z=t.z/q.k;ctx.drawImage(q.cv,t.x-31*t.z,t.y-55*t.z,q.cv.width*z,q.cv.height*z)}ctx.restore();return all.length}
let hmGrovePic=null;function hmGroveShade(){if(hmGrovePic)return hmGrovePic;let cv=document.createElement('canvas');cv.width=cv.height=48;let g=cv.getContext('2d'),q=g.createRadialGradient(24,24,2,24,24,24);q.addColorStop(0,'#22422e66');q.addColorStop(.6,'#28483238');q.addColorStop(1,'#2a4a3400');g.fillStyle=q;g.fillRect(0,0,48,48);return hmGrovePic=cv}

// Open land: low swells, tufts and patches of grass, in one tile sharp enough for the closest view.
let hmMeadowTile=null;
function hmMeadow(){if(hmMeadowTile)return hmMeadowTile;let n=768,cv=document.createElement('canvas');cv.width=cv.height=n;let g=cv.getContext('2d'),im=g.createImageData(n,n),d=im.data,F=new Float32Array(n*n);
 // 768 points across 256 map units; every scale repeats after 256 noise steps, so the tile has no seam.
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let u=x/3,v=y/3;F[y*n+x]=reliefNoiseLoop(u,v,256,.5)*2.6+reliefNoiseAt(u,v)*.95+reliefNoiseAt(u*2+9,v*2+70)*.42+reliefNoiseAt(u*4+3,v*4+5)*.17+reliefNoiseAt(u*8,v*8+31)*.10}
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let o=(y*n+x)*4,a=F[y*n+(x+2)%n]-F[y*n+(x+n-2)%n],b=F[((y+2)%n)*n+x]-F[((y+n-2)%n)*n+x],l=(a*.75+b*.66)*2.3,p=reliefNoiseLoop(x/3,y/3,256,.5,120,44)-.5,e=reliefNoiseAt(x*2.7,y*2.1)-.5,v=Math.max(-1,Math.min(1,l+e*.34));
  if(v>0){d[o]=255;d[o+1]=246;d[o+2]=196;d[o+3]=v*92}else{d[o]=24;d[o+1]=56;d[o+2]=40;d[o+3]=-v*112}
  if(p>.1){let k=Math.min(1,(p-.1)*4)*46;d[o]=d[o]*.7+190*.3;d[o+3]=Math.min(255,d[o+3]+k*.5)}}
 g.putImageData(im,0,0);return hmMeadowTile=cv}
function drawHmMeadow(){if(typeof ctx.createPattern!=='function')return;let p=ctx.createPattern(hmMeadow(),'repeat');if(!p?.setTransform)return;p.setTransform(new DOMMatrix([1/3,0,0,1/3,0,0]));ctx.save();clipToLand();ctx.globalAlpha=.8;ctx.fillStyle='#0000';ctx.fillStyle=p;let b=frameBounds||{x0:0,y0:0,x1:MAPW,y1:MAPH};ctx.fillRect(b.x0,b.y0,b.x1-b.x0,b.y1-b.y0);ctx.restore()}

// Rivers: a thread at the spring that gathers water on the way, with damp banks, a pale edge and light on the water.
function drawHmRivers(){ctx.save();clipToLand();let rivers=terrainLandscape().rivers;for(let r of rivers)hmRiverShape(r);
 for(let [k,extra,color] of [[1,1.5,'#5a7a4a30'],[1,.62,'#8d8a5f70'],[1,.16,'#2c5560'],[.80,0,'#3f7787'],[.42,0,'#6ea6ae88']]){ctx.beginPath();for(let r of rivers)hmRibbon(r,k,extra);ctx.fillStyle=color;ctx.fill()}ctx.restore()}
function hmRiverShape(r){if(r.wide)return r.wide;let s=riverShape(r),n=s.length;return r.wide=s.map((p,k)=>{let t=r.source?Math.min(1,k/(n*.7)):1,w=Math.pow(Math.max(.3,p.w)/2,1.35)*.92*(.16+.84*Math.pow(t,.8)),q=.86+.32*hmLandNoise(p.x/5,p.y/5);return {x:p.x,y:p.y,nx:p.nx,ny:p.ny,w:w*q}})}
function hmRibbon(r,k,extra){let s=hmRiverShape(r),W=p=>p.w*k+extra*Math.min(1,p.w*2.2);ctx.moveTo(s[0].x+s[0].nx*W(s[0]),s[0].y+s[0].ny*W(s[0]));for(let p of s)ctx.lineTo(p.x+p.nx*W(p),p.y+p.ny*W(p));for(let j=s.length-1;j>=0;j--){let p=s[j];ctx.lineTo(p.x-p.nx*W(p),p.y-p.ny*W(p))}ctx.closePath();if(r.joined){let p=s.at(-1);ctx.moveTo(p.x+W(p),p.y);ctx.arc(p.x,p.y,W(p),0,Math.PI*2)}}

// A long straight stretch of road (left where a road was led round a castle's halls) bends a little, clear of the halls.
// A winding road that would cross the same river twice swings the other way or straightens until it needs no more bridges than it must.
let hmSway=1;
function hmFords(pts){let L=terrainLandscape(),cell=12;if(hmFords.of!==L){hmFords.of=L;let bins=hmFords.bins=new Map();for(let r of L.rivers){let c=sampleWaterCurve(r.pts);for(let k=1;k<c.length;k++){let q=[c[k-1],c[k]];for(let y=Math.floor(Math.min(q[0].y,q[1].y)/cell);y<=Math.floor(Math.max(q[0].y,q[1].y)/cell);y++)for(let x=Math.floor(Math.min(q[0].x,q[1].x)/cell);x<=Math.floor(Math.max(q[0].x,q[1].x)/cell);x++){let id=x*4096+y;bins.has(id)?bins.get(id).push(q):bins.set(id,[q])}}}}
 let n=0;for(let k=1;k<pts.length;k++){let a=pts[k-1],b=pts[k],near=new Set();for(let y=Math.floor(Math.min(a.y,b.y)/cell);y<=Math.floor(Math.max(a.y,b.y)/cell);y++)for(let x=Math.floor(Math.min(a.x,b.x)/cell);x<=Math.floor(Math.max(a.x,b.x)/cell);x++)for(let q of hmFords.bins.get(x*4096+y)||[])near.add(q);for(let q of near){let p=segmentCross(a,b,q[0],q[1]);if(p)n+=p.sine<.45?1.4:1}}return n}
function hmFewestFords(f,i=-1){if(!hmLandNew)return f();let best=null,least=1e9;try{for(let s of [1,-1,.6,-.6,.25,-.25,0]){hmSway=s;let pts=f(),n=hmFords(pts);if(n<least){least=n;best=pts}if(least<=1)break}}finally{hmSway=1}for(let k=0;k<3&&least>=2;k++){let pts=hmAlongBank(best),n=hmFords(pts);if(n>=least||i>=0&&!hmRoadFits(i,pts))break;best=pts;least=n}return best}
// Where a road still crosses a river and soon comes back, it keeps to its own bank instead.
function hmAlongBank(pts){let hits=[];for(let r of terrainLandscape().rivers){let c=sampleWaterCurve(r.pts),x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let p of pts){x0=Math.min(x0,p.x);x1=Math.max(x1,p.x);y0=Math.min(y0,p.y);y1=Math.max(y1,p.y)}
  for(let m=1;m<c.length;m++){let u=c[m-1],v=c[m];if(Math.max(u.x,v.x)<x0||Math.min(u.x,v.x)>x1||Math.max(u.y,v.y)<y0||Math.min(u.y,v.y)>y1)continue;for(let k=1;k<pts.length;k++){let p=segmentCross(pts[k-1],pts[k],u,v);if(p)hits.push({k,t:p.t,m,r,c})}}}
 hits.sort((a,b)=>a.k-b.k||a.t-b.t);let best=null;for(let h=1;h<hits.length;h++){let a=hits[h-1],b=hits[h];if(a.r!==b.r)continue;let way=0;for(let k=a.k;k<b.k;k++)way+=Math.hypot(pts[k].x-pts[k-1].x,pts[k].y-pts[k-1].y);if(way<60&&(!best||way<best.way))best={a,b,way}}
 if(!best)return pts;let {a,b}=best,c=a.c,far=(a.r.width||2)*.5+1.7,from=pts[a.k-1],u=c[a.m-1],v=c[a.m],side=Math.sign((v.x-u.x)*(from.y-u.y)-(v.y-u.y)*(from.x-u.x))||1,step=b.m>=a.m?1:-1,bank=[];
 for(let m=a.m;step>0?m<=b.m:m>=b.m;m+=step){let u=c[m-1],v=c[m],l=Math.hypot(v.x-u.x,v.y-u.y)||1;bank.push({x:(u.x+v.x)/2-(v.y-u.y)/l*far*side,y:(u.y+v.y)/2+(v.x-u.x)/l*far*side})}
 let clear=q=>{for(let m=1;m<c.length;m++)if(hmSegGap(q,c[m-1],c[m])<far*.8)return false;return true};bank=bank.filter(clear);
 let k0=a.k-1,k1=b.k;while(k0>0&&!clear(pts[k0]))k0--;while(k1<pts.length-1&&!clear(pts[k1]))k1++;let out=[...pts.slice(0,k0+1),...bank,...pts.slice(k1)];
 for(let s=0;s<3;s++)out=out.map((p,k)=>k<=k0||k>=out.length-(pts.length-k1)?p:{x:(out[k-1].x+2*p.x+out[k+1].x)/4,y:(out[k-1].y+2*p.y+out[k+1].y)/4});
 return out}
function hmRoadFits(i,pts){let boxes=hmDistrictRoadBoxes(i);return pts.every((q,k)=>!k||k===pts.length-1||pointInPoly(q.x,q.y,geom.polys[i])&&!boxes.some(b=>hmSegmentBox(pts[k-1],q,b)))}
function hmSegGap(q,a,b){let dx=b.x-a.x,dy=b.y-a.y,t=Math.max(0,Math.min(1,((q.x-a.x)*dx+(q.y-a.y)*dy)/(dx*dx+dy*dy||1)));return Math.hypot(q.x-a.x-dx*t,q.y-a.y-dy*t)}
function hmWind(i,pts,seed){if(!hmLandNew||pts.length>6)return pts;let out=[pts[0]],boxes=hmDistrictRoadBoxes(i),poly=geom.polys[i];for(let k=1;k<pts.length;k++){let a=pts[k-1],b=pts[k],dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy);if(l>14){let nx=-dy/l,ny=dx/l,n=Math.ceil(l/1.5),way=jx(seed+k,83)<.5?-1:1,sway=jx(seed+k,89)*6.283,bends=Math.min(4,1+l/26|0),run=[];for(let j=1;j<n;j++){let t=j/n,o=hmSway*Math.min(11,l*.17)*way*Math.sin(Math.PI*t)*(.45+.30*Math.sin(t*6.283+sway)+.34*Math.sin(t*6.283*bends+sway));run.push({x:a.x+dx*t+nx*o,y:a.y+dy*t+ny*o})}
  for(let ease of [1,.6,.3,0]){let way=run.map((p,j)=>{let t=(j+1)/n;return {x:p.x*ease+(a.x+dx*t)*(1-ease),y:p.y*ease+(a.y+dy*t)*(1-ease)}});if(!ease)break;let all=[a,...way,b];if(way.every(p=>pointInPoly(p.x,p.y,poly))&&!all.slice(1).some((p,j)=>boxes.some(q=>hmSegmentBox(all[j],p,q)))){out.push(...way);break}}}out.push(b)}return out}

// Roads: worn earth, wider where more people go.
function drawHmTracks(){if(mapZoom<2.6)return;ctx.save();ctx.lineCap='round';ctx.lineJoin='round';let w=Math.max(.30,Math.min(.52,1.7/mapZoom));for(let [k,c,dash] of [[2.0,'#4a3f2a30',null],[1,'#b9a274b8',null],[.45,'#d9c79c88',[w*3.2,w*2.6]]]){ctx.lineWidth=w*k;ctx.strokeStyle=c;ctx.setLineDash(dash||[]);for(let t of mergedRoadGeometry().trackLines){if(!inView(t.i))continue;linePoints(t.pts);ctx.stroke()}}ctx.restore()}

// Castles carved into their cliffs, modelled and lit in Blender (tools/campaign-art/cliff_castle.py; the plan is MOUNTAIN_CASTLES.md). Mark picked the
// Gate of the mountain at Bluecross on Dec 28; the others follow its style. Each seat has one line: `pic` names its pictures (stage 1 to 3, summer and
// -snow, each with its -roof, and a small -far pair), w and h their size, ox and oy the point at the gate (in castle units from the left and the top), ppu the
// pixels in a unit, `size` map units to a castle unit. `gate` is where the gate stands beside the middle, `flag` the tower its banner flies from. `roof` says
// where each picture's roofs and banners lie; they carry the owner's color. `top` is how high each stage stands and `wide` half its width up to a height (for taps).
const HM_CRAG={seats:{
 Bluecross:{pic:'cliff-gate',w:992,h:1440,ox:31,oy:84,ppu:16,size:.95,gate:0,flag:[-6.4,10.2],top:[46,62,79],wide:[[46,17],[62,8.5],[99,4.25]],roof:{'cliff-gate-1':[225,592],'cliff-gate-1-snow':[225,592],'cliff-gate-2':[208,316],'cliff-gate-2-snow':[208,316],'cliff-gate-3':[209,106],'cliff-gate-3-snow':[211,106]}},
 Hearthwick:{pic:'cliff-hearthwick',w:838,h:1037,ox:29.5,oy:68,ppu:14.2,size:.82,gate:-11,flag:[-13.5,10],top:[47,51,62],wide:[[47,20],[99,18]],roof:{'cliff-hearthwick-1':[106,278],'cliff-hearthwick-1-snow':[106,278],'cliff-hearthwick-2':[106,161],'cliff-hearthwick-2-snow':[106,179],'cliff-hearthwick-3':[106,57],'cliff-hearthwick-3-snow':[106,57]}},
 Marrowkeep:{pic:'cliff-marrowkeep',w:838,h:1136,ox:29.5,oy:75,ppu:14.2,size:.86,gate:0,flag:[-2.5,10],top:[30,49,72],wide:[[50,18],[60,10],[99,6]],roof:{'cliff-marrowkeep-1':[180,628],'cliff-marrowkeep-1-snow':[180,628],'cliff-marrowkeep-2':[169,370],'cliff-marrowkeep-2-snow':[169,370]}},
 Pearlstrand:{pic:'cliff-pearlstrand',w:832,h:1198,ox:29.5,oy:80,ppu:14.1,size:.84,gate:0,flag:[-2.5,10],top:[57,69,78],wide:[[34,18],[48,12],[99,5]],roof:{}}},pics:{}};
function hmCragOf(i){return HM_CRAG.seats[S.p[i]?.name]}
function hmCragSeat(i){return hmLandNew&&!!hmCragOf(i)&&S.p[i].terrain==='mountain'}
function hmCragImage(name){let q=HM_CRAG.pics[name];if(!q){q=HM_CRAG.pics[name]={im:new Image,ready:false};q.im.onload=()=>{q.ready=true;if(typeof hmPaperScene!=='undefined'&&hmPaperScene)hmPaperScene.art=-1;if(!S.tactical)queueMapDraw()};q.im.src='./assets/campaign3d/'+name+'.webp'}return q.ready?q.im:null}
// The gate and its first ward; from castle level 2 the stone guardians, the wings and a keep; from level 4 the high keep with its spire.
function hmCragStage(p){let L=p.b[0]||1;return L>=4?3:L>=2?2:1}
// One castle's picture in its owner's color. From far away the small pair does; up close at most two large ones are kept, and their files are let go.
function hmCragPic(i,cold,far){let p=S.p[i],q=hmCragOf(i),plain=q.pic+'-'+hmCragStage(p)+(cold?'-snow':''),name=plain+(far?'-far':''),color=p.owner===NEUTRAL?'#5b6886':colors[p.owner],key=name+color,pics=HM_CRAG.pics,done=pics[key];if(done){done.used=++hmCragUse;return done}let base=hmCragImage(name),roof=hmCragImage(name+'-roof');if(!base||!roof)return null;
 let w=roof.width,h=roof.height,a=document.createElement('canvas'),b=document.createElement('canvas');a.width=w;a.height=h;let g=a.getContext('2d');g.fillStyle=castleMix(color,'#ffffff',.02);g.fillRect(0,0,w,h);g.globalCompositeOperation='multiply';g.drawImage(roof,0,0);g.globalCompositeOperation='lighter';g.globalAlpha=.38;g.drawImage(a,0,0);g.globalAlpha=1;g.globalCompositeOperation='destination-in';g.drawImage(roof,0,0);
 let kept=Object.keys(pics).filter(k=>pics[k].getContext&&!!pics[k].far===!!far),same=kept.filter(k=>k.startsWith(q.pic)),large=far?[]:kept.filter(k=>!same.includes(k)).sort((m,n)=>pics[n].used-pics[m].used).slice(1);for(let k of same.concat(large))delete pics[k];
 b.width=base.width;b.height=base.height;b.far=!!far;b.used=++hmCragUse;g=b.getContext('2d');g.drawImage(base,0,0);g.drawImage(a,...(far?[0,0]:q.roof[name]));delete pics[name];delete pics[name+'-roof'];return pics[key]=b}
let hmCragUse=0;
function hmCragWide(i){let q=hmCragOf(i);return q.wide[0][1]*q.size*1.3}
function hmCragScale(i,z){return hmCragOf(i).size*Math.pow(z/.30,.55)}
// A tap anywhere on the walls and towers, up to the spire, means this castle, also where they stand in front of the next province.
function hmCragTap(x,y){if(!hmLandNew||mapZoom<2.5)return -1;for(let i=0;i<S.p.length;i++){if(!hmCragSeat(i))continue;let q=hmCragOf(i),{site,z}=campaignSeat(i),k=hmCragScale(i,z),u=(x-site.x)/k,v=(site.y+1.5-y)/k,top=q.top[hmCragStage(S.p[i])-1];if(v<-3||v>top)continue;if(Math.abs(u)<q.wide.find(w=>v<w[0])[1])return i}return -1}
// Its roads meet at the gate and go round the rock.
function hmCragGate(i){let c=drySettlementSite(i);return {x:c.x-1+hmCragOf(i).gate*hmCragOf(i).size,y:c.y+3.4}}
globalThis.hmDistrictRoadBoxes=(halls=>i=>{if(!hmCragSeat(i))return halls(i);let c=drySettlementSite(i),w=hmCragWide(i);return [{l:c.x-w,r:c.x+w,t:c.y-w*1.9,b:c.y+1.9}]})(hmDistrictRoadBoxes);
// Its barracks, armory, stables and mage tower stand on the flat ground beside the gate, two to a side, clear of the roads.
const hmCragHallCache=new Map();
function hmCragHalls(i){let kept=hmCragHallCache.get(i);if(kept)return kept;let c=drySettlementSite(i),out=[],roads=mergedRoadGeometry().segments.concat(mergedRoadGeometry().trackLines),tried=[];
 for(let y=-15;y<=24;y+=1.5)for(let x=hmCragWide(i)+3;x<=hmCragWide(i)+36;x+=1.5)for(let s of [-1,1])tried.push({x:c.x+x*s,y:c.y+y,s,far:Math.hypot(x-hmCragWide(i)-6,(y-2)*1.35)});tried.sort((a,b)=>a.far-b.far);
 let fits=q=>out.every(o=>Math.abs(o.x-q.x)>=11.5||Math.abs(o.y-q.y)>=9.5)&&[-6.5,-4,-1.5,1,3].flatMap(y=>[-5.5,-2.7,0,2.7,5.5].map(x=>[x,y])).every(([x,y])=>{let p={x:q.x+x,y:q.y+y};return pointInPoly(p.x,p.y,geom.polys[i])&&provinceClearance(p,geom.polys[i])>1.5&&sceneWaterDistance(i,p)>1.5&&roads.every(r=>hmRoadMinPath(p.x,p.y,r.pts,false,3)>=1.4)});
 CIVIC_ROLES.forEach((role,k)=>{let q=tried.find(q=>q.s===(k%2?1:-1)&&fits(q))||tried.find(fits);if(q)out.push({role,x:q.x,y:q.y})});hmCragHallCache.set(i,out);return out}
globalThis.hmDistrictParts=(parts=>(i,key)=>{if(!hmCragSeat(i))return parts(i,key);let c=drySettlementSite(i),w=hmCragWide(i);return [{l:c.x-w,r:c.x+w,t:c.y-w*2.1,b:c.y+3.5},...hmCragHalls(i).map(q=>({l:q.x-5.5,r:q.x+5.5,t:q.y-7,b:q.y+3}))]})(hmDistrictParts);
globalThis.civicLabelOffset=(offset=>i=>hmCragSeat(i)?[0,0]:offset(i))(civicLabelOffset);
globalThis.civicLordAvoidRect=(rect=>i=>{if(!hmCragSeat(i))return rect(i);let c=drySettlementSite(i),w=hmCragWide(i);return mapZoom<4.5||startupOverview?null:{x0:c.x-w*.78,x1:c.x+w*.78,y0:c.y-w*2.1,y1:c.y+4}})(civicLordAvoidRect);
function drawHmCragHalls(i){if(mapZoom<4.5||startupOverview||!globalThis.hmCivicData)return;let p=S.p[i],row=hmDistrictPlanData(i),c=row?.campus;if(!c)return;let art=campaignCastleArt(p,i);
 for(let q of hmCragHalls(i).slice().sort((a,b)=>a.y-b.y)){let level=civicLevel(p,q.role),e=level&&civicCampusHall(p,i,art,q.role,level,row.roles[q.role],c);if(!e?.pic)continue;let k=e.k*e.u/e.pic.ppm;ctx.save();ctx.translate(q.x,q.y);
  let g=ctx.createRadialGradient(1.2,-.4,.5,1.2,-.4,6.4);g.addColorStop(0,'#1c2c3466');g.addColorStop(.6,'#1c2c342a');g.addColorStop(1,'#1c2c3400');ctx.save();ctx.scale(1,.55);ctx.fillStyle=g;ctx.fillRect(-7,-8,16,16);ctx.restore();
  ctx.imageSmoothingQuality='high';ctx.drawImage(e.pic.cv,-e.pic.w*k/2,-e.pic.h*k+2.4,e.pic.w*k,e.pic.h*k);ctx.restore()}}
function drawHmCrag(i,site,z){let cold=landscapeSeason()===3||climateAt(i)==='tundra',im=mapZoom>=4&&!startupOverview&&hmCragPic(i,cold)||hmCragPic(i,cold,true);if(!im)return false;let q=hmCragOf(i),k=hmCragScale(i,z),x=site.x,y=site.y+1.5;ctx.save();ctx.translate(x,y);ctx.scale(k,k);
 let g;ctx.save();ctx.translate(14,-4);ctx.scale(29,10);g=ctx.createRadialGradient(0,0,.1,0,0,1);g.addColorStop(0,'#1c2c3466');g.addColorStop(.6,'#1c2c342e');g.addColorStop(1,'#1c2c3400');ctx.fillStyle=g;ctx.fillRect(-1,-1,2,2);ctx.restore();
 ctx.imageSmoothingQuality='high';ctx.drawImage(im,-q.ox,-q.oy,q.w/q.ppu,q.h/q.ppu);ctx.restore();drawHmCragHalls(i);
 // The banner flies from a gate tower.
 let f=Math.min(.83,1.15/mapZoom)*hmOverviewSize();drawTerritoryFlag(i,{x:x+q.flag[0]*k+25*z,y:y-q.flag[1]*k+20*z-7*f},z);return true}

// Basalt and lava on the volcano, over the light already worked out for the slope.
function hmLavaColor(out,x,y,light,shade,site){let q=ashborneVolcanoSample(x,y,site);if(q.r>=1||q.z<.2)return;let r=q.r,a=q.a,S=massifSmooth,gap=(m,n)=>Math.abs(Math.atan2(Math.sin(m-n),Math.cos(m-n))),rock=S((1-r)/.22),lit=(.62+.62*Math.max(0,light))*(1-shade*.24),base=[104,95,92];
 for(let k=0;k<3;k++)out[k]+=(base[k]*lit+[4,2,8][k]*(1-light)-out[k])*rock;
 let A=gap(a,.92+.23*Math.sin(r*11)),B=gap(a,2.42+.17*Math.cos(r*13)),wa=.050/Math.max(.35,r*1.5),run=Math.max(S((wa+.02-A)/.045)*S((.84-r)/.10),S((wa+.005-B)/.04)*S((.66-r)/.13)),pool=S((.150-r)/.03),glow=Math.max(S((.30-r)/.16)*.55,S((wa+.10-Math.min(A,B))/.12)*S((.86-r)/.12)*.42);
 let n=reliefNoiseAt(x*2.2,y*2.2),hot=pool?[255,150+70*n,46+40*n]:[236-24*n,96+66*n,26];for(let k=0;k<3;k++){out[k]+=([176,62,26][k]-out[k])*glow*.6;let f=pool||(r<.23?0:run);f*=.86+.14*n;out[k]+=(hot[k]-out[k])*Math.min(1,f)}}
// Paths stop where the volcano begins.
function hmOnVolcano(p){let q=hmLandNew&&hmLandFieldCache?.fire||ashborneVolcanoSite();return hmLandNew&&ashborneVolcanoSample(p.x,p.y,q).z>26}

// Pictures a phone may empty behind the game's back (see hmPicturesHeld): the last of each kind is looked at, and all are let go together.
function hmLandPictures(){let last=m=>[...m.values()].at(-1);return [hmMeadowTile,hmGrovePic,last(HM_WOOD.pics)?.cv,[...hmLandTiles.values()].findLast(q=>q.full)?.cv,Object.values(HM_CRAG.pics).findLast(q=>q.getContext)]}
function hmForgetLandPictures(){hmMeadowTile=hmGrovePic=null;HM_WOOD.pics.clear();hmLandTiles.clear();hmLandBytes=0;for(let k of Object.keys(HM_CRAG.pics))if(HM_CRAG.pics[k].getContext)delete HM_CRAG.pics[k]}

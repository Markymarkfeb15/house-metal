// Immutable geographic polygon edge bands and exact distance bounds.
// No quantization of coordinates or distances: only reject segments provably
// unable to cross this scanline or beat the current exact minimum.
const hmRoadGeometryWork={enabled:false,polyFull:0,polyEdges:0,distanceFull:0,distanceTests:0,queueScans:0};
const hmRoadStaticPolys=new WeakSet(),hmRoadPolyBands=new WeakMap(),hmRoadPaths=new WeakMap(),hmRoadClosedPaths=new WeakMap();
function hmRegisterRoadPolys(...lists){for(const list of lists)for(const p of list)hmRoadStaticPolys.add(p)}
function hmRegisterRoadPoly(p){hmRoadStaticPolys.add(p);return p}
function hmRoadPolyData(poly){
 let data=hmRoadPolyBands.get(poly);if(data)return data;
 let l=Infinity,t=Infinity,r=-Infinity,b=-Infinity;
 for(const p of poly){l=Math.min(l,p.x);t=Math.min(t,p.y);r=Math.max(r,p.x);b=Math.max(b,p.y)}
 const band=4,first=Math.floor(t/band),rows=Array.from({length:Math.max(0,Math.floor(b/band)-first+1)},()=>[]);
 for(let i=0,j=poly.length-1;i<poly.length;j=i++){
  const {x:xi,y:yi}=poly[i],{x:xj,y:yj}=poly[j];
  if(yi===yj)continue;
  for(let k=Math.floor(Math.min(yi,yj)/band)-first;k<=Math.floor(Math.max(yi,yj)/band)-first;k++)rows[k].push(xi,yi,xj,yj);
 }
 data={l,t,r,b,first,band,rows};hmRoadPolyBands.set(poly,data);return data
}
function hmFastPointInPoly(x,y,poly){
 let inside=false,stat=hmRoadGeometryWork;
 if(stat.enabled)stat.polyFull+=poly.length;
 if(!hmRoadStaticPolys.has(poly)){if(stat.enabled)stat.polyEdges+=poly.length;for(let i=0,j=poly.length-1;i<poly.length;j=i++){let xi=poly[i].x,yi=poly[i].y,xj=poly[j].x,yj=poly[j].y;if(((yi>y)!=(yj>y))&&(x<(xj-xi)*(y-yi)/(yj-yi)+xi))inside=!inside}return inside}
 const d=hmRoadPolyData(poly);if(x<d.l||x>d.r||y<d.t||y>=d.b)return false;
 const row=d.rows[Math.floor(y/d.band)-d.first];if(!row)return false;
 if(stat.enabled)stat.polyEdges+=row.length/4;
 for(let i=0;i<row.length;i+=4){let xi=row[i],yi=row[i+1],xj=row[i+2],yj=row[i+3];if(((yi>y)!=(yj>y))&&(x<(xj-xi)*(y-yi)/(yj-yi)+xi))inside=!inside}
 return inside
}
function hmRoadSegData(pts,closed){
 let cache=closed?hmRoadClosedPaths:hmRoadPaths,data=cache.get(pts);if(data)return data;let rows=[],blocks=[];
 for(let i=0;i<pts.length-(closed?0:1);i++){let a=pts[i],b=pts[(i+1)%pts.length];rows.push(a.x,a.y,b.x-a.x,b.y-a.y,Math.min(a.x,b.x),Math.max(a.x,b.x),Math.min(a.y,b.y),Math.max(a.y,b.y))}
 for(let i=0;i<rows.length;i+=64){let l=Infinity,r=-Infinity,t=Infinity,b=-Infinity,end=Math.min(i+64,rows.length);for(let j=i;j<end;j+=8){l=Math.min(l,rows[j+4]);r=Math.max(r,rows[j+5]);t=Math.min(t,rows[j+6]);b=Math.max(b,rows[j+7])}blocks.push(i,end,l,r,t,b)}
 data={rows,blocks};cache.set(pts,data);return data
}
function hmRoadMinPath(x,y,pts,closed=false,d=Infinity){
 const {rows,blocks}=hmRoadSegData(pts,closed),stat=hmRoadGeometryWork;if(stat.enabled)stat.distanceFull+=rows.length/8;
 for(let k=0;k<blocks.length;k+=6){
  if(x<blocks[k+2]-d-1e-9||x>blocks[k+3]+d+1e-9||y<blocks[k+4]-d-1e-9||y>blocks[k+5]+d+1e-9)continue;
  for(let i=blocks[k];i<blocks[k+1];i+=8){
   // Conservative bounds; the evaluated distance expression is unchanged.
   if(x<rows[i+4]-d-1e-9||x>rows[i+5]+d+1e-9||y<rows[i+6]-d-1e-9||y>rows[i+7]+d+1e-9)continue;
   let ax=rows[i],ay=rows[i+1],dx=rows[i+2],dy=rows[i+3],t=Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy||1)));
   if(stat.enabled)stat.distanceTests++;d=Math.min(d,Math.hypot(x-ax-t*dx,y-ay-t*dy))
  }
 }return d
}
// Exact water distance with channel thickness subtracted after the original hypot.
const hmRoadWaterCache=new WeakMap();
function hmRoadWaterMin(q,list){
 let rows=hmRoadWaterCache.get(list);if(!rows){rows=list.channels.map(v=>[v.a.x,v.a.y,v.b.x-v.a.x,v.b.y-v.a.y,Math.min(v.a.x,v.b.x),Math.max(v.a.x,v.b.x),Math.min(v.a.y,v.b.y),Math.max(v.a.y,v.b.y),v.width*.47]);hmRoadWaterCache.set(list,rows)}
 let d=Infinity,x=q.x,y=q.y;
 for(let v of rows){let limit=d+v[8];if(limit<0||x<v[4]-limit-1e-9||x>v[5]+limit+1e-9||y<v[6]-limit-1e-9||y>v[7]+limit+1e-9)continue;let ax=v[0],ay=v[1],dx=v[2],dy=v[3],t=Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy||1)));d=Math.min(d,Math.hypot(x-ax-t*dx,y-ay-t*dy)-v[8])}
 for(let v of list.lakes)d=Math.min(d,Math.hypot(x-v.x,y-v.y)-v.rx*1.2);return d
}
function hmRoadSegmentsNear(a,b,v,w,pad){
 if(Math.max(a.x,b.x)+pad+1e-9<Math.min(v.x,w.x)||Math.max(v.x,w.x)+pad+1e-9<Math.min(a.x,b.x)||Math.max(a.y,b.y)+pad+1e-9<Math.min(v.y,w.y)||Math.max(v.y,w.y)+pad+1e-9<Math.min(a.y,b.y))return false;
 let ux=b.x-a.x,uy=b.y-a.y,vx=w.x-v.x,vy=w.y-v.y,det=ux*vy-uy*vx;
 if(Math.abs(det)>=1e-7){let dx=v.x-a.x,dy=v.y-a.y,t=(dx*vy-dy*vx)/det,s=(dx*uy-dy*ux)/det;if(t>=0&&t<=1&&s>=0&&s<=1)return true}
 return Math.min(reliefSegmentDistance(v.x,v.y,a,b),reliefSegmentDistance(w.x,w.y,a,b),reliefSegmentDistance(a.x,a.y,v,w),reliefSegmentDistance(b.x,b.y,v,w))<pad
}
// Dijkstra chooses the same tie as the old ascending-index full scan, and
// retains the original strict comparison and floating-point expression.
function hmRoadSearch(nodes,goal,clear,extra=0,skipStart=false){
 let far=Array(nodes.length).fill(Infinity),prev=Array(nodes.length).fill(-1),done=new Uint8Array(nodes.length),heap=[];
 const less=(a,b)=>a[0]<b[0]||a[0]===b[0]&&a[1]<b[1];
 const push=(d,i)=>{let e=[d,i],n=heap.length;heap.push(e);while(n){let p=(n-1)>>1;if(!less(e,heap[p]))break;heap[n]=heap[p];n=p}heap[n]=e};
 const pop=()=>{let top=heap[0],end=heap.pop();if(heap.length){let n=0;while(true){let a=n*2+1,b=a+1;if(a>=heap.length)break;let j=b<heap.length&&less(heap[b],heap[a])?b:a;if(!less(heap[j],end))break;heap[n]=heap[j];n=j}heap[n]=end}return top};
 far[0]=0;push(0,0);
 while(heap.length){let [d,u]=pop();if(done[u]||d!==far[u])continue;if(u===goal){let p=[];for(let n=u;n>=0;n=prev[n])p.unshift(nodes[n]);return p}done[u]=1;for(let k=skipStart?1:0;k<nodes.length;k++){if(done[k])continue;let v=d+Math.hypot(nodes[k].x-nodes[u].x,nodes[k].y-nodes[u].y);if(extra)v+=extra;if(v<far[k]&&clear(nodes[u],nodes[k])){far[k]=v;prev[k]=u;push(v,k)}}}return null
}

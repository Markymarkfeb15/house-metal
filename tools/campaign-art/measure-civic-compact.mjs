// Measure original campaign decorative slots in native coordinates. No source GLB edits.
// Generate a compact courtyard manifest, including cells split only inside original ornamental land.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..'),dir=path.join(root,'assets/battle3d/models/castles');
const need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'measure.js'):import.meta.url);
const T=await import(need.resolve('three')),{GLTFLoader}=await import(need.resolve('three/addons/loaders/GLTFLoader.js')),{MeshoptDecoder}=await import(need.resolve('three/addons/libs/meshopt_decoder.module.js'));
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
const raw=n=>{const b=fs.readFileSync(path.join(dir,n+'.glb'));return JSON.parse(b.subarray(20,20+b.readUInt32LE(12)))};
const load=async n=>{const b=fs.readFileSync(path.join(dir,n+'.glb'));return loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'')};
const round=n=>Math.round(n*100000)/100000, theta=-24*Math.PI/180, co=Math.cos(theta),si=Math.sin(theta);
const step=.125, minX=-35,minZ=-35,N=561,M=N;
const proj=(x,y,z)=>[co*x+si*z,.6*(-si*x+co*z)-.8*y];
const depth=(x,z)=>-si*x+co*z;
function vertices(o){let lower=new T.Box3(),full=new T.Box3(),p=[],v=new T.Vector3();o.traverse(m=>{if(!m.isMesh)return;for(let i=0;i<m.geometry.attributes.position.count;i++){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);full.expandByPoint(v);p.push(v.clone())}});for(let v of p)if(v.y<full.min.y+.31)lower.expandByPoint(v);if(lower.isEmpty())throw Error(o.name+' lacks a plinth');return {full,lower}}
function raster(o,stage,selected,assoc,projected=false){let front=projected?new Float32Array(N*M).fill(-Infinity):null;let height=new Float32Array(N*M).fill(-Infinity),bounds=new T.Box3(),v=new T.Vector3(),pts=[];
  for(let s=1;s<=stage;s++)o.getObjectByName('Stage'+s).traverse(m=>{if(!m.isMesh)return;
   for(let p=m;p&&p!==o;p=p.parent){if(selected.has(assoc.get(p)?.nodes))return}
   if(/^S1.RoofShade/.test(m.name))return; // matches still baker
   let pp=[];for(let i=0;i<m.geometry.attributes.position.count;i++){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);bounds.expandByPoint(v);pp.push(v.toArray())}
   let idx=m.geometry.index?.array||Array.from({length:pp.length},(_,i)=>i);
   for(let k=0;k<idx.length;k+=3){let a=pp[idx[k]],b=pp[idx[k+1]],c=pp[idx[k+2]];
    if(front){
     let [u,v,w]=[a,b,c].map(p=>[...proj(...p),depth(p[0],p[2])]),dn=(v[1]-w[1])*(u[0]-w[0])+(w[0]-v[0])*(u[1]-w[1]);
     if(Math.abs(dn)>1e-10){
      let X0=Math.max(0,Math.ceil((Math.min(u[0],v[0],w[0])-minX)/step)),X1=Math.min(N-1,Math.floor((Math.max(u[0],v[0],w[0])-minX)/step)),Y0=Math.max(0,Math.ceil((Math.min(u[1],v[1],w[1])-minZ)/step)),Y1=Math.min(M-1,Math.floor((Math.max(u[1],v[1],w[1])-minZ)/step));
      for(let y=Y0;y<=Y1;y++)for(let x=X0;x<=X1;x++){let X=minX+x*step,Y=minZ+y*step,aa=((v[1]-w[1])*(X-w[0])+(w[0]-v[0])*(Y-w[1]))/dn,bb=((w[1]-u[1])*(X-w[0])+(u[0]-w[0])*(Y-w[1]))/dn,cc=1-aa-bb;if(aa>=-1e-6&&bb>=-1e-6&&cc>=-1e-6)front[y*N+x]=Math.max(front[y*N+x],aa*u[2]+bb*v[2]+cc*w[2])}
     }
    }
    let den=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(Math.abs(den)<1e-10)continue;
    let x0=Math.max(0,Math.ceil((Math.min(a[0],b[0],c[0])-minX)/step)),x1=Math.min(N-1,Math.floor((Math.max(a[0],b[0],c[0])-minX)/step)),z0=Math.max(0,Math.ceil((Math.min(a[2],b[2],c[2])-minZ)/step)),z1=Math.min(M-1,Math.floor((Math.max(a[2],b[2],c[2])-minZ)/step));
    for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++){let X=minX+x*step,Z=minZ+z*step,u=((b[2]-c[2])*(X-c[0])+(c[0]-b[0])*(Z-c[2]))/den,w=((c[2]-a[2])*(X-c[0])+(a[0]-c[0])*(Z-c[2]))/den,t=1-u-w;
     if(u>=-1e-6&&w>=-1e-6&&t>=-1e-6)height[z*N+x]=Math.max(height[z*N+x],u*a[1]+w*b[1]+t*c[1])}
   }
  });return {height,bounds,front}}
const xz=b=>[b.min.x,b.min.z,b.max.x,b.max.z],area=([x,z,X,Z])=>Math.max(0,X-x)*Math.max(0,Z-z);
function occupied(h,[a,b,c,d],pad=.05){let n=0,total=0,max=-Infinity;for(let z=Math.ceil((b-pad-minZ)/step);z<=Math.floor((d+pad-minZ)/step);z++)for(let x=Math.ceil((a-pad-minX)/step);x<=Math.floor((c+pad-minX)/step);x++){let v=h[z*N+x];total++;max=Math.max(max,v);if(v>.18)n++}return {n,total,max}}
function clearBox(h,b){let raw=[b[0]+.055,b[1]+.055,b[2]-.055,b[3]-.055],best=null,bestArea=0;
 // Exhaustive inward rectangular trims, never move outside the exact plinth.
 let xx=Math.min(16,Math.floor((raw[2]-raw[0])/.125)),zz=Math.min(16,Math.floor((raw[3]-raw[1])/.125));
 for(let i=0;i<=xx;i++)for(let j=0;j<=xx-i;j++){let a=raw[0]+i*.125,c=raw[2]-j*.125;if(c-a<.35)continue;
 for(let k=0;k<=zz;k++)for(let l=0;l<=zz-k;l++){let b=raw[1]+k*.125,d=raw[3]-l*.125;if(d-b<.35)continue;let r=[a,b,c,d],A=area(r);if(A>bestArea&&!occupied(h,r).n){best=r;bestArea=A}}}
 return best;
}
export {root,raw,load,round,proj,depth,step,minX,minZ,N,M,raster,occupied,area,xz,vertices};
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
const result={},stats={models:0,stages:0,slots:0,cells:0,originalPlinthArea:0,availableArea:0,minCellArea:Infinity,structureCollisionCells:0,notes:[]};
for(let fn of fs.readdirSync(dir).filter(n=>/^castle-campaign-(start|capital|upgrade)-.*\.glb$/.test(n)).sort()){
 let id=fn.slice(0,-4),[, ,type,house]=id.split('-'),j=raw(id),numOriginal=raw('castle-'+house).nodes.length,g=await load(id),o=g.scene;
 o.updateMatrixWorld(true);let assoc=g.parser.associations,nodes={};o.traverse(n=>{let k=assoc.get(n)?.nodes;if(k!=null)nodes[k]=n});
 for(let stage of type==='start'?[1]:type==='capital'?[2]:[2,3]){
  let selected=[];for(let s=1;s<=stage;s++){let st=j.nodes.find(n=>n.name==='Stage'+s);for(let ni of st.children||[])if(ni>=numOriginal&&j.nodes[ni].mesh!=null)selected.push(ni)}
  let {height:h,bounds}=raster(o,stage,new Set(selected),assoc);
  const slots=selected.map((node,slot)=>{let n=nodes[node];if(!n)throw Error(id+' node '+node+' missing');let {full,lower}=vertices(n);let box=xz(lower),safe=clearBox(h,box);if(!safe){stats.notes.push([id,stage,slot,'no clear plinth']);}return {node,name:j.nodes[node].name,box:box.map(round),fullBox:xz(full).map(round),groundY:round(full.min.y),height:round(full.max.y-full.min.y),safeBox:safe?.map(round)||null,cells:[]}});
  let cells=[];for(let [slot,d] of slots.entries())if(d.safeBox)cells.push({slot,box:d.safeBox.slice(),height:d.height,groundY:d.groundY});
  if(cells.length>4)cells.sort((a,b)=>area(b.box)-area(a.box)||a.slot-b.slot).splice(4);
  while(cells.length<4){let ix=cells.map((c,k)=>({k,score:area(c.box),width:Math.max(c.box[2]-c.box[0],c.box[3]-c.box[1])})).filter(c=>c.width>.80).sort((a,b)=>b.score-a.score||a.k-b.k)[0];if(!ix)throw Error(id+' stage '+stage+' fewer than 4 safe cells');let q=cells[ix.k],a=q.box.slice(),b=q.box.slice(),axis=(a[2]-a[0]>=a[3]-a[1])?0:1,mid=(a[axis]+a[axis+2])/2;a[axis+2]=mid-.065;b[axis]=mid+.065;cells.splice(ix.k,1,{...q,box:a},{...q,box:b})}
  cells.sort((a,b)=>a.slot-b.slot||a.box[0]-b.box[0]||a.box[1]-b.box[1]);
  cells=cells.map((c,k)=>{let [a,b,x,z]=c.box,center=[(a+x)/2,(b+z)/2],corners=[[a,b],[a,z],[x,b],[x,z]],pp=corners.flatMap(([i,j])=>[proj(i,c.groundY,j),proj(i,c.groundY+c.height,j)]),pd=corners.map(([x,z])=>depth(x,z)),screen=[Math.min(...pp.map(p=>p[0])),Math.min(...pp.map(p=>p[1])),Math.max(...pp.map(p=>p[0])),Math.max(...pp.map(p=>p[1]))],collision=occupied(h,c.box);
   if(collision.n)throw Error(id+' unsafe cell '+JSON.stringify(c));
   slots[c.slot].cells.push(k);stats.minCellArea=Math.min(stats.minCellArea,area(c.box));
   return {...c,box:c.box.map(round),center:center.map(round),screen:screen.map(round),occluderDepth:round(Math.min(...pd)),view:stage+'-occlude-'+k};
  });
  for(let a=0;a<cells.length;a++)for(let b=a+1;b<cells.length;b++){let p=cells[a].box,q=cells[b].box;if(p[0]<q[2]-1e-5&&p[2]>q[0]+1e-5&&p[1]<q[3]-1e-5&&p[3]>q[1]+1e-5)throw Error(id+' cell overlap stage '+stage+' '+a+','+b)}
  let wallFaces={};for(let axis of [0,1])for(let n of [-10,-8,-6,-4,-2,0,2,4,6,8,10]){let v=[];for(let k=0;k<N;k++){let l=Math.round((n-minX)/step),x=axis===0?k:l,z=axis===0?l:k;if(h[z*N+x]>.50)v.push(minX+k*step)}if(v.length)(wallFaces[axis===0?'xAtZ':'zAtX']??={})[n]=[v[0],v.at(-1)]}
  (result[id]??={})[stage]={structureBounds:[bounds.min.toArray().map(round),bounds.max.toArray().map(round)],wallFaces,slots,cells};
  stats.stages++;stats.slots+=slots.length;stats.cells+=cells.length;stats.originalPlinthArea+=slots.reduce((a,s)=>a+area(s.box),0);stats.availableArea+=cells.reduce((a,c)=>a+area(c.box),0)
 }
 stats.models++;console.log(id,Object.values(result[id]).map(x=>x.slots.length+' slots').join(', '));
}
const output=path.resolve(process.argv[2]||path.join(root,'assets/battle3d/civic-compact-layouts.json'));
fs.writeFileSync(output,JSON.stringify({v:1,turn:-24,tilt:.6,layouts:result,stats})+'\n');fs.writeFileSync(output.replace(/\.json$/,'.js'),'globalThis.hmCivicCompact='+JSON.stringify({v:1,turn:-24,tilt:.6,layouts:result})+';\n');
console.log(JSON.stringify(stats));

}

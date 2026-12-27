import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
const need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'measure.js'):import.meta.url);
const T=await import(need.resolve('three')),{GLTFLoader}=await import(need.resolve('three/addons/loaders/GLTFLoader.js')),{MeshoptDecoder}=await import(need.resolve('three/addons/libs/meshopt_decoder.module.js'));
const dir=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../../assets/battle3d/models/castles')+'/',step=.25,minX=-16,minZ=-14,N=129,M=113,output=path.resolve(process.argv[2]||'.');fs.mkdirSync(output,{recursive:true});
for(let file of fs.readdirSync(dir).filter(x=>/^castle-(metal|crimson|raven|frost|thorn|sun|dragon|moon|wolf|crown|stone|char|ashborne|vein|shade|free)\.glb$/.test(x)).sort()){
 let b=fs.readFileSync(dir+file);let g=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'');
 const o=g.scene;o.updateMatrixWorld(true);let stages=[1,2,3].map(s=>o.getObjectByName('Stage'+s));let hs=Array.from({length:3},()=>Array(N*M).fill(-1)),bd=[],tri=0;
 for(let si=0;si<3;si++){
  let st=stages[si],h=hs[si];let box=new T.Box3();
  st.traverse(m=>{if(!m.isMesh)return;let pp=[],idx=m.geometry.index?.array||Array.from({length:m.geometry.attributes.position.count},(_,i)=>i),v=new T.Vector3();tri+=idx.length/3;
   for(let i=0;i<m.geometry.attributes.position.count;i++){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);box.expandByPoint(v);pp.push(v.toArray())}
   for(let k=0;k<idx.length;k+=3){let a=pp[idx[k]],b=pp[idx[k+1]],c=pp[idx[k+2]],den=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(Math.abs(den)<1e-8)continue;
    let x0=Math.max(0,Math.ceil((Math.min(a[0],b[0],c[0])-minX)/step)),x1=Math.min(N-1,Math.floor((Math.max(a[0],b[0],c[0])-minX)/step)),z0=Math.max(0,Math.ceil((Math.min(a[2],b[2],c[2])-minZ)/step)),z1=Math.min(M-1,Math.floor((Math.max(a[2],b[2],c[2])-minZ)/step));
    for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++){let X=minX+x*step,Z=minZ+z*step,u=((b[2]-c[2])*(X-c[0])+(c[0]-b[0])*(Z-c[2]))/den,w=((c[2]-a[2])*(X-c[0])+(a[0]-c[0])*(Z-c[2]))/den,t=1-u-w;if(u>=-1e-5&&w>=-1e-5&&t>=-1e-5)h[z*N+x]=Math.max(h[z*N+x],u*a[1]+w*b[1]+t*c[1])}
   }
  });bd.push([box.min.toArray(),box.max.toArray()]);
 }
 let name=file.slice(7,-4);fs.writeFileSync(path.join(output,name+'-height.json'),JSON.stringify({step,minX,minZ,N,M,hs,bd,tri}));console.log(name,tri,bd.map(x=>x.map(v=>v.map(a=>a.toFixed(2)))));
}

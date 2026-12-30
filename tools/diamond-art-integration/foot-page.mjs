import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
window.foot=async(rows)=>{let out={};for(const [key,a] of Object.entries(rows)){
 let b=await (await fetch('/assets/campaign3d/'+a.file)).arrayBuffer(),hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),v=>v.toString(16).padStart(2,'0')).join('');const {scene:root,animations}=await loader.parseAsync(b,'/assets/campaign3d/'),group=new T.Group(),ms=[],v=new T.Vector3;group.add(root);root.updateMatrixWorld(true);root.traverse(m=>{if(m.isMesh)ms.push(m)});
 for(const m of ms)if(m.isSkinnedMesh&&m.boundingBox===null){let box=new T.Box3();for(let i=0;i<m.geometry.attributes.position.count;i++)box.expandByPoint(m.getVertexPosition(i,v));m.boundingBox=box}
 let bounds=new T.Box3().setFromObject(root),height=bounds.getSize(v).y,min=bounds.min.y,scale=a.scaleFactor??a.height,kind=a.scaleFactor==null?'height':'factor',h=kind==='height'?scale/height:scale;root.scale.setScalar(h);root.position.y=-min*h;let m=new T.AnimationMixer(root);m.clipAction(animations.find(x=>x.name==='Idle')).play();m.setTime(.3);group.updateMatrixWorld(true);
 let minima=[],sample=(m,i)=>m.getVertexPosition(i,v).applyMatrix4(m.matrixWorld).y,bottom=Infinity;
 ms.forEach((m,k)=>{if(m.isSkinnedMesh){m.skeleton.update();let low=Infinity;for(let i=0;i<m.geometry.attributes.position.count;i++)low=Math.min(low,sample(m,i));bottom=Math.min(bottom,low);minima.push([k,low])}});
 let soles=[];for(let [k,low] of minima){if(low>bottom+.15)continue;let ids=[],m=ms[k];for(let i=0;i<m.geometry.attributes.position.count;i++)if(sample(m,i)<bottom+.15)ids.push(i);if(ids.length){let stride=Math.max(1,Math.floor(ids.length/220)),prev=0;soles.push([k,ids.filter((_,i)=>i%stride===0).map(i=>{let d=i-prev;prev=i;return d})])}}
 if(!soles.length)throw Error('No grounded soles for '+key);
 out[key]={sha:hash,min,height,soles,scale,kind};
 }return out};

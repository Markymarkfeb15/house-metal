import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
import {battleRig,robe,showGear,showLook,showVet} from './work/moves.js';
const load=u=>new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync(u);
const shown=m=>{for(let o=m;o;o=o.parent)if(!o.visible)return false;return true};
window.exp=async(fig,move)=>{const g=await load('/'+fig.file),o=g.scene,out=new THREE.Scene();
 if(fig.weapon)o.traverse(n=>{const m=/^Weapon([A-Z][a-z]+)/.exec(n.name||'');if(m)n.visible=m[1].toLowerCase()===fig.weapon});if(fig.robe)robe(o);
 if(fig.tier!=null)o.traverse(n=>{const m=/^Tier(\d)/.exec(n.name||'');if(m)n.visible=+m[1]===fig.tier});if(!fig.plain){showGear(o,fig.gear);showVet(o,false);showLook(o,fig.look||0)}
 o.updateMatrixWorld(true);if(fig.scale)o.scale.setScalar(fig.scale);else if(fig.height){const b=new THREE.Box3().setFromObject(o);o.scale.setScalar(fig.height/(b.max.y-b.min.y))}
 if(!fig.plain){const idle=g.animations.find(a=>a.name==='Idle');if(idle){const mx=new THREE.AnimationMixer(o),c=g.animations.find(a=>a.name===(fig.clip||'Idle'))||idle;mx.clipAction(c).play();mx.setTime((fig.t??.02)*c.duration);o.updateMatrixWorld(true);
  if(fig.style!=='own'){if(!mx||1){const rig=battleRig(o,{style:fig.style,two:fig.style==='chop'&&!/sit|knee|stand|crown|fist|point|lean/.test(move)});if(move==='carry')rig.carry(0,!fig.id.startsWith('lord-'));else{mx.stopAllAction();rig.rest();rig.pose(move,fig.pt||0)}}}}}
 o.updateMatrixWorld(true);const house=new Set(),mats=new Map(),v=new THREE.Vector3(),w=new THREE.Vector3();let low=1e9;
 o.traverse(m=>{if(!m.isMesh||!shown(m))return;if(fig.hide&&new RegExp(fig.hide,'i').test(m.name+' '+(m.parent?.name||'')))return;if(m.isSkinnedMesh)m.skeleton.update();const G=m.geometry,P=G.attributes.position,N=G.attributes.normal,n=P.count,p=new Float32Array(n*3),q=new Float32Array(n*3);
  const T=(i,x)=>{if(m.isSkinnedMesh)m.applyBoneTransform(i,x);return x.applyMatrix4(m.matrixWorld)};
  for(let i=0;i<n;i++){v.fromBufferAttribute(P,i);const base=v.clone();T(i,v);p[3*i]=v.x;p[3*i+1]=v.y;p[3*i+2]=v.z;if(v.y<low)low=v.y;if(N){w.fromBufferAttribute(N,i).multiplyScalar(.002).add(base);T(i,w).sub(v).normalize();q[3*i]=w.x;q[3*i+1]=w.y;q[3*i+2]=w.z}}
  const B=new THREE.BufferGeometry();B.setAttribute('position',new THREE.BufferAttribute(p,3));if(N)B.setAttribute('normal',new THREE.BufferAttribute(q,3));if(G.attributes.uv){const u=new Float32Array(n*2);for(let i=0;i<n;i++){u[2*i]=G.attributes.uv.getX(i);u[2*i+1]=G.attributes.uv.getY(i)}B.setAttribute('uv',new THREE.BufferAttribute(u,2))}
  if(G.attributes.color){const c=G.attributes.color,u=new Float32Array(n*3);for(let i=0;i<n;i++){u[3*i]=c.getX(i);u[3*i+1]=c.getY(i);u[3*i+2]=c.getZ(i)}B.setAttribute('color',new THREE.BufferAttribute(u,3))}
  if(G.index)B.setIndex([...G.index.array]);for(const r of G.groups)B.addGroup(r.start,r.count,r.materialIndex);
  for(const a of [].concat(m.material))if(/^House/.test(a.name||'')&&!house.has(a)){house.add(a);a.color.multiply(new THREE.Color(fig.tint||0x7a3fb0))}
  const M=new THREE.Mesh(B,m.material);M.name=m.name;out.add(M)});
 out.children.forEach(c=>c.position.y=-low);const buf=await new GLTFExporter().parseAsync(out,{binary:true,maxTextureSize:2048});let s='',a=new Uint8Array(buf);for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode(...a.subarray(i,i+32768));return btoa(s)};
window.ready=true;

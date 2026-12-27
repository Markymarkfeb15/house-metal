#!/usr/bin/env node
// Original non-functional medieval strategy-game scenery. Rebuild with:
// TOOLS_PATH=/path/to/node_modules node tools/battle-art/make-beacons.mjs
// Requires the existing Three.js/glTF Transform/meshoptimizer model tools.
import path from 'node:path';
import fs from 'node:fs';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);
const {Document,NodeIO}=await import(need.resolve('@gltf-transform/core'));
const {ALL_EXTENSIONS}=await import(need.resolve('@gltf-transform/extensions'));
const {meshopt}=await import(need.resolve('@gltf-transform/functions'));
const {MeshoptEncoder,MeshoptDecoder}=await import(need.resolve('meshoptimizer'));
const THREE=need('three');
await MeshoptEncoder.ready;await MeshoptDecoder.ready;
const out=process.argv[2]||path.resolve(here,'../../assets/battle3d/models/scenery');
fs.mkdirSync(out,{recursive:true});
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const PALETTE={
  earth:'#746653',earthLight:'#988561',grass:'#879269',grassDark:'#657348',grassLight:'#a0a47a',
  snow:'#dce6e0',snowDark:'#aebfbb',snowLight:'#f2f2e5',rock:'#7f8072',rockDark:'#565a51',rockLight:'#a4a294',
  bark:'#563c29',barkDark:'#3f2d22',barkLight:'#74533b',cutwood:'#c69a5c',cutwoodLight:'#d8b67b',cutwoodDark:'#a77b47',cutring:'#896039',
  timber:'#79593d',timberDark:'#58412f',timberLight:'#a08055',iron:'#454744',ironLight:'#73766f',ironDark:'#2f3431',
  ashlar:'#9b9985',ashlarLight:'#b1ab94',ashlarDark:'#777a70',mortar:'#605e53',HousePennant:'#d3c8ac',pennantTrim:'#e6d9a9',
};
const linear=v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4;
function col(hex){return [1,3,5].map(i=>linear(parseInt(hex.slice(i,i+2),16)/255))}
function rand(seed){let x=seed>>>0;return()=>{x=(1664525*x+1013904223)>>>0;return x/4294967296}}
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const Y=V(0,1,0),Z=V(0,0,1);
class Beacon {
 constructor(name,seed){this.name=name;this.random=rand(seed);this.doc=new Document();this.scene=this.doc.createScene('Unlit campaign beacon');this.root=this.doc.createNode('Ground centred '+name+' beacon');this.scene.addChild(this.root);this.buf=this.doc.createBuffer();this.groups=new Map();this.mats=new Map();this.pileTop=-Infinity;}
 mat(m){if(this.mats.has(m))return this.mats.get(m);let material=this.doc.createMaterial(m).setBaseColorFactor([...col(PALETTE[m]),1]).setRoughnessFactor(.93).setMetallicFactor(m.startsWith('iron')?.18:0).setDoubleSided(/^House|pennant/.test(m));this.mats.set(m,material);return material}
 add(label,mat,g,position=V(0,0,0),quat=new THREE.Quaternion(),scale=V(1,1,1)){
  const M=new THREE.Matrix4().compose(position,quat,scale);g.applyMatrix4(M);if(!g.attributes.normal)g.computeVertexNormals();
  let k=label+'|'+mat,b=this.groups.get(k);if(!b){b={label,mat,p:[],n:[],i:[]};this.groups.set(k,b)}
  const p=g.getAttribute('position'),n=g.getAttribute('normal'),off=b.p.length/3;
  for(let i=0;i<p.count;i++){b.p.push(p.getX(i),p.getY(i),p.getZ(i));b.n.push(n.getX(i),n.getY(i),n.getZ(i));if(label==='Tall interlocked firewood')this.pileTop=Math.max(this.pileTop,p.getY(i))}
  if(g.index)for(let i of g.index.array)b.i.push(i+off);else for(let i=0;i<p.count;i++)b.i.push(i+off);g.dispose();
 }
 box(label,m,x,y,z,w,h,d,ry=0){this.add(label,m,new THREE.BoxGeometry(w,h,d),V(x,y,z),new THREE.Quaternion().setFromAxisAngle(Y,ry))}
 cylinder(label,m,x,y,z,rt,rb,h,n=12){this.add(label,m,new THREE.CylinderGeometry(rt,rb,h,n,1,false),V(x,y,z))}
 beam(label,m,a,b,r1,r2=r1,n=8){let v=b.clone().sub(a),mid=a.clone().add(b).multiplyScalar(.5);this.add(label,m,new THREE.CylinderGeometry(r2,r1,v.length(),n,1,false),mid,new THREE.Quaternion().setFromUnitVectors(Y,v.normalize()))}
 bar(label,m,a,b,w,d=w){let v=b.clone().sub(a);this.add(label,m,new THREE.BoxGeometry(w,v.length(),d),a.clone().add(b).multiplyScalar(.5),new THREE.Quaternion().setFromUnitVectors(Y,v.normalize()))}
 poly(label,m,positions,faces){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(positions.flat(),3));g.setIndex(faces.flat());g.computeVertexNormals();this.add(label,m,g)}
 rock(label,m,x,y,z,w,h,d,seed=0){const g=new THREE.IcosahedronGeometry(1,0),a=g.attributes.position,R=rand(seed+31);for(let i=0;i<a.count;i++){let vx=a.getX(i),vy=a.getY(i),vz=a.getZ(i),j=.92+.15*Math.sin(vx*16+vy*7+vz*13+seed);a.setXYZ(i,vx*j,vy*j,vz*j)}g.computeVertexNormals();this.add(label,m,g,V(x,y,z),new THREE.Quaternion().setFromAxisAngle(Y,R()*Math.PI),V(w/2,h/2,d/2))}
 hill(snow=false,rocky=false){
  // Low irregular relief, broad footprint; no square display plinth.
  let rings=[],N=16;
  for(let [r,y] of [[3.32,0],[2.98,.24],[2.42,.65],[1.94,1.04],[.88,1.16]]){
   rings.push(Array.from({length:N},(_,i)=>{let a=i*2*Math.PI/N,rr=r*(.96+.045*Math.sin(i*2.13+.6));return [Math.cos(a)*rr,y+(y?Math.sin(i*2.3)*.07:0),Math.sin(a)*rr*.94]}))
  }
  for(let n=0;n<rings.length-1;n++)for(let i=0;i<N;i++){let j=(i+1)%N,quad=[rings[n][i],rings[n][j],rings[n+1][j],rings[n+1][i]],m=n===0?(rocky?'rockDark':'earth'):
   snow?(i%4===1?'rock':i%3===0?'snowDark':'snow'):rocky?(i%4<2?'rock':i%4===2?'grass':'rockLight'):(i%5===0?'grassDark':i%3===0?'grassLight':'grass');this.poly('Irregular hilltop',m,quad,[[0,2,1],[0,3,2]])}
  for(let i=0;i<N;i++)this.poly('Hilltop summit',snow?'snow':rocky?'rock':'grass',[rings.at(-1)[i],rings.at(-1)[(i+1)%N],[0,1.17,0]],[[0,2,1]]);
  // Bottom is capped exactly at the ground origin, no geometry below zero.
  for(let i=0;i<N;i++)this.poly('Ground contact underside','earthDark' in PALETTE?'earthDark':'earth',[rings[0][i],rings[0][(i+1)%N],[0,0,0]],[[0,1,2]]);
  for(let i=0;i<10;i++){let a=i*2*Math.PI/10+.12,r=2.45+this.random()*.30,x=Math.cos(a)*r,z=Math.sin(a)*r*.94,y=.40+this.random()*.18,m=snow?(i%3?'rock':'snowDark'):rocky?'rockLight':i%3?'grassDark':'rock';this.rock('Hill stones and earth clumps',m,x,y,z,.48+this.random()*.32,.33,.38+this.random()*.18,i+5)}
  if(snow)for(let i=0;i<7;i++){let a=i*2*Math.PI/7+.24,r=2.3;this.rock('Scattered snow drifts',i%2?'snow':'snowLight',Math.cos(a)*r,.66,Math.sin(a)*r*.91,.82,.24,.54,i+31)}
 }
 log(a,b,r,idx){
  const palette=['bark','barkDark','barkLight'];this.beam('Tall interlocked firewood',palette[idx%3],a,b,r*.98,r,9);
  const axis=b.clone().sub(a).normalize();
  for(let [p,s] of [[a,-1],[b,1]]){
   let q=p.clone().addScaledVector(axis,.014*s),q2=q.clone().addScaledVector(axis,.007*s);
   this.beam('Pale sliced log ends',idx%3===0?'cutwoodLight':idx%3===1?'cutwood':'cutwoodDark',q.clone().addScaledVector(axis,-.008*s),q.clone().addScaledVector(axis,.009*s),r*.81,r*.81,9);
   this.add('Cutwood heart grain','cutring',new THREE.RingGeometry(r*.39,r*.45,9),q2,new THREE.Quaternion().setFromUnitVectors(Z,axis.clone().multiplyScalar(s)));
  }
 }
 pile(base,x=.10,z=0){
  // A tall open stack with exposed end-grain on both facings. No roof or flame meshes.
  let index=0;
  for(let row=0;row<6;row++){
   let count=row<3?4:row<5?3:2,half=1.88-row*.115,y=base+.31+row*.52,step=.68;
   for(let n=0;n<count;n++){
    let off=(n-(count-1)/2)*step+(this.random()-.5)*.045,r=.29+this.random()*.035,t=(this.random()-.5)*.11;
    let a=row%2?V(x+off,y,z-half+t):V(x-half+t,y,z+off),b=row%2?V(x+off+(this.random()-.5)*.14,y+.025,z+half):V(x+half,y+.025,z+off+(this.random()-.5)*.14);
    this.log(a,b,r,index++)
   }
  }
  this.fire=[x,this.pileTop,z];
 }
 pennant(x,y,z,dir=1){
  this.beam('Small owner pennant pole','ironDark',V(x,y,z),V(x,y+1.45,z),.07,.055,7);
  this.rock('Small owner pennant finial','ironLight',x,y+1.48,z,.17,.19,.17,9);
  const p=[[x,y+1.37,z],[x+dir*.75,y+1.30,z+.12],[x+dir*1.12,y+1.10,z+.04],[x+dir*.72,y+.94,z+.08],[x,y+.87,z]];
  this.poly('Small blank owner pennant','HousePennant',p,[[0,1,3],[0,3,4],[1,2,3]]);
  this.bar('Pennant pale top seam','pennantTrim',V(...p[0]),V(...p[1]),.055,.035);
 }
 timber(){
  this.hill(false,false);
  // Weathered raised log platform with a recognizable open silhouette.
  for(let x of [-1,1])for(let z of [-1,1]){
   let a=V(x*1.54,.97,z*1.46),b=V(x*1.46,4.32,z*1.36);this.beam('Four tall weathered platform legs',x===z?'timber':'timberDark',a,b,.245,.217,8);
   this.bar('Decorative side braces','timberDark',V(x*1.53,1.78,z*1.44),V(x*.52,3.75,-z*.26),.18,.20);
   this.bar('Short top braces','timberLight',V(x*1.45,3.18,z*1.38),V(x*.92,4.18,z*.86),.16,.17);
   this.cylinder('Stone foot sockets','rockDark',a.x,.98,a.z,.35,.40,.22,8);
  }
  for(let z of [-1.43,1.43])this.box('Crossed underside deck timbers','timberDark',0,4.12,z,3.48,.29,.23);
  for(let x of [-1.43,1.43])this.box('Crossed underside deck timbers','timberDark',x,4.12,0,.23,.29,3.48);
  for(let i=0;i<9;i++)this.box('Broad worn platform planks',i%3?'timber':'timberLight',0,4.32,(i-4)*.41,3.92,.19,.39);
  // Painted ladder is small readable ornament, not structural engineering.
  for(let x of [-.79,.06])this.bar('Raised ladder rails','timberLight',V(x,.83,2.28),V(x,4.39,1.86),.14,.13);
  for(let y=1.20;y<4.2;y+=.40)this.bar('Visible ladder rungs','timber',V(-.80,y,2.28-(y-.83)*.118),V(.07,y,2.28-(y-.83)*.118),.11,.12);
  this.pile(4.46,.07,0);this.pennant(-1.65,4.12,1.55,-1);
 }
 wedge(label,m,r0,r1,y0,y1,a,b,n=1){
  // A single chunky visual stone block; slight segmentation reads at map scale.
  let p=[];for(let y of [y0,y1])for(let r of [r0,r1])for(let a0 of [a,b])p.push([Math.cos(a0)*r,y,Math.sin(a0)*r]);
  this.poly(label,m,p,[[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]].map(f=>f.reverse()));
 }
 stone(){
  this.hill(false,true);
  this.cylinder('Round battered masonry tower mortar core','mortar',0,2.68,0,1.52,1.79,3.34,16);
  for(let level=0;level<7;level++){
   let N=11,y0=1.06+level*.47,y1=y0+.43,r=1.84-level*.043;
   for(let i=0;i<N;i++){let a=(i+level*.5)*Math.PI*2/N;this.wedge('Individually dressed round tower stones',['ashlar','ashlarLight','ashlarDark'][(i+level*2)%3],r-.40,r,y0,y1,a+.017,a+Math.PI*2/N-.017)}
  }
  this.cylinder('Low annular tower cap','ashlarLight',0,4.38,0,1.88,1.69,.24,16);
  this.box('Dark arched tower doorway','ironDark',0,1.87,1.68,.78,1.36,.12);
  this.cylinder('Dark arched tower doorway','ironDark',0,2.54,1.70,.39,.39,.12,10); // short dark lintel shadow
  for(let x of [-.50,.50])this.box('Door jamb dressing','ashlarLight',x,1.9,1.77,.18,1.48,.21);
  this.box('Lintel dressing','ashlarLight',0,2.68,1.77,1.15,.23,.24);
  // Open iron basket with separated bars, broad circular rim and visible firewood.
  this.cylinder('Iron basket floor','ironDark',0,4.59,0,1.72,1.68,.18,16);
  for(let i=0;i<12;i++){let a=i*Math.PI/6;this.beam('Open iron basket ribs','iron',V(Math.cos(a)*1.54,4.63,Math.sin(a)*1.54),V(Math.cos(a)*1.82,5.35,Math.sin(a)*1.82),.072,.065,7)}
  this.add('Open iron basket rim','ironLight',new THREE.TorusGeometry(1.83,.085,7,24),V(0,5.34,0),new THREE.Quaternion().setFromAxisAngle(V(1,0,0),Math.PI/2));
  this.pile(4.72,.05,0);this.pennant(-1.64,4.29,1.1,-1);
 }
 cairn(){
  this.hill(true,true);
  // Broad staggered rough stones, tapered snowy steps to a dark bowl.
  for(let level=0;level<5;level++){
   let radius=2.04-level*.22,y=1.34+level*.58,N=level<2?10:8;
   this.cylinder('Rough cairn shadowed core','rockDark',0,y,0,radius-.20,radius-.13,.56,N);
   for(let i=0;i<N;i++){let a=(i+level*.4)*2*Math.PI/N,m=i%3===0?'rockLight':i%3===1?'rock':'rockDark',x=Math.cos(a)*radius*.74,z=Math.sin(a)*radius*.74;
    this.rock('Stepped cairn rough boulders',m,x,y+.015,z,1.18-level*.067,.78,.94-level*.045,i+level*16);
    if((i+level)%3!==1)this.rock('Snow lodged on ledges',i%2?'snow':'snowDark',x,y+.32,z,.75-level*.045,.22,.59-level*.035,i+level*20)
   }
  }
  this.cylinder('Cairn bowl stone foot','rockLight',0,4.10,0,1.22,1.40,.34,12);
  // Dark shallow fire bowl visual with a broad flared rim, no fuel effect.
  let profile=[[0,0],[.90,0],[1.17,.1],[1.58,.40],[1.81,.65],[1.90,.75],[1.78,.81],[1.68,.72],[1.47,.48],[.85,.19],[0,.18]].map(([x,y])=>new THREE.Vector2(x,y));
  this.add('Open fire bowl','iron',new THREE.LatheGeometry(profile,20),V(0,4.18,0));
  this.add('Bowl embossed dark rim','ironLight',new THREE.TorusGeometry(1.80,.075,7,24),V(0,4.94,0),new THREE.Quaternion().setFromAxisAngle(V(1,0,0),Math.PI/2));
  this.pile(4.67,-.05,0);this.pennant(-1.64,3.77,1.20,-1);
 }
 async write(){
  let tri=0,min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity];
  for(let b of this.groups.values()){
   const P=Float32Array.from(b.p),N=Float32Array.from(b.n),I=Uint16Array.from(b.i);if(P.length/3>65535)throw Error('mesh too large');
   const primitive=this.doc.createPrimitive().setMaterial(this.mat(b.mat)).setAttribute('POSITION',this.doc.createAccessor().setType('VEC3').setArray(P).setBuffer(this.buf)).setAttribute('NORMAL',this.doc.createAccessor().setType('VEC3').setArray(N).setBuffer(this.buf)).setIndices(this.doc.createAccessor().setType('SCALAR').setArray(I).setBuffer(this.buf));
   this.root.addChild(this.doc.createNode(b.label+' — '+b.mat).setMesh(this.doc.createMesh(b.label+' — '+b.mat).addPrimitive(primitive)));tri+=I.length/3;
   for(let k=0;k<P.length;k++)min[k%3]=Math.min(min[k%3],P[k]);for(let k=0;k<P.length;k++)max[k%3]=Math.max(max[k%3],P[k]);
  }
  await this.doc.transform(meshopt({encoder:MeshoptEncoder,level:'medium'}));
  this.scene.addChild(this.doc.createNode('Fire').setTranslation(this.fire).setExtras({description:'Empty marker at the centre of the unlit woodpile top'}));
  const filename=path.join(out,'beacon-'+this.name+'.glb');await io.write(filename,this.doc);
  console.log(JSON.stringify({name:this.name,triangles:tri,bytes:fs.statSync(filename).size,min,max,fire:this.doc.getRoot().listNodes().find(n=>n.getName()==='Fire').getTranslation()}));
 }
}
for(let [name,seed] of [['timber',963],['stone',745],['cairn',283]]){let b=new Beacon(name,seed);b[name]();await b.write()}

// Runs inside a headless browser: photographs one figure in five directions and packs the pictures into one sheet.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {toCreasedNormals} from 'three/addons/utils/BufferGeometryUtils.js';
import {SECOND,battleRig,robe,showGear,showLook,showVet,takeArms} from './moves.js';
import {creatureRig} from './creature.js';
import {applyTownSmallLayout} from './town-layouts.mjs';

export let PPM=52;export const ALL_DIRS=[0,45,90,135,180],CHEER_DIRS=[0,40],WALK=8,ATTACK=[.18,.34,.5,.62,.78,.92],FALL=[0,.22,.45,.68,.84,1],SS=2.5;
// The battlefield draws depth at .6 of width, so the camera looks down at asin(.6).
const TILT=Math.asin(.6);
let renderer,scene,camera,px,sun;
// A giant with a raised weapon needs a bigger picture than a dwarf.
function room(metres){px=Math.ceil(metres*PPM/8)*8;renderer.setSize(px*SS,px*SS,false);let R=px/PPM/2;Object.assign(camera,{left:-R,right:R,top:R,bottom:-R});camera.updateProjectionMatrix();camera.updateMatrixWorld()}
function setup(){renderer=new THREE.WebGLRenderer({alpha:true,antialias:false,preserveDrawingBuffer:true});renderer.setClearColor(0,0);renderer.setPixelRatio(1);renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.0;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFShadowMap;
 scene=new THREE.Scene();let pm=new THREE.PMREMGenerator(renderer);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.42;
 camera=new THREE.OrthographicCamera(-1,1,1,-1,.1,60);camera.position.set(0,20*Math.sin(TILT)+.7,20*Math.cos(TILT));camera.lookAt(0,.7,0);camera.updateMatrixWorld();
 sun=new THREE.DirectionalLight(0xffedd2,3.6);sun.position.set(-6,8,4.5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-3.4,right:3.4,top:3.4,bottom:-3.4,near:1,far:24});sun.shadow.normalBias=.012;sun.shadow.bias=-.0004;
 let rim=new THREE.DirectionalLight(0xcfe0ff,1.5);rim.position.set(4,5,-7);scene.add(sun,rim,new THREE.HemisphereLight(0xcfdcf0,0x5b4a3a,.85))}
function lowest(o){let low=Infinity,v=new THREE.Vector3();o.traverse(m=>{if(!m.isMesh||!shown(m))return;if(m.isSkinnedMesh)m.skeleton.update();let n=m.geometry.attributes.position.count,step=Math.max(1,Math.floor(n/260));for(let i=0;i<n;i+=step){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);if(v.y<low)low=v.y}});return low}
function shown(m){for(let o=m;o;o=o.parent)if(!o.visible)return false;return true}
function dispose(o){o.traverse(m=>{m.geometry?.dispose();for(let mat of [].concat(m.material||[])){for(let t of Object.values(mat))if(t?.isTexture)t.dispose();mat.dispose()}})}
// Matches the painted soldiers: richer colour, firm contrast, but the deepest shadows never close up into a black hole at 50 pixels tall.
function lift(img,rich=1.32){let d=img.data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;let c=[d[i],d[i+1],d[i+2]].map(v=>{v/=255;v+=.12*(1-v)**5;return v+.16*(v*v*(3-2*v)-v)}),y=.3*c[0]+.59*c[1]+.11*c[2];for(let k=0;k<3;k++)d[i+k]=Math.max(0,Math.min(255,Math.round(255*(y+(c[k]-y)*rich))))}return img}
// A thin dark edge, as the painted soldiers have, keeps him clear of grass, snow and his neighbours.
function edge(img){let D=img.data,n=px*px,a=new Uint8Array(n);for(let i=0;i<n;i++)a[i]=D[i*4+3];for(let i=0;i<n;i++){let x=i%px;if(a[i]>235||x<1||x>px-2||i<px||i>=n-px)continue;let m=Math.max(a[i-1],a[i+1],a[i-px],a[i+px]);m=Math.max(m,.7*Math.max(a[i-px-1],a[i-px+1],a[i+px-1],a[i+px+1]));let o=.8*m,t=a[i]+o*(1-a[i]/255);if(t<8)continue;let k=a[i]/t;D[i*4]=D[i*4]*k+26*(1-k);D[i*4+1]=D[i*4+1]*k+20*(1-k);D[i*4+2]=D[i*4+2]*k+24*(1-k);D[i*4+3]=t}return img}
// Drops loose specks: a few models have a stray scrap floating away from the body, which would show as dirt on the field.
function tidy(img,least=.02){let D=img.data,n=px*px,id=new Int32Array(n),sizes=[0],stack=[];for(let s=0;s<n;s++){if(id[s]||D[s*4+3]<=10)continue;let k=sizes.length,c=0;id[s]=k;stack.push(s);while(stack.length){let i=stack.pop();c++;let x=i%px;for(let j of [x?i-1:-1,x<px-1?i+1:-1,i-px,i+px,x?i-px-1:-1,x<px-1?i-px+1:-1,x?i+px-1:-1,x<px-1?i+px+1:-1])if(j>=0&&j<n&&!id[j]&&D[j*4+3]>10){id[j]=k;stack.push(j)}}sizes.push(c)}
 let most=Math.max(...sizes);for(let i=0;i<n;i++)if(!id[i]||sizes[id[i]]<most*least)D[i*4+3]=0;return img}
// The game stretches the house colour mask over the sheet, so the close-up sheets keep theirs at half size.
function half(s){let h=document.createElement('canvas');h.width=s.width/2;h.height=Math.ceil(s.height/2);h.getContext('2d').drawImage(s,0,0,h.width,h.height);return h}
export async function bake(fig){if(!renderer)setup();PPM=fig.ppm||52;let DIRS=fig.cheer?CHEER_DIRS:ALL_DIRS;renderer.toneMappingExposure=1;
 let gltf=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.file),o=gltf.scene,turn=new THREE.Group();turn.add(o);scene.add(turn);
 if(fig.weapon)o.traverse(n=>{let m=/^Weapon([A-Z][a-z]+)/.exec(n.name||'');if(m)n.visible=m[1].toLowerCase()===fig.weapon});
 if(fig.robe)robe(o);
 if(fig.tier!=null)o.traverse(n=>{let m=/^Tier(\d)/.exec(n.name||'');if(m)n.visible=+m[1]===fig.tier});
 showGear(o,fig.gear);let vet=showVet(o,false);if(fig.vet&&!vet)throw Error(fig.id+' has nothing for a named troop');let helmets=false;o.traverse(n=>{if(/Look\d[ _]+Vet[ _]/.test(n.name||''))helmets=true});let looks=showLook(o,0)&&fig.looks!==false&&(!fig.vet||helmets)?4:0;
 // A prisoner has thrown everything down.
 if(fig.style==='captive')o.traverse(m=>{if(m.isMesh&&!/^hair/i.test(m.name)&&/shield|buckler|boss|rim|strap|rivet|pin|spear|sword|scabbard|headwear|quiver|weapon|haft|blade|shaft|spear|helm/i.test(m.name||'')&&!/boot/i.test(m.name))m.visible=false});
 o.updateMatrixWorld(true);if(fig.scale)o.scale.setScalar(fig.scale);else if(fig.height){let b=new THREE.Box3().setFromObject(o);o.scale.setScalar(fig.height/(b.max.y-b.min.y))}
 // His size comes from the whole figure as he was, so a longer weapon can't shrink him.
 if(fig.arms)takeArms(o,(await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.arms)).scene,fig.hide,fig.haft);
 let beast=null,clip=n=>{let c=gltf.animations.find(a=>a.name===n);if(!c)throw Error(fig.id+' has no '+n+' clip');return c},mixer=new THREE.AnimationMixer(o),play=(n,t)=>{beast?.rest();mixer.stopAllAction();mixer.clipAction(clip(n)).play();mixer.setTime(t)};
 let own=fig.style==='own',shots=[],still=()=>play('Idle',.02*clip('Idle').duration);still();o.updateMatrixWorld(true);o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.frustumCulled=false}});let headBone=null;o.traverse(b=>{if(b.isBone&&b.name==='Head')headBone=b});let headTop=(headBone?headBone.getWorldPosition(new THREE.Vector3()).y-lowest(o):1.6)+.34;room(fig.room||(headTop>2.35||own?7.2:5.2));beast=fig.creature?creatureRig(o,still):null;let act=(m,t)=>()=>{mixer.stopAllAction();beast.pose(m,t)},rig=own?null:battleRig(o,{style:fig.style,two:fig.style==='chop'}),arms=!fig.id.startsWith('lord-'),hand=()=>{mixer.stopAllAction();rig.rest()};
 // The victory scene needs only a few pictures of him: standing with his weapon lifted, seen from the front and a little from the side.
 if(fig.cheer)for(let k of [0,.35,.7,1])shots.push(['cheer',own?()=>play('Idle',clip('Idle').duration*k*.96):()=>{hand();rig.pose('cheer',k)}]);
 // The other moves (BATTLE_LOOKS.md, L10): a second swing where the style has one, one of the two other falls, and the block.
 else if(fig.second){let mv=SECOND[fig.style],falls=fig.falls;if(beast)for(let t of ATTACK)shots.push(['attack2',act(fig.breath?'breath2':'pounce',t)]);else if(own?gltf.animations.some(a=>a.name==='Attack2'):mv)for(let t of ATTACK)shots.push(['attack2',own?()=>play('Attack2',clip('Attack2').duration*Math.min(.99,t)):()=>{hand();rig.pose(mv,t)}]);
  if(beast){for(let t of FALL.slice(1))shots.push(['fall2',act('sink',t)]);shots.push(['block',act('guard',1)])}else if(!own||gltf.animations.some(a=>a.name==='Death2'))for(let t of FALL.slice(1))shots.push(['fall2',own?()=>play('Death2',clip('Death2').duration*Math.min(.995,.1+t*.9)):()=>{hand();rig.pose(falls,t)}]);
  if(!own)shots.push(['block',()=>{hand();rig.pose('block',1)}]);if(!shots.length){scene.remove(turn);dispose(o);return null}}else{
 for(let k=0;k<2;k++)shots.push(['idle',()=>{play('Idle',clip('Idle').duration*(k?.52:.02));rig?.carry(k*.25,arms)}]);
 for(let k=0;k<WALK;k++)shots.push(['walk',()=>{play('Walk',clip('Walk').duration*(k+.01)/WALK);rig?.carry(k/WALK,arms)}]);
 if(!fig.walker){if(fig.style==='captive'){for(let k=0;k<2;k++)shots[k]=['idle',()=>{hand();rig.pose('kneel',k?.94:1)}];for(let t of [.05,.45,.8])shots.push(['fall',()=>{hand();rig.pose('kneel',t)}])}
 else for(let t of ATTACK)shots.push(['attack',fig.breath?act('breath',t):own?()=>play('Attack',clip('Attack').duration*Math.min(.99,t)):()=>{hand();rig.pose(fig.style,t)}]);
 if(fig.style!=='captive')shots.push(['hit',own?()=>play('Hit',clip('Hit').duration*.4):()=>{hand();rig.pose('hit',.4)}]);
 if(fig.style!=='captive')for(let t of FALL)shots.push(['fall',own?()=>play('Death',clip('Death').duration*Math.min(.995,.1+t*.9)):()=>{hand();rig.pose('fallBack',t)}]);}}
 let cv=document.createElement('canvas');cv.width=cv.height=px;let g=cv.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';let cells=[],heads=Array.from({length:looks},()=>[]),origin=new THREE.Vector3().project(camera),ox=(origin.x*.5+.5)*px,oy=(.5-origin.y*.5)*px;
 let mats=[];o.traverse(m=>{if(m.isMesh)mats.push(m)});let snap=(flatly,box)=>{renderer.shadowMap.autoUpdate=!flatly;if(box){renderer.clear();renderer.setScissor(...box);renderer.setScissorTest(true)}renderer.render(scene,camera);renderer.setScissorTest(false);renderer.shadowMap.autoUpdate=true;g.clearRect(0,0,px,px);g.drawImage(renderer.domElement,0,0,px,px);return g.getImageData(0,0,px,px)};
 let white=new THREE.MeshBasicMaterial({color:0xffffff,side:THREE.DoubleSide,toneMapped:false}),black=new THREE.MeshBasicMaterial({color:0,side:THREE.DoubleSide,toneMapped:false}),isHouse=m=>/^House/.test(m?.name||'');
 // The troops with four heads are photographed in parts: the body once, with whatever the head hides painted in, and each head by itself, cut where shield, arm or
 // collar stands in front of it. The game lays one head over the body, so four faces cost little more than one.
 let flat=c=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,toneMapped:false}),code=[0,0xff0000,0x00ff00,0xffff00].map(flat),ghost=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:THREE.DoubleSide});
 let headMesh=new Set(mats.filter(m=>{for(let q=m;q;q=q.parent)if(/^(?:Tier\d[ _]+)?Look\d/.test(q.name||''))return true;return false})),swap=(f,flatly,box)=>{let keep=mats.map(m=>m.material);mats.forEach(m=>{m.material=f(m)});let out=snap(flatly,box);mats.forEach((m,i)=>{m.material=keep[i]});return out};
 // One picture says two things: red where the house colour goes, green where the head is seen.
 let coded=(bare,box)=>swap(m=>{let on=headMesh.has(m);if(on&&bare)return ghost;let pick=x=>code[(isHouse(x)?1:0)+(on?2:0)];return Array.isArray(m.material)?m.material.map(pick):pick(m.material)},true,box),grey=C=>{let q=new ImageData(new Uint8ClampedArray(C.data),px,px),D=q.data;for(let i=0;i<D.length;i+=4)D[i+1]=D[i+2]=D[i];return q};
 let cover=C=>{let D=C.data,n=px*px,h=new Float32Array(n);for(let i=0;i<n;i++)if(D[i*4+3]>=30)h[i]=D[i*4+1]/255;for(let i=px+1;i<n-px-1;i++)if(D[i*4+3]<30){let v=0,w=0;for(let j of [i-1,i+1,i-px,i+px,i-px-1,i-px+1,i+px-1,i+px+1]){let a=D[j*4+3];if(a>=30){v+=D[j*4+1]/255*a;w+=a}}if(w)h[i]=v/w>.5?1:0}return h};
 let bounds=img=>{let x0=px,y0=px,x1=-1,y1=-1,D=img.data;for(let y=0;y<px;y++)for(let x=0;x<px;x++)if(D[(y*px+x)*4+3]>10){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}return x1<0?{x0:0,y0:0,w:0,h:0}:{x0,y0,w:x1-x0+1,h:y1-y0+1}};
 // Only the square around his head is worth the work for the other three. Each head casts its own shadow, or the first one's helmet darkens the rest.
 let near=()=>{let c=headBone.getWorldPosition(new THREE.Vector3()).project(camera),R=.62*PPM*SS,size=px*SS,x=Math.max(0,(c.x*.5+.5)*size-R),y=Math.max(0,(c.y*.5+.5)*size-R);return [x,y,Math.min(size-x,R*2),Math.min(size-y,R*2)].map(Math.round)};
 let parts=(img,move,d)=>{let full=img,h0=null,m0=null,box=near();for(let k=0;k<looks;k++){if(k){showLook(o,k);full=edge(lift(snap(false,box),fig.rich))}let C=coded(false,k?box:null),h=cover(C),part=new ImageData(new Uint8ClampedArray(full.data),px,px);if(!k){h0=h;m0=grey(C)}for(let i=0;i<h.length;i++)part.data[i*4+3]*=h[i];heads[k].push({move,d,...bounds(part),img:part,mask:k?grey(C):new ImageData(new Uint8ClampedArray(m0.data),px,px)})}showLook(o,0);if(fig.vet)return null;
  let bare=edge(tidy(lift(swap(m=>headMesh.has(m)?ghost:m.material),fig.rich))),bm=grey(coded(true)),out=new ImageData(new Uint8ClampedArray(img.data),px,px);
  for(let i=0;i<h0.length;i++)if(h0[i]>.02)for(let j=0;j<4;j++){out.data[i*4+j]=bare.data[i*4+j];m0.data[i*4+j]=bm.data[i*4+j]}return [out,m0]};
 // What a named troop wears over the rest: he is photographed without it and with it, and only what differs is kept. The game lays that over his body, under his head.
 let worn=d=>{let body=()=>edge(tidy(lift(headMesh.size?swap(m=>headMesh.has(m)?ghost:m.material):snap(),fig.rich)));showVet(o,false);let a=body().data,was=fig.mask?coded(true).data:null;showVet(o,true);let img=body(),b=img.data,mask=fig.mask?grey(coded(true)):null,n=px*px,on=new Uint8Array(n),keep=new Uint8Array(n);
  for(let i=0;i<n;i++){let j=i*4,A=a[j+3],B=b[j+3];if(B>8&&(Math.abs(A-B)>14||Math.abs(a[j]-b[j])+Math.abs(a[j+1]-b[j+1])+Math.abs(a[j+2]-b[j+2])>42||mask&&Math.abs(was[j]-mask.data[j])>60))on[i]=1}
  for(let i=px+1;i<n-px-1;i++){let c=on[i-1]+on[i+1]+on[i-px]+on[i+px]+on[i-px-1]+on[i-px+1]+on[i+px-1]+on[i+px+1];keep[i]=on[i]?(c>1?1:0):(c>4?1:0)}
  for(let i=0;i<n;i++)if(!keep[i])b[i*4+3]=0;
  // A finer helmet comes with his head: the four of them are kept as for the ordinary troop, and take the place of those.
  if(looks)parts(edge(tidy(lift(snap(),fig.rich))),d[0],d[1]);showVet(o,false);return [img,mask]};
 for(let [move,set] of shots){turn.position.y=0;turn.rotation.y=0;set();turn.updateMatrixWorld(true);turn.position.y=-lowest(o);
  for(let d=0;d<DIRS.length;d++){turn.rotation.y=DIRS[d]*Math.PI/180;turn.updateMatrixWorld(true);
   if(fig.vet){let [img,mask]=worn([move,DIRS[d]]);cells.push({move,d,...bounds(img),img,mask});continue}
   let img=edge(tidy(lift(snap(),fig.rich))),mask=null;
   if(looks)[img,mask]=parts(img,move,DIRS[d]);else if(fig.mask){let keep=mats.map(m=>m.material);mats.forEach(m=>{m.material=Array.isArray(m.material)?m.material.map(x=>isHouse(x)?white:black):isHouse(m.material)?white:black});let env=scene.environment;mask=snap(true);mats.forEach((m,i)=>{m.material=keep[i]});scene.environment=env}
   let x0=px,y0=px,x1=-1,y1=-1,D=img.data;for(let y=0;y<px;y++)for(let x=0;x<px;x++)if(D[(y*px+x)*4+3]>10){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
   if(x1<0)throw Error(fig.id+' draws nothing in '+move);if(!x0||!y0||x1===px-1||y1===px-1)console.log('EDGE '+fig.id+' '+move+' '+DIRS[d]);
   cells.push({move,d,x0,y0,w:x1-x0+1,h:y1-y0+1,img,mask})}}
 scene.remove(turn);dispose(o);
 if(!cells.some(c=>c.w))throw Error(fig.id+' draws nothing');
 // Pack by height into rows; frames keep their order in the .json.
 let W=1024*Math.ceil(PPM/52),pack=cells=>{let order=cells.map((c,i)=>i).sort((a,b)=>cells[b].h-cells[a].h),x=0,y=0,row=0;for(let i of order){let c=cells[i];if(x+c.w+1>W){x=0;y+=row+1;row=0}c.x=x;c.y=y;x+=c.w+1;row=Math.max(row,c.h)}return y+row},H=pack(cells);
 let sheet=(pick,list=cells,tall=H)=>{let s=document.createElement('canvas');s.width=W;s.height=tall;let q=s.getContext('2d');for(let c of list){if(!c.w)continue;let part=document.createElement('canvas');part.width=c.w;part.height=c.h;part.getContext('2d').putImageData(pick(c),-c.x0,-c.y0);q.drawImage(part,c.x,c.y)}return s};
 let toB64=(s,q)=>new Promise(r=>s.toBlob(b=>{let f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)},'image/webp',q));
 let moves={};cells.forEach((c,i)=>{(moves[c.move]??=[i/DIRS.length,0])[1]++});for(let m in moves)moves[m][1]/=DIRS.length;
 let tall=headTop*Math.cos(TILT)*PPM;
 let spot=c=>c.w?[c.x,c.y,c.w,c.h,Math.round(ox-c.x0),Math.round(oy-c.y0)]:0,all=heads.flat(),HH=looks?pack(all):0;
 return {...(looks?{heads:await toB64(sheet(c=>c.img,all,HH),fig.quality||.84),headsMask:await toB64(half(sheet(c=>c.mask,all,HH)),.7)}:{}),json:{v:1,ppm:PPM,...(looks?{heads:heads.map(l=>l.map(spot))}:{}),dirs:DIRS.length,w:W,h:H,tall:Math.round(tall),moves,frames:cells.map(fig.vet?spot:c=>[c.x,c.y,c.w,c.h,Math.round(ox-c.x0),Math.round(oy-c.y0)])},image:await toB64(sheet(c=>c.img),fig.quality||.84),mask:fig.mask?await toB64(fig.halfMask?half(sheet(c=>c.mask)):sheet(c=>c.mask),.7):null}}
// The models' rocks are smooth and pale. Weathered blotches, grit and a few hairline cracks make them read as stone.
function stony(img){let D=img.data,R=(i,j)=>{let v=Math.sin(i*127.1+j*311.7)*43758.5;return v-Math.floor(v)},N=(x,y)=>{let i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (R(i,j)*(1-a)+R(i+1,j)*a)*(1-b)+(R(i,j+1)*(1-a)+R(i+1,j+1)*a)*b};
 for(let y=0;y<px;y++)for(let x=0;x<px;x++){let i=(y*px+x)*4;if(!D[i+3])continue;let u=x/PPM,v=y/PPM,big=N(u*3.1+9,v*3.7),mid=N(u*9,v*11+4),fine=N(u*31,v*31+7),k=.74+big*.2+mid*.16+fine*.16,c=Math.abs(N(u*4.3+30+mid*.35,v*5.1+2)-.5);if(c<.015&&big>.46)k*=.7+c*18;let lit=(D[i]+D[i+1]+D[i+2])/3,moss=Math.max(0,Math.min(1,(big+mid*.5-.86)*4))*(lit>120?.38:.2);let q=[D[i]*k,D[i+1]*k*.985,D[i+2]*k*.95],m=[96*k,106*k,62*k];for(let j=0;j<3;j++)D[i+j]=Math.max(0,Math.min(255,q[j]+(m[j]-q[j])*moss))}}
// The models' leaves are smooth clumps. Many small dabs in the clump's own light and shade make them read as leaves, like the painted ground.
function leafy(img,mask,g){let M=mask.data,D=img.data,at=[];for(let i=0;i<px*px;i++)if(M[i*4+1]>128&&D[i*4+3]>128)at.push(i);if(!at.length)return [img,mask];let seed=7,rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647},R=PPM*.13,dabs=[];
 for(let k=0;k<at.length/(R*1.1);k++){let i=at[Math.floor(rnd()*at.length)],q=.74+rnd()*.5;dabs.push([i%px+(rnd()-.5)*R,Math.floor(i/px)+(rnd()-.5)*R,R*(.7+rnd()*.7),rnd()*3.1,[0,1,2].map(c=>Math.min(255,Math.round(D[i*4+c]*q)))])}
 let paint=(d,c)=>{g.putImageData(d,0,0);for(let [x,y,r,a,col] of dabs){g.fillStyle=c||'rgb('+col.join(',')+')';g.beginPath();g.ellipse(x,y,r,r*.55,a,0,6.3);g.fill()}return g.getImageData(0,0,px,px)};return [paint(img),paint(mask,'#0f0')]}
// Buildings, trees and engines stand still: one picture for each view, all views of a set on one sheet. The mask says what the game may recolour:
// red for the owner's colour (materials named House...), green for leaves (Leaf...).
export async function bakeStill(set){if(!renderer)setup();PPM=set.ppm;let cells=[];
 for(let fig of set.files){let gltf=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.file),o=gltf.scene,turn=new THREE.Group();if(fig.layout){let fit=applyTownSmallLayout(o,THREE,fig.layout);console.log('EDGE CHECK '+fig.id+' '+JSON.stringify(fit))}turn.add(o);scene.add(turn);o.updateMatrixWorld(true);renderer.toneMappingExposure=fig.expose||set.expose||1;
  // Buildings have flat faces. Normals smoothed across a ridge turned half a roof black, and some castles carry roof strips longer than the roof they lie on.
  if(/^(castle|town|keep)-/.test(set.id))o.traverse(m=>{if(!m.isMesh)return;if(/^S1.RoofShade/.test(m.name)){m.visible=false;return}m.geometry=toCreasedNormals(m.geometry,.7)});
  // The strip along the ridge is as long as the eaves too: cut it to the ridge of a hipped roof.
  if(/^(castle|keep)-/.test(set.id)){let roof,trim;o.updateMatrixWorld(true);o.traverse(m=>{if(m.isMesh&&/^S1.Roof(?!Shade)/.test(m.name))roof=m;if(m.isMesh&&/^S1.Trim/.test(m.name))trim=m});
   if(roof&&trim){const at=(m,f)=>{const p=m.geometry.attributes.position,v=new THREE.Vector3();for(let i=0;i<p.count;i++)f(v.fromBufferAttribute(p,i).applyMatrix4(m.matrixWorld),i,p)};
    let top=-1e9,lo=1e9,hi=-1e9;at(roof,v=>top=Math.max(top,v.y));at(roof,v=>{if(v.y>top-.02){lo=Math.min(lo,v.x);hi=Math.max(hi,v.x)}});
    if(hi-lo>.5){const g=trim.geometry=trim.geometry.clone(),q=g.attributes.position,F=new THREE.BufferAttribute(new Float32Array(q.count*3),3),back=trim.matrixWorld.clone().invert();at(trim,(v,i)=>{if(v.y>top-.12)v.x=Math.min(hi+.1,Math.max(lo-.1,v.x));v.applyMatrix4(back);F.setXYZ(i,v.x,v.y,v.z)});g.setAttribute('position',F)}}}
  let b=new THREE.Box3().setFromObject(o),R=Math.max(b.max.x-b.min.x,b.max.z-b.min.z,1)*.75+(b.max.y-b.min.y)*.45+.4,mid=(b.max.y+Math.min(0,b.min.y))*.42;
  px=Math.ceil(R*2*PPM/8)*8;let ss=Math.min(SS,3000/px);renderer.setSize(Math.round(px*ss),Math.round(px*ss),false);{let T=fig.level?.001:TILT;camera.position.set(0,90*Math.sin(T)+mid,90*Math.cos(T))}camera.lookAt(0,mid,0);let r=px/PPM/2;Object.assign(camera,{left:-r,right:r,top:r,bottom:-r,near:1,far:220});camera.updateProjectionMatrix();camera.updateMatrixWorld();
  sun.position.set(-54,72,40);Object.assign(sun.shadow.camera,{left:-R,right:R,top:R,bottom:-R,near:10,far:190});sun.shadow.mapSize.set(2048,2048);sun.shadow.normalBias=R*.0035;sun.shadow.camera.updateProjectionMatrix();sun.shadow.map?.dispose();sun.shadow.map=null;
  let cv=document.createElement('canvas');cv.width=cv.height=px;let g=cv.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';let origin=new THREE.Vector3().project(camera),ox=(origin.x*.5+.5)*px,oy=(.5-origin.y*.5)*px,mats=[];o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;mats.push(m)}});
  let snap=()=>{renderer.render(scene,camera);g.clearRect(0,0,px,px);g.drawImage(renderer.domElement,0,0,px,px);return g.getImageData(0,0,px,px)},flat=c=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,toneMapped:false}),red=flat(0xff0000),green=flat(0x00ff00),blue=flat(0x0000ff),black=flat(0),paint=m=>/^House/.test(m?.name||'')?red:(/^field-(town|nature)$/.test(set.id)?/^(Leaf|Grass)/:/^Leaf/).test(m?.name||'')?green:set.id==='field-town'&&/^Roof/.test(m?.name||'')?blue:black,mixer=new THREE.AnimationMixer(o);
  const civic=fig.views.some(v=>v.civicHide||v.civicSlot!=null||v.civicOccluder!=null),flags=new Map(),nativeFull=new Map(),association=gltf.parser.associations;
  if(civic)o.traverse(n=>flags.set(n,n.visible));
  const isNode=(m,k)=>{for(let q=m;q&&q!==o;q=q.parent)if(association.get(q)?.nodes===k)return true;return false};
  const imageCopy=d=>new ImageData(new Uint8ClampedArray(d.data),px,px);
  const normalPair=()=>{let img=tidy(lift(snap(),set.rich||1.15),.0008),keep=mats.map(m=>m.material);mats.forEach(m=>{m.material=Array.isArray(m.material)?m.material.map(paint):paint(m.material)});let mask=snap();mats.forEach((m,i)=>{m.material=keep[i]});[img,mask]=leafy(img,mask,g);if(/^rock-/.test(fig.id))stony(img);edge(img);return [img,mask]};
  for(let v of fig.views){if(civic)o.traverse(n=>n.visible=flags.get(n));turn.rotation.y=(v.turn||0)*Math.PI/180;if(v.stage)o.traverse(n=>{let m=/^Stage(\d)/.exec(n.name||'');if(m)n.visible=+m[1]<=v.stage});if(v.civicTier)o.traverse(n=>{let m=/^CivicTier(\d)$/.exec(n.name||'');if(m){n.visible=+m[1]===v.civicTier;n.scale.set(v.civicCompact?.62:1,1,v.civicCompact?.62:1);for(let part of n.children){if(!part.isMesh)continue;let animal=/(?:horse|horseDark|mane|donkey|donkeyMuzzle)(?:_[0-9]+)?$/.test(part.name);part.scale.y=v.civicCompact&&animal?.62:1; // Keep horse and donkey proportions while narrowing masonry.
 if(v.civicCompact&&/^armory-wood(?:_[0-9]+)?$/.test(part.name)&&!part.userData.civicCompactPack){part.geometry=part.geometry.clone();let p=part.geometry.attributes.position;for(let k=0;k<p.count;k++){let x=p.getX(k),z=p.getZ(k),y=p.getY(k);if(x>.70&&x<1.17&&z>1.08&&z<1.76&&y>.39&&y<.72)p.setY(k,y*.62)}p.needsUpdate=true;part.userData.civicCompactPack=true;}
}}});
   if(v.clip){let c=gltf.animations.find(a=>a.name===v.clip);if(!c)throw Error(fig.id+' has no '+v.clip+' clip');mixer.stopAllAction();mixer.clipAction(c).play();mixer.setTime(c.duration*Math.min(.995,v.at))}
   if(v.civicHide){let hide=new Set(v.civicHide);o.traverse(n=>{if(hide.has(association.get(n)?.nodes))n.visible=false})}
   turn.updateMatrixWorld(true);let img,mask;
   if(v.civicSlot!=null){
    // The exact original pixels, with the native castle's actual depth/shading: mask
    // only the chosen decorative node. The uncropped scene stays identical for every layer.
    let key=v.stage+'|'+v.turn,pair=nativeFull.get(key);if(!pair){pair=normalPair();nativeFull.set(key,pair)}
    [img,mask]=pair.map(imageCopy);let keep=mats.map(m=>m.material);
    mats.forEach(m=>{let c=isNode(m,v.civicSlot)?red:black;m.material=Array.isArray(m.material)?m.material.map(()=>c):c});
    let selected=snap().data;mats.forEach((m,i)=>m.material=keep[i]);
    for(let i=0;i<img.data.length;i+=4){let a=Math.round(selected[i]*selected[i+3]/255);img.data[i+3]=Math.min(img.data[i+3],a);mask.data[i+3]=Math.min(mask.data[i+3],a)}
   }else if(v.civicOccluder!=null){
    // Keep only original structure in front of the far edge of this cell in
    // horizontal camera depth. This small alpha cutout can mask an upright
    // native donor sprite without concealing the entire courtyard.
    let keep=mats.map(m=>m.material),clipping=renderer.localClippingEnabled,mat=new THREE.MeshBasicMaterial({color:0xffffff,toneMapped:false,side:THREE.DoubleSide,clippingPlanes:[new THREE.Plane(new THREE.Vector3(0,0,1),-v.civicOccluder)]});
    renderer.localClippingEnabled=true;mats.forEach(m=>{m.material=Array.isArray(m.material)?m.material.map(()=>mat):mat});img=snap();mats.forEach((m,i)=>m.material=keep[i]);renderer.localClippingEnabled=clipping;mat.dispose();
    let [l,t,r,b]=v.civicScreen.map(q=>q*PPM);l+=ox-2;r+=ox+2;t+=oy-2;b+=oy+2;
    let D=img.data,M=new Uint8ClampedArray(D.length);for(let y=0;y<px;y++)for(let x=0;x<px;x++){let i=(y*px+x)*4;if(x<l||x>r||y<t||y>b)D[i+3]=0;M[i+3]=D[i+3]}mask=new ImageData(M,px,px);
   }else [img,mask]=normalPair();
   let x0=px,y0=px,x1=-1,y1=-1,D=img.data;for(let y=0;y<px;y++)for(let x=0;x<px;x++)if(D[(y*px+x)*4+3]>10){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
   if(x1<0){if(civic){x0=x1=Math.round(ox);y0=y1=Math.round(oy)}else throw Error(fig.id+' draws nothing')}if(!x0||!y0||x1===px-1||y1===px-1)console.log('EDGE '+fig.id+' '+v.name);cells.push({name:v.name,x0,y0,w:x1-x0+1,h:y1-y0+1,img,mask,ox,oy})}
  scene.remove(turn);dispose(o)}
 let order=cells.map((c,i)=>i).sort((a,b)=>cells[b].h-cells[a].h),W=Math.max(set.width||1024,...cells.map(c=>c.w)),x=0,y=0,row=0;for(let i of order){let c=cells[i];if(x+c.w>W){x=0;y+=row+1;row=0}c.x=x;c.y=y;x+=c.w+1;row=Math.max(row,c.h)}let H=y+row;
 let sheet=(pick)=>{let s=document.createElement('canvas');s.width=W;s.height=H;let q=s.getContext('2d');for(let c of cells){let part=document.createElement('canvas');part.width=c.w;part.height=c.h;part.getContext('2d').putImageData(pick(c),-c.x0,-c.y0);q.drawImage(part,c.x,c.y)}return s},toB64=(s,q)=>new Promise(r=>s.toBlob(b=>{let f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)},'image/webp',q));
 return {json:{v:1,ppm:PPM,w:W,h:H,pics:Object.fromEntries(cells.map(c=>[c.name,[c.x,c.y,c.w,c.h,Math.round(c.ox-c.x0),Math.round(c.oy-c.y0)]]))},image:await toB64(sheet(c=>c.img),.86),mask:await toB64(sheet(c=>c.mask),.7)}}
// Portraits of named troops: head and shoulders of each figure, a little from the side, at eye level. Same mask and same .json as the still pictures.
export async function bakeFaces(set){if(!renderer)setup();PPM=set.ppm;let cells=[],N=set.size;
 for(let fig of set.files){let gltf=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.file),o=gltf.scene,turn=new THREE.Group();turn.add(o);scene.add(turn);renderer.toneMappingExposure=set.expose||1.04;
  if(fig.tier!=null)o.traverse(n=>{let m=/^Tier(\d)/.exec(n.name||'');if(m)n.visible=+m[1]===fig.tier});let rig=fig.own?null:battleRig(o,{style:'slash'}),mixer=new THREE.AnimationMixer(o),idle=gltf.animations.find(a=>a.name==='Idle');mixer.clipAction(idle).play();mixer.setTime(.02);rig?.carry(0,true);let head=null,mats=[];o.traverse(m=>{if(m.isBone&&m.name==='Head')head=m;if(m.isMesh){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;mats.push(m)}});
  // His hands are out of the picture, and so is what they hold.
  let named=m=>{let t='';for(let q=m;q&&q!==o;q=q.parent)if(!q.isBone)t+=' '+(q.name||'');return t},held=m=>{for(let q=m.parent;q&&q!==o;q=q.parent)if(q.isBone)return /Hand|ForeArm/i.test(q.name);return false};for(let m of mats)if(!/Vet[ _]|Look\d/.test(named(m))&&(held(m)&&/shield|buckler|boss|rim|strap|rivet|sword|spear|haft|blade|shaft|bow|string|staff|crystal|axe|mace|lance|weapon|grip|pommel|guard|flange|spike|pike/i.test(named(m))||/^(?:Tier\d[ _])?(?:No)?Gear/.test(named(m).trim())))m.visible=false;
  px=N;renderer.setSize(N*SS,N*SS,false);showVet(o,true);
  for(let v of fig.views){showLook(o,v.look||0);turn.rotation.y=0;turn.position.set(0,0,0);turn.updateMatrixWorld(true);let h=head.getWorldPosition(new THREE.Vector3());turn.position.set(-h.x,0,-h.z);turn.rotation.y=0;turn.updateMatrixWorld(true);
   turn.rotation.y=(v.turn??-24)*Math.PI/180;turn.position.set(0,0,0);turn.updateMatrixWorld(true);h=head.getWorldPosition(new THREE.Vector3());let R=v.R||.3,y=h.y+(v.up??-.045),T=.16;Object.assign(camera,{left:-R,right:R,top:R,bottom:-R,near:.1,far:60});camera.position.set(h.x,20*Math.sin(T)+y,h.z+20*Math.cos(T));camera.lookAt(h.x,y,h.z);camera.updateProjectionMatrix();camera.updateMatrixWorld();
   sun.position.set(-5,6.5,8);Object.assign(sun.shadow.camera,{left:-1.6,right:1.6,top:2.6,bottom:-1.6});sun.shadow.camera.updateProjectionMatrix();
   let cv=document.createElement('canvas');cv.width=cv.height=N;let g=cv.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';let snap=()=>{renderer.render(scene,camera);g.clearRect(0,0,N,N);g.drawImage(renderer.domElement,0,0,N,N);return g.getImageData(0,0,N,N)},flat=c=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,toneMapped:false}),red=flat(0xff0000),black=flat(0),paint=m=>/^House/.test(m?.name||'')?red:black;
   let img=lift(snap(),set.rich||1.16),keep=mats.map(m=>m.material);mats.forEach(m=>{m.material=Array.isArray(m.material)?m.material.map(paint):paint(m.material)});let mask=snap();mats.forEach((m,i)=>{m.material=keep[i]});cells.push({name:v.name,img,mask})}
  scene.remove(turn);dispose(o)}
 let cols=set.cols||4,W=cols*(N+1),H=Math.ceil(cells.length/cols)*(N+1);cells.forEach((c,i)=>{c.x=i%cols*(N+1);c.y=Math.floor(i/cols)*(N+1)});let sheet=pick=>{let s=document.createElement('canvas');s.width=W;s.height=H;let q=s.getContext('2d');for(let c of cells)q.putImageData(pick(c),c.x,c.y);return s},toB64=(s,q)=>new Promise(r=>s.toBlob(b=>{let f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)},'image/webp',q));
 return {json:{v:1,ppm:PPM,w:W,h:H,pics:Object.fromEntries(cells.map(c=>[c.name,[c.x,c.y,N,N,N/2,N]]))},image:await toB64(sheet(c=>c.img),.86),mask:await toB64(sheet(c=>c.mask),.72)}}
window.bakeFaces=bakeFaces;window.bakeStill=bakeStill;window.bake=bake;window.bakeReady=true;

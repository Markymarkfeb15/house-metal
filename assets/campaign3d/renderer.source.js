// A single offscreen WebGL context for the campaign's actual skinned lord assets.
// Each frame is composited at the existing campaign marker's grounded world position.
// No input, visibility, game-state, save or simulation ownership belongs to this module.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

import { BudgetCache } from './cache-policy.mjs';
// GPU estimates, not browser RSS; at most one additional in-flight decode.
const LIMITS=Object.freeze({models:6,modelBytes:128*1024*1024,stamps:48,stampBytes:8*1024*1024});
const manifest=globalThis.hmCampaign3dManifest?.models||{};
let renderer,scene,camera,sun,ambient,fill,floor,loader,failed=false,enabled=true,epoch=0;
let frame=new Map(),visible=new Map(),blocked=new Set(),active=null,signature='';
const permanentlyFailed=new Set();
const stamps=new BudgetCache(LIMITS.stamps,LIMITS.stampBytes,stamp=>{
  stamp.cv.width=stamp.cv.height=0;stats.stampEvictions++;
});
const models=new BudgetCache(LIMITS.models,LIMITS.modelBytes,(record,key)=>{
  stamps.deleteWhere(stampKey=>stampKey.startsWith(key+'|'));
  disposeRecord(record);stats.evictions++;
});
const vector=new THREE.Vector3(), origin=new THREE.Vector3();
const stats={renders:0,loaded:new Set(),failed:new Set(),lastGround:{},lastGroundByKey:{},lastMarkerScaleByKey:{},modelLoads:0,evictions:0,stampEvictions:0,staleDrops:0,peakModels:0,peakModelBytes:0,peakStampBytes:0};
function collectResources(root){
  const geometries=new Set(),materials=new Set(),textures=new Set(),skeletons=new Set(),images=new Set();
  root.traverse(o=>{
    if(o.geometry)geometries.add(o.geometry);
    if(o.skeleton)skeletons.add(o.skeleton);
    for(const material of Array.isArray(o.material)?o.material:o.material?[o.material]:[]){
      materials.add(material);
      for(const t of Object.values(material))if(t?.isTexture)textures.add(t);
    }
  });
  for(const texture of textures)if(texture.source?.data)images.add(texture.source.data);
  return {geometries,materials,textures,skeletons,images};
}
function estimatedBytes(resources){
  let n=0;const buffers=new Set();
  for(const g of resources.geometries){
    const attrs=[...Object.values(g.attributes),g.index,...Object.values(g.morphAttributes).flat()];
    for(const a of attrs)if(a?.array||a?.data?.array)buffers.add(a.array||a.data.array);
  }
  for(const a of buffers)n+=a.byteLength;
  for(const t of resources.textures){
    const im=t.source?.data;
    if(im?.width&&im?.height)n+=im.width*im.height*4*(t.generateMipmaps===false?1:4/3);
    else if(im?.data?.byteLength)n+=im.data.byteLength;
  }
  return Math.ceil(n);
}
function disposeRoot(root,r=collectResources(root)){
  root.removeFromParent();
  for(const s of r.skeletons)s.dispose();
  for(const g of r.geometries)g.dispose();
  for(const m of r.materials)m.dispose();
  for(const t of r.textures)t.dispose();
  for(const im of r.images)if(typeof im.close==='function')im.close();
}
function disposeRecord(r){
  r.mixer.stopAllAction();r.mixer.uncacheRoot(r.root);
  r.group.removeFromParent();disposeRoot(r.root,r.resources);
}
function clearResidents(){models.clear();stamps.clear();}
function failure(key){permanentlyFailed.add(key);stats.failed.add(key);models.delete(key);}

function init() {
  if(renderer || failed) return !!renderer&&!failed;
  try{
    renderer=new THREE.WebGLRenderer({alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true,powerPreference:'low-power'});
    renderer.setClearColor(0x000000,0);
    renderer.setPixelRatio(1);
    renderer.setSize(256,256,false);
    renderer.outputColorSpace=THREE.SRGBColorSpace;
    renderer.toneMapping=THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure=1.04;
    renderer.shadowMap.enabled=true;
    renderer.shadowMap.type=THREE.PCFShadowMap;
    renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();failed=true;epoch++;visible.clear();frame.clear();blocked.clear();clearResidents();});
    // A lost context returns to the original markers for the rest of the session.
    scene=new THREE.Scene();
    const pmrem=new THREE.PMREMGenerator(renderer),room=new RoomEnvironment();
    scene.environment=pmrem.fromScene(room,.04).texture; scene.environmentIntensity=.48;
    room.dispose(); pmrem.dispose();
    camera=new THREE.OrthographicCamera(-2.2,2.2,2.2,-2.2,.05,30);
    camera.position.set(0,5.7,8); camera.lookAt(0,1.15,0);camera.updateMatrixWorld();
    ambient=new THREE.HemisphereLight(0xd3e3ed,0x52594c,.93);
    sun=new THREE.DirectionalLight(0xffeddb,2.25); sun.position.set(-3.6,6,-2.8);sun.castShadow=true;
    sun.shadow.mapSize.set(512,512);
    Object.assign(sun.shadow.camera,{left:-3.5,right:3.5,top:3.5,bottom:-3.5,near:.2,far:18});
    sun.shadow.normalBias=.009;sun.shadow.bias=-.00012;
    fill=new THREE.DirectionalLight(0xfff1e0,.9);fill.position.set(-2,3,6);
    scene.add(ambient,sun,sun.target,fill);
    floor=new THREE.Mesh(new THREE.PlaneGeometry(7,7),new THREE.ShadowMaterial({color:0x172b27,opacity:.42,depthWrite:false}));
    floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);
    loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
    return true;
  }catch{failed=true;return false;}
}
function setLight(mode){
  ambient.intensity=mode==='dusk'?.68:.93;
  sun.intensity=mode==='dusk'?1.05:2.25;
  sun.color.setHex(mode==='dawn'?0xffd0a7:mode==='dusk'?0xe29b69:0xffeddb);
  fill.intensity=mode==='dusk'?.62:.9;
  scene.environmentIntensity=mode==='dusk'?.30:.48;
  floor.material.opacity=mode==='dusk'?.28:.42;
}
function skinPoint(mesh,k,v) {mesh.getVertexPosition(k,v);return v.applyMatrix4(mesh.matrixWorld);}
function positionPose(r,moving,t,yaw){
  r.group.position.y=0;r.group.rotation.y=yaw;
  if(r.moving!==moving){
    r.mixer.stopAllAction();
    const clip=moving?r.walk:r.idle;
    r.mixer.clipAction(clip).play();
    r.moving=moving;
  }
  r.mixer.setTime(t%(moving?r.walk:r.idle).duration);
  scene.updateMatrixWorld(true);
  let bottom=Infinity;
  for(const {mesh,ids} of r.soles){
    mesh.skeleton.update();
    for(const k of ids)bottom=Math.min(bottom,skinPoint(mesh,k,vector).y);
  }
  if(Number.isFinite(bottom)){
    r.group.position.y=.006-bottom;
    stats.lastGround[r.name]=bottom+r.group.position.y;stats.lastGroundByKey[r.key]=stats.lastGround[r.name];
  }
  scene.updateMatrixWorld(true);
}
async function load(key,name,asset){
  const gltf=await loader.loadAsync(new URL(asset.file,import.meta.url).href);
  const root=gltf.scene;let group;
  try{
  const idle=gltf.animations.find(a=>a.name==='Idle'),walk=gltf.animations.find(a=>a.name==='Walk');
  if(!idle||!walk)throw Error('Missing lord animation');
  group=new THREE.Group();group.add(root);scene.add(group);
  const bounds=new THREE.Box3().setFromObject(root);
  const sourceHeight=bounds.getSize(vector).y;if(!Number.isFinite(sourceHeight)||sourceHeight<=0)throw Error('Invalid lord bounds');
  const h=asset.scaleFactor??asset.height/sourceHeight;
  root.scale.setScalar(h);root.position.y=-bounds.min.y*h;
  const mixer=new THREE.AnimationMixer(root);mixer.clipAction(idle).play();mixer.setTime(.3);
  scene.updateMatrixWorld(true);
  const feet=[];let minimum=Infinity;
  root.traverse(mesh=>{
    if(!mesh.isMesh)return;mesh.castShadow=true;mesh.receiveShadow=true;mesh.frustumCulled=false;
    if(!mesh.isSkinnedMesh)return;
    mesh.skeleton.update();
    const attr=mesh.geometry.attributes.position;let low=Infinity;
    for(let i=0;i<attr.count;i++)low=Math.min(low,skinPoint(mesh,i,vector).y);
    minimum=Math.min(minimum,low);feet.push({mesh,low});
  });
  const soles=[];
  for(const {mesh,low} of feet){
    if(low>minimum+.15)continue;
    const ids=[],attr=mesh.geometry.attributes.position;
    for(let i=0;i<attr.count;i++)if(skinPoint(mesh,i,vector).y<minimum+.15)ids.push(i);
    // These are actual posed boot vertices, not a translation guess.
    if(ids.length){const stride=Math.max(1,Math.floor(ids.length/220));soles.push({mesh,ids:ids.filter((_,i)=>i%stride===0)});}
  }
  if(!soles.length)throw Error('Missing skinned boots');
  group.visible=false;group.removeFromParent();
  const resources=collectResources(root);
  return {key,name,group,root,mixer,idle,walk,soles,moving:false,resources,bytes:estimatedBytes(resources)};
  }catch(e){group?.removeFromParent();disposeRoot(root);throw e;}
}
// A synchronous map pass submits the actually visible marker identities.
// Pans replace the queue; obsolete in-flight results are disposed, not retained.
export function beginFrame(){frame=new Map();}
export function endFrame(){
  visible=frame;const next=[...visible.keys()].join('|');
  if(next!==signature){blocked=new Set();signature=next;}
  pump();
}
export function setEnabled(value){
  enabled=!!value;
  if(!enabled){
    epoch++;visible=new Map();frame=new Map();blocked=new Set();signature='';
    clearResidents();
  }
}
function pump(){
  if(active||failed||!enabled)return;
  const next=[...visible].find(([key])=>!models.has(key)&&!permanentlyFailed.has(key)&&!blocked.has(key));
  if(!next)return;
  const [key,{name,asset,onReady}]=next,token=epoch;active=key;
  (async()=>{
    try{
      if(!init())throw Error('WebGL not available');
      const r=await load(key,name,asset);stats.modelLoads++;
      if(token!==epoch||failed||!enabled||!visible.has(key)){disposeRecord(r);stats.staleDrops++;}
      else if(r.bytes>LIMITS.modelBytes){disposeRecord(r);failure(key);}
      else if(!models.put(key,r,r.bytes,new Set(visible.keys()))){disposeRecord(r);blocked.add(key);}
      else{
        stats.loaded.add(key);
        stats.peakModels=Math.max(stats.peakModels,models.size);
        stats.peakModelBytes=Math.max(stats.peakModelBytes,models.bytes);
      }
    }catch{if(token===epoch)failure(key);}
    finally{
      active=null;
      if(enabled&&token===epoch&&visible.has(key)&&onReady)onReady();
      pump();
    }
  })();
}
export function renderLord(g,house,name,{moving=false,phase=0,yaw=-.48,mode='day',zoom=4,onReady}={}){
  const modelKey=house+':'+name,asset=manifest[modelKey],scale=asset?.scaleFactor??asset?.height;
  if(failed||!enabled||!asset||!Number.isFinite(scale)||scale<=0)return false;
  // Crowded views keep old markers for overflow instead of thrashing the cache.
  if(!frame.has(modelKey)&&frame.size>=LIMITS.models)return false;
  frame.set(modelKey,{name,asset,onReady});
  const r=models.get(modelKey);
  if(!r)return false;
  let resolution=zoom>=12?384:zoom>=6?256:192;
  // Limit render work; movement updates in 12 discrete real skeletal poses per second.
  const motionFrame=moving?Math.floor((phase%r.walk.duration)*12):Math.floor((phase%r.idle.duration)*4),heading=moving?Math.round(yaw/(Math.PI/8))*Math.PI/8:-.48;
  const key=modelKey+'|'+[resolution,mode,motionFrame,heading,moving].join(':');
  let stamp=stamps.get(key);
  if(!stamp){
    try{
      if(renderer.domElement.width!==resolution)renderer.setSize(resolution,resolution,false);
      setLight(mode);r.group.visible=true;scene.add(r.group);
      positionPose(r,moving,moving?motionFrame/12:motionFrame/4,heading);
      renderer.render(scene,camera);r.group.visible=false;r.group.removeFromParent();
      const cv=document.createElement('canvas');cv.width=cv.height=resolution;
      cv.getContext('2d').drawImage(renderer.domElement,0,0);
      origin.set(0,0,0).project(camera);
      // 1 m = 32 logical map-marker pixels. All lords share the same conversion.
      const size=4.4*32,x=(origin.x*.5+.5)*size,y=(.5-origin.y*.5)*size;
      stamp={cv,size,x,y};stats.renders++;
      stamps.put(key,stamp,resolution*resolution*4);
      stats.peakStampBytes=Math.max(stats.peakStampBytes,stamps.bytes);
    }catch{r.group.visible=false;r.group.removeFromParent();failure(modelKey);return false;}
  }
  const t=g.getTransform();stats.lastMarkerScaleByKey[modelKey]=Math.hypot(t.a,t.b);
  g.drawImage(stamp.cv,-stamp.x,-stamp.y,stamp.size,stamp.size);
  return true;
}
export function diagnostics(){
  const names=keys=>[...keys].map(key=>key.slice(key.indexOf(':')+1));
  return {renders:stats.renders,loaded:names(stats.loaded),failed:names(stats.failed),
    loadedKeys:[...stats.loaded],failedKeys:[...stats.failed],lastGround:{...stats.lastGround},lastGroundByKey:{...stats.lastGroundByKey},lastMarkerScaleByKey:{...stats.lastMarkerScaleByKey},
    available:!!renderer&&!failed,modelLoads:stats.modelLoads,evictions:stats.evictions,stampEvictions:stats.stampEvictions,staleDrops:stats.staleDrops,
    residentKeys:[...models.keys()],modelBytes:models.bytes,stampCount:stamps.size,stampBytes:stamps.bytes,
    peakModels:stats.peakModels,peakModelBytes:stats.peakModelBytes,peakStampBytes:stats.peakStampBytes,
    visibleKeys:[...visible.keys()],queued:[...visible.keys()].filter(key=>key!==active&&!blocked.has(key)&&!permanentlyFailed.has(key)&&!models.has(key)),
    active,blocked:[...blocked],limits:{...LIMITS}};
}

// A single offscreen WebGL context for the campaign's actual skinned lord assets.
// Each frame is composited at the existing campaign marker's grounded world position.
// No input, visibility, game-state, save or simulation ownership belongs to this module.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

import { BudgetCache } from './cache-policy.mjs';
// GPU estimates, not browser RSS; at most one additional in-flight decode.
// An iPhone closed the page while these held 130 MB (v0.147.1, zooming in on Jeff). A lord is lit at 384 pixels at most, so his
// textures are taken in at half that size over: 512. Pictures larger than that only cost memory.
const LIMITS=Object.freeze({models:6,modelBytes:48*1024*1024,stamps:48,stampBytes:8*1024*1024,texture:512});
const manifest=globalThis.hmCampaign3dManifest?.models||{};
const footData=globalThis.hmCampaign3dManifest?.foot||{};
let renderer,scene,camera,sun,ambient,fill,floor,loader,failed=false,enabled=true,epoch=0;
let frame=new Map(),visible=new Map(),blocked=new Set(),active=null,signature='',warming=false,preparing=null;
const permanentlyFailed=new Set();
const stamps=new BudgetCache(LIMITS.stamps,LIMITS.stampBytes,stamp=>{
  keepSpare(stamp.cv);stats.stampEvictions++;
});
// A lord who breathes wears out a stamp every few frames: the next one is drawn on the canvas of the last.
const spares=[];
function keepSpare(cv){if(spares.length<4)spares.push(cv);else cv.width=cv.height=0;}
function stampCanvas(size){
  const k=spares.findIndex(cv=>cv.width===size),cv=k<0?document.createElement('canvas'):spares.splice(k,1)[0];
  if(k<0)cv.width=cv.height=size;else cv.getContext('2d').clearRect(0,0,size,size);
  return cv;
}
function dropSpares(){for(const cv of spares)cv.width=cv.height=0;spares.length=0;}
const models=new BudgetCache(LIMITS.models,LIMITS.modelBytes,(record,key)=>{
  stamps.deleteWhere(stampKey=>stampKey.startsWith(key+'|'));
  disposeRecord(record);stats.evictions++;
});
const vector=new THREE.Vector3(), origin=new THREE.Vector3();
const stats={renders:0,loaded:new Set(),failed:new Set(),lastGround:{},lastGroundByKey:{},lastMarkerScaleByKey:{},modelLoads:0,evictions:0,stampEvictions:0,staleDrops:0,peakModels:0,peakModelBytes:0,peakStampBytes:0,initializations:0,environmentBuilds:0,metadataHits:0,geometryVisits:0,compileCount:0,warmStamps:0,stageMax:{},stageCalls:{}};
// Yield a real task and, in a visible tab, a paint opportunity. No cold work
// runs inside endFrame or a synchronous renderLord call.
const frameAfter=()=>new Promise(resolve=>document.hidden?setTimeout(resolve,0):requestAnimationFrame(()=>setTimeout(resolve,0)));
// Getting a lord ready can wait while two fingers move the map.
const nextFrame=async()=>{const since=performance.now();do await frameAfter();while(globalThis.mapFingers?.()&&performance.now()-since<4000);};
function measure(stage,fn){
  const t=performance.now();try{return fn();}finally{
    stats.stageCalls[stage]=(stats.stageCalls[stage]||0)+1;
    stats.stageMax[stage]=Math.max(stats.stageMax[stage]||0,performance.now()-t);
  }
}
async function step(stage,fn){await nextFrame();return measure(stage,fn);}
function valid(token,key){return token===epoch&&enabled&&!failed&&visible.has(key);}
// The one extra decoded CPU model is allowed, but do not upload its GPU
// resources until the same protected LRU policy has room. A provisional
// model must never appear in residentKeys (or renderLord) before its stamp.
function reserveGpu(r){
  let count=models.size+1,bytes=models.bytes+r.bytes;
  const remove=[];
  for(const key of models.keys()){
    if(count<=LIMITS.models&&bytes<=LIMITS.modelBytes)break;
    if(visible.has(key))continue;
    // Read the existing cache entry's estimate without changing its recency.
    remove.push(key);count--;bytes-=models.items.get(key).bytes;
  }
  if(count>LIMITS.models||bytes>LIMITS.modelBytes)return false;
  for(const key of remove)models.delete(key);
  preparing=r;
  stats.peakModels=Math.max(stats.peakModels,models.size+1);
  stats.peakModelBytes=Math.max(stats.peakModelBytes,models.bytes+r.bytes);
  return true;
}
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
function letGo(im){
  if(typeof im?.close==='function')im.close();
  else if(im?.removeAttribute)im.removeAttribute('src');
}
// Once a texture is on the GPU its decoded picture is of no more use: a lost context is never restored here. Three only asks
// for the size from then on. Without this every lord is held twice.
function releasePictures(r){
  for(const t of r.resources.textures){
    const im=t.source?.data;
    if(im?.width&&im.height)t.source.data={width:im.width,height:im.height};
  }
  for(const im of r.resources.images)letGo(im);
  r.resources.images.clear();
}
// Takes in the pictures of a model one after another, so that only one is ever open at its full size, and hands on small ones.
class LordPictureLoader extends THREE.Loader{
  constructor(){super();this.isImageBitmapLoader=true;}
  load(url,onLoad,onProgress,onError){
    pictureQueue=pictureQueue.then(()=>this.open(url)).then(onLoad,onError);
  }
  async open(url){
    const blob=await (await fetch(url)).blob(),as={premultiplyAlpha:'none',colorSpaceConversion:'none'};
    const full=await createImageBitmap(blob,as),k=LIMITS.texture/Math.max(full.width,full.height);
    if(k>=1)return full;
    try{return await createImageBitmap(full,{...as,resizeWidth:Math.round(full.width*k),resizeHeight:Math.round(full.height*k),resizeQuality:'high'});}
    finally{full.close();}
  }
}
let pictureQueue=Promise.resolve();
function disposeRoot(root,r=collectResources(root)){
  root.removeFromParent();
  for(const s of r.skeletons)s.dispose();
  for(const g of r.geometries)g.dispose();
  for(const m of r.materials)m.dispose();
  for(const t of r.textures)t.dispose();
  for(const im of r.images)letGo(im);
}
function disposeRecord(r){
  r.mixer.stopAllAction();r.mixer.uncacheRoot(r.root);
  r.group.removeFromParent();disposeRoot(r.root,r.resources);
}
function clearResidents(){models.clear();stamps.clear();dropSpares();}
function failure(key){permanentlyFailed.add(key);stats.failed.add(key);models.delete(key);}

async function init() {
  if(renderer || failed) return !!renderer&&!failed;
  try{
    await nextFrame();
    measure('context',()=>{renderer=new THREE.WebGLRenderer({alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true,powerPreference:'low-power'});
    renderer.debug.checkShaderErrors=false;
    stats.initializations++;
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
    scene=new THREE.Scene();});
    await step('environment',()=>{
      const pmrem=new THREE.PMREMGenerator(renderer),room=new RoomEnvironment();
      try{scene.environment=pmrem.fromScene(room,.04).texture; scene.environmentIntensity=.48;stats.environmentBuilds++;}
      finally{room.dispose();pmrem.dispose();}
    });
    await step('lights',()=>{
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
    // The exact same Meshopt decoder, but decompression is off the page when
    // workers are supported. Browsers that disallow blob workers keep the decoder.
    try{MeshoptDecoder.useWorkers(1);}catch{}
    loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
    // Only where the loader itself would use ImageBitmap; an old Safari keeps its own way.
    loader.register(parser=>{if(parser.textureLoader?.isImageBitmapLoader)parser.textureLoader=new LordPictureLoader();return {name:'HM_lord_pictures'};});});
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
// The generated manifest data contains exactly the original rest bounds and
// sampled boot vertices. Bind it to the file content and scale so a future
// edited GLB never uses stale grounding data. Older manifests still work.
async function readFootData(key,asset,buffer){
  const data=footData[key];
  if(!data||!globalThis.crypto?.subtle)return null;
  try{
    const digest=await crypto.subtle.digest('SHA-256',buffer);
    const hex=Array.from(new Uint8Array(digest),v=>v.toString(16).padStart(2,'0')).join('');
    if(hex===data.sha&&data.scale===(asset.scaleFactor??asset.height)&&data.kind===(asset.scaleFactor==null?'height':'factor'))return data;
  }catch{}
  return null;
}
async function restBounds(root,meshes){
  root.updateMatrixWorld(true);
  for(const mesh of meshes){
    if(!mesh.isSkinnedMesh||mesh.boundingBox!==null)continue;
    const box=new THREE.Box3(),n=mesh.geometry.attributes.position.count;
    for(let k=0;k<n;k+=1024)await step('fallbackRest',()=>{
      for(let i=k;i<Math.min(k+1024,n);i++)box.expandByPoint(mesh.getVertexPosition(i,vector));
      stats.geometryVisits+=Math.min(1024,n-k);
    });
    mesh.boundingBox=box;
  }
  return new THREE.Box3().setFromObject(root);
}
async function sampleSoles(meshes){
  const feet=[];let minimum=Infinity;
  for(const mesh of meshes){
    if(!mesh.isSkinnedMesh)continue;
    mesh.skeleton.update();let low=Infinity;
    const n=mesh.geometry.attributes.position.count;
    for(let k=0;k<n;k+=1024)await step('fallbackFeet',()=>{
      for(let i=k;i<Math.min(k+1024,n);i++)low=Math.min(low,skinPoint(mesh,i,vector).y);
      stats.geometryVisits+=Math.min(1024,n-k);
    });
    minimum=Math.min(minimum,low);feet.push({mesh,low});
  }
  const soles=[];
  for(const {mesh,low} of feet){
    if(low>minimum+.15)continue;
    const ids=[],n=mesh.geometry.attributes.position.count;
    for(let k=0;k<n;k+=1024)await step('fallbackFeet',()=>{
      for(let i=k;i<Math.min(k+1024,n);i++)if(skinPoint(mesh,i,vector).y<minimum+.15)ids.push(i);
      stats.geometryVisits+=Math.min(1024,n-k);
    });
    if(ids.length){const stride=Math.max(1,Math.floor(ids.length/220));soles.push({mesh,ids:ids.filter((_,i)=>i%stride===0)});}
  }
  return soles;
}
async function load(key,name,asset){
  const url=new URL(asset.file,import.meta.url);
  const buffer=await new THREE.FileLoader().setResponseType('arraybuffer').loadAsync(url.href);
  const data=await readFootData(key,asset,buffer);
  await nextFrame();
  const gltf=await loader.parseAsync(buffer,new URL('.',url).href);
  const root=gltf.scene;let group;
  try{
    const idle=gltf.animations.find(a=>a.name==='Idle'),walk=gltf.animations.find(a=>a.name==='Walk');
    if(!idle||!walk)throw Error('Missing lord animation');
    group=new THREE.Group();group.add(root);
    const meshes=[];
    root.traverse(mesh=>{if(mesh.isMesh){meshes.push(mesh);mesh.castShadow=true;mesh.receiveShadow=true;mesh.frustumCulled=false;}});
    let cached=data&&data.soles.every(([ix,ids])=>meshes[ix]?.isSkinnedMesh&&ids.length>0&&ids.reduce((a,b)=>a+b,0)<meshes[ix].geometry.attributes.position.count);
    const bounds=cached?null:await restBounds(root,meshes);
    const sourceHeight=cached?data.height:bounds.getSize(vector).y;
    if(!Number.isFinite(sourceHeight)||sourceHeight<=0)throw Error('Invalid lord bounds');
    const h=asset.scaleFactor??asset.height/sourceHeight;
    root.scale.setScalar(h);root.position.y=-(cached?data.min:bounds.min.y)*h;
    const mixer=new THREE.AnimationMixer(root);mixer.clipAction(idle).play();mixer.setTime(.3);
    group.updateMatrixWorld(true);
    const soles=cached?data.soles.map(([ix,deltas])=>{
      let id=0;return {mesh:meshes[ix],ids:deltas.map(d=>id+=d)};
    }):await sampleSoles(meshes);
    if(cached)stats.metadataHits++;
    if(!soles.length)throw Error('Missing skinned boots');
    group.visible=false;
    const resources=collectResources(root);
    return {key,name,group,root,mixer,idle,walk,soles,moving:false,resources,bytes:estimatedBytes(resources)};
  }catch(e){group?.removeFromParent();disposeRoot(root);throw e;}
}
function stampRequest(r,{moving=false,phase=0,yaw=-.48,mode='day',zoom=4}={}){
  const resolution=zoom>=12?384:zoom>=6?256:192;
  const motionFrame=moving?Math.floor((phase%r.walk.duration)*12):Math.floor((phase%r.idle.duration)*4),heading=moving?Math.round(yaw/(Math.PI/8))*Math.PI/8:-.48;
  return {resolution,mode,motionFrame,heading,moving,key:r.key+'|'+[resolution,mode,motionFrame,heading,moving].join(':')};
}
function drawStamp(r,{resolution,mode,motionFrame,heading,moving}){
  if(renderer.domElement.width!==resolution)renderer.setSize(resolution,resolution,false);
  setLight(mode);r.group.visible=true;scene.add(r.group);
  try{positionPose(r,moving,moving?motionFrame/12:motionFrame/4,heading);renderer.render(scene,camera);}
  finally{r.group.visible=false;r.group.removeFromParent();}
}
function copyStamp(resolution){
  const cv=stampCanvas(resolution);
  cv.getContext('2d').drawImage(renderer.domElement,0,0);
  origin.set(0,0,0).project(camera);
  const size=4.4*32,x=(origin.x*.5+.5)*size,y=(.5-origin.y*.5)*size;
  return {cv,size,x,y};
}
function renderStamp(r,request){drawStamp(r,request);return copyStamp(request.resolution);}
function storeStamp(key,stamp,resolution){
  stats.renders++;stamps.put(key,stamp,resolution*resolution*4);
  stats.peakStampBytes=Math.max(stats.peakStampBytes,stamps.bytes);
}
async function compileRecord(r){
  const canvas=renderer.domElement;let lost;
  const cancelled=new Promise(resolve=>lost=resolve);
  canvas.addEventListener('webglcontextlost',lost,{once:true});
  try{return await Promise.race([renderer.compileAsync(r.group,camera,scene),cancelled]);}
  finally{canvas.removeEventListener('webglcontextlost',lost);}
}
async function prepare(r,token){
  // Compile against the actual light rig without attaching a second visible
  // character while an existing one is drawn by the map. Upload each texture
  // separately; shader linking is polled by Three when the driver supports it.
  for(const texture of r.resources.textures){
    if(!valid(token,r.key))return null;
    await step('texture',()=>renderer.initTexture(texture));
  }
  releasePictures(r);
  if(!valid(token,r.key))return null;
  await step('compile',()=>{stats.compileCount++;return compileRecord(r);});
  if(!valid(token,r.key))return null;
  await nextFrame();
  if(!valid(token,r.key))return null;
  const request=stampRequest(r,visible.get(r.key));
  warming=true;
  const gl=renderer.getContext();let sync;
  try{
    measure('firstDraw',()=>drawStamp(r,request));
    // The CPU readback of a just-issued WebGL draw can block on GPU work.
    // Poll a WebGL2 fence asynchronously instead, while the map paints its
    // existing cached/painted lord stamps. Never wait on the driver in a loop.
    sync=measure('gpuFence',()=>{const f=gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE,0);gl.flush();return f;});
    if(sync)for(;;){
      // An obsolete GPU submission still has to finish before any synchronous
      // hot draw can safely touch this context. Panning does not release the lock.
      if(failed)return null;
      await nextFrame();
      const result=measure('fencePoll',()=>gl.clientWaitSync(sync,0,0));
      if(result===gl.ALREADY_SIGNALED||result===gl.CONDITION_SATISFIED)break;
      if(result===gl.WAIT_FAILED)throw Error('Lord GPU fence failed');
    }
    if(!valid(token,r.key))return null;
    const stamp=await step('firstCopy',()=>copyStamp(request.resolution));stats.warmStamps++;
    return {request,stamp};
  }finally{if(sync)gl.deleteSync(sync);warming=false;}

}
// A synchronous map pass submits the actually visible marker identities.
// Pans replace the queue; obsolete in-flight results are disposed, not retained.
export function beginFrame(){frame=new Map();fresh=0;stale=0;}
// A new zoom needs a sharper or smaller picture of every lord. They get theirs one at a time; until then each keeps the one he has.
let fresh=0,stale=0;
export function waiting(){return stale;}
// hold: the map is still being painted, which needs room of its own. New lords wait for it, though never longer than a few seconds.
let heldSince=0;
export function endFrame(hold=false){
  if(!hold)heldSince=0;else if(!heldSince)heldSince=performance.now();
  visible=frame;const now=performance.now();for(const key of visible.keys())seen.set(key,now);
  const next=[...visible.keys()].join('|');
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
// Lords nobody has seen for a while are let go; coming back to one loads him again behind his small picture. In a battle, or on
// the way to one, all of them go at once.
const seen=new Map();
export function rest(ms,all=false){
  if(all){visible=new Map();signature='';}
  const now=performance.now();
  for(const key of [...models.keys()])if(!visible.has(key)&&now-(seen.get(key)||0)>=ms){models.delete(key);seen.delete(key);}
  if(!models.size&&!active){dropSpares();if(renderer&&!failed&&renderer.domElement.width>16)renderer.setSize(16,16,false);}
}
function pump(){
  if(active||failed||!enabled||heldSince&&performance.now()-heldSince<6000)return;
  const next=[...visible].find(([key])=>!models.has(key)&&!permanentlyFailed.has(key)&&!blocked.has(key));
  if(!next)return;
  const [key,{name,asset,onReady}]=next,token=epoch;active=key;
  (async()=>{
    try{
      if(!await init())throw Error('WebGL not available');
      if(!valid(token,key))return;
      const r=await load(key,name,asset);stats.modelLoads++;
      let warm;
      try{if(valid(token,key)&&r.bytes<=LIMITS.modelBytes&&reserveGpu(r))warm=await prepare(r,token);}
      catch(e){disposeRecord(r);throw e;}
      finally{preparing=null;}
      if(warm&&!valid(token,key)){warm.stamp.cv.width=warm.stamp.cv.height=0;warm=null;}
      if(token!==epoch||failed||!enabled||!visible.has(key)){disposeRecord(r);stats.staleDrops++;}
      else if(r.bytes>LIMITS.modelBytes){disposeRecord(r);failure(key);}
      else if(!warm||!models.put(key,r,r.bytes,new Set(visible.keys()))){if(warm)warm.stamp.cv.width=warm.stamp.cv.height=0;disposeRecord(r);blocked.add(key);}
      else{
        storeStamp(warm.request.key,warm.stamp,warm.request.resolution);
        r.firstStampKey=warm.request.key;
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
export function renderLord(g,house,name,{moving=false,phase=0,yaw=-.48,mode='day',zoom=4,busy=false,onReady}={}){
  const modelKey=house+':'+name,asset=manifest[modelKey],scale=asset?.scaleFactor??asset?.height;
  if(failed||!enabled||!asset||!Number.isFinite(scale)||scale<=0)return false;
  // Crowded views keep old markers for overflow instead of thrashing the cache.
  if(!frame.has(modelKey)&&frame.size>=LIMITS.models)return false;
  frame.set(modelKey,{name,asset,onReady,moving,phase,yaw,mode,zoom});
  const r=models.get(modelKey);
  if(!r)return false;
  const request=stampRequest(r,{moving,phase,yaw,mode,zoom}),{key,resolution}=request;
  let stamp=stamps.get(key);
  // A march may have advanced a frame during compilation. The first live
  // composite uses the pre-rendered pose instead of issuing another cold draw.
  if(!stamp&&r.firstStampKey&&r.firstStampKey.split('|').at(-1).startsWith(resolution+':'+mode+':'))stamp=stamps.get(r.firstStampKey);
  r.firstStampKey=null;
  const last=r.last;let kept=false;
  if(!stamp&&last&&last.mode===mode&&last.resolution!==resolution&&(busy||warming||fresh>0)&&(stamp=stamps.get(last.key))){kept=true;stale++;}
  if(!stamp){
    if(warming)return false;
    fresh++;
    try{stamp=renderStamp(r,request);storeStamp(key,stamp,resolution);}
    catch{failure(modelKey);return false;}
  }
  if(!kept&&stamps.has(key))r.last={key,resolution,mode};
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
    pictureBytes:[...models.items.values()].reduce((n,e)=>n+[...e.value.resources.images].reduce((m,im)=>m+(im.width||0)*(im.height||0)*4,0),0),
    peakModels:stats.peakModels,peakModelBytes:stats.peakModelBytes,peakStampBytes:stats.peakStampBytes,
    visibleKeys:[...visible.keys()],queued:[...visible.keys()].filter(key=>key!==active&&!blocked.has(key)&&!permanentlyFailed.has(key)&&!models.has(key)),
    active,preparingBytes:preparing?.bytes||0,preparingKey:preparing?.key||null,blocked:[...blocked],limits:{...LIMITS},initializations:stats.initializations,environmentBuilds:stats.environmentBuilds,metadataHits:stats.metadataHits,geometryVisits:stats.geometryVisits,compileCount:stats.compileCount,warmStamps:stats.warmStamps,stageMax:{...stats.stageMax},stageCalls:{...stats.stageCalls}};
}

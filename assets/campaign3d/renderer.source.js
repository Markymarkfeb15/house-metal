// A single offscreen WebGL context for the campaign's actual skinned lord assets.
// Each frame is composited at the existing campaign marker's grounded world position.
// No input, visibility, game-state, save or simulation ownership belongs to this module.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const heights = {Mark:2.23,Hannah:1.86,Reuben:1.56,Braxton:1.7212325145319662};
const models = new Map();
let renderer, scene, camera, sun, ambient, fill, floor, loader, failed=false, queue=Promise.resolve();
const vector=new THREE.Vector3(), origin=new THREE.Vector3();
const stats={renders:0,loaded:[],failed:[],lastGround:{}};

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
    renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();failed=true;});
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
    stats.lastGround[r.name]=bottom+r.group.position.y;
  }
  scene.updateMatrixWorld(true);
}
async function load(name){
  const gltf=await loader.loadAsync(new URL(name.toLowerCase()+'.glb',import.meta.url).href);
  const root=gltf.scene;
  const idle=gltf.animations.find(a=>a.name==='Idle'),walk=gltf.animations.find(a=>a.name==='Walk');
  if(!idle||!walk)throw Error('Missing lord animation');
  const group=new THREE.Group();group.add(root);scene.add(group);
  const bounds=new THREE.Box3().setFromObject(root);
  const h=heights[name]/bounds.getSize(vector).y;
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
  group.visible=false;
  const r={name,group,root,mixer,idle,walk,soles,moving:false,cache:new Map()};
  stats.loaded.push(name);return r;
}
function request(name,onReady){
  if(models.has(name))return;
  models.set(name,{state:'loading'});
  // Serialize decode/upload to avoid four simultaneous downloads and texture uploads.
  queue=queue.then(async()=>{
    try{if(!init())throw Error('WebGL not available');models.set(name,{state:'ready',record:await load(name)});}
    catch{models.set(name,{state:'failed'});stats.failed.push(name);}
    if(onReady)onReady();
  });
}

export function renderLord(g,name,{moving=false,phase=0,yaw=-.48,mode='day',zoom=4,onReady}={}){
  if(failed||!Object.hasOwn(heights,name))return false;
  if(!models.has(name)){request(name,onReady);return false;}
  const entry=models.get(name);
  if(entry.state!=='ready')return false;
  const r=entry.record;
  let resolution=zoom>=12?384:zoom>=6?256:192;
  // Limit render work; movement updates in 12 discrete real skeletal poses per second.
  const motionFrame=moving?Math.floor((phase%r.walk.duration)*12):Math.floor((phase%r.idle.duration)*4),heading=moving?Math.round(yaw/(Math.PI/8))*Math.PI/8:-.48;
  const key=[resolution,mode,motionFrame,heading,moving].join(':');
  let stamp=r.cache.get(key);
  if(!stamp){
    try{
      if(renderer.domElement.width!==resolution)renderer.setSize(resolution,resolution,false);
      setLight(mode);r.group.visible=true;
      positionPose(r,moving,moving?motionFrame/12:motionFrame/4,heading);
      renderer.render(scene,camera);r.group.visible=false;
      const cv=document.createElement('canvas');cv.width=cv.height=resolution;
      cv.getContext('2d').drawImage(renderer.domElement,0,0);
      origin.set(0,0,0).project(camera);
      // 1 m = 32 logical map-marker pixels. All four share the same conversion.
      const size=4.4*32,x=(origin.x*.5+.5)*size,y=(.5-origin.y*.5)*size;
      stamp={cv,size,x,y};stats.renders++;
      if(r.cache.size>=12)r.cache.delete(r.cache.keys().next().value);
      r.cache.set(key,stamp);
    }catch{r.group.visible=false;models.set(name,{state:'failed'});stats.failed.push(name);return false;}
  }
  g.drawImage(stamp.cv,-stamp.x,-stamp.y,stamp.size,stamp.size);
  return true;
}
export function diagnostics(){return { ...stats, loaded:[...stats.loaded],failed:[...stats.failed],lastGround:{...stats.lastGround},available:!!renderer&&!failed};}

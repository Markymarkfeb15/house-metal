// Runs inside a headless browser for look.mjs: draws one 3D figure large, in chosen moves and turns, so mistakes can be seen before the small pictures are made.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {battleRig,robe,showGear,showLook,showVet,takeArms} from './moves.js';
let r,scene,cam;
function shown(m){for(let o=m;o;o=o.parent)if(!o.visible)return false;return true}
function lowest(o){let low=Infinity,v=new THREE.Vector3();o.traverse(m=>{if(!m.isMesh||!shown(m))return;if(m.isSkinnedMesh)m.skeleton.update();let n=m.geometry.attributes.position.count,step=Math.max(1,Math.floor(n/260));for(let i=0;i<n;i+=step){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);if(v.y<low)low=v.y}});return low}
window.setup=(C)=>{r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(C,C);r.setClearColor(0x8aa06a);r.toneMapping=THREE.ACESFilmicToneMapping;r.shadowMap.enabled=true;scene=new THREE.Scene();let pm=new THREE.PMREMGenerator(r);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.55;cam=new THREE.OrthographicCamera(-1,1,1,-1,.1,60);
 let sun=new THREE.DirectionalLight(0xffedd2,3.6);sun.position.set(-6,8,4.5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-3,right:3,top:3,bottom:-3,near:1,far:24});sun.shadow.normalBias=.012;let rim=new THREE.DirectionalLight(0xcfe0ff,1.5);rim.position.set(4,5,-7);scene.add(sun,rim,new THREE.HemisphereLight(0xcfdcf0,0x5b4a3a,.95))};
// shots: [move,t,yaw,tilt(sin),R,lookY]
window.look=async(fig,shots,C,cols,y0,label)=>{let gltf=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.file),o=gltf.scene,turn=new THREE.Group();turn.add(o);scene.add(turn);
 if(fig.weapon)o.traverse(n=>{let m=/^Weapon([A-Z][a-z]+)/.exec(n.name||'');if(m)n.visible=m[1].toLowerCase()===fig.weapon});
 if(fig.robe)robe(o);
 if(fig.tier!=null)o.traverse(n=>{let m=/^Tier(\d)/.exec(n.name||'');if(m)n.visible=+m[1]===fig.tier});showGear(o,fig.gear);showVet(o,fig.vet);showLook(o,fig.look||0);
 o.updateMatrixWorld(true);if(fig.scale)o.scale.setScalar(fig.scale);else if(fig.height){let b=new THREE.Box3().setFromObject(o);o.scale.setScalar(fig.height/(b.max.y-b.min.y))}
 // His size comes from the whole figure as he was, so a longer weapon can't shrink him.
 if(fig.arms)takeArms(o,(await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/'+fig.arms)).scene,fig.hide,fig.haft);
 let mixer=new THREE.AnimationMixer(o),clip=n=>gltf.animations.find(a=>a.name===n),play=(n,t)=>{mixer.stopAllAction();mixer.clipAction(clip(n)).play();mixer.setTime(t*clip(n).duration)};
 play('Idle',.02);o.updateMatrixWorld(true);let house=new Set();o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;for(let q of [].concat(m.material||[]))if(/^House/.test(q.name||''))house.add(q)}});for(let q of house)q.color.multiply(new THREE.Color(fig.tint||0xb03030));
 let own=fig.style==='own',rig=own?null:battleRig(o,{style:fig.style,two:fig.style==='chop'}),arms=!fig.id.startsWith('lord-'),hb=null;o.traverse(b=>{if(b.isBone&&b.name==='Head')hb=b});let H=hb.getWorldPosition(new THREE.Vector3()).y-lowest(o)+.3;
 let g=document.getElementById('c').getContext('2d');
 for(let k=0;k<shots.length;k++){let [mv,t,yaw,tilt=.6,R=1,ly=.5]=shots[k];turn.position.y=0;turn.rotation.y=0;
  if(mv==='idle'||mv==='walk'){play(mv==='idle'?'Idle':'Walk',t);rig?.carry(mv==='idle'?0:t,arms)}else if(own)play({attack:'Attack',hit:'Hit',fall:'Death'}[mv],t);else{mixer.stopAllAction();rig.rest();rig.pose(mv==='attack'?(fig.style==='captive'?'kneel':fig.style):mv==='fall'?'fallBack':mv,t)}
  turn.updateMatrixWorld(true);turn.position.y=-lowest(o);turn.rotation.y=yaw*Math.PI/180;turn.updateMatrixWorld(true);
  let s=R*H*(own?.95:.8),el=Math.asin(tilt),y=H*ly;Object.assign(cam,{left:-s,right:s,top:s,bottom:-s});cam.position.set(0,y+20*Math.sin(el),20*Math.cos(el));cam.lookAt(0,y,0);cam.updateProjectionMatrix();r.render(scene,cam);g.drawImage(r.domElement,(k%cols)*C,y0+Math.floor(k/cols)*C)}
 g.fillStyle='#fff';g.strokeStyle='#000';g.lineWidth=4;g.font='bold 20px sans-serif';g.strokeText(label,6,y0+22);g.fillText(label,6,y0+22);
 scene.remove(turn);o.traverse(m=>{m.geometry?.dispose();for(let mat of [].concat(m.material||[])){for(let t of Object.values(mat))if(t?.isTexture)t.dispose();mat.dispose()}})};
window.ready=true;

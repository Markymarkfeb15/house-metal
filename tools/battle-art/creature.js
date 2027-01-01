// Moves for a figure that is no person: Ava, House Diamond's chimera. The model brings its own Idle, Walk, Attack, Hit and Death; what it has no
// clip for is written here, the way moves.js does it for people, without touching the .glb: the dragon head's breath of green fire (Ava's second
// weapon), a second swing for each weapon, a second fall and the guard. Each pose starts from the standing clip and turns bones about the figure's own
// axes, in degrees: x forward and down, y to the figure's left, z over to the figure's right. The paws stay where they stood unless a pose lifts them.
import * as THREE from 'three';
const V=(...a)=>new THREE.Vector3(...a),Q=()=>new THREE.Quaternion(),R=Math.PI/180;
const LEGS={fl:['LeftArm','LeftForeArm','LeftHand',-1],fr:['RightArm','RightForeArm','RightHand',-1],bl:['LeftUpLeg','LeftLeg','LeftFoot',1],br:['RightUpLeg','RightLeg','RightFoot',1]};
// at: moves the body (metres), paw: moves a paw from where it stood, fire: how much green fire stands in the dragon's mouth, 0 to 1.
const spread=(k,back=0)=>({LeftWing:[back,0,34*k],RightWing:[back,0,-34*k],LeftWingOuter:[0,0,18*k],RightWingOuter:[0,0,-18*k]});
const KEYS={
 // The long neck draws back and up with the wings opening, then comes down beside the lioness and the fire goes where the figure looks. The other two
 // heads bend away from it.
 breath:[[0,{}],
  [.2,{at:[0,-.03,-.08],Spine02:[-5,0,0],Spine:[-5,0,0],DragonNeck:[-30,0,-4],DragonHead:[-6,0,4],neck:[4,-6,0],GoatNeck:[-6,0,4],...spread(.45)}],
  [.36,{at:[0,-.07,-.16],Spine02:[-9,0,0],Spine:[-8,0,0],DragonNeck:[-40,0,-6],DragonHead:[4,0,6],neck:[10,-14,-4],GoatNeck:[-10,0,8],fr:[0,.10,.05],...spread(1)}],
  [.5,{at:[0,-.04,.06],Spine02:[2,0,0],Spine:[2,0,0],DragonNeck:[12,-4,7],DragonHead:[2,-6,0],neck:[14,-24,-8],GoatNeck:[-4,-10,4],...spread(1.15,-8),fire:.8}],
  [.62,{at:[0,-.07,.13],Spine02:[4,0,0],Spine:[4,0,0],DragonNeck:[22,-5,9],DragonHead:[-4,-7,0],neck:[18,-28,-10],GoatNeck:[0,-12,2],...spread(1.2,-12),fire:1}],
  [.78,{at:[0,-.07,.11],Spine02:[3,0,0],Spine:[4,0,0],DragonNeck:[19,-3,8],DragonHead:[-3,-5,0],neck:[16,-26,-8],GoatNeck:[-2,-10,2],...spread(1.05,-8),fire:.9}],
  [.92,{at:[0,-.05,.08],Spine02:[2,0,0],Spine:[3,0,0],DragonNeck:[15,-2,7],DragonHead:[0,-4,0],neck:[13,-20,-6],GoatNeck:[-2,-8,2],...spread(.85,-5),fire:.6}],[1,{}]],
 // The same breath drawn across the enemy, from the outside in.
 breath2:[[0,{}],
  [.2,{at:[0,-.03,-.08],Spine02:[-4,6,0],Spine:[-4,8,0],DragonNeck:[-20,14,-14],DragonHead:[-4,10,0],neck:[4,-10,0],GoatNeck:[-6,0,4],...spread(.5)}],
  [.36,{at:[.03,-.06,-.12],Spine02:[-6,10,0],Spine:[-5,12,0],DragonNeck:[-20,22,-24],DragonHead:[2,14,0],neck:[8,-26,-4],GoatNeck:[-8,-6,8],fl:[0,.10,.05],...spread(1)}],
  [.5,{at:[.02,-.04,.04],Spine02:[2,3,0],Spine:[2,3,0],DragonNeck:[12,4,1],DragonHead:[2,6,0],neck:[14,-34,-8],GoatNeck:[-4,-14,4],...spread(1.15,-8),fire:.85}],
  [.62,{at:[0,-.06,.12],Spine02:[4,0,0],Spine:[4,-2,0],DragonNeck:[22,-3,8],DragonHead:[-4,-2,0],neck:[18,-22,-10],GoatNeck:[0,-12,2],...spread(1.2,-12),fire:1}],
  [.78,{at:[-.02,-.06,.10],Spine02:[3,-1,0],Spine:[4,-2,0],DragonNeck:[19,-3,8],DragonHead:[-3,-6,0],neck:[18,-8,-8],GoatNeck:[-2,-6,2],...spread(1.05,-8),fire:.9}],
  [.92,{at:[-.02,-.05,.07],Spine02:[2,-1,0],Spine:[3,-2,0],DragonNeck:[15,-2,7],DragonHead:[0,-6,0],neck:[13,-4,-6],GoatNeck:[-2,-4,2],...spread(.85,-5),fire:.6}],[1,{}]],
 // Claws, the other swing: she rears on her hind legs and both forepaws come down.
 pounce:[[0,{}],
  [.2,{at:[0,-.10,-.10],Spine02:[2,0,0],neck:[8,0,0],...spread(.3)}],
  [.36,{at:[0,-.02,-.10],Hips:[-26,0,0],Spine02:[-10,0,0],Spine:[-8,0,0],neck:[16,0,0],DragonNeck:[-10,0,0],GoatNeck:[-10,0,0],fl:[0,.62,-.05],fr:[0,.72,.02],...spread(1)}],
  [.5,{at:[0,.02,.12],Hips:[-20,0,0],Spine02:[-8,0,0],Spine:[-4,0,0],neck:[14,0,0],DragonNeck:[4,0,0],GoatNeck:[2,0,0],fl:[0,.66,.42],fr:[0,.78,.46],...spread(1.2)}],
  [.62,{at:[0,-.10,.26],Hips:[3,0,0],Spine02:[4,0,0],Spine:[5,0,0],neck:[10,0,0],DragonNeck:[22,0,0],GoatNeck:[18,0,0],fl:[0,.04,.52],fr:[0,.08,.60],...spread(.8,-8)}],
  [.78,{at:[0,-.09,.20],Hips:[2,0,0],Spine:[4,0,0],neck:[6,0,0],DragonNeck:[14,0,0],GoatNeck:[12,0,0],fl:[0,0,.36],fr:[0,0,.40],...spread(.4)}],
  [.92,{at:[0,-.03,.05],fl:[0,.05,.12],fr:[0,0,.12],...spread(.1)}],[1,{}]],
 // The guard: low, with the three heads down behind the shoulders and the wings folded in front.
 guard:[[0,{}],[1,{at:[0,-.16,-.12],Spine02:[4,0,0],Spine:[6,0,0],neck:[30,0,0],Head:[-14,0,0],DragonNeck:[-22,0,8],DragonHead:[26,0,0],GoatNeck:[-20,0,-8],GoatHead:[20,0,0],LeftWing:[16,-34,14],RightWing:[16,34,-14],LeftWingOuter:[6,-34,0],RightWingOuter:[6,34,0]}]],
 // The other fall: the forelegs go first, then she is down on her chest and lies still with the heads on the ground.
 sink:[[0,{}],
  [.22,{at:[0,-.12,-.02],Spine02:[8,0,0],Spine:[10,0,0],neck:[14,0,6],DragonNeck:[10,0,-4],GoatNeck:[12,0,4],...spread(.6)}],
  [.45,{at:[0,-.34,.10],Hips:[9,0,0],Spine02:[8,0,0],Spine:[4,0,0],neck:[34,0,10],Head:[8,0,0],DragonNeck:[38,0,-14],GoatNeck:[36,0,14],fl:[.10,0,.24],fr:[-.10,0,.16],...spread(.5)}],
  [.68,{at:[0,-.55,.16],Hips:[6,0,4],Spine:[2,0,0],neck:[52,0,14],Head:[6,0,0],DragonNeck:[66,0,-26],DragonHead:[8,0,0],GoatNeck:[62,0,26],GoatHead:[6,0,0],fl:[.18,0,.40],fr:[-.16,0,.30],bl:[.14,0,.06],br:[-.14,0,.10],...spread(-.5)}],
  [.84,{at:[.02,-.63,.18],Hips:[4,0,7],neck:[62,0,16],Head:[2,0,0],DragonNeck:[73,0,-34],DragonHead:[4,0,0],GoatNeck:[70,0,34],GoatHead:[2,0,0],fl:[.22,0,.46],fr:[-.18,0,.36],bl:[.20,0,.10],br:[-.18,0,.16],Tail01:[0,0,0],Tail02:[-60,0,0],Tail03:[-10,0,0],...spread(-1.1)}],
  [1,{at:[.02,-.64,.18],Hips:[4,0,8],neck:[64,0,17],DragonNeck:[75,0,-36],DragonHead:[4,0,0],GoatNeck:[72,0,36],GoatHead:[2,0,0],fl:[.22,0,.46],fr:[-.18,0,.36],bl:[.20,0,.10],br:[-.18,0,.16],Tail01:[-4,0,0],Tail02:[-78,0,0],Tail03:[-16,0,0],...spread(-1.2)}]]};
const mix=(a,b,k)=>{const o={};for(const n of new Set([...Object.keys(a),...Object.keys(b)])){if(n==='fire'){o.fire=(a.fire||0)*(1-k)+(b.fire||0)*k;continue}const x=a[n]||[0,0,0],y=b[n]||[0,0,0];o[n]=x.map((v,i)=>v+(y[i]-v)*k)}return o};
const pick=(keys,t)=>{let i=0;while(i<keys.length-2&&keys[i+1][0]<t)i++;const [t0,a]=keys[i],[t1,b]=keys[i+1],k=Math.max(0,Math.min(1,(t-t0)/(t1-t0)));return mix(a,b,k*k*(3-2*k))};
export function creatureRig(o,stand){
 const bones={};o.traverse(b=>{if(b.isBone)bones[b.name]=b});for(const n of ['DragonHead','DragonNeck','Hips'])if(!bones[n])throw Error('this creature has no '+n);
 const order=[];o.traverse(b=>{if(b.isBone)order.push(b)});const base=new Map();stand();o.updateMatrixWorld(true);for(const b of order)base.set(b,{p:b.position.clone(),q:b.quaternion.clone()});
 const size=o.getWorldScale(V()).x,root=o,flame=fire();
 // The end of the snout, measured once on the standing figure and kept in the head's own space.
 const tip=snout(o,bones.DragonHead);bones.DragonHead.add(flame);flame.visible=false;
 const world=b=>b.getWorldQuaternion(Q()),at=b=>b.getWorldPosition(V());
 // Turns a bone about the figure's own axes.
 const turn=(b,[x,y,z],rq)=>{const d=rq.clone().multiply(Q().setFromEuler(new THREE.Euler(x*R,y*R,z*R,'YXZ'))).multiply(rq.clone().invert()),pw=world(b.parent);b.quaternion.premultiply(pw.clone().invert().multiply(d).multiply(pw));b.updateMatrixWorld(true)};
 // Two joints find the paw's place; the knee keeps its side.
 const reach=([U,L,F],goal,face)=>{U=bones[U];L=bones[L];F=bones[F];for(let k=0;k<14;k++)for(const j of [L,U]){const p=at(j),a=at(F).sub(p).normalize(),b=goal.clone().sub(p).normalize(),d=Q().setFromUnitVectors(a,b),pw=world(j.parent);if(j===U){j.quaternion.premultiply(pw.clone().invert().multiply(d).multiply(pw))}else j.quaternion.premultiply(pw.clone().invert().multiply(Q().slerp(d,.7)).multiply(pw));j.updateMatrixWorld(true)}
  const pw=world(F.parent);F.quaternion.copy(pw.invert().multiply(face));F.updateMatrixWorld(true)};
 function pose(name,t){const keys=KEYS[name];if(!keys)throw Error('no move called '+name);for(const [b,s] of base){b.position.copy(s.p);b.quaternion.copy(s.q)}o.updateMatrixWorld(true);const rq=world(root),feet=Object.entries(LEGS).map(([k,l])=>[k,l,at(bones[l[2]]),world(bones[l[2]])]),K=pick(keys,t);
  if(K.at){const d=V(...K.at).multiplyScalar(size).applyQuaternion(rq).add(at(bones.Hips));bones.Hips.parent.worldToLocal(d);bones.Hips.position.copy(d);bones.Hips.updateMatrixWorld(true)}
  for(const b of order)if(Array.isArray(K[b.name]))turn(b,K[b.name],rq);
  for(const [k,l,p,q] of feet){const lift=K[k];if(K.loose&&K.loose[0]>.01&&!lift)continue;reach(l,p.clone().add(V(...(lift||[0,0,0])).multiplyScalar(size).applyQuaternion(rq)),q)}
  flame.visible=(K.fire||0)>.05;if(flame.visible){flame.position.copy(tip);flame.scale.setScalar(.25+.3*K.fire);const pw=world(bones.DragonHead);flame.quaternion.copy(pw.invert().multiply(rq))}
  o.updateMatrixWorld(true)}
 const rest=()=>{flame.visible=false};
 return {pose,rest,moves:Object.keys(KEYS),mouth:()=>bones.DragonHead.localToWorld(tip.clone())}}
// Every vertex that hangs on the dragon's head: the furthest one forward is the end of the snout.
function snout(o,head){let best=null,far=-1e9;const v=V(),inv=head.matrixWorld.clone().invert(),mine=new Set();head.traverse(b=>{if(b.isBone)mine.add(b)});o.traverse(m=>{if(!m.isSkinnedMesh||!/^Dragon/.test(m.material.name))return;const I=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight;m.skeleton.update();for(let i=0;i<I.count;i++){let w=0;for(let k=0;k<4;k++)if(mine.has(m.skeleton.bones[I.getComponent(i,k)]))w+=W.getComponent(i,k);if(w<.6)continue;m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);const f=v.z;if(f>far){far=f;best=v.clone()}}});if(!best)throw Error('no snout');return best.applyMatrix4(inv)}
// The fire in the jaws: bright at the lips, darker and torn away from them. It stays small, because the jet across the field is dragon-fire.js's to draw.
function fire(){const g=new THREE.Group(),put=(geo,c,x,y,z,o)=>{const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:c,toneMapped:false}));m.position.set(x,y,z);m.renderOrder=o;g.add(m);return m};
 for(const [x,y,z,l,r] of [[0,.02,.50,.42,.12],[.09,.06,.42,.34,.09],[-.08,-.03,.44,.36,.09],[.03,.11,.36,.30,.08]]){const m=put(new THREE.ConeGeometry(r,l,7),0x4fae5c,x,y,z,1);m.rotation.x=Math.PI/2}
 for(const [c,r,z,l,o] of [[0x57b862,.15,.24,1.7,2],[0xa9ec86,.115,.19,1.8,3],[0xf3ffd9,.08,.13,1.9,4]]){const m=put(new THREE.SphereGeometry(r,10,8),c,0,0,z,o);m.scale.z=l;if(o<4)m.material.side=THREE.BackSide}
 return g}

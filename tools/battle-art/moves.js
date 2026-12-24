// House Metal battle moves. ChatGPT's figures come with Idle and Walk; this adds attacking, being hit and falling to any figure that uses
// the shared bone names (see HOUSE_ART.md), without touching the .glb. Every pose is written as directions in the figure's own space:
// +z is the way he faces, +y is up and his right hand is on -x. So one set of poses fits a dwarf, an ogre and a queen.
import * as THREE from 'three';

const V=(x,y,z)=>new THREE.Vector3(x,y,z).normalize(),deg=Math.PI/180;
export const TRACKED=['Hips','Spine02','Spine01','Spine','neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','RightUpLeg','RightLeg','RightFoot'];
export const STYLES=['slash','thrust','shoot','crossbow','cast','punch'];

// torso and hips are [pitch, yaw, roll] in degrees (pitch forward is +, yaw to his left is +). aR/fR/wR are the right upper arm, forearm and weapon,
// aL/fL the left arm, tR/sR and tL/sL thighs and shins. drop lowers and push moves the hips, in body heights.
const LUNGE={tL:[.08,-.88,.5],sL:[.02,-1,-.12],tR:[-.12,-.92,-.36],sR:[-.05,-.86,-.5]},STAND={tL:[.14,-1,.14],sL:[.03,-1,-.05],tR:[-.14,-1,-.08],sR:[-.03,-1,-.14]};
const GUARD_L={aL:[.45,-.75,.35],fL:[-.25,.1,.95]};
const MOVES={
 slash:[[0,{torso:[4,-12,0],aR:[-.45,-.6,.35],fR:[-.1,.45,.9],wR:[-.1,.95,.25],...GUARD_L,...STAND}],
  [.34,{torso:[-8,-42,-4],aR:[-.75,.55,-.3],fR:[-.05,.85,-.5],wR:[.35,.35,-.87],...GUARD_L,...STAND,push:-.02}],
  [.52,{torso:[14,8,2],aR:[-.45,.35,.82],fR:[-.05,.35,.93],wR:[.05,.62,.78],...GUARD_L,...LUNGE,push:.07}],
  [.62,{torso:[24,30,4],aR:[.0,-.3,.95],fR:[.25,-.4,.88],wR:[.35,-.35,.87],aL:[.6,-.7,-.1],fL:[.2,-.5,.85],...LUNGE,push:.1}],
  [.78,{torso:[22,44,4],aR:[.3,-.65,.7],fR:[.6,-.55,.58],wR:[.85,-.45,.1],aL:[.6,-.7,-.2],fL:[.3,-.5,.8],...LUNGE,push:.09}],
  [1,{torso:[6,0,0],aR:[-.4,-.65,.35],fR:[-.1,.3,.95],wR:[-.1,.9,.4],...GUARD_L,...STAND}]],
 thrust:[[0,{torso:[4,-20,0],aR:[-.45,-.75,-.2],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}],
  [.34,{torso:[-2,-44,0],aR:[-.5,-.5,-.75],fR:[-.2,-.05,.98],wR:[.05,.08,1],aL:[.25,-.35,.85],fL:[-.35,.05,.94],...STAND,push:-.04}],
  [.52,{torso:[14,4,0],aR:[-.25,-.3,.9],fR:[0,-.05,1],wR:[.02,.0,1],aL:[.55,-.75,.1],fL:[.1,-.45,.88],...LUNGE,push:.09}],
  [.62,{torso:[18,24,0],aR:[-.1,-.1,1],fR:[.05,-.05,1],wR:[.03,-.04,1],aL:[.6,-.75,-.2],fL:[.2,-.5,.85],...LUNGE,push:.13}],
  [.78,{torso:[14,14,0],aR:[-.2,-.25,.95],fR:[0,-.05,1],wR:[.03,.02,1],aL:[.55,-.75,-.1],fL:[.15,-.4,.88],...LUNGE,push:.09}],
  [1,{torso:[4,-16,0],aR:[-.45,-.75,-.1],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}]],
 shoot:[[0,{torso:[2,30,0],aR:[-.35,-.6,.7],fR:[-.1,-.1,1],wR:[0,.95,.3],aL:[.3,-.7,.6],fL:[-.6,.1,.8],...STAND}],
  [.34,{torso:[-2,55,0],aR:[-.8,.05,.55],fR:[-.85,.08,.5],wR:[.05,1,.02],aL:[.35,.0,.93],fL:[-.95,.12,.25],...STAND}],
  [.52,{torso:[-3,62,0],aR:[-.9,.08,.4],fR:[-.92,.1,.35],wR:[.05,1,.02],aL:[.92,.18,.3],fL:[-.9,.05,.42],...STAND}],
  [.62,{torso:[-1,62,0],aR:[-.9,.05,.42],fR:[-.92,.08,.35],wR:[.02,1,.12],aL:[.97,.15,-.1],fL:[.35,.55,-.4],...STAND}],
  [.78,{torso:[1,55,0],aR:[-.85,-.15,.5],fR:[-.88,-.02,.45],wR:[0,.97,.22],aL:[.85,-.25,-.1],fL:[.1,.2,.6],...STAND}],
  [1,{torso:[2,30,0],aR:[-.35,-.6,.7],fR:[-.1,-.1,1],wR:[0,.95,.3],aL:[.3,-.7,.6],fL:[-.5,.1,.8],...STAND}]],
 cast:[[0,{torso:[2,-10,0],aR:[-.4,-.7,.4],fR:[-.1,.2,.97],wR:[-.05,.99,.1],aL:[.4,-.8,.3],fL:[.0,.0,1],...STAND}],
  [.34,{torso:[-10,-24,0],aR:[-.6,.45,.35],fR:[-.2,.95,.15],wR:[-.05,.97,-.25],aL:[.6,-.35,.5],fL:[.2,.75,.6],...STAND}],
  [.52,{torso:[8,4,0],aR:[-.4,.35,.85],fR:[-.05,.4,.9],wR:[0,.72,.7],aL:[.35,.1,.93],fL:[.05,.15,1],...LUNGE,push:.04}],
  [.62,{torso:[14,16,0],aR:[-.25,.05,.97],fR:[.02,.1,1],wR:[.02,.42,.9],aL:[.35,.12,.93],fL:[.05,.1,1],...LUNGE,push:.06}],
  [.78,{torso:[10,10,0],aR:[-.3,-.1,.95],fR:[.0,.12,1],wR:[0,.6,.8],aL:[.4,-.05,.9],fL:[.05,.1,1],...LUNGE,push:.05}],
  [1,{torso:[2,-8,0],aR:[-.4,-.7,.4],fR:[-.1,.2,.97],wR:[-.05,.99,.1],aL:[.4,-.8,.3],fL:[0,0,1],...STAND}]],
 punch:[[0,{torso:[8,-14,0],aR:[-.45,-.75,.35],fR:[.15,.55,.8],aL:[.45,-.65,.5],fL:[-.2,.55,.8],...STAND}],
  [.34,{torso:[4,-48,0],aR:[-.55,-.55,-.6],fR:[-.05,.25,.95],aL:[.35,-.45,.8],fL:[-.25,.6,.75],...STAND,push:-.02}],
  [.52,{torso:[14,10,0],aR:[-.35,-.1,.93],fR:[.05,.05,1],aL:[.45,-.7,.3],fL:[-.2,.6,.75],...LUNGE,push:.08}],
  [.62,{torso:[18,34,0],aR:[-.05,.02,1],fR:[.12,.02,1],aL:[.45,-.75,.1],fL:[-.2,.6,.75],...LUNGE,push:.12}],
  [.78,{torso:[14,22,0],aR:[-.2,-.25,.95],fR:[.1,.2,.97],aL:[.45,-.7,.2],fL:[-.2,.6,.75],...LUNGE,push:.09}],
  [1,{torso:[8,-10,0],aR:[-.45,-.75,.35],fR:[.15,.55,.8],aL:[.45,-.65,.5],fL:[-.2,.55,.8],...STAND}]],
 hit:[[0,{torso:[0,0,0]}],[.4,{torso:[-20,18,8],aR:[-.7,-.5,.1],fR:[-.3,.2,.9],aL:[.75,-.45,.2],fL:[.2,.3,.9],...STAND,push:-.05}],[1,{torso:[-4,4,2],...STAND}]],
 // Falling: he staggers, his knees give, he goes down on his back or his face and lies still. hips turns the whole body; the feet stop mattering.
 fallBack:[[0,{torso:[-14,16,6],aR:[-.8,-.4,.2],fR:[-.4,.3,.85],aL:[.8,-.4,.2],fL:[.4,.4,.8],...STAND}],
  [.22,{hips:[-16,8,4],torso:[-14,18,8],aR:[-.85,.1,.4],fR:[-.6,.6,.5],aL:[.85,.1,.4],fL:[.5,.7,.5],tL:[.12,-.85,.5],sL:[0,-.85,-.5],tR:[-.2,-.95,.2],sR:[-.05,-.8,-.6],drop:.05,push:-.05}],
  [.45,{hips:[-48,10,6],torso:[-6,10,6],aR:[-.8,.45,.45],fR:[-.6,.7,.4],aL:[.85,.4,.35],fL:[.6,.7,.4],tL:[.14,-.6,.8],sL:[0,-.75,-.65],tR:[-.24,-.75,.6],sR:[-.05,-.7,-.7],push:-.18}],
  [.68,{hips:[-84,12,4],torso:[6,6,4],aR:[-.9,.35,-.1],fR:[-.8,.55,.1],aL:[.95,.25,-.1],fL:[.7,.7,0],tL:[.2,-.75,.6],sL:[.05,-.9,-.4],tR:[-.25,-.95,.15],sR:[-.08,-.98,-.1],push:-.3}],
  [.84,{hips:[-88,14,2],torso:[2,6,4],aR:[-.95,.1,-.18],fR:[-.9,.42,-.1],aL:[.95,-.1,-.18],fL:[.85,.5,-.1],tL:[.25,-.9,.3],sL:[.05,-.96,-.22],tR:[-.25,-.96,.05],sR:[-.1,-.99,-.03],push:-.32}],
  [1,{hips:[-90,14,0],torso:[0,6,3],aR:[-.95,-.05,-.2],fR:[-.93,.35,-.12],aL:[.93,-.3,-.2],fL:[.9,.4,-.12],tL:[.28,-.95,.1],sL:[.06,-.98,-.12],tR:[-.24,-.97,.02],sR:[-.12,-.99,-.02],push:-.33}]]
};
const KEYS=['aR','fR','wR','aL','fL','tR','sR','tL','sL'],ease=x=>x*x*(3-2*x);
function sample(list,t){let i=0;while(i<list.length-2&&t>list[i+1][0])i++;let [t0,a]=list[i],[t1,b]=list[i+1]||list[i],k=t1>t0?ease(Math.max(0,Math.min(1,(t-t0)/(t1-t0)))):0,out={};
 for(let n of ['torso','hips']){let p=a[n]||[0,0,0],q=b[n]||[0,0,0];out[n]=p.map((v,j)=>v+(q[j]-v)*k)}
 for(let n of ['drop','push'])out[n]=(a[n]||0)+((b[n]||0)-(a[n]||0))*k;
 for(let n of KEYS){let p=a[n],q=b[n];if(!p&&!q)continue;out[n]={from:p?V(...p):null,to:q?V(...q):null,k}}
 return out}

// Reads a posed figure once and returns pose(move, t). Call after the figure stands in its Idle pose at its final size.
export function battleRig(root,{weapon}={}){
 root.updateMatrixWorld(true);let bones={},order=[];root.traverse(o=>{if(o.isBone&&!bones[o.name]){bones[o.name]=o;order.push(o)}});
 for(let n of TRACKED)if(!bones[n])throw Error('Missing bone '+n);
 let inv=root.getWorldQuaternion(new THREE.Quaternion()).invert(),base=new Map(),at=n=>bones[n].getWorldPosition(new THREE.Vector3());
 for(let b of order)base.set(b,{world:inv.clone().multiply(b.getWorldQuaternion(new THREE.Quaternion())),local:b.quaternion.clone(),parent:inv.clone().multiply(b.parent.getWorldQuaternion(new THREE.Quaternion()))});
 let dir=(a,b)=>at(b).sub(at(a)).applyQuaternion(inv).normalize(),D={aR:dir('RightArm','RightForeArm'),fR:dir('RightForeArm','RightHand'),aL:dir('LeftArm','LeftForeArm'),fL:dir('LeftForeArm','LeftHand'),tR:dir('RightUpLeg','RightLeg'),sR:dir('RightLeg','RightFoot'),tL:dir('LeftUpLeg','LeftLeg'),sL:dir('LeftLeg','LeftFoot')};
 D.wR=(weapon||weaponDirection(root,bones.RightHand)||D.fR.clone()).clone();
 let hips=bones.Hips,hip0=hips.position.clone(),scale=hips.parent.getWorldScale(new THREE.Vector3()).y,height=at('Head').y-Math.min(at('LeftFoot').y,at('RightFoot').y);
 let Q=()=>new THREE.Quaternion(),E=([p,y,r])=>Q().setFromEuler(new THREE.Euler(p*deg,y*deg,r*deg,'YXZ'));
 return {bones,base,D,height,rest(){for(let b of order)b.quaternion.copy(base.get(b).local);hips.position.copy(hip0)},
  pose(move,t){let p=sample(MOVES[move],t),A=new Map(),H=E(p.hips),third=E(p.torso.map(v=>v/3)),T=H.clone();
   let aim=(n,frame)=>{let v=p[n];if(!v)return null;let a=v.from||D[n],b=v.to||D[n];let u=a.clone().lerp(b,v.k);if(u.lengthSq()<1e-4)u.copy(b);u.normalize();return frame.clone().multiply(Q().setFromUnitVectors(D[n],u))};
   A.set('Hips',H);for(let n of ['Spine02','Spine01','Spine'])A.set(n,T=T.clone().multiply(third));
   // The head keeps looking ahead: it takes back most of the chest's turn.
   let look=H.clone().multiply(E(p.torso.map((v,i)=>v*[.5,.25,.5][i])));A.set('neck',look);A.set('Head',look);
   A.set('RightShoulder',T);A.set('LeftShoulder',T);for(let [n,k] of [['RightArm','aR'],['RightForeArm','fR'],['LeftArm','aL'],['LeftForeArm','fL']])A.set(n,aim(k,T)||T);
   A.set('RightHand',p.wR&&aim('wR',T)||A.get('RightForeArm'));A.set('LeftHand',A.get('LeftForeArm'));
   for(let [n,k] of [['RightUpLeg','tR'],['RightLeg','sR'],['LeftUpLeg','tL'],['LeftLeg','sL']])A.set(n,aim(k,H)||H);
   let flat=Math.abs(p.hips[0])>30;A.set('RightFoot',flat?A.get('RightLeg'):Q());A.set('LeftFoot',flat?A.get('LeftLeg'):Q());
   let world=new Map();for(let b of order){let B=base.get(b),pw=world.get(b.parent)||B.parent,a=A.get(b.name);let w=a?a.clone().multiply(B.world):pw.clone().multiply(B.local);world.set(b,w);b.quaternion.copy(pw.clone().invert().multiply(w))}
   let off=new THREE.Vector3(0,-p.drop*height,p.push*height).applyQuaternion(root.getWorldQuaternion(Q())),pinv=hips.parent.getWorldQuaternion(Q()).invert();hips.position.copy(hip0).add(off.applyQuaternion(pinv).divideScalar(scale||1));
   root.updateMatrixWorld(true)}}}

// The way the weapon points from his right hand: toward the farthest point of whatever moves with that hand, preferring the upper end.
export function weaponDirection(root,hand){let h=hand.getWorldPosition(new THREE.Vector3()),inv=root.getWorldQuaternion(new THREE.Quaternion()).invert(),best=null,score=.3,v=new THREE.Vector3();
 root.traverse(m=>{if(!m.isMesh)return;let pos=m.geometry.attributes.position,skin=m.isSkinnedMesh,ji=skin&&m.skeleton.bones.indexOf(hand),si=m.geometry.attributes.skinIndex,sw=m.geometry.attributes.skinWeight,under=false;for(let p=m.parent;p;p=p.parent)if(p===hand)under=true;if(!skin&&!under)return;
  if(skin)m.skeleton.update();for(let i=0;i<pos.count;i+=3){if(skin&&!under){let w=0;for(let k=0;k<4;k++)if(si.getComponent(i,k)===ji)w+=sw.getComponent(i,k);if(w<.9)continue}m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld).sub(h);let d=v.length()+Math.sign(v.y)*Math.min(.35,Math.abs(v.y)*.5);if(d>score){score=d;best=v.clone()}}});
 return best?best.applyQuaternion(inv).normalize():null}

// House Metal battle moves. ChatGPT's figures come with Idle and Walk; this adds attacking, being hit and falling to any figure that uses
// the shared bone names (see HOUSE_ART.md), without touching the .glb. Every pose is written as directions in the figure's own space:
// +z is the way he faces, +y is up and his right hand is on -x. So one set of poses fits a dwarf, an ogre and a queen.
import * as THREE from 'three';

const V=(x,y,z)=>new THREE.Vector3(x,y,z).normalize(),deg=Math.PI/180;
export const TRACKED=['Hips','Spine02','Spine01','Spine','neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','RightUpLeg','RightLeg','RightFoot'];
export const STYLES=['slash','chop','thrust','shoot','crossbow','cast','punch'];
export const SECOND={slash:'slash2',chop:'chop2',thrust:'thrust2',punch:'punch2',cast:'cast2'};
const FALLS=new Set(['fallBack','fallFront','fallTurn']);

// torso and hips are [pitch, yaw, roll] in degrees (pitch forward is +, yaw to his left is +). aR/fR/wR are the right upper arm, forearm and weapon,
// aL/fL the left arm, bR where an axe's blade looks, nL where a shield's face looks, tR/sR and tL/sL thighs and shins. drop lowers and push moves the hips, in body heights.
const LUNGE={tL:[.08,-.88,.5],sL:[.02,-1,-.12],tR:[-.12,-.92,-.36],sR:[-.05,-.86,-.5]},STAND={tL:[.14,-1,.14],sL:[.03,-1,-.05],tR:[-.14,-1,-.08],sR:[-.03,-1,-.14]};
const GUARD_L={aL:[.45,-.75,.35],fL:[-.25,.1,.95]};
const MOVES={
 // L4: alternatives share the exact .62 contact beat; .34 is anticipation and .78 the follow-through.
 slash2:[[0,{bR:[-.2,0,.95],nL:[.55,0,.84],torso:[4,8,0],aR:[-.45,-.65,.35],fR:[-.1,.3,.95],wR:[-.1,.90,.4],...GUARD_L,...STAND}],
  [.34,{bR:[.25,.65,.72],nL:[.7,0,.72],torso:[-4,20,-2],aR:[-.22,.22,.95],fR:[.67,.66,.34],wR:[.66,.70,.24],aL:[.75,-.44,.36],fL:[.18,.25,.95],...STAND,push:-.03}],
  [.52,{bR:[.2,-.75,.62],nL:[.55,0,.84],torso:[11,-4,2],aR:[-.38,.04,.92],fR:[.05,.24,.97],wR:[.16,.55,.82],...GUARD_L,...LUNGE,push:.06}],
  [.62,{bR:[-.55,-.7,.45],nL:[.55,0,.84],torso:[19,-30,-4],aR:[-.64,-.15,.75],fR:[-.63,-.25,.72],wR:[-.72,-.34,.60],aL:[.62,-.62,.44],fL:[-.05,.18,.98],...LUNGE,push:.10}],
  [.78,{bR:[-.4,.1,-.91],nL:[.5,0,.86],torso:[14,-37,-6],aR:[-.85,-.32,.40],fR:[-.78,-.50,.35],wR:[-.86,-.37,.28],...GUARD_L,...LUNGE,push:.055}],
  [1,{bR:[-.2,0,.95],nL:[.55,0,.84],torso:[6,0,0],aR:[-.4,-.65,.35],fR:[-.1,.3,.95],wR:[-.1,.9,.4],...GUARD_L,...STAND}]],
 // Both hands turn the haft through a level arc.
 chop2:[[0,{bR:[-.4,.1,.9],torso:[4,-14,0],aR:[-.4,-.78,.4],fR:[.15,.3,.94],wR:[-.35,.85,.35],aL:[.4,-.75,.45],fL:[-.5,.05,.85],...STAND}],
  [.34,{bR:[-.25,-.15,.96],torso:[3,-34,-3],aR:[-.74,-.21,.63],fR:[-.5,.24,.83],wR:[-.95,.1,.30],aL:[.36,-.35,.86],fL:[-.60,.0,.80],...STAND,push:-.02}],
  [.52,{bR:[.12,-.10,.98],torso:[10,3,1],aR:[-.3,-.15,.94],fR:[.09,.11,.99],wR:[-.52,.08,.85],aL:[.28,-.35,.9],fL:[-.44,.08,.88],...LUNGE,push:.06}],
  [.62,{bR:[.55,-.12,.83],torso:[12,25,4],aR:[-.18,-.06,.98],fR:[.38,.08,.92],wR:[.55,.06,.83],aL:[.30,-.30,.9],fL:[-.40,.12,.90],...LUNGE,push:.10}],
  [.78,{bR:[.92,.05,.39],torso:[11,38,5],aR:[-.04,-.2,.98],fR:[.58,-.10,.81],wR:[.83,.07,.55],aL:[.40,-.32,.85],fL:[-.22,.18,.96],...LUNGE,push:.06}],
  [1,{bR:[-.4,.1,.9],torso:[5,-8,0],aR:[-.4,-.75,.42],fR:[.15,.25,.95],wR:[-.3,.8,.45],aL:[.4,-.75,.45],fL:[-.5,.05,.85],...STAND}]],
 // Overarm preparation; the point drives down from shoulder height.
 thrust2:[[0,{nL:[.5,0,.87],torso:[4,-16,0],aR:[-.45,-.75,-.1],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}],
  [.34,{nL:[.45,0,.9],torso:[-6,-23,-4],aR:[-.62,.60,.5],fR:[.06,.83,.55],wR:[-.12,.25,.96],aL:[.45,-.2,.87],fL:[-.10,.28,.95],...STAND,push:-.035}],
  [.52,{nL:[.35,0,.94],torso:[7,-2,1],aR:[-.34,.46,.83],fR:[-.04,.1,.99],wR:[-.10,-.16,.98],aL:[.48,-.48,.72],fL:[-.20,.1,.97],...LUNGE,push:.06}],
  [.62,{nL:[.28,.03,.96],torso:[13,11,3],aR:[-.23,.25,.94],fR:[-.04,-.1,.99],wR:[-.05,-.25,.97],aL:[.47,-.64,.61],fL:[.07,-.28,.95],...LUNGE,push:.13}],
  [.78,{nL:[.36,0,.93],torso:[13,17,2],aR:[-.28,.07,.96],fR:[-.06,-.25,.97],wR:[-.07,-.27,.96],aL:[.55,-.64,.5],fL:[.13,-.22,.97],...LUNGE,push:.07}],
  [1,{nL:[.5,0,.87],torso:[4,-16,0],aR:[-.45,-.75,-.1],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}]],
 punch2:[[0,{torso:[8,7,0],aR:[-.45,-.75,.35],fR:[.15,.55,.8],aL:[.45,-.65,.5],fL:[-.2,.55,.8],...STAND}],
  [.34,{torso:[13,30,8],aR:[-.38,-.57,.72],fR:[.15,.67,.72],aL:[.6,-.72,-.34],fL:[-.15,.31,.94],...STAND,drop:.025,push:-.025}],
  [.52,{torso:[10,0,-3],aR:[-.42,-.60,.68],fR:[.20,.55,.81],aL:[.37,-.15,.92],fL:[-.11,.51,.85],...LUNGE,push:.065}],
  [.62,{torso:[-5,-28,-5],aR:[-.42,-.70,.56],fR:[.2,.51,.84],aL:[.22,.48,.85],fL:[.00,.87,.48],...LUNGE,push:.11}],
  [.78,{torso:[-7,-26,-4],aR:[-.43,-.61,.67],fR:[.2,.65,.73],aL:[.35,.68,.64],fL:[-.07,.90,.42],...LUNGE,push:.065}],
  [1,{torso:[8,7,0],aR:[-.45,-.75,.35],fR:[.15,.55,.8],aL:[.45,-.65,.5],fL:[-.2,.55,.8],...STAND}]],
 // The shaft comes up and then plants upright while the free palm reaches forward.
 cast2:[[0,{torso:[2,-10,0],aR:[-.4,-.7,.4],fR:[-.1,.2,.97],wR:[-.05,.99,.1],aL:[.4,-.8,.3],fL:[0,0,1],...STAND}],
  [.34,{torso:[-8,-11,-3],aR:[-.53,.37,.76],fR:[-.08,.82,.57],wR:[-.08,.98,.16],aL:[.55,-.28,.78],fL:[-.10,.63,.78],...STAND,push:-.025}],
  [.52,{torso:[7,2,1],aR:[-.50,-.13,.86],fR:[-.20,.3,.93],wR:[-.05,.99,.1],aL:[.32,.05,.94],fL:[-.08,.18,.98],...LUNGE,push:.045}],
  [.62,{torso:[11,2,14],aR:[-.33,-.92,.20],fR:[-.08,-.68,.73],wR:[-.015,1,0],aL:[.18,.02,.98],fL:[-.04,.02,.999],tL:[.10,-.68,.72],sL:[.02,-.80,-.60],tR:[-.12,-.72,-.68],sR:[-.05,-.92,.38],drop:.11,push:.07}],
  [.78,{torso:[10,1,14],aR:[-.35,-.90,.25],fR:[-.08,-.59,.80],wR:[-.02,1,.02],aL:[.23,-.04,.97],fL:[-.03,.05,.998],tL:[.10,-.68,.72],sL:[.02,-.80,-.60],tR:[-.12,-.72,-.68],sR:[-.05,-.92,.38],drop:.11,push:.045}],
  [1,{torso:[2,-10,0],aR:[-.4,-.7,.4],fR:[-.1,.2,.97],wR:[-.05,.99,.1],aL:[.4,-.8,.3],fL:[0,0,1],...STAND}]],
 block:[[0,{nL:[.48,0,.88],bR:[0,0,1],torso:[6,-7,0],aR:[-.46,-.48,.74],fR:[-.03,.36,.93],wR:[-.1,.85,.25],aL:[.52,-.42,.73],fL:[-.28,.46,.84],...STAND}],
  [1,{nL:[.15,0,.99],bR:[0,0,1],torso:[10,0,0],aR:[-.43,-.16,.88],fR:[.14,.42,.90],wR:[.82,.08,.56],aL:[.42,.12,.90],fL:[-.15,.73,.66],tL:[.16,-.88,.43],sL:[.06,-.85,-.52],tR:[-.16,-.89,.42],sR:[-.05,-.86,-.50],drop:.08,push:.02}]],
 // Knees collapse before shoulders, leaving the figure prone.
 fallFront:[[0,{nL:[.55,0,.84],torso:[9,-5,2],aR:[-.6,-.7,.32],fR:[-.15,.35,.92],wR:[-.25,.74,.62],aL:[.6,-.62,.5],fL:[.05,.38,.92],...STAND}],
  [.22,{nL:[.65,.1,.76],torso:[24,2,0],hips:[10,0,-4],aR:[-.64,-.48,.58],fR:[-.12,.32,.94],wR:[-.65,.43,.63],aL:[.60,-.38,.70],fL:[.13,.47,.87],tL:[.13,-.65,.75],sL:[.08,-.58,-.81],tR:[-.17,-.65,.74],sR:[-.07,-.6,-.79],drop:.13,push:.06}],
  [.45,{nL:[.85,0,.52],torso:[14,3,0],hips:[36,0,-4],aR:[-.64,-.02,.77],fR:[-.34,.38,.86],wR:[-.96,.02,.28],aL:[.64,.03,.77],fL:[.32,.4,.85],tL:[.15,-.58,.80],sL:[.06,-.50,-.86],tR:[-.16,-.55,.82],sR:[-.06,-.51,-.86],drop:.28,push:.12}],
  [.68,{nL:[.88,0,.47],torso:[7,4,0],hips:[67,0,-5],aR:[-.75,.20,.63],fR:[-.26,.86,.42],wR:[-.93,.35,-.04],aL:[.75,.19,.63],fL:[.24,.88,.40],tL:[.18,-.83,.52],sL:[.05,-.83,-.55],tR:[-.15,-.85,.50],sR:[-.05,-.84,-.54],drop:.40,push:.22}],
  [.84,{nL:[.96,0,-.24],torso:[0,3,2],hips:[86,0,-3],aR:[-.75,.36,.55],fR:[-.22,.96,.14],wR:[-.98,.15,-.04],aL:[.78,.36,.51],fL:[.20,.96,.14],tL:[.17,-.98,.03],sL:[.05,-.99,-.04],tR:[-.16,-.98,.08],sR:[-.06,-.99,-.06],drop:.50,push:.25}],
  [1,{nL:[.97,0,-.24],torso:[0,3,2],hips:[90,0,-2],aR:[-.75,.37,.55],fR:[-.22,.96,.10],wR:[-.98,.15,-.02],aL:[.78,.38,.50],fL:[.18,.98,.10],tL:[.14,-.99,.02],sL:[.06,-.99,0],tR:[-.16,-.98,.07],sR:[-.08,-.99,-.02],drop:.51,push:.25}]],
 // Turn through half a circle to land on the right side.
 fallTurn:[[0,{nL:[.6,0,.8],torso:[-5,8,5],aR:[-.65,-.55,.5],fR:[-.35,.35,.87],wR:[-.3,.85,.42],aL:[.65,-.55,.5],fL:[.25,.45,.85],...STAND}],
  [.22,{nL:[.65,0,.76],torso:[-8,16,4],hips:[-8,35,8],aR:[-.78,-.35,.5],fR:[-.5,.48,.72],wR:[-.62,.65,.45],aL:[.74,-.18,.64],fL:[.28,.70,.65],tL:[.10,-.87,.48],sL:[.07,-.86,-.5],tR:[-.20,-.95,.25],sR:[-.05,-.90,-.42],drop:.06,push:-.04}],
  [.45,{nL:[.8,0,.6],torso:[-4,6,6],hips:[-12,84,29],aR:[-.84,-.16,.50],fR:[-.55,.62,.55],wR:[-.83,.54,.13],aL:[.72,.18,.66],fL:[.45,.70,.55],tL:[.15,-.65,.74],sL:[.05,-.7,-.71],tR:[-.20,-.8,.56],sR:[-.05,-.78,-.61],drop:.21,push:-.10}],
  [.68,{nL:[.85,0,.53],torso:[5,6,3],hips:[-8,136,61],aR:[-.7,.30,.65],fR:[-.25,.88,.40],wR:[-.55,.82,.16],aL:[.75,.15,.65],fL:[.5,.72,.48],tL:[.12,-.78,.61],sL:[.02,-.84,-.54],tR:[-.20,-.86,.48],sR:[-.05,-.92,-.35],drop:.38,push:-.19}],
  [.84,{nL:[.95,0,.31],torso:[6,3,1],hips:[-4,170,85],aR:[-.48,.55,.68],fR:[-.10,.92,.37],wR:[-.09,.99,.10],aL:[.35,.15,.92],fL:[.20,.16,.96],tL:[.05,-.86,.51],sL:[.04,-.93,-.32],tR:[-.06,-.98,.12],sR:[-.02,-.98,-.12],drop:.48,push:-.25}],
  [1,{nL:[.97,0,.24],torso:[6,0,0],hips:[-2,180,90],aR:[-.35,.58,.73],fR:[-.03,.98,.17],wR:[0,.99,.12],aL:[.30,.13,.94],fL:[.20,.12,.97],tL:[.05,-.86,.5],sL:[.04,-.94,-.32],tR:[-.06,-.99,.1],sR:[-.02,-.99,-.08],drop:.49,push:-.26}]],

 slash:[[0,{bR:[-.3,0,.95],nL:[.55,0,.84],torso:[4,-12,0],aR:[-.45,-.6,.35],fR:[-.1,.45,.9],wR:[-.1,.95,.25],...GUARD_L,...STAND}],
  [.34,{bR:[-.5,.75,.4],nL:[.45,0,.9],torso:[-8,-42,-4],aR:[-.75,.55,-.3],fR:[-.05,.85,-.5],wR:[.35,.35,-.87],...GUARD_L,...STAND,push:-.02}],
  [.52,{bR:[.35,-.9,.2],nL:[.4,.05,.92],torso:[14,8,2],aR:[-.45,.35,.82],fR:[-.05,.35,.93],wR:[.05,.62,.78],...GUARD_L,...LUNGE,push:.07}],
  [.62,{bR:[.8,-.55,.1],nL:[.2,.1,.97],torso:[24,30,4],aR:[.0,-.3,.95],fR:[.25,-.4,.88],wR:[.35,-.35,.87],aL:[.6,-.7,-.1],fL:[.2,-.5,.85],...LUNGE,push:.1}],
  [.78,{bR:[.75,-.2,-.6],nL:[.1,.1,.98],torso:[22,44,4],aR:[.3,-.65,.7],fR:[.6,-.55,.58],wR:[.85,-.45,.1],aL:[.6,-.7,-.2],fL:[.3,-.5,.8],...LUNGE,push:.09}],
  [1,{bR:[-.2,0,.95],nL:[.55,0,.84],torso:[6,0,0],aR:[-.4,-.65,.35],fR:[-.1,.3,.95],wR:[-.1,.9,.4],...GUARD_L,...STAND}]],
 thrust:[[0,{nL:[.5,0,.87],torso:[4,-20,0],aR:[-.45,-.75,-.2],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}],
  [.34,{nL:[.3,0,.95],torso:[-2,-44,0],aR:[-.5,-.5,-.75],fR:[-.2,-.05,.98],wR:[.05,.08,1],aL:[.25,-.35,.85],fL:[-.35,.05,.94],...STAND,push:-.04}],
  [.52,{nL:[.45,.05,.9],torso:[14,4,0],aR:[-.25,-.3,.9],fR:[0,-.05,1],wR:[.02,.0,1],aL:[.55,-.75,.1],fL:[.1,-.45,.88],...LUNGE,push:.09}],
  [.62,{nL:[.25,.1,.96],torso:[18,24,0],aR:[-.1,-.1,1],fR:[.05,-.05,1],wR:[.03,-.04,1],aL:[.6,-.75,-.2],fL:[.2,-.5,.85],...LUNGE,push:.13}],
  [.78,{nL:[.3,.05,.95],torso:[14,14,0],aR:[-.2,-.25,.95],fR:[0,-.05,1],wR:[.03,.02,1],aL:[.55,-.75,-.1],fL:[.15,-.4,.88],...LUNGE,push:.09}],
  [1,{nL:[.5,0,.87],torso:[4,-16,0],aR:[-.45,-.75,-.1],fR:[-.05,-.1,1],wR:[.1,.25,.97],aL:[.3,-.6,.6],fL:[-.35,-.05,.94],...STAND}]],
 shoot:[[0,{torso:[2,30,0],aR:[-.35,-.6,.7],fR:[-.1,-.1,1],wR:[0,.95,.3],aL:[.3,-.7,.6],fL:[-.6,.1,.8],...STAND}],
  [.34,{torso:[-2,55,0],aR:[-.8,.05,.55],fR:[-.85,.08,.5],wR:[.05,1,.02],aL:[.35,.0,.93],fL:[-.95,.12,.25],...STAND}],
  [.52,{torso:[-3,62,0],aR:[-.9,.08,.4],fR:[-.92,.1,.35],wR:[.05,1,.02],aL:[.92,.18,.3],fL:[-.9,.05,.42],...STAND}],
  [.62,{torso:[-1,62,0],aR:[-.9,.05,.42],fR:[-.92,.08,.35],wR:[.02,1,.12],aL:[.97,.05,.05],fL:[-.6,.3,.1],...STAND}],
  [.78,{torso:[1,55,0],aR:[-.85,-.15,.5],fR:[-.88,-.02,.45],wR:[0,.97,.22],aL:[.8,-.45,.1],fL:[-.35,.15,.7],...STAND}],
  [1,{torso:[2,30,0],aR:[-.35,-.6,.7],fR:[-.1,-.1,1],wR:[0,.95,.3],aL:[.3,-.7,.6],fL:[-.5,.1,.8],...STAND}]],
 // Two hands on a long haft: over the head and down in front. The left hand finds the haft by itself (see twoHands).
 chop:[[0,{bR:[-.4,.1,.9],torso:[4,-14,0],aR:[-.4,-.78,.4],fR:[.15,.3,.94],wR:[-.35,.85,.35],aL:[.4,-.75,.45],fL:[-.5,.05,.85],...STAND}],
  [.34,{bR:[0,.95,.3],torso:[-10,-22,-3],aR:[-.5,.75,.4],fR:[.25,.85,-.3],wR:[-.2,.35,-.9],aL:[.35,.75,.5],fL:[-.5,.8,.1],...STAND,push:-.03}],
  [.52,{bR:[.1,-.95,.25],torso:[14,0,0],aR:[-.35,.25,.9],fR:[.15,.0,1],wR:[.05,.4,.92],aL:[.3,.1,.95],fL:[-.45,-.1,.9],...LUNGE,push:.07}],
  [.62,{bR:[.1,-.95,-.3],torso:[26,8,0],aR:[-.25,-.4,.88],fR:[.2,-.35,.92],wR:[.08,-.3,.95],aL:[.3,-.55,.8],fL:[-.45,-.4,.8],...LUNGE,push:.1}],
  [.78,{bR:[.2,-.9,-.4],torso:[24,14,0],aR:[-.2,-.55,.8],fR:[.25,-.4,.88],wR:[.2,-.42,.88],aL:[.35,-.65,.65],fL:[-.4,-.35,.85],...LUNGE,push:.09}],
  [1,{bR:[-.4,.1,.9],torso:[5,-8,0],aR:[-.4,-.75,.42],fR:[.15,.25,.95],wR:[-.3,.8,.45],aL:[.4,-.75,.45],fL:[-.5,.05,.85],...STAND}]],
 // A crossbow points where he looks, level, with the left hand under the stock.
 crossbow:[[0,{torso:[3,-8,0],aR:[-.45,-.8,.25],fR:[.1,.15,.97],wR:[.08,-.1,1],aL:[.4,-.7,.55],fL:[-.35,.15,.9],...STAND}],
  [.34,{torso:[2,-14,0],aR:[-.6,-.55,.35],fR:[.2,.5,.85],wR:[.05,.04,1],aL:[.35,-.35,.85],fL:[-.4,.35,.85],...STAND}],
  [.52,{torso:[1,-14,0],aR:[-.62,-.52,.35],fR:[.2,.52,.83],wR:[.05,.05,1],aL:[.35,-.32,.88],fL:[-.4,.38,.83],...STAND}],
  [.62,{torso:[-6,-16,0],aR:[-.66,-.5,.2],fR:[.2,.6,.75],wR:[.05,.2,.98],aL:[.35,-.25,.88],fL:[-.4,.45,.8],...STAND,push:-.03}],
  [.78,{torso:[8,-6,0],aR:[-.45,-.8,.3],fR:[.2,.05,.97],wR:[.1,-.45,.88],aL:[.4,-.75,.45],fL:[-.4,-.05,.9],...STAND}],
  [1,{torso:[3,-8,0],aR:[-.45,-.8,.25],fR:[.1,.15,.97],wR:[.08,-.1,1],aL:[.4,-.7,.55],fL:[-.35,.15,.9],...STAND}]],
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
 // Yielding: he lets go, sinks to his knees and holds his hands together in front of him with his head down.
 kneel:[[0,{torso:[6,8,0],aR:[-.6,-.6,.45],fR:[-.2,.4,.85],aL:[.6,-.6,.45],fL:[.2,.4,.85],...STAND}],
  [.5,{torso:[14,4,0],aR:[-.4,-.85,.3],fR:[.25,-.05,.95],aL:[.4,-.85,.3],fL:[-.25,-.05,.95],tL:[.16,-.8,.6],sL:[0,-.85,-.6],tR:[-.12,-.95,.1],sR:[0,-.5,-.9]}],
  [1,{torso:[20,0,0],hips:[4,0,0],aR:[-.3,-.92,.28],fR:[.42,-.3,.86],aL:[.3,-.92,.28],fL:[-.42,-.3,.86],tL:[.2,-.97,.2],sL:[.04,-.1,-1],tR:[-.2,-.97,.2],sR:[-.04,-.1,-1]}]],
 // After a victory (visual ticket 7): the weapon goes up over his head and pumps, and the other arm swings out. Mages lift their staff, archers their bow, fighters both fists.
 cheer:[[0,{bR:[-.3,0,.95],nL:[.75,.1,.65],torso:[2,-8,2],aR:[-.62,.42,.42],fR:[-.1,.98,.2],wR:[-.12,.97,.2],aL:[.72,-.5,.3],fL:[.35,.6,.6],...STAND}],
  [1,{bR:[-.3,0,.95],nL:[.7,.45,.55],torso:[-9,4,-3],aR:[-.36,.92,.12],fR:[.02,1,.02],wR:[-.2,.97,-.05],aL:[.88,.12,.25],fL:[.45,.86,.2],...STAND}]],
 hit:[[0,{torso:[0,0,0],nL:[.5,0,.87]}],[.4,{nL:[.5,.15,.85],bR:[-.6,0,.8],torso:[-20,18,8],aR:[-.75,-.5,.1],fR:[-.5,.25,.8],wR:[-.55,.75,.35],aL:[.75,-.45,.2],fL:[.2,.3,.9],...STAND,push:-.05}],[1,{nL:[.5,0,.87],torso:[-4,4,2],...STAND}]],
 // Falling: he staggers, his knees give, he goes down on his back or his face and lies still. hips turns the whole body; the feet stop mattering.
 fallBack:[[0,{nL:[.6,.1,.8],torso:[-14,16,6],aR:[-.8,-.4,.2],fR:[-.4,.3,.85],aL:[.8,-.4,.2],fL:[.4,.4,.8],...STAND}],
  [.22,{nL:[.7,.2,.7],hips:[-16,8,4],torso:[-14,18,8],aR:[-.85,.1,.4],fR:[-.6,.6,.5],aL:[.85,.1,.4],fL:[.5,.7,.5],tL:[.12,-.85,.5],sL:[0,-.85,-.5],tR:[-.2,-.95,.2],sR:[-.05,-.8,-.6],drop:.05,push:-.05}],
  [.45,{nL:[.6,.3,.75],hips:[-48,10,6],torso:[-6,10,6],aR:[-.8,.45,.45],fR:[-.6,.7,.4],aL:[.85,.4,.35],fL:[.6,.7,.4],tL:[.14,-.6,.8],sL:[0,-.75,-.65],tR:[-.24,-.75,.6],sR:[-.05,-.7,-.7],push:-.18}],
  [.68,{nL:[.35,.1,.95],hips:[-84,12,4],torso:[6,6,4],aR:[-.9,.35,-.1],fR:[-.8,.55,.1],aL:[.95,.25,-.1],fL:[.7,.7,0],tL:[.2,-.75,.6],sL:[.05,-.9,-.4],tR:[-.25,-.95,.15],sR:[-.08,-.98,-.1],push:-.3}],
  [.84,{nL:[.12,0,1],hips:[-88,14,2],torso:[2,6,4],aR:[-.95,.1,-.18],fR:[-.9,.42,-.1],aL:[.95,-.1,-.18],fL:[.85,.5,-.1],tL:[.25,-.9,.3],sL:[.05,-.96,-.22],tR:[-.25,-.96,.05],sR:[-.1,-.99,-.03],push:-.32}],
  [1,{nL:[.05,0,1],hips:[-90,14,0],torso:[0,6,3],aR:[-.95,-.05,-.2],fR:[-.93,.35,-.12],aL:[.93,-.3,-.2],fL:[.9,.4,-.12],tL:[.28,-.95,.1],sL:[.06,-.98,-.12],tR:[-.24,-.97,.02],sR:[-.12,-.99,-.02],push:-.33}]]
};
const KEYS=['aR','fR','wR','bR','aL','fL','nL','tR','sR','tL','sL'],ease=x=>x*x*(3-2*x);
function sample(list,t){let i=0;while(i<list.length-2&&t>list[i+1][0])i++;let [t0,a]=list[i],[t1,b]=list[i+1]||list[i],k=t1>t0?ease(Math.max(0,Math.min(1,(t-t0)/(t1-t0)))):0,out={};
 for(let n of ['torso','hips']){let p=a[n]||[0,0,0],q=b[n]||[0,0,0];out[n]=p.map((v,j)=>v+(q[j]-v)*k)}
 for(let n of ['drop','push'])out[n]=(a[n]||0)+((b[n]||0)-(a[n]||0))*k;
 for(let n of KEYS){let p=a[n],q=b[n];if(!p&&!q)continue;out[n]={from:p?V(...p):null,to:q?V(...q):null,k}}
 return out}

// How he stands and walks: the clips give the legs and the sway, these put the arms, the weapon and the shield where they belong.
const CARRY={slash:{aR:[-.42,-.84,.3],fR:[-.14,.2,.97],wR:[-.14,.88,.42],bR:[-.3,0,.95]},thrust:{aR:[-.5,-.75,.35],fR:[-.1,.15,.98],wR:[-.05,1,.06]},shoot:{aR:[-.5,-.75,.4],fR:[-.1,.1,1],wR:[0,.96,.24]},
 cast:{aR:[-.5,-.72,.4],fR:[-.1,.2,.97],wR:[-.04,1,.08]},chop:{aR:[-.4,-.78,.4],fR:[.15,.25,.95],wR:[-.4,.85,.3],bR:[-.4,.1,.9]},crossbow:{aR:[-.45,-.82,.2],fR:[.1,.05,1],wR:[.12,-.3,.94]},punch:{},captive:{aR:[-.3,-.92,.28],fR:[.42,-.2,.88]}},
 GUARD={aL:[.5,-.8,.28],fL:[-.06,.1,1],nL:[.52,0,.85]};
// Reads a posed figure once and returns pose(move, t) and carry(style, t). Call after the figure stands in its Idle pose at its final size.
export function battleRig(root,{weapon,style='slash',two=false}={}){
 root.updateMatrixWorld(true);let bones={},order=[];root.traverse(o=>{if(o.isBone&&!bones[o.name]){bones[o.name]=o;order.push(o)}});
 for(let n of TRACKED)if(!bones[n])throw Error('Missing bone '+n);
 let Q=()=>new THREE.Quaternion(),P=()=>new THREE.Vector3(),inv=root.getWorldQuaternion(Q()).invert(),base=new Map(),at=n=>bones[n].getWorldPosition(P()),turnOf=o=>root.getWorldQuaternion(Q()).invert().multiply(o.getWorldQuaternion(Q()));
 for(let b of order)base.set(b,{world:turnOf(b),local:b.quaternion.clone(),parent:turnOf(b.parent)});
 let dir=(a,b)=>at(b).sub(at(a)).applyQuaternion(inv).normalize(),D={aR:dir('RightArm','RightForeArm'),fR:dir('RightForeArm','RightHand'),aL:dir('LeftArm','LeftForeArm'),fL:dir('LeftForeArm','LeftHand'),tR:dir('RightUpLeg','RightLeg'),sR:dir('RightLeg','RightFoot'),tL:dir('LeftUpLeg','LeftLeg'),sL:dir('LeftLeg','LeftFoot')};
 let hips=bones.Hips,hip0=hips.position.clone(),scale=hips.parent.getWorldScale(P()).y,height=at('Head').y-Math.min(at('LeftFoot').y,at('RightFoot').y);
 let held=heldPoints(root,bones.RightHand);
 if(style==='crossbow'&&held.length){let c=held.reduce((a,v)=>a.add(v),P()).normalize(),far=held.reduce((a,v)=>{let q=v.clone().addScaledVector(c,-v.dot(c));return q.lengthSq()>a.lengthSq()?q:a},P());D.wR=c;D.bR=far.normalize();if(D.bR.x<0)D.bR.negate()}
 else D.wR=(weapon||weaponDirection(root,bones.RightHand)||D.fR.clone()).clone();
 // An axe or a scythe has a side that cuts: the way the outer third of the weapon leans away from its haft.
 let reach=Math.max(0,...held.map(v=>v.dot(D.wR))),back=Math.max(0,...held.map(v=>-v.dot(D.wR)));
 if(style!=='crossbow'){let tip=held.filter(v=>v.dot(D.wR)>reach*.6),m=P();for(let v of tip)m.add(v.clone().addScaledVector(D.wR,-v.dot(D.wR)));if(tip.length&&m.divideScalar(tip.length).length()>.03*height)D.bR=m.clone().normalize()}
 let shield=shieldFrame(root,bones.LeftForeArm,height);
 let E=([p,y,r])=>Q().setFromEuler(new THREE.Euler(p*deg,y*deg,r*deg,'YXZ')),mix=(v,n)=>{let a=v.from||D[n],b=v.to||D[n],u=a.clone().lerp(b,v.k);if(u.lengthSq()<1e-4)u.copy(b);return u.normalize()},fixed=l=>{let o={};for(let k in l)o[k]={from:V(...l[k]),to:V(...l[k]),k:0};return o};
 // The turn that points a limb, and for the weapon hand also rolls the blade to where it should look.
 let aim=(p,n,frame)=>{let v=p[n];if(!v)return null;let u=mix(v,n),q=Q().setFromUnitVectors(D[n],u);if(n==='wR'&&D.bR){let want=style==='crossbow'?P().set(1,0,0):p.bR&&mix(p.bR,'bR');if(want){want.addScaledVector(u,-want.dot(u));let has=D.bR.clone().applyQuaternion(q);has.addScaledVector(u,-has.dot(u));if(want.lengthSq()>.02&&has.lengthSq()>.02){want.normalize();has.normalize();q.premultiply(Q().setFromAxisAngle(u,Math.atan2(P().crossVectors(has,want).dot(u),has.dot(want))))}}}return frame.clone().multiply(q)};
 let put=(n,a)=>{let b=bones[n];b.parent.updateMatrixWorld(true);b.quaternion.copy(turnOf(b.parent).invert().multiply(a.clone().multiply(base.get(b).world)));b.updateMatrixWorld(true)};
 let arm=(side,p,T)=>{let a=aim(p,'a'+side,T),f=aim(p,'f'+side,T),full=side==='R'?'Right':'Left';if(a)put(full+'Arm',a);if(f)put(full+'ForeArm',f);if(a||f)put(full+'Hand',side==='R'&&aim(p,'wR',T)||f||a)};
 // Last touches on a posed body: the left hand takes hold of a long haft, and the shield turns its face out and stays clear of the chest.
 let finish=(p,T,down)=>{let R=root.getWorldQuaternion(Q());
  if(two&&!down){let grip=back>.2*height?-Math.min(.3*height,back-.05*height):Math.min(.2*height,reach*.45),w=D.wR.clone().applyQuaternion(turnOf(bones.RightHand).multiply(base.get(bones.RightHand).world.clone().invert())).applyQuaternion(R),S=at('LeftArm'),goal=at('RightHand').addScaledVector(w,grip).sub(S),a=at('LeftForeArm').distanceTo(S),b=at('LeftHand').distanceTo(at('LeftForeArm')),d=Math.max(Math.abs(a-b)+.01,Math.min(a+b-.005,goal.length())),u=goal.normalize(),x=(a*a+d*d-b*b)/(2*d),h=Math.sqrt(Math.max(0,a*a-x*x)),out=P().set(.75,-.65,-.1).applyQuaternion(T).applyQuaternion(R);out.addScaledVector(u,-out.dot(u)).normalize();
   let elbow=u.clone().multiplyScalar(x).addScaledVector(out,h),Ti=R.clone().multiply(T).invert(),aL=elbow.clone().normalize().applyQuaternion(Ti),fL=u.clone().multiplyScalar(d).sub(elbow).normalize().applyQuaternion(Ti);arm('L',{aL:{from:aL,to:aL,k:0},fL:{from:fL,to:fL,k:0}},T)}
  if(shield){let n=mix(p.nL||fixed(GUARD).nL,'nL').applyQuaternion(T),up=P().set(0,1,0).applyQuaternion(T);up.addScaledVector(n,-up.dot(n)).normalize();let side=P().crossVectors(up,n),q=R.clone().multiply(Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(side,up,n))),elbow=at('LeftForeArm'),hand=at('LeftHand'),N=n.clone().applyQuaternion(R),tip=hand.clone().addScaledVector(hand.clone().sub(elbow).normalize(),.07*height),mid=elbow.clone().lerp(hand,.62);mid.addScaledVector(N,Math.max(...[elbow,hand,tip].map(v=>v.dot(N)))-mid.dot(N)+shield.behind+shield.gap*height).addScaledVector(up.clone().applyQuaternion(R),-shield.low*height);let f=bones.LeftForeArm;f.updateMatrixWorld(true);shield.group.quaternion.copy(f.getWorldQuaternion(Q()).invert().multiply(q));shield.group.position.copy(f.worldToLocal(mid))}
  root.updateMatrixWorld(true)};

 // The two new fall clips keep the weapon in the grasp without letting a long haft or heavy blade
 // drag below the body. The floor is the lowest visible body point, not a fixed world origin.

 let bodyMeshes=[],weaponMeshes=[];root.traverse(m=>{if(!m.isMesh||!shownIn(m))return;let under=false,onShield=false;
  for(let q=m.parent;q;q=q.parent){if(q===bones.RightHand)under=true;if(q===shield?.group)onShield=true}
  if(onShield)return;let n=m.userData.name||m.name||'',isWeapon=under&&!/finger|glove|gauntlet|thumb|claw|knuckle|hand guard|cuff|palm|real hands/i.test(n+' '+(m.parent?.name||''))&&style!=='punch';
  if(m.isSkinnedMesh&&/staff|spear|mace|hammer|axe|sword|blade|shaft|ruby socket|prong/i.test(n)&&!/hands|grip hand/i.test(n))isWeapon=true;
  (isWeapon?weaponMeshes:bodyMeshes).push(m)});
 let meshPoints=(meshes,fn)=>{let v=P();for(let m of meshes){if(m.isSkinnedMesh)m.skeleton.update();
  let n=m.geometry.attributes.position.count,step=Math.max(1,Math.floor(n/220));for(let i=0;i<n;i+=step){m.getVertexPosition(i,v);fn(v.applyMatrix4(m.matrixWorld))}}};
 let bodyFloor=()=>{let y=Infinity;meshPoints(bodyMeshes,v=>{y=Math.min(y,v.y)});return y};
 let weaponFloor=()=>{let y=Infinity;meshPoints(weaponMeshes,v=>{y=Math.min(y,v.y)});return y};
 let weaponTurn=()=>root.getWorldQuaternion(Q()).multiply(turnOf(bones.RightHand)).multiply(base.get(bones.RightHand).world.clone().invert());
 let setWeaponTurn=q=>{let a=root.getWorldQuaternion(Q()).invert().multiply(q);put('RightHand',a)};
 let moveRightHand=(target,q)=>{let S=at('RightArm'),a=at('RightForeArm').distanceTo(S),b=at('RightHand').distanceTo(at('RightForeArm')),goal=target.clone().sub(S);
  let d=Math.max(Math.abs(a-b)+.005,Math.min(a+b-.005,goal.length())),u=goal.normalize(),x=(a*a+d*d-b*b)/(2*d),z=Math.sqrt(Math.max(0,a*a-x*x)),R=root.getWorldQuaternion(Q()),out=at('RightForeArm').sub(S);
  out.addScaledVector(u,-out.dot(u)).normalize();if(out.lengthSq()<.01)out.set(-1,0,0).addScaledVector(u,u.x).normalize();
  let elbow=u.clone().multiplyScalar(x).addScaledVector(out,z),ri=R.clone().invert();
  put('RightArm',Q().setFromUnitVectors(D.aR,elbow.clone().normalize().applyQuaternion(ri)));
  put('RightForeArm',Q().setFromUnitVectors(D.fR,u.clone().multiplyScalar(d).sub(elbow).normalize().applyQuaternion(ri)));
  setWeaponTurn(q);root.updateMatrixWorld(true)};
 let clearFallenWeapon=()=>{if(!weaponMeshes.length||style==='punch')return;
  let q0=weaponTurn(),h=at('RightHand'),floor=bodyFloor(),chest=at('Spine'),invChest=bones.Spine.getWorldQuaternion(Q()).invert(),pts=[];
  meshPoints(weaponMeshes,v=>pts.push(v.clone().sub(h).applyQuaternion(q0.clone().invert())));
  let score=q=>{let y=Infinity,inside=0;for(let v of pts){let w=v.clone().applyQuaternion(q).add(h);y=Math.min(y,w.y);
   let p=w.sub(chest).applyQuaternion(invChest);if((p.x/(height*.10))**2+((p.y+height*.045)/(height*.135))**2+(p.z/(height*.075))**2<.9)inside++}
   return Math.min(0,y-floor-.005*height)*300/height-inside*.18-q.angleTo(q0)*.03};
  let best=q0,bestScore=score(q0);if(bestScore>=-1e-6)return;
  let old=D.wR.clone().applyQuaternion(q0),flat=old.clone().setY(0).normalize(),away=h.clone().sub(chest).setY(0).normalize();
  if(flat.lengthSq()<.01)flat.copy(away);if(flat.lengthSq()<.01)flat.set(1,0,0);
  for(let direction of [flat,away,flat.clone().negate(),away.clone().negate()])for(let pitch of [-.2,0,.2,.4])for(let roll of [0,Math.PI*.5,-Math.PI*.5,Math.PI]){
   if(direction.lengthSq()<.01)continue;let d=direction.clone().setY(pitch).normalize(),q=Q().setFromUnitVectors(old,d).multiply(q0);
   q.premultiply(Q().setFromAxisAngle(d,roll));let v=score(q);if(v>bestScore){bestScore=v;best=q}}
  setWeaponTurn(best);root.updateMatrixWorld(true);
  let gap=bodyFloor()-weaponFloor()+.005*height;if(gap>0)moveRightHand(at('RightHand').add(P().set(0,gap,0)),best)};
 // The staff foot lands at the strike. Short and long staves both keep the planted foot out of the ground.
 let plantStaff=t=>{if(!weaponMeshes.length||t<.48||t>.9)return;let w=t<.62?ease((t-.48)/.14):t>.78?ease((.9-t)/.12):1;
  let q=weaponTurn(),h=at('RightHand'),gap=weaponFloor()-bodyFloor();if(Math.abs(gap)<.003*height)return;
  let goal=h.clone().addScaledVector(P().set(0,-1,0),gap*(gap<0?1:w)),S=at('RightArm');
  if(gap>0){goal.x+=(S.x-goal.x)*w*.65;goal.z+=(S.z-goal.z)*w*.65}
  moveRightHand(goal,q)};
 return {bones,base,D,height,shield,rest(){for(let b of order)b.quaternion.copy(base.get(b).local);hips.position.copy(hip0)},
  // On top of a frame of Idle or Walk. arms false leaves the clip's own right arm, as on the lords.
  carry(t=0,arms=true){root.updateMatrixWorld(true);let T=turnOf(bones.Spine).multiply(base.get(bones.Spine).world.clone().invert()),p=fixed(CARRY[style]),g=fixed(GUARD),sway=.07*Math.sin(t*Math.PI*2);if(arms||two||style==='crossbow'){for(let k of ['aR','fR'])if(p[k])p[k].to.y+=sway,p[k].k=1;arm('R',p,T)}
   if(shield){g.fL.to.y-=sway;g.fL.k=1;arm('L',g,T)}else if(style==='captive')arm('L',fixed({aL:[.3,-.92,.28],fL:[-.42,-.2,.88]}),T);else if(style==='crossbow')arm('L',fixed({aL:[.4,-.72,.55],fL:[-.35,.0,.9]}),T);finish(g,T,false)},
  pose(move,t){let p=sample(MOVES[move],t);
   if(move==='block'){let guard=shield?{wR:[-.38,.84,.27]}:style==='punch'?{aR:[-.43,.23,.87],fR:[.08,.76,.64],aL:[.43,.23,.87],fL:[-.08,.76,.64]}:null;
    if(guard)for(let [n,v] of Object.entries(guard))p[n]={from:p[n]?.from||D[n],to:V(...v),k:ease(Math.max(0,Math.min(1,t)))}}
   let A=new Map(),H=E(p.hips),third=E(p.torso.map(v=>v/3)),T=H.clone();
   A.set('Hips',H);for(let n of ['Spine02','Spine01','Spine'])A.set(n,T=T.clone().multiply(third));
   // The head keeps looking ahead: it takes back most of the chest's turn.
   let look=H.clone().multiply(E(p.torso.map((v,i)=>v*[.5,.25,.5][i])));A.set('neck',look);A.set('Head',look);
   A.set('RightShoulder',T);A.set('LeftShoulder',T);for(let [n,k] of [['RightArm','aR'],['RightForeArm','fR'],['LeftArm','aL'],['LeftForeArm','fL']])A.set(n,aim(p,k,T)||T);
   A.set('RightHand',p.wR&&aim(p,'wR',T)||A.get('RightForeArm'));A.set('LeftHand',A.get('LeftForeArm'));
   for(let [n,k] of [['RightUpLeg','tR'],['RightLeg','sR'],['LeftUpLeg','tL'],['LeftLeg','sL']])A.set(n,aim(p,k,H)||H);
   let flat=FALLS.has(move)?Math.max(Math.abs(p.hips[0]),Math.abs(p.hips[2]))>30:Math.abs(p.hips[0])>30;A.set('RightFoot',flat?A.get('RightLeg'):Q());A.set('LeftFoot',flat?A.get('LeftLeg'):Q());
   let world=new Map();for(let b of order){let B=base.get(b),pw=world.get(b.parent)||B.parent,a=A.get(b.name);let w=a?a.clone().multiply(B.world):pw.clone().multiply(B.local);world.set(b,w);b.quaternion.copy(pw.clone().invert().multiply(w))}
   let off=P().set(0,-p.drop*height,p.push*height).applyQuaternion(root.getWorldQuaternion(Q())),pinv=hips.parent.getWorldQuaternion(Q()).invert();hips.position.copy(hip0).add(off.applyQuaternion(pinv).divideScalar(scale||1));
   root.updateMatrixWorld(true);finish(p,T,FALLS.has(move));if(move==='cast2')plantStaff(t);if((move==='fallFront'||move==='fallTurn')&&t>.2)clearFallenWeapon()}}}

// Under a long robe the trousers and knees only poke through the cloth, so they are left out. The shirt between belt and shoulders stays, in the robe's own cloth.
export function robe(o){let part=m=>m.name+' '+(m.parent?.name||''),long=null;o.traverse(m=>{if(m.isMesh&&/garments/i.test(part(m))&&/robe/i.test(m.material?.name||''))long=m});
 o.traverse(m=>{if(!m.isMesh)return;if(/trousers|kneecap|boot_cuff|boot_wrap/i.test(m.name.replace(/ /g,'_'))){m.visible=false;return}if(!/garments/i.test(part(m))||!/undershirt/i.test(m.material?.name||''))return;
  let g=m.geometry,I=g.attributes.skinIndex,W=g.attributes.skinWeight;if(!I||!m.skeleton){m.visible=false;return}let get=['getX','getY','getZ','getW'],leg=i=>{let w=0;for(let f of get)if(/Leg|Foot|Toe/.test(m.skeleton.bones[I[f](i)]?.name||''))w+=W[f](i);return w>.3},ix=g.index?Array.from(g.index.array):Array.from({length:g.attributes.position.count},(_,i)=>i),keep=[];for(let i=0;i<ix.length;i+=3)if(!leg(ix[i])&&!leg(ix[i+1])&&!leg(ix[i+2]))keep.push(ix[i],ix[i+1],ix[i+2]);
  if(!keep.length){m.visible=false;return}m.geometry=g.clone();m.geometry.setIndex(keep);if(long)m.material=long.material})}

// Troop gear: GearA and GearB parts show with their own piece only; NoGear parts make room for one. fig.gear is 'a', 'b' or nothing.
// Four heads for each ordinary troop: the parts named Look0 to Look3 (after the tier, where there is one). One is shown at a time; asked again it switches.
export function showLook(o,k=0){let some=false;o.traverse(n=>{let m=lookOf(n);if(!m)return;some=true;if(!n.userData.tucked){n.userData.tucked=true;tuckHair(n)}});if(some){o.userData.look=k;dress(o)}return some}
const lookOf=n=>/^(?:Tier\d[ _]+)?Look(\d)/.exec(n.name||''),vetOf=n=>/^(?:Tier\d[ _]+)?(?:Look\d[ _]+)?(?:(?:No)?Gear[AB]?[ _]+)?Vet[ _]/.test(n.name||'');
// Face, name and gear decide together what is seen. A named troop's helmet ("Tier1 Look2 Vet ...") takes the place of everything else called "Tier1 Look2 ...".
function dress(o){let vet=!!o.userData.vet,k=o.userData.look,own=n=>/^Tier\d[ _]+Look\d/.exec(n.name||'')?.[0].replace(/_/g,' '),fresh=new Set();if(vet)o.traverse(n=>{if(vetOf(n)&&own(n))fresh.add(own(n))});
 o.traverse(n=>{let m=lookOf(n),v=vetOf(n);if(!m&&!v)return;let base=n.userData.wornOn??=n.visible;n.visible=base&&(!v||vet)&&(!m||k==null||+m[1]===k)&&!(vet&&!v&&fresh.has(own(n)))})}
// Under a raised hood the back of the hair would poke through the cloth, so it is drawn in a little.
function tuckHair(look){let kind=(m,re)=>re.test([].concat(m.material||[]).map(x=>x.name).join(' ')),hood=-1e9,hair=[],top=m=>{let p=m.geometry.attributes.position,y=-1e9;for(let i=0;i<p.count;i++)y=Math.max(y,p.getY(i));return y};look.traverse(m=>{if(!m.isMesh)return;if(kind(m,/^HouseHood/))hood=Math.max(hood,top(m));else if(kind(m,/natural hair/))hair.push(m)});for(let m of hair)if(hood>top(m)){let p=m.geometry.attributes.position;for(let i=0;i<p.count;i++)if(p.getZ(i)<0)p.setXYZ(i,p.getX(i)*.86,p.getY(i),p.getZ(i)*.72);p.needsUpdate=true}}
// What only a named troop wears (RANKS_AND_ARMOR.md): parts with "Vet" in their name, after tier, face or gear. Everyone else is drawn without them.
export function showVet(o,on=false){let some=false;o.traverse(n=>{if(vetOf(n))some=true});o.userData.vet=!!on;dress(o);return some}
export function showGear(o,gear){o.traverse(n=>{let m=/^(No)?Gear([AB])?(?![a-z])/.exec(n.name||'');if(!m)return;let on=!!gear&&(!m[2]||m[2].toLowerCase()===gear);if(m[1]?on:!on)n.visible=false})}
function shownIn(m){for(let o=m;o;o=o.parent)if(!o.visible)return false;return true}
// Points of whatever he holds in his right hand, measured from the hand in the figure's own space. The hand itself is left out.
function heldPoints(root,hand){let h=hand.getWorldPosition(new THREE.Vector3()),inv=root.getWorldQuaternion(new THREE.Quaternion()).invert(),out=[],v=new THREE.Vector3();
 root.traverse(m=>{if(!m.isMesh||!shownIn(m)||/finger|glove|gauntlet|thumb|claw|knuckle|hand guard|cuff|real hands/i.test(m.name+' '+(m.parent?.name||'')))return;let pos=m.geometry.attributes.position,skin=m.isSkinnedMesh,ji=skin&&m.skeleton.bones.indexOf(hand),si=m.geometry.attributes.skinIndex,sw=m.geometry.attributes.skinWeight,under=false;for(let p=m.parent;p;p=p.parent)if(p===hand)under=true;if(!skin&&!under)return;
  if(skin)m.skeleton.update();let step=Math.max(1,Math.floor(pos.count/200));for(let i=0;i<pos.count;i+=step){if(skin&&!under){let w=0;for(let k=0;k<4;k++)if(si.getComponent(i,k)===ji)w+=sw.getComponent(i,k);if(w<.9)continue}m.getVertexPosition(i,v);out.push(v.clone().applyMatrix4(m.matrixWorld).sub(h).applyQuaternion(inv))}});return out}
// Finds the shield on the left forearm and gives it a frame of its own (x across, y up, z the way its face looks), so a pose can turn it freely.
// The models strap it to the inside of the arm, where half of it ends up inside the chest.
function shieldFrame(root,arm,height){let inv=root.getWorldQuaternion(new THREE.Quaternion()).invert(),parts=[],v=new THREE.Vector3();
 let some=false;arm.traverse(m=>{if(!m.isMesh||!shownIn(m))return;let label=m.name+' '+[].concat(m.material).map(x=>x?.name).join(' ');for(let p=m.parent;p&&p!==arm;p=p.parent)label+=' '+p.name;if(/fragment/i.test(label)||!/shield(?!guard|bearer)/i.test(label)&&/sleeve|elbow|vambrace|forearm|chainmail|cuff|bracer|gauntlet|glove|finger|paint|wrap|thumb|plate|lame/i.test(label))return;parts.push(m);if(/shield|round boss/i.test(label))some=true});if(!some)return null;
 let pts=[],front=new THREE.Vector3(),rear=new THREE.Vector3(),nf=0,nr=0;for(let m of parts){let pos=m.geometry.attributes.position,step=Math.max(1,Math.floor(pos.count/160)),strap=/strap|binding|backing/i.test(m.name),face=/face|enamel|field|boss|artwork/i.test(m.name);for(let i=0;i<pos.count;i+=step){v.fromBufferAttribute(pos,i).applyMatrix4(m.matrixWorld);let q=v.clone().applyQuaternion(inv);if(!/strap|binding|arm[ _]loop/i.test(m.name))pts.push(q);if(strap){rear.add(q);nr++}else if(face){front.add(q);nf++}}}
 let c=new THREE.Vector3();for(let q of pts)c.add(q);c.divideScalar(pts.length);let C=[0,0,0,0,0,0];for(let q of pts){let x=q.x-c.x,y=q.y-c.y,z=q.z-c.z;C[0]+=x*x;C[1]+=x*y;C[2]+=x*z;C[3]+=y*y;C[4]+=y*z;C[5]+=z*z}
 let mul=(M,q)=>new THREE.Vector3(M[0]*q.x+M[1]*q.y+M[2]*q.z,M[1]*q.x+M[3]*q.y+M[4]*q.z,M[2]*q.x+M[4]*q.y+M[5]*q.z),power=(M,q)=>{for(let i=0;i<200;i++)q=mul(M,q).normalize();return q},tr=C[0]+C[3]+C[5],flip=[tr-C[0],-C[1],-C[2],tr-C[3],-C[4],tr-C[5]];
 let n=power(flip,new THREE.Vector3(.41,.53,.74)),up=power(C,new THREE.Vector3(.2,1,.1));up.addScaledVector(n,-up.dot(n)).normalize();
 let size=Math.max(...pts.map(q=>Math.abs(q.clone().sub(c).dot(up))));if(size<.09*height){for(let m of parts)m.visible=false;return null}
 let out=nf&&nr?front.divideScalar(nf).sub(rear.divideScalar(nr)):nf?front.divideScalar(nf).sub(c):n;if(out.dot(n)<0)n.negate();
 let side=new THREE.Vector3().crossVectors(up,n),wide=Math.max(...pts.map(q=>Math.abs(q.clone().sub(c).dot(side))));
 // A round shield has no top; keep the way it hung. A pointed one is widest near the top.
 if(size/wide<1.08){up.set(0,1,0).addScaledVector(n,-n.y).normalize();if(!up.lengthSq())up.set(0,0,1)}else{let hi=0,lo=0;for(let q of pts){let d=q.clone().sub(c),y=d.dot(up),x=Math.abs(d.dot(side));if(y>size*.45)hi=Math.max(hi,x);else if(y<-size*.45)lo=Math.max(lo,x)}if(Math.abs(hi-lo)>.06*wide?lo>hi:up.y<0)up.negate()}
 side.crossVectors(up,n);let group=new THREE.Group();group.name='Shield frame';let middle=0;{let hiY=-1e9,loY=1e9;for(let q of pts){let y=q.clone().sub(c).dot(up);hiY=Math.max(hiY,y);loY=Math.min(loY,y)}middle=(hiY+loY)/2}c.addScaledVector(up,middle);
 let R=inv.clone().invert(),world=c.clone().applyQuaternion(R),q=R.clone().multiply(new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(side,up,n)));group.quaternion.copy(arm.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(q));group.position.copy(arm.worldToLocal(world.clone()));arm.add(group);group.updateMatrixWorld(true);for(let m of parts)group.attach(m);
 // A tower shield is bent like a roof tile: only its middle has to clear the arm, and it hangs lower than the others, from chin to shin.
 let tall=size>.3*height&&size/wide>1.5,behind=0;for(let q2 of pts){let d=q2.clone().sub(c);if(!tall||Math.abs(d.dot(side))<.35*wide)behind=Math.max(behind,-d.dot(n))}// Loops for the arm stand off the board: his arm goes through them, so the board comes close.
 return {group,behind,size,low:tall?.17:.02,gap:parts.some(m=>/arm[ _]loop/i.test(m.name))?.005:.03}}

// The way the weapon points from his right hand: toward the farthest point of whatever moves with that hand, preferring the upper end.
export function weaponDirection(root,hand){let h=hand.getWorldPosition(new THREE.Vector3()),inv=root.getWorldQuaternion(new THREE.Quaternion()).invert(),best=null,score=.3,v=new THREE.Vector3(),haft=hand.userData.haft;
 root.traverse(m=>{if(!m.isMesh||!shownIn(m)||haft&&![m,m.parent].some(n=>(n.userData?.name||n.name)===haft))return;let pos=m.geometry.attributes.position,skin=m.isSkinnedMesh,ji=skin&&m.skeleton.bones.indexOf(hand),si=m.geometry.attributes.skinIndex,sw=m.geometry.attributes.skinWeight,under=false;for(let p=m.parent;p;p=p.parent)if(p===hand)under=true;if(!skin&&!under)return;
  if(skin)m.skeleton.update();for(let i=0;i<pos.count;i+=3){if(skin&&!under){let w=0;for(let k=0;k<4;k++)if(si.getComponent(i,k)===ji)w+=sw.getComponent(i,k);if(w<.9)continue}m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld).sub(h);let d=v.length()+Math.sign(v.y)*Math.min(.35,Math.abs(v.y)*.5);if(d>score){score=d;best=v.clone()}}});
 return best?best.applyQuaternion(inv).normalize():null}
// A lord's second weapon (HOUSE_ART.md, ticket 17): his figure stays as it is, the parts named in "hide" go, and what the small file holds under
// RightHand, LeftHand or LeftForeArm is put on that same bone. A scythe points where its haft does, not at the tip of its blade: "haft" names that part.
export function takeArms(o,arms,hide=[],haft){let gone=new Set();o.traverse(n=>{let name=n.userData?.name||n.name;if(hide.includes(name)){n.visible=false;gone.add(name)}});let lost=hide.filter(n=>!gone.has(n));if(lost.length)throw Error('nothing to hide called '+lost.join(', '));
 for(let from of [...arms.children]){let bone=null,name=from.userData?.name||from.name;o.traverse(n=>{if(n.isBone&&(n.userData?.name||n.name)===name)bone??=n});if(!bone)throw Error('no bone called '+name);if(haft)bone.userData.haft=haft;for(let part of [...from.children])bone.add(part)}}

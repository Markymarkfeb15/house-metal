// Native decorative campaign models, no gameplay effects.
import * as T from 'three';
import {GLTFExporter} from 'three/examples/jsm/exporters/GLTFExporter.js';
import {mergeGeometries,mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import fs from 'node:fs/promises';
globalThis.FileReader=class{readAsArrayBuffer(b){b.arrayBuffer().then(r=>{this.result=r;this.onloadend()})}};
const out='assets/battle3d/models/scenery';
const houses=['stone'];
const kinds=['stables-long','magetower-rooftop'];
const profiles={
 crimson:{roof:'hipped-gable',wall:'round-arcade',tower:'round-cone'},
 raven:{roof:'gothic',wall:'pointed-gothic',tower:'square-pyramid'},
 thorn:{roof:'tudor',wall:'ivy-timber',tower:'timber-gable'},
 sun:{roof:'solar-dome',wall:'round-columns',tower:'dome'},
 dragon:{roof:'parapet-dome',wall:'rose-pilasters',tower:'lantern-dome'},
 moon:{roof:'marble-dome',wall:'white-arcade',tower:'low-dome'},
 wolf:{roof:'timber-shingle',wall:'heavy-timber',tower:'timber-gable'},
 crown:{roof:'slate-hip',wall:'white-ashlar',tower:'tiered-cone'},
 stone:{roof:'round-parapet',wall:'round-masonry',tower:'round-low'},
 ashborne:{roof:'spear-pyramid',wall:'angular-buttress',tower:'square-pyramid'},
 vein:{roof:'copper-hip',wall:'square-pilasters',tower:'square-hip'},
 shade:{roof:'crenel-parapet',wall:'stepped-ashlar',tower:'square-crenel'},
 free:{roof:'rough-gable',wall:'plain-timber',tower:'timber-gable'}
};
const houseSlopes={ashborne:1.32,char:1.26,crimson:1.04,crown:.92,dragon:1.20,free:1.15,frost:1.48,metal:.70,moon:.90,raven:1.42,shade:.64,stone:.76,sun:.92,thorn:1.16,vein:1.05,wolf:1.34};
const palette={
 stone:0xa59a86,stoneDark:0x776f61,plaster:0xc5ac88,wood:0x6b4b34,woodDark:0x42372e,
 roof:0x756152,slate:0x424e59,roofRed:0x9b624c,door:0x332b23,trim:0xbfb29b,
 gold:0xbda36c,iron:0x46474b,ember:0xffa04c,crystal:0x7cc5cf,HouseCloth:0xd0b8a0,
 straw:0xb19a58,earth:0x8f815d,horse:0x9d6945,horseDark:0x49352b,mane:0x322921,donkey:0x777a7c,donkeyMuzzle:0xc2b7a5,horseCream:0xcab081,horseCreamDark:0x7a6047,glassBlue:0x46a4cd,glassRose:0x9c4b78,glassAmber:0xdcae46,glassGlow:0x78e1ea,anvilSteel:0x555e69,yard:0x95856c,ashlarA:0xb1b1a7,ashlarB:0xc0c0b2,ashlarC:0x93968e,roofRib:0x556e36
};
const mats=Object.fromEntries(Object.entries(palette).map(([name,color])=>[name,new T.MeshStandardMaterial({name,color,roughness:name==='crystal'||name.startsWith('glass')?.32:.82,metalness:name==='iron'?.35:0,emissive:name==='ember'?0xe37212:name==='crystal'?0x2d888b:name==='glassGlow'?0x2cacc8:0,emissiveIntensity:name==='ember'?.85:name==='crystal'?.36:name==='glassGlow'?.55:0})]));
function make(kind,level,style="base"){
 const parts={},group=new T.Group();group.name='CivicTier'+level;const slope=houseSlopes[style]||1;
 const upper=Math.max(0,level-3),raise=upper*.19;
 const shape=(g,x,y,z,m,rot=0)=>{g.rotateY(rot);g.translate(x,y,z);(parts[m]??=[]).push(g.index?g.toNonIndexed():g)};
 const box=(x,y,z,w,h,d,m)=>shape(new T.BoxGeometry(w,h,d),x,y,z,m);
 const cyl=(x,y,z,r,r0,h,m,n=8)=>shape(new T.CylinderGeometry(r,r0,h,n),x,y,z,m);
 const oval=(x,y,z,rx,ry,rz,m,tilt=0)=>{let g=new T.SphereGeometry(1,10,7);g.scale(rx,ry,rz);g.rotateZ(tilt);shape(g,x,y,z,m)};

 const profile=profiles[style],heritage=!profile;
 function roofGeometry(x,y,z,w,d,h,m,ridge=1){let z0=d*.5,zr=z0*ridge,p=[[-w/2,0,-z0],[w/2,0,-z0],[0,h,-zr],[-w/2,0,z0],[w/2,0,z0],[0,h,zr]],f=[[0,1,2],[3,5,4],[0,3,4],[0,4,1],[0,2,5],[0,5,3],[1,4,5],[1,5,2]],a=[];for(let t of f)for(let k of t.slice().reverse())a.push(...p[k]);let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(a,3));g.computeVertexNormals();g.setAttribute('uv',new T.Float32BufferAttribute(new Array(a.length/3*2).fill(0),2));shape(g,x,y,z,m);}
 function domeRoof(x,y,z,w,d,h,m,kind){
  let g=new T.SphereGeometry(1,14,6,0,Math.PI*2,0,Math.PI/2);g.scale(w*.5,h*1.13,d*.5);shape(g,x,y,z,m);
  box(x,y+h*1.10,z,.09,.20,.09,'gold');
  if(kind==='solar-dome'){for(let a=0;a<8;a++){let t=a*Math.PI/4;let rib=new T.SphereGeometry(1,4,5,t-.025,.05,0,Math.PI/2);rib.scale(w*.505,h*1.134,d*.505);shape(rib,x,y,z,'gold')}box(x,y+.012,z,w*.88,.075,d*.88,'trim')}
  if(kind==='parapet-dome'){for(let sign of [-1,1]){box(x+sign*w*.43,y+.10,z,.12,.20,d*.82,'stone');box(x,y+.10,z+sign*d*.43,w*.82,.20,.12,'stone');for(let j=0;j<3;j++){box(x+sign*w*.43,y+.225,z+(j-1)*d*.31,.14,.17,d*.13,'trim');box(x+(j-1)*w*.31,y+.225,z+sign*d*.43,w*.13,.17,.14,'trim')}}}
  if(kind==='marble-dome'){let trim=new T.CylinderGeometry(1,1,.065,14);trim.scale(w*.48,1,d*.48);shape(trim,x,y+.04,z,'gold');let ring=new T.CylinderGeometry(1,1,.045,14);ring.scale(w*.44,1,d*.44);shape(ring,x,y+h*.24,z,'trim')}
 }
 function roof(x,y,z,w,d,h,m){
  if(heritage){roofGeometry(x,y,z,w,d,h,m,1);return;}
  const r=profile.roof;
  if(['solar-dome','parapet-dome','marble-dome'].includes(r)){domeRoof(x,y,z,w,d,h,m,r);return;}
  if(r==='round-parapet'){
   // Low rounded green crown, stepped masonry coping.
   let disk=new T.CylinderGeometry(1,1,.14,16);disk.scale(w*.5,1,d*.5);shape(disk,x,y+.07,z,'trim');
   let g=new T.SphereGeometry(1,16,7,0,Math.PI*2,0,Math.PI/2);g.scale(w*.5,h,d*.5);shape(g,x,y,z,m);
   let lip=new T.CylinderGeometry(1,1,.045,16);lip.scale(w*.48,1,d*.48);shape(lip,x,y+.12,z,'roof');
   for(let k=1;k<=3;k++){let t=k*Math.PI/9,rad=Math.cos(t),r=.018,ring=new T.TorusGeometry(1,r,4,24);ring.rotateX(Math.PI/2);ring.scale(w*.50*rad,1,d*.50*rad);shape(ring,x,y+h*Math.sin(t),z,'roofRib')}
   for(let k=0;k<6;k++){let a=k*Math.PI/3,g=new T.SphereGeometry(1,3,6,a-.024,.048,0,Math.PI/2);g.scale(w*.503,h*1.004,d*.503);shape(g,x,y,z,'roofRib')}
   if(level>=4){let disk2=new T.CylinderGeometry(1,1,.09,20);disk2.scale(w*.492,1,d*.492);shape(disk2,x,y+.16,z,'ashlarB')}

   return;
  }
  if(r==='crenel-parapet'){
   box(x,y+.12,z,w,.24,d,'stoneDark');box(x,y+h*.43,z,w*.84,h*.30,d*.84,'stone');
   for(let q of [-1,1]){box(x+q*w*.45,y+h*.63,z,w*.10,h*.18,d*.96,'trim');box(x,y+h*.63,z+q*d*.45,w*.96,h*.18,d*.10,'trim');
    for(let j=0;j<4;j++){box(x+q*w*.44,y+h*.89,z+(j-1.5)*d*.24,w*.12,h*.22,d*.13,'stone');box(x+(j-1.5)*w*.24,y+h*.89,z+q*d*.44,w*.13,h*.22,d*.12,'stone')}}
   return;
  }
  let ridge=['hipped-gable','slate-hip','copper-hip'].includes(r)?(r==='hipped-gable'?.60:r==='slate-hip'?.30:.49):r==='spear-pyramid'?.03:r==='gothic'?.82:r==='timber-shingle'?.95:r==='rough-gable'?.91:1;
  roofGeometry(x,y,z,w,d,h,m,ridge);
  // Each roof's construction silhouette and trim differ; no recolor-only variants.
  if(r==='gothic'){for(let q of [-1,1]){let g=new T.BoxGeometry(Math.hypot(w*.50,h),.053,.065);g.rotateZ(q===1?-Math.atan2(h,w*.5):Math.atan2(h,w*.5));shape(g,x+q*w*.25,y+h*.50,z+d*.48,'trim')}}
  if(['timber-shingle','rough-gable','tudor'].includes(r)){let n=r==='timber-shingle'?6:r==='rough-gable'?3:5;for(let j=1;j<=n;j++){let f=j/(n+1),xx=w*.5*(1-f),yy=y+h*f;for(let q of [-1,1])box(x+q*xx,yy,z,.038,.040,d*(.91-f*.06),r==='rough-gable'?'woodDark':'trim')}}
  if(r==='spear-pyramid'){for(let q of [-1,1]){let g=new T.BoxGeometry(Math.hypot(w*.50,h),.06,.06);g.rotateZ(q===1?-Math.atan2(h,w*.5):Math.atan2(h,w*.5));shape(g,x+q*w*.25,y+h*.50,z,'roofRed')}}
  if(['slate-hip','copper-hip','hipped-gable'].includes(r)){for(let q of [-1,1])box(x+q*w*.47,y+.038,z,.055,.075,d*.86,r==='copper-hip'?'gold':'trim');box(x,y+h+.025,z,.085,.06,d*ridge,'trim')}
 }
 function arch(cx,by,z,r,t,depth,mat='trim'){
  for(let j=0;j<9;j++){let a=(j+.5)*Math.PI/9,g=new T.BoxGeometry(r*.36+t*.20,t,depth);g.rotateZ(a+Math.PI/2);shape(g,cx+Math.cos(a)*r,by+Math.sin(a)*r,z,j===4?'gold':mat)}
  for(let side of [-1,1])box(cx+side*r,by*.50,z,t,by,depth,mat);
 }
 function brace(x1,y1,x2,y2,z,m,thick=.075){let dx=x2-x1,dy=y2-y1,g=new T.BoxGeometry(Math.hypot(dx,dy),thick,.085);g.rotateZ(Math.atan2(dy,dx));shape(g,(x1+x2)/2,(y1+y2)/2,z,m)}
 function hall(x,z,w,d,h,wall,roofmat,doors=1){if(heritage){box(x,.09,z,w+.1,.18,d+.1,'stoneDark');box(x,h/2+.1,z,w,h,d,wall);roof(x,h+.08,z,w+.23,d+.2,w*.30*slope,roofmat);box(x,h+.08,z+d/2+.04,w+.11,.12,.13,'woodDark');box(x,h*.5+.1,z+d/2+.056,w,.08,.09,'wood');
 for(let j=0;j<doors;j++){let u=x+(j-(doors-1)/2)*w*.45;box(u,.1+h*.30,z+d/2+.04,w*.20,h*.60,.10,'door');box(u-w*.12,.1+h*.3,z+d/2+.09,.08,h*.62,.08,'woodDark');box(u+w*.12,.1+h*.3,z+d/2+.09,.08,h*.62,.08,'woodDark')}
 for(let side of [-1,1]){box(x+side*w*.45,h*.55,z+d/2+.07,.1,h,.10,'wood');box(x+side*w*.49,h*.63,z-d*.2,.045,.34,.30,'door')}
 // Spaced ridge and eave tile lines.
 for(let j=0;j<7;j++)box(x,h+.08+w*.30*slope,z-d*.46+j*d*.15,.13,.065,d*.09,style==='base'?'trim':'slate');
 if(['metal','stone','shade','crown'].includes(style)){for(let sign of [-1,1]){box(x+sign*w*.48,h+.19,z,w*.045,.24,d+.15,'stoneDark');for(let k=0;k<4;k++)box(x+sign*w*.48,h+.33,z-d*.43+k*d*.28,w*.07,.12,d*.09,'stone');}}

 return;}
 const a=profile.wall,F=z+d/2+.055;
 box(x,.09,z,w+.1,.18,d+.1,'stoneDark');box(x,h/2+.1,z,w,h,style==='stone'?d-.10:d,wall);roof(x,h+.08,z,w+.23,d+.2,w*.30*slope,roofmat);
 if(style==='stone'){
  // Actual relief ashlar front: window/door negative spaces and round recessed arches.
  let doorCenters=Array.from({length:doors},(_,j)=>x+(j-(doors-1)/2)*w*.45);
  const bottom=.18,head=h*.54,rr=Math.min(.16,w*.115),rows=Math.max(3,Math.round(h/.22)),dy=(h-.16)/rows;
  const fz=z+d*.5;
  for(let row=0;row<rows;row++){
   let y0=bottom+row*dy,yt=y0+dy-.024,left=x-w*.5,step=Math.max(.23,w*.20),intervals=[[left,left+w]];
   for(let u of doorCenters){if(y0>head+rr)continue;let r=y0<=head?rr:Math.sqrt(Math.max(0,rr*rr-(y0-head)**2));
    intervals=intervals.flatMap(([a,b])=>[[a,Math.min(b,u-r-.035)],[Math.max(a,u+r+.035),b]].filter(([a,b])=>b-a>.035))}
   for(let j=-1;j<9;j++){let a=left+j*step-(row%2)*step*.5,b=a+step-.025;for(let [lo,hi] of intervals){let l=Math.max(a,lo+.012),r=Math.min(b,hi-.012);if(r-l>.025)box((l+r)/2,(y0+yt)/2,fz+.010,r-l,yt-y0,.065,['ashlarA','ashlarB','ashlarC'][(row*7+(j+1)*3)%3])}}
  }
  for(let u of doorCenters){
   box(u,(head+.12)/2,fz-.035,rr*1.94,head-.12,.025,'door');
   for(let j=0;j<11;j++){let a=(j+.5)*Math.PI/11,g=new T.BoxGeometry(rr*.31+.02,.067,.12);g.rotateZ(a+Math.PI/2);shape(g,u+Math.cos(a)*(rr+.035),head+Math.sin(a)*(rr+.035),fz+.023,'ashlarB')}
   for(let q of [-1,1])box(u+q*(rr+.03),(.13+head)/2,fz+.022,.068,head-.13,.12,'ashlarB');
   box(u,.126,fz+.065,rr*2.55,.075,.13,'trim');
  }
  // Pale dressed masonry corner columns, deep belt courses; native stonehold styling.
  for(let q of [-1,1]){let u=x+q*w*.43;cyl(u,h*.49+.11,fz-.01,.075,.095,h*.88,'ashlarA',10);cyl(u,.18,fz-.01,.105,.115,.10,'trim',10);cyl(u,h*.95+.045,fz-.01,.095,.10,.11,'trim',10)}
  box(x,h*.88+.08,fz,w*.96,.075,.13,'trim');
  // Stonehold's round projecting towers and stepped roofline, miniaturized into each hall.
  if(w>=1.4){for(let q of [-1,1]){
    let tx=x+q*w*.38,tz=z+d*.33,rr=Math.min(.22,w*.10),top=h+.08;
    cyl(tx,.52*top,tz,rr*.94,rr*1.04,top*.98,'ashlarA',12);
    cyl(tx,.12,tz,rr*1.06,rr*1.10,.12,'trim',12);
    cyl(tx,top*.91,tz,rr*1.12,rr*1.12,.095,'trim',12);
    let g=new T.SphereGeometry(1,14,6,0,Math.PI*2,0,Math.PI/2);g.scale(rr*1.12,Math.min(.21,w*.14),rr*1.12);shape(g,tx,top,tz,'roof');
    shape(new T.BoxGeometry(.07,.24,.04),tx,top*.62,tz+rr*.97,'door');
   }}
  for(let q of [-1,1]){
   let sx=x+q*w*.49;
   for(let row=0;row<rows;row++){let yy=bottom+row*dy;for(let j=0;j<Math.ceil(d/.28);j++){let zz=z-d/2+(j+.5)*d/Math.ceil(d/.28);if(Math.abs(zz-z)<.15&&yy>h*.49&&yy<h*.80)continue;box(sx+q*.020,yy+dy*.43,zz,.05,dy-.024,d/Math.ceil(d/.28)-.022,['ashlarA','ashlarB','ashlarC'][(row*3+j)%3])}}
   box(sx+q*.042,h*.65,z,.05,.28,.19,'door');box(sx+q*.055,h*.80,z,.075,.066,.25,'trim')
  }
  return;
 }
 const timber=a.includes('timber'),round=['round-arcade','round-columns','white-arcade','round-masonry'].includes(a),pointed=a==='pointed-gothic'||a==='angular-buttress';
 const baseY=h*.65,dr=Math.min(w*.15,.25);
 for(let j=0;j<doors;j++){
  let u=x+(j-(doors-1)/2)*w*.45;
  box(u,.10+h*.29,F,w*.20,h*.58,.09,'door');
  if(round||a==='rose-pilasters'){arch(u,baseY*.78,F+.03,dr,.065,.14,a==='round-columns'?'gold':'trim')}
  else if(pointed){for(let side of [-1,1]){box(u+side*dr,h*.28,F+.04,.075,h*.55,.11,'trim');brace(u+side*dr,h*.55,u,h*.83,F+.03,'trim',.075)}}
  else {for(let side of [-1,1])box(u+side*w*.12,.10+h*.3,F+.04,.08,h*.62,.10,timber?'woodDark':'trim');box(u,h*.63+.10,F+.04,w*.25,.08,.12,timber?'wood':'trim')}
 }
 if(timber){
  let x0=x-w*.43,x1=x+w*.43,top=h+.04,base=.16,mid=h*.52;
  for(let xx of [x0,x,x1])box(xx,h*.54,F+.06,.105,h*.95,.12,'woodDark');
  for(let yy of [base,mid,top])box(x,yy,F+.06,w*.91,.10,.13,'wood');
  if(a==='heavy-timber'||a==='ivy-timber'){brace(x0,mid,x,top,F+.06,'woodDark');brace(x,top,x1,mid,F+.06,'woodDark');brace(x0,base,x,mid,F+.06,'woodDark');brace(x,mid,x1,base,F+.06,'woodDark')}
  if(a==='plain-timber'){brace(x0,base,x,mid,F+.06,'woodDark');brace(x1,base,x,mid,F+.06,'woodDark')}
  if(a==='ivy-timber'){for(let side of [-1,1])for(let j=0;j<6;j++){let u=x+side*(w*.43-.05*Math.sin(j*2));oval(u,.22+j*h*.13,F+.113,.075,.095,.055,'roof')}}
  for(let side of [-1,1]){box(x+side*w*.48,h*.57,z,.09,h*.90,d*.07,'woodDark');box(x+side*w*.49,h*.53,z,.045,.07,d*.91,'wood');}
 }else{
  const bands=a==='stepped-ashlar'?[.27,.48,.69,.88]:a==='white-ashlar'||a==='round-masonry'?[.25,.67,.91]:a==='rose-pilasters'?[.16,.82]:a==='square-pilasters'?[.18,.90]:[.18,.85];
  for(let f of bands){box(x,h*f+.10,F,w*.96,.055,.11, a==='rose-pilasters'&&f>.8?'gold':'trim');for(let side of [-1,1])box(x+side*w*.49,h*f+.10,z,.065,.055,d*.96,'trim')}
  for(let side of [-1,1]){let u=x+side*w*.43;
   if(round){cyl(u,h*.54+.10,F+.015,.065,.082,h*.91,'trim',10);cyl(u,.15,F+.015,.102,.11,.13,'stoneDark',10);cyl(u,h*.98,F+.015,.10,.084,.13,a==='round-columns'?'gold':'trim',10)}
   else {box(u,h*.55,F+.03,.10,h*.91,.14,'stoneDark');box(u,.16,F+.05,.15,.17,.18,'trim');box(u,h*.98,F+.04,.16,.13,.16,'trim');if(pointed){let g=new T.ConeGeometry(.10,.25,4);shape(g,u,h*.92,F+.06,'roofRed')}}
   box(x+side*w*.49,h*.72,z-d*.17,.052,.25,.19,'door');
  }
  if(a==='square-pilasters'&&w>1.3){let r=Math.min(.23,w*.13),g=new T.TorusGeometry(r,.035,5,12);shape(g,x,h*.82,F+.075,'gold');for(let i=0;i<4;i++){let t=i*Math.PI/2;brace(x,h*.82,x+Math.cos(t)*r,h*.82+Math.sin(t)*r,F+.075,'gold',.035)}}
  if(a==='stepped-ashlar')for(let j=0;j<3;j++){let u=x+(j-1)*w*.30;box(u,h*.86,F+.03,w*.09,.14,.06,'door')}
  if(a==='white-arcade'||a==='rose-pilasters'||a==='round-columns'){for(let side of [-1,1])box(x+side*w*.27,h*.75,F+.025,.11,.20,.07,a==='white-arcade'?'glassBlue':a==='rose-pilasters'?'glassRose':'glassAmber')}
 }
 if(level>=4&&!timber){box(x,h+.06,F,w*.91,.13,.17,a==='rose-pilasters'||a==='round-columns'?'gold':'trim');}
 }
 if(kind==='stables-long'){
  // Long side-yard shape: actual longitudinal barn and full-length wraparound horse lane.
  const L=3.12+(level-1)*.38,H=1.06+upper*.14,half=L/2,facex=-.06,backx=-1.08,penx=1.22;
  box(-.57,.07,0,1.13,.14,L+.13,'stoneDark');box(-.57,H/2+.08,0,1.02,H,L,'stone');
  roof(-.57,H+.08,0,1.22,L+.18,.36*slope,'roofRed');
  box(facex,H+.07,0,.13,.11,L+.10,'woodDark');box(backx,H+.07,0,.13,.11,L+.10,'woodDark');
  // Real multiple stall entrances along the long face; not stretched source doors.
  function sideArch(z,Y,R){let before=Object.fromEntries(Object.entries(parts).map(([m,g])=>[m,g.length]));arch(-z,Y,.04,R,.07,.105,'trim');for(let [m,gs] of Object.entries(parts))for(let g of gs.slice(before[m]||0)){g.rotateY(Math.PI/2);g.translate(facex+.06,0,0);}}
  const bays=level>=5?4:level>=3?3:2;
  for(let row=0;row<Math.round(H/.22);row++){let yy=.19+row*.22;if(yy>H-.04)break;
   for(let j=0;j<Math.ceil(L/.35);j++){let zz=-half+(j+.5)*L/Math.ceil(L/.35);if(Array.from({length:bays},(_,i)=>(i-(bays-1)/2)*L/bays).some(z=>Math.abs(zz-z)<.28&&yy<1.05))continue;
    box(facex+.018,yy,zz,.064,.19,L/Math.ceil(L/.35)-.027,['ashlarA','ashlarB','ashlarC'][(row*7+j)%3]);box(backx-.005,yy,zz,.061,.19,L/Math.ceil(L/.35)-.027,['ashlarA','ashlarB','ashlarC'][(row*5+j)%3])}}

  for(let j=0;j<bays;j++){let z=(j-(bays-1)/2)*L/bays;box(facex+.02,.43,z,.09,.84,.43,'door');sideArch(z,.76,.22);box(facex+.07,.14,z,.14,.18,.54,'stoneDark');}
  for(let z of [-half+.06,half-.06]){box(facex+.04,H*.5,z,.12,H,.12,'woodDark');box(backx-.02,H*.5,z,.10,H,.10,'stoneDark');box(-.57,.59,z,.24,.31,.07,'door');}
  // The opposite elevation remains recognisably a working stable from the second native angle.
  for(let j=0;j<bays;j++){let z=(j-(bays-1)/2)*L/bays;box(backx-.015,H*.58,z,.064,.34,.30,'door');box(backx-.048,H*.58,z,.048,.24,.22,'wood');for(let q of [-1,1])box(backx-.055,H*.58,z+q*.11,.045,.28,.045,'woodDark');box(backx-.055,H*.73,z,.053,.07,.35,'trim');box(backx-.055,H*.43,z,.053,.07,.35,'trim');}
  for(let j=1;j<bays;j++){let z=(j-bays/2)*L/bays;box(backx-.032,H*.5,z,.075,H,.10,'stoneDark');}
  for(let j=0;j<Math.ceil(L/.34);j++)box(-.57,H+.11+.36*slope,-half+.08+j*.34,.09,.055,.18,'trim');
  if(level>=2){for(let z of [-half*.76,half*.76])box(-.69,.19,z,.46,.30,.30,'straw');}
  // Wraparound paddock; rails run beside and across both ends, with one open entrance.
  box(.58,.035,0,1.21,.07,L+.27,'yard');
  const fend=half+.12,posts=Math.ceil((2*fend)/.65);for(let j=0;j<=posts;j++)box(penx,.25,-fend+2*fend*j/posts,.095,.50,.095,'woodDark');
  for(let y of [.18,.40])box(penx,y,0,.065,.065,2*fend,'wood');
  for(let z of [-fend,fend]){for(let x of [.02,.52,penx])box(x,.25,z,.095,.50,.095,'woodDark');for(let y of [.18,.40]){if(z<0)box(.61,y,z,1.20,.065,.075,'wood');else box(.24,y,z,.49,.065,.075,'wood');}}
  function horse(cx,cz,cream=false,flip=false){let before=Object.fromEntries(Object.entries(parts).map(([m,g])=>[m,g.length])),C=cream?'horseCream':'horse',D=cream?'horseCreamDark':'horseDark';
    oval(-.22,.64,0,.57,.24,.22,C);oval(-.63,.62,0,.20,.26,.22,C);oval(.20,.72,0,.22,.24,.20,C);oval(.36,.92,0,.16,.32,.14,C,-.33);oval(.51,1.10,0,.17,.13,.14,C);oval(.65,1.06,0,.10,.095,.12,D);for(let z of [-.07,.07])box(.48,1.24,z,.075,.18,.065,D);oval(.23,.91,0,.08,.27,.11,'mane',-.27);oval(-.78,.48,0,.10,.31,.075,'mane',.45);for(let x of [-.53,.12])for(let z of [-.12,.12]){box(x,.31,z,.095,.52,.09,C);box(x,.05,z,.125,.09,.12,D);}
    for(let [m,gs] of Object.entries(parts))for(let g of gs.slice(before[m]||0)){g.rotateY(flip?-Math.PI/2:Math.PI/2);g.translate(cx,0,cz);}}
  horse(.65,level>=5?.95:.1,false,false);if(level>=5)horse(.65,-.94,true,true);
  if(level>=3){box(.22,.20,-fend+.30,.36,.30,.41,'straw');box(.22,.38,-fend+.30,.39,.065,.45,'wood');}
  if(level>=4){for(let z of [-fend+.65,fend-.65]){box(.13,.22,z,.31,.35,.46,'stoneDark');box(.13,.41,z,.37,.08,.52,'trim');}for(let z of [-fend,fend])box(penx,.55,z,.17,.11,.17,'trim');}
  if(level>=5){ // Covered rear-side stall opens into the existing continuous paddock.
    let z=-fend+.50;for(let x of [.05,1.10])for(let q of [z-.45,z+.45])box(x,.66,q,.095,1.32,.10,'woodDark');roof(.58,1.33,z,1.18,1.05,.26,'roof');box(.59,1.33,z+.5,1.18,.09,.10,'trim');}
  if(level>=6){ // Royal longitudinal arcade with roof cap, heraldic flag and stone-topped pen corners.
    for(let j=0;j<bays;j++){let z=(j-(bays-1)/2)*L/bays;sideArch(z,.94,.23);for(let a of [-.27,.27]){box(facex+.13,.51,z+a,.14,1.02,.13,'stone');box(facex+.13,1.03,z+a,.19,.11,.17,'trim');}}
    box(-.57,H+.12+.36*slope,0,.12,.10,L*.94,'gold');box(-.54,H+.36*slope+.42,-half*.76,.075,.77,.075,'woodDark');box(-.32,H+.36*slope+.66,-half*.76,.47,.36,.06,'HouseCloth');
    for(let z of [-fend,fend]){box(penx,.30,z,.17,.59,.17,'stone');box(penx,.65,z,.25,.12,.25,'trim');}}

 } else if(kind==='magetower-rooftop'){
  let tow=profile?.tower||'legacy',square=tow.startsWith('square')||tow==='timber-gable';
  if(square){box(0,.13,0,1.65,.26,1.65,'stoneDark');box(0,1.12,0,1.40,1.9,1.40,'stone');for(let x of [-.67,.67])for(let z of [-.67,.67])box(x,1.13,z,.14,1.87,.14,tow==='timber-gable'?'woodDark':'trim');if(tow==='timber-gable'){for(let z of [-.73,.73]){box(0,1.08,z,1.35,.10,.09,'woodDark');brace(-.62,.18,.62,2.03,z,'woodDark');brace(.62,.18,-.62,2.03,z,'woodDark')}}}
  else {cyl(0,.13,0,.95,1.06,.26,'stoneDark');cyl(0,1.12,0,.72,.89,1.9,'stone',heritage?8:16);}

  cyl(0,2.12,0,.91,.76,.18,'trim');cyl(0,2.47,0,.81,.91,.54,'stoneDark');cyl(0,2.78,0,.93,.85,.11,'trim');
  if(heritage){  if(level===6){
   // Sharper eight-sided archmage spire rises to the previous 4.47m ceiling.
   cyl(0,3.44,0,.075,.91,1.23,'slate',8);cyl(0,3.17,0,.68,.72,.09,'trim',8);cyl(0,3.55,0,.39,.44,.09,'gold',8);
   cyl(0,4.02,0,.21,.23,.12,'gold',8);shape(new T.OctahedronGeometry(.29),0,4.18,0,'crystal');
  }else{cyl(0,3.29,0,.10,.95,.93,'slate');shape(new T.OctahedronGeometry(.34),0,4.05,0,'crystal');cyl(0,3.79,0,.19,.19,.12,'gold');}

  }else{
   const y0=2.825,top=level===6?4.055:3.755,hh=top-y0,base=.92;
   if(tow==='dome'||tow==='lantern-dome'||tow==='low-dome'||tow==='round-low'){
    // Rounded roof cap, using the actual golden/silver/green canonical castle profile.
    let rad=tow==='lantern-dome'?.82:tow==='round-low'?.96:.93;
    let g=new T.SphereGeometry(1,16,7,0,Math.PI*2,0,Math.PI/2);g.scale(rad,hh,rad);shape(g,0,y0,0,'slate');
    if(tow==='lantern-dome'){cyl(0,y0+.08,0,.96,.96,.14,'stone',12);for(let i=0;i<8;i++){let t=i*Math.PI/4;box(Math.sin(t)*.86,y0+.22,Math.cos(t)*.86,.14,.24,.14,'trim')}}
    else if(tow==='round-low'){cyl(0,y0+.13,0,.92,.94,.10,'trim',16);cyl(0,y0+.32,0,.86,.89,.065,'gold',16);
     for(let k=1;k<=3;k++){let a=k*Math.PI/9;let r=rad*Math.cos(a);let g=new T.TorusGeometry(r,.016,4,24);g.rotateX(Math.PI/2);shape(g,0,y0+hh*Math.sin(a),0,'roofRib')}
     for(let k=0;k<8;k++){let a=k*Math.PI/4,g=new T.SphereGeometry(1,3,6,a-.020,.04,0,Math.PI/2);g.scale(rad+.006,hh+.006,rad+.006);shape(g,0,y0,0,'roofRib')}
    }
    else if(tow==='low-dome'){cyl(0,y0+.12,0,.92,.92,.065,'gold',16)}
    else {for(let i=0;i<8;i++){let t=i*Math.PI/4;let rib=new T.SphereGeometry(1,4,6,t-.025,.05,0,Math.PI/2);rib.scale(rad+.005,hh+.005,rad+.005);shape(rib,0,y0,0,'gold')}}
   }else if(tow==='square-crenel'){
    box(0,y0+.14,0,1.78,.28,1.78,'stoneDark');box(0,y0+.38,0,1.47,.42,1.47,'stone');for(let q of [-1,1])for(let j=0;j<3;j++){box(q*.76,y0+.62,(j-1)*.59,.22,.26,.29,'trim');box((j-1)*.59,y0+.62,q*.76,.29,.26,.22,'trim')}box(0,top-.18,0,.39,.36,.39,'stone');
   }else if(tow==='square-pyramid'||tow==='square-hip'||tow==='timber-gable'){
    roofGeometry(0,y0,0,1.84,1.84,hh,'slate',tow==='square-pyramid'?.015:tow==='square-hip'?.32:.92);
    if(tow==='timber-gable')for(let q of [-1,1])for(let j=1;j<=4;j++)box(q*.92*(1-j/5),y0+hh*j/5,0,.055,.065,1.70,'trim');
   }else if(tow==='tiered-cone'){
    for(let i=0;i<3;i++){let lo=base*(1-i/3),hi=base*(1-(i+1)/3);cyl(0,y0+hh*(i+.5)/3,0,Math.max(.045,hi),lo,hh/3,'slate',16);if(i)cyl(0,y0+hh*i/3,0,lo+.025,lo+.025,.055,'trim',16)}
   }else cyl(0,y0+hh*.5,0,.075,base,hh,'slate',16);
   if(level===6){cyl(0,4.02,0,.21,.23,.12,'gold',8);shape(new T.OctahedronGeometry(.29),0,4.18,0,'crystal')}else{shape(new T.OctahedronGeometry(.34),0,4.05,0,'crystal');cyl(0,3.79,0,.19,.19,.12,'gold')}
   if(square){for(let q of [-1,1]){box(q*.70,1.52,0,.055,.36,.20,'door');box(0,1.52,q*.70,.20,.36,.055,'door')}}
   if(profile.wall.includes('arcade')||profile.wall==='round-columns'){for(let j=0;j<4;j++){let t=j*Math.PI/2;shape(new T.BoxGeometry(.13,.45,.07),Math.sin(t)*.81,1.27,Math.cos(t)*.81,'trim',t)}}
  }
  for(let j=0;j<8;j++){let a=j*Math.PI/4,s=Math.sin(a),c=Math.cos(a);shape(new T.BoxGeometry(.18,.38,.07),s*.8,2.48,c*.8,'crystal',a);shape(new T.BoxGeometry(.10,.10,.09),s*.87,2.83,c*.87,'gold',a)}
  box(0,.45,.84,.37,.78,.07,'door');box(0,.06,1.01,.54,.12,.35,'stone');
  if(style==='stone'){
   for(let row=0;row<6;row++){let y=.32+row*.255,rad=.888-(y-.26)/1.9*.16;for(let j=0;j<16;j++){let t=(j+.5*(row%2))*Math.PI/8;if(Math.abs(Math.sin(t))<.34&&Math.cos(t)>0&&y<1.02)continue;shape(new T.BoxGeometry(.27,.212,.038),Math.sin(t)*(rad+.014),y,Math.cos(t)*(rad+.014),['ashlarA','ashlarB','ashlarC'][(row*7+j)%3],t)}}
   arch(0,.69,.895,.205,.06,.095,'ashlarB');cyl(0,1.08,0,.838,.852,.075,'trim',16);
   for(let j=0;j<4;j++){let t=j*Math.PI/2;shape(new T.BoxGeometry(.11,.38,.065),Math.sin(t)*.775,1.49,Math.cos(t)*.775,'door',t)}
  }

  if(level>=3){hall(1.11,-.35,1.11,1.4,.96,'stone','slate');cyl(-.79,1.35+upper*.08,-.2,.31,.36,2.7+upper*.16,'stoneDark',8);cyl(-.79,2.94+upper*.16,-.2,.035,.42,.51,'slate');}
  if(level===2){hall(.98,-.31,.68,1.07,.74,'stone','slate');cyl(-.79,1.05,-.2,.22,.28,2.0,'stoneDark',8);cyl(-.79,2.24,-.2,.035,.33,.46,'slate')}
  if(level>=4){for(let x of [-.60,.60])shape(new T.OctahedronGeometry(.12),x,2.87,.30,'crystal');cyl(-.79,2.72+upper*.16,-.2,.38,.32,.13,'gold',8);shape(new T.OctahedronGeometry(.18),-.79,3.33+upper*.16,-.20,'crystal')}
  if(level>=5){box(1.11,1.15,-.35,1.18,.11,1.48,'trim');cyl(1.24,1.14,-.30,.26,.30,1.95,'stoneDark',8);cyl(1.24,2.35,-.30,.035,.34,.51,'slate');shape(new T.OctahedronGeometry(.17),1.24,2.70,-.30,'crystal')}
  if(level>=4){
   // Open projecting architectural balcony below the upper windows, rings and supports.
   cyl(0,1.92,0,1.065,.98,.17,'stoneDark',12);cyl(0,2.02,0,1.09,1.07,.10,'trim',12);
   for(let j=0;j<12;j++){let a=j*Math.PI/6,s=Math.sin(a),c=Math.cos(a);box(s*.99,2.22,c*.99,.085,.36,.085,'stoneDark');shape(new T.BoxGeometry(.51,.09,.08),Math.sin(a+Math.PI/12)*1.01,2.38,Math.cos(a+Math.PI/12)*1.01,'trim',a+Math.PI/12)}
  }
  if(level>=5){
   // Deep jewel-colored stained glass with thin stone tracery, second balcony cornice.
   for(let j=0;j<4;j++){let a=j*Math.PI/2,s=Math.sin(a),c=Math.cos(a);
    shape(new T.BoxGeometry(.33,.56,.065),s*.82,1.31,c*.82,'stoneDark',a);
    shape(new T.BoxGeometry(.235,.43,.075),s*.858,1.32,c*.858,j%2===0?'glassBlue':'glassRose',a);
    shape(new T.BoxGeometry(.055,.43,.085),s*.87,1.32,c*.87,'gold',a);
    shape(new T.BoxGeometry(.23,.055,.085),s*.87,1.36,c*.87,'gold',a);
    shape(new T.OctahedronGeometry(.085),s*.867,1.62,c*.867,'glassAmber',a);
   }
   cyl(0,1.84,0,.91,.88,.075,'gold',12);
  }
  if(level>=6){
   // Crown-like finial ring around the original crystal, no increase beyond prior spire envelope.
   cyl(0,3.85,0,.32,.28,.10,'gold',8);
   for(let j=0;j<6;j++){let a=j*Math.PI/3,s=Math.sin(a),c=Math.cos(a);
    shape(new T.BoxGeometry(.075,.28,.06),s*.28,3.98,c*.28,'gold',a);
    shape(new T.OctahedronGeometry(.07),s*.28,4.13,c*.28,'glassAmber');
   }
   // Larger ring balcony and glowing tall traceried windows make a distinct landmark.
   cyl(0,2.055,0,1.11,1.09,.14,'trim',12);cyl(0,1.91,0,1.075,.98,.17,'stoneDark',12);
   for(let j=0;j<12;j++){let a=j*Math.PI/6,s=Math.sin(a),c=Math.cos(a);box(s*.99,2.27,c*.99,.11,.45,.11,'stone');box(s*.99,2.49,c*.99,.13,.09,.13,'gold')}
   for(let j=0;j<4;j++){let a=j*Math.PI/2,s=Math.sin(a),c=Math.cos(a);
    shape(new T.BoxGeometry(.31,.62,.075),s*.873,1.34,c*.873,'glassGlow',a);
    shape(new T.BoxGeometry(.052,.62,.09),s*.921,1.34,c*.921,'gold',a);
    shape(new T.BoxGeometry(.30,.052,.09),s*.921,1.36,c*.921,'gold',a);
    shape(new T.OctahedronGeometry(.10),s*.93,1.70,c*.93,'glassGlow',a);
   }
  }
  if(level>=6){for(let j=0;j<8;j++){let a=j*Math.PI/4;shape(new T.OctahedronGeometry(.13),Math.sin(a)*.81,3.01,Math.cos(a)*.81,'crystal')}cyl(0,1.69,0,.80,.78,.075,'gold',8)}

  // A genuine independent arcaded stone guildhall, supporting the complete native tower on its flat roof.
  // The base exists in every rank; no dependency on any other functional building.
  let bounds=new T.Box3();for(let gs of Object.values(parts))for(let g of gs){g.computeBoundingBox();bounds.union(g.boundingBox);}
  const GY=1.26+upper*.13,W=bounds.max.x-bounds.min.x+.42,D=bounds.max.z-bounds.min.z+.46,cx=(bounds.min.x+bounds.max.x)/2,cz=(bounds.min.z+bounds.max.z)/2;
  for(let gs of Object.values(parts))for(let g of gs)g.translate(0,GY+.16,0);
  box(cx,.08,cz,W+.12,.16,D+.10,'stoneDark');box(cx,GY/2+.08,cz,W,GY,D,'stone');
  box(cx,GY+.08,cz,W+.14,.16,D+.14,'trim');box(cx,GY+.19,cz,W+.14,.12,D+.14,'stoneDark');
  const F=cz+D/2+.045;
  for(let row=0;row<Math.round(GY/.24);row++){let yy=.21+row*.24;if(yy>GY)break;for(let j=0;j<Math.ceil(W/.36);j++){let xx=cx-W/2+(j+.5)*W/Math.ceil(W/.36);if([cx,cx-W*.31,cx+W*.31].some(u=>Math.abs(xx-u)<.30&&yy<1.02))continue;
   box(xx,yy,F-.019,W/Math.ceil(W/.36)-.025,.21,.061,['ashlarA','ashlarB','ashlarC'][(row*5+j)%3])}}

  // Tall ground-level entrance and two lighter window bays; varied masonry conveys a building, not a pedestal.
  box(cx,.52,F,.48,1.04,.08,'door');arch(cx,.80,F+.04,.27,.09,.14,'trim');
  for(let x of [cx-W*.31,cx+W*.31]){box(x,.68,F+.018,.31,.52,.06,'door');box(x,.68,F+.06,.215,.39,.05,'glassBlue');arch(x,.83,F+.06,.15,.065,.10,'trim');}
  for(let x of [cx-W*.45,cx+W*.45]){box(x,GY*.54,F+.045,.115,GY*.88,.14,'stoneDark');box(x,GY*.98,F+.05,.19,.13,.18,'trim');}
  for(let z of [cz-D*.27,cz+D*.27])for(let x of [cx-W/2-.027,cx+W/2+.027]){box(x,.68,z,.06,.43,.29,'door');box(x,.68,z,.08,.31,.20,'glassBlue');}
  box(cx,.105,F+.14,.67,.095,.33,'trim');box(cx,.045,F+.26,.78,.09,.37,'stoneDark');
  // Roof terrace lip, small open parapet, and access stairs anchored to the support hall.
  for(let x of [cx-W*.47,cx+W*.47])box(x,GY+.32,cz,.10,.22,D+.10,'stone');
  for(let z of [cz-D*.47,cz+D*.47])box(cx,GY+.32,z,W+.1,.22,.10,'stone');
  for(let j=0;j<4;j++){let z=cz-D*.39+j*D*.26;for(let x of [cx-W*.47,cx+W*.47])box(x,GY+.48,z,.15,.15,.16,'trim');}
  if(level>=4){for(let x of [cx-W*.31,cx+W*.31]){box(x,.68,F+.10,.055,.40,.06,'gold');box(x,.68,F+.10,.24,.052,.06,'gold');}box(cx,GY-.07,F+.02,W,.09,.12,'trim');}
  if(level>=6){for(let x of [cx-W*.43,cx+W*.43]){box(x,GY+.64,F-.10,.11,.40,.12,'stoneDark');shape(new T.OctahedronGeometry(.12),x,GY+.89,F-.10,'crystal');}box(cx,GY+.39,cz-D*.47,W,.12,.14,'gold');}
 }
 for(let [m,geo] of Object.entries(parts)){let mesh=new T.Mesh(mergeVertices(mergeGeometries(geo),1e-7),mats[m]);mesh.name=kind+'-'+m;group.add(mesh)}
 return group
}
const limits=JSON.parse(await fs.readFile('tools/campaign-art/civic-special-envelope.json','utf8'));
const bounds={v:1,units:'native model metres',turns:[-24,66],houses:{}};
await fs.mkdir(out,{recursive:true});
for(let house of houses){bounds.houses[house]={};for(let kind of kinds.filter(k=>process.env.SPECIAL_ALL==='1'||(house==='frost'?k==='magetower-rooftop':house==='char'?k==='stables-long':true))){
 const root=new T.Group();root.name='Civic '+house+' '+kind;
 const levels={};for(let l=1;l<=6;l++){
   const tier=make(kind,l,house);
   const e=limits.houses[house][kind][l];let clip=0;
   for(let m of tier.children){let p=m.geometry.attributes.position;for(let i=0;i<p.count;i++){let a=[p.getX(i),p.getY(i),p.getZ(i)],b=a.map((v,j)=>Math.max(e.min[j],Math.min(e.max[j],v)));clip=Math.max(clip,...a.map((v,j)=>Math.abs(v-b[j])));p.setXYZ(i,...b)}p.needsUpdate=true;m.geometry.computeBoundingBox()}
   console.log(kind,l,'max relief clip',clip);
   root.add(tier);tier.updateMatrixWorld(true);
   const box=new T.Box3().setFromObject(tier,true);
   const round=v=>Math.round(v*10000)/10000;
   const min=box.min.toArray().map(round),max=box.max.toArray().map(round);
   const v=box.getCenter(new T.Vector3()).toArray().map(round);
   levels[l]={min,max,width:round(max[0]-min[0]),length:round(max[2]-min[2]),height:round(max[1]-min[1]),center:v};
 }
 const data=await new GLTFExporter().parseAsync(root,{binary:true});
 await fs.writeFile(out+'/civic-hall-'+house+'-'+kind+'.glb',Buffer.from(data));bounds.houses[house][kind]=levels;
}}
await fs.writeFile('tools/campaign-art/civic-special-bounds.json',JSON.stringify(bounds)+'\n');

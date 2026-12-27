// Native decorative campaign models, no gameplay effects.
import * as T from 'three';
import {GLTFExporter} from 'three/examples/jsm/exporters/GLTFExporter.js';
import {mergeGeometries,mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import fs from 'node:fs/promises';
globalThis.FileReader=class{readAsArrayBuffer(b){b.arrayBuffer().then(r=>{this.result=r;this.onloadend()})}};
const out='assets/battle3d/models/scenery';
const houses=['metal'];
const kinds=['armory','stables','magetower','barracks'];
const approvedStyles=new Set(['metal','frost','char']);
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
const lockedEnvelope=JSON.parse(await fs.readFile('tools/campaign-art/civic-hall-bounds-original.json','utf8'));
const houseSlopes={ashborne:1.32,char:1.26,crimson:1.04,crown:.92,dragon:1.20,free:1.15,frost:1.48,metal:.70,moon:.90,raven:1.42,shade:.64,stone:.76,sun:.92,thorn:1.16,vein:1.05,wolf:1.34};
const palette={
 stone:0xa59a86,stoneDark:0x776f61,plaster:0xc5ac88,wood:0x6b4b34,woodDark:0x42372e,
 roof:0x756152,slate:0x424e59,roofRed:0x9b624c,door:0x332b23,trim:0xbfb29b,
 gold:0xbda36c,iron:0x46474b,ember:0xffa04c,crystal:0x7cc5cf,HouseCloth:0xd0b8a0,
 straw:0xb19a58,earth:0x8f815d,horse:0x9d6945,horseDark:0x49352b,mane:0x322921,donkey:0x777a7c,donkeyMuzzle:0xc2b7a5,horseCream:0xcab081,horseCreamDark:0x7a6047,glassBlue:0x46a4cd,glassRose:0x9c4b78,glassAmber:0xdcae46,glassGlow:0x78e1ea,anvilSteel:0x555e69,yard:0x95856c
};
const mats=Object.fromEntries(Object.entries(palette).map(([name,color])=>[name,new T.MeshStandardMaterial({name,color,roughness:name==='crystal'||name.startsWith('glass')?.32:.82,metalness:name==='iron'?.35:0,emissive:name==='ember'?0xe37212:name==='crystal'?0x2d888b:name==='glassGlow'?0x2cacc8:0,emissiveIntensity:name==='ember'?.85:name==='crystal'?.36:name==='glassGlow'?.55:0})]));
// Exact hero-castle materials in GLTF linear RGB units, not the old standard Metal palette.
const heroColors={heroMortar:[.075,.09,.108],heroCoping:[.31,.355,.39],heroSlate:[.055,.050,.075],heroBronze:[.35,.24,.115],heroOak:[.095,.061,.04],heroGlass:[.065,.095,.11],heroPlum:[.15,.063,.22]};
for(let [i,c] of [[.14,.18,.21],[.19,.225,.26],[.22,.26,.295],[.26,.305,.34],[.29,.33,.36],[.16,.20,.24]].entries())heroColors['heroBlock'+i]=c;
for(let [i,c] of [[.065,.052,.090],[.075,.060,.102],[.060,.049,.083],[.085,.069,.114]].entries())heroColors['heroTile'+i]=c;
for(let [name,c] of Object.entries(heroColors))mats[name]=new T.MeshStandardMaterial({name,color:new T.Color().setRGB(...c),roughness:.94,metalness:0});
// Recolor existing architectural and ornament materials only; natural animals, yard, forge fire & glass stay untouched.
for(let [old,newName] of Object.entries({stone:'heroBlock2',stoneDark:'heroBlock0',plaster:'heroBlock3',roof:'heroSlate',slate:'heroSlate',roofRed:'heroSlate',trim:'heroCoping',gold:'heroBronze',wood:'heroOak',woodDark:'heroMortar',door:'heroMortar',iron:'heroBlock0'})){mats[old].color.copy(mats[newName].color);mats[old].roughness=.94}
mats.HouseCloth.color.setRGB(.5647115056965487,.5647115056965487,.5647115056965487);mats.HouseCloth.roughness=.85;mats.HouseCloth.name='HouseBanner';
function make(kind,level,style="base"){
 const parts={},group=new T.Group();group.name='CivicTier'+level;const slope=houseSlopes[style]||1;
 const upper=Math.max(0,level-3),raise=upper*.19;
 const shape=(g,x,y,z,m,rot=0)=>{g.rotateY(rot);g.translate(x,y,z);(parts[m]??=[]).push(g.index?g.toNonIndexed():g)};
 const plainBox=(x,y,z,w,h,d,m,rot=0)=>shape(new T.BoxGeometry(Math.max(.001,w),Math.max(.001,h),Math.max(.001,d)),x,y,z,m,rot);
 const plainCyl=(x,y,z,r,r0,h,m,n=8)=>shape(new T.CylinderGeometry(r,r0,h,n),x,y,z,m);
 const panel=(pts,m)=>{let v=[...pts[0],...pts[1],...pts[2],...pts[0],...pts[2],...pts[3]],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();g.setAttribute('uv',new T.Float32BufferAttribute(new Array(12).fill(0),2));shape(g,0,0,0,m)};
 // Native cut ashlar, aligned to the actual original wall envelope.
 function stoneFace(x,z,w,base,h,rot,openings=[],depth=.045){
  const C=Math.cos(rot),S=Math.sin(rot),rows=Math.max(2,Math.ceil(h/.26)),dy=h/rows,bw=.38;
  const project=(u,v,d)=>[x+u*C+d*S,v,z-u*S+d*C];
  for(let row=0;row<rows;row++){
   let bot=base+row*dy+(row?.008:0),top=base+(row+1)*dy-(row===rows-1?0:.008),cuts=[[-w/2,w/2]];
   for(let o of openings){
    if(top<o.base||bot>o.head+o.r)continue;
    let half=bot<=o.head?o.r:Math.sqrt(Math.max(0,o.r*o.r-(bot-o.head)**2)),lo=o.x-half-.012,hi=o.x+half+.012;
    cuts=cuts.flatMap(([a,b])=>[[a,Math.min(b,lo)],[Math.max(a,hi),b]]).filter(([a,b])=>b-a>.032)
   }
   let left=-w/2-(row%2)*bw*.5;
   for(let j=0;left<w/2;left+=bw,j++)for(let [a,b] of cuts){
    let lo=Math.max(a,left),hi=Math.min(b,left+bw);if(hi-lo<.045)continue;
    lo+=lo<=-w/2+.001?0:.008;hi-=hi>=w/2-.001?0:.008;if(hi-lo<.032)continue;
    const m='heroBlock'+(((j*7+row*11+Math.floor((x+9)*20)+Math.floor((z+9)*23))%6+6)%6);
    const P=project((lo+hi)/2,(bot+top)/2,-depth/2);
    plainBox(...P,hi-lo,top-bot,depth,m,rot);
   }
  }
  // Dark opening in the inset backing; independently carved stone voussoirs, not texture.
  for(let o of openings){
   let r=o.r,rim=Math.min(.09,r*.32),z0=.065;
   const block=(u,v,ww,hh,m)=>{const P=project(u,v,z0-.025);plainBox(...P,ww,hh,.10,m,rot)};
   for(let sign of [-1,1])block(o.x+sign*(r+rim*.5),(o.base+o.head)/2,rim,o.head-o.base,'heroCoping');
   for(let j=0;j<9;j++){let a=(j+.07)*Math.PI/9,b=(j+.93)*Math.PI/9;let pts=[[o.x+r*Math.cos(a),o.head+r*Math.sin(a)],[o.x+(r+rim)*Math.cos(a),o.head+(r+rim)*Math.sin(a)],[o.x+(r+rim)*Math.cos(b),o.head+(r+rim)*Math.sin(b)],[o.x+r*Math.cos(b),o.head+r*Math.sin(b)]].map(p=>project(...p,z0));panel(pts,j%2?'heroCoping':'heroBlock3')}
   if(o.door){let pp=project(o.x,(o.base+o.head)/2,-depth-.013);plainBox(...pp,1.95*r,o.head-o.base,.018,'heroOak',rot);for(let n=-2;n<=2;n++){let P=project(o.x+n*r*.32,(o.base+o.head)/2,-depth+.001);plainBox(...P,.012,o.head-o.base,.008,'heroMortar',rot)}}
   else{let P=project(o.x,(o.base+o.head)/2,-depth-.010);plainBox(...P,1.7*r,o.head-o.base,.02,'heroGlass',rot)}
  }
 }
 const box=(x,y,z,w,h,d,m)=>{
  // Preserve small props, coping, plinths and ornamental structural accents exactly.
  if(style!=='metal'||!['stone','stoneDark','plaster'].includes(m)||h<.39||w<.28||d<.28){plainBox(x,y,z,w,h,d,m);return}
  const dd=Math.min(.040,w*.12,d*.12);plainBox(x,y,z,w-2*dd,h,d-2*dd,'heroMortar');
  stoneFace(x,z+d/2,w,y-h/2,h,0,[],dd);stoneFace(x,z-d/2,w,y-h/2,h,Math.PI,[],dd);
  stoneFace(x+w/2,z,d,y-h/2,h,Math.PI/2,[],dd);stoneFace(x-w/2,z,d,y-h/2,h,-Math.PI/2,[],dd)
 };
 const cyl=(x,y,z,r,r0,h,m,n=8)=>{
  if(style!=='metal'||!['stone','stoneDark'].includes(m)||h<.70||Math.min(r,r0)<.22){plainCyl(x,y,z,r,r0,h,m,n);return}
  // Flat faces of original octagonal tower have inset charcoal backing and staggered native stone panels.
  const inset=.022,rows=Math.max(2,Math.ceil(h/.25));plainCyl(x,y,z,r-inset,r0-inset,h,'heroMortar',n);
  for(let row=0;row<rows;row++)for(let j=0;j<n;j++){
   let a0=j*Math.PI*2/n,a1=(j+1)*Math.PI*2/n,bot=row/rows+(row?.008/h:0),top=(row+1)/rows-(row===rows-1?0:.008/h);
   const at=(v,t)=>{let ra=r0+(r-r0)*v;return [x+ra*(Math.sin(a0)*(1-t)+Math.sin(a1)*t),y-h/2+h*v,z+ra*(Math.cos(a0)*(1-t)+Math.cos(a1)*t)]};
   for(let t0 of row%2?[0,.50]:[0]){let t1=row%2?Math.min(1,t0+.50):1;panel([at(bot,t0),at(bot,t1),at(top,t1),at(top,t0)],'heroBlock'+((row*11+j*3+Math.floor(t0*6))%6))}
  }
 };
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
  if(heritage){
   if(style==='metal'){
    // Keep the original pitched roof silhouette, but visible staggered slate courses echo the H-winged keep.
    roofGeometry(x,y-.009,z,w,d,h,'heroSlate',1);
    for(let side of [-1,1])for(let row=0;row<5;row++){
     let t0=row/5,t1=(row+1)/5,n=Math.max(3,Math.ceil(d/.31));
     for(let j=0;j<n;j++){let z0=z-d/2+j*d/n,z1=z-d/2+(j+1)*d/n-(j===n-1?0:.011),X0=x+side*w*.5*t0,X1=x+side*w*.5*t1,Y0=y+h*(1-t0)-.002,Y1=y+h*(1-t1)+.001,pts=[[X0,Y0,z0],[X0,Y0,z1],[X1,Y1,z1],[X1,Y1,z0]];panel(side===1?pts:pts.reverse(),'heroTile'+((row*7+j)%4))}
    }
   }else roofGeometry(x,y,z,w,d,h,m,1);return;}
  const r=profile.roof;
  if(['solar-dome','parapet-dome','marble-dome'].includes(r)){domeRoof(x,y,z,w,d,h,m,r);return;}
  if(r==='round-parapet'){
   // Low rounded green crown, stepped masonry coping.
   let disk=new T.CylinderGeometry(1,1,.14,16);disk.scale(w*.5,1,d*.5);shape(disk,x,y+.07,z,'trim');
   let g=new T.SphereGeometry(1,16,7,0,Math.PI*2,0,Math.PI/2);g.scale(w*.5,h,d*.5);shape(g,x,y,z,m);
   let lip=new T.CylinderGeometry(1,1,.045,16);lip.scale(w*.48,1,d*.48);shape(lip,x,y+.12,z,'roof');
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
 function hall(x,z,w,d,h,wall,roofmat,doors=1){if(style==='metal'){
  // Matching the hero keep: inset granite ashlar with vaulted openings, blue-silver cornices and subdued plum tiled roofs.
  plainBox(x,.09,z,w+.1,.18,d+.1,'heroMortar');plainBox(x,.145,z,w+.1,.07,d+.1,'heroCoping');
  plainBox(x,h/2+.1,z,w-.065,h,d-.065,'heroMortar');
  let openings=[];for(let j=0;j<doors;j++){let u=(j-(doors-1)/2)*w*.45,r=Math.min(w*.108,.29);openings.push({x:u,base:.13,head:.10+h*.54-r,r,door:true})}
  stoneFace(x,z+d/2,w,.10,h,0,openings,.035);stoneFace(x,z-d/2,w,.10,h,Math.PI,[],.035);
  for(let side of [-1,1]){stoneFace(x+side*w/2,z,d,.10,h,side*Math.PI/2,[{x:.12,base:.10+h*.57,head:.10+h*.77,r:Math.min(.105,d*.07)}],.035);
   for(let j=0;j<Math.ceil(h/.24);j++){let yy=.1+j*.24+.10;if(yy>h+.04)continue;plainBox(x+side*w*.45,yy,z+d/2+.030,.105,.18,.10,'heroCoping')}
   plainBox(x+side*w*.48,h+.19,z,w*.045,.24,d+.15,'heroMortar');for(let j=0;j<4;j++){plainBox(x+side*w*.48,h+.33,z-d*.43+j*d*.28,w*.07,.12,d*.09,'heroBlock3');plainBox(x+side*w*.48,h+.385,z-d*.43+j*d*.28,w*.07,.025,d*.09,'heroCoping')}
  }
  plainBox(x,h+.08,z+d/2+.04,w+.11,.12,.13,'heroCoping');
  plainBox(x,h*.79+.1,z+d/2+.035,w*.94,.048,.095,'heroCoping');
  roof(x,h+.08,z,w+.23,d+.2,w*.30*slope,roofmat);
  for(let j=0;j<7;j++)plainBox(x,h+.08+w*.30*slope,z-d*.46+j*d*.15,.13,.065,d*.09,'heroSlate');
  // Small fixed plum heraldry on the upper lintel, matching the hero gate, not an extra flying banner.
  if(level>=4&&w>1.25){let v=.1+h*.86,F=z+d/2+.09;plainBox(x,v,F,.30,.24,.035,'heroBronze');plainBox(x,v,F+.022,.26,.20,.022,'heroPlum');for(let [a,b,r] of [[-.069,.033,.029],[-.023,.058,.027],[.023,.058,.027],[.069,.033,.029],[0,-.034,.046]])oval(x+a,v+b,F+.040,r,r*.85,.010,'heroCoping')}
  return;
 }if(heritage){box(x,.09,z,w+.1,.18,d+.1,'stoneDark');box(x,h/2+.1,z,w,h,d,wall);roof(x,h+.08,z,w+.23,d+.2,w*.30*slope,roofmat);box(x,h+.08,z+d/2+.04,w+.11,.12,.13,'woodDark');box(x,h*.5+.1,z+d/2+.056,w,.08,.09,'wood');
 for(let j=0;j<doors;j++){let u=x+(j-(doors-1)/2)*w*.45;box(u,.1+h*.30,z+d/2+.04,w*.20,h*.60,.10,'door');box(u-w*.12,.1+h*.3,z+d/2+.09,.08,h*.62,.08,'woodDark');box(u+w*.12,.1+h*.3,z+d/2+.09,.08,h*.62,.08,'woodDark')}
 for(let side of [-1,1]){box(x+side*w*.45,h*.55,z+d/2+.07,.1,h,.10,'wood');box(x+side*w*.49,h*.63,z-d*.2,.045,.34,.30,'door')}
 // Spaced ridge and eave tile lines.
 for(let j=0;j<7;j++)box(x,h+.08+w*.30*slope,z-d*.46+j*d*.15,.13,.065,d*.09,style==='base'?'trim':'slate');
 if(['metal','stone','shade','crown'].includes(style)){for(let sign of [-1,1]){box(x+sign*w*.48,h+.19,z,w*.045,.24,d+.15,'stoneDark');for(let k=0;k<4;k++)box(x+sign*w*.48,h+.33,z-d*.43+k*d*.28,w*.07,.12,d*.09,'stone');}}

 return;}
 const a=profile.wall,F=z+d/2+.055;
 box(x,.09,z,w+.1,.18,d+.1,'stoneDark');box(x,h/2+.1,z,w,h,d,wall);roof(x,h+.08,z,w+.23,d+.2,w*.30*slope,roofmat);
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
 if(kind==='armory'){
  hall(-.25,-.25,2.35,1.7,1.2+raise,'stone','slate');
  box(.68,1.37,-.56,.47,2.74,.48,'stoneDark');box(.68,2.78,-.56,.58,.13,.59,'stone');box(.68,2.87,-.56,.37,.06,.37,'door');box(.68,2.92,-.56,.68,.12,.67,'stoneDark');box(.68,3.01,-.56,.38,.08,.38,'door');
  for(let j=0;j<3;j++)box(.68,1.6+j*.37,-.285,.49,.04,.045,'trim');
  box(-.98,.54,.72,.72,.93,.8,'stoneDark');box(-.98,.53,1.15,.45,.42,.06,'door');box(-.98,.40,1.188,.38,.20,.09,'ember');box(-.98,.55,1.186,.31,.08,.10,'ember');box(-.78,.20,1.34,.34,.12,.23,'ember');box(-.98,1.06,.72,.83,.16,.87,'stone');
  box(-.18,.28,1.28,level===6?.60:.49,.50,.44,'wood');box(-.18,.53,1.28,level===6?.56:.46,.12,.40,'anvilSteel');box(-.18,.67,1.28,level===6?.42:.32,.18,.24,'anvilSteel');box(-.18,.79,1.28,level===6?.77:.62,.10,level===6?.37:.31,'anvilSteel');
 let horn=new T.ConeGeometry(level===6?.16:.13,level===6?.48:.40,6);horn.rotateZ(-Math.PI/2);shape(horn,.30,.79,1.28,'anvilSteel');
 // Small grey long-eared pack donkey in front of the smithy, decorative only.
 oval(.94,.47,1.42,.41,.20,.19,'donkey');oval(.60,.45,1.42,.17,.22,.18,'donkey');oval(1.23,.60,1.42,.12,.25,.13,'donkey',-.26);oval(1.38,.83,1.42,.15,.13,.13,'donkey');oval(1.50,.78,1.42,.11,.10,.13,'donkeyMuzzle');
 oval(1.35,1.04,1.35,.045,.20,.04,'donkey',-.16);oval(1.35,1.04,1.50,.045,.20,.04,'donkey',-.16);oval(1.19,.72,1.42,.055,.21,.10,'mane');oval(.46,.34,1.42,.04,.22,.05,'mane',.35);
 for(let x of [.67,1.17])for(let z of [1.32,1.52]){box(x,.22,z,.072,.39,.075,'donkey');box(x,.04,z,.10,.08,.10,'horseDark')}
 box(.93,.65,1.42,.43,.08,.37,'wood');box(.91,.53,1.18,.31,.22,.13,'wood');box(.91,.53,1.66,.31,.22,.13,'wood');

  if(level>=3){hall(1.55,-.35,1.08,1.45,.92+upper*.16,'plaster','roofRed');box(1.5,.2,.7,.52,.3,.6,'woodDark');}
  // Upper ranks: an expanded workshop, stacked ingots, sheltered workbench and richer masonry.
  if(level===2){hall(1.31,-.36,.70,1.08,.71,'plaster','roofRed');box(1.25,.22,.45,.39,.25,.39,'woodDark')}
  if(level>=4){box(1.56,.39,.70,.70,.08,.53,'wood');for(let x of [1.30,1.79])box(x,.21,.70,.09,.40,.09,'woodDark');for(let x of [1.37,1.56,1.75])box(x,.46,.70,.14,.07,.22,'anvilSteel')}
  if(level>=5){box(-.98,1.28,.72,.32,.40,.32,'stoneDark');box(-.98,1.52,.72,.47,.10,.47,'trim');box(1.56,.99+upper*.16,-.35,1.16,.11,1.48,'trim');box(1.72,1.23+upper*.16,-.30,.16,.62,.16,'gold');box(1.94,1.42+upper*.16,-.30,.45,.31,.06,'HouseCloth')}
  if(level>=4){
   // Second open craft station, warm hearth and stacked supplies read at map scale.
   box(1.66,.32,.82,.56,.58,.55,'stoneDark');box(1.66,.30,1.105,.36,.29,.065,'door');box(1.66,.24,1.145,.30,.13,.06,'ember');box(1.66,.57,.82,.64,.12,.64,'trim');
   for(let x of [1.25,1.40,1.55])box(x,.13,.53,.13,.22,.34,'anvilSteel');
  }
  if(level>=5){
   // Covered second forge: open-fronted masonry lean-to with pillars and matching tile canopy.
   for(let x of [1.20,2.01])box(x,.68,1.17,.12,1.35,.13,'stoneDark');
   box(1.60,1.36,1.13,.94,.11,.11,'trim');
   roof(1.60,1.43,.87,1.02,.92,.32,'roofRed');
  }
  if(level>=6){
   for(let x of [1.20,2.01]){box(x,.09,1.17,.19,.18,.19,'trim');box(x,1.32,1.17,.20,.14,.20,'trim')}
   box(1.60,1.77,.87,.08,.12,.84,'gold');
   box(1.84,.24,1.20,.24,.42,.27,'woodDark');box(1.84,.48,1.20,.28,.07,.31,'trim');
  }
  if(level>=6){
   // Royal foundry silhouette: two tall masonry flues, ornamented crown and a glowing arched hearth.
   box(-.84,1.58,-.56,.44,2.81,.46,'stoneDark');box(-.84,3.02,-.56,.58,.16,.59,'stone');box(-.84,3.07,-.56,.41,.07,.40,'door');
   for(let y of [1.83,2.18,2.54,2.89])box(-.84,y,-.30,.48,.075,.065,'trim');
   box(-.98,.56,1.17,.55,1.07,.09,'door');box(-.98,.49,1.235,.41,.67,.08,'ember');
   cyl(-.98,.87,1.235,.20,.20,.07,'ember',10);arch(-.98,.68,1.285,.30,.095,.15,'trim');
   for(let x of [-1.26,-.70])box(x,.13,1.285,.15,.24,.21,'stoneDark');
   arch(1.60,.84,1.23,.35,.09,.15,'stone');box(1.60,1.24,1.21,.82,.10,.19,'gold');
  }
  if(level>=6){box(.68,3.07,-.56,.72,.15,.70,'gold');for(let y of [1.17,1.63,2.09])box(.68,y,-.272,.50,.065,.06,'trim');for(let z of [-.65,-.25,.15])box(2.04,.59,z,.085,.32,.20,'woodDark');box(-.95,.27,1.39,.49,.10,.29,'ember');box(1.56,1.33+upper*.16,-.35,.64,.42,.77,'roofRed')}

 } else if(kind==='stables'){
  hall(0,-.55,2.75,1.45,1.12+raise,'plaster','roofRed',3);
  const w=1.17+upper*.055,left=-w,right=w,front=1.35+upper*.11,back=.28;
  for(let x of [left,right])for(let j=0;j<4;j++)box(x,.25,back+j*(front-back)/3,.09,.5,.09,'woodDark');
  for(let y of [.20,.42])for(let x of [left,right])box(x,y,(front+back)/2,.07,.07,front-back,'wood');
  for(let j=0;j<6;j++){let x=left+j*(right-left)/5;if(j!==2&&j!==3)box(x,.25,front,.09,.5,.09,'woodDark')}
  for(let y of [.2,.42])for(let x of [-.82,.83])box(x,y,front,.64,.07,.08,'wood');
  box(.76,.21,.65,.52,.42,.41,'straw');box(.76,.44,.65,.51,.07,.41,'trim');
  if(level>=3){hall(-1.70,-.52,1.14,1.4,1.02+upper*.17,'wood','roof');box(-1.43,.2,.64,.52,.40,.49,'straw');}
  if(level===2){hall(-1.45,-.53,.68,1.16,.83,'wood','roof');box(-1.31,.19,.59,.37,.32,.42,'straw')}
  if(level>=4){for(let x of [-1.80,-1.42])box(x,.29,.86,.30,.48,.38,'straw');box(-1.65,.55,.86,.72,.07,.47,'wood')}
  if(level>=5){box(-1.72,.98+upper*.17,.20,1.13,.16,.20,'roofRed');box(-1.72,.55,.22,.92,.70,.10,'wood');for(let j=0;j<4;j++)box(-2.13+j*.27,.56,.28,.09,.65,.10,'woodDark');box(.83,.68,.61,.62,.09,.52,'trim')}
  if(level>=6){box(-1.70,1.09+upper*.17,-.52,1.20,.13,1.45,'trim');box(-1.70,1.45+upper*.17,-.52,.13,.86,.14,'woodDark');box(-1.43,1.66+upper*.17,-.52,.50,.36,.07,'HouseCloth');for(let x of [-1.17,1.17])for(let z of [.31,1.34])box(x,.56,z,.18,.13,.18,'trim');box(1.24,.18,.94,.18,.28,.62,'stoneDark')}

 oval(-.22,.64,.82,.57,.24,.22,'horse');oval(-.63,.62,.82,.20,.26,.22,'horse');oval(.20,.72,.82,.22,.24,.20,'horse');
 oval(.36,.92,.82,.16,.32,.14,'horse',-.33);oval(.51,1.10,.82,.17,.13,.14,'horse');oval(.65,1.06,.82,.10,.095,.12,'horseDark');
 box(.48,1.24,.74,.075,.18,.065,'horseDark');box(.48,1.24,.88,.075,.18,.065,'horseDark');
 oval(.23,.91,.82,.08,.27,.11,'mane',-.27);oval(-.78,.48,.82,.10,.31,.075,'mane',.45);
 for(let x of [-.53,.12])for(let zz of [.70,.94]){box(x,.31,zz,.095,.52,.09,'horse');box(x,.05,zz,.125,.09,.12,'horseDark');}
  if(level>=4){
   // Wraparound side paddock: two rails from the existing front pen back along the annex.
   const side=-2.22,front=1.60,back=.19;
   for(let z of [back,.61,1.08,front])box(side,.27,z,.105,.54,.105,'woodDark');
   for(let y of [.20,.43])box(side,y,(front+back)/2,.08,.078,front-back,'wood');
   for(let x of [-2.22,-1.70,-1.19])box(x,.27,front,.10,.54,.10,'woodDark');
   for(let y of [.20,.43])box(-1.70,y,front,1.04,.078,.08,'wood');
   box(-2.22,.56,front,.17,.11,.17,'trim');
  }
  if(level>=5){
   // Roofed open horse stall faces the paddock; second stall occupant has a different coat.
   for(let x of [-2.15,-1.23]){box(x,.69,.72,.11,1.38,.12,'woodDark');box(x,.69,.30,.11,1.38,.12,'woodDark')}
   box(-1.69,1.35,.72,1.07,.13,.12,'wood');roof(-1.69,1.42,.51,1.15,.78,.28,'roof');
   // Second horse, facing out of the side stall; true 3D anatomy.
   oval(-1.72,.64,.82,.20,.24,.43,'horseCream');oval(-1.72,.62,.49,.21,.26,.18,'horseCream');oval(-1.72,.72,1.15,.19,.24,.18,'horseCream');
   oval(-1.72,.92,1.24,.14,.31,.16,'horseCream',0);oval(-1.72,1.08,1.39,.14,.13,.16,'horseCream');oval(-1.72,1.04,1.51,.12,.095,.105,'horseCreamDark');
   for(let x of [-1.80,-1.64])box(x,1.22,1.35,.07,.17,.07,'horseCreamDark');oval(-1.72,.91,1.15,.10,.26,.075,'mane');oval(-1.72,.48,.37,.08,.30,.10,'mane');
   for(let x of [-1.84,-1.60])for(let z of [.56,1.13]){box(x,.31,z,.085,.52,.085,'horseCream');box(x,.05,z,.12,.09,.12,'horseCreamDark')}
  }
  if(level>=6){
   // Royal stable's masonry arcade: grand central arch and side bays.
   for(let [x,R,Y] of [[0,.36,1.08],[-1.17,.235,.95],[1.17,.235,.95]]){
    box(x,Y*.54,.219,2*R,Y,.08,'door');arch(x,Y,.296,R,.095,.18,'stone');
    for(let sign of [-1,1])box(x+sign*R,.16,.296,.16,.26,.22,'trim');
   }
   // Tall stone colonnade under the second covered wing opens towards the paddock.
   for(let x of [-2.15,-1.23]){box(x,.68,.74,.19,1.35,.18,'stone');box(x,1.39,.74,.26,.13,.26,'trim');box(x,.12,.74,.27,.23,.25,'stoneDark')}
   arch(-1.69,.98,.76,.39,.095,.16,'trim');box(-1.69,1.47,.70,1.14,.15,.19,'gold');
   for(let z of [.19,.61,1.08,1.60])box(-2.22,.57,z,.17,.11,.17,'trim');
   roof(-1.69,1.46,.51,1.18,.81,.34,'roofRed'); // stronger tiled roof and ornamental capped side fence
   box(-1.69,1.84,.51,.085,.10,.71,'gold');
   box(-2.06,.12,1.18,.20,.23,.29,'woodDark');box(-2.06,.27,1.18,.23,.08,.32,'trim');
  }

 } else if(kind==='magetower'){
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
    else if(tow==='round-low'){cyl(0,y0+.13,0,.92,.94,.10,'trim',16);cyl(0,y0+.32,0,.86,.89,.065,'gold',16)}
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

 } else if(kind==='barracks'){
  hall(-.28,-.5,2.70,1.55,1.35+raise,'stone','slate',2);
  box(-1.30,.30,.76,.66,.60,.61,'stoneDark');box(-1.30,.64,.76,.76,.10,.71,'trim');
  box(1.11,.31,.76,.65,.62,.61,'stoneDark');box(1.11,.66,.76,.75,.10,.70,'trim');
  for(let x of [-1.36,1.17]){box(x,1.12,.76,.065,1,.065,'woodDark');box(x+.27,1.46,.76,.54,.50,.055,'HouseCloth');}
  if(level>=3){hall(.8,.55,1.2,1.55,.92+upper*.16,'plaster','roofRed');box(-.10,.11,.9,.75,.22,.62,'woodDark')}
  if(level===2){hall(.78,.35,.76,1.13,.76,'plaster','roofRed');box(-.03,.11,.92,.48,.22,.42,'woodDark')}
  if(level>=4){for(let z of [1.14,1.55])box(-1.26,.23,z,.15,.34,.18,'stoneDark');box(-1.13,.39,1.42,.47,.08,.79,'woodDark');box(-1.18,.52,1.42,.14,.23,.54,'wood')}
  if(level>=5){box(.80,1.01+upper*.16,.55,1.27,.12,1.59,'trim');box(.80,1.37+upper*.16,.54,.13,.85,.14,'woodDark');box(1.06,1.69+upper*.16,.54,.50,.40,.07,'HouseCloth');box(-.48,.105,1.93,.36,.025,.18,'trim')}
  if(level>=4){
   // Low masonry training-court boundary with open front entrance.
   const L=-1.55,R=1.12,F=2.29,T=1.07;
   for(let x of [L,R]){box(x,.26,(F+T)/2,.16,.52,F-T,'stoneDark');box(x,.53,(F+T)/2,.22,.08,F-T+.07,'trim')}
   for(let [x,w] of [[-1.13,.84],[.69,.86]]){box(x,.25,F,w,.50,.16,'stoneDark');box(x,.52,F,w+.06,.09,.22,'trim')}
  }
  if(level>=5){
   // Gate pillars, carved lintel and simple decorative flags.
   for(let x of [-.69,.25]){box(x,.49,2.27,.26,.98,.26,'stone');box(x,1.02,2.27,.33,.12,.33,'trim');box(x,.18,2.27,.34,.18,.33,'stoneDark')}
   box(-.22,1.07,2.27,1.18,.18,.31,'stoneDark');
   for(let x of [-1.43,.99]){box(x,.79,2.19,.09,1.48,.09,'woodDark');box(x+.15,1.30,2.19,.30,.36,.06,'roofRed')}
  }
  if(level>=6){
   // Small roofed gatehouse keeps an open doorway; crenellated court and 3+ practice markers.
   // Royal gatehouse: high open arch, ornamental flanking watchtowers and crest.
   for(let x of [-.69,.25]){box(x,.75,2.22,.28,1.47,.32,'stone');box(x,1.43,2.22,.35,.13,.37,'trim')}
   arch(-.22,1.15,2.31,.43,.12,.18,'trim');box(-.22,1.66,2.22,1.29,.22,.37,'stoneDark');roof(-.22,1.78,2.22,1.28,.43,.32,'roofRed');
   for(let x of [-1.39,.96]){
    box(x,.78,2.13,.42,1.56,.43,'stone');box(x,.09,2.13,.49,.18,.49,'trim');box(x,1.61,2.13,.53,.14,.52,'trim');
    box(x,1.08,2.36,.13,.28,.045,'door');box(x,1.30,2.36,.20,.075,.065,'trim');
    for(let dx of [-.17,.17])for(let dz of [-.17,.17])box(x+dx,1.79,2.13+dz,.14,.23,.14,'stone');
    box(x,1.96,2.13,.12,.54,.12,'woodDark');box(x+.16,2.13,2.13,.32,.29,.06,'roofRed');
   }
   box(-.22,2.12,2.22,.11,.16,.13,'gold');

   for(let x of [-1.51,-1.16,-.81,.51,.83,1.08])box(x,.68,2.29,.16,.23,.17,'stone');
   for(let x of [-1.43,.99]){box(x,1.55,2.19,.13,.11,.13,'gold');box(x+.18,1.20,2.19,.36,.45,.06,'HouseCloth')}
   cyl(.78,.40,1.96,.16,.19,.12,'stoneDark',8);box(.78,.28,1.96,.085,.55,.085,'woodDark');oval(.78,.72,1.96,.18,.18,.10,'straw');
  }
  if(level>=6){for(let x of [-1.36,1.17]){box(x,1.54,.76,.16,.17,.15,'gold');for(let j=0;j<3;j++)box(x-.15+j*.15,.63,.76,.10,.12,.70,'trim')}box(-.25,.106,2.07,1.90,.022,.10,'trim');box(-.25,.106,.98,1.9,.022,.08,'trim');box(-.25,.106,1.54,.10,.022,1.09,'trim')}

 // Open training court; two decorative straw practice figures and a tall house banner.
 box(-.28,.045,1.47+upper*.055,2.45+upper*.08,.09,1.32+upper*.11,'yard');
 for(let x of level>=5?[-.92,-.19,.56]:[-.82,.12]){box(x,.31,1.66,.10,.58,.10,'woodDark');oval(x,.72,1.66,.19,.23,.13,'straw');oval(x,.99,1.66,.11,.12,.11,'straw');box(x,.72,1.66,.53,.13,.12,'wood');box(x,.10,1.66,.30,.13,.29,'stoneDark')}
 box(-1.34,.67+upper*.065,1.70,.085,1.34+upper*.13,.085,'woodDark');box(-1.10,1.15+upper*.13,1.70,.52,.46,.045,'HouseCloth');
 for(let side of [-1,1]){let x=-.28+side*1.22;box(x,.19,1.67,.12,.30,.79,'stoneDark');box(x,.35,1.67,.16,.075,.79,'trim')}


 }
 for(let [m,geo] of Object.entries(parts)){let mesh=new T.Mesh(mergeVertices(mergeGeometries(geo),1e-7),mats[m]);mesh.name=kind+'-'+m;group.add(mesh)}
 return group
}
const envelopeChanges=[];
function fitLockedEnvelope(root,h,k,l){
 if(h!=='metal'&&approvedStyles.has(h))return;
 const e=lockedEnvelope.houses[h][k][l];let n=0,maxClip=0;
 // Reuse the former outer roof-eave/ridge extent as authentic trim for the grandest rank.
 // No invisible bounding points: any restored extent is occupied by small native masonry/coping.
 if(l===6){
  root.updateMatrixWorld(true);let b=new T.Box3().setFromObject(root,true);
  if(k==='stables'&&e.max[0]-b.max.x>.0002){let bar=new T.Mesh(new T.BoxGeometry(.12,.09,1.15),mats.trim);bar.name=k+'-style-eave';bar.geometry.translate(e.max[0]-.06,1.69,-.55);root.add(bar);}
  if(e.max[1]-b.max.y>.0002){let top=null;for(let m of root.children){let a=m.geometry.attributes.position;for(let i=0;i<a.count;i++)if(!top||a.getY(i)>top[1])top=[a.getX(i),a.getY(i),a.getZ(i)];}
   let dh=e.max[1]-top[1]+.035,cap=new T.Mesh(new T.BoxGeometry(.11,dh,.15),mats.trim);cap.name=k+'-style-ridge-cap';cap.geometry.translate(top[0],e.max[1]-dh*.5,top[2]);root.add(cap);
  }
 }

 for(let m of root.children){let p=m.geometry.attributes.position;for(let i=0;i<p.count;i++){let xyz=[p.getX(i),p.getY(i),p.getZ(i)],a=xyz.map((v,j)=>Math.max(e.min[j],Math.min(e.max[j],v))),d=Math.max(...xyz.map((v,j)=>Math.abs(v-a[j])));if(d>.0001){n++;maxClip=Math.max(maxClip,d)}p.setXYZ(i,...a)}p.needsUpdate=true;m.geometry.computeBoundingBox();}
 if(n)envelopeChanges.push({house:h,kind:k,level:l,vertices:n,maxClip:Math.round(maxClip*10000)/10000})
}
const bounds={v:1,units:'native model metres',turns:[-24,66],houses:{}};
await fs.mkdir(out,{recursive:true});
for(let house of houses){bounds.houses[house]={};for(let kind of kinds){
 const root=new T.Group();root.name='Civic '+house+' '+kind;
 const levels={};for(let l=1;l<=6;l++){
   const tier=make(kind,l,house);fitLockedEnvelope(tier,house,kind,l);root.add(tier);tier.updateMatrixWorld(true);
   const box=new T.Box3().setFromObject(tier,true);
   const round=v=>Math.round(v*10000)/10000;
   const min=box.min.toArray().map(round),max=box.max.toArray().map(round);
   const v=box.getCenter(new T.Vector3()).toArray().map(round);
   levels[l]={min,max,width:round(max[0]-min[0]),length:round(max[2]-min[2]),height:round(max[1]-min[1]),center:v};
 }
 const data=await new GLTFExporter().parseAsync(root,{binary:true});
 await fs.writeFile(out+'/civic-hall-'+house+'-'+kind+'.glb',Buffer.from(data));bounds.houses[house][kind]=levels;
}}
await fs.writeFile('tools/campaign-art/civic-hall-hero-bounds.json',JSON.stringify(bounds)+'\n');

await fs.writeFile('proof/metalhold-hall-envelope-clips.json',JSON.stringify(envelopeChanges,null,2)+'\n');

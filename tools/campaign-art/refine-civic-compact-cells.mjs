// Move only native-visibility-blocked compact cells to measured clear interior
// land in the unchanged native castle envelope. Existing structure remains exact.
import fs from 'node:fs';import path from 'node:path';
import {root,load,round,proj,depth,step,minX,minZ,N,M,raster,occupied,area} from './measure-civic-compact.mjs';
const manifestPath=path.join(root,'assets/battle3d/civic-compact-layouts.json'),data=JSON.parse(fs.readFileSync(manifestPath));
const audit=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),changes=[],unresolved=[];
const include=audit.failed.filter(a=>a[4]<60||a[5]<6),byVariant=new Map();
for(let a of include){if(!byVariant.has(a[0]))byVariant.set(a[0],[]);byVariant.get(a[0]).push(a)}
const overlap=(a,b,g=.16)=>a[0]<b[2]+g&&a[2]>b[0]-g&&a[1]<b[3]+g&&a[3]>b[1]-g;
const getScreen=(q,H,Y)=>{let [a,b,x,z]=q,cs=[[a,b],[a,z],[x,b],[x,z]],ss=cs.flatMap(([i,j])=>[proj(i,Y,j),proj(i,Y+H,j)]),pd=cs.map(([i,j])=>depth(i,j));return {screen:[Math.min(...ss.map(p=>p[0])),Math.min(...ss.map(p=>p[1])),Math.max(...ss.map(p=>p[0])),Math.max(...ss.map(p=>p[1]))],depth:Math.min(...pd)}};
function projectedVisibility(front,box,H,Y,blockedScreens=[]){
 const {screen,depth:d}=getScreen(box,H,Y);let [l,t,r,b]=screen,clear=0,total=0,up=0,upt=0;
 for(let y=t+.08*(b-t);y<=b-.07*(b-t);y+=.24)for(let x=l+.10*(r-l);x<=r-.10*(r-l);x+=.24){
  let i=Math.round((x-minX)/step),j=Math.round((y-minZ)/step);if(i<0||j<0||i>=N||j>=M)continue;
  let c=front[j*N+i]<d-.02&&!blockedScreens.some(b=>x>b[0]&&x<b[2]&&y>b[1]&&y<b[3]);clear+=c;total++;if(y<t+.52*(b-t)){up+=c;upt++}
 }
 let ratio=clear/Math.max(total,1),roof=up/Math.max(upt,1);return {clear,total,ratio,roof,score:clear*(.55+.45*roof)};
}
for(let [variant,list] of byVariant){
 let g=await load(variant),o=g.scene;o.updateMatrixWorld(true);
 for(let stage of [...new Set(list.map(a=>a[1]))]){
  let d=data.layouts[variant][stage],nodes=new Set(d.slots.map(s=>s.node)),{height,front,bounds}=raster(o,+stage,nodes,g.parser.associations,true),[lo,hi]=d.structureBounds;
  let maxH=Math.min(bounds.max.y-bounds.min.y-.10,Math.max(...d.slots.map(a=>a.height))), [x0,z0,x1,z1]=[lo[0]+.72,lo[2]+.72,hi[0]-.72,hi[2]-.72];
  for(let fail of list.filter(a=>a[1]===stage)){
   let k=fail[3],c=d.cells[k],old=c.box.slice(),w=old[2]-old[0],l=old[3]-old[1],center=c.center,H=Math.min(maxH,c.height*1.32),Y=c.groundY;
   let blocked=d.slots.map((a,i)=>({a:a.fullBox||a.box,i})).filter(q=>q.i!==c.slot).map(q=>q.a);
   blocked.push(...d.cells.filter((_,i)=>i!==k).map(a=>a.box));
   let blockedScreens=[];
   if(process.env.CIVIC_AVOID_OLD_SCREEN){
    const file=path.join(root,'assets/battle3d/still','castle-campaign-civic-'+variant.slice('castle-campaign-'.length)+'.json'),pics=JSON.parse(fs.readFileSync(file,'utf8')).pics;
    blockedScreens=d.slots.map((_,i)=>i).filter(i=>i!==c.slot).map(i=>pics[stage+'-slot-'+i]).map(([x,y,w,h,ox,oy])=>[-ox/13,-oy/13,(w-ox)/13,(h-oy)/13])
   }
   const oldV=projectedVisibility(front,old,c.height,Y,blockedScreens);let best=null;
   for(let factor of [1.00,.88,.76,.64])for(let swap of [false,true]){
    let W=(swap?l:w)*factor,L=(swap?w:l)*factor;if(W<.80||L<.80)continue;
    for(let x=x0+W/2;x<=x1-W/2;x+=.4)for(let z=z0+L/2;z<=z1-L/2;z+=.4){
     let box=[x-W/2,z-L/2,x+W/2,z+L/2];
     if(box[0]<2.2&&box[2]>-2.2&&box[3]>0)continue;
     if(blocked.some(a=>overlap(a,box))||occupied(height,box,.08).n)continue;
     let vis=projectedVisibility(front,box,H,Y,blockedScreens);if(vis.roof<.35||vis.ratio<.25)continue;
     let closer=1/(1+Math.hypot(x-center[0],z-center[1])*.025),score=vis.score*closer*(.85+.15*factor);
     if(!best||score>best.score)best={box,center:[x,z],H,Y,vis,score,factor};
    }
   }
   if(!best||best.vis.clear<Math.max(18,oldV.clear*1.12)){unresolved.push({variant,stage,k,role:fail[2],oldVisibility:oldV,best:best?.vis||null});continue}
   const p=getScreen(best.box,best.H,best.Y);
   d.cells[k]={...c,box:best.box.map(round),center:best.center.map(round),height:round(best.H),screen:p.screen.map(round),occluderDepth:round(p.depth),relocated:true,priorBox:c.priorBox||old};
   changes.push({variant,stage,k,role:fail[2],oldBox:old,newBox:d.cells[k].box,oldHeight:c.height,newHeight:best.H,oldVisibility:oldV,newVisibility:best.vis});
  }
 }
}
if(changes.length){
 let stats=data.stats;stats.refined=(stats.refined||0)+changes.length;
 fs.writeFileSync(manifestPath,JSON.stringify(data)+'\n');
 const full={v:data.v,turn:data.turn,tilt:data.tilt,layouts:data.layouts};
 fs.writeFileSync(manifestPath.replace(/\.json$/,'.js'),'globalThis.hmCivicCompact='+JSON.stringify(full)+';\n');
 const runtime={...full,layouts:Object.fromEntries(Object.entries(data.layouts).map(([k,v])=>[k,Object.fromEntries(Object.entries(v).map(([s,d])=>[s,{structureBounds:d.structureBounds,wallFaces:d.wallFaces,slots:d.slots.map(t=>({cells:t.cells,box:t.box})),cells:d.cells.map(c=>({slot:c.slot,box:c.box,center:c.center,height:c.height,groundY:c.groundY,view:c.view}))}]))]))};
 fs.writeFileSync(manifestPath.replace(/\.json$/,'-runtime.js'),'globalThis.hmCivicCompact='+JSON.stringify(runtime)+';\n');
}
let out={changes,unresolved};fs.mkdirSync(path.join(root,'proof'),{recursive:true});fs.writeFileSync(path.join(root,'proof','native-compact-refinement.json'),JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out));

// Independent native geometry validation of compact cells after refinement.
import fs from 'node:fs';import path from 'node:path';import {createHash} from 'node:crypto';
import {root,load,raster,occupied,area} from './measure-civic-compact.mjs';
const d=JSON.parse(fs.readFileSync(path.join(root,'assets/battle3d/civic-compact-layouts.json'))),prior=JSON.parse(fs.readFileSync(process.argv[2]));
let stats={models:0,stages:0,cells:0,relocated:0,collisionSamples:0,pairs:0,area:0,minArea:Infinity,sourceSHA256:{}};
const overlap=(a,b,pad=0)=>a[0]<b[2]+pad-1e-5&&a[2]>b[0]-pad+1e-5&&a[1]<b[3]+pad-1e-5&&a[3]>b[1]-pad+1e-5;
for(let [variant,stages] of Object.entries(d.layouts)){
 const g=await load(variant),o=g.scene;o.updateMatrixWorld(true);const p=path.join(root,'assets/battle3d/models/castles',variant+'.glb');stats.sourceSHA256[variant]=createHash('sha256').update(fs.readFileSync(p)).digest('hex');
 for(let [stage,v] of Object.entries(stages)){
  let q=prior.layouts[variant][stage];if(v.cells.length!==4||JSON.stringify(v.slots)!==JSON.stringify(q.slots))throw Error(variant+' original slots changed');
  let h=raster(o,+stage,new Set(v.slots.map(s=>s.node)),g.parser.associations).height;
  for(let [k,c] of v.cells.entries()){
   let a=c.box,collision=occupied(h,a,.05);stats.collisionSamples+=collision.total;
   if(collision.n)throw Error(variant+' stage '+stage+' cell '+k+' collision');
   for(let j=k+1;j<v.cells.length;j++){if(overlap(a,v.cells[j].box))throw Error(variant+' cell overlap '+k+','+j);stats.pairs++}
   if(c.relocated){const [lo,hi]=v.structureBounds;
    if(a[0]<lo[0]+.71||a[1]<lo[2]+.71||a[2]>hi[0]-.71||a[3]>hi[2]-.71)throw Error(variant+' expanded original castle bounds');
    if(a[0]<2.2&&a[2]>-2.2&&a[3]>0)throw Error(variant+' gate approach collision');
    if(c.height>Math.max(...v.slots.map(s=>s.height))+.01||c.groundY+c.height>hi[1]+.01)throw Error(variant+' expanded original silhouette height');
    for(let [j,s] of v.slots.entries())if(j!==c.slot&&overlap(a,s.fullBox||s.box,.14))throw Error(variant+' relocated cell overlaps original unbuilt decor');stats.relocated++;
   }else if(JSON.stringify(c)!==JSON.stringify(q.cells[k]))throw Error(variant+' undocumented cell edit');
   stats.cells++;stats.area+=area(a);stats.minArea=Math.min(stats.minArea,area(a));
  }
  stats.stages++;
 }
 stats.models++;
}
if(stats.models!==82||stats.stages!==114||stats.cells!==456)throw Error('incomplete coverage');
fs.mkdirSync(path.join(root,'proof'),{recursive:true});fs.writeFileSync(path.join(root,'proof/native-compact-physical-QA.json'),JSON.stringify(stats,null,2)+'\n');
console.log(JSON.stringify({...stats,sourceSHA256:undefined}));

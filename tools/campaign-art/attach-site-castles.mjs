#!/usr/bin/env node
// Attach stable real site architecture and native stage gates to the existing
// prevalidated civic district layout. Read measured GLB source metadata, never
// infer a footprint from a cutout's transparent bounding rectangle.
// Optional second input: final native all-owner sweep; update only decorative
// ground/visual reservations while preserving geographic building anchors.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const file=path.join(root,'assets/campaign3d/expanded-district-plans.js');
const raw=fs.readFileSync(file,'utf8'),l=raw.indexOf('{'),r=raw.lastIndexOf('}')+1,data=JSON.parse(raw.slice(l,r));
const source=process.argv[2];if(!source)throw Error('Usage: attach-site-castles.mjs measured-site-metadata.json [measured-native-sweep.json] [measured-safe-road-origins.json]');
const m=JSON.parse(fs.readFileSync(source,'utf8')),rows=Array.isArray(m)?m:m.sites||m.models;if(!Array.isArray(rows))throw Error('Site metadata is not a list');
const sites=new Map(Object.values(data.plans).map(q=>[q.name.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,''),q]));
const C=Math.cos(-24*Math.PI/180),S=Math.sin(-24*Math.PI/180),gp=(x,z)=>[C*x+S*z,.6*(-S*x+C*z)];
const union=(old,pts)=>({l:Math.min(old.l,...pts.map(p=>p[0]-.12)),r:Math.max(old.r,...pts.map(p=>p[0]+.12)),t:Math.min(old.t,...pts.map(p=>p[1]-.12)),b:Math.max(old.b,...pts.map(p=>p[1]+.12))});
for(let a of rows){let row=sites.get(a.site),c=row?.campus;if(!c)throw Error('Unknown stable castle site '+a.site);if(!['1','2','3'].every(k=>a.stageGatePoints[k]?.length===2&&a.groundHull[k]?.length>=3&&a.nativeProjectedHull[k]?.length>=3))throw Error('Missing native stage geometry '+a.site);
 c.siteArt={id:a.id,house:a.house,recipe:a.recipe,stageGatePoints:a.stageGatePoints};
 for(let [key,kind,project] of [['coreVisual','nativeProjectedHull',(x,y)=>[x,y]],['coreGround','groundHull',gp]]){let pts=Object.values(a[kind]).flatMap(h=>h.map(([x,y])=>{let q=project(x,y);return[c.origin[0]+q[0]*c.peak,c.origin[1]+q[1]*c.peak]}));c[key]=union(c[key],pts)}
 // The previous A/B/C stretched silhouette prototypes are not production art.
 delete c.form;delete c.shape;delete c.gateOffset;if(c.diversity==='articulated-castle')delete c.diversity;
}
if(rows.length===sites.size){delete data.cFootprints;if(new Set(rows.map(a=>a.id)).size!==sites.size)throw Error('Site architecture IDs must be one per actual location')}
if(process.argv[3]){
 let sweep=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));if(sweep.errors?.length||sweep.reflow?.failures?.length)throw Error('Unsafe measured sweep; fix actual geometry before applying it');
 for(let [i,q]of Object.entries(sweep.out||{})){let p=data.plans[i];if(!p)throw Error('Unknown measured site index '+i);for(let [role,geo]of Object.entries(q.roles))Object.assign(p.roles[role],geo);p.campus.parts=q.shared}
}
if(process.argv[4]){
 let roads=JSON.parse(fs.readFileSync(process.argv[4],'utf8'));if(!Array.isArray(roads)||roads.length!==sites.size||roads.some(q=>!q.new||!Number.isFinite(q.new.x)||!Number.isFinite(q.new.y)))throw Error('Complete measured safe castle arrival list required');
 for(let q of roads){let p=data.plans[q.i];if(!p||p.name!==q.name)throw Error('Mismatched native arrival site '+q.i);delete p.campus.roadOrigin;if(q.changed)p.campus.roadOrigin=[q.new.x,q.new.y]}
}
fs.writeFileSync(file,raw.slice(0,l)+JSON.stringify(data)+raw.slice(r));console.log('Site-native structural castle attachments',rows.length,'of',sites.size);

// Refresh only the disposable civic art manifest and the external-helper
// fingerprints. No version change, no save data, no game state.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..'),read=f=>fs.readFileSync(path.join(root,f)),json=f=>JSON.parse(read(f)),write=(f,s)=>fs.writeFileSync(path.join(root,f),s),here='tools/campaign-art/';
const walls=json(here+'civic-wall-geometry.json'),data={v:1,hall:json(here+'civic-hall-bounds.json').houses,compactHall:json(here+'civic-hall-compact-bounds.json').houses,palette:json(here+'civic-hall-palette.json'),...walls,plans:json(here+'civic-geographic-plans.json').plans};
write('assets/campaign3d/civic-district-data.js','// Generated native art geometry and stable geographic plan. No save data.\nglobalThis.hmCivicData='+JSON.stringify(data)+';\n');
const dir=path.join(root,'assets/battle3d/still'),h=createHash('sha1'),sheets={};
for(let f of fs.readdirSync(dir).filter(f=>f.endsWith('.json')).sort()){let id=f.slice(0,-5);for(let x of ['.webp','-mask.webp','.json'])h.update(fs.readFileSync(path.join(dir,id+x)));sheets[id]=JSON.parse(fs.readFileSync(path.join(dir,f)))}
let v=h.digest('hex').slice(0,8);
write('assets/battle3d/still/index.js','// Written by tools/battle-art/still.mjs. Pictures of scenery, castles and towns made from the 3D models.\nglobalThis.hmStill='+JSON.stringify({v,sheets})+';\n');
const files=['assets/battle3d/civic-compact-layouts.js','assets/battle3d/civic-compact-assignment.js','assets/campaign3d/civic-district-data.js','assets/campaign3d/civic-district-map.js'];
let html=read('index.html').toString(),fingerprint=createHash('sha256').update(v);
for(let f of files){let digest=createHash('sha256').update(read(f)).digest();fingerprint.update(digest);let literal='<script src="./'+f+'?sha256='+digest.toString('hex')+'" integrity="sha256-'+digest.toString('base64')+'"></script>',pattern=new RegExp('<script src="\\./'+f.replace(/\./g,'\\.')+'(?:\\?sha256=[0-9a-f]+)?"(?: integrity="[^"]*")?></script>');if(!pattern.test(html))throw Error('Missing script '+f);html=html.replace(pattern,literal)}
let literal='const CIVIC_ART_FINGERPRINT="'+fingerprint.digest('hex')+'"; // exact external civic helpers and native sheets for the disposable startup cache';
if(/const CIVIC_ART_FINGERPRINT=/.test(html))html=html.replace(/const CIVIC_ART_FINGERPRINT=[^\n]+/,literal);else html=html.replace('function castleStill(g,p,province,detail){',literal+'\nfunction castleStill(g,p,province,detail){');
// The fixed fresh-world geometry and exact all-site plan are source, not
// asset generation guesses. Refresh their content-addressed URLs and the
// inline static-land cache fingerprint explicitly.
for(let [f,key] of [['assets/campaign3d/world-geometry.js','WORLD_EXPANSION_FINGERPRINT'],['assets/campaign3d/expanded-district-layout.js','DISTRICT_REFLOW_FINGERPRINT'],['assets/campaign3d/expanded-district-plans.js','EXPANDED_DISTRICT_PLAN_FINGERPRINT']]){
 let d=createHash('sha256').update(read(f)).digest(),re=new RegExp('<script src="\\./'+f.replace(/\./g,'\\.')+'(?:\\?sha256=[0-9a-f]+)?"(?: integrity="[^"]*")?></script>');
 if(!re.test(html))throw Error('Missing fixed world script '+f);html=html.replace(re,'<script src="./'+f+'?sha256='+d.toString('hex')+'" integrity="sha256-'+d.toString('base64')+'"></script>');let exact=new RegExp('const '+key+'="[^"]+"');if(!exact.test(html))throw Error('Missing fixed world fingerprint '+key);html=html.replace(exact,'const '+key+'="'+d.toString('hex')+'"')
}
write('index.html',html);console.log('Civic art refreshed',files.length,'fingerprints',Object.keys(sheets).length,'native sheets',Buffer.byteLength(html),'HTML bytes');

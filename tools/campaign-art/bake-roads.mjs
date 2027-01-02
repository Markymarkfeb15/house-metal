// Writes assets/campaign3d/baked-roads-data.js: the roads, sea lanes and dry castle sites of the campaign map as the game itself works them out.
// Run it again whenever 'speed: the baked roads are the ones the game works out' fails, which means that the land, the castles' places or the way roads
// are laid has changed:  CHROME_PATH=... PLAYWRIGHT_PATH=... node tools/campaign-art/bake-roads.mjs
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath,pathToFileURL} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..'),types={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json','.webp':'image/webp','.css':'text/css'};
const from=process.env.PLAYWRIGHT_PATH,{chromium}=await import(from?pathToFileURL(fs.existsSync(path.join(from,'index.mjs'))?path.join(from,'index.mjs'):path.join(from,'index.js')).href:'playwright-core');
const server=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(new URL(q.url,'http://x').pathname));if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(z=>server.listen(0,'127.0.0.1',z));const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox']});
try{const page=await browser.newPage();await page.goto('http://127.0.0.1:'+server.address().port+'/index.html');await page.waitForFunction(()=>{try{return !!S&&!startupOverview}catch(e){return false}},null,{timeout:90000});
 const data=await page.evaluate(()=>{mergedRoadCache=null;mergedRoadGeometry.own=true;let g=mergedRoadGeometry();mergedRoadGeometry.own=false;hmSeaTried=hmSitesTried=true;seaWaterCache=null;hmDeepWaterCache=null;seaLaneCache.clear();drySiteCache.clear();sceneWaterCache.clear();return [JSON.stringify(hmRoadsPack(g)),JSON.stringify(hmSeaPack())]});
 const out=path.join(root,'assets/campaign3d/baked-roads-data.js');fs.writeFileSync(out,'// Written by tools/campaign-art/bake-roads.mjs. Do not edit.\nglobalThis.hmRoadsBaked='+data[0]+';\nglobalThis.hmSeaBaked='+data[1]+';\n');console.log(path.relative(root,out),fs.statSync(out).size,'bytes')}
finally{await browser.close();server.close()}

#!/usr/bin/env node
// The picture maker for things that stand still: battlefield scenery, siege engines, castles and towns. still-sets.mjs says what is on each sheet.
//   node tools/battle-art/still.mjs                 every sheet
//   FACES=1 OUT=/tmp/faces node tools/battle-art/still.mjs faces    the troops' faces, large (a guide, not for the game)
//   node tools/battle-art/still.mjs castle-metal    only sheets whose name starts with this
// Needs the same tools as bake.mjs. Writes assets/battle3d/still/<sheet>.webp, <sheet>-mask.webp and <sheet>.json, and still/index.js.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';import {stillSets} from './still-sets.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(here,'../..'),need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);
const esbuild=need('esbuild'),{chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright');
const js=(await esbuild.build({entryPoints:[path.join(here,'page.src.js')],bundle:true,format:'esm',write:false,nodePaths:[path.resolve(path.dirname(need.resolve('three')),'../..')]})).outputFiles[0].text;
const server=http.createServer((q,r)=>{let p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><script type="module" src="/page.js"></script>');return}if(p==='/page.js'){r.writeHead(200,{'content-type':'text/javascript'});r.end(js);return}
 let f=path.join(root,p);if(!f.startsWith(root+path.sep)||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const only=process.argv.slice(2),list=stillSets(root).filter(f=>!only.length||only.some(o=>f.id.startsWith(o))),out=process.env.OUT||path.join(root,'assets/battle3d/still');fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox']});let bad=0,total=0,next=0;
await Promise.all(Array.from({length:Math.min(Math.max(1,+process.env.LANES||2),list.length)},async()=>{const page=await browser.newPage();page.on('console',m=>{if(/^EDGE/.test(m.text()))console.log('  '+m.text())});await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>window.bakeReady);
 while(next<list.length){let f=list[next++];try{let r=await page.evaluate(f=>(f.faces?window.bakeFaces:window.bakeStill)(f),f),im=Buffer.from(r.image,'base64');fs.writeFileSync(path.join(out,f.id+'.webp'),im);fs.writeFileSync(path.join(out,f.id+'-mask.webp'),Buffer.from(r.mask,'base64'));fs.writeFileSync(path.join(out,f.id+'.json'),JSON.stringify(r.json)+'\n');total+=im.length;console.log(f.id,Object.keys(r.json.pics).length+' pictures',r.json.w+'x'+r.json.h,(im.length/1024).toFixed(0)+' KB')}catch(e){bad++;console.log('FAILED',f.id,String(e.message||e).slice(0,300))}}await page.close()}));
// The game reads still/index.js to know which sheets exist; v changes when any picture does, so phones fetch the new ones.
{const ids=fs.readdirSync(out).filter(f=>f.endsWith('.json')).map(f=>f.slice(0,-5)).sort(),h=createHash('sha1'),sheets={};for(const id of ids){for(const x of ['.webp','-mask.webp','.json'])h.update(fs.readFileSync(path.join(out,id+x)));sheets[id]=JSON.parse(fs.readFileSync(path.join(out,id+'.json')))}
 fs.writeFileSync(path.join(out,'index.js'),'// Written by tools/battle-art/still.mjs. Pictures of scenery, castles and towns made from the 3D models.\nglobalThis.hmStill='+JSON.stringify({v:h.digest('hex').slice(0,8),sheets})+';\n')}
console.log(list.length-bad+' of '+list.length+' sheets, '+(total/1048576).toFixed(1)+' MB');await browser.close();server.close();process.exit(bad?1:0);

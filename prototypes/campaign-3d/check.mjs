import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {fileURLToPath} from 'node:url';import assert from 'node:assert/strict';import {chromium} from 'playwright';
const root=path.dirname(fileURLToPath(import.meta.url));
const server=http.createServer((req,res)=>{let p=path.join(root,new URL(req.url,'http://localhost').pathname==='/'?'index.html':new URL(req.url,'http://localhost').pathname);if(!p.startsWith(root+'/')||!fs.existsSync(p)||!fs.statSync(p).isFile()){res.writeHead(404);res.end();return}res.setHeader('content-type',p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':'application/octet-stream');fs.createReadStream(p).pipe(res)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{
 const page=await browser.newPage({viewport:{width:430,height:900},deviceScaleFactor:1});const errors=[];page.on('pageerror',e=>errors.push(e.message));await page.goto('http://127.0.0.1:'+server.address().port);await page.waitForFunction(()=>window.demoReady);
 const initial=await page.evaluate(()=>window.renderAt(0)),after=await page.evaluate(()=>window.renderAt(1.1));
 assert(initial.meshCount>20000);assert.notDeepEqual(initial.mark,after.mark);assert.notDeepEqual(initial.giant,after.giant);
 // Validate binary models and baked idle/walk clips, not just image assets.
 for(let name of ['mark','vorrak']){
   let encoded=await page.evaluate(async n=>{let a=await window.exportModel(n),s='';for(let i=0;i<a.length;i+=16384)s+=String.fromCharCode(...a.slice(i,i+16384));return btoa(s)},name);
   let b=Buffer.from(encoded,'base64');assert.equal(b.toString('ascii',0,4),'glTF');let j=JSON.parse(b.toString('utf8',20,20+b.readUInt32LE(12)));assert(j.meshes.length>50);assert.deepEqual(j.animations.map(a=>a.name),['Idle','Walk']);assert(j.animations.every(a=>a.channels.length>20));
 }
 if(['captain.glb','knight.glb','walk-rig.glb'].every(f=>fs.existsSync(path.join(root,'models',f)))){let rigs=await page.evaluate(()=>window.referencePreview());assert(rigs.every(r=>r.bones===24&&r.tracks>=22&&r.idle>1&&r.walk>1));await page.evaluate(()=>window.renderAt(1.1));console.log('Two detailed skinned reference meshes: 24 bones, 22 retargeted rotation tracks each.')}
 assert.deepEqual(errors,[]);console.log('430×900 WebGL, nonstatic 3D positions, two GLBs with idle/walk clips, no browser errors.');
}finally{await browser.close();server.close()}

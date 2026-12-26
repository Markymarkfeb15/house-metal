#!/usr/bin/env node
// The picture maker: photographs 3D figures for the battlefield, the way Age of Empires II made its soldiers.
//   npm install --no-save three@0.188.0 esbuild playwright      (once; nothing here is needed to play the game)
//   node tools/battle-art/bake.mjs                               every figure
//   node tools/battle-art/bake.mjs lord-0-mark troop-archer      only ids that start with these
//   CHEER=1 node tools/battle-art/bake.mjs                       the few pictures of each figure cheering, for the victory scene (assets/battle3d/cheer)
//   CLOSE=1 node tools/battle-art/bake.mjs lord-0-mark           the same figures, nearly twice as sharp, for when a player zooms in (assets/battle3d/close)
// CHROME_PATH=/path/to/chrome uses a browser you already have. Writes assets/battle3d/sheets/<id>.webp and .json.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {figures} from './figures.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(here,'../..'),need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);
const esbuild=need('esbuild'),{chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright');
const js=(await esbuild.build({entryPoints:[path.join(here,'page.src.js')],bundle:true,format:'esm',write:false,nodePaths:[path.resolve(path.dirname(need.resolve('three')),'../..')]})).outputFiles[0].text;
const server=http.createServer((q,r)=>{let p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><script type="module" src="/page.js"></script>');return}if(p==='/page.js'){r.writeHead(200,{'content-type':'text/javascript'});r.end(js);return}
 let f=path.join(root,p);if(!f.startsWith(root+path.sep)||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const CHEER={ppm:+process.env.PPM||84,quality:+process.env.Q||.8,halfMask:true,cheer:true},cheer=!!process.env.CHEER,CLOSE={ppm:+process.env.PPM||96,quality:+process.env.Q||.74,halfMask:true},close=!!process.env.CLOSE,only=process.argv.slice(2),list=figures(root).filter(f=>!cheer||!/^(captive|chief|brigand)/.test(f.id)).filter(f=>!only.length||only.some(o=>f.id.startsWith(o))),out=path.join(root,'assets/battle3d',cheer?'cheer':close?'close':'sheets');fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox']});let bad=0,total=0;
const lanes=Math.max(1,+process.env.LANES||2);let next=0;
await Promise.all(Array.from({length:Math.min(lanes,list.length)},async()=>{const page=await browser.newPage();page.on('console',m=>{if(/^EDGE/.test(m.text()))console.log('  '+m.text())});await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>window.bakeReady);
 while(next<list.length){let f=list[next++];try{let r=await page.evaluate(f=>window.bake(f),cheer?{...f,...CHEER}:close?{...f,...CLOSE}:f),im=Buffer.from(r.image,'base64');fs.writeFileSync(path.join(out,f.id+'.webp'),im);if(r.mask)fs.writeFileSync(path.join(out,f.id+'-house.webp'),Buffer.from(r.mask,'base64'));fs.writeFileSync(path.join(out,f.id+'.json'),JSON.stringify(r.json));total+=im.length;console.log(f.id,f.style,r.json.w+'x'+r.json.h,(im.length/1024).toFixed(0)+' KB')}catch(e){bad++;console.log('FAILED '+f.id+': '+e.message.split('\n')[0])}}}));
// The game reads assets/battle3d/index.js to know which sheets exist; v changes when any picture does, so phones fetch the new ones.
{const {createHash}=await import('node:crypto'),book=dir=>{const at=path.join(root,'assets/battle3d',dir),ids=fs.existsSync(at)?fs.readdirSync(at).filter(f=>f.endsWith('.json')).map(f=>f.slice(0,-5)).sort():[],h=createHash('sha1');for(const id of ids){let mask=path.join(at,id+'-house.webp');if(fs.existsSync(mask))h.update(fs.readFileSync(mask));h.update(fs.readFileSync(path.join(at,id+'.webp'))).update(fs.readFileSync(path.join(at,id+'.json')))}return {v:h.digest('hex').slice(0,8),sheets:ids}};
 const {v,sheets}=book('sheets'),near=book('close'),joy=book('cheer');const lords=Object.fromEntries(figures(root).filter(f=>f.key&&sheets.includes(f.id)).map(f=>[f.key,f.id]));fs.writeFileSync(path.join(root,'assets/battle3d/index.js'),'// Written by tools/battle-art/bake.mjs. Battle picture sheets made from the 3D figures.\nglobalThis.hmBattle3d='+JSON.stringify({v,lords,sheets,...(near.sheets.length?{close:near}:{}),...(joy.sheets.length?{cheer:joy}:{})},null,1)+';\n')}
console.log(list.length-bad+' of '+list.length+' figures, '+(total/1048576).toFixed(1)+' MB');await browser.close();server.close();process.exit(bad?1:0);

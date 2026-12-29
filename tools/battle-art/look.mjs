#!/usr/bin/env node
// A close look at the 3D figures, in the battle moves, big enough to see mistakes. Look at these before you call a figure done.
//   node tools/battle-art/look.mjs <view> <out-prefix> <id starts with> ...
//   node tools/battle-art/look.mjs all /tmp/look lord-1-rowan special-crown
// Views: second (the other swing, block and falls), all (turns, walk, attack, hit, fall), head (head and chest from four sides), legs (legs and feet), close (waist up, five sides).
// VET=1 shows them as named troops, LOOK=2 with the third of their four heads.
// Needs the same tools as bake.mjs. Writes <out-prefix>-0.jpg, -1.jpg and so on, a few figures on each.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {figures} from './figures.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(here,'../..'),need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);
const esbuild=need('esbuild'),{chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright');
// Each shot is [move, time 0 to 1, turn in degrees, camera tilt, zoom (smaller is closer), height it looks at].
const VIEWS={
 all:[8,250,3,[['idle',.02,0],['idle',.02,45],['idle',.02,90],['idle',.02,135],['idle',.02,180],['idle',.02,-45],['walk',.1,45],['walk',.6,-45],['attack',.18,45],['attack',.34,45],['attack',.5,45],['attack',.62,45],['attack',.78,-45],['hit',.4,45],['fall',.45,45],['fall',.995,45]]],
 head:[4,300,5,[['idle',.02,0,.3,.34,.8],['idle',.02,55,.3,.34,.8],['idle',.02,-60,.3,.34,.8],['idle',.02,180,.35,.5,.6]]],
 legs:[4,300,5,[['idle',.02,20,.2,.45,.22],['walk',.1,50,.2,.45,.22],['attack',.62,40,.35,.62,.4],['fall',.995,45,.6,.8,.1]]],
 close:[5,400,3,[['idle',.02,0,.3,.55,.68],['idle',.02,45,.3,.55,.68],['idle',.02,90,.3,.55,.68],['idle',.02,-45,.3,.55,.68],['idle',.02,180,.3,.55,.68]]]};
// second: the other swing, the block and the other two falls. MOVE=slash2 names the swing for a figure's own style.
if(process.argv[2]==='second'){const m=process.env.MOVE||'slash2',row=(mv,ts,yaw)=>ts.map(t=>[mv,t,yaw,.6,1.15]);VIEWS.second=[6,170,2,[...row(m,[.05,.34,.52,.62,.78,.95],45),...row('fallFront',[.05,.25,.45,.68,.84,1],45),...row('fallTurn',[.05,.25,.45,.68,.84,1],45),['block',0,45,.6,1.15],['block',1,45,.6,1.15],['block',1,0,.6,1.15],['block',1,-45,.6,1.15],['hit',.4,45,.6,1.15],['attack',.62,45,.6,1.15]]]}
const [view,out,...ids]=process.argv.slice(2);if(!VIEWS[view]||!out||!ids.length){console.error('node tools/battle-art/look.mjs all|second|head|legs|close <out-prefix> <id> ...');process.exit(2)}
const [cols,cell,per,shots]=VIEWS[view],rowH=Math.ceil(shots.length/cols)*cell,list=figures(root).filter(f=>ids.some(o=>f.id.startsWith(o))).map(f=>process.env.VET||process.env.LOOK?{...f,vet:!!process.env.VET,look:+process.env.LOOK||0}:f);
const js=(await esbuild.build({entryPoints:[path.join(here,'look.src.js')],bundle:true,format:'esm',write:false,nodePaths:[path.resolve(path.dirname(need.resolve('three')),'../..')]})).outputFiles[0].text;
const server=http.createServer((q,r)=>{let p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><body style="margin:0"><canvas id="c" style="display:block"></canvas><script type="module" src="/page.js"></script>');return}if(p==='/page.js'){r.writeHead(200,{'content-type':'text/javascript'});r.end(js);return}
 let f=path.join(root,p);if(!f.startsWith(root+path.sep)||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),page=await browser.newPage({viewport:{width:cols*cell,height:rowH*per}});page.on('pageerror',e=>console.log('ERROR',e.message));
await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>window.ready);await page.evaluate(c=>setup(c),cell);
for(let i=0,n=0;i<list.length;i+=per,n++){let part=list.slice(i,i+per);await page.evaluate(([w,h])=>{let c=document.getElementById('c');c.width=w;c.height=h},[cols*cell,rowH*part.length]);for(let k=0;k<part.length;k++)await page.evaluate(a=>look(...a),[part[k],shots,cell,cols,k*rowH,part[k].id]);
 await page.locator('#c').screenshot({path:out+'-'+n+'.jpg',type:'jpeg',quality:88});console.log(out+'-'+n+'.jpg',part.map(f=>f.id).join(' '))}
await browser.close();server.close();

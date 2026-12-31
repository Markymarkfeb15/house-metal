// Stands the game's own figures in a pose and writes each as a plain .glb that Blender can read (pip's bpy can't open the game's packed ones).
//   node tools/scene-art/pose-figures.mjs mark-sit=lord-0-mark:sit hannah=lord-0-hannah:stand rider=troop-cavalry-2:carry:clip~Walk,t~.3,hide~lance
// Poses: any move of tools/battle-art/moves.js, carry (at ease), and the scene poses in POSES below. Needs the same tools as tools/battle-art/bake.mjs.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(here,'../..'),OUT=path.join(process.env.SCENE_WORK||path.join(here,'work'),'figures'),need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);fs.mkdirSync(OUT,{recursive:true});
// torso, arms, thighs and shins as directions, like every move in moves.js: he faces +z, up is +y, his right hand is on -x.
const POSES=String.raw`
 sit:[[0,{torso:[-2,0,0],aR:[-.45,-.8,.45],fR:[-.1,-.05,1],wR:[-.25,.95,.25],aL:[.45,-.8,.45],fL:[.1,-.05,1],nL:[.9,0,.4],tL:[.28,-.12,1],sL:[.04,-1,.08],tR:[-.28,-.12,1],sR:[-.04,-1,.08]}],[1,{}]],
 knee:[[0,{torso:[22,0,0],aR:[-.35,-.72,.62],fR:[.12,-.1,1],wR:[-.1,.98,.15],aL:[.3,-.75,.6],fL:[-.35,-.25,.9],nL:[.8,0,.6],tL:[.16,-.1,1],sL:[0,-1,.04],tR:[-.12,-1,.0],sR:[-.02,-.12,-1]}],[1,{}]],
 crown:[[0,{torso:[4,0,0],aR:[-.22,.38,.9],fR:[.12,.62,.78],aL:[.22,.38,.9],fL:[-.12,.62,.78],...STAND}],[1,{}]],
 crownlow:[[0,{torso:[10,0,0],aR:[-.25,.05,1],fR:[.16,.28,.94],aL:[.25,.05,1],fL:[-.16,.28,.94],...STAND}],[1,{}]],
 point:[[0,{torso:[14,14,0],aR:[-.3,-.75,.6],fR:[-.02,-.35,.94],wR:[-.35,.92,.15],aL:[.35,-.3,.9],fL:[-.05,-.35,.93],...STAND}],[1,{}]],
 lean:[[0,{torso:[20,0,0],aR:[-.4,-.75,.55],fR:[.05,-.6,.8],aL:[.4,-.75,.55],fL:[-.05,-.6,.8],...STAND}],[1,{}]],
 stand:[[0,{torso:[-3,4,0],aR:[-.45,-.82,.25],fR:[-.12,-.1,1],wR:[-.12,.98,.1],bR:[-.6,0,.8],aL:[.55,-.8,.05],fL:[.05,-.75,.6],nL:[.7,0,.7],...STAND}],[1,{}]],
 fist:[[0,{torso:[-3,4,0],aR:[-.55,-.75,.2],fR:[.75,.0,.62],aL:[.55,-.75,.2],fL:[-.6,-.05,.75],...STAND}],[1,{}]],
`;
const moves=fs.readFileSync(path.join(root,'tools/battle-art/moves.js'),'utf8').replace('const MOVES={','const MOVES={'+POSES).replace('function sample(list,t){','function sample(list,t){if(list.length===2&&!Object.keys(list[1][1]).length)list=[list[0],[1,list[0][1]]];');
const esbuild=need('esbuild'),{chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright');
const js=(await esbuild.build({entryPoints:[here+'/pose-figures.src.js'],bundle:true,format:'esm',write:false,nodePaths:[path.resolve(path.dirname(need.resolve('three')),'../..')],plugins:[{name:'moves',setup(b){b.onResolve({filter:/work\/moves\.js$/},()=>({path:'moves',namespace:'m'}));b.onLoad({filter:/.*/,namespace:'m'},()=>({contents:moves,resolveDir:here}))}}]})).outputFiles[0].text;
const server=http.createServer((q,r)=>{const p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><script type="module" src="/page.js"></script>');return}if(p==='/page.js'){r.writeHead(200,{'content-type':'text/javascript'});r.end(js);return}const f=path.join(root,p);if(!f.startsWith(root+'/')||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']}),page=await b.newPage();page.on('pageerror',e=>console.log('ERR',e.message));
await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>window.ready);const L=[{id:'lord-15-chase',file:'work/models/chase.glb',style:'slash',height:1.94,tint:0xffffff},{id:'lord-15-martha',file:'work/models/martha.glb',style:'chop',scale:1,tint:0xffffff},{id:'lord-15-charlie',file:'work/models/charlie.glb',style:'slash',scale:1,tint:0xffffff},{id:'lord-15-ava',file:'work/models/ava.glb',style:'own',scale:.8,tint:0xffffff}];
for(const a of process.argv.slice(2)){const [name,spec]=a.split('=',1).concat(a.slice(a.indexOf('=')+1));let fig,move='carry';if(spec[0]==='@')fig={id:name,file:spec.slice(1),plain:true,style:'own'};else{const [id,mv,...kv]=spec.split(':');move=mv||'carry';const f=L.find(f=>f.id===id)||L.find(f=>f.id.startsWith(id));if(!f)throw Error(id);fig={...f};for(const k of (kv.join(':')||'').split(',').filter(Boolean)){const [x,y]=k.split('~');fig[x]=isNaN(+y)?y:+y}}
 try{const s=await page.evaluate(x=>exp(...x),[fig,move]);fs.writeFileSync(`${OUT}/${name}.glb`,Buffer.from(s,'base64'));console.log(name,fig.id,move,(s.length*.75/1e6).toFixed(1)+' MB')}catch(e){console.log(name,'FAIL',e.message.slice(0,200))}}
await b.close();server.close();

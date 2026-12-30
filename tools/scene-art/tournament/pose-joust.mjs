// Native S3 scene-only pose exporter: reuses pose-figures and the actual battle rig.
// Small, disposable browser batches bound memory. No shared source file is changed.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import {fileURLToPath} from 'node:url';import {figures,folk} from '../../battle-art/figures.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)),scene=path.dirname(here),root=path.resolve(scene,'../..'),out=path.join(process.env.SCENE_WORK||path.join(here,'work'),'figures');
const need=createRequire(process.env.TOOLS_PATH?path.join(process.env.TOOLS_PATH,'x.js'):import.meta.url);fs.mkdirSync(out,{recursive:true});
const POSES=String.raw`
 joust:[[0,{torso:[7,0,0],aR:[-.54,-.78,.31],fR:[.05,.05,1],wR:[0,0,1],aL:[.4,-.76,.46],fL:[-.45,.11,.88],nL:[.6,0,.8],tL:[.62,-.5,.58],sL:[.03,-.98,-.10],tR:[-.62,-.5,.58],sR:[-.03,-.98,-.10]}],[1,{}]],
 laureate:[[0,{torso:[-3,0,0],aR:[-.55,.69,.45],fR:[.56,.79,.22],aL:[.55,.69,.45],fL:[-.56,.79,.22],wR:[0,.94,.3],...STAND}],[1,{}]],
`;
const moves=fs.readFileSync(path.join(root,'tools/battle-art/moves.js'),'utf8').replace('const MOVES={','const MOVES={'+POSES).replace('function sample(list,t){','function sample(list,t){if(list.length===2&&!Object.keys(list[1][1]).length)list=[list[0],[1,list[0][1]]];').replace('return {bones,base,D,height,shield,rest()','return {bones,base,D,height,shield,weaponMeshes,rest()');
let src=fs.readFileSync(path.join(scene,'pose-figures.src.js'),'utf8');
src=src.replace("const g=await load('/'+fig.file),o=g.scene,out=new THREE.Scene();","const g=await load('/'+fig.file),o=g.scene,out=new THREE.Scene();let anchors={};");
src=src.replace("mx.stopAllAction();rig.rest();rig.pose(move,fig.pt||0)","mx.stopAllAction();rig.rest();rig.pose(move,fig.pt||0);if(fig.joust){for(const m of rig.weaponMeshes)m.visible=false;if(rig.shield)rig.shield.group.visible=false;for(const k of ['Hips','RightHand','LeftHand','Head']){const v=rig.bones[k].getWorldPosition(new THREE.Vector3());anchors[k]=[v.x,v.y,v.z]}}");
src=src.replace("if(!m.isMesh||!shown(m))return;if(fig.hide", "if(!m.isMesh||!shown(m))return;if(fig.horse&&!/^(Horse|GearB)/.test(m.name))return;if(fig.joust&&/^(Weapon|LanceTip)/i.test(m.name))return;if(fig.hide");
src=src.replace("o.updateMatrixWorld(true);const house=", "o.updateMatrixWorld(true);if(fig.creature){for(const k of ['Hips','Head','RightHand','LeftHand']){const bone=o.getObjectByName(k);if(!bone)throw Error('missing chimera anchor '+k);const v=bone.getWorldPosition(new THREE.Vector3());anchors[k]=[v.x,v.y,v.z]}}const house=");
src=src.replace("out.children.forEach(c=>c.position.y=-low);","out.children.forEach(c=>c.position.y=-low);for(const v of Object.values(anchors))v[1]-=low;");
src=src.replace("return btoa(s)};","return {data:btoa(s),anchors}};");
const {chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright'),esbuild=need('esbuild');
const js=(await esbuild.build({entryPoints:[scene+'/pose-figures.src.js'],bundle:true,format:'esm',write:false,nodePaths:[path.resolve(path.dirname(need.resolve('three')),'../..')],plugins:[{name:'joust',setup(b){b.onLoad({filter:/pose-figures\.src\.js$/},()=>({contents:src,loader:'js',resolveDir:scene}));b.onResolve({filter:/work\/moves\.js$/},()=>({path:'moves',namespace:'m'}));b.onLoad({filter:/.*/,namespace:'m'},()=>({contents:moves,resolveDir:scene}))}}]})).outputFiles[0].text;
const server=http.createServer((q,r)=>{const p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><script type="module" src="/page.js"></script>');return}if(p==='/page.js'){r.writeHead(200,{'content-type':'text/javascript'});r.end(js);return}const f=path.join(root,p);if(!f.startsWith(root+'/')||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const L=[...figures(root),...folk(root)],houses=['metal','crimson','raven','frost','thorn','sun','dragon','moon','wolf','crown','stone','char','ashborne','vein','shade'];const palette=['#64457e','#ad443e','#792a40','#288b91','#4e8a3e','#b78825','#a34b79','#686caa','#9a603b','#68747b','#416b47','#611d31','#b95a20','#4a6378','#6e7034','#234936'];
let tasks=[],which=process.argv.slice(2);
if(which.includes('diamond')){
 let h=L.find(f=>f.id==='troop-cavalry-2');tasks.push(['horse',{...h,gear:'b',horse:true,clip:'Walk',t:.34,tint:0xffffff},'carry']);
 tasks.push(['castle-15',{id:'castle-15',file:'assets/battle3d/models/castles/castle-diamond.glb',plain:true,style:'own',tint:0x234936},'carry']);
 for(const f of L.filter(f=>f.key?.startsWith('15:'))){
  let q={...f,tint:0xffffff};
  if(f.key==='15:Ava'){tasks.push([f.id+'-mounted',{...q,creature:true,clip:'Walk',t:.36},'carry'],[f.id+'-laurel',{...q,creature:true,clip:'Idle',t:.02},'carry'])}
  else tasks.push([f.id+'-mounted',{...q,joust:true},'joust'],[f.id+'-laurel',{...q,joust:true},'laureate']);
 }
}
if(!which.length||which.includes('stuff')||which.includes('crowd')){
 let h=L.find(f=>f.id==='troop-cavalry-2');tasks.push(['horse',{...h,gear:'b',horse:true,clip:'Walk',t:.34,tint:0xffffff},'carry']);
 for(const [i,f] of folk(root).entries())tasks.push(['folk'+i,{...f,tint:0xffffff},'carry']);
 for(const [i,h] of houses.entries()){let file='assets/battle3d/models/castles/castle-campaign-capital-'+h+'.glb';tasks.push(['castle-'+i,{id:'castle-'+i,file,plain:true,style:'own',tint:parseInt(palette[i].slice(1),16)},'carry'])}
}
let all=L.filter(f=>f.key&&f.id.startsWith('lord-'));if(which.includes('lords')||!which.length||which.some(x=>x.startsWith('lord-'))){
 for(const f of all.filter(f=>!f.key?.startsWith('15:')).filter(f=>!which.some(x=>x.startsWith('lord-'))||which.includes(f.id))){let id=f.key.split(':')[0],q={...f,joust:true,tint:parseInt(palette[id].slice(1),16)};tasks.push([f.id+'-mounted',q,'joust'],[f.id+'-laurel',q,'laureate'])}
}
if(which.includes('crowd')&&!which.includes('stuff'))tasks=tasks.filter(([n])=>n.startsWith('folk'));
tasks=tasks.filter(([n])=>!fs.existsSync(path.join(out,n+'.glb'))||!fs.existsSync(path.join(out,n+'.json')));
let failed=[];
for(let i=0;i<tasks.length;i+=6){const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']}),page=await b.newPage();page.on('pageerror',e=>console.log('ERR',e.message));await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>window.ready);
 for(const [n,f,pose] of tasks.slice(i,i+6)){try{let p=await page.evaluate(x=>exp(...x),[f,pose]);if((f.joust||f.creature)&&!p.anchors.Hips)throw Error('missing rig anchors');fs.writeFileSync(path.join(out,n+'.glb'),Buffer.from(p.data,'base64'));fs.writeFileSync(path.join(out,n+'.json'),JSON.stringify(p.anchors));console.log(n,pose,(p.data.length*.75/1e6).toFixed(2)+' MB')}catch(e){failed.push(n+': '+e.message);console.log('FAIL',failed.at(-1))}}
 await b.close();global.gc?.()
}
server.close();if(failed.length){console.error(failed);process.exitCode=1}

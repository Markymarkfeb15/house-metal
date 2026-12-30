#!/usr/bin/env node
// Makes the small standing pictures of the 60 named lords that the campaign map shows when it is zoomed out, while a lord's 3D model loads, and when
// more lords are on screen than the 3D renderer keeps. They come from the game's own renderer, so a picture and the live model look the same.
//   node tools/battle-art/map-lords.mjs
// Needs PLAYWRIGHT_PATH and CHROME_PATH like bake.mjs. Writes into assets/campaign3d: map-lords.webp (standing, exactly like the live model),
// map-lords-far.webp (the same, crisper and with a thin dark edge, so a lord reads on the zoomed-out map), map-lords-walk.webp (far style, four steps going
// left and four going right) and map-lords.js.
import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';import {createHash} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(here,'../..'),need=createRequire(import.meta.url),{chromium}=need(process.env.PLAYWRIGHT_PATH||'playwright');
const types={'.js':'text/javascript','.mjs':'text/javascript'};
const server=http.createServer((q,r)=>{let p=decodeURIComponent(new URL(q.url,'http://x').pathname);if(p==='/'){r.writeHead(200,{'content-type':'text/html'});r.end('<!doctype html><script src="/assets/campaign3d/manifest.js"></script>');return}
 let f=path.join(root,p);if(!f.startsWith(root+path.sep)||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),page=await browser.newPage();
page.on('console',m=>{if(/^EDGE/.test(m.text()))console.log(m.text())});
// How long each lord's Walk clip runs, from the model file itself.
const box={};new Function('globalThis',fs.readFileSync(path.join(root,'assets/campaign3d/manifest.js'),'utf8'))(box);
const walk=Object.fromEntries(Object.entries(box.hmCampaign3dManifest.models).filter(([k])=>k.startsWith("15:")).map(([k,a])=>{const b=fs.readFileSync(path.join(root,'assets/campaign3d',a.file)),j=JSON.parse(b.toString('utf8',20,20+b.readUInt32LE(12))),c=j.animations.find(a=>a.name==='Walk');return [k,Math.max(...c.samplers.map(q=>j.accessors[q.input].max[0]))]}));
await page.goto(`http://127.0.0.1:${server.address().port}/`);
const out=await page.evaluate(async walk=>{
 const R=await import('/assets/campaign3d/renderer.js'),SIZE=4.4*32,BIG=384,PX=192,WIDE=1152,FAR=128,SMALL=96,YAW=Math.PI*3/8,lords=[],fars=[],steps=[],cv=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
 async function shot(key,mode,step={}){const c=cv(BIG,BIG),g=c.getContext('2d',{willReadFrequently:true}),i=key.indexOf(':'),house=+key.slice(0,i),name=key.slice(i+1);g.setTransform(BIG/SIZE,0,0,BIG/SIZE,BIG/2,BIG*.75);
  const once=()=>new Promise(done=>{R.beginFrame();const ok=R.renderLord(g,house,name,{phase:.3,zoom:12,mode,...step,onReady:()=>done(false)});R.endFrame();if(ok)done(true)});
  if(!await once()&&!await once())throw Error('no model for '+key);return c}
 const light={day:[0,0,0],dawn:[0,0,0],dusk:[0,0,0]},keys=Object.keys(hmCampaign3dManifest.models).filter(k=>k.startsWith("15:"));
 function trim(c,n){const t=cv(n,n),g=t.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(c,0,0,n,n);
  const d=g.getImageData(0,0,n,n).data;let x0=n,y0=n,x1=0,y1=0;for(let y=0;y<n;y++)for(let x=0;x<n;x++)if(d[(y*n+x)*4+3]>3){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  return {t,x0,y0,w:x1-x0+1,h:y1-y0+1,n,edge:x0<1||y0<1||x1>n-2||y1>n-2}}
 // Far style: a dark edge round the figure (not round his shadow), sharper, a little brighter and stronger.
 function crisp(l){const n=l.n,g=l.t.getContext('2d'),im=g.getImageData(0,0,n,n),s=new Uint8ClampedArray(im.data),d=im.data,solid=(x,y)=>x<0||y<0||x>=n||y>=n?0:Math.max(0,(s[(y*n+x)*4+3]/255-.5)*2);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=(y*n+x)*4,me=solid(x,y);let edge=0;for(let v=-1;v<2;v++)for(let u=-1;u<2;u++)if(u||v)edge=Math.max(edge,solid(x+u,y+v)*(u&&v?.55:.85));
   if(me>0){for(let j=0;j<3;j++){let sum=0,k=0;for(const [u,v] of [[1,0],[-1,0],[0,1],[0,-1]])if(solid(x+u,y+v)>.6){sum+=s[((y+v)*n+x+u)*4+j];k++}let c=s[i+j];if(k)c+=(c-sum/k)*.55;d[i+j]=(c*1.13-128)*1.1+128}}
   const a=s[i+3]/255,b=edge*.8*(1-a),o=a+b;if(b>0){const e=[17,21,26];for(let j=0;j<3;j++)d[i+j]=(d[i+j]*a+e[j]*b)/o;d[i+3]=o*255}}
  g.putImageData(im,0,0);l.x0=Math.max(0,l.x0-1);l.y0=Math.max(0,l.y0-1);l.w=Math.min(n-l.x0,l.w+2);l.h=Math.min(n-l.y0,l.h+2);return l}
 for(const key of keys){const c=await shot(key,'day'),l=trim(c,PX);if(l.edge)console.log('EDGE '+key);lords.push({key,...l});fars.push({key,...crisp(trim(c,FAR))});
  for(const yaw of [-YAW,YAW])for(let k=0;k<4;k++){const l=trim(await shot(key,'day',{moving:true,yaw,phase:walk[key]*(k/4)+.001}),SMALL);if(l.edge)console.log('EDGE walk '+key);steps.push({key,...crisp(l)})}
  if(key.startsWith('0:')||key.startsWith('11:'))for(const mode in light){const e=(mode==='day'?c:await shot(key,mode)).getContext('2d').getImageData(0,0,BIG,BIG).data;for(let k=0;k<e.length;k+=4)if(e[k+3]>250)for(let j=0;j<3;j++)light[mode][j]+=e[k+j]}}
 // Shelves, tallest first.
 function pack(list){let x=0,y=0,row=0;for(const l of list.slice().sort((a,b)=>b.h-a.h)){if(x+l.w+2>WIDE){x=0;y+=row+2;row=0}l.x=x;l.y=y;x+=l.w+2;row=Math.max(row,l.h)}
  const sheet=cv(WIDE,y+row),g=sheet.getContext('2d');for(const l of list)g.drawImage(l.t,l.x0,l.y0,l.w,l.h,l.x,l.y,l.w,l.h);return sheet}
 const at=l=>[l.x,l.y,l.w,l.h,+(l.n/2-l.x0).toFixed(2),+(l.n*.75-l.y0).toFixed(2)],stand=pack(lords),far=pack(fars),going=pack(steps),pics={},farPics={},walks={};
 for(const l of lords)pics[l.key]=at(l);for(const l of fars)farPics[l.key]=at(l);for(const l of steps)(walks[l.key]??=[]).push(at(l));
 const tint={};for(const m of ['dawn','dusk'])tint[m]=light[m].map((v,j)=>Math.min(255,Math.round(v/light.day[j]*255)));
 const file=(c,q=.92)=>c.toDataURL('image/webp',q).split(',')[1];
 return {image:file(stand),far:file(far),going:file(going,.86),size:[stand,far,going].map(c=>c.width+'x'+c.height),json:{ppu:+(PX/SIZE).toFixed(5),farPpu:+(FAR/SIZE).toFixed(5),walkPpu:+(SMALL/SIZE).toFixed(5),tint,pics,far:farPics,walks}}},walk);
const dir=path.join(root,'diamond-map-fixture'),im=Buffer.from(out.image,'base64'),fa=Buffer.from(out.far,'base64'),go=Buffer.from(out.going,'base64');out.json.v=createHash('sha1').update(im).update(fa).update(go).update(JSON.stringify(out.json)).digest('hex').slice(0,8);
fs.writeFileSync(path.join(dir,'map-lords.webp'),im);fs.writeFileSync(path.join(dir,'map-lords-far.webp'),fa);fs.writeFileSync(path.join(dir,'map-lords-walk.webp'),go);
fs.writeFileSync(path.join(dir,'map-lords.js'),'// Written by tools/battle-art/map-lords.mjs. Where each lord stands on map-lords.webp (pics) and map-lords-far.webp (far), and his eight steps on map-lords-walk.webp (four going left, four\n// going right): x, y, width, height, and his feet.\nglobalThis.hmMapLords='+JSON.stringify(out.json)+';\n');
console.log(Object.keys(out.json.pics).length+' lords',out.size.join(' '),[im,fa,go].map(b=>(b.length/1024).toFixed(0)).join(' + ')+' KB','tint',JSON.stringify(out.json.tint));await browser.close();server.close();

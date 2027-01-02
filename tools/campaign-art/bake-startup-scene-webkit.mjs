// Native WebKit over-sheets for iOS: canvas edge rasterization differs from Chromium.
// Run npm install && npx playwright install webkit, then node tools/campaign-art/bake-startup-scene-webkit.mjs.
// This merges the WebKit rows into the Chromium manifest produced by bake-startup-scene-overviews.mjs.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import zlib from 'node:zlib';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..'),{webkit,devices}=createRequire(path.join(root,'package.json'))('playwright');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8'),version=html.match(/<meta name="house-metal-version" content="([^"]+)"/)?.[1],game=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(m=>m[1]).find(s=>s.includes('\ninstallHousePickers();'));
if(!version||!game)throw Error('Game source/version not found');let mark=game.length;for(let i=0;i<game.length;i+=61)mark=(mark*31+game.charCodeAt(i))|0;
const file=path.join(root,'assets/campaign3d/startup-scene-overviews.js'),out=path.join(root,'assets/campaign3d/startup-scene-overviews'),sandbox={};vm.runInNewContext(fs.readFileSync(file,'utf8'),sandbox);let manifest=sandbox.hmStartSceneOverviews;if(manifest.version!==version||manifest.mark!==mark)throw Error('Rebuild matching Chromium over-sheets first');
let houses=[0,10,11,12,13,14,15],widths=[[393,852],[375,812],[390,844],[402,874],[414,896],[428,926],[430,932],[440,956]],rows={},unique=new Map();
const mime={'.js':'text/javascript','.html':'text/html','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml','.gz':'application/gzip'};
const server=http.createServer((req,res)=>{let u=new URL(req.url,'http://local'),p=u.pathname==='/'?'/index.html':u.pathname,f=path.join(root,decodeURIComponent(p));if(!f.startsWith(root+path.sep)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);res.end();return}res.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream','cache-control':'public,max-age=600'});fs.createReadStream(f).pipe(res)});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));let browser=await webkit.launch();
try{
 const build=async([width,height])=>{let ctx=await browser.newContext({...devices['iPhone 14 Pro'],viewport:{width,height},screen:{width,height},isMobile:true,hasTouch:true,deviceScaleFactor:3,reducedMotion:'reduce'}),page=await ctx.newPage(),errors=[];try{await page.addInitScript(()=>{globalThis.hmNoStartupScene=true});page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await page.waitForFunction(()=>typeof S==='object'&&!!hmPaperRegion,null,{timeout:60000});
  for(let h of houses){
   if(h)await page.evaluate(async h=>{S.tactical=null;switchCampaign(h,true);await new Promise(z=>setTimeout(z,150));let b=document.getElementById('hmNoticeConfirm');if(document.getElementById('hmNoticeDialog')?.open)b.click();await new Promise(z=>setTimeout(z,120))},h);
   // The normal scene painter, without waiting for the unrelated whole terrain to settle.
   await page.evaluate(async()=>{let until=performance.now()+120000;while(performance.now()<until){if(hmPaperScene?.whole&&hmPaperScene.id===hmPaperRegion?.id&&hmPaperScene.key===hmPaperSceneKey()&&!hmPaperJob&&!hmSheetsOpening())return;if(hmPaperJob){cancelAnimationFrame(hmPaperSlice);hmPaperWork(0,true)}draw();await new Promise(z=>setTimeout(z,30))}throw Error('Native WebKit scene did not settle')});
   let r=await page.evaluate(async(known)=>{let sc=hmPaperScene,q=sc.q,cv=sc.over;if(S.turn!==0||mapZoom!==1||!sc.whole||sc.key!==hmPaperSceneKey()||q.id!==hmPaperRegion.id||sc.life.on||hmPaperStats.starterScene)throw Error('Not a fresh native WebKit over-sheet');
    let data=cv.getContext('2d',{willReadFrequently:true}).getImageData(0,0,cv.width,cv.height).data,pixelHash=await hmPaperDigest(data),sig=hmPaperStarterOverSignature(q),premult=bytes=>{let d=new Uint8Array(bytes.length);for(let i=0;i<bytes.length;i+=4){let a=d[i+3]=bytes[i+3];for(let k=0;k<3;k++)d[i+k]=Math.round(bytes[i+k]*a/255)}return d},premultHash=await hmPaperDigest(premult(data)),base64=null;
    if(!known.includes(pixelHash)){let c=document.createElement('canvas');c.width=cv.width;c.height=cv.height;let g=c.getContext('2d',{willReadFrequently:true});g.putImageData(new ImageData(new Uint8ClampedArray(data),cv.width,cv.height),0,0);if(await hmPaperDigest(premult(g.getImageData(0,0,c.width,c.height).data))!==premultHash)throw Error('WebKit native over pixels do not round-trip exactly in premultiplied RGBA');c.width=c.height=1;
     base64=await new Promise((ok,no)=>{let r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(new Blob([data]))})}
    return {house:S.playerHouse||0,place:hmPaperPlaceKey(q),signature:sig,pixelHash,premultHash,w:cv.width,h:cv.height,base64}},[...unique.keys()]);
   if(r.house!==h||errors.length)throw Error('Native house mismatch or error '+JSON.stringify({h,got:r.house,errors}));let image=unique.get(r.pixelHash);if(!image){let raw=Buffer.from(r.base64,'base64');if(raw.length!==r.w*r.h*4||createHash('sha256').update(raw).digest('hex')!==r.pixelHash)throw Error('RGBA data changed while baking');let bytes=zlib.gzipSync(raw,{level:9}),sha=createHash('sha256').update(bytes).digest('hex'),filename='webkit-over-'+sha.slice(0,16)+'.rgba.gz';fs.writeFileSync(path.join(out,filename),bytes);image={file:filename,sha,pixelHash:r.pixelHash,premultHash:r.premultHash,w:r.w,h:r.h,bytes:bytes.length,format:'rgba-gzip'};unique.set(r.pixelHash,image)}
   (rows[r.place]??={})[h]={key:createHash('sha256').update(r.signature).digest('hex'),...image};console.log(width,h,r.place,r.pixelHash,image.bytes);
  }
 }finally{await ctx.close()}};
 for(let i=0;i<widths.length;i+=2)await Promise.all(widths.slice(i,i+2).map(build));
 if(Object.keys(rows).length!==widths.length||Object.values(rows).some(r=>r[0]===undefined||houses.some(h=>!r[h])))throw Error('Incomplete WebKit native rows');
 let files=new Set([...unique.values()].map(img=>img.file));for(let f of fs.readdirSync(out))if(/^webkit-over-[0-9a-f]{16}\.rgba\.gz$/.test(f)&&!files.has(f))fs.unlinkSync(path.join(out,f));
 manifest.webkitRows=rows;let source='// Exact native opening settlement over-sheets, only for the recorded fresh house, engine and phone pixel transform.\nglobalThis.hmStartSceneOverviews='+JSON.stringify(manifest)+';\n';
 fs.writeFileSync(file,source);let digest=createHash('sha256').update(source).digest(),pin='assets/campaign3d/startup-scene-overviews.js?sha256='+digest.toString('hex')+'" integrity="sha256-'+digest.toString('base64')+'"',entry=/assets\/campaign3d\/startup-scene-overviews\.js(?:\?[^"]*)?"(?: integrity="sha256-[^"]+")?/;
 fs.writeFileSync(path.join(root,'index.html'),html.replace(entry,pin));console.log('Finished WebKit',Object.keys(rows).length,'phone layouts,',houses.length,'houses,',unique.size,'unique sheets',version,mark);
}finally{await browser.close();server.close()}

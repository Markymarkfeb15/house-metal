// Rebuild the lossless, native Spring Y1 landscape after a visual release.
// Run npm install and install Pillow for Python 3, then:
//   CHROME_PATH=/path/to/chromium node tools/campaign-art/bake-startup-overviews.mjs
// With the standard Playwright Chromium installed, CHROME_PATH is optional.
// Every image comes from a disposable fresh browser context, not a user's save.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import http from 'node:http';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const {chromium}=createRequire(path.join(root,'package.json'))('playwright');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8'),version=html.match(/<meta name="house-metal-version" content="([^"]+)"/)?.[1];
const game=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(m=>m[1]).find(s=>s.includes('\ninstallHousePickers();'));
if(!version||!game)throw Error('Game source/version not found');
let mark=game.length;for(let i=0;i<game.length;i+=61)mark=(mark*31+game.charCodeAt(i))|0;
const houses=[0,10,11,12,13,14,15],tmp=fs.mkdtempSync(path.join(os.tmpdir(),'hm-overviews-')),out=path.join(root,'assets/campaign3d/startup-overviews'),rows={},unique=new Map();
fs.mkdirSync(out,{recursive:true});
const mime={'.js':'text/javascript','.html':'text/html','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml'};
const server=http.createServer((req,res)=>{const u=new URL(req.url,'http://local'),p=u.pathname==='/'?'/index.html':u.pathname,file=path.join(root,decodeURIComponent(p));if(!file.startsWith(root+path.sep)||!fs.existsSync(file)||fs.statSync(file).isDirectory()){res.writeHead(404);res.end();return}
 res.writeHead(200,{'content-type':mime[path.extname(file)]||'application/octet-stream'});
 if(p==='/index.html'){let h=Number(u.searchParams.get('bake')||0);if(!houses.includes(h))throw Error('Unknown starting house');res.end(h?html.replace('return recovered||fresh();','return recovered||fresh('+h+');'):html)}
 else fs.createReadStream(file).pipe(res)
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox','--js-flags=--expose-gc']});
try{
 for(const h of houses){
  const ctx=await browser.newContext({viewport:{width:393,height:852},isMobile:true,hasTouch:true,deviceScaleFactor:3,reducedMotion:'reduce'});
  try{const page=await ctx.newPage(),errors=[];await page.addInitScript(()=>{globalThis.hmNoStartupOverview=true});page.on('pageerror',e=>errors.push(e.message));
   await page.goto('http://127.0.0.1:'+server.address().port+'/?bake='+h,{waitUntil:'domcontentloaded',timeout:120000});
   await page.waitForFunction(()=>typeof S==='object'&&S.p.length,null,{timeout:60000});
   if(!await page.evaluate(()=>hmPaperSettle(120000)))throw Error('Native painter did not finish for '+h);
   const r=await page.evaluate(async()=>{const key=hmPaperLandKey(),spec=hmPaperWholeSpec(1),entry=hmPaperWhole.get(spec.geo);if(S.turn!==0||mapZoom!==1||!entry||entry.key!==key||hmPaperBusy)throw Error('Not a fresh native overview');
    const bmp=entry.bmp,cv=new OffscreenCanvas(bmp.width,bmp.height),g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(bmp,0,0);const pixelHash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',g.getImageData(0,0,cv.width,cv.height).data)),x=>x.toString(16).padStart(2,'0')).join(''),blob=await cv.convertToBlob({type:'image/png'}),base64=await new Promise((ok,no)=>{let r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(blob)});return {house:S.playerHouse,signature:JSON.stringify([key,hmPaperState(),atmosphereMode,HM_LAND.style,HM_GREAT.on,spec.scale]),pixelHash,w:cv.width,h:cv.height,base64}});
   if(r.house!==h||errors.length)throw Error('Native house mismatch or error '+JSON.stringify(errors));
   let image=unique.get(r.pixelHash);
   if(!image){const png=path.join(tmp,'source.png'),webp=path.join(tmp,'native.webp');fs.writeFileSync(png,Buffer.from(r.base64,'base64'));const py=spawnSync('python3',['-c','from PIL import Image; import sys,hashlib; a=Image.open(sys.argv[1]).convert("RGBA"); a.save(sys.argv[2],"WEBP",lossless=True,quality=100,method=6,exact=True); b=Image.open(sys.argv[2]).convert("RGBA"); assert hashlib.sha256(b.tobytes()).hexdigest()==sys.argv[3]',png,webp,r.pixelHash],{encoding:'utf8'});if(py.status!==0)throw Error(py.stderr||'Lossless encode failed');let bytes=fs.readFileSync(webp),sha=createHash('sha256').update(bytes).digest('hex'),file='overview-'+sha.slice(0,16)+'.webp';fs.writeFileSync(path.join(out,file),bytes);image={file,sha,pixelHash:r.pixelHash,w:r.w,h:r.h,bytes:bytes.length};unique.set(r.pixelHash,image)}
   rows[h]={key:createHash('sha256').update(r.signature).digest('hex'),...image};console.log('House',h,r.pixelHash,image.bytes);
  }finally{await ctx.close()}
 }
 const manifest='// Lossless native Spring Y1 overview, verified for each playable starting house. A changed version or game source falls back to the native painter.\nglobalThis.hmStartOverviews='+JSON.stringify({version,mark,houses:rows})+';\n';
 fs.writeFileSync(path.join(root,'assets/campaign3d/startup-overviews.js'),manifest);
 const digest=createHash('sha256').update(manifest).digest();const pin='assets/campaign3d/startup-overviews.js?sha256='+digest.toString('hex')+'" integrity="sha256-'+digest.toString('base64')+'"';
 const entry=/assets\/campaign3d\/startup-overviews\.js(?:\?[^"]*)?"(?: integrity="sha256-[^"]+")?/;
 if(!entry.test(html))throw Error('Missing startup-overviews script tag');fs.writeFileSync(path.join(root,'index.html'),html.replace(entry,pin));
 console.log('Finished',houses.length,'homes,',unique.size,'unique images',version,mark);
}finally{await browser.close();server.close();fs.rmSync(tmp,{recursive:true,force:true})}

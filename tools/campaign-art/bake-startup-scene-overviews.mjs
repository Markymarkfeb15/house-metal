// Rebuild the native, lossless starting settlement/flag over-sheet for common phone widths.
// The under sheet (roads, borders, rivers), terrain and all moving items remain the regular painter.
// Run npm install and install Pillow for Python 3, then CHROME_PATH=/path/to/chromium node this file.
// All input campaigns are new temporary browser contexts; no player's saved data is read.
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
const houses=[0,10,11,12,13,14,15],phoneWidths=[[375,812],[390,844],[393,852],[402,874],[414,896],[428,926],[430,932],[440,956]],tmp=fs.mkdtempSync(path.join(os.tmpdir(),'hm-opening-scenes-')),out=path.join(root,'assets/campaign3d/startup-scene-overviews'),rows={},unique=new Map();
fs.mkdirSync(out,{recursive:true});
const mime={'.js':'text/javascript','.html':'text/html','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml'};
const server=http.createServer((req,res)=>{let u=new URL(req.url,'http://local'),p=u.pathname==='/'?'/index.html':u.pathname,f=path.join(root,decodeURIComponent(p));if(!f.startsWith(root+path.sep)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);res.end();return}
 res.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream','cache-control':'public,max-age=600'});
 if(p==='/index.html'){let h=Number(u.searchParams.get('bake')||0);if(!houses.includes(h))throw Error('Unknown starting house');res.end(h?html.replace('return recovered||fresh();','return recovered||fresh('+h+');'):html)}else fs.createReadStream(f).pipe(res)});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox','--js-flags=--expose-gc']});
try{
 for(let [width,height] of phoneWidths)for(let h of houses){
  let ctx=await browser.newContext({viewport:{width,height},isMobile:true,hasTouch:true,deviceScaleFactor:3,reducedMotion:'reduce'}),page=await ctx.newPage(),errors=[];
  try{await page.addInitScript(()=>{globalThis.hmNoStartupScene=true});page.on('pageerror',e=>errors.push(e.message));
   await page.goto('http://127.0.0.1:'+server.address().port+'/?bake='+h,{waitUntil:'domcontentloaded',timeout:120000});
   await page.waitForFunction(()=>typeof hmPaperScene==='object'&&hmPaperScene?.whole&&hmPaperScene.id===hmPaperRegion?.id&&hmPaperScene.key===hmPaperSceneKey()&&!hmPaperJob&&!hmSheetsOpening(),null,{timeout:120000});
   let r=await page.evaluate(async()=>{let sc=hmPaperScene,q=sc.q,cv=sc.over;if(S.turn!==0||mapZoom!==1||!sc.whole||sc.key!==hmPaperSceneKey()||q.id!==hmPaperRegion.id||sc.life.on||hmPaperStats.starterScene)throw Error('Not a fresh native over-sheet');let data=cv.getContext('2d',{willReadFrequently:true}).getImageData(0,0,cv.width,cv.height).data,hash=await hmPaperDigest(data),blob=await new Promise(ok=>cv.toBlob(ok,'image/png')),base64=await new Promise((ok,no)=>{let r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(blob)});
    let sig=hmPaperStarterOverSignature(q);return {house:S.playerHouse||0,place:hmPaperPlaceKey(q),signature:sig,pixelHash:hash,w:cv.width,h:cv.height,base64}});
   if(r.house!==h||errors.length)throw Error('Native house mismatch or error '+JSON.stringify(errors));let image=unique.get(r.pixelHash);
   if(!image){let png=path.join(tmp,'source.png'),webp=path.join(tmp,'native.webp');fs.writeFileSync(png,Buffer.from(r.base64,'base64'));let py=spawnSync('python3',['-c','from PIL import Image; import sys,hashlib; a=Image.open(sys.argv[1]).convert("RGBA"); a.save(sys.argv[2],"WEBP",lossless=True,quality=100,method=6,exact=True); b=Image.open(sys.argv[2]).convert("RGBA"); assert hashlib.sha256(b.tobytes()).hexdigest()==sys.argv[3]',png,webp,r.pixelHash],{encoding:'utf8'});if(py.status!==0)throw Error(py.stderr||'Lossless encode failed');let bytes=fs.readFileSync(webp),sha=createHash('sha256').update(bytes).digest('hex'),file='over-'+sha.slice(0,16)+'.webp';fs.writeFileSync(path.join(out,file),bytes);image={file,sha,pixelHash:r.pixelHash,w:r.w,h:r.h,bytes:bytes.length};unique.set(r.pixelHash,image)}
   (rows[r.place]??={})[h]={key:createHash('sha256').update(r.signature).digest('hex'),...image};console.log(width,h,r.place,r.pixelHash,image.bytes);
  }finally{await ctx.close()}
 }
 // Delete only obsolete generated sheets owned by this tool.
 let files=new Set([...unique.values()].map(img=>img.file));for(let f of fs.readdirSync(out))if(/^over-[0-9a-f]{16}\.webp$/.test(f)&&!files.has(f))fs.unlinkSync(path.join(out,f));
 let manifest='// Exact native opening settlement over-sheets, only for the recorded fresh house and phone pixel transform.\nglobalThis.hmStartSceneOverviews='+JSON.stringify({version,mark,rows})+';\n';
 fs.writeFileSync(path.join(root,'assets/campaign3d/startup-scene-overviews.js'),manifest);let digest=createHash('sha256').update(manifest).digest(),pin='assets/campaign3d/startup-scene-overviews.js?sha256='+digest.toString('hex')+'" integrity="sha256-'+digest.toString('base64')+'"';
 let entry=/assets\/campaign3d\/startup-scene-overviews\.js(?:\?[^"]*)?"(?: integrity="sha256-[^"]+")?/;if(!entry.test(html))throw Error('Missing script tag');fs.writeFileSync(path.join(root,'index.html'),html.replace(entry,pin));console.log('Finished',Object.keys(rows).length,'phone layouts,',houses.length,'houses,',unique.size,'unique sheets',version,mark);
}finally{await browser.close();server.close();fs.rmSync(tmp,{recursive:true,force:true})}

// House Metal: disposable startup terrain cache. Loaded before the inline game script.
// The script URL's exact content hash is checked in the native source test.
const overviewLandHelperFingerprint=(()=>{try{let key=new URL(document.currentScript.src,location.href).searchParams.get('sha256');return /^[0-9a-f]{64}$/.test(key||'')?key:null}catch(e){return null}})();
// One exact current-season overview pair between visits, even if play ends zoomed in.
// This is disposable render art, never a save. Ownership and campaign layers are always painted fresh.
let overviewLandDB=null,overviewLandWrite=null,overviewLandBusy=false,overviewLandHit=false,overviewLandSaved=false,overviewLandCodeHash=null,overviewLandAttempted=null,overviewLandWake=null;
function overviewLandSize(){let scale=hmWorldRasterScale(1);return {scale,w:Math.round(MAPW*scale),h:Math.round(MAPH*scale)}}
function overviewLandSignature(){if(S.tactical||typeof document.querySelector!=='function')return null;let version=document.querySelector('meta[name="house-metal-version"]')?.content,{scale,w,h}=overviewLandSize(),k=landKeys(1,false);if(!version||scale>2||!w||!h)return null;
 // landKeys describes the static pictures (season, terrain, building levels). Tree reservations
 // also use the settlement footprint: retain only the derived size factor and extra-castle flag,
 // not population, owner, or any other province data. No save content enters the database.
 let footprints=S.p.map((p,i)=>isCapital(i)?[1,0]:[0,Math.min(.14,(p.pop||0)/18000)]);
 return JSON.stringify([version,MAPW,MAPH,w,h,scale,mapMode,mapDetailMode,atmosphereMode,S.startLayoutVersion,k.under,k.over,geom.centers,geom.polys,geom.coast,footprints]);
}
async function overviewLandDigest(signature){if(!signature||!globalThis.crypto?.subtle)return null;let bytes=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(signature));return Array.from(new Uint8Array(bytes),v=>v.toString(16).padStart(2,'0')).join('')}
function overviewLandOpen(){if(overviewLandDB)return overviewLandDB;overviewLandDB=new Promise(resolve=>{try{if(typeof indexedDB==='undefined'||!globalThis.crypto?.subtle){resolve(null);return}let q=indexedDB.open('hm-overview-terrain-art-v1',1);q.onupgradeneeded=()=>{if(!q.result.objectStoreNames.contains('art'))q.result.createObjectStore('art')};q.onsuccess=()=>{let db=q.result;db.onversionchange=()=>db.close();resolve(db)};q.onerror=q.onblocked=()=>resolve(null)}catch(e){resolve(null)}});return overviewLandDB}
// Same-version art drafts also invalidate the picture. Hash the exact inline script once.
function overviewLandCodeKey(){if(overviewLandCodeHash)return overviewLandCodeHash;try{if(typeof indexedDB==='undefined'||!globalThis.crypto?.subtle)return null;let source=document.currentScript?.textContent;if(!source||source.length>6*1024*1024||!overviewLandHelperFingerprint)return null;
 // Include the loaded helper's actual executable function text, too. This prevents
 // same-version stale cache hits even if a helper is changed without updating its URL.
 let helper=[overviewLandSize,overviewLandSignature,overviewLandDigest,overviewLandOpen,overviewLandCodeKey,overviewLandKey,overviewLandGet,overviewLandCanvas,overviewLandRecord,overviewLandRead,overviewLandWarmPair,overviewLandBlob,overviewLandPut,overviewLandIdle,overviewLandPaint,scheduleOverviewLandWrite,finishStartupMap].map(f=>Function.prototype.toString.call(f)).join('\n');
 overviewLandCodeHash=overviewLandDigest(overviewLandHelperFingerprint+';'+helper+';'+source).catch(()=>null);return overviewLandCodeHash}catch(e){return null}}
async function overviewLandKey(signature){let code=await overviewLandCodeKey();return code&&signature?overviewLandDigest(code+';'+signature):null}
function overviewLandGet(db){return new Promise(resolve=>{try{let r=db.transaction('art','readonly').objectStore('art').get('overview');r.onsuccess=()=>resolve(r.result||null);r.onerror=()=>resolve(null)}catch(e){resolve(null)}})}
async function overviewLandCanvas(blob,w,h){let im=null,url=null;try{if(typeof createImageBitmap==='function')im=await createImageBitmap(blob);else{url=URL.createObjectURL(blob);im=new Image();im.src=url;await im.decode()}let iw=im.width||im.naturalWidth,ih=im.height||im.naturalHeight;if(iw!==w||ih!==h)return null;let cv=document.createElement('canvas');cv.width=w;cv.height=h;cv.getContext('2d').drawImage(im,0,0);return cv}catch(e){return null}finally{im?.close?.();if(url)URL.revokeObjectURL(url)}}
async function overviewLandRecord(signature){if(!signature)return null;try{let [db,key]=await Promise.all([overviewLandOpen(),overviewLandKey(signature)]);if(!db||!key)return null;let row=await overviewLandGet(db),{w,h}=overviewLandSize();if(!row||row.key!==key||row.w!==w||row.h!==h||!row.under||!row.over||row.under.type!=='image/png'||row.over.type!=='image/png'||row.under.size+row.over.size>10*1024*1024)return null;return {signature,row}}catch(e){return null}}
async function overviewLandRead(record){if(!record)return null;let {signature,row}=record;try{let [under,over]=await Promise.all([overviewLandCanvas(row.under,row.w,row.h),overviewLandCanvas(row.over,row.w,row.h)]);return under&&over?{signature,under,over}:null}catch(e){return null}}
function overviewLandBlob(cv){return new Promise(resolve=>{try{cv.toBlob(resolve,'image/png')}catch(e){resolve(null)}})}
function overviewLandPut(db,row){return new Promise(resolve=>{try{let t=db.transaction('art','readwrite');t.objectStore('art').put(row,'overview');t.oncomplete=()=>resolve(true);t.onerror=t.onabort=()=>resolve(false)}catch(e){resolve(false)}})}
function overviewLandIdle(){return new Promise(resolve=>{let done=()=>{if(overviewLandWake===done)overviewLandWake=null;resolve()};if(document.hidden){done();return}overviewLandWake=done;if(typeof requestIdleCallback==='function')requestIdleCallback(done,{timeout:3000});else setTimeout(done,300)})}
// Paint the exact zoom-one layers onto a detached canvas, never resize the displayed map,
// scroll it, redraw campaign layers, or alter saves. Globals used by the existing synchronous
// painters are restored in finally before the browser can render the visible frame.
function overviewLandPaint(paint,size){let cv=document.createElement('canvas');cv.width=size.w;cv.height=size.h;let g=cv.getContext('2d'),old={ctx,mapZoom,rasterScale,frameBounds};if(!g)return null;try{ctx=g;mapZoom=1;rasterScale=size.scale;frameBounds=null;g.setTransform(size.scale,0,0,size.scale,0,0);g.imageSmoothingEnabled=true;paint();return cv}finally{ctx=old.ctx;mapZoom=old.mapZoom;rasterScale=old.rasterScale;frameBounds=old.frameBounds}}
function scheduleOverviewLandWrite(hidden=false){if(startupOverview||S.tactical||marchAnimation||heroJourney||gesture||typeof document.createElement!=='function')return;let signature=overviewLandSignature();if(!signature||signature===overviewLandAttempted)return;if(overviewLandBusy){if(hidden)overviewLandWake?.();return}if(overviewLandWrite){if(hidden)overviewLandWrite();return}
 let run=async()=>{overviewLandWrite=null;if(startupOverview||S.tactical||marchAnimation||heroJourney||gesture)return;signature=overviewLandSignature();if(!signature||signature===overviewLandAttempted)return;overviewLandAttempted=signature;overviewLandSaved=false;overviewLandBusy=true;
  let interrupted=false,valid=()=>{let ok=!startupOverview&&!S.tactical&&!marchAnimation&&!heroJourney&&!gesture&&signature===overviewLandSignature();if(!ok)interrupted=true;return ok};try{let [db,key]=await Promise.all([overviewLandOpen(),overviewLandKey(signature)]);if(!db||!key||!valid())return;let size=overviewLandSize()
   let k=landKeys(1,false),reuse=mapZoom===1&&landUnder?.key===k.under&&landOver?.key===k.over&&landUnder.canvas.width===size.w&&landUnder.canvas.height===size.h&&landOver.canvas.width===size.w&&landOver.canvas.height===size.h;
   let under=reuse?landUnder.canvas:overviewLandPaint(paintLandUnder,size);if(!under||!valid())return;
   let ubPromise=overviewLandBlob(under);await overviewLandIdle();if(!valid())return;
   // At zoom one the live layers can be reused; if a zoom/season draw replaced one, paint
   // the second detached layer rather than copying a high-zoom canvas.
   let over=reuse&&mapZoom===1&&landOver?.key===k.over&&landOver.canvas.width===size.w&&landOver.canvas.height===size.h?landOver.canvas:overviewLandPaint(paintLandOver,size);if(!over||!valid())return;
   let [ub,ob]=await Promise.all([ubPromise,overviewLandBlob(over)]);if(!valid()||!ub||!ob||ub.size+ob.size>10*1024*1024)return;overviewLandSaved=await overviewLandPut(db,{key,w:size.w,h:size.h,under:ub,over:ob});
  }catch(e){}finally{overviewLandBusy=false;if(interrupted)overviewLandAttempted=null;if(overviewLandAttempted!==overviewLandSignature())scheduleOverviewLandWrite(document.hidden)}};
 let once=()=>{if(overviewLandWrite!==once)return;run()};overviewLandWrite=once;
 if(hidden||document.hidden){once();return}
 // Wait for the changed season's visible frame, then make one layer at a time in idle.
 requestAnimationFrame(()=>requestAnimationFrame(()=>{if(overviewLandWrite!==once)return;if(typeof requestIdleCallback==='function')requestIdleCallback(once,{timeout:3000});else setTimeout(once,300)}))}
// A verified warm row can be decoding right at the ordinary 600ms deadline.
 // Starting the synchronous terrain fallback at that instant can block the
 // bitmap callbacks themselves. Give only that validated warm record a short
 // asynchronous idle grace (never more than an additional 450ms). Missing or
 // invalid rows still take the existing immediate cold path. A real interaction
 // or hidden page cancels the wait so input does not pay the extra grace.
function overviewLandWarmPair(decoding){return new Promise(resolve=>{
 let settled=false,first=null,minimum=null,cap=null,idle=null;
 const eligible=()=>startupOverview&&mapZoom===1&&!document.hidden;
 const input=()=>finish(null),hidden=()=>{if(document.hidden)finish(null)};
 const finish=pair=>{if(settled)return;settled=true;for(let id of [first,minimum,cap])if(id!==null)clearTimeout(id);if(idle!==null&&typeof cancelIdleCallback==='function')cancelIdleCallback(idle);for(let name of ['pointerdown','touchstart','wheel','keydown'])window.removeEventListener(name,input,true);document.removeEventListener('visibilitychange',hidden);resolve(pair&&eligible()?pair:null)};
 if(!eligible()){finish(null);return}
 for(let name of ['pointerdown','touchstart','wheel','keydown'])window.addEventListener(name,input,{capture:true,passive:true});document.addEventListener('visibilitychange',hidden);
 decoding.then(finish,()=>finish(null));
 first=setTimeout(()=>{if(!eligible()){finish(null);return}
  minimum=setTimeout(()=>{if(!eligible()){finish(null);return}if(typeof requestIdleCallback==='function')idle=requestIdleCallback(()=>finish(null),{timeout:300});else finish(null)},120);
  cap=setTimeout(()=>finish(null),450)
 },600)
})}
function finishStartupMap(signature,reading){if(signature!==overviewLandSignature()){signature=overviewLandSignature();reading=overviewLandRecord(signature)}
 // Start decoding a matching record as soon as its read completes, in parallel with
 // the first overview presentation, rather than waiting two more animation frames.
 let decoding=reading.then(overviewLandRead);
 requestAnimationFrame(()=>requestAnimationFrame(async()=>{let wait=ms=>new Promise(resolve=>setTimeout(()=>resolve(null),ms));let record=await Promise.race([reading,wait(300)]),pair=record?await overviewLandWarmPair(decoding):null;if(!startupOverview)return;let valid=mapZoom===1&&pair&&pair.signature===overviewLandSignature()&&pair.under.width===c.width&&pair.under.height===c.height;startupOverview=false;if(valid){let geo=mapGeoKey(),k=landKeys();landUnder={key:k.under,geo,canvas:pair.under};landOver={key:k.over,geo,canvas:pair.over};overviewLandHit=true;overviewLandAttempted=pair.signature;overviewLandSaved=true}mapFrameCache=null;draw();scheduleOverviewLandWrite()}))}


// House Metal: paints the campaign landscape away from the screen's own thread, so zooming, a new season or
// a long drag never waits for it. It runs the game's own script (sent by the page, cut before its start-up),
// so there is only one set of painters. There is no page here: what the painters need of one is stood in for below.
let paperDpr=2,paperView={w:390,h:700},paperMap={x:0,y:0,w:390,h:549};
const nothing=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':k===Symbol.iterator?function*(){}:k==='then'?undefined:k==='length'?0:nothing,set:()=>true,has:()=>true,apply:()=>nothing,construct:()=>nothing});
// Pictures: fetched and decoded here, and handed to drawImage as bitmaps.
let waiting=0,arrived=[];
globalThis.Image=class{constructor(){this.complete=false;this.naturalWidth=this.naturalHeight=this.width=this.height=0;this.onload=this.onerror=null;this.job=null;this.at=''}
 get src(){return this.at}
 set src(v){this.at=v;if(/map-lords/.test(v))return;waiting++;this.job=fetch(new URL(v,paperBase)).then(r=>{if(!r.ok)throw Error('missing '+v);return r.blob()}).then(b=>createImageBitmap(b)).then(b=>{this.bitmap=b;this.width=this.naturalWidth=b.width;this.height=this.naturalHeight=b.height;this.complete=true});
  this.job.then(()=>this.onload?.({target:this}),()=>{this.complete=true;this.onerror?.({target:this})}).finally(()=>{waiting--;setTimeout(()=>{if(!waiting)for(let f of arrived.splice(0))f()},0)})}
 decode(){return this.job||Promise.reject(Error('no source'))}
 addEventListener(k,f){this['on'+k]=f}};
{const real=OffscreenCanvasRenderingContext2D.prototype.drawImage;OffscreenCanvasRenderingContext2D.prototype.drawImage=function(im,...a){return real.call(this,im instanceof Image?im.bitmap:im,...a)};
 const tile=OffscreenCanvasRenderingContext2D.prototype.createPattern;OffscreenCanvasRenderingContext2D.prototype.createPattern=function(im,r){return tile.call(this,im instanceof Image?im.bitmap:im,r)}}
const sheet=(w=300,h=150)=>{let cv=new OffscreenCanvas(w,h);cv.style={};cv.dataset={};cv.setAttribute=()=>{};return cv},mapSheet=sheet();
Object.defineProperties(mapSheet,{clientWidth:{get:()=>paperMap.w},offsetWidth:{get:()=>paperMap.w},clientHeight:{get:()=>paperMap.h},offsetHeight:{get:()=>paperMap.h}});
const box=(x,y,w,h)=>({left:x,top:y,width:w,height:h,right:x+w,bottom:y+h,x,y});
mapSheet.getBoundingClientRect=()=>box(paperMap.x,paperMap.y,paperMap.w,paperMap.h);mapSheet.addEventListener=()=>{};
const mapFrame={style:{},scrollLeft:0,scrollTop:0,clientLeft:0,clientTop:0,get clientWidth(){return paperView.w},get clientHeight(){return paperView.h},getBoundingClientRect:()=>box(0,0,paperView.w,paperView.h),addEventListener(){},appendChild(){}};
globalThis.window=globalThis;globalThis.localStorage={getItem:()=>null,setItem(){},removeItem(){}};
Object.defineProperty(globalThis,'devicePixelRatio',{get:()=>paperDpr,configurable:true});
globalThis.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});
globalThis.requestAnimationFrame=()=>0;globalThis.cancelAnimationFrame=()=>{};globalThis.requestIdleCallback=undefined;
globalThis.document=new Proxy({},{get:(t,k)=>k==='createElement'?tag=>tag==='canvas'?sheet():nothing:k==='getElementById'?id=>id==='map'?mapSheet:id==='mapwrap'?mapFrame:nothing:k==='querySelectorAll'?()=>[]:k==='querySelector'?()=>null:k==='hidden'?false:k==='addEventListener'?()=>{}:k==='currentScript'?null:nothing,set:()=>true});
let paperBase='';
// The page's timers have no business here. The painters use none.
const soon=setTimeout;globalThis.setInterval=()=>0;
onmessage=async({data:m})=>{
 if(m.boot){try{paperBase=m.base;const later=globalThis.setTimeout;globalThis.setTimeout=()=>0;try{importScripts(...m.scripts);let url=URL.createObjectURL(new Blob([m.game],{type:'text/javascript'}));try{importScripts(url)}finally{URL.revokeObjectURL(url)}}finally{globalThis.setTimeout=later}postMessage({ready:true})}catch(e){postMessage({failed:String(e&&e.stack||e)})}return}
 if(m.drop){paperDrop=m.drop;return}
 if('pause' in m){paperPause=m.pause?performance.now():0;return}
 if(m.rest){if(paperAt)paperRestLater=true;else mapPaperRest();return}
 if(m.prepare){paperReadying=(async()=>{paperAt=-1;try{mapPaperShut(await mapPaperOnce(m.prepare))}catch(e){}finally{paperAt=0;paperReadying=null}})();return}
 if(m.keep){mapPaperKeepArt(m.keep).then(()=>{if(m.keep.note)postMessage({kept:m.keep.note});if(m.keep.sceneNote)postMessage({sceneKept:m.keep.sceneNote})},()=>{if(m.keep.sceneNote)postMessage({sceneFailed:m.keep.sceneNote})});return}
 if(m.paint&&paperReadying){paperDrop=-1;await paperReadying;if(paperDrop===-1)paperDrop=0}
 if(m.paint)try{paperAt=m.paint.id;await mapPaperPaint(m.paint);paperAt=0;if(paperRestLater){paperRestLater=false;mapPaperRest()}}catch(e){paperAt=0;if(e===PAPER_DROP){if(paperRestLater)mapPaperRest();else mapPaperTidy();paperRestLater=false;postMessage({id:m.paint.id,dropped:true});return}postMessage({id:m.paint.id,failed:String(e&&e.stack||e)})}
};
// The painting itself, with the game's own functions. The landscape's layers are kept here from one job to the next.
let paperHouse=null,paperArt=0;
// A close view is painted in short spells. In between the painter hears that the zoom has moved on, and drops the picture, or that two fingers are on the
// screen, and waits.
const PAPER_DROP={};let paperReadying=null,paperAt=0,paperDrop=0,paperPause=0,paperSpell=0,paperRestLater=false;const paperBell=new MessageChannel();let paperRung=null;paperBell.port1.onmessage=()=>{let f=paperRung;paperRung=null;f?.()};
async function mapPaperPause(force=false){if(!force&&performance.now()-paperSpell<14)return;await new Promise(z=>{paperRung=z;paperBell.port2.postMessage(0)});while(paperPause&&performance.now()-paperPause<5000&&paperDrop!==paperAt)await new Promise(z=>soon(z,16));if(paperDrop===paperAt)throw PAPER_DROP;paperSpell=performance.now()}
function mapPaperSet(j){let s=j.state;S=Object.assign({armies:[],heroes:{},sieges:[],fleets:[],wagons:[],log:[]},s);if(paperHouse!==s.playerHouse+':'+s.startLayoutVersion){paperHouse=s.playerHouse+':'+s.startLayoutVersion;configureCampaignHouse(s.playerHouse)}
 [mapDetailMode,atmosphereMode]=j.modes;mapZoom=j.zoom;startupOverview=false;paperDpr=j.screen.dpr;paperView={w:j.screen.w,h:j.screen.h};let w=baseMapWidth()*mapZoom*hmCameraBoost(mapZoom);paperMap={x:0,y:0,w,h:w*MAPH/MAPW}}
// The whole land goes straight onto one sheet: no layer of it is kept for later, for each is as big as the map (25 MB).
function mapPaperLand(){prepareMapRaster();ctx.clearRect(0,0,MAPW,MAPH);paintLandUnder();drawOwnershipTint();paintLandOver()}
function mapPaperTake(){let picture=mapSheet.transferToImageBitmap();mapSheet.width=mapSheet.height=1;return picture}
// The land under a close view, small, for as long as only the view moves.
let paperBase0=null;
function mapPaperBase(){let k=landKeys(),key=[mapGeoKey(),k.under,k.over,S.p.map(p=>ownershipTintOpacity(p)?p.owner:'-').join()].join('|');if(paperBase0?.key!==key){paperBase0?.bmp.close();paperBase0=null;mapPaperLand();paperBase0={key,bmp:mapPaperTake()}}return paperBase0.bmp}
async function mapPaperOnce(j){mapPaperSet(j);if(j.kind==='view'){try{await hmGeometryPrepare(paperAt===-1,()=>!!paperAt&&paperDrop===paperAt||paperAt===-1&&!!paperPause)}catch(e){}if(paperAt&&paperDrop===paperAt||paperAt===-1&&paperPause)throw PAPER_DROP}ctx=mapSheet.getContext('2d');frameBounds=null;closeViewActive=false;
 if(j.kind==='whole'){paperBase0?.bmp.close();paperBase0=null;mapPaperLand();return mapPaperTake()}
 let base=mapPaperBase();if(!j.parts)return mapPaperPiece(base,j.q);let done=[];try{for(let q of j.parts)done.push(await mapPaperPiece(base,q))}catch(e){mapPaperShut(done);throw e}return done}
async function mapPaperPiece(base,q){let out=new OffscreenCanvas(q.cw,q.ch),view={left:0,top:0,width:q.width,height:q.height,offsetX:q.left,offsetY:q.top,sx:q.sx,sy:q.sy,dpr:q.dpr};paperView={w:q.width,h:q.height};paperMap={x:-q.left,y:-q.top,w:q.w,h:q.h};
 ctx=out.getContext('2d');ctx.setTransform(q.sx*q.dpr,0,0,q.sy*q.dpr,-q.left*q.dpr,-q.top*q.dpr);ctx.imageSmoothingEnabled=true;ctx.drawImage(base,0,0,MAPW,MAPH);closeViewActive=true;let own=ctx;frameBounds=viewBounds();try{for(let paint of liveReliefSteps(own)){await mapPaperPause();ctx=own;closeViewActive=true;paint()}}catch(e){out.width=out.height=1;throw e}finally{closeViewActive=false;frameBounds=null}let picture=out.transferToImageBitmap();out.width=out.height=1;return picture}
// The very first picture of a visit: sea, ground and mountains, before the woods and all they must keep clear of.
function mapPaperEarly(j){mapPaperSet(j);ctx=mapSheet.getContext('2d');frameBounds=null;closeViewActive=false;prepareMapRaster();ctx.clearRect(0,0,MAPW,MAPH);paintLandUnder();drawOwnershipTint();if(!hmCloseLand()){drawGeographicRidges();if(!hmLandNew){drawMetalMassif();drawAshborneWesternRidge();drawAshborneVolcano()}}if(!mapPaperSound(mapSheet))return;let early=mapPaperTake();postMessage({id:j.id,picture:early,more:true},[early])}
// The first normal overview no longer paints the entire ground and ranges twice. Publish the
// very same terrain (and the coastal relief, lakes and mountains in their normal order), then
// finish the woods on that same sheet. Copy the transferred pixels back in device space before
// handing the bitmap to the page; the final painter remains pixel-for-pixel the ordinary one.
function mapPaperProgressive(j){mapPaperSet(j);paperBase0?.bmp.close();paperBase0=null;ctx=mapSheet.getContext('2d');frameBounds=null;closeViewActive=false;prepareMapRaster();ctx.clearRect(0,0,MAPW,MAPH);paintLandUnder();drawOwnershipTint();
 paintLandOver(()=>{if(!mapPaperSound(mapSheet))return;let early=mapSheet.transferToImageBitmap();ctx.save();try{ctx.setTransform(1,0,0,1,0,0);ctx.globalCompositeOperation='copy';ctx.drawImage(early,0,0)}finally{ctx.restore()}postMessage({id:j.id,picture:early,more:true},[early])});
 return mapPaperTake()}
// Pictures this worker keeps can be emptied behind its back when a phone runs short of memory. It then says so instead of
// sending what it painted, and the page starts a new worker, which reads and paints everything afresh.
let paperLosses=0;
function mapPaperSound(sheet){return hmPictureLosses===paperLosses&&hmPicturesHeld()&&(!sheet||hmSeaSound(sheet))}
// The sheets the last picture was cut from are closed when it is done. The next one is nearly always cut from the same: they are opened first, or
// everything would be painted once without them and then a second time.
let paperNeeds=new Map();
async function mapPaperOpen(){for(let [id,tint] of paperNeeds){let s=stillSheets.get(id);if(s?.asleep)stillOpen(id,s,tint)}if(waiting)await Promise.race([new Promise(z=>arrived.push(z)),new Promise(z=>soon(z,2500))])}
function mapPaperNeeds(since){let all=new Map();for(let [id,s] of stillSheets)if((s.used||0)>=since&&!s.failed)all.set(id,!!s.mask);if(all.size)paperNeeds=all}
function mapPaperShut(p){for(let q of [p].flat())q?.close()}
async function mapPaperPaint(j){if(!j.early&&j.kind==='view')await mapPaperOpen();let since=performance.now(),progressive=j.early&&j.kind==='whole'&&hmLandNew&&!hmCloseLand(j.zoom);if(j.early&&!progressive)mapPaperEarly(j);let picture=progressive?mapPaperProgressive(j):await mapPaperOnce(j);if(!mapPaperSound()){mapPaperShut(picture);postMessage({id:j.id,lost:true});return}
 // Pictures the painters asked for while painting (trees, farms, stones) come later: wait for them, then paint what is final.
 for(let k=0;k<4&&waiting;k++){let slow=setTimeout(()=>{if(!picture)return;postMessage({id:j.id,picture,more:true},[picture].flat());picture=null},1200);await Promise.race([new Promise(z=>arrived.push(z)),new Promise(z=>setTimeout(z,9000))]);clearTimeout(slow);mapPaperShut(picture);paperBase0?.bmp.close();paperBase0=null;picture=await mapPaperOnce(j)}
 if(!mapPaperSound()){postMessage({id:j.id,lost:true});return}
 postMessage({id:j.id,picture},[picture].flat());if(j.kind==='view')mapPaperNeeds(since);mapPaperTidy()}
// After each picture only a small stock of trees, rocks and stamps stays, and the sheets they were cut from are closed.
function mapPaperTidy(){hmSheetRest(true);hmTrimLand(HM_MEMORY.trees,HM_MEMORY.rocks)}
async function mapPaperKeepArt({store,id,picture,pics,q:place,life}){let blobs=[];for(let p of pics||[picture]){let cv=new OffscreenCanvas(p.width,p.height);cv.getContext('2d').drawImage(p,0,0);p.close();blobs.push(await cv.convertToBlob({type:'image/webp',quality:pics?1:.94}));cv.width=cv.height=1}
 let db=await new Promise((ok,no)=>{let q=indexedDB.open(store,1);q.onupgradeneeded=()=>q.result.createObjectStore('art');q.onsuccess=()=>ok(q.result);q.onerror=q.onblocked=()=>no(Error('no store'))});let t=db.transaction('art','readwrite');t.objectStore('art').put(pics?{id,blobs,q:place,life}:{id,blob:blobs[0]},pics?'scene':'overview');await new Promise((z,no)=>{t.oncomplete=z;t.onerror=t.onabort=()=>no(Error('not kept'))});db.close()}
function mapPaperRest(){paperBase0?.bmp.close();paperBase0=null;mapSheet.width=mapSheet.height=1;hmSheetRest(true);for(let v of RELIEF.kept.values())hmEmpty(v?.canvas||v?.cv);RELIEF.kept.clear();RELIEF.bytes=0;hmReliefWindows.clear();hmTrimLand(0,0);for(let m of [campaignModels,castleModels,treeModels]){for(let v of m.values())hmEmpty(v);m.clear();m.bytes=0}for(let v of stillPics.values())hmEmpty(v.cv);stillPics.clear()}

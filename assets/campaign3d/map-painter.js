// House Metal: the campaign map's painter. Loaded before the game script; with ?map=older in the address, or on a browser without the means, the map draws the older way.
//
// The map used to repaint everything, land and all, for every tap, drag, step of a march and drift of weather.
// Now a picture is kept of each part and only what changed is painted again:
//  - the land: painted by a worker (map-painter-worker.js). Until a new picture arrives the last one stands in, enlarged;
//  - the scene: roads, rivers, borders (under) and villages, castles, scenery (over), kept until something in them changes;
//  - the live part: weather, highlights, names, armies, lords and ships, painted for every frame.
// All three cover the screen and some room around it, so a drag moves a finished picture.
const HM_PAPER={room:.22,tall:.16,pad:60,store:'hm-map-paper-v1',most:3};
let hmPaperWorker=null,hmPaperReady=false,hmPaperDead=false,hmPaperBusy=null,hmPaperWant=null,hmPaperSerial=0;
let hmPaperWhole=new Map(),hmPaperView=null,hmPaperRegion=null,hmPaperScene=null,hmPaperBack='',hmPaperStats={land:0,scenes:0,strips:0,draws:0,failed:''};
const hmPaperPossible=(()=>{try{return typeof Worker==='function'&&typeof OffscreenCanvas==='function'&&!!OffscreenCanvas.prototype.transferToImageBitmap&&typeof createImageBitmap==='function'&&typeof DOMMatrix==='function'&&!!new OffscreenCanvas(1,1).getContext('2d')&&localStorage.getItem('hm-map-painter')!=='off'&&!/[?&]map=older\b/.test(location.search)}catch(e){return false}})();
const hmPaperPage=document.currentScript?.src||location.href;
// A picture nobody shows any more: a bitmap is closed, a canvas emptied.
function hmPaperShut(b){for(let q of Array.isArray(b)?b:[b])if(q?.close)q.close();else hmEmpty(q)}
function hmPaperOn(){return hmPaperPossible&&!hmPaperDead}
// While a picture is on its way every arrival redraws the lords: they hold one pose until the map is finished, instead of being lit anew each time.
function hmPaperPainting(){return hmPaperOn()&&!!(hmPaperJob||hmPaperBusy||hmPaperWant)}
// The worker runs the very script this page runs, so both always paint alike.
// Called by the first line of the game's script, so that the worker reads it while the page does.
let hmPaperGame=null,hmPaperRenewed=0,hmPaperSuspended=false;
function hmPaperStart(){if(!hmPaperOn()||hmPaperWorker||hmPaperSuspended)return;try{hmPaperGame=hmPaperGame||document.currentScript;let all=[...document.querySelectorAll('script')],game=hmPaperGame?.textContent||'',cut=game.indexOf('\ninstallHousePickers();');if(cut<0)throw Error('no start-up line');
 let v=new URL(hmPaperPage).search;hmPaperWorker=new Worker(new URL('map-painter-worker.js'+v,hmPaperPage));
 let worker=hmPaperWorker;worker.onerror=e=>{e.preventDefault?.();if(hmPaperWorker===worker)hmPaperStop(e.message||'worker error')};worker.onmessage=e=>{if(hmPaperWorker===worker)hmPaperArrived(e.data);else hmPaperShut(e.data?.picture)};
 hmPaperWorker.postMessage({boot:true,base:location.href,scripts:all.filter(s=>s.src&&!s.dataset?.hmLazyArt&&!/startup-land-cache|startup-overviews|startup-scene-overviews|flat-sprite-cache|map-painter|renderer|campaign-ui|battle-screen|battle-leaders|lord-powers|second-weapons|assets\/scenes\//.test(s.src)).map(s=>s.src),game:game.slice(0,cut)});
 let mark=game.length;for(let i=0;i<game.length;i+=61)mark=(mark*31+game.charCodeAt(i))|0;hmPaperStats.mark=mark}catch(e){hmPaperStop(String(e))}}
function hmPaperNearHome(z){let w=baseMapWidth()*z*hmCameraBoost(z),h=w*MAPH/MAPW,k=w/MAPW,at=geom.centers[playerCapital()],size=360,left=Math.round(at.x*k-size/2),top=Math.round(at.y*k-size/2);return {id:-1,zoom:z,w,h,dpr:2,left,top,right:left+size,bottom:top+size,width:size,height:size,sx:k,sy:k,cw:size*2,ch:size*2,bounds:{x0:left/k-28,y0:top/k-28,x1:(left+size)/k+28,y1:(top+size)/k+28}}}
// The worker lost pictures it keeps (a phone short of memory): a new one takes over and is asked again. What is on the screen stays until then.
function hmPaperRenew(){if(hmPaperDead)return;if(++hmPaperRenewed>5){hmPaperStop('pictures lost too often');return}let job=hmPaperBusy;try{hmPaperWorker?.terminate()}catch(e){}hmPaperWorker=hmPaperBusy=null;hmPaperReady=false;hmPaperSceneSavePending='';if(hmPaperScene?.q.zoom===1)hmPaperSaveScene();if(!hmPaperWant)hmPaperWant=job;hmPaperStart();hmPaperSend()}
// Back from another app: anything the phone emptied meanwhile is painted again.
function hmPaperWake(){if(!hmPaperOn()||document.hidden||typeof S==='undefined'||!S||S.tactical)return;let lost=!hmHoldPictures();for(let [geo,v] of hmPaperWhole)if(!hmSeaSound(v.bmp)){hmPaperWhole.delete(geo);lost=true}if(!lost)return;if(hmPaperScene)hmPaperScene.key='';hmPaperView=null;hmPaperBack='';queueMapDraw()}
document.addEventListener?.('visibilitychange',hmPaperWake);
// Anything wrong: the older drawing takes over for the rest of the visit.
function hmPaperStop(why){if(hmPaperDead)return;hmPaperDead=true;hmPaperCancelStarterOver(hmPaperJob);hmPaperStarterOverEarly?.controller.abort();hmPaperStarterEarly?.controller.abort();hmPaperStarterLoad?.download?.controller.abort();clearTimeout(hmPaperStarterPrep);hmPaperStats.failed=why;hmPaperForget();for(let q of [hmPaperScene,hmPaperJob])if(q){hmEmpty(q.under);hmEmpty(q.over)}hmPaperShut(hmPaperView?.bmp);for(let v of hmPaperWhole.values())v.bmp.close?.();try{hmPaperWorker?.terminate()}catch(e){}hmPaperWorker=hmPaperBusy=hmPaperWant=hmPaperView=hmPaperRegion=hmPaperScene=hmPaperJob=null;hmPaperWhole.clear();mapFrameCache=null;hideCloseView();if(!S.tactical)queueMapDraw()}
// What the land is painted from. Test 'speed: ...' checks that the painters read nothing else of the campaign.
function hmPaperState(){return {turn:S.turn,startLayoutVersion:S.startLayoutVersion,playerHouse:S.playerHouse||0,towers:S.towers||[],p:S.p.map(p=>({name:p.name,owner:p.owner,terrain:p.terrain,b:p.b,pop:p.pop,extraCastle:p.extraCastle,outlaw:p.outlaw,resource:p.resource}))}}
function hmPaperLandKey(){return [landscapeSeason(),S.startLayoutVersion,S.playerHouse||0,mapMode,mapDetailMode,S.p.map(p=>[p.terrain,p.owner,p.b.join('.'),p.extraCastle?1:0].join()).join('|'),(S.towers||[]).map(q=>q.i).sort((a,b)=>a-b).join()].join(';')}
// Native source LRU can replace a decoded atlas without changing the number
// of ready sheets. A newly completed decode always invalidates the scene.
// The picture on the screen has all it needs: one that arrives now is for the strip ahead, and nothing here has to be painted again.
let hmPaperLiveLacks=false;
function hmPaperContent(){return hmPaperOn()&&closeViewActive&&!hmPaperLiveLacks&&!!hmPaperScene?.whole&&hmPaperScene.id===hmPaperRegion?.id}
function hmPaperArtCount(){return stillArtArrival}
function hmPaperSceneKey(){return [hmPaperLandKey(),atmosphereMode,march?1:0,mapLifeOn()?1:0,S.p.map(p=>(p.outlaw||'')+Math.round((p.pop||0)/60)).join(),JSON.stringify([S.towers,S.fleets]),(S.sieges||[]).map(z=>z.target).join()].join('#')}
// Which picture of the whole land this zoom shows, as mapGeoKey tells the older way.
function hmPaperWholeSpec(z){let live=hmCloseLand(z),tier=live?0:z>=3?1:0;return {scale:hmWorldRasterScale(z),tier,live,geo:hmWorldRasterScale(z).toFixed(3)+':'+tier+':'+(live?1:0)}}
// A page measures in 64ths of a point. While the map is pushed along, its size comes back a hair off: it is put right, or no picture would fit any more.
function hmPaperRect(){let r=c.getBoundingClientRect(),n=v=>Math.round(v*64)/64,width=n(r.width),height=n(r.height);return {left:r.left,top:r.top,right:r.left+width,bottom:r.top+height,width,height}}
// The pan moves a compositor layer, not the scroll surface. Reading the transformed
// canvas and viewport rectangles after every style write forces fresh synchronous
// layout on phones. Measure the fixed surface once per drag/glide and translate
// that rectangle in arithmetic. fitViewport/setZoom finish the gesture before
// changing the surface; the width/zoom/DPR guards also cover a changed layout.
let hmPaperPanWatch=false;
function hmPaperWatchPan(){if(hmPaperPanWatch)return;hmPaperPanWatch=true;let forget=()=>{if(gesture?.pan)gesture.pan.paperLayout=null};
 mapwrap.addEventListener('scroll',forget,{passive:true});window.visualViewport?.addEventListener('resize',forget,{passive:true});
 // The phone's browser bars or a panel can also change the viewport without a
 // new gesture. A single invalidation on resize is enough; no per-frame reads.
 if(typeof ResizeObserver==='function'){let observer=new ResizeObserver(forget);observer.observe(c);observer.observe(mapwrap)}}
function hmPaperLayout(){let p=gesture?.pan,dpr=window.devicePixelRatio||1,base=p?.paperLayout;if(p)hmPaperWatchPan();
 if(!base||base.zoom!==mapZoom||base.css!==c.style.width||base.device!==dpr){let r=hmPaperRect(),w=mapwrap.getBoundingClientRect(),phonePan=dpr>=3&&w.width<=600&&matchMedia('(pointer:coarse)').matches;
  base={r,w,zoom:mapZoom,css:c.style.width,device:dpr,phonePan,dpr:Math.min(phonePan?2:3,dpr),x:r.left-mapPanX,y:r.top-mapPanY,ox:mapwrap.scrollLeft+r.left-w.left-mapPanX,oy:mapwrap.scrollTop+r.top-w.top-mapPanY};if(p)p.paperLayout=base}
 let {r,w,x,y,ox,oy,phonePan}=base;let left=x+mapPanX,top=y+mapPanY;
 return {r:{left,top,right:left+r.width,bottom:top+r.height,width:r.width,height:r.height},w,ox,oy,phonePan,dpr:base.dpr}}
function hmPaperMetrics(){let {r,w,ox,oy,dpr,phonePan}=hmPaperLayout();if(!r.width||!r.height||!w.width||!w.height)return null;let left=Math.max(r.left,w.left),top=Math.max(r.top,w.top),right=Math.min(r.right,w.right),bottom=Math.min(r.bottom,w.bottom);if(right<=left||bottom<=top)return null;
 return {r,w,left:left-r.left,top:top-r.top,right:right-r.left,bottom:bottom-r.top,sx:r.width/MAPW,sy:r.height/MAPH,dpr,phonePan,ox,oy}}
function hmPaperCovers(q,m){return q&&q.zoom===mapZoom&&q.w===m.r.width&&q.dpr===m.dpr&&m.left>=q.left-1&&m.top>=q.top-1&&m.right<=q.right+1&&m.bottom<=q.bottom+1}
// The screen with some room around it, on whole device pixels.
function hmPaperRoom(m,tight=0){let vw=m.right-m.left,vh=m.bottom-m.top,px=v=>Math.round(v*m.dpr)/m.dpr,l=Math.max(0,m.left-vw*(tight||(m.phonePan?.55:HM_PAPER.room))),t=Math.max(0,m.top-vh*(tight||(m.phonePan?.5:HM_PAPER.tall))),r=Math.min(m.r.width,m.right+vw*(tight||(m.phonePan?.55:HM_PAPER.room))),b=Math.min(m.r.height,m.bottom+vh*(tight||(m.phonePan?.5:HM_PAPER.tall))),left=px(m.ox+l)-m.ox,top=px(m.oy+t)-m.oy,width=px(r-left),height=px(b-top);
 return {tight:!!tight,id:++hmPaperSerial,zoom:mapZoom,w:m.r.width,h:m.r.height,dpr:m.dpr,left,top,right:left+width,bottom:top+height,width,height,sx:m.sx,sy:m.sy,cw:Math.max(1,Math.round(width*m.dpr)),ch:Math.max(1,Math.round(height*m.dpr)),bounds:{x0:left/m.sx-28,y0:top/m.sy-28,x1:(left+width)/m.sx+28,y1:(top+height)/m.sy+28}}}
function hmPaperFace(g,q){g.setTransform(q.sx*q.dpr,0,0,q.sy*q.dpr,-q.left*q.dpr,-q.top*q.dpr);g.imageSmoothingEnabled=true}
// After a pinch the finished picture stays, larger or smaller, until the new one is ready: nothing is put together in between, so the next pinch can begin
// at once. First only what the screen shows is painted, then the room around it while the map lies still.
let hmPaperShown=null,hmPaperStay=0;
function hmPaperStays(){if(!hmPaperStay)return false;let q=hmPaperRegion,job=hmPaperJob;if(performance.now()-hmPaperStay<2600&&hmPaperOn()&&closeViewActive&&!S.tactical&&!marchAnimation&&!heroJourney&&!generalDrag&&job&&q&&job.id===q.id&&q.zoom===mapZoom&&job.key===hmPaperSceneKey()&&hmPaperCovers(q,hmPaperMetrics()||{}))return true;hmPaperStay=0;return false}
function hmPaperZoomed(){if(gesture)return;let m=hmPaperOn()&&closeViewActive&&hmPaperScene&&hmPaperShown&&!S.tactical?hmPaperMetrics():null;if(!m||hmPaperCovers(hmPaperRegion,m)){queueMapDraw();return}
 hmPaperForget();let q=hmPaperRegion=hmPaperRoom(m,.1);hmPaperWas={left:m.left,top:m.top,zoom:mapZoom};hmPaperAsk(q,hmPaperLandKey());hmPaperBuild(q,hmPaperSceneKey(),hmPaperArtCount());hmPaperStay=performance.now()}
if(hmPaperPossible)document.addEventListener('click',()=>{hmPaperStay=0},true);
// The room around a picture that was painted for the screen alone.
let hmPaperGrowAt=0;
function hmPaperGrow(){hmPaperGrowAt=0;let q=hmPaperRegion,sc=hmPaperScene;if(!q?.tight||!hmPaperOn()||!closeViewActive||S.tactical||q.zoom!==mapZoom)return;if(gesture||mapMoving(300)||hmPaperPainting()||hmPaperNext){hmPaperGrowSoon();return}
 let m=hmPaperMetrics();if(!m||!sc?.whole||sc.id!==q.id||!hmPaperCovers(q,m))return;let land=hmPaperLandKey(),key=hmPaperSceneKey(),live=hmPaperWholeSpec(mapZoom).live;if(sc.key!==key||live&&!(hmPaperView?.key===land&&hmPaperView.q.id===q.id))return;
 let n=hmPaperRoom(m);if(!hmPaperParts(q,n)){q.tight=false;return}hmPaperNext={q:n,key,job:null,land:live?null:true};hmPaperBuild(n,key,hmPaperArtCount());if(live)hmPaperAsk(n,land)}
function hmPaperGrowSoon(){if(!hmPaperGrowAt)hmPaperGrowAt=setTimeout(hmPaperGrow,320)}
// Sets the picture over the part of the map it shows, also while two fingers change the zoom.
function hmPaperPlace(){let q=hmPaperShown||hmPaperRegion,layer=closeViewCanvas;if(!q||!layer||!closeViewActive)return;let {r,ox,oy}=hmPaperLayout(),k=r.width/q.w;layer.style.left=ox+q.left*k+'px';layer.style.top=oy+q.top*k+'px';layer.style.width=q.width*k+'px';layer.style.height=q.height*k+'px'}
function hmPaperSheet(old,w,h){let cv=old||document.createElement('canvas');if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}else{let g=cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h)}return cv}
// Ask for the land this view needs. One picture is painted at a time and only the newest wish waits.
function hmPaperAsk(q,key){let spec=hmPaperWholeSpec(q.zoom),job=null;if(hmPaperStarterLoad&&(hmPaperStarterLoad.key!==key||q.zoom!==1)){hmPaperStarterLoad.download?.controller.abort();hmPaperStarterRelease()}
 if(!spec.live){let have=hmPaperWhole.get(spec.geo);if(have?.key!==key)job={kind:'whole',want:spec.geo+'|'+key}}
 else{let v=hmPaperView;if(!v||v.key!==key||v.zoom!==q.zoom||v.q.id!==q.id){let parts=v&&v.key===key?hmPaperParts(v.q,q):null;job={kind:'view',want:q.id+'|'+q.zoom+'|'+key,q};if(parts){job.parts=parts;job.from=v.q.id}}}
 if(!job){if(!hmPaperNext||hmPaperNext.q===q||hmPaperNext.key.split('#')[0]!==key||hmPaperNext.land)hmPaperWant=null;else hmPaperAsk(hmPaperNext.q,key);return}
 if(hmPaperBusy?.want===job.want&&!hmPaperBusy.dropped)return;if(hmPaperBusy?.kind==='view'&&!hmPaperBusy.dropped&&hmPaperBusy.zoom!==q.zoom){hmPaperBusy.dropped=true;hmPaperWorker?.postMessage({drop:hmPaperBusy.id})}Object.assign(job,{key,spec,early:job.kind==='whole'&&!hmPaperWhole.size,zoom:q.zoom,modes:[mapDetailMode,atmosphereMode],screen:{w:mapwrap.clientWidth,h:mapwrap.clientHeight,dpr:window.devicePixelRatio||1},state:hmPaperState()});hmPaperWant=job;if(job.kind==='whole'&&q.zoom===1)hmPaperMaybeStarter(key,spec);hmPaperSend()}
let hmPaperHold=false;
// While two fingers move, the painter rests too: a phone draws its pictures and the screen with the same chip.
let hmPaperRested=false;
function hmPaperFingers(on){if(hmPaperRested===on||!hmPaperWorker||!hmPaperOn())return;hmPaperRested=on;hmPaperWorker.postMessage({pause:on})}
function hmPaperSend(){if(!hmPaperWorker||hmPaperSuspended||hmPaperHold||hmPaperStarterHold||hmPaperBusy||!hmPaperWant)return;hmPaperBusy=hmPaperWant;hmPaperWant=null;hmPaperBusy.id=++hmPaperSerial;hmPaperBusy.t=performance.now();hmPaperWorker.postMessage({paint:hmPaperBusy})}
function hmPaperArrived(m){if(hmPaperDead){m.picture?.close?.();return}if(m.failed){hmPaperStop(m.failed);return}
 if(m.kept){try{localStorage.setItem('hm-map-paper',m.kept)}catch(e){}return}
 if(m.sceneKept||m.sceneFailed){let id=m.sceneKept||m.sceneFailed;if(hmPaperSceneSavePending===id){hmPaperSceneSavePending='';if(m.sceneKept)hmPaperStats.sceneSaved=id}return}
 if(m.ready){hmPaperReady=true;hmPaperStats.boot=Math.round(performance.now());hmPaperSend();
  // With the kept map on the screen the painter has nothing to do yet: it readies a close view of the capital, so that the first
  // zoom does not wait for what every one of them needs. A real wish puts an end to it.
  if(!S.tactical&&!hmPaperSuspended&&!hmPaperBusy&&!hmPaperHold&&hmPaperStats.scene==='kept')hmPaperWorker.postMessage({prepare:{kind:'view',zoom:3,q:hmPaperNearHome(3),modes:[mapDetailMode,atmosphereMode],screen:{w:mapwrap.clientWidth,h:mapwrap.clientHeight,dpr:window.devicePixelRatio||1},state:hmPaperState()}});return}
 let job=hmPaperBusy;if(!job||m.id!==job.id){hmPaperShut(m.picture);return}
 if(m.dropped){hmPaperBusy=null;hmPaperSend();return}
 // An exact baked overview already on screen must not be replaced by an incomplete worker shot.
 if(job.kind==='whole'&&hmPaperStarterKey===job.key&&hmPaperWhole.get(job.spec.geo)?.key===job.key){hmPaperShut(m.picture);if(!m.more){hmPaperBusy=null;hmPaperSend()}return}
 if(!m.lost&&!hmPaperStats.land&&!job.parts&&hmPaperBlank(m.picture)){hmPaperStop('blank picture');return}
 if(m.lost||job.kind==='whole'&&!hmSeaSound(m.picture)){m.picture?.close?.();hmPaperRenew();return}
 hmPaperStats.land++;hmPaperStats.last=Math.round(performance.now()-job.t);
 if(!m.more)hmPaperBusy=null;
 if(job.kind==='whole'){if(!m.more&&hmPaperStarterLoad?.key===job.key)hmPaperStarterLoad.download?.controller.abort();hmPaperKeep(job.spec.geo,job.key,m.picture);if(!m.more&&job.spec.geo===hmPaperWholeSpec(1).geo)hmPaperSave(job.key,m.picture)}else if(job.parts){if(m.more){hmPaperShut(m.picture);return}
  // Only the new strip of land was painted. It waits for the rest of its picture, or joins what is on the screen.
  if(hmPaperView?.q.id===job.from&&hmPaperView.key===job.key){if(hmPaperNext?.q===job.q){hmPaperNext.land={parts:job.parts,pics:m.picture};hmPaperSend();hmPaperSwap();return}hmPaperView.bmp=hmPaperJoin(hmPaperView.bmp,hmPaperView.q,job.q,job.parts,m.picture);hmPaperView.q=job.q;if(job.q!==hmPaperRegion)hmPaperWant=null}else hmPaperShut(m.picture)}
 else{hmPaperShut(hmPaperView?.bmp);hmPaperView={key:job.key,zoom:job.zoom,q:job.q,bmp:m.picture}}
 hmPaperBack='';hmPaperSend();if(!S.tactical&&!hmPaperFrame)hmPaperFrame=requestAnimationFrame(()=>{hmPaperFrame=0;if(!S.tactical&&(!gesture||gesture.kind!=='pinch'))draw()})}
let hmPaperFrame=0;
// A browser that hands back an empty picture gets the older drawing.
function hmPaperBlank(bmp){let cv=document.createElement('canvas');cv.width=cv.height=8;let g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(bmp,0,0,8,8);let d=g.getImageData(0,0,8,8).data,first=d[0]+d[1]*3+d[2]*7,alike=true;for(let i=0;i<d.length;i+=4){if(d[i+3]<200)return true;if(d[i]+d[i+1]*3+d[i+2]*7!==first)alike=false}return alike}
// Close up, the finer picture of the whole land has nothing to show once the close one is there. It goes when the map has been still a while.
if(hmPaperPossible)setInterval(()=>{if(!hmPaperOn()||typeof S==='undefined'||!S||S.tactical||gesture||hmPaperPainting()||!hmPaperView||hmPaperView.zoom!==mapZoom||!hmPaperWholeSpec(mapZoom).live||performance.now()-(hmPaperScene?.made||0)<6000)return;hmPaperThin()},3000);
// Far out the close picture has nothing to show.
if(hmPaperPossible)setInterval(()=>{if(!hmPaperView||typeof S==='undefined'||!S||S.tactical||gesture||hmPaperBusy||hmPaperWholeSpec(mapZoom).live||performance.now()-(hmPaperScene?.made||0)<2000)return;hmPaperShut(hmPaperView.bmp);hmPaperView=null},1500);
function hmPaperThin(){let first=hmPaperWholeSpec(1).geo;for(let [geo,v] of hmPaperWhole)if(geo!==first&&hmPaperWhole.has(first)){v.bmp.close?.();hmPaperWhole.delete(geo)}}
// A battle needs the memory more than a hidden map does.
if(hmPaperPossible)setInterval(()=>{if(!hmPaperOn()||typeof S==='undefined'||!S?.tactical||!hmPaperScene&&!hmPaperView)return;hmPaperForget();hmPaperCancelStarterOver(hmPaperJob);for(let q of [hmPaperScene,hmPaperJob])if(q){hmEmpty(q.under);hmEmpty(q.over)}hmPaperScene=hmPaperJob=hmPaperRegion=null;hmPaperShut(hmPaperView?.bmp);hmPaperView=null;hideCloseView();if(closeViewCanvas)closeViewCanvas.width=closeViewCanvas.height=1;hmStampsRest();hmPaperThin();if(!hmPaperBusy)hmPaperWorker?.postMessage({rest:true})},3000);
// The battle dialog covers the whole campaign. A whole-map job already in the
// worker is synchronous and cannot hear a pause until the expensive paint ends.
// Release that worker immediately, not three seconds later: otherwise it steals
// CPU and memory from the battle. The last completed layers and opening terrain
// stay available; the next actual map draw boots a worker for missing work only.
function hmPaperBattleSuspend(){if(!hmPaperOn()||hmPaperSuspended)return;hmPaperSuspended=true;hmPaperStats.battleSuspends=(hmPaperStats.battleSuspends||0)+1;
 clearTimeout(hmPaperStarterPrep);clearTimeout(hmPaperStarterOverWarmTimer);clearTimeout(hmPaperKeepLater);hmPaperSceneSavePending='';
 hmPaperStarterEarly?.controller.abort();hmPaperStarterEarly=null;hmPaperStarterOverEarly?.controller.abort();hmPaperStarterOverEarly=null;
 if(hmPaperStarterLoad){hmPaperStarterLoad.cancelled=true;hmPaperStarterAttempt.delete(hmPaperStarterLoad.key);hmPaperStarterLoad.download?.controller.abort()}hmPaperStarterHold=false;
 hmPaperForget();hmPaperCancelStarterOver(hmPaperJob);if(hmPaperJob){hmEmpty(hmPaperJob.under);hmEmpty(hmPaperJob.over);hmPaperDropParts(hmPaperJob);hmPaperJob=null}if(hmPaperSlice){cancelAnimationFrame(hmPaperSlice);hmPaperSlice=0}
 // A progressive whole may already have delivered a preview under the same
 // key. Keep it as a stand-in, but never let that cancelled preview count as
 // finished (or the next map visit would not request the detailed picture).
 let job=hmPaperBusy;if(job?.kind==='whole'){let v=hmPaperWhole.get(job.spec.geo);if(v?.key===job.key&&hmPaperStarterKey!==job.key)v.key='partial:'+v.key}
 else if(job?.kind==='view'&&hmPaperView?.q.id===job.q?.id){hmPaperShut(hmPaperView.bmp);hmPaperView=null}
 let worker=hmPaperWorker;hmPaperWorker=null;hmPaperBusy=hmPaperWant=null;hmPaperReady=hmPaperRested=false;try{worker?.terminate()}catch(e){}
}
if(hmPaperPossible&&typeof MutationObserver==='function'){let d=document.getElementById('tactical');if(d)new MutationObserver(()=>{if(d.open)hmPaperBattleSuspend();else if(hmPaperSuspended){hmPaperSuspended=false;if(!S.tactical){queueMapDraw();if(hmPaperScene?.q.zoom===1)hmPaperSaveScene()}}}).observe(d,{attributes:true,attributeFilter:['open']})}
// The picture for zoom one is always kept, and the last one used beside it.
function hmPaperKeep(geo,key,bmp){hmPaperWhole.get(geo)?.bmp.close?.();hmPaperWhole.delete(geo);hmPaperWhole.set(geo,{key,bmp,geo});let first=hmPaperWholeSpec(1).geo;for(let k of hmPaperWhole.keys()){if(hmPaperWhole.size<=HM_PAPER.most-1)break;if(k!==first&&k!==geo){hmPaperWhole.get(k).bmp.close?.();hmPaperWhole.delete(k)}}}
// The best picture of the whole land there is: the right one, else the finest one that is not out of date.
function hmPaperBest(spec,key){let own=hmPaperWhole.get(spec.geo);if(own?.key===key)return own;let best=null;for(let v of hmPaperWhole.values())if(!best||(v.key===key)>(best.key===key)||(v.key===key)===(best.key===key)&&v.bmp.width>best.bmp.width)best=v;return best}
// Before the first picture arrives: plain land in its own colours.
let hmPaperPlainPic=null;
function hmPaperPlain(g){let k=.4;if(!hmPaperPlainPic){let cv=document.createElement('canvas');cv.width=Math.round(MAPW*k);cv.height=Math.round(MAPH*k);let a=cv.getContext('2d'),keep=ctx;a.fillStyle='#2f5a6c';a.fillRect(0,0,cv.width,cv.height);a.scale(k,k);ctx=a;try{for(let i=0;i<S.p.length;i++){pathProvince(geom.polys[i]);ctx.fillStyle=atlasColor(i);ctx.fill()}drawOwnershipTint()}finally{ctx=keep}hmPaperPlainPic=cv}g.drawImage(hmPaperPlainPic,0,0,MAPW,MAPH)}
function hmPaperGround(g,q,key){let spec=hmPaperWholeSpec(q.zoom),best=hmPaperBest(spec,key);if(best){hmPaperPlainPic=null;g.drawImage(best.bmp,0,0,MAPW,MAPH)}else hmPaperPlain(g);
 let v=spec.live&&hmPaperView;if(v&&v.key.split(';')[0]===key.split(';')[0]){let a=v.q;g.drawImage(v.bmp,a.left/a.sx,a.top/a.sy,a.width/a.sx,a.height/a.sy)}}
// Under the picture lies the whole land, plainly, for a long drag past its edge.
function hmPaperBackdrop(key){let spec=hmPaperWholeSpec(1),best=hmPaperBest(spec,key),tag=best?best.geo+best.key:'plain'+key,w=Math.round(MAPW*spec.scale),h=Math.round(MAPH*spec.scale);if(hmPaperBack===tag&&c.width===w)return;if(c.width!==w||c.height!==h){c.width=w;c.height=h}hmPaperBack=tag;let g=c.getContext('2d');g.setTransform(spec.scale,0,0,spec.scale,0,0);g.imageSmoothingEnabled=true;if(best)g.drawImage(best.bmp,0,0,MAPW,MAPH);else hmPaperPlain(g)}
// New art tends to come in bursts: one new scene for each burst.
let hmPaperLater=0,hmPaperArtSeen=0,hmPaperArtAt=0;
function hmPaperSoon(ms){if(!hmPaperLater)hmPaperLater=setTimeout(()=>{hmPaperLater=0;if(!S.tactical)queueMapDraw()},ms)}
// The scene is painted a slice at a time between frames, on sheets of its own; the last scene stands in, moved and enlarged, until it is done.
let hmPaperJob=null,hmPaperSlice=0;
function hmPaperSteps(q){let list=[()=>drawSeaCrossings(!!march),drawNavies,drawConnectedRivers,drawRoads,drawGeographicBridges,drawGeographicFalls,terrainLight,()=>drawBorders(true)].map(paint=>({paint}));for(let i=0;i<S.p.length;i++){let a=provinceBounds[i],b=q.bounds;if(!a||a.x1>=b.x0&&a.x0<=b.x1&&a.y1>=b.y0&&a.y0<=b.y1)list.push({over:1,paint:()=>campaignProvinceArt(i)})}list.push({over:1,paint:drawOffshoreSkerries},{over:1,paint:()=>{if(mapZoom>=2.5)drawHarbors()}});for(let t of S.towers||[])list.push({over:1,paint:()=>drawRegionalTower(t)});return list}
function hmPaperBuild(q,key,art){if(hmPaperJob?.id===q.id&&hmPaperJob.key===key)return;if(hmPaperNext&&hmPaperNext.q!==q)hmPaperForget();hmHoldPictures();let have=hmPaperScene,parts=have?.whole&&have.key===key?hmPaperParts(have.q,q):null,old=hmPaperJob;hmPaperCancelStarterOver(old);
 if(old?.parts){hmPaperDropParts(old);old=null}
 // The map only moved: just the strip that comes into view is painted, on small sheets of its own.
 if(parts){if(old){hmEmpty(old.under);hmEmpty(old.over)}hmPaperJob={key,art,id:q.id,q,at:0,begun:performance.now(),from:have,parts:parts.map(p=>({q:p,under:hmPaperSheet(null,p.cw,p.ch),over:hmPaperSheet(null,p.cw,p.ch),life:null})),steps:[]};for(let p of hmPaperJob.parts)for(let s of hmPaperSteps(p.q))hmPaperJob.steps.push({...s,part:p});if(!hmPaperSlice)hmPaperSlice=requestAnimationFrame(hmPaperWork);return}
 hmPaperJob={key,art,id:q.id,q,at:0,begun:performance.now(),steps:hmPaperSteps(q),under:hmPaperSheet(old?.under,q.cw,q.ch),over:hmPaperSheet(old?.over,q.cw,q.ch),life:null};hmPaperMaybeStarterOver(hmPaperJob);if(!hmPaperSlice)hmPaperSlice=requestAnimationFrame(hmPaperWork)}
// All there is has been cut from the picture files: those beyond their budget close at once, unless the room around is painted next.
function hmPaperCut(q){if(!q.tight)hmSheetRest(false,true)}
let hmPaperNoSheet=null;const hmPaperNoLife={on:false,flags:[],smoke:[],mills:[],farms:[],stalls:[]};
function hmPaperNowhere(g){let no=hmPaperNoSheet||(hmPaperNoSheet=hmPaperSheet(null,2,2).getContext('2d'));no.setTransform(g.getTransform());return no}
function hmPaperWork(t,all=false){hmPaperSlice=0;let job=hmPaperJob;if(!job||S.tactical&&!all)return;if(!all&&(gesture?.preview||mapFingers()||hmPaperHold)){hmPaperSlice=requestAnimationFrame(hmPaperWork);return}
 // The zoom or the view changed since: the next draw asks again.
 if(job.q!==hmPaperRegion&&job.q!==hmPaperNext?.q||job.q.zoom!==mapZoom){if(!gesture)queueMapDraw();return}
 // Short slices, somewhat longer ones the longer it takes, but never so long that the next touch waits.
 let missed=stillMissed,asked=stillAsked,start=performance.now(),room=job.parts?(gesture?6:12):Math.min(gesture?14:28,Math.max(9,(start-job.begun)/5)),keep={ctx,mapLife,rasterScale,frameBounds,closeViewActive},done=false;
 try{rasterScale=job.q.sx*job.q.dpr;closeViewActive=true;let on=null,a,b;
  while(job.at<job.steps.length){let s=job.steps[job.at];if(s.over&&job.starterOver){
    let t=job.starterOver;if(!t.until)t.until=performance.now()+850;
    if(t.ready&&!job.dry&&!job.held&&!job.lacks&&hmPaperStarterOverCurrent(job)){t.used=true;hmPaperStats.starterSceneSkipped=job.steps.length-job.at;job.at=job.steps.length;job.life=hmPaperNoLife;job.starterUsed=true;hmPaperStats.starterScene=Math.round(performance.now());hmPaperStats.starterSceneKey=job.key;hmPaperStats.starterSceneStatus='ready';hmPaperCancelStarterOver(job);break}
    if(!all&&!job.dry&&!job.held&&!job.lacks&&t.pending&&performance.now()<t.until)break;
    hmPaperCancelStarterOver(job);
   }job.at++;let to=s.part||job;if(on!==to){on=to;a=to.under.getContext('2d');b=to.over.getContext('2d');frameBounds=to.q.bounds;hmPaperFace(a,to.q);hmPaperFace(b,to.q);if(!to.life){ctx=b;mapLifeBegin();to.life=mapLife}}mapLife=to.life;
   // A picture file is not open yet: this scene has to be painted again anyway. The rest is only walked through, on no sheet at all, so that every file it needs is opened now.
   if(!all&&!job.parts&&!job.dry&&stillAsked!==asked&&start-job.begun<4000)job.dry=true;if(job.dry){let no=hmPaperNowhere(s.over?b:a);ctx=no;mapLife=hmPaperNoLife}else ctx=s.over?b:a;s.paint();if(!all&&performance.now()-start>room)break}done=job.at>=job.steps.length}
 finally{({ctx,mapLife,rasterScale,frameBounds,closeViewActive}=keep)}
 // Something in this scene had to do without its picture, also if the file is back by now.
 if(stillMissed!==missed)job.held=true;
 if(stillAsked!==asked)job.lacks=true;
 if(!done){hmPaperSlice=requestAnimationFrame(hmPaperWork);return}
 if(job.parts){
  // The strip is still out of sight, so it can wait for pictures that are being opened, and is then painted once more with them.
  if(!all&&job.lacks&&performance.now()-job.begun<4000){if(hmSheetsOpening()){setTimeout(()=>{if(hmPaperJob===job&&!hmPaperSlice)hmPaperSlice=requestAnimationFrame(hmPaperWork)},40);return}
   job.lacks=job.held=false;job.at=0;job.art=hmPaperArtCount();for(let p of job.parts){p.life=null;hmPaperSheet(p.under,p.q.cw,p.q.ch);hmPaperSheet(p.over,p.q.cw,p.q.ch)}hmPaperSlice=requestAnimationFrame(hmPaperWork);return}
  hmPaperStats.strips=(hmPaperStats.strips||0)+1;hmPaperJob=null;
  if(hmPaperNext?.q===job.q){hmPaperNext.job=job;hmPaperCut(job.q);hmPaperSwap();return}
  hmPaperMerge(job);hmPaperCut(job.q);if(!all&&!S.tactical)draw();return}
 // A closed sheet is being opened again for this scene: the last one stays on the screen until its picture can be cut.
 if(!all&&performance.now()-job.begun<4000){let waking=hmSheetsWaking();if(waking){job.held=true;setTimeout(()=>{if(hmPaperJob===job&&!hmPaperSlice)hmPaperSlice=requestAnimationFrame(hmPaperWork)},40);return}
  if(job.dry&&hmSheetsOpening()){setTimeout(()=>{if(hmPaperJob===job&&!hmPaperSlice)hmPaperSlice=requestAnimationFrame(hmPaperWork)},40);return}
  if(job.held||job.dry){job.held=job.lacks=job.dry=false;job.at=0;job.life=null;job.art=hmPaperArtCount();hmPaperSheet(job.under,job.q.cw,job.q.ch);hmPaperSheet(job.over,job.q.cw,job.q.ch);hmPaperSlice=requestAnimationFrame(hmPaperWork);return}}
 hmPaperStats.scenes++;let old=hmPaperScene;hmPaperJob=null;hmPaperScene={key:job.key,art:job.art,id:job.id,q:job.q,made:performance.now(),under:job.under,over:job.over,life:job.life,whole:!job.lacks,starterExact:!!job.starterUsed};hmPaperCut(job.q);if(old)old.under.width=old.under.height=old.over.width=old.over.height=0;hmPaperSaveScene();if(job.starterUsed)hmPaperWarmStarterOver(job.key);if(!all&&!S.tactical)draw()}
// Moving on across the map. What is new in the picture q, when the picture a already shows the rest of it: one or two strips, each a small picture of its own.
function hmPaperParts(a,q){if(!a||a.zoom!==q.zoom||a.w!==q.w||a.dpr!==q.dpr||a.id===q.id)return null;let dx=Math.round((a.left-q.left)*q.dpr),dy=Math.round((a.top-q.top)*q.dpr),x0=Math.max(0,dx),y0=Math.max(0,dy),x1=Math.min(q.cw,dx+a.cw),y1=Math.min(q.ch,dy+a.ch);if(x1<=x0||y1<=y0||(x1-x0)*(y1-y0)<q.cw*q.ch*.25)return null;
 let out=[],add=(x,y,w,h)=>{if(w<1||h<1)return;let left=q.left+x/q.dpr,top=q.top+y/q.dpr,width=w/q.dpr,height=h/q.dpr,pad=HM_PAPER.pad;out.push({...q,px:x,py:y,left,top,right:left+width,bottom:top+height,width,height,cw:w,ch:h,bounds:{x0:left/q.sx-pad,y0:top/q.sy-pad,x1:(left+width)/q.sx+pad,y1:(top+height)/q.sy+pad}})};
 add(0,0,q.cw,y0);add(0,y1,q.cw,q.ch-y1);add(0,y0,x0,y1-y0);add(x1,y0,q.cw-x1,y1-y0);return out.length?out:null}
// Moves a finished sheet along and sets the new strips beside it.
function hmPaperJoin(sheet,a,q,parts,pics){let dx=Math.round((a.left-q.left)*q.dpr),dy=Math.round((a.top-q.top)*q.dpr),cv=sheet;if(!cv.getContext||cv.width!==q.cw||cv.height!==q.ch){cv=document.createElement('canvas');cv.width=q.cw;cv.height=q.ch}let g=cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='copy';g.drawImage(sheet,dx,dy);g.globalCompositeOperation='source-over';if(cv!==sheet)hmPaperShut(sheet);
 parts.forEach((p,k)=>{let r=p.q?.px!==undefined?p.q:p;g.clearRect(r.px,r.py,r.cw,r.ch);g.drawImage(pics[k],r.px,r.py)});hmPaperShut(pics);return cv}
function hmPaperDropParts(job){for(let p of job?.parts||[]){hmEmpty(p.under);hmEmpty(p.over)}}
// The strips a job painted join the scene they were painted for.
function hmPaperMerge(job){let sc=job.from;if(sc!==hmPaperScene||!sc.under.width){hmPaperDropParts(job);return false}
 sc.under=hmPaperJoin(sc.under,sc.q,job.q,job.parts,job.parts.map(p=>p.under));sc.over=hmPaperJoin(sc.over,sc.q,job.q,job.parts,job.parts.map(p=>p.over));
 if(sc.life?.on){let b=job.q.bounds,at=o=>o.m?.transformPoint?o.m.transformPoint({x:o.x||0,y:o.y||0}):o;for(let k of ['flags','smoke','mills','farms','stalls']){let seen=new Set(),all=[];for(let o of [...sc.life[k],...job.parts.flatMap(p=>p.life?.[k]||[])]){let p=at(o),id=Math.round(p.x*40)+','+Math.round(p.y*40);if(seen.has(id)||p.x<b.x0||p.x>b.x1||p.y<b.y0||p.y>b.y1)continue;seen.add(id);all.push(o)}sc.life[k]=all}}
 Object.assign(sc,{q:job.q,id:job.id,art:job.art,made:performance.now(),whole:!job.lacks});return true}
// The picture ahead: begun while the finger still has some way to go, shown once all of it is there. Until then the one on the screen stays as it is.
let hmPaperNext=null,hmPaperWas=null;
function hmPaperForget(){let n=hmPaperNext;hmPaperNext=null;if(!n)return;hmPaperDropParts(n.job);hmPaperShut(n.land?.pics);if(hmPaperJob?.q===n.q){hmPaperDropParts(hmPaperJob);hmPaperJob=null}}
// The same picture moved the way the map goes, with most of its room ahead; null when there is no need. The faster the map moves, the sooner it is begun.
function hmPaperShift(m,q,was){if(!q||!was||was.zoom!==mapZoom||q.zoom!==mapZoom||q.w!==m.r.width||q.dpr!==m.dpr)return null;
 let go=(from,to,pos,end,size,max,was,lead)=>{let spare=size-(end-pos),near=spare*.17+Math.min(spare*.6,(pos>was)===(lead>0)?Math.abs(lead):0),behind=spare*.18,move=pos-was;if(move>0&&to-end<near&&to<max-1)return Math.min(max-size,pos-behind);if(move<0&&pos-from<near&&from>1)return Math.max(0,end+behind-size);return from},px=v=>Math.round(v*m.dpr)/m.dpr;
 let left=px(m.ox+go(q.left,q.right,m.left,m.right,q.width,m.r.width,was.left,mapLeadX))-m.ox,top=px(m.oy+go(q.top,q.bottom,m.top,m.bottom,q.height,m.r.height,was.top,mapLeadY))-m.oy;
 if(Math.abs(left-q.left)<1&&Math.abs(top-q.top)<1)return null;
 let n={...q,id:++hmPaperSerial,left,top,right:left+q.width,bottom:top+q.height};n.bounds={x0:left/m.sx-28,y0:top/m.sy-28,x1:n.right/m.sx+28,y1:n.bottom/m.sy+28};return hmPaperParts(q,n)?n:null}
function hmPaperAhead(m){let q=hmPaperRegion,sc=hmPaperScene,was=hmPaperWas;hmPaperWas={left:m.left,top:m.top,zoom:mapZoom};if(!was||hmPaperNext||hmPaperJob||hmPaperBusy||!sc?.whole||sc.id!==q.id)return;
 let n=hmPaperShift(m,q,was);if(!n)return;let land=hmPaperLandKey(),key=hmPaperSceneKey(),live=hmPaperWholeSpec(mapZoom).live;if(sc.key!==key||live&&!(hmPaperView?.key===land&&hmPaperView.q.id===q.id))return;
 hmPaperNext={q:n,key,job:null,land:live?null:true};hmPaperBuild(n,key,hmPaperArtCount());if(live)hmPaperAsk(n,land)}
function hmPaperSwap(){let n=hmPaperNext;if(!n?.job||!n.land)return;if(gesture?.kind==='pinch'||n.q.zoom!==mapZoom||S.tactical){hmPaperForget();return}hmPaperNext=null;
 if(!hmPaperMerge(n.job)){hmPaperShut(n.land.pics);return}
 if(n.land.pics){hmPaperView.bmp=hmPaperJoin(hmPaperView.bmp,hmPaperView.q,n.q,n.land.parts,n.land.pics);hmPaperView.q=n.q}
 hmPaperRegion=n.q;if(!hmPaperFrame)hmPaperFrame=requestAnimationFrame(()=>{hmPaperFrame=0;if(!S.tactical&&gesture?.kind!=='pinch')draw()})}
// Trails and fields are worked out once for each province, which takes a moment. While the map lies still they are readied for the provinces round about,
// one at a time, so that a drag finds them done.
const hmPaperKnown=new Set();
function hmPaperReady1(){if(!hmPaperOn()||typeof S==='undefined'||!S||S.tactical||document.hidden||startupOverview||!hmPaperScene||!hmPaperRegion||mapMoving(1200)||hmPaperPainting())return false;if(localTrailCache.size<hmPaperKnown.size)hmPaperKnown.clear();
 let b=hmPaperRegion.bounds,x=(b.x0+b.x1)/2,y=(b.y0+b.y1)/2,best=-1,far=Infinity;for(let i=0;i<S.p.length;i++){if(hmPaperKnown.has(i))continue;let c=geom.centers[i],d=(c.x-x)**2+(c.y-y)**2;if(d<far){far=d;best=i}}if(best<0)return false;if(!localTrailCache.has(best)){provinceLocalTrails(best);return true}regionalSites(best);provinceScenery(best);hmPaperKnown.add(best);return true}
if(hmPaperPossible)(function next(){setTimeout(()=>{let more=false;try{more=hmPaperReady1()}catch(e){}next.wait=more?70:900;next()},next.wait||4000)})();
// Everything at once, for checks and pictures: the whole scene and the newest land.
async function hmPaperSettle(ms=20000){let until=performance.now()+ms;draw();while(hmPaperOn()&&performance.now()<until){if(hmPaperJob){cancelAnimationFrame(hmPaperSlice);hmPaperWork(0,true);draw()}if(!pinchRedrawTimer&&!gesture?.preview&&!hmPaperNext&&!hmPaperRegion?.tight&&hmPaperRegion?.zoom===mapZoom&&hmPaperScene?.id===hmPaperRegion?.id&&hmPaperReady&&!hmPaperBusy&&!hmPaperWant&&!hmPaperJob&&hmPaperScene?.art===hmPaperArtCount()&&![...stillSheets.values()].some(v=>v.opening))return true;await new Promise(z=>setTimeout(z,40));draw()}return !hmPaperOn()}
function hmPaperShow(g,scene,sheet,q){let a=scene.q;if(a===q){g.setTransform(1,0,0,1,0,0);g.drawImage(sheet,0,0);hmPaperFace(g,q)}else g.drawImage(sheet,a.left/a.sx,a.top/a.sy,a.width/a.sx,a.height/a.sy)}
function hmPaperDraw(){if(hmPaperSuspended||S.tactical)return true;if(!hmPaperWorker)hmPaperStart();let m=hmPaperMetrics();if(!m)return true;let layer=closeViewLayer();if(!layer||!closeViewContext)return false;let start=performance.now(),q=hmPaperRegion;hmPaperStats.draws++;if(gesture?.moved)hmPaperPanDrawn=true;
 let land=hmPaperLandKey(),key=hmPaperSceneKey(),next=hmPaperNext;if(next&&(next.key!==key||next.q.zoom!==mapZoom)){hmPaperForget();next=null}
 if(!hmPaperCovers(q,m)){
  // The finger was faster than the brush: the picture ahead comes on as far as it is.
  if(next&&hmPaperCovers(next.q,m)){hmPaperNext=null;q=hmPaperRegion=next.q;if(next.job)hmPaperMerge(next.job);if(next.land?.pics){hmPaperView.bmp=hmPaperJoin(hmPaperView.bmp,hmPaperView.q,q,next.land.parts,next.land.pics);hmPaperView.q=q}}
  else{hmPaperForget();let on=hmPaperShift(m,q,hmPaperWas);hmPaperWas={left:m.left,top:m.top,zoom:mapZoom};q=hmPaperRegion=on&&hmPaperCovers(on,m)?on:hmPaperRoom(m);if(!hmPaperOpening)hmPaperOpening=hmPaperPlaceKey(q)}}
 let g=closeViewContext,keep=ctx;hmPaperAsk(q,land);hmPaperBackdrop(land);
 rasterScale=q.sx*q.dpr;frameBounds=q.bounds;closeViewActive=true;
 let scene=hmPaperScene,art=hmPaperArtCount();if(scene?.whole)scene.art=art;if(art!==hmPaperArtSeen){hmPaperArtSeen=art;hmPaperArtAt=start}
 // Drawings that arrive one after another are painted in together, once no new one has come for a moment.
 if(!scene||scene.id!==q.id||scene.key!==key||scene.art!==art&&(start-hmPaperArtAt>450||start-scene.made>2500))hmPaperBuild(q,key,art);else if(scene.art!==art)hmPaperSoon(460);
 try{
  if(layer.width!==q.cw||layer.height!==q.ch){layer.width=q.cw;layer.height=q.ch}
  ctx=g;hmPaperFace(g,q);hmPaperGround(g,q,land);
  armyHits=[];mapLifeBegin();if(mapLife.on&&scene?.life.on)for(let k of ['flags','smoke','mills','farms','stalls'])mapLife[k]=scene.life[k].slice();
  let asked=stillAsked;drawCampaignWeather();if(scene)hmPaperShow(g,scene,scene.under,q);
  if(mapZoom<1.8)campaignChosenTerritory();
  let targets=selectedMapHero?new Set(heroTravelTargets(selectedMapHero)):null;for(let i=0;i<S.p.length;i++)if(inView(i))campaignHighlight(i,targets);
  if(scene)hmPaperShow(g,scene,scene.over,q);
  for(let i=0;i<S.p.length;i++)if(inView(i))campaignCaption(i);
  drawCampaignLive();hmPaperLiveLacks=stillAsked!==asked}finally{ctx=keep;frameBounds=null}
 hmPaperShown=q;hmPaperStay=0;layer.style.display='block';hmPaperPlace();if(q.tight)hmPaperGrowSoon();trackMapFrame(start);return true}
// After a drag the picture is still right: weather, names and living things are looked after once the map lies still, so a run of swipes is not interrupted.
let hmPaperRestTimer=0;
function hmPaperRest(){if(!hmPaperOn()||!closeViewActive||S.tactical||hmPaperPanDrawn||!hmPaperCovers(hmPaperRegion,hmPaperMetrics()||{}))return false;drawMiniMap();clearTimeout(hmPaperRestTimer);hmPaperRestTimer=setTimeout(()=>{hmPaperRestTimer=0;if(!S.tactical)queueMapDraw()},240);return true}
let hmPaperPanDrawn=false;
// A drag that nears the edge of the picture gets a new one while the finger still moves.
let hmPaperNear=0;
function hmPaperScrolled(){if(!hmPaperOn()||!closeViewActive||S.tactical||hmPaperNear)return;hmPaperNear=requestAnimationFrame(()=>{hmPaperNear=0;if(S.tactical||gesture?.kind==='pinch')return;let m=hmPaperMetrics();if(!m)return;if(!hmPaperCovers(hmPaperRegion,m))draw();else hmPaperAhead(m)})}
// The picture of the whole land is kept between visits, and so is the scene the map opens with. They are art only, never a save.
function hmPaperStore(){return new Promise((ok,no)=>{let q=indexedDB.open(HM_PAPER.store,1);q.onupgradeneeded=()=>q.result.createObjectStore('art');q.onsuccess=()=>{q.result.onversionchange=()=>q.result.close();ok(q.result)};q.onerror=q.onblocked=()=>no(Error('no store'))})}
// Both are fetched and opened while the game's own script is still being read.
async function hmPaperFetch(){let db=await hmPaperStore(),[land,scene]=await Promise.all(['overview','scene'].map(name=>new Promise(ok=>{let q=db.transaction('art','readonly').objectStore('art').get(name);q.onsuccess=()=>ok(q.result);q.onerror=()=>ok(null)})));db.close();let open=b=>b?createImageBitmap(b).catch(()=>null):null,[bmp,under,over]=await Promise.all([land?.blob,scene?.blobs?.[0],scene?.blobs?.[1]].map(open));return {land:land&&bmp?{id:land.id,bmp}:null,scene:scene&&under&&over?{...scene,under,over}:null}}
const hmPaperKept=(()=>{try{return hmPaperPossible&&typeof indexedDB!=='undefined'&&localStorage.getItem('hm-map-paper')?Promise.race([hmPaperFetch(),new Promise(z=>setTimeout(z,3500,null))]).catch(()=>null):null}catch(e){return null}})();
// A speed-only release can declare the exact preceding art revision compatible.
// Otherwise a version change keeps doing the conservative native repaint. The
// pinned manifest must match BOTH the running version and game source, and the
// normal geography, placement and full campaign-state keys still have to match.
function hmPaperStoreKey(key){let v=document.querySelector('meta[name="house-metal-version"]')?.content,m=globalThis.hmStartOverviews;let art=v===m?.version&&hmPaperStats.mark===m.mark&&typeof m.cacheVersion==='string'?m.cacheVersion:v;return [art,hmPaperStats.mark,hmPaperWholeSpec(1).geo,key].join('~')}
function hmPaperSave(key,bmp){if(typeof indexedDB==='undefined'||hmPaperStats.saved===key)return;hmPaperStats.saved=key;let id=hmPaperStoreKey(key),note=hmPaperNote(id);
 createImageBitmap(bmp).then(copy=>hmPaperWorker?.postMessage({keep:{store:HM_PAPER.store,id,picture:copy,note}},[copy])).catch(()=>{})}
// The scene is kept once it has stood a moment: the one of the view the game opens with, and no other.
let hmPaperOpening='',hmPaperKeepLater=0,hmPaperSceneSavePending='';
function hmPaperPlaceKey(q){return [q.zoom,q.w,q.h,q.dpr,q.left,q.top,q.cw,q.ch].map(v=>Math.round(v*100)/100).join()}
function hmPaperSaveScene(){clearTimeout(hmPaperKeepLater);let sc=hmPaperScene;if(typeof indexedDB==='undefined'||!sc||sc.q.zoom!==1||sc.q.tight||hmPaperPlaceKey(sc.q)!==hmPaperOpening)return;
 hmPaperKeepLater=setTimeout(async()=>{hmPaperKeepLater=0;let pics=null,id='',worker=hmPaperWorker;try{
  if(hmPaperScene!==sc||!sc.whole||!sc.starterExact&&sc.art!==hmPaperArtCount()||S.tactical)return;
  if(gesture||hmPaperPainting()||hmSheetsOpening()||!worker||!hmPaperReady){hmPaperSaveScene();return}
  id=hmPaperStoreKey(sc.key)+'~'+hmPaperOpening;if(hmPaperStats.sceneSaved===id||hmPaperSceneSavePending===id)return;
  let life=null;try{let {on,flags,smoke,mills,farms,stalls}=sc.life;life=structuredClone({on,flags,smoke,mills,farms,stalls})}catch(e){return}
  hmPaperSceneSavePending=id;pics=await Promise.all([createImageBitmap(sc.under),createImageBitmap(sc.over)]);
  if(worker!==hmPaperWorker||hmPaperScene!==sc||S.tactical){if(hmPaperSceneSavePending===id)hmPaperSceneSavePending='';hmPaperShut(pics);if(hmPaperScene===sc&&!S.tactical)hmPaperSaveScene();return}
  worker.postMessage({keep:{store:HM_PAPER.store,id,pics,q:{...sc.q},life,sceneNote:id}},pics);pics=null;
 }catch(e){hmPaperShut(pics);if(hmPaperSceneSavePending===id)hmPaperSceneSavePending=''}},2500)}
// Exact native starting landscape, reused only for the precise state and art version it was baked from.
// Cache/scene recall remains first priority. The optional download races the normal painter; an atlas
// arriving after the final worker picture is discarded. Never hold the painter on a slow connection.
let hmPaperStarterLoad=null,hmPaperStarterHold=false,hmPaperStarterKey='',hmPaperStarterAttempt=new Set();
function hmPaperStarterManifest(){let m=globalThis.hmStartOverviews,v=document.querySelector('meta[name="house-metal-version"]')?.content;return hmPaperOn()&&!globalThis.hmNoStartupOverview&&m?.version===v&&typeof globalThis.crypto?.subtle?.digest==='function'?m:null}
function hmPaperStarterEntry(){let m=hmPaperStarterManifest();return m&&m.mark===hmPaperStats.mark&&S.turn===0&&mapZoom===1&&!S.tactical&&HM_LAND.style==='a'&&HM_GREAT.on?m.houses[S.playerHouse||0]:null}
function hmPaperStarterSignature(key){return JSON.stringify([key,hmPaperState(),atmosphereMode,HM_LAND.style,HM_GREAT.on,hmPaperWholeSpec(1).scale])}
async function hmPaperDigest(bytes){return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('')}
function hmPaperStarterFetch(entry){let controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),25000),url=new URL('startup-overviews/'+entry.file,hmPaperPage);
 let promise=fetch(url,{signal:controller.signal,cache:'force-cache'}).then(r=>r.ok?r.blob():null).catch(()=>null).finally(()=>clearTimeout(timeout));return {file:entry.file,controller,promise}}
// On a first visit there is no campaign or saved art to compete with. The script can request the
// one common image while the large game script is being read. On repeat/slow-data visits wait for state validation.
let hmPaperStarterEarly=(()=>{try{let m=hmPaperStarterManifest();if(!m||localStorage.getItem('hm-map-paper')||localStorage.getItem('metal-diamond-v2')||navigator.connection?.saveData||/2g/.test(navigator.connection?.effectiveType||''))return null;let rows=Object.values(m.houses);return rows.length&&rows.every(x=>x.file===rows[0].file)?hmPaperStarterFetch(rows[0]):null}catch(e){return null}})();
function hmPaperStarterRelease(){hmPaperStarterHold=false;hmPaperSend()}
async function hmPaperKeepBlob(key,id,blob){try{let db=await hmPaperStore();if(hmPaperLandKey()!==key){db.close();return}let tx=db.transaction('art','readwrite');tx.objectStore('art').put({id,blob},'overview');await new Promise((ok,no)=>{tx.oncomplete=ok;tx.onerror=tx.onabort=no});db.close();if(hmPaperLandKey()===key)localStorage.setItem('hm-map-paper',hmPaperNote(id))}catch(e){}}
function hmPaperMaybeStarter(key,spec){if(hmPaperHold||hmPaperStarterLoad||!spec||spec.live||mapZoom!==1||hmPaperWhole.get(spec.geo)?.key===key&&!hmPaperBusy||hmPaperStarterAttempt.has(key))return false;
 let entry=hmPaperStarterEntry();if(!entry||navigator.connection?.saveData||/2g/.test(navigator.connection?.effectiveType||'')){hmPaperStarterEarly?.controller.abort();hmPaperStarterEarly=null;return false}
 let signature=hmPaperStarterSignature(key);hmPaperStarterAttempt.add(key);if(hmPaperStarterAttempt.size>16)hmPaperStarterAttempt.delete(hmPaperStarterAttempt.values().next().value);
 let early=hmPaperStarterEarly;hmPaperStarterEarly=null;if(early&&early.file!==entry.file){early.controller.abort();early=null}
 let job={key,geo:spec.geo,entry,signature,download:early};hmPaperStarterLoad=job;hmPaperStarterHold=true;hmPaperStats.bundleStatus='loading';
 // The normal worker starts after this short head start even if an image has not arrived.
 let timer=setTimeout(hmPaperStarterRelease,1000);hmPaperTryStarter(job).finally(()=>{clearTimeout(timer);if(hmPaperStarterLoad===job)hmPaperStarterLoad=null;job.download?.controller.abort();hmPaperStarterRelease()});return true}
async function hmPaperTryStarter(job){let {key,geo,entry,signature}=job,bmp=null;let current=()=>!job.cancelled&&!hmPaperSuspended&&!hmPaperDead&&!S.tactical&&mapZoom===1&&hmPaperLandKey()===key&&hmPaperStarterSignature(key)===signature;
 try{if(await hmPaperDigest(new TextEncoder().encode(signature))!==entry.key||!current()){hmPaperStats.bundleStatus='state mismatch';return false}
  job.download=job.download||hmPaperStarterFetch(entry);let blob=await job.download.promise;if(!blob){hmPaperStats.bundleStatus='unavailable';return false}
  if(!current()){hmPaperStats.bundleStatus='map changed';return false}
  if(hmPaperWhole.get(geo)?.key===key&&!hmPaperBusy){hmPaperStats.bundleStatus='worker finished first';return false}
  if(blob.size!==entry.bytes||await hmPaperDigest(await blob.arrayBuffer())!==entry.sha){hmPaperStats.bundleStatus='integrity mismatch';return false}
  bmp=await createImageBitmap(blob);if(bmp.width!==entry.w||bmp.height!==entry.h||!hmSeaSound(bmp)||!current()){hmPaperStats.bundleStatus='image unavailable';return false}
  if(hmPaperWhole.get(geo)?.key===key&&!hmPaperBusy){hmPaperStats.bundleStatus='worker finished first';return false}
  hmPaperKeep(geo,key,bmp);bmp=null;hmPaperStarterKey=key;hmPaperStats.bundled=Math.round(performance.now());hmPaperStats.bundleStatus='ready';hmPaperStats.saved=key;hmPaperBack='';
  if(hmPaperWant?.want===geo+'|'+key)hmPaperWant=null;
  // A whole-map paint is synchronous in the worker. Once the verified starter won its race, cancel only that obsolete job instead of spending seconds on artwork we already display.
  if(hmPaperBusy?.kind==='whole'&&hmPaperBusy.key===key&&hmPaperBusy.spec.geo===geo){let worker=hmPaperWorker;hmPaperWorker=null;hmPaperBusy=null;hmPaperReady=false;hmPaperSceneSavePending='';if(hmPaperScene?.q.zoom===1)hmPaperSaveScene();hmPaperStats.starterCancelledPaint=true;try{worker?.terminate()}catch(e){}hmPaperStart()}
  hmPaperKeepBlob(key,hmPaperStoreKey(key),blob);queueMapDraw();hmPaperPrepareStarter(key);return true
 }catch(e){hmPaperStats.bundleStatus='fallback';return false}finally{bmp?.close?.()}}

// Prepare the first close-up only after the opening scene and terrain have reached the screen.
// The worker drops its idle preparations as soon as the actual camera requests another view.
let hmPaperStarterPrep=0;
function hmPaperPrepareStarter(key){clearTimeout(hmPaperStarterPrep);let attempts=0;const again=()=>{if(hmPaperDead||S.tactical||mapZoom!==1||hmPaperLandKey()!==key||hmPaperStarterKey!==key)return;
 if(document.hidden||gesture||mapMoving(1000)||!hmPaperReady||hmPaperPainting()||!hmPaperScene?.whole||hmPaperScene?.id!==hmPaperRegion?.id||hmSheetsOpening()||hmPaperScene.starterExact&&typeof indexedDB!=='undefined'&&!hmPaperStats.sceneSaved){if(++attempts<30)hmPaperStarterPrep=setTimeout(again,500);return}
 hmPaperWorker?.postMessage({prepare:{kind:'view',zoom:3,q:hmPaperNearHome(3),modes:[mapDetailMode,atmosphereMode],screen:{w:mapwrap.clientWidth,h:mapwrap.clientHeight,dpr:window.devicePixelRatio||1},state:hmPaperState()}})};hmPaperStarterPrep=setTimeout(again,1800)}

// Initial settlements and flags, in exact native phone-size over sheets. The under sheet, live
// armies, highlights and captions remain native. A tiny file replaces the initial burst of
// whole source atlas downloads only when the house, state, art version and pixel transform agree.
function hmPaperStarterOverSignature(q){return JSON.stringify([hmPaperStarterSignature(hmPaperLandKey()),hmPaperSceneKey(),[q.w,q.h,q.dpr,q.left,q.top,q.cw,q.ch,q.sx,q.sy]])}
function hmPaperStarterOverCurrent(job){return !hmPaperDead&&!S.tactical&&hmPaperJob===job&&hmPaperRegion===job.q&&mapZoom===1&&hmPaperSceneKey()===job.key&&hmPaperStarterOverSignature(job.q)===job.starterOver?.signature}
function hmPaperCancelStarterOver(job){let t=job?.starterOver;if(!t)return;job.starterOver=null;clearTimeout(t.timeout);t.controller.abort();if(t.painted&&!t.used&&job.over?.width){let g=job.over.getContext('2d');g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,job.over.width,job.over.height);g.restore()}if(hmPaperStats.starterSceneStatus==='loading')hmPaperStats.starterSceneStatus='native fallback'}
// iPhone browsers (Safari, WKWebView and iOS-branded Chrome/Firefox) share WebKit's
// native canvas edge rasterization. Chromium uses its own separately baked sheets.
function hmPaperStarterOverRows(m){let ua=navigator.userAgent||'',apple=/iPhone|iPad|iPod/.test(ua)||navigator.vendor==='Apple Computer, Inc.'||/Safari\//.test(ua)&&!/Chrome|Chromium|Android|Edg\//.test(ua);
 return apple?typeof DecompressionStream==='function'?m?.webkitRows:null:m?.rows}
function hmPaperPremultipliedPixels(data){for(let i=0;i<data.length;i+=4){let a=data[i+3];for(let k=0;k<3;k++)data[i+k]=Math.round(data[i+k]*a/255)}return data}
function hmPaperStarterOverFetch(row){let controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),3000),promise=fetch(new URL('startup-scene-overviews/'+row.file,hmPaperPage),{signal:controller.signal,cache:'force-cache',priority:'high'}).then(r=>r.ok?r.blob():null).catch(()=>null).finally(()=>clearTimeout(timeout));return {file:row.file,controller,promise}}
// One small, high-priority map ruler/castle layer can be requested while the game is still
// parsing on a new iPhone. It is only ever installed after the normal exact-state check.
let hmPaperStarterOverEarly=(()=>{try{let m=globalThis.hmStartSceneOverviews,v=document.querySelector('meta[name="house-metal-version"]')?.content;if(!hmPaperOn()||!m||m.version!==v||globalThis.hmNoStartupScene||globalThis.hmNoStartupOverview||!crypto?.subtle||localStorage.getItem('hm-map-paper')||localStorage.getItem('metal-diamond-v2')||navigator.connection?.saveData||/2g/.test(navigator.connection?.effectiveType||'')||!(devicePixelRatio>=3&&matchMedia('(pointer:coarse)').matches))return null;
 let rows=hmPaperStarterOverRows(m),place=Object.keys(rows||{}).find(k=>Number(k.split(',')[1])===innerWidth),row=rows?.[place]?.[0];return row?hmPaperStarterOverFetch(row):null}catch(e){return null}})();
const hmPaperStarterOverTried=new Set();
function hmPaperMaybeStarterOver(job){let m=globalThis.hmStartSceneOverviews,v=document.querySelector('meta[name="house-metal-version"]')?.content,q=job.q,early=hmPaperStarterOverEarly;hmPaperStarterOverEarly=null;let skip=()=>early?.controller.abort();
 if(!m||m.version!==v||m.mark!==hmPaperStats.mark||globalThis.hmNoStartupScene||globalThis.hmNoStartupOverview||!hmPaperStarterEntry()||hmPaperScene?.whole&&hmPaperScene.key===job.key||hmPaperHold||job.parts||q.tight||mapZoom!==1||mapLifeOn()||navigator.connection?.saveData||/2g/.test(navigator.connection?.effectiveType||'')){skip();return}
 let row=hmPaperStarterOverRows(m)?.[hmPaperPlaceKey(q)]?.[S.playerHouse||0];if(!row||row.w!==q.cw||row.h!==q.ch){skip();return}if(early&&early.file!==row.file){skip();early=null}let attempt=job.key+'~'+hmPaperPlaceKey(q);if(hmPaperStarterOverTried.has(attempt)){skip();return}hmPaperStarterOverTried.add(attempt);if(hmPaperStarterOverTried.size>24)hmPaperStarterOverTried.delete(hmPaperStarterOverTried.values().next().value);
 let t=job.starterOver={signature:hmPaperStarterOverSignature(q),controller:early?.controller||new AbortController(),pending:true,until:0,painted:false,ready:false,used:false};t.timeout=setTimeout(()=>{if(t.pending)t.controller.abort()},2400);hmPaperStats.starterSceneStatus='loading';
 (async()=>{let bmp=null;try{if(await hmPaperDigest(new TextEncoder().encode(t.signature))!==row.key){hmPaperStats.starterSceneReason='signature mismatch';return}if(!hmPaperStarterOverCurrent(job)){hmPaperStats.starterSceneReason='state changed before fetch';return}
  hmPaperStats.starterSceneRequest=Math.round(performance.now());let blob=await (early?.promise||fetch(new URL('startup-scene-overviews/'+row.file,hmPaperPage),{signal:t.controller.signal,cache:'force-cache',priority:'high'}).then(r=>r.ok?r.blob():null));
  if(!blob||blob.size!==row.bytes||await hmPaperDigest(await blob.arrayBuffer())!==row.sha){hmPaperStats.starterSceneReason='file integrity';return}if(!hmPaperStarterOverCurrent(job)){hmPaperStats.starterSceneReason='state changed after fetch';return}
  let g=job.over.getContext('2d');
  if(row.format==='rgba-gzip'){
   // WebKit's native alpha edges use a different raster and its readback unpremultiplies
   // a handful of colors differently. Verify the compressed bytes, the raw RGBA and then
   // the exact alpha plus premultiplied RGB that the browser actually composites.
   if(typeof DecompressionStream!=='function')return;let raw=new Uint8Array(await new Response(blob.stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
   if(raw.length!==q.cw*q.ch*4||await hmPaperDigest(raw)!==row.pixelHash||!hmPaperStarterOverCurrent(job)||job.starterOver!==t){hmPaperStats.starterSceneReason='native RGBA differs or scene changed';return}
   g.putImageData(new ImageData(new Uint8ClampedArray(raw.buffer),q.cw,q.ch),0,0);t.painted=true;
   if(await hmPaperDigest(hmPaperPremultipliedPixels(g.getImageData(0,0,q.cw,q.ch).data))!==row.premultHash){hmPaperStats.starterSceneReason='native compositing pixels differ';return}
  }else{
   // Decode unpremultiplied RGBA; otherwise the transparent WebP's edges can round by a
   // premultiplied color unit. Verify the actual canvas pixels before showing it.
   bmp=await createImageBitmap(blob,{premultiplyAlpha:'none',colorSpaceConversion:'none'});if(!hmPaperStarterOverCurrent(job)||bmp.width!==q.cw||bmp.height!==q.ch||job.starterOver!==t){hmPaperStats.starterSceneReason='image or scene changed';return}
   g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='copy';g.drawImage(bmp,0,0);g.restore();t.painted=true;bmp.close();bmp=null;
   if(await hmPaperDigest(g.getImageData(0,0,q.cw,q.ch).data)!==row.pixelHash){hmPaperStats.starterSceneReason='decoded pixels differ';return}
  }
  if(!hmPaperStarterOverCurrent(job)||job.starterOver!==t)return;t.ready=true;hmPaperStats.starterSceneDecoded=Math.round(performance.now());
 }catch(e){hmPaperStats.starterSceneReason=e?.name||'unavailable'}finally{clearTimeout(t.timeout);t.pending=false;bmp?.close?.()}})()
}
// The saved-scene path already knows how to prepare source art off-screen. Do the same only
// after both exact opening pictures have settled, so the cold download isn't held behind it.
let hmPaperStarterOverWarmTimer=0;
function hmPaperWarmStarterOver(key){clearTimeout(hmPaperStarterOverWarmTimer);let tries=0,saving=0,again=()=>{if(!hmPaperOn()||S.tactical||mapZoom!==1||hmPaperScene?.key!==key)return;
 if(document.hidden||gesture||mapMoving(1000)||hmPaperPainting()||hmSheetsOpening()||!hmPaperWhole.get(hmPaperWholeSpec(1).geo)||hmPaperWhole.get(hmPaperWholeSpec(1).geo).key!==hmPaperLandKey()){if(++tries<48)hmPaperStarterOverWarmTimer=setTimeout(again,350);return}
 if(typeof indexedDB!=='undefined'&&hmPaperPlaceKey(hmPaperRegion)===hmPaperOpening&&!hmPaperStats.sceneSaved&&saving++<8){hmPaperStarterOverWarmTimer=setTimeout(again,350);return}
 hmPaperWarm()};hmPaperStarterOverWarmTimer=setTimeout(again,1800)}

// A picture of this very land is as good as new. One of an earlier version, or of the same season a little earlier, stands in until the new one is painted.
function hmPaperAlike(a,b){return a.split(';').slice(0,3).join()===b.split(';').slice(0,3).join()}
async function hmPaperRecall(){if(!hmPaperKept){hmPaperMaybeStarter(hmPaperLandKey(),hmPaperWholeSpec(mapZoom));return false}let got=null;try{hmPaperHold=true;hmSeaReady?.();got=await hmPaperKept;if(!got||hmPaperDead)return false;let key=hmPaperLandKey(),spec=hmPaperWholeSpec(1),geo=spec.geo,land=got.land,shown=false;
 if(land&&!hmPaperWhole.size){let [,,was,...rest]=land.id.split('~'),old=rest.join('~'),same=land.id===hmPaperStoreKey(key);if((same||was===geo&&hmPaperAlike(old,key))&&hmSeaSound(land.bmp)){hmPaperKeep(geo,same?key:old+'~old',land.bmp);land.bmp=null;shown=true;if(same){hmPaperStats.recalled=Math.round(performance.now());hmPaperStats.saved=key;if(hmPaperWant?.want===geo+'|'+key)hmPaperWant=null}else{hmPaperStats.standin=Math.round(performance.now());if(hmPaperWant)hmPaperWant.early=false}}}
 if(shown)hmPaperRecallScene(got.scene);if(shown&&!S.tactical)queueMapDraw();return shown}catch(e){return false}finally{hmPaperHold=false;got?.land?.bmp?.close?.();got?.scene?.under.close?.();got?.scene?.over.close?.();hmPaperMaybeStarter(hmPaperLandKey(),hmPaperWholeSpec(mapZoom));hmPaperSend()}}
function hmPaperRecallScene(kept){let q=hmPaperRegion,key=hmPaperSceneKey();if(!kept?.q||hmPaperScene||S.tactical||mapZoom!==1||kept.under.width!==kept.q.cw)return;let same=q&&kept.id===hmPaperStoreKey(key)+'~'+hmPaperPlaceKey(q);if(!same&&!(kept.q.zoom===1&&hmPaperAlike(kept.id.split('~').slice(3).join('~'),key)))return;
 let sheet=b=>{let cv=hmPaperSheet(null,b.width,b.height);cv.getContext('2d').drawImage(b,0,0);return cv};hmPaperScene={key:same?key:'kept',art:hmPaperArtCount(),id:same?q.id:-1,q:same?q:{...kept.q,id:-1},made:performance.now(),under:sheet(kept.under),over:sheet(kept.over),life:kept.life,whole:same};hmPaperStats.scene=same?'kept':'stand-in';
 if(same){hmPaperStats.sceneSaved=kept.id;let job=hmPaperJob;if(job&&job.id===q.id&&!job.parts){hmPaperCancelStarterOver(job);hmEmpty(job.under);hmEmpty(job.over);hmPaperJob=null}setTimeout(hmPaperWarm,500)}}
// A map that was kept opened no picture file and laid out no village. While it lies still that is made up for, a little at a time and on no sheet at all, so that the first pinch finds all of it ready.
function hmPaperWarm(steps=null,at=0){let q=hmPaperRegion;if(!hmPaperOn()||S.tactical||!q||q.zoom!==1||hmPaperJob||hmPaperNext)return;let again=ms=>setTimeout(hmPaperWarm,ms,steps,at);if(gesture||document.hidden||mapMoving(350)||marchAnimation||heroJourney||hmSheetsOpening()){again(250);return}steps=steps||hmPaperSteps(q);
 let keep={ctx,mapLife,rasterScale,frameBounds,closeViewActive},start=performance.now();try{rasterScale=q.sx*q.dpr;closeViewActive=true;frameBounds=q.bounds;mapLife=hmPaperNoLife;ctx=hmPaperNoSheet||(hmPaperNoSheet=hmPaperSheet(null,2,2).getContext('2d'));hmPaperFace(ctx,q);while(at<steps.length&&performance.now()-start<9)steps[at++].paint()}finally{({ctx,mapLife,rasterScale,frameBounds,closeViewActive}=keep)}
 if(at<steps.length)again(12);else{hmPaperCut(q);hmPaperStats.warm=Math.round(performance.now())}}
// A short note beside it says at once that there is a picture worth waiting for.
function hmPaperNote(id){let n=id.length;for(let i=0;i<id.length;i++)n=(n*31+id.charCodeAt(i))|0;return String(n)}

// The campaign's layers, for both ways of drawing. Under the highlights:
function drawCampaignUnder(){drawSeaCrossings(!!march);drawNavies();if(!startupOverview){drawConnectedRivers();drawRoads();drawGeographicBridges();drawGeographicFalls()}terrainLight();drawBorders()}
function campaignHighlight(i,heroTargets){let poly=geom.polys[i],reach=mapReach(i);if(heroTargets?.has(i))reach='move';if(!((i===sel&&showProvinceBorders())||reach))return;ctx.save();pathProvince(poly);ctx.fillStyle=reach==='attack'?'#ff303b26':reach==='move'?'#58ff9d26':reach==='blocked'?'#f2bd5420':'#fff3aa16';ctx.fill();ctx.strokeStyle=reach==='attack'?'#ff6666':reach==='move'?'#82ffb0':reach==='blocked'?'#e9bf76':'#fff2b0';let rz=Math.max(.16,Math.min(1,2.5/mapZoom));ctx.lineWidth=(reach?1.7:1)*rz;if(reach==='blocked')ctx.setLineDash([3*rz,3*rz]);ctx.stroke();ctx.restore()}
// Seen from far off, only the chosen territory shows its inner borders.
function campaignChosenTerritory(){let t=territoryOf(sel);ctx.save();clipToLand();ctx.lineCap='round';ctx.lineJoin='round';ctx.beginPath();for(let e of geom.edges){if(e.owners.length!==2)continue;let [a,b]=e.owners;if(territoryOf(a)!==t||territoryOf(b)!==t||S.p[a].owner!==S.p[b].owner)continue;e.points.forEach((p,k)=>k?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y))}ctx.strokeStyle='#40534970';ctx.lineWidth=.6*Math.max(.035,Math.min(1,2.4/mapZoom))*hmOverviewSize();ctx.stroke();ctx.restore()}
function campaignSeat(i){let p=S.p[i],ctr=geom.centers[i],capital=isCapital(i),perch=capital&&p.terrain==='mountain'&&!startupOverview&&!hmDistrictPlanData(i)?.settlementSite?mountainCastlePerch(i):null,at=perch?{x:perch.px,y:perch.py}:drySettlementSite(i);return {p,ctr,capital,perch,at,z:settlementMapScale(i)*hmOverviewSize(),site:{x:at.x,y:at.y-(perch?0:(mapZoom>=1.7?8:3)*mapIconScale())}}}
function campaignProvinceArt(i){drawLocalTrails(i);drawRegionalLandscape(i);drawProvinceScenery(i);let {p,ctr,capital,perch,at,z,site}=campaignSeat(i);if(!perch&&at!==ctr&&!hmDistrictPlanData(i)?.settlementSite){ctx.save();ctx.lineCap='round';ctx.beginPath();ctx.moveTo(ctr.x,ctr.y);ctx.lineTo(at.x,at.y);ctx.strokeStyle='#776951';ctx.lineWidth=.33;ctx.stroke();ctx.strokeStyle='#bcaa82';ctx.lineWidth=.18;ctx.stroke();ctx.restore()}if(perch)drawCastlePerch(i,perch,z);if(!(hmCragSeat(i)&&drawHmCrag(i,site,z))){ctx.save();ctx.translate(site.x,site.y);ctx.scale(z,z);reliefVillage(ctx,p,capital,militaryPort(i),mapZoom>=4,i);ctx.restore();}if(!hmCragSeat(i))drawTerritoryFlag(i,hmHouseFlagSite(i,site,z),z);drawLivingSettlement(i,site,z)}
function campaignCaption(i){let capital=isCapital(i);if(!(i===sel&&mapZoom>=1.7||mapZoom>=8||capital&&mapZoom>=2.5))return;let {p,site,z}=campaignSeat(i),co=typeof civicLabelOffset==='function'?civicLabelOffset(i):[0,0],px=MAPW/Math.max(1,c.clientWidth||MAPW),x=site.x+co[0],y=site.y+co[1]+Math.max(24*mapIconScale(),(capital?14:19)*z)+(capital?8*px:0);settlementCaption(p.name,x,y,(capital?12:10)*mapIconScale(),i===sel);if(i===sel&&mapZoom>=5&&forceWeight(p)>0&&visible(i)){let big=Math.max((capital?12:10)*mapIconScale(),11*px),small=Math.max(9*mapIconScale(),9*px);label('Garrison '+regimentCount(p),x,y+big*.62+small*.62,small,'#e5dfc7',99)}}
function drawCampaignOver(){drawOffshoreSkerries();if(mapZoom>=2.5)drawHarbors();for(let q of S.towers||[])drawRegionalTower(q)}
// Over everything, for every frame.
function drawCampaignLive(){let detailed=mapZoom>=1.7;if(mapZoom>=2.5)drawHarborShips();for(const z of S.sieges){if(!visible(z.target)&&S.armies.find(a=>a.id===z.armyId)?.owner!==0)continue;let ctr=geom.centers[z.target];let f=Math.min(1,1.7/mapZoom+.08);ctx.strokeStyle='#d96935';ctx.lineWidth=3*f;ctx.beginPath();ctx.ellipse(ctr.x,ctr.y,24*Math.sqrt(f),18*Math.sqrt(f),0,0,Math.PI*2);ctx.stroke();siegeCampArt(z);label('SIEGE',ctr.x,mapZoom<BEACON.artZoom?ctr.y+18*Math.sqrt(f)+9*f:ctr.y-18*Math.sqrt(f)-9*f,12*f,'#ffca80',75*f)}
 if(march)drawControlZones();landmarkHits=[];if(mapZoom>=5)drawStrategicSites();else siteHits=[];drawMarchLine();routeChevrons(marchAnimation?.points);drawHeroRoute();routeChevrons(heroJourney?.points);drawPlannedMarch();drawOutlawRoutes();drawMapHeroes();drawArmyMarkers();drawSpecialtyBadges();drawBeaconFires();drawWagons();if(!detailed)regionLabels();drawBountyMarkers();drawGeneralDrag();ctx.textBaseline='alphabetic';drawMiniMap();mapScaleBar();mapLifeEnd()}
function drawCampaignLayers(){let frameStart=typeof performance==='undefined'?0:performance.now();armyHits=[];frameBounds=viewBounds();mapLifeBegin();let targets=selectedMapHero?new Set(heroTravelTargets(selectedMapHero)):null;drawCampaignWeather();drawCampaignUnder();for(let i=0;i<S.p.length;i++)if(inView(i)){campaignHighlight(i,targets);campaignProvinceArt(i);campaignCaption(i)}drawCampaignOver();drawCampaignLive();frameBounds=null;trackMapFrame(frameStart)}
// Is this point in the open sea, and near the picture? Ships ask for every frame.
function hmOpenWater(x,y){let b=frameBounds;if(b&&(x<b.x0||x>b.x1||y<b.y0||y>b.y1))return false;for(let i=0;i<geom.polys.length;i++){let q=provinceBounds[i];if(x>=q.x0&&x<=q.x1&&y>=q.y0&&y<=q.y1&&pointInPoly(x,y,geom.polys[i]))return false}return true}
// The small map's provinces, painted again only when one changes hands.
let hmMiniPic=null;
function hmMiniLand(g,m){let key=m.width+':'+m.height+':'+S.p.map(p=>colors[p.owner]).join();if(hmMiniPic?.key!==key){let cv=document.createElement('canvas');cv.width=m.width;cv.height=m.height;let a=cv.getContext('2d');a.scale(m.width/MAPW,m.height/MAPH);for(let i=0;i<geom.polys.length;i++){let poly=geom.polys[i];a.beginPath();a.moveTo(poly[0].x,poly[0].y);for(let k=1;k<poly.length;k++)a.lineTo(poly[k].x,poly[k].y);a.closePath();a.fillStyle=colors[S.p[i].owner];a.fill();a.strokeStyle='#263738';a.lineWidth=4;a.stroke()}hmMiniPic={key,cv}}g.drawImage(hmMiniPic.cv,0,0)}

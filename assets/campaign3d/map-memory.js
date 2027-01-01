// House Metal: how much memory the pictures may take. An iPhone closes a page that holds too much, without a word
// (v0.137.0, Dec 28: "A problem repeatedly occurred" while zooming in and out). Read by the page and by the map's painter.
// Bytes of painted pictures each keeper may hold. What is not on the screen goes first.
const HM_MEMORY={stills:26e6,towns:26e6,models:18e6,relief:24e6,rocks:24e6,trees:12e6,treesAtWork:26e6,sheets:24e6,sheetRest:6000,figures:18e6,figureRest:8000,lordRest:9000};
// A canvas nobody shows any more is emptied at once. Safari counts it until it is swept up, and it sweeps late.
function hmEmpty(cv){if(cv&&typeof cv.getContext==='function')try{cv.width=cv.height=0}catch(e){}return null}
// A decoded picture file is given back the same way.
function hmLetGo(im){if(!im)return;if(im.bitmap?.close){im.bitmap.close();im.bitmap=null}try{im.onload=im.onerror=null;if('src' in im&&!im.bitmap&&im.removeAttribute)im.removeAttribute('src')}catch(e){}}
function hmBytes(q){return q?(q.naturalWidth||q.width||0)*(q.naturalHeight||q.height||0)*4:0}

// The sheets that small pictures are cut from are big when opened (a farm sheet 22 MB). They stay open only while pictures are
// being cut; the cut pictures are kept, and a closed sheet is opened again when a new one is asked for.
function hmSheetRest(all=false,done=false){let now=performance.now(),open=[...stillSheets.entries()].filter(([,s])=>s.ready&&!s.asleep&&!s.opening).sort((a,b)=>(a[1].used||0)-(b[1].used||0)),held=open.reduce((n,[,s])=>n+hmSheetBytes(s),0);
 for(let [id,s] of open){let idle=now-(s.used||0);if(!all&&!(idle>HM_MEMORY.sheetRest||held>HM_MEMORY.sheets&&(done||idle>(hmPaperCutting()?2500:900))))continue;held-=hmSheetBytes(s);hmSheetSleep(id,s)}}
// While a scene is being painted, the sheets it is cut from stay open: it would only have to open them again.
function hmPaperCutting(){return typeof hmPaperJob!=='undefined'&&!!hmPaperJob&&performance.now()-hmPaperJob.begun<6000}
// Is a sheet that was closed on its way back?
function hmSheetsWaking(){for(let s of stillSheets.values())if(s.opening&&s.waking)return true;for(let k in HM_CRAG.pics)if(HM_CRAG.pics[k].ready===false)return true;return false}
// Is any picture still being opened, for the first time or again?
function hmSheetsOpening(){for(let s of stillSheets.values())if(s.opening)return true;for(let k in HM_CRAG.pics)if(HM_CRAG.pics[k].ready===false)return true;return false}
function hmSheetBytes(s){return hmBytes(s.im)+(s.maskReady?hmBytes(s.mask):0)}
function hmSheetSleep(id,s){if(castleStillSources.get(id)===s){castleStillSources.delete(id);castleStillSourceBytes-=s.j.w*s.j.h*8}hmLetGo(s.im);hmLetGo(s.mask);s.im=s.mask=null;s.maskReady=false;s.asleep=true;if(isCampaignCastleSheet(id)&&id!=='castle-campaign-site-overview')stillSheets.delete(id)}
// The figures that stand on the map and in battle, each with its house's colors.
function hmFigureRest(){let now=performance.now(),battle=!!S?.tactical;if(battle)return;for(let [k,o] of rt3dNear)hmFigureDrop(rt3dNear,k,o);let kept=[...rt3dSheets.entries()].filter(([,s])=>s.ready).sort((a,b)=>(a[1].used||0)-(b[1].used||0)),held=kept.reduce((n,[,s])=>n+hmBytes(s.im)+hmBytes(s.hd),0);
 for(let [k,s] of kept){if(held<=HM_MEMORY.figures)break;if(now-(s.used||0)<HM_MEMORY.figureRest)continue;held-=hmBytes(s.im)+hmBytes(s.hd);hmFigureDrop(rt3dSheets,k,s)}}
function hmFigureDrop(store,k,s){if(!s.ready&&!s.failed)return;store.delete(k);hmEmpty(s.im);hmEmpty(s.hd);s.im=s.hd=null;s.ready=false}
// The lords who stand on the map in full: nobody has seen them for a while, or a battle needs the room.
function hmLordsRest(all){if(typeof detailedLordRenderer!=='undefined')detailedLordRenderer?.rest?.(all?0:HM_MEMORY.lordRest,all)}
// The stamps of towns, harbors and castles are painted again after a battle.
function hmStampsRest(){for(let m of [campaignModels,castleModels,treeModels]){for(let v of m.values())hmEmpty(v);m.clear();m.bytes=0}}
// The page looks round every few seconds; the painter does so after each picture.
if(typeof document!=='undefined'&&typeof importScripts==='undefined')setInterval(()=>{if(typeof S==='undefined'||!S)return;hmLordsRest(!!S.tactical);if(S.tactical)return;hmSheetRest();hmFigureRest()},2500);

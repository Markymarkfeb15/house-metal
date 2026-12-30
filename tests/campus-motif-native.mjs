// Native local architectural art as used by the actual campaign painter.
export async function verifyCampusMotifs(options={}){
 const original=JSON.stringify(S),old=mapZoom,results=[],errors=[],fallbacks=[],ids=options.ids||Object.keys(hmExpandedDistrictPlans.plans).map(Number),basePic=stillPic,baseDraw=draw;hmHallSheet=()=>null; // the older buildings, which every house keeps until its own are drawn (house-halls.js)

 const hash=pic=>{let d=pic.cv.getContext('2d',{willReadFrequently:true}).getImageData(0,0,pic.w,pic.h).data,h=2166136261,a=0;for(let j=0;j<d.length;j++){h=Math.imul(h^d[j],16777619);if(j%4===3&&d[j]>80)a++}return {h:h>>>0,alpha:a}};
 const wait=async names=>{for(let n=0;n<320&&!names.every(x=>stillSheet(x));n++)await hm.wait(25);return names.every(x=>stillSheet(x))};
 const roleAtlas=(m,q)=>q.special?m.special:m.full;
 // Native raster source verification must not trigger 54 unrelated full map repaints as images asynchronously load. The actual campaign painter, role taps and visibility are checked independently.
 try{setZoom(6);draw=()=>{};for(let i of ids){let p=S.p[i],row=hmDistrictPlanData(i),c=row?.campus,m=civicCampusMotif(c),own=p.owner,l=p.b.slice(),info={i,name:p.name};if(!m||m.house!==c.siteArt.house){errors.push({...info,m:'missing original geographic motif'});continue}
  try{p.b[0]=6;p.b.fill(6,3,7);let local=[m.full,...(Object.values(row.roles).some(q=>q.special)?[m.special]:[])].filter(Boolean);if(!await wait(local)){errors.push({...info,m:'local native atlas unavailable'});continue}
   let first=[],second=[],owners=[own,own===0?10:0];for(let [n,h] of owners.entries()){p.owner=h;let art=campaignCastleArt(p,i),arr=n?second:first;
    for(let role of CIVIC_ROLES){let q=row.roles[role],expect=roleAtlas(m,q),levels=[];for(let L=1;L<=6;L++){let e=civicCampusHall(p,i,art,role,L,q,c);if(!e?.pic||e.motif!==expect||Math.abs(e.u/CIVIC_SCALE[role]-1.275)>1e-10){errors.push({...info,role,L,h,m:'wrong native motif or physical scale',expected:expect,actual:e?.motif});continue}levels.push({L,b:e.b,height:e.height,frame:[e.pic.w,e.pic.h,e.pic.ox,e.pic.oy],...(L===6?hash(e.pic):{})})}arr.push({role,atlas:expect,levels})}
   }
   let same=first.length===4&&first.every((a,n)=>a.levels.length===6&&second[n]?.levels.length===6&&a.atlas===second[n].atlas&&a.levels.every((x,k)=>JSON.stringify([x.b,x.height,x.frame])===JSON.stringify([second[n].levels[k].b,second[n].levels[k].height,second[n].levels[k].frame]))),tints=first.filter((a,n)=>a.levels[5]?.h!==second[n]?.levels[5]?.h&&a.levels[5]?.alpha>0&&second[n]?.levels[5]?.alpha>0).length;
   if(!same||!tints)errors.push({...info,m:'owner changed architecture or no actual owner tint',same,tints});results.push({...info,house:m.house,recipe:c.siteArt.recipe,family:c.siteMotif?.family||null,roles:first.map(x=>[x.role,x.atlas,x.levels.length]),tints,same});
   // A failed or delayed local source still paints the native original-house
   // building, with the same role anchor and the current occupying banner tint.
   p.owner=own;let art=campaignCastleArt(p,i),role=CIVIC_ROLES.find(r=>row.roles[r].special)||CIVIC_ROLES[0],q=row.roles[role],localId=roleAtlas(m,q),fallbackId='castle-campaign-civic-'+(q.special?'special-':'halls-')+m.house;
   if(await wait([fallbackId])){try{stillPic=(id,...args)=>id===localId?null:basePic(id,...args);let e=civicCampusHall(p,i,art,role,6,q,c);if(!e?.pic||e.motif||Math.abs(e.u/CIVIC_SCALE[role]-1.275)>1e-10)errors.push({...info,role,m:'native original-house fallback missing'});else fallbacks.push({...info,role})}finally{stillPic=basePic}}else errors.push({...info,role,m:'native fallback source unavailable'});
  }finally{p.owner=own;p.b.splice(0,p.b.length,...l)}
  if(results.length%6===0)console.log('MOTIF NATIVE PROGRESS ' + results.length + '/' + ids.length)
 }}finally{stillPic=basePic;draw=baseDraw;setZoom(old)}
 return {results,errors,fallbacks,unchanged:JSON.stringify(S)===original,decoded:castleStillSourceBytes};
}

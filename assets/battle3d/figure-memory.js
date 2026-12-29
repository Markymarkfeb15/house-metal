// House Metal: how much memory the fighters' pictures may take (28 Dec 2026). Drawing only.
// A sheet is 4 to 8 MB once it is unpacked and coloured, a close-up one up to 26 MB, and a phone closes a page that holds too many.
// So both stores have a limit in bytes. Whatever nobody has looked at for a few seconds goes first, and its canvas is emptied at once
// instead of waiting for the garbage collector. This file keeps the limit while a battle lasts; between battles the figures' stores belong to
// map-memory.js (hmFigureRest), and only the small copies cut for the battle are given back here.
{const M={near:80e6,base:120e6,idle:4000,every:4000,guess:16e6};let battle=false,need=new Set();
 const one=c=>c?(c.width||0)*(c.height||0)*4:0,size=s=>s.failed?0:s.ready?one(s.im)+one(s.hd):M.guess,total=store=>{let n=0;for(const s of store.values())n+=size(s);return n};
 const drop=(store,id,s)=>{store.delete(id);if(!s.ready)return;s.ready=false;hmEmpty(s.im);hmEmpty(s.hd);s.im=s.hd=null};
 const trim=(store,cap)=>{let n=total(store);if(n<=cap)return n;const now=performance.now();
  for(const [id,s] of [...store].sort((a,b)=>(a[1].used||0)-(b[1].used||0))){if(n<=cap)break;if(!s.ready&&!s.failed||now-(s.used||0)<M.idle||store===rt3dSheets&&need.has(id))continue;n-=size(s);drop(store,id,s)}return n};
 globalThis.hmFigures={rules:M,total,
  // Is there room for one more close-up? If not, the figure keeps its ordinary picture.
  room(){return trim(rt3dNear,M.near-M.guess)<=M.near-M.guess},
  // The sheets a battle has asked for stay as long as it lasts.
  needs(ids){need=ids},
  trim(){if(typeof S!=='object'||!S?.tactical)return;trim(rt3dNear,M.near);trim(rt3dSheets,M.base)},
  sweep(){const on=typeof S==='object'&&!!S?.tactical;if(battle&&!on){need=new Set();globalThis.hmFlatSprites?.clear();for(const q of rtTreeSprites.values())hmEmpty(q.cv);rtTreeSprites.clear()}battle=on;this.trim()}};
 setInterval(()=>{try{hmFigures.sweep()}catch{}},M.every)}

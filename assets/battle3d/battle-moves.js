// House Metal: a second swing, a second fall and a block for every fighter (goal 7 of BATTLE_LOOKS.md, 28 Dec 2026). Drawing only.
// The pictures lie on small sheets of their own (assets/battle3d/second), baked from ChatGPT's moves of ticket L4. They are fetched only while a
// battle lasts, the commonest fighters first, and only as far as the memory for fighters allows; until one is in, he swings and falls as before.
// A worker unpacks and colours them (battle-moves-worker.js). Where a browser has no such worker, everyone keeps the first moves.
{const R={cap:40e6,guess:5e6,atOnce:2,every:1200,other:.45},store=new Map(),swings=new WeakMap(),dir='./assets/battle3d/second/';
 const bytes=s=>s.failed?0:s.ready?hmBytes(s.im)+hmBytes(s.hd):R.guess,held=()=>{let n=0;for(const s of store.values())n+=bytes(s);return n};
 // The ordinary sheets and these share one limit, so a battle never holds more than it did.
 const room=()=>Math.min(R.cap,(globalThis.hmFigures?.rules.base??0)-(globalThis.hmFigures?.total(rt3dSheets)??0));
 const has=id=>!!globalThis.hmBattle3d?.second?.sheets.includes(id.split('@')[0]);
 const free=im=>{if(im?.close)im.close();else hmEmpty(im)},empty=()=>{for(const s of store.values()){s.ready=false;free(s.im);free(s.hd);s.im=s.hd=null}store.clear();hand?.terminate();hand=null};
 let hand=null;const fetchOne=id=>{if(!hand){try{hand=new Worker('./assets/battle3d/battle-moves-worker.js?v='+globalThis.hmBattle3d.second.v+'b')}catch{R.off=true;return}
   hand.onerror=()=>{R.off=true;empty()};hand.onmessage=e=>{const {id,j,im,hd}=e.data,s=store.get(id);if(!s){free(im);free(hd);return}if(!j){s.failed=true;return}Object.assign(s,{im,hd:hd||null,j,ready:true,used:performance.now()})}}
  const [file,color]=id.split('@');store.set(id,{id,ready:false,failed:false});hand.postMessage({id,url:new URL(dir+file,location.href).href,v:globalThis.hmBattle3d.second.v,color,shine:RT3D.tint})};
 const share=(u,n)=>(statHash(String(u.id)+'/'+n)%1000+1000)%1000/1000;
 globalThis.hmMoves={rules:R,store,held,
  // Which of the two he does. A blow keeps its number from the wind-up to the end, so he never changes his mind halfway.
  pick(w,u,clock,move,n){const tick=clock??w.tick;if(move==='attack'){if(n===1&&u.parryAt!=null&&tick-u.parryAt>=0&&tick-u.parryAt<3)return ['block',0];
    let q=swings.get(u);if(!q)swings.set(u,q={at:u.lastAct,n:0});if(q.at!==u.lastAct){q.at=u.lastAct;q.n++}const since=u.lastAct!=null?tick-u.lastAct:Infinity,blow=q.n+(since>=0&&since<RT_ANIM.follow+1?0:1);return share(u,blow)<R.other?['attack2',n]:null}
   return move==='fall'&&n>0&&!u.yielded&&share(u,'fall')<.5?['fall2',n-1]:null},
  // The sheet, the move and the picture to draw instead, or null to go on as before. A close-up keeps its own, sharper pictures.
  at(t,u,sheet,clock,move,n){if(sheet.near||move!=='attack'&&move!=='fall')return null;const s=store.get(sheet.id);if(!s?.ready)return null;const p=this.pick(t.rt,u,clock,move,n);if(!p||!s.j.moves[p[0]])return null;let worn=null;
   if(u.vet&&!u.yielded){const id=s.worn===undefined?s.worn=rt3dWornId(s.id):s.worn;if(id){worn=store.get(id);if(!worn?.ready)return null}}return {sheet:s,move:p[0],n:p[1],worn}},
  load(){const t=typeof S==='object'&&S?.tactical,w=t?.rt;if(!w){if(store.size)empty();return}if(R.off||typeof OffscreenCanvas==='undefined'||!globalThis.hmBattle3d?.second||globalThis.navigator?.connection?.saveData)return;
   if(!w.units.every(u=>u.kind==='engine'||rt3dFor(t,u)))return;const want=new Map(),add=id=>{if(id&&has(id))want.set(id,(want.get(id)||0)+1)};for(const u of w.units){if(u.kind==='engine'||u.state==='dead'||u.left)continue;const id=rt3dFor(t,u)?.id;add(id);if(id&&u.vet)add(rt3dWornId(id))}
   let busy=0;for(const s of store.values())if(!s.ready&&!s.failed)busy++;for(const [id] of [...want].sort((a,b)=>b[1]-a[1])){if(store.has(id))continue;if(busy>=R.atOnce||held()+R.guess>room())break;busy++;fetchOne(id)}},
  empty};
 if(typeof document!=='undefined')setInterval(()=>{try{hmMoves.load()}catch{}},R.every)}

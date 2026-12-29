// House Metal: sun and moonlight (battle looks 4, Mark, 28 Dec 2026). Drawing only: no rule, save or result depends on this file.
// Everything that stands throws its own shadow, down and to the right, away from the light the ground and the figures are painted in.
// Trees, houses and towers put theirs into the kept picture of the ground, so they cost nothing while the view stands or slides.
// A fighter's shadow is his own figure laid flat, painted once for each pose and kept.
{const R={day:{len:.6,drop:.36,ink:'#141a22',a:.42},dusk:{len:1.15,drop:.3,ink:'#1c1426',a:.44},night:{len:.5,drop:.36,ink:'#04081c',a:.36},res:11,still:96,sheet:1024,small:.5,window:5.5,fresh:3};
 // Under rain, mist and snowfall the light comes from everywhere: there the soft round shadows stay.
 const sky=w=>w&&!w.weather?R[w.light||'day']||null:null;
 let poses=new Map();const stills=new WeakMap();
 // Every fighter's shadow lies on one of two sheets, a shelf at a time. When one is full the other is wiped and takes over, and whoever has no
 // new shadow yet keeps the old one. Two canvases of 2 MB, however long the battle.
 let old=null,turns=0,book={cv:null,x:0,y:0,h:0},spare={cv:null,x:0,y:0,h:0};
 const shelf=q=>{const W=q.w+1,H=q.h+1,N=R.sheet,T=N/2;if(book.x+W>N){book.x=0;book.y+=book.h;book.h=0}if(book.cv&&book.y+H>T){[book,spare]=[spare,book];old=poses;poses=new Map();turns++;book.x=book.y=book.h=0;book.cv?.getContext('2d').clearRect(0,0,N,T)}
  if(!book.cv){book.cv=document.createElement('canvas');book.cv.width=N;book.cv.height=T}const c=book.cv.getContext('2d'),o={cv:book.cv,sx:book.x,sy:book.y,w:q.w,h:q.h,x:q.x,y:q.y};c.clearRect(o.sx,o.sy,o.w,o.h);c.drawImage(q.cv,0,0,o.w,o.h,o.sx,o.sy,o.w,o.h);book.x+=W;book.h=Math.max(book.h,H);return o};
 let bench=null,made=0;const last=new WeakMap();
 // A shadow picture: paint(c) draws the thing with its foot at the origin; l, r, up and down say how far it reaches from there.
 const lay=(L,l,r,up,down,paint,own=true)=>{const x0=Math.ceil(l+down*L.len)+2,y0=Math.ceil(down*L.drop)+2,W=Math.ceil(x0+r+up*L.len)+2,H=Math.ceil(y0+up*L.drop)+2,cv=own?document.createElement('canvas'):bench||(bench=document.createElement('canvas'));
  // The bench only ever grows: a canvas made anew for each pose is most of what a pose costs.
  if(own||cv.width<W)cv.width=W;if(own||cv.height<H)cv.height=H;const c=cv.getContext('2d');if(!c)return null;c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';c.clearRect(0,0,W,H);c.setTransform(1,0,-L.len,-L.drop,x0,y0);paint(c);c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-in';c.fillStyle=L.ink;c.fillRect(0,0,W,H);return {cv,x:x0,y:y0,w:W,h:H}};
 const figure=(L,t,u,pos,clock)=>{let sheet=rt3dFor(t,u);if(!sheet)return null;let [move,k]=rt3dPose(t.rt,u,clock,0);const alt=globalThis.hmMoves?.at(t,u,sheet,clock,move,k);if(alt)({sheet,move,n:k}=alt);// A shadow has no colours and shows no more than every other step, so both sides share theirs. Only a few new ones are painted for each picture:
  // whoever's isn't there yet keeps the one he had a moment ago.
  if(move==='walk')k&=6;else if(move==='idle')k=0;const {d,flip}=rt3dFacing(pos.face??u.face),at=rt3dAt(sheet,move,k,d),who=sheet.id.split('@')[0]+(alt?'+':''),key=at*2+(flip?1:0)+(L===R.day?0:L===R.dusk?.25:.5);let q=poses.get(who)?.get(key);const had=last.get(u);
  if(!q&&made>=R.fresh&&had&&(had.of===poses||had.of===old))return had.q;
  if(!q){const f=sheet.j.frames[at],z=R.res*RT3D.scale*(sheet.id.startsWith('lord')?1:RT3D.troop)/sheet.j.ppm,a=f[4]*z,b=(f[2]-f[4])*z;q=lay(L,(flip?b:a)+2,(flip?a:b)+2,f[5]*z+3,Math.max(0,f[3]-f[5])*z,c=>{if(flip)c.scale(-1,1);rt3dPut(c,sheet,at,z,rt3dFigureLook(sheet,u),null)},false);if(!q)return null;q=shelf(q);made++;let m=poses.get(who);if(!m)poses.set(who,m=new Map());m.set(key,q)}if(had){had.of=poses;had.q=q}else last.set(u,{of:poses,q});return q};
 // The shadow of a still picture, at one size for all: h is how tall it is in there.
 const still=(L,pic,flip=false)=>{let m=stills.get(pic);if(!m)stills.set(pic,m=new Map());const key=L.len+(flip?'f':'');let q=m.get(key);if(!q){const z=R.still/Math.max(1,pic.oy),a=pic.ox*z,b=(pic.w-pic.ox)*z;q=lay(L,flip?b:a,flip?a:b,R.still,0,c=>{if(flip)c.scale(-1,1);c.beginPath();c.rect(-999,-999,1998,999+Math.min(6,(pic.h-pic.oy)*z));c.clip();stillDraw(c,pic,0,0,z)});if(!q)return null;m.set(key,q)}return q};
 const put=(g,q,x,y,k,ky=k)=>q.sx!=null?g.drawImage(q.cv,q.sx,q.sy,q.w,q.h,x-q.x*k,y-q.y*ky,q.w*k,q.h*ky):g.drawImage(q.cv,x-q.x*k,y-q.y*ky,q.cv.width*k,q.cv.height*ky);
 // Which picture stands there and how tall, in metres.
 const stands=(w,o)=>{if(o.kind==='tree'||o.kind==='bush'||o.kind==='rock'){const a=rtTreeStill(o);return a&&{pic:a.pic,tall:a.k*a.pic.oy}}
  if(o.kind==='thing'){const pic=hmLand.pic(o);return pic&&!/^bank/.test(o.n)?{pic,tall:o.wide/pic.w*pic.oy}:null}
  if(o.kind==='tower'){const pic=stillPic('field-siege','tower');return pic&&{pic,tall:8.6*.9,wide:o.r*2.35/pic.w}}
  if(o.kind==='prop'){if(o.p==='keep'){const pic=stillPic('keep-'+o.house,'1',o.tint);return pic&&{pic,tall:o.r*3.1/pic.w*pic.oy}}const s=globalThis.hmLand?.still(o)||RT_PROP_STILL[o.p],pic=s&&stillPic(s[2]||'field-places',s[0],['#a08a62','#8f6a4a','#7c7f5c','#9a7f6c'][(o.v||0)%4],s[3]);return pic&&o.p!=='fire'?{pic,tall:o.r*s[1]/pic.w*pic.oy}:null}return null};
 let sheet=null;
 globalThis.hmLight={rules:R,sky,
  key:w=>w?(w.light||'')+(w.weather||''):'',
  // Under the fighters. False when the sky gives no clear shadows or a figure's pictures aren't in yet: then the round ones are drawn.
  cast(g,t,cam,items,clock){const w=t.rt,L=sky(w);if(!L||typeof document==='undefined')return false;const s=cam.s,W=cam.cx*2,H=cam.cy*2,rest=[],laid=[],before=turns;made=0;g.save();g.globalAlpha=L.a;g.imageSmoothingEnabled=true;
   for(const it of items){const u=it.u;if(!u||u.climb||u.state==='dead'||u.left&&!u.yielded)continue;const p=rtToScreen(it.pos.x,it.pos.y,cam);if(p.x<-9*s||p.x>W+4*s||p.y<-4*s||p.y>H+4*s)continue;
    if(u.kind==='engine'){const tower=u.engine==='siegetower',e=tower?null:rtEnginePic(t,u,it.pos,clock),pic=tower?stillPic('engine-siegetower','idle-0-2',colors[rtUnitOwner(t,u)]||'#8a8272'):e?.pic,q=pic&&still(L,pic,!!e?.flip);if(q){const k=s*(tower?RT_TOWER.wide:1.5)/pic.ppm*pic.oy/R.still;put(g,q,p.x,p.y,k);continue}rest.push(it);continue}
    const q=figure(L,t,u,it.pos,clock);if(q)laid.push([q,p,it]);else rest.push(it)}
   // New ones first, then all of them: a sheet that is drawn on between two readings is copied whole each time.
   // If a sheet was wiped on the way, everyone is asked once more, so nobody's shadow points at a place that is no longer his.
   if(turns!==before){made=0;for(const l of laid)l[0]=figure(L,t,l[2].u,l[2].pos,clock)||l[0]}for(const [q,p] of laid)put(g,q,p.x,p.y,s/R.res);
   g.restore();if(rest.length)rtDrawShadowBatch(g,rest,cam,w.light);return true},
  // Into the kept picture of the ground: q is where the painted field's corner lies, s the size of a metre. One sheet for all, so shadows that cross don't darken twice.
  still(x,w,q,s,cw,ch){const L=sky(w);if(!L||typeof document==='undefined')return;const MG=RT_GROUND.margin,z=R.small,W=Math.ceil(cw*z),H=Math.ceil(ch*z);if(!sheet)sheet=document.createElement('canvas');if(sheet.width!==W)sheet.width=W;if(sheet.height!==H)sheet.height=H;const c=sheet.getContext('2d');if(!c)return;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);c.setTransform(z,0,0,z,0,0);const cam={s,cx:q.x+MG*s,cy:q.y+MG*RT_DRAW.depth*s,x:0,y:0};
   for(const list of [w.decor||[],w.obstacles||[],globalThis.hmLand?.plan(w).items||[]])for(const o of list){const p=rtToScreen(o.x,o.y,cam);if(p.x<-12*s||p.x>cw+5*s||p.y<-6*s||p.y>ch+4*s)continue;const a=stands(w,o),k=a&&still(L,a.pic);if(!k)continue;const f=a.tall*s/R.still;put(c,k,p.x,p.y,a.wide?a.wide*s*a.pic.oy/R.still:f,f)}
   x.save();x.globalAlpha=L.a;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='low';x.drawImage(sheet,0,0,W/z,H/z);x.restore()},
  // At night a light burns in every third house.
  windows(w){return w.lamps||(lamps.get(w)||(lamps.set(w,[...(w.decor||[]),...(globalThis.hmLand?.plan(w).items||[])].filter((o,i)=>o.kind==='prop'&&o.p==='hut'&&Math.abs(Math.round(o.x*7+o.y*13))%3===0)),lamps.get(w)))}};
 const lamps=new WeakMap()}

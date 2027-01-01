// House Metal: every lord's own powers, in real-time battles (v0.130.0).
// The powers were written for the grid, with tiles, rounds and counterattacks. When battles went real time, whatever happened
// after a hit (Hannah's lightning, Nyra's healing, Garrick's last stand and many more) was never called again, and whatever asked for
// "the next tile" was never true. Here each power has one real-time rule, in metres and seconds, the same for your lords and theirs.
// A blow is worked out in four steps, called from index.html: facts (what the shared weapon and quest rules read), mods (damage given
// and taken), land (dodges, heavy blows, Garrick's last stand) and after (everything a hit sets off). All state sits in u.pw on the
// battle's own units, so a saved battle carries it, and chance uses the battle's own dice, so a battle replays the same.
(()=>{'use strict';const SEC=10;// ticks in a second (RT_TICK is a tenth)
 const R={near:6,close:12,splash:4,most:3,turn:8,still:2,charge:8,walked:2,counter:4,counterHit:.5,rear:4,push:1.5,pushEvery:3,daze:1.2,stagger:4,fury:10,pin:4,pinEvery:15,wound:8,last:3,follow:.5,heavy:1.5,rage:.01,sayEvery:5,say:1700};
 let now={w:null,t:null},busy=0,counter=false,act='',blame=null;const seats=new WeakMap();
 const gap=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y),bonus=(h,k,v)=>masteryBonus(h,k,v),done=(h,k,n)=>questDone(h,k,n);
 const pw=u=>u.pw||(u.pw={}),on=(u,k,w)=>(u.pw?.[k]||0)>w.tick;
 // Who in this battle is a lord with powers: [{u, g, h, name}], u the real-time unit, g the battle's own record of him, h the lord.
 function seat(w,t){let s=seats.get(w);if(s&&s.n===w.units.length&&s.t===t&&s.S===S)return s.list;const list=[];for(const u of w.units){if(u.kind!=='hero'&&u.side!==1)continue;const g=t.units.find(v=>v.id===u.id),h=g&&lordBattleRecord(t,g);if(h)list.push({u,g,h,name:h.name})}seats.set(w,{n:w.units.length,t,S,list});return list}
 const lord=(w,t,u)=>u?seat(w,t).find(l=>l.u===u)||null:null;
 const actor=(w,t,side,name)=>seat(w,t).find(l=>l.u.side===side&&l.name===name&&rtFieldOn(l.u)&&l.u.state!=='flee')||null;
 // The named lord, if he stands within r metres of u.
 const beside=(w,t,side,name,u,r,self=false)=>{const l=actor(w,t,side,name);return l&&(self||l.u!==u)&&gap(l.u,u)<=r?l:null};
 const troops=(w,side,at,r,ok=()=>true)=>w.units.filter(v=>v.side===side&&v!==at&&v.kind!=='engine'&&rtFieldOn(v)&&v.state!=='flee'&&gap(v,at)<=r&&ok(v));
 const foot=u=>u.kind==='soldier'&&lordInfantry(u);
 const still=(w,u,secs=R.still)=>w.tick-(u.pw?.moved??-1e6)>=secs*SEC;
 const advancing=u=>(u.ran||0)>=R.walked||(u.spd||0)>.4;
 const hands=(a,b)=>gap(a,b)<=a.r+b.r+rtReach(a)+1.5;
 const first=(t,g)=>primaryOrLegacy(t,g);
 // "Next to" for the shared quest rules: within six metres is one tile, and so on.
 const tiles=(a,b)=>Math.max(1,Math.ceil(Math.hypot(a.x-b.x,a.y-b.y)*RT_TUNING.support/R.near-1e-9));

 // ---------- What the shared rules read ----------
 function facts(t,a,b,ga,gb){const w=t.rtHit?.w||now.w,r=t.round;if(!w)return;const A=lord(w,t,a),B=lord(w,t,b);
  if(A){const p=pw(a);ga.weaponFuryUntil=on(a,'fury',w)?r:0;ga.chargeSteps=A.name==='Garrick'&&!still(w,a,1)?1:0;ga.veinMoveRound=A.name==='Dale Pearce'?((a.ran||0)>=R.charge?r:0):!still(w,a)?r:p.moved==null?undefined:0;ga.ashRage=Math.min(p.rage>=25?6:5,Math.floor((p.rage||0)/5));ga.veinGrudges=p.grudges||[]}
  if(B){gb.chargeSteps=B.name==='Garrick'&&!still(w,b,1)?1:0}
  if(b.pw||gb.weaponStaggerUntil){gb.weaponStaggerUntil=on(b,'stagger',w)?r:0;gb.ashPinRound=on(b,'pin',w)?r:0;gb.shadeTagRound=on(b,'tag',w)?r:0}
  if(A)gb.lordAdvancedUntil=advancing(b)?r:0}

 // ---------- Damage given and taken ----------
 function mods(t,ga,gb,army,ctx){const {w,a,b}=t.rtHit,A=lord(w,t,a),B=lord(w,t,b),hu=A?.h||null,hv=B?.h||null,name=A?.name,vname=B?.name,c=counter?{...ctx,counter:true}:ctx,direct=!counter;
  let attack=1,defense=1;const labels=[],up=(n,x)=>{if(x>0){attack*=1+x;labels.push(n)}},ward=(n,x)=>{if(x>0){defense*=1-x;labels.push(n)}};
  const melee=hands(a,b),arc=melee?rtFlankKind(a,b):'ranged',lordly=!!(hv||gb.hero||gb.brigandLeader||b.lord),armyLead=lordLeader(t,a.side,army),enemyLead=lordLeader(t,b.side,army),kind=lordAttackType(t,ga);
  const mine=(n,r)=>beside(w,t,a.side,n,a,r),theirs=(n,r,self)=>beside(w,t,b.side,n,b,r,self);let l;
  // On whoever strikes.
  if(on(a,'hex',w)){attack*=.9;labels.push('Battleweaver curse')}
  if(on(a,'pride',w))up('Lion’s Pride',a.pw.prideBy);
  l=mine('Mark',R.close);if(l&&[5,6].includes(a.type))up('Iron Vanguard',bonus(l.h,'Vanguard',[6,10,14]));
  l=actor(w,t,a.side,'Mark');if(l&&foot(a)&&melee){const f=b.pw?.foot,at=f?f.id===a.id?f.at2:f.at:null;if(at!=null&&w.tick-at<=3*SEC)up('War Marshal',bonus(l.h,'WarMarshal',[8,12,16]))}
  l=mine('Gerald Whitlock',R.near);if(l)up('Steady Hand',bonus(l.h,'SteadyHand',[6,10,14]));
  {const lead=name==='Reuben'?hu:armyLead?.name==='Reuben'?armyLead:null;if(lead)up('Momentum',lordMomentum(lead))}
  if(armyLead?.name==='Jeff'&&foot(a)&&(ga.veteranXP||0)>=(done(armyLead,'A','Jeff')?15:20))up('Royal Guard',.05);
  {const m=b.pw?.mark;if(m&&m.until>w.tick&&m.side===a.side&&m.by!==a.id)up("Raven's Mark",m.n)}
  switch(name){
   case 'Mark':{const n=troops(w,a.side,a,R.close,v=>foot(v)&&w.tick-(v.lastAct??-1e6)<=3*SEC).length;up('Warlord',Math.min(done(hu,'A','Mark')?.15:.12,n*.04));break}
   case 'Reuben':if(melee&&arc!=='front')up('Marauder',bonus(hu,'Marauder',[10,20,30]));if(direct&&!a.pw?.struck)up('First Blood',bonus(hu,'FirstBlood',[20,30,40]));break;
   case 'Braxton':if(counter)up('Thorns counterattack',done(hu,'A','Braxton')?.25:.20);if(lordly)up('Thorns lord damage',(done(hu,'B','Braxton')?.15:.10)+bonus(hu,'IronChampion',[10,20,30]));if(direct)up('Blood Debt',Math.min(3,a.pw?.debt||0)*bonus(hu,'BloodDebt',[6,10,14]));break;
   case 'Jeff':if(melee&&troops(w,a.side,a,R.near,foot).length)up('King’s Blade',bonus(hu,'KingsBlade',[10,20,30]));break;
   case 'Alicia':if(kind===2&&gap(a,b)>=R.close)up('Deadeye',.15+bonus(hu,'EagleEye',[5,10,15]));break;
   case 'Granite':if(troops(w,b.side,a,R.close).length>=3)up('Colossus',bonus(hu,'Colossus',[8,15,22]));break;
   case 'Tavian Stoneward':if(first(t,ga)&&melee&&advancing(b))up('Impaler',bonus(hu,'Impaler',[10,20,30]));break;
   case 'Tyler':up('Warborn',Math.min(5,Math.floor(w.tick/(10*SEC))+(done(hu,'A','Tyler')?1:0))*.03);break;
   case 'Vorrak Ironskull':if(specialtyArmored(t,gb))up('Skullcrusher',done(hu,'A','Vorrak Ironskull')?.18:.15);if(direct&&first(t,ga)&&still(w,a,3))up('Overhead Smash',bonus(hu,'OverheadSmash',[15,25,35]));if(b.hp<b.maxHp*.3)up('Executioner',bonus(hu,'Executioner',[15,25,35]));break;
   case 'Nyra':if(kind===4&&on(a,'price',w))up('Blood Price',bonus(hu,'BloodPrice',[15,25,35]));break;
   case 'Garrick':if(a.pw?.deathless)up('Death’s Door',bonus(hu,'DeathsDoor',[15,25,35]));break;
   case 'Fenrik Nightveil':up('Feral Rage',(a.pw?.rage||0)*R.rage);break;
   case 'Dorian Blackknife':if(counter){up('Mercenary',.10);up('Riposte',bonus(hu,'Riposte',[15,25,35]))}break;
   case 'Austin Lindsay':if(w.tick-(b.lastAct??-1e6)<=2*SEC)up('Cheap Shot',done(hu,'A','Austin Lindsay')?.18:.15);if(melee&&arc!=='front')up('Backstab',bonus(hu,'Backstab',[10,20,30]));break;
   case 'Ashley Lindsay':if(still(w,a,3))up('Steady Aim',bonus(hu,'SteadyAim',[5,10,15]));break;
   case 'Mordren Hollow':if(still(w,a))up('Grave Stillness',done(hu,'A','Mordren Hollow')?.12:.10);if(a.pw?.grudges?.includes(b.id))up('Unfinished Business',bonus(hu,'LongMemory',[5,10,15]));break;
   case 'Glenn Pearce':if(direct&&!a.pw?.struck)up('Haymaker',bonus(hu,'Haymaker',[20,30,40]));break;
   case 'Dale Pearce':if(direct&&(a.ran||0)>=R.charge)up('Lance Charge',bonus(hu,'LanceCharge',[10,20,30]));if([2,4].includes(b.type))up('Ride Down',bonus(hu,'RideDown',[10,20,30]));break;
   case 'Kai Pearce':if(on(b,'tag',w))up('Tag Team',bonus(hu,'TagTeam',[10,20,30]));break;
   case 'Ollo Stonejaw':if(b.hp/b.maxHp<a.hp/a.maxHp)up('Bully',bonus(hu,'Bully',[10,20,30]))}
  // On whoever is struck.
  if(on(b,'ward',w))ward('Battleweaver ward',.05);
  l=theirs('Hannah',R.close);if(l)ward('Sanctuary',bonus(l.h,'Sanctuary',[6,10,14]));
  l=theirs('Mordren Hollow',R.near);if(l)ward('Graveward',bonus(l.h,'EldersCounsel',[5,10,15]));
  l=theirs('Dale Pearce',R.near);if(l)ward('Family Glue',done(l.h,'A','Dale Pearce')?.10:.08);
  if(enemyLead?.name==='Jeff'&&foot(b)&&(gb.veteranXP||0)>=(done(enemyLead,'A','Jeff')?15:20))ward('Royal Guard',.10);
  l=melee&&arc==='front'&&(foot(b)||vname==='Tavian Stoneward')?theirs('Tavian Stoneward',R.near,true):null;if(l)ward('Iron Guard',done(l.h,'A','Tavian Stoneward')?.18:.15);
  l=theirs('Garrick',R.near);if(l&&!first(t,l.g))ward('Tower Shield',.12);
  if(vname==='Granite')ward('Harden',done(hv,'A','Granite')?.18:.15);
  if(vname==='Glenn Pearce'&&melee)ward('Iron Chin',done(hv,'A','Glenn Pearce')?.18:.15);
  if(vname==='Mordren Hollow'&&still(w,b))ward('Grave Stillness',done(hv,'A','Mordren Hollow')?.12:.10);
  if(vname==='Austin Lindsay'&&on(a,'feint',w))ward('Feint',bonus(hv,'Feint',[5,8,12]));
  if(vname==='Gerald Whitlock')ward('Old Guard',Math.min(2,troops(w,b.side,b,R.near).length)*bonus(hv,'OldGuard',[6,10,14]));
  const q=questBattleMods(t,ga,gb,hu,hv,c),m=traitBattleMods(t,ga,gb);attack*=q.a*m.a;defense*=q.d*m.d;labels.push(...q.labels,...m.labels);
  return {factor:Math.min(2.25,attack)*Math.max(.5,defense),labels}}

 // ---------- Words over the field ----------
 function say(w,u,name){const p=pw(u),s=p.said||(p.said={});if(w.tick-(s[name]??-1e6)<R.sayEvery*SEC)return;s[name]=w.tick;rtEvent(w,{kind:'power',id:u.id,name})}

 // ---------- A blow lands ----------
 // Before health is taken: null means it missed.
 function land(w,a,b,dmg,kind){if(now.w!==w||busy||!a||kind!=='melee'&&kind!=='shot')return dmg;const t=now.t,A=lord(w,t,a),B=lord(w,t,b);
  if(B){const ghost=B.name==='Kyle'?bonus(B.h,'GhostStep',[4,8,12])+(done(B.h,'B','Kyle')?.02:0):0,miss=ghost+(!first(t,B.g)&&['Hannah','Fenrik Nightveil'].includes(B.name)?.05:0);if(miss&&rtRand(w)<miss){rtEvent(w,{kind:'miss',id:b.id,by:a.id});if(ghost)say(w,b,'Ghost Step');return null}}
  if(!A)return dmg;const p=pw(a);p.crit=false;p.push=null;p.ran=a.ran||0;
  const heavy=(first(t,A.g)?({Jeff:.16,Kyle:.06,'Glenn Pearce':.05,'Kai Pearce':.05})[A.name]||0:({Mark:.06,Alicia:.18,'Dorian Blackknife':.08,'Ashley Lindsay':.08})[A.name]||0)+questCritBonus(t,A.g)/100;
  if(heavy&&rtRand(w)<heavy){p.crit=true;dmg*=R.heavy;rtEvent(w,{kind:'heavy',id:b.id,by:a.id})}
  const shove=kind==='melee'&&!a.duel&&first(t,A.g)&&b.kind!=='engine'?A.name==='Tyler'?bonus(A.h,'Hammerfall',[10,20,30]):A.name==='Ollo Stonejaw'?bonus(A.h,'SmashThrough',[10,20,30]):0:0;
  if(shove&&(p.pushAt||0)<=w.tick){p.pushAt=w.tick+R.pushEvery*SEC;const at=room(w,a,b);if(at)p.push=at;else dmg*=1+shove;say(w,a,A.name==='Tyler'?'Hammerfall':'Smash Through')}
  return rtR3(dmg)}
 // Where a shove would leave him, or null when a wall, water, a tree or somebody is in the way.
 function room(w,a,b){const d=gap(a,b)||1,x=rtR3(b.x+(b.x-a.x)/d*R.push),y=rtR3(b.y+(b.y-a.y)/d*R.push);if(b.climb||b.docked||b.wall!=null||x<b.r||y<b.r||x>w.W-b.r||y>w.H-b.r||rtWater(w,x,y)||w.siege&&rtInside(w,b)!==rtInside(w,{x,y}))return null;
  if(rtNearObstacles(w,x,y,b.r).some(o=>Math.hypot(o.x-x,o.y-y)<o.r+b.r)||w.units.some(v=>v!==b&&rtFieldOn(v)&&Math.hypot(v.x-x,v.y-y)<(v.r+b.r)*.8))return null;return {x,y}}
 // Garrick's last stand: once a battle a killing blow leaves him standing, and for a moment nothing can bring him down.
 function save(w,b,dmg){if(now.w!==w||dmg<b.hp)return dmg;const B=lord(w,now.t,b);if(B?.name!=='Garrick')return dmg;const p=pw(b);if(p.deathless&&w.tick>=p.last)return dmg;
  let keep=1;if(!p.deathless){if(done(B.h,'A','Garrick'))keep=Math.max(1,Math.round(b.maxHp*.1));p.deathless=true;p.last=w.tick+R.last*SEC;B.g.lordDeathlessUsed=true;b.resolve=Math.max(40,b.resolve);b.hp=Math.max(b.hp,keep);say(w,b,'Deathless');fx(B.g,'deathless')}
  return Math.max(0,rtR3(b.hp-keep))}
 // An extra blow of the same lord's: it never sets off more blows.
 function extra(w,a,b,dmg,how,label){if(!rtFieldOn(b)||dmg<=0)return 0;busy++;const was=act;act=label;try{return rtApplyHit(w,a,b,Math.max(.1,rtR3(dmg)),how)}finally{act=was;busy--}}
 const answer=(w,t,a,b,f)=>{counter=true;try{return rtHitDamage(w,t,a,b)*f}finally{counter=false}};
 const heal=(w,u,n)=>{const got=Math.min(u.maxHp-u.hp,n);if(got<=0||!rtFieldOn(u))return 0;u.hp=rtR3(u.hp+got);return got};
 const quiet=t=>!!(bpSim||t.officerAuto||t.deploying);
 function fx(g,kind,v=null,n=0,label=''){const t=now.t;if(!quiet(t))questFx(t,g,kind,v,n,label)}
 function wound(w,b,by,n,label,secs=R.wound){const p=pw(b),list=p.wounds||(p.wounds=[]),old=list.find(x=>x.by===by&&x.label===label);if(old){old.n=rtR3(old.n+n);old.until=w.tick+secs*SEC}else list.push({by,label,n:rtR3(n),until:w.tick+secs*SEC})}

 // After health is taken. was: his health before.
 function after(w,a,b,dmg,kind,was){if(now.w!==w)return;a=a||blame;const t=now.t,A=lord(w,t,a),B=lord(w,t,b),killed=was>0&&b.hp<=0,melee=!!a&&hands(a,b),main=!busy&&(kind==='melee'||kind==='shot'),live=rtFieldOn(b);
  if(dmg>0&&a&&a.side!==b.side){tally(w,t,a,b,A,B,dmg,was,main);
   if(A&&(A.name==='Glenn Pearce'||A.name==='Dale Pearce')&&live)pw(b).tag=w.tick+5*SEC;
   if(main&&foot(a)&&live&&actor(w,t,a.side,'Mark')?.h.masteryPath==='WarMarshal'){const p=pw(b),f=p.foot;if(!f)p.foot={id:a.id,at:w.tick,at2:null};else if(f.id===a.id)f.at=w.tick;else p.foot={id:a.id,at:w.tick,at2:f.at}}
   if(B&&live){if(B.name==='Braxton'&&B.h.masteryPath==='BloodDebt')pw(b).debt=Math.min(3,(b.pw.debt||0)+1);if(B.name==='Mordren Hollow'){const g=pw(b).grudges||(b.pw.grudges=[]);if(!g.includes(a.id))g.push(a.id)}if(B.name==='Glenn Pearce'&&melee)B.g.qHitMelee=true}
   if(killed)fell(w,t,a,b,A,B)}
  if(!main||!a||dmg<=0)return;
  if(A)strike(w,t,A,b,dmg,kind,melee,live);
  // Struck by hand, some lords strike straight back.
  if(B&&melee&&live&&rtFieldOn(a)&&!(b.stunUntil>w.tick)&&(b.duel==null||b.duel===a.id)&&(b.pw?.counterAt||0)<=w.tick&&(B.name==='Braxton'||B.name==='Dorian Blackknife'||['Gerald Whitlock','Tavian Stoneward'].includes(B.name)&&first(t,B.g))){pw(b).counterAt=w.tick+R.counter*SEC;b.lastAct=w.tick;extra(w,b,a,answer(w,t,b,a,R.counterHit*((B.name==='Braxton'||B.name==='Gerald Whitlock')&&first(t,B.g)?1.2:1)),'sweep','counter');say(w,b,({Braxton:'Thorns','Dorian Blackknife':bonus(B.h,'Riposte',[1,1,1])?'Riposte':'Mercenary','Gerald Whitlock':'Counter','Tavian Stoneward':'Counter'})[B.name])}
  const g=melee&&rtFieldOn(a)?actor(w,t,b.side,'Garrick'):null,back=g&&g.u!==b&&!g.u.duel&&(g.u.pw?.rearAt||0)<=w.tick&&!(g.u.stunUntil>w.tick)&&hands(g.u,a)?bonus(g.h,'Rearguard',[30,45,60]):0;if(back){pw(g.u).rearAt=w.tick+R.rear*SEC;extra(w,g.u,a,answer(w,t,g.u,a,back),'sweep','Rearguard');say(w,g.u,'Rearguard')}}

 function strike(w,t,A,b,dmg,kind,melee,live){const a=A.u,h=A.h,p=pw(a),type=lordAttackType(t,A.g),magic=type===4,shot=kind==='shot',one=first(t,A.g);p.struck=true;p.debt=0;
  // Whoever stands beside the man struck: the staff's own splash, sweeping weapons, slams, volleys and lightning.
  const slam=A.name==='Hannah'&&magic?['Stormcaller',bonus(h,'Stormcaller',[10,20,30])]:A.name==='Ashley Lindsay'&&shot?['Volley',bonus(h,'Volley',[10,20,30])]:A.name==='Granite'&&one&&melee?['Earthshaker',bonus(h,'Earthshaker',[10,20,30])]:A.name==='Ollo Stonejaw'&&one&&melee?['Earthquake Slam',done(h,'A','Ollo Stonejaw')?.18:.15]:['',0],rate=slam[1]+weaponSweepRate(t,A.g);let hits=1;
  if(rate&&!a.duel){const list=w.units.filter(v=>v!==b&&v.side===b.side&&v.kind!=='engine'&&rtFieldOn(v)&&!v.climb&&!rtDuelLeft(v,a)&&gap(v,b)<=R.splash).sort((x,y)=>gap(x,b)-gap(y,b)||(String(x.id)<String(y.id)?-1:1)).slice(0,R.most);
   for(const v of list){if(magic)rtEvent(w,{kind:'spark',id:v.id,by:a.id,x0:b.x,y0:b.y,x:v.x,y:v.y,...(A.name==='Ava'?{fire:true}:{})});if(extra(w,a,v,dmg*rate,magic||shot?'spark':'sweep',slam[0]||'sweep'))hits++}if(hits>1&&slam[1])say(w,a,slam[0])}
  switch(A.name){
   case 'Hannah':if(magic){if(live)pw(b).hex=w.tick+R.turn*SEC;for(const v of troops(w,a.side,a,R.close))pw(v).ward=w.tick+R.turn*SEC*(done(h,'A','Hannah')?2:1)}break;
   case 'Nyra':if(magic){const n=heal(w,a,dmg*(bonus(h,'Siphon',[20,30,40])||(done(h,'A','Nyra')?.18:.15)));if(n){fx(A.g,'heal',null,n,'life');say(w,a,'Bloodwarden')}if(live){const longer=done(h,'C','Nyra');if(!b.pw?.wounds?.some(x=>x.label==='Blood curse'))fx(A.g,'curse',grid(t,b));wound(w,b,a.id,dmg*(longer?.3:.2),'Blood curse',longer?12:8)}}else if(!one&&live)wound(w,b,a.id,dmg*.15,'Crimson bleeding');break;
   case 'Reuben':if(!one){const n=heal(w,a,dmg*(done(h,'B','Reuben')?.55:.5));if(n)fx(A.g,'heal',null,n,'soul')}break;
   case 'Alicia':if(shot&&(p.arrows=(p.arrows||0)+1)%2===0&&live){const n=bonus(h,'RapidFire',[15,25,35]);if(n){extra(w,a,b,dmg*n*2,'bolt','Rapid Fire');say(w,a,'Rapid Fire')}}break;
   case 'Granite':if(one&&live){if(!on(b,'stagger',w))fx(A.g,'stagger',grid(t,b));pw(b).stagger=w.tick+R.stagger*SEC}break;
   case 'Tavian Stoneward':{const n=one&&melee&&!a.duel?bonus(h,'Skewer',[20,35,50]):0;if(!n)break;const d=gap(a,b)||1,ux=(b.x-a.x)/d,uy=(b.y-a.y)/d,v=rtClosest(w.units.filter(v=>v!==b&&v.side===b.side&&v.kind!=='engine'&&rtFieldOn(v)&&!v.climb&&!rtDuelLeft(v,a)&&(v.x-b.x)*ux+(v.y-b.y)*uy>0&&(v.x-b.x)*ux+(v.y-b.y)*uy<=4&&Math.abs((v.x-b.x)*uy-(v.y-b.y)*ux)<=v.r+.6),b);if(v&&extra(w,a,v,dmg*n,'sweep','Skewer')){hits++;say(w,a,'Skewer')}break}
   case 'Tyler':{const n=bonus(h,'Ravager',[10,15,20]);if(n&&live)wound(w,b,a.id,dmg*n,'Ravager');if(one&&live&&b.kind!=='engine'&&rtRand(w)<.2){b.stunUntil=Math.max(b.stunUntil||0,w.tick+Math.round(R.daze*SEC));b.cd=rtR3(Math.max(b.cd,0)+R.daze);fx(A.g,'stun',grid(t,b));rtEvent(w,{kind:'stun',id:b.id,by:a.id})}
    if(!one&&melee&&live&&b.kind!=='engine'&&!a.duel&&gap(a,b)>a.r+b.r+.8){const d=gap(a,b),k=(a.r+b.r+.2)/d,x=rtR3(a.x+(b.x-a.x)*k),y=rtR3(a.y+(b.y-a.y)*k);if(!b.climb&&!b.docked&&b.wall==null&&!rtWater(w,x,y)&&(!w.siege||rtInside(w,b)===rtInside(w,{x,y}))){b.x=x;b.y=y;b.path=null;b.pathFor=null;fx(A.g,'pull',grid(t,b));say(w,a,'Chainblade')}}break}
   case 'Mordren Hollow':if(!one&&live)pw(b).stagger=w.tick+R.stagger*SEC;break;
   case 'Kyle':if(live){if(!(b.pw?.mark?.until>w.tick)){fx(A.g,'mark',grid(t,b));say(w,a,"Raven's Mark")}pw(b).mark={by:a.id,side:a.side,until:w.tick+R.turn*SEC,n:done(h,'A','Kyle')?.18:.15}}break;
   case 'Fenrik Nightveil':{const top=done(h,'A','Fenrik Nightveil')?30:25,old=p.rage||0;p.rage=Math.min(top,old+1);if(p.rage>=25&&old<25){fx(A.g,'rage');say(w,a,'Feral Rage')}break}
   case 'Veyra Sable':if(shot&&live&&b.kind!=='engine'){if((p.pinAt||0)<=w.tick){p.pinAt=w.tick+R.pinEvery*SEC;pw(b).pin=w.tick+R.pin*SEC;fx(A.g,'pin',grid(t,b));say(w,a,'Pinning Shot')}const n=bonus(h,'PoisonTip',[5,10,15]);if(n)wound(w,b,a.id,dmg*n*2,'Poison Tip')}break;
   case 'Austin Lindsay':if(live&&h.masteryPath==='Feint')pw(b).feint=w.tick+4*SEC;if(!one&&live){if(!on(b,'stagger',w))fx(A.g,'stagger',grid(t,b));pw(b).stagger=w.tick+R.stagger*SEC}}
  // A quick second blow.
  const quick=(A.name==='Fenrik Nightveil'?bonus(h,'SavageInstinct',[10,15,20]):A.name==='Glenn Pearce'?bonus(h,'Combo',[10,15,20]):A.name==='Kai Pearce'?bonus(h,'FastHands',[5,10,15])+(one?0:.1):A.name==='Austin Lindsay'&&one?.1:A.name==='Hannah'&&!one?.2:0)+questFollowBonus(t,A.g);
  if(quick&&melee&&live&&rtRand(w)<quick){extra(w,a,b,dmg*R.follow,'sweep','follow-up');say(w,a,({'Fenrik Nightveil':'Savage Instinct','Glenn Pearce':'Combo','Kai Pearce':'Fast Hands'})[A.name]||'Quick blow')}
  if(p.push&&live&&rtFieldOn(b)){b.x=p.push.x;b.y=p.push.y;b.spd=0;b.vx=b.vy=0;b.path=null;b.pathFor=null;b.cd=rtR3(Math.max(b.cd,.3))}p.push=null;
  if(!quiet(t)&&hits>1)questEmit(h,'splash',{count:hits,slot:A.g.lordWeaponSlot===1?1:0})}

 const grid=(t,u)=>t.units.find(g=>g.id===u.id)||null;
 function fell(w,t,a,b,A,B){
  if(A){const p=pw(a);if(A.name==='Reuben'&&first(t,A.g))p.fury=w.tick+R.fury*SEC;
   if(A.name==='Fenrik Nightveil'){const n=bonus(A.h,'Feast',[10,15,20])+(done(A.h,'C','Fenrik Nightveil')?.05:0);if(n&&heal(w,a,a.maxHp*n))say(w,a,'Feast')}
   if(A.name==='Dorian Blackknife'){pw(b).slain=a.id;if(b.side===0&&!quiet(t)){const g=grid(t,b);if(g){const n=g.n;g.n=0;battleEarnGold(t,1,g,n||1,n||1,A.g);g.n=n}}}}
  const m=b.pw?.mark;if(m&&m.until>w.tick&&m.side===a.side){const k=actor(w,t,a.side,'Kyle'),n=k&&bonus(k.h,'RavensReach',[5,10,15]);if(n&&heal(w,k.u,k.u.maxHp*n))say(w,k.u,"Raven's Reach")}
  const j=actor(w,t,a.side,'Jeff'),pride=j&&(foot(a)||a===j.u)?bonus(j.h,'LionsPride',[6,10,14]):0;if(pride){let any=false;for(const v of [a,...troops(w,a.side,a,R.close,foot)])if(foot(v)){const p=pw(v);p.pride=w.tick+R.turn*SEC;p.prideBy=pride;any=true}if(any)say(w,j.u,'Lion’s Pride')}
  const g=foot(a)||a.kind==='soldier'&&!A?beside(w,t,a.side,'Gerald Whitlock',a,R.near):null;if(g)rtGainXP(w,a,RT_TUNING.xpKill*(done(g.h,'A','Gerald Whitlock')?.35:.25))}

 // A man who gives himself up to a lord counts as beaten by him.
 function gave(w,a,b){if(now.w!==w||!a)return;const t=now.t,A=lord(w,t,a),B=lord(w,t,b);tally(w,t,a,b,A,B,1e-6,b.hp,false,true);fell(w,t,a,b,A,B)}

 // His blow on a castle gate counts for his quest, once in a battle.
 function gate(w,a){if(now.w!==w)return;const A=lord(w,now.t,a);if(A&&!pw(a).gated){pw(a).gated=true;fx(A.g,'gate')}}

 // ---------- Lords' quests ----------
 // Every hit a lord gives or takes counts for his quest, as it did on the grid.
 function tally(w,t,a,b,A,B,dmg,was,main,out=b.hp<=0){if(quiet(t))return;const mark=b.pw?.mark?.until>w.tick?{source:b.pw.mark.by,side:b.pw.mark.side}:null;if(!A&&!B&&!(mark&&out))return;const ga=grid(t,a),gb=grid(t,b);if(!ga||!gb)return;
  const x=[ga.n,gb.n],old=t.rtHit,ran=a.ran;if(main&&a.pw)a.ran=a.pw.ran||0;t.rtHit={w,a,b};facts(t,a,b,ga,gb);ga.n=Math.max(.01,a.hp);gb.n=out?0:Math.max(.01,b.hp);
  t.qCtx={id:ga.id,round:t.round,kind:act==='counter'?'counter':'attack',label:act,extra:!main,crit:main&&!!a.pw?.crit,first:main&&!!A&&!a.pw?.struck,cheap:w.tick-(b.lastAct??-1e6)<=2*SEC,charge:(a.ran||0)>=R.charge};
  try{questHit(t,ga,gb,battleDamageWeight(t,gb,Math.min(was,dmg)),was,mark)}finally{t.qCtx=null;a.ran=ran;if(old)t.rtHit=old;else delete t.rtHit;[ga.n,gb.n]=x}}

 // ---------- Once a tick ----------
 function tick(w,t){now=t&&w?{w,t}:{w:null,t:null};if(!t)return;globalThis.hmArms?.tick(w,t);const list=seat(w,t);
  for(const l of list){const u=l.u;if(!rtFieldOn(u))continue;if((u.spd||0)>.2){pw(u).moved=w.tick;l.g.veinMoveRound??=0}
   if(l.name==='Nyra'&&l.h.masteryPath==='BloodPrice'&&masteryTier(l.h)&&lordAttackType(t,l.g)===4&&(u.pw?.price||0)<=w.tick&&u.hp>=u.maxHp*.5&&w.tick-(u.lastAct??-1e6)<=3*SEC){u.hp=rtR3(Math.max(1,u.hp-u.maxHp*.05));pw(u).price=w.tick+R.turn*SEC;say(w,u,'Blood Price')}}
  if(w.tick%SEC===0){let was=null;try{for(const b of w.units.slice()){const ws=b.pw?.wounds;if(!ws)continue;if(!rtFieldOn(b)){delete b.pw.wounds;continue}was=was||rtSyncIn(w,t);
   for(const x of ws.slice()){if(!rtFieldOn(b))break;const left=Math.max(1,Math.round((x.until-w.tick)/SEC)+1),n=rtR3(x.n/left);x.n=rtR3(x.n-n);const a=w.units.find(v=>v.id===x.by)||null;if(n>=.05){blame=a;try{extra(w,null,b,n,'bleed',x.label==='Ravager'?'bleed':x.label)}finally{blame=null}}if(left<=1||x.n<.05)ws.splice(ws.indexOf(x),1)}
   if(!ws.length&&b.pw)delete b.pw.wounds}}finally{if(was)rtSyncOut(was)}}}
 // Extra bow range, in metres.
 function reach(w,u){if(u.type!==2||now.w!==w||u.kind==='engine')return 0;const l=lord(w,now.t,u);return !l||!first(now.t,l.g)?0:l.name==='Alicia'&&l.h.masteryPath==='EagleEye'&&masteryTier(l.h)?4:l.name==='Veyra Sable'&&l.h.masteryPath==='LongSight'?masteryTier(l.h)*3:0}
 // Who brought him down, for Bounty Hunter's gold.
 const slayer=(t,u)=>u.pw?.slain!=null?t.units.find(g=>g.id===u.pw.slain)||null:null;

 // ---------- On the field ----------
 // The power's name rises over the lord who used it; small signs beside a head show what is on him.
 const SIGNS=[['pin','#f0e2b0','⚓'],['mark','#ff8f7a','◆'],['hex','#d9a2ff','✦'],['stagger','#ffd27a','!'],['pride','#ffe08a','▲']];
 function draw(g,t,cam,items){const w=t.rt,at=new Map(items.filter(i=>i.u).map(i=>[i.u.id,i])),{cw,ch}=rtViewSize(),life=R.say/1000;
  for(const [id,it] of at){const u=it.u;if(!u.pw||!rtFieldOn(u))continue;const list=SIGNS.filter(s=>(s[0]==='mark'?u.pw.mark?.until||0:u.pw[s[0]]||0)>w.tick).slice(0,2);if(u.pw.wounds?.length)list.push(['wound','#9fdc6a','•']);if(!list.length)continue;
   const p=rtToScreen(it.pos.x,it.pos.y,cam),y=p.y-(u.type===3?RT_DRAW.rider:RT_DRAW.figure)*cam.s*RT_DRAW.art*.62;if(p.x<-20||p.x>cw+20||y<-10||y>ch+20)continue;g.save();g.textAlign='center';g.textBaseline='middle';list.slice(0,2).forEach((s,i)=>{const x=p.x-Math.max(11,cam.s*.62),yy=y+i*13;g.fillStyle='rgba(20,14,12,.82)';g.beginPath();g.arc(x,yy,6.5,0,Math.PI*2);g.fill();g.fillStyle=s[1];g.font='bold 10px system-ui';g.fillText(s[2],x,yy+.5)});g.restore()}
  const up=new Map();for(const e of (w.events||[]).filter(e=>e.kind==='power'&&(w.tick-e.tick)*RT_TICK<life)){const it=at.get(e.id);if(!it)continue;const age=(w.tick-e.tick)*RT_TICK/life,n=up.get(e.id)||0;up.set(e.id,n+1);const p=rtToScreen(it.pos.x,it.pos.y,cam),boss=it.u.side===1&&(it.u.lord||it.u.kind==='hero'),y=Math.max(76,p.y-(it.u.type===3?RT_DRAW.rider:RT_DRAW.figure)*cam.s*RT_DRAW.art*.8-Math.max(8,.13*cam.s+7)-(boss?44:12)-age*14-n*17);
   g.save();g.globalAlpha=age<.65?1:Math.max(0,1-(age-.65)/.35);g.font='bold 14px Georgia,serif';const half=g.measureText(e.name).width/2+4,x=Math.max(half,Math.min(cw-half,p.x));g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=3.5;g.strokeStyle='rgba(18,12,10,.92)';g.strokeText(e.name,x,y);g.fillStyle=it.u.side===0?'#ffe9a8':'#ffb19c';g.fillText(e.name,x,y);g.restore()}}
 globalThis.hmPowers={rules:R,lords:seat,tick,facts,mods,land,save,after,gave,gate,reach,tiles,slayer,draw,pinned:(w,u)=>on(u,'pin',w)}})();

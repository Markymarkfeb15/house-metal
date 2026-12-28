// A named veteran's painted portrait belongs to that person, independent of
// the four existing tactical head meshes. Keep existing rank, sex and role.
function hmVeteranFacePool(r){
  if(specialOf(r))return [];
  let kind=VET_FACE_KIND[r.type],look=String(troopLook(r)),female=+look===VETERAN_WOMAN[r.type],
      originals=Object.keys(globalThis.hmStill?.sheets?.['veteran-'+kind]?.pics||{}).filter(n=>(+n===VETERAN_WOMAN[r.type])===female),
      extra=Object.keys(globalThis.hmStill?.sheets?.['veteran-variety-'+kind]?.pics||{}).filter(n=>n.startsWith(female?'f':'m'));
  extra.sort((a,b)=>statHash(r.id+':face:'+a)-statHash(r.id+':face:'+b)||a.localeCompare(b));
  return [...new Set([look,...extra,...originals])];
}
function hmVeteranPortraitPeople(owner){
  let all=[];
  for(let h of regimentHolders())if((h.owner??0)===owner)for(let r of h.regiments||[])if(r.vet&&!specialOf(r))all.push(r);
  for(let q of S.prisoners||[])if(q.house===owner&&q.vet&&!specialOf(q))all.push(q);
  return all;
}
function hmVeteranChooseFace(r,owner,people=hmVeteranPortraitPeople(owner)){
  let pool=hmVeteranFacePool(r);if(!pool.length)return null;
  let counts=new Map(pool.map(k=>[k,0]));
  for(let v of people)if(v!==r&&v.type===r.type&&counts.has(v.vet?.face))counts.set(v.vet.face,counts.get(v.vet.face)+1);
  return pool.reduce((best,k)=>counts.get(k)<counts.get(best)?k:best,pool[0]);
}
function hmVeteranPortraitMigration(){
  for(let owner=0;owner<NEUTRAL;owner++){
    let people=hmVeteranPortraitPeople(owner);
    people.sort((a,b)=>(a.vet.turn??0)-(b.vet.turn??0)||(Number(String(a.id).replace(/^r/,''))||0)-(Number(String(b.id).replace(/^r/,''))||0)||(String(a.id)<String(b.id)?-1:String(a.id)>String(b.id)?1:0));
    for(let r of people)if(!hmVeteranFacePool(r).includes(r.vet.face))r.vet.face=hmVeteranChooseFace(r,owner,people);
  }
}
function hmVeteranPortraitKey(r){
  let kind=VET_FACE_KIND[r.type],face=r.vet?.face,pool=hmVeteranFacePool(r);
  if(pool.includes(face)&&/^[mf]/.test(face))return ['veteran-variety-'+kind,face];
  return ['veteran-'+kind,pool.includes(face)?face:String(troopLook(r))];
}
// The epithet is an individual distinction, not a class-wide surname.
const VETERAN_EPITHETS={
 low:['Brambleward','Hearthstone','Millerborn','Barleycorn','Loamhand','Ridgewatch','Oakmantle','Hedgeborn','Brookstone','Fieldward','Flintheart','Greenbank','Rookfield','Fordwatch','Thatchcloak','Wheatstone','Clayfoot','Redbrook','Moorward','Bellwood'],
 sea:['Saltwind','Foamcloak','Greywake','Tideward','Wavecrest','Stormtide','Reefwatch','Gullwing','Brineheart','Harborward','Cliffwalker','Pearlshell','Seabrook','Galehand','Whitewake','Driftwood','Oarward','Saltstone','Deepwater','Mistshore'],
 north:['Iceward','Pinecloak','Snowsong','Rimeheart','Fjordwatch','Frostwake','Whitewind','Coldstream','Winteroak','Ravenridge','Northstar','Glacierborn','Icebrook','Snowmantle','Pineheart','Rimewood','Frozenford','Stagward','Greypeak','Stormfrost'],
 wood:['Thornmantle','Fernward','Mossheart','Briarcrest','Willowwake','Rowanwood','Greenbough','Hawthorn','Wrencloak','Grovewatch','Leafsong','Ashbark','Barkward','Foxtrail','Alderheart','Ivybrook','Moonbough','Stagtrail','Hazelwind','Acornward'],
 high:['Cragward','Slateheart','Coppervein','Highwatch','Ironridge','Graniteborn','Peakward','Cliffstone','Silvercrest','Mountainwind','Shaleward','Flintcloak','Cairnstone','Quartzhand','Deepdelve','Moorpeak','Oreheart','Stonewake','Ridgeborn','Cloudwatch']
};
const VETERAN_EPITHET_WIDE=['Ash','Amber','Black','Birch','Bright','Bronze','Copper','Crimson','Dawn','Dusk','Ember','Flint','Forest','Frost','Gold','Grey','Iron','Ivory','Moon','Oak','Pale','Red','Silver','Star','Stone','Storm','Thorn','White','Wild','Windhorse'].flatMap(a=>['bark','brook','cloak','crest','field','flame','ford','gale','guard','hand','heart','mantle','mark','path','ridge','rock','shield','song','stone','trail','vale','wake','ward','watch','wind','wood'].map(b=>a+b));
function veteranSuffixKey(name){return String(name||'').trim().replace(/^\S+\s*/, '').replace(/^the\s+/i,'').normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g,'')}
function veteranName(r,owner,o={}){
 let culture=VETERAN_PEOPLE[actualHouseId(owner)]||'low',list=VETERAN_NAMES[culture][specialOf(r)||troopLook(r)!==VETERAN_WOMAN[r.type]?0:1].split(' '),own=veteranKin(owner),names=[...own,...(o.batch||[])].filter(Boolean),taken=new Set(names.map(n=>n.trim().toLowerCase())),firsts=new Set(own.map(n=>n.trim().split(/\s+/)[0].toLowerCase())),used=new Map();
 for(let n of names){let k=veteranSuffixKey(n);if(k)used.set(k,(used.get(k)||0)+1)}
 let hurt=r.maxHp?(o.hp??r.hp)/r.maxHp:1,D=VETERAN_DEEDS,place=S.p[o.i]?.name,roll=k=>statHash(r.id+':'+owner+':'+k)/4294967296,rotate=(a,k)=>{if(!a.length)return a;let i=Math.floor(roll(k)*a.length);return [...a.slice(i),...a.slice(0,i)]};
 let first=rotate(list,'first'),fresh=first.filter(n=>!firsts.has(n.toLowerCase()));if(fresh.length)first=fresh;
 let deeds=[o.castle&&o.win&&(o.attack?D.storm:D.hold),!o.win&&D.beaten,hurt<.25&&D.near,hurt>=.98&&o.win&&D.clean,o.light==='night'&&D.night,D[o.weather]].filter(Array.isArray),arms=D.arms[r.type]||[],where=place?['of '+place]:[],w=roll('theme'),preferred=w<.5&&deeds.length?deeds[Math.floor(roll('deed')*deeds.length)]:w>.9&&where.length?where:arms;
 let relevant=rotate(preferred,'primary').concat(rotate([...deeds.flat(),...arms,...where],'relevant')),fallback=rotate(VETERAN_EPITHETS[culture],'culture'),generic=rotate(VETERAN_EPITHET_WIDE,'wide'),pools=[relevant,fallback,generic],combine=(f,s)=>f+' '+s,key=s=>veteranSuffixKey('X '+s),valid=(f,s)=>!taken.has(combine(f,s).toLowerCase());
 for(let pool of pools)for(let s of pool)if(!used.has(key(s)))for(let f of first)if(valid(f,s))return combine(f,s);
 let all=[...new Map(pools.flat().map(s=>[key(s),s])).values()].sort((a,b)=>(used.get(key(a))||0)-(used.get(key(b))||0));for(let s of all)for(let f of first)if(valid(f,s))return combine(f,s);
 let f=first[0],n=combine(f,'of the Watch '+r.id);for(let i=2;taken.has(n.toLowerCase());i++)n=combine(f,'of the Watch '+r.id+'-'+i);return n;
}

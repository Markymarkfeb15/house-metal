import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const game=fs.readFileSync(new URL('../index.html',import.meta.url),'utf8');
const src=fs.readFileSync(new URL('../assets/campaign-ui/class-promotions.js',import.meta.url),'utf8');
const ctx={S:{gold:800,tactical:null},panelScope:'realm',heroLocation:()=>0,sel:0,unitNames:Array(7).fill('troop')};
vm.createContext(ctx);
vm.runInContext(game.match(/const heroClasses=.*?;\nconst classBonus=.*?;/s)[0]+'\n'+game.match(/const officerRanks=\[[\s\S]*?\];/)[0]+'\nglobalThis.heroClasses=heroClasses;globalThis.classBonus=classBonus;globalThis.officerRanks=officerRanks;',ctx);
ctx.heroStats=h=>h.stats.map((v,i)=>v+(ctx.classBonus[h.cls]?.[i]||0));
ctx.armyLimit=h=>Math.min(20,3+Math.floor(ctx.heroStats(h)[4]/2));
ctx.officerLeadershipLimit=n=>n>=9?3:n>=6?2:1;
ctx.officerRankInfo=h=>ctx.officerRanks[h.officerRank];
vm.runInContext(src,ctx);
const {preview,detail,markup,officerDetail}=ctx.hmPromotions;
let count=0;
for(const [baseClass,opts] of Object.entries(ctx.heroClasses)){
 const h={name:"Test O'Neil",level:3,stats:[7,8,9,10,5],baseClass,cls:baseClass};
 const before=JSON.stringify({h,S:ctx.S});
 for(const cls of opts){
  const p=preview(h,cls),bonus=ctx.classBonus[cls];count++;
  assert.equal(p.stats.length,bonus.filter(Boolean).length);
  for(const q of p.stats){const i=['Strength','Speed','Skill','Defense','Leadership'].indexOf(q.name);assert.equal(q.delta,bonus[i]);assert.equal(q.after,h.stats[i]+bonus[i]);assert.equal(q.before,h.stats[i]);assert.match(detail(h,cls),new RegExp('\\+'+q.delta+' '+q.name))}
  assert.equal(p.capacity[1],ctx.armyLimit({...h,cls}));
  assert.equal(p.types[1],Math.min(7,1+Math.floor((5+bonus[4])/3)));
  assert.match(markup(h),new RegExp('data-promotion="'+cls+'"'));
  assert.match(markup({...h,cls}),/Chosen/);assert.doesNotMatch(markup({...h,cls}),/onclick=/);
  assert.equal(JSON.stringify({h,S:ctx.S}),before);
 }
 assert.match(markup({...h,level:2}),/Requires level 3.*currently level 2/);
 ctx.S.gold=1;assert.match(markup(h),/Need 349 more G/);assert.match(markup(h),/disabled/);ctx.S.gold=800;
 assert.match(markup(h,true),/Advanced class/);assert.equal(markup({...h,officer:true}),'');
}
assert.equal(count,8);
assert.match(detail({name:'Hannah',baseClass:'Tactician',cls:'Tactician',stats:[5,7,9,5,8]},'Archmage'),/Battle mages in this army: \+16% attack/);
assert.match(officerDetail({officerRank:0},ctx.officerRanks[1]),/Troops 1 → 2.*army attack \+2%.*own health \+3 HP.*from 12 to 20 G per season/);
assert.match(officerDetail({officerRank:1},ctx.officerRanks[2]),/Troops 2 → 3.*army attack \+2% → \+4%.*own health \+3 HP.*from 20 to 32 G per season/);
console.log('All 8 class promotion previews and two rank bonuses match the source tables; no state writes.');

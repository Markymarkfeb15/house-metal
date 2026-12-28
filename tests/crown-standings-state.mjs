// Pure-state companion to the actual mobile tap regression in check.mjs.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const src=fs.readFileSync(new URL('../assets/campaign-ui/crown-standings.js',import.meta.url),'utf8');
const S={p:Array.from({length:10},(_,i)=>({name:'Province '+i,owner:i===0?0:i<4?1:i<7?2:3})),turn:2};
const houses=['Metal','Moon','Sun','Unclaimed'],colors=['#66457e','#6666bb','#b78c35','#85786b'];
const ctx={S,houses,colors,NEUTRAL:3,CROWN_SHARE:.6,seasonName:t=>'Season '+t,houseEmblemMarkup:h=>'<img alt="" src="house-'+h+'.png">',crownStatus:()=>{let held=S.p.filter(p=>p.owner===0).length,need=Math.ceil(S.p.length*.6),seatHeld=S.p[0].owner===0;return {held,need,seat:0,seatHeld,ready:held>=need&&seatHeld,claim:S.crownClaim??null,crowned:S.crowned??null,defeated:S.defeated??null}}};
vm.createContext(ctx);vm.runInContext(src,ctx);
const {snapshot,markup}=ctx.hmCrownStandings;
function checked(){let before=JSON.stringify(S),x=snapshot(),html=markup(x);assert.equal(JSON.stringify(S),before);return {x,html}}
let {x,html}=checked();
assert.equal(x.need,6);assert.equal(x.total,10);assert.equal(x.free,3);assert.equal(x.own.rank,3);assert.deepEqual(Array.from(x.leaders,e=>e.h),[1,2]);assert.deepEqual(Array.from(x.entries,e=>e.rank),[1,1,3]);assert.match(html,/Joint lead · 2 houses/);
assert.ok(html.indexOf('class="crownRaceOwn"')<html.indexOf('class="crownRaceLead"'));assert.ok(html.indexOf('class="crownRaceOwn"')<html.indexOf('class="crownRaceRule"'));
assert.match(html,/6 of 10 provinces needed/);assert.match(html,/Rival houses need only the provinces/);assert.match(html,/3 unclaimed provinces/);assert.match(html,/Claim[s]? happen automatically/);
S.rivalCrownClaim={h:1,turn:2};assert.match(checked().html,/Claim at risk/);assert.match(checked().html,/will lapse/);
for(let p of S.p.slice(1,7))p.owner=1;({x,html}=checked());assert.equal(x.leaders[0].held,6);assert.match(html,/Claim active/);assert.match(html,/Current lead/);assert.equal(x.entries.find(e=>e.h===1).ready,true);
S.rivalCrownClaim=null;S.rivalCrowned={h:1,turn:3};S.defeated=3;assert.match(checked().html,/House Moon is crowned/);assert.match(checked().html,/Your campaign was defeated/);
delete S.rivalCrowned;delete S.defeated;S.crownClaim=2;S.p[0].owner=3;for(let p of S.p.slice(1,7))p.owner=0;({x,html}=checked());assert.equal(x.own.ready,false);assert.match(html,/Reclaim Province 0/);
S.p[0].owner=0;({x,html}=checked());assert.equal(x.own.ready,true);assert.match(html,/Hold the requirement through the end of the next season/);
S.crowned=3;S.crownClaim=null;assert.match(checked().html,/You won; the campaign continues/);
houses[0]='Stone';assert.match(checked().html,/House Stone/);
console.log('Crown standings state passed: current ranks/ties, true crown rules, own seat, claim/crowning distinction, remapped house, no mutation');

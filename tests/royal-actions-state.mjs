// Small pure-state companion to the native mobile check in check.mjs.
// The UI collector runs in a VM with a deliberately frozen snapshot; no DOM is needed.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const source=fs.readFileSync(new URL('../assets/campaign-ui/royal-actions.js',import.meta.url),'utf8');
const hero=(name,extra={})=>({name,level:1,cls:'Lord',baseClass:'Lord',talents:[],...extra});
const S={heroes:{Mark:hero('Mark')},p:[{owner:0},{owner:1},{owner:0}],gold:500,research:[],localGovernors:[],officerCandidates:[],officerQueue:[],depth:{},prisoners:[]};
const fact={capacity:0,used:0,academy:[],safe:[0,2],occupied:[],assignedTerritories:[],researchFree:true,available:[1],masteryEligible:true};
const context={S,marchAnimation:null,heroJourney:null,
 disciplinePoints:h=>h.disciplinePoints||0,commandDisciplines:{Warden:1},disciplineRank:h=>h.warden||0,recoveryLeft:n=>S.heroes[n]?.recovery||0,
 talentPoints:h=>h.talentPoints||0,heroTalents:{Vanguard:1},statPoints:h=>h.statPoints||0,heroClasses:{Lord:['Guardian']},lordSpecialties:{Mark:true},
 governorRecords:()=>S.localGovernors,territoryGroups:[{members:[0],seat:0},{members:[1],seat:1},{members:[2],seat:2}],
 governorAssignmentReady:(i,h)=>S.p[i]?.owner===h&&fact.safe.includes(i),governorOccupiedTerritory:i=>fact.assignedTerritories.includes(i),
 officerCapacity:()=>fact.capacity,officerUsed:()=>fact.used,officerAcademy:i=>fact.academy.includes(i),occupiedProvince:p=>fact.occupied.includes(S.p.indexOf(p)),siegeAt:()=>false,
 officerPromotionBlock:h=>h.ready?'':'merit',prisonersOf:h=>S.prisoners.filter(q=>q.by===h),prisonersFrom:h=>S.prisoners.filter(q=>q.house===h&&q.by!==h),prisonerRansom:q=>q.ransom||100,
 researchSlotFree:()=>fact.researchFree,techs:[0,1,2],researchAvailable:i=>fact.available.includes(i)
};
vm.createContext(context);vm.runInContext(source,context);
const counts=()=>{
 const before=JSON.stringify(S),groups=context.hmRoyalActions.pending();assert.equal(JSON.stringify(S),before);
 return Object.fromEntries(Object.entries(groups).map(([k,v])=>[k,v.length]));
};
const zeros={Command:0,Governors:0,Heroes:0,Officers:0,Prisoners:0,Research:0};
assert.deepEqual(counts(),zeros);
S.heroes.Mark.statPoints=2;S.depth.council={type:'grain'};
S.localGovernors=[{owner:0,id:4,name:'Aldren',status:'candidate',level:1}];
S.research=[0];
assert.deepEqual(counts(),{...zeros,Command:1,Governors:1,Heroes:1,Research:1});
S.heroes.Mark.statPoints=0;S.depth.council=null;S.localGovernors[0].status='appointed';fact.researchFree=false;
assert.deepEqual(counts(),zeros);
S.localGovernors.push({owner:0,id:5,name:'Elder',status:'candidate',level:1});
fact.assignedTerritories=[0,2];assert.deepEqual(counts(),zeros);
fact.assignedTerritories=[0];assert.equal(counts().Governors,1);
S.localGovernors[0].statPoints=1;S.localGovernors[0].level=3;assert.equal(counts().Governors,2);
S.localGovernors[0].statPoints=0;S.localGovernors[0].mastery=0;S.localGovernors[1].status='appointed';assert.deepEqual(counts(),zeros);
S.officerCandidates=[{name:'Kellan',id:1},{name:'Rowan',id:2}];fact.capacity=1;assert.equal(counts().Officers,0);
fact.academy=[0];fact.occupied=[0];assert.equal(counts().Officers,0);fact.occupied=[];assert.equal(counts().Officers,1);
fact.used=1;assert.equal(counts().Officers,0);
S.heroes.Kellan=hero('Kellan',{officer:true,officerMerit:{},ready:true,statPoints:1});assert.equal(counts().Officers,1);assert.equal(counts().Heroes,0);
S.heroes.Kellan.ready=false;S.heroes.Kellan.statPoints=0;assert.deepEqual(counts(),zeros);
S.prisoners=[{id:1,by:0,house:1,kind:'troop',job:'work'},{id:2,by:0,house:1,kind:'troop',job:'hold'},{id:3,by:1,house:0,kind:'lord',ransom:1000}];assert.equal(counts().Prisoners,1);
S.prisoners[1].job='work';assert.equal(counts().Prisoners,0);S.gold=1100;assert.equal(counts().Prisoners,1);
S.prisoners.push({id:4,by:0,house:1,kind:'lord'});S.gold=100;assert.equal(counts().Prisoners,2);
S.tactical={};assert.deepEqual(counts(),zeros);
console.log('royal action state: 20 assertions passed; quiet, new, completed, blocked and grouping, no campaign mutation');

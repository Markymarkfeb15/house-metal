// Which figures get a battle sheet, and how each one fights. Lords come from the campaign manifest (house id + full name);
// everyone not named under a style below swings his weapon ("slash"). "chop" is for long hafts held in both hands.
import fs from 'node:fs';import path from 'node:path';import vm from 'node:vm';
const STYLE={
 thrust:['11:Garrick','1:Rowan','9:Marcus','6:Alaric','7:Selene','2:Morran','14:Dale Pearce','10:Tavian Stoneward','5:Lucan','4:Rhydan'],
 shoot:['12:Veyra Sable','1:Cedric','3:Sigrid','2:Corvin','10:Alicia','4:Brennan','5:Tavian','8:Astrid','7:Aster'],
 chop:['15:Martha','0:Reuben','13:Mordren Hollow'],crossbow:['13:Ashley Lindsay'],cast:['0:Hannah','11:Nyra'],punch:['14:Glenn Pearce','14:Kai Pearce','14:Ollo Stonejaw','10:Granite']};
export const TROOPS={swordsman:'slash',spearman:'thrust',archer:'shoot',cavalry:'own',mage:'cast',axeman:'chop',maceman:'slash'};
// Troop gear: each type's two pieces, first a, then b (TROOP_GEAR in index.html). A piece held in both hands changes how he fights.
export const GEAR_STYLE={'swordsman-b':'chop','maceman-a':'chop'};
// A pike is longer than any other figure's picture.
const GEAR_ROOM={'spearman-b':7.2};
const nodes=file=>{let b=fs.readFileSync(file);return (JSON.parse(b.toString('utf8',20,20+b.readUInt32LE(12))).nodes||[]).map(n=>n.name||'')};
export const SPECIAL={metal:'slash',crimson:'own',raven:'shoot',frost:'thrust',thorn:'shoot',sun:'own',dragon:'cast',moon:'cast',wolf:'slash',crown:'slash',stone:'shoot',char:'chop',ashborne:'slash',vein:'crossbow',shade:'punch'};
export const OUTLAWS={'chief-northern':'chop','chief-woodland':'shoot','chief-coastal':'slash','chief-mountain':'chop','chief-lowland':'slash','brigand-sword':'slash','brigand-spear':'thrust','brigand-bow':'shoot','brigand-rider':'own','brigand-hedgemage':'cast','brigand-axe':'chop','brigand-mace':'slash'};
// The game's officers fight with these three; the models also carry a bow, a staff and a mace.
export const OFFICER_WEAPONS={sword:'slash',spear:'thrust',axe:'chop'};
// The townsfolk who walk the campaign map's roads (FOLK=1 bakes them): they only stand and walk, with their own clips.
export function folk(root){let dir='assets/battle3d/models/folk';return fs.existsSync(path.join(root,dir))?fs.readdirSync(path.join(root,dir)).filter(f=>f.endsWith('.glb')).sort().map(f=>({id:'folk-'+f.slice(0,-4),style:'own',walker:true,room:5.2,file:dir+'/'+f,mask:true})):[]}
export const ARMS='assets/battle3d/models/arms';
export function secondArms(root){let f=path.join(root,ARMS,'arms.json');return fs.existsSync(f)?JSON.parse(fs.readFileSync(f,'utf8')):{}}
export function slug(s){return s.toLowerCase().replace(/[^a-z0-9]+/g,'-')}
export function figures(root){let box={};vm.runInNewContext(fs.readFileSync(path.join(root,'assets/campaign3d/manifest.js'),'utf8'),box);let out=[];
 for(let [key,a] of Object.entries(box.hmCampaign3dManifest.models)){let style=key==='15:Ava'?'own':Object.keys(STYLE).find(s=>STYLE[s].includes(key))||'slash';out.push({id:'lord-'+key.split(':')[0]+'-'+slug(key.split(':')[1]),key,style,file:'assets/campaign3d/'+a.file,height:a.height,scale:a.scaleFactor,...(key==='15:Ava'?{room:6,quality:.76,creature:true}:{})})}
 // Ava's second weapon is the dragon head's fire (creature.js): the same figure, breathing where she used her claws.
 {let f=out.find(f=>f.key==='15:Ava');if(f){let {key,...body}=f;out.push({...body,id:f.id+'-second',breath:true})}}
 let have=f=>fs.existsSync(path.join(root,f));
 // A lord who took up his second weapon: the same figure with other things in his hands (HOUSE_ART.md, ticket 17).
 for(let [id,a] of Object.entries(secondArms(root))){let f=out.find(f=>f.id===id),file=ARMS+'/'+id+'.glb';if(f&&have(file)){let {key,...body}=f;out.push({...body,id:id+'-second',style:a.style,arms:file,hide:a.hide||[],haft:a.haft,room:a.room})}}
 for(let [n,style] of Object.entries(TROOPS)){let file='assets/battle3d/models/troops/'+n+'.glb';if(have(file))for(let tier of [0,1,2])out.push({id:'troop-'+n+'-'+tier,style,file,tier,mask:true,...(n==='cavalry'?{rich:.95}:{})})
  // Gear needs an Armory, so nobody without armor carries any.
  if(have(file)){let names=nodes(path.join(root,file));for(let g of ['a','b'])if(names.some(x=>x.startsWith('Gear'+g.toUpperCase())))for(let tier of [1,2])out.push({id:'troop-'+n+'-'+g+'-'+tier,style:GEAR_STYLE[n+'-'+g]||style,file,tier,gear:g,mask:true,room:GEAR_ROOM[n+'-'+g],...(n==='cavalry'?{rich:.95}:{})})}}
 // Those who yielded: one man and one woman for every house, kneeling and led away. Until their own models are here the spearman without his arms stands in.
 for(let [id,own] of [['captive','captive'],['captive-woman','captive-woman']]){let file='assets/battle3d/models/troops/'+own+'.glb',stand='assets/battle3d/models/troops/spearman.glb';if(have(file))out.push({id,style:'captive',file,mask:true});else if(id==='captive'&&have(stand))out.push({id,style:'captive',file:stand,tier:0,mask:true})}
 for(let [n,style] of Object.entries(SPECIAL)){let file='assets/battle3d/models/special/'+n+'.glb';if(have(file))out.push({id:'special-'+n,style,file,robe:style==='cast'})}
 for(let [n,style] of Object.entries(OUTLAWS)){let file='assets/battle3d/models/outlaws/'+n+'.glb';if(have(file))out.push({id:n,style,file,mask:n.startsWith('brigand-')})}
 // Portrait-bound native commanders: the identity table is shared with the original outlaw portraits.
 for(let [i,style] of ['chop','slash','slash','chop','slash','slash','slash','chop','chop','slash','slash','slash'].entries()){let id='chief-person-'+String(i).padStart(2,'0'),file='assets/battle3d/models/outlaws/'+id+'.glb';if(have(file))out.push({id,style,file,...([1,5,9].includes(i)?{weapon:'sword'}:{})})}
 // A named troop's armor (RANKS_AND_ARMOR.md) lies over his ordinary picture: one extra sheet for each figure whose model has the parts.
 out.push(...out.filter(f=>/^(troop|special)-/.test(f.id)&&nodes(path.join(root,f.file)).some(n=>/^(?:Tier\d )?(?:Look\d )?(?:(?:No)?Gear[AB]? )?Vet /.test(n))).map(f=>({...f,id:f.id+'-vet',vet:true})));
 // Four native heads per officer group, three weapons; the runtime canonical portrait index selects the head.
 for(let group=0;group<8;group++)for(let [weapon,style] of Object.entries(OFFICER_WEAPONS)){let file='assets/battle3d/models/outlaws/officer-identity-'+group+'.glb';if(have(file))out.push({id:'officer-identity-'+group+'-'+weapon,style,file,weapon,mask:true})}
 for(let who of ['man','woman'])for(let [weapon,style] of Object.entries(OFFICER_WEAPONS)){let file='assets/battle3d/models/outlaws/officer-'+who+'.glb';if(have(file))out.push({id:'officer-'+who+'-'+weapon,style,file,weapon,mask:true})}
 return out}

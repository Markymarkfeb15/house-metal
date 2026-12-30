// What still.mjs photographs and which pictures share a sheet. A model that isn't there yet is left out.
import fs from 'node:fs';import path from 'node:path';import {TROOPS} from './figures.mjs';
import {TOWN_SMALL_LAYOUTS} from './town-layouts.mjs';
const DIR='assets/battle3d/models/',HOUSES=['metal','crimson','raven','frost','thorn','sun','dragon','moon','wolf','crown','stone','char','ashborne','vein','shade','diamond','free'];
export const TOWN_STYLES=['battlement','spire','steep','gabled','timber','dome','coast'];
const FIELD={trees:/^(tree|bush|rock)-/,places:/^(tent|campfire|stake-fence|farmhouse|haystack|well|cairn|broken-wall)$/,siege:/^(wall|gate-closed|gate-broken|tower)$/,camp:/^(torch|brazier|dropped-arms)$/,town:/^town-(house|smithy|chapel|cart)/,nature:/^(bank|hedge|fern|reeds|log|stump)-|^rail-fence$/,debris:/^debris-/};
export function stillSets(root){let have=f=>fs.existsSync(path.join(root,DIR+f)),sets=[],field=have('scenery')?fs.readdirSync(path.join(root,DIR+'scenery')).filter(f=>f.endsWith('.glb')).map(f=>f.slice(0,-4)).sort():[],one=n=>({id:n,file:DIR+'scenery/'+n+'.glb',...(/^(rock-|cairn|broken-wall|wall|tower|gate-|haystack)/.test(n)?{expose:.6}:/^(tent|well|farmhouse)$|^town-/.test(n)?{expose:.8}:{})});
 for(let [k,test] of Object.entries(FIELD)){let files=field.filter(n=>test.test(n)).map(n=>({...one(n),views:k==='siege'?[{name:n},{name:n+'-side',turn:90}]:[{name:n}]}));if(files.length)sets.push({id:'field-'+k,ppm:54,files})}
 // The rocks again, large and turned, for the crags of a mountain battle.
 {let rocks=field.filter(n=>/^rock-/.test(n)).map(n=>({...one(n),views:[{name:n,turn:35}]}));if(rocks.length)sets.push({id:'field-crags',ppm:92,files:rocks})}
 // Engines roll in five directions like a man, with one picture at rest, four of turning wheels and four of the shot.
 for(let n of ['catapult','ram','scorpion'])if(field.includes(n)){let views=[];for(let d=0;d<5;d++){let turn=d*45;views.push({name:'idle-0-'+d,turn,clip:'Idle',at:0});for(let k=0;k<4;k++)views.push({name:'walk-'+k+'-'+d,turn,clip:'Walk',at:(k+.01)/4});for(let k=0;k<4;k++)views.push({name:'attack-'+k+'-'+d,turn,clip:'Attack',at:[.05,.35,.6,.9][k]})}sets.push({id:'engine-'+n,ppm:54,files:[{...one(n),views}]})}
 // The siege tower rolls toward the wall, so three of the five directions do, and its bridge falls only when it stands square to it.
 if(field.includes('siege-tower')){let views=[];for(let d of [1,2,3]){let turn=d*45;views.push({name:'idle-0-'+d,turn,clip:'Idle',at:0});for(let k=0;k<4;k++)views.push({name:'walk-'+k+'-'+d,turn,clip:'Walk',at:(k+.01)/4})}for(let k=0;k<4;k++)views.push({name:'attack-'+k+'-2',turn:90,clip:'Attack',at:[.02,.35,.65,.98][k]});let files=[{...one('siege-tower'),views}];if(field.includes('siege-tower-broken'))files.push({...one('siege-tower-broken'),views:[{name:'wreck',turn:90}]});sets.push({id:'engine-siegetower',ppm:46,files})}
 // Boiling oil: the cauldron at rest and in four moments of tipping, the gallery it stands on, and the kettle for the ladders. They pour to one side, so they are turned to it.
 if(field.includes('oil-cauldron')){let files=[{...one('oil-cauldron'),views:[{name:'idle',turn:90,clip:'Idle',at:0},...[.3,.55,.8,.99].map((at,k)=>({name:'tip-'+k,turn:90,clip:'Attack',at}))]}];for(let n of ['gate-gallery','oil-kettle'])if(field.includes(n))files.push({...one(n),...(n==='gate-gallery'?{expose:.7}:{}),views:[{name:n==='gate-gallery'?'gallery':'kettle',turn:90}]});sets.push({id:'engine-oil',ppm:54,files})}
 // The castle's ditch, moat and second gate. The wall runs up and down the screen, so each is turned to face the attackers from the left (l) and from the right (r).
 // The second gate is painted into the face of the wall, so it is seen from the front.
 {let names=['ditch-stakes','ditch-stakes-b','moat-edge','moat-edge-b','crossing','crossing-half','gate-inner-closed','gate-inner-broken'].filter(n=>field.includes(n));if(names.length)sets.push({id:'field-belt',ppm:54,files:names.map(n=>({...one(n),...(/^(moat|gate)/.test(n)?{expose:.7}:{}),views:/^gate/.test(n)?[{name:n}]:[{name:n+'-l',turn:-90},{name:n+'-r',turn:90}]}))})}
 for(let h of HOUSES){let f='castles/castle-'+h+'.glb';if(have(f))sets.push({id:'castle-'+h,ppm:13,rich:1.28,expose:.84,files:[{id:'castle-'+h,file:DIR+f,views:[1,2,3].map(stage=>({name:String(stage),stage,turn:-24}))}]})}
 // Campaign castle courtyards are separate assets, never used by tactical keep sheets.
 for(let n of fs.readdirSync(path.join(root,DIR+'castles')).filter(n=>/^castle-campaign-(start|capital|upgrade)-.*\.glb$/.test(n)).sort()){
  let id=n.slice(0,-4),stages=id.startsWith('castle-campaign-start-')?[1]:id.startsWith('castle-campaign-capital-')?[2]:[2,3];
  sets.push({id,width:1,ppm:13,rich:1.28,expose:.84,files:[{id,file:DIR+'castles/'+n,views:stages.map(stage=>({name:String(stage),stage,turn:-24}))}]})
 }
 // Site-specific campaign structures are actual native geometry with three cumulative stages.
 for(let n of fs.readdirSync(path.join(root,DIR+'castles')).filter(n=>/^castle-campaign-site-.*\.glb$/.test(n)).sort()){
  let id=n.slice(0,-4);sets.push({id,width:1,ppm:13,rich:1.28,expose:.84,files:[{id,file:DIR+'castles/'+n,views:[1,2,3].map(stage=>({name:String(stage),stage,turn:-24}))}]});
 }
 // Civic compact courtyards: derive a structural layer, exact original visible ornament
 // layers and conservative foreground-occlusion masks from the untouched native castle.
 {let file=path.join(root,'assets/battle3d/civic-compact-layouts.json');if(fs.existsSync(file)){
   let {layouts}=JSON.parse(fs.readFileSync(file,'utf8'));
   for(let [original,stages] of Object.entries(layouts)){
    let id='castle-campaign-civic-'+original.slice('castle-campaign-'.length),views=[];
    for(let [stage,d] of Object.entries(stages)){
     let st=+stage,hide=d.slots.map(s=>s.node);
     views.push({name:stage+'-base',stage:st,turn:-24,civicHide:hide});
     d.slots.forEach((s,k)=>views.push({name:stage+'-slot-'+k,stage:st,turn:-24,civicSlot:s.node}));
     d.cells.forEach((c,k)=>views.push({name:c.view,stage:st,turn:-24,civicHide:hide,civicOccluder:c.occluderDepth,civicScreen:c.screen}));
    }
    sets.push({id,width:1,ppm:13,rich:1.28,expose:.84,files:[{id,file:DIR+'castles/'+original+'.glb',views}]})
   }
 }}
 // Every civic hall has six native completed building tiers. The compact
 // view narrows the architecture, keeping its height and animal proportions.
 for(let h of HOUSES){let kinds=['armory','stables','magetower','barracks'].filter(kind=>have('scenery/civic-hall-'+h+'-'+kind+'.glb'));if(!kinds.length)continue;
  for(let compact of [false,true])sets.push({id:'castle-campaign-civic-'+(compact?'compact-':'halls-')+h,width:compact?512:768,ppm:24,rich:1.28,expose:.84,files:kinds.map(kind=>({id:'civic-hall-'+h+'-'+kind,file:DIR+'scenery/civic-hall-'+h+'-'+kind+'.glb',views:Array.from({length:6},(_,i)=>(compact?[-24]:[-24,66]).map((turn,r)=>({...{name:kind+'-'+(i+1)+'-'+r,civicTier:i+1,turn},...(compact?{civicCompact:true}:{})}))).flat()}))})
 }
 // Distinct decorative civic forms; actual native GLB models with independent completed tiers.
 for(let h of HOUSES){let kinds=['stables-long','magetower-rooftop'].filter(kind=>have('scenery/civic-hall-'+h+'-'+kind+'.glb'));if(!kinds.length)continue;
  sets.push({id:'castle-campaign-civic-special-'+h,width:768,ppm:24,rich:1.28,expose:.84,files:kinds.map(kind=>({id:'civic-hall-'+h+'-'+kind,file:DIR+'scenery/civic-hall-'+h+'-'+kind+'.glb',views:Array.from({length:6},(_,i)=>[-24,66].map((turn,r)=>({name:kind+'-'+(i+1)+'-'+r,civicTier:i+1,turn}))).flat()}))})
 }
 // The hall of each castle again, larger, for the courtyard of a siege.
 for(let h of HOUSES){let f='castles/castle-'+h+'.glb';if(have(f))sets.push({id:'keep-'+h,ppm:46,rich:1.28,expose:.84,files:[{id:'keep-'+h,file:DIR+f,views:[{name:'1',stage:1,turn:-24}]}]})}
 for(let s of TOWN_STYLES){let files=[1,2,3].filter(k=>have('castles/town-'+s+'-'+k+'.glb')).map(k=>({id:'town-'+s+'-'+k,file:DIR+'castles/town-'+s+'-'+k+'.glb',views:[{name:String(k),turn:-24}]}));if(files.length)sets.push({id:'town-'+s,ppm:13,rich:1.28,expose:.9,files})}
 // Four alternative arrangements of each existing stage-one town, separate sheets so
 // growth-stage art remains byte-for-byte the same. No runtime 3D or extra GLBs.
 for(let s of TOWN_STYLES){let f='castles/town-'+s+'-1.glb';if(have(f))sets.push({id:'town-small-'+s,ppm:13,rich:1.28,expose:.9,files:Object.keys(TOWN_SMALL_LAYOUTS).map(layout=>({id:'town-small-'+s+'-'+layout,file:DIR+f,layout,views:[{name:layout,turn:-24}]}))})}
 // Campaign farmsteads: one compact baked atlas, three seasonal original models and two upright views. No live 3D on the map.
 {let files=['green','autumn','snow'].filter(c=>have('scenery/farmstead-'+c+'.glb')).map(c=>({id:'farmstead-'+c,file:DIR+'scenery/farmstead-'+c+'.glb',views:[{name:c+'-0',turn:-24},{name:c+'-1',turn:24}]}));if(files.length)sets.push({id:'campaign-farms',ppm:27,rich:1.06,expose:.92,files})}
 // The victory scene: the great banner in eight moments of its wave, the beaten side's arms, a drum and a horn.
 {let has=n=>field.includes(n),files=[];if(has('victory-standard'))files.push({...one('victory-standard'),views:Array.from({length:8},(_,k)=>({name:'standard-'+k,turn:14,clip:'Idle',at:k/8}))});if(has('captured-arms'))files.push({...one('captured-arms'),views:[{name:'arms-0',turn:-20},{name:'arms-1',turn:35}]});for(let n of ['war-drum','war-horn'])if(has(n))files.push({...one(n),views:[{name:n.slice(4),turn:n==='war-horn'?-35:20}]});if(files.length)sets.push({id:'victory',ppm:72,files})}
 // Fallen stones at the foot of a battered wall, each from two sides, and the long banner that hangs on it, seen level because the game lays it on the wall's face.
 {let files=['rubble-1','rubble-2'].filter(n=>field.includes(n)).map(n=>({...one(n),expose:.6,views:[{name:n+'-0'},{name:n+'-1',turn:130}]}));if(field.includes('wall-banner'))files.push({...one('wall-banner'),expose:1,level:true,views:[{name:'banner'}]});if(files.length)sets.push({id:'siege-rubble',ppm:54,files})}
 // Market stalls for the towns of the campaign map, from both sides of the street.
 {let files=[1,2,3].filter(k=>field.includes('market-stall-'+k)).map(k=>({...one('market-stall-'+k),views:[{name:k+'-0',turn:-24},{name:k+'-1',turn:24}]}));if(files.length)sets.push({id:'campaign-markets',ppm:36,rich:1.06,expose:.92,files})}
 // Five province specialties, two upright facings and a small owner-colour mask.
 {let files=['iron','farmland','horses','trade','mountain'].filter(k=>have('scenery/province-'+k+'.glb')).map(k=>({id:'province-'+k,file:DIR+'scenery/province-'+k+'.glb',views:[{name:k+'-0',turn:-24},{name:k+'-1',turn:24}]}));if(files.length)sets.push({id:'campaign-specialties',ppm:40,rich:1.06,expose:.92,files})}
 // Veteran ticket 2: same upright two-facing campaign camera as the province landmarks.
 {let files=['timber','stone','cairn'].filter(k=>have('scenery/beacon-'+k+'.glb')).map(k=>({id:'beacon-'+k,file:DIR+'scenery/beacon-'+k+'.glb',views:[{name:k+'-0',turn:-24},{name:k+'-1',turn:24}]}));if(files.length)sets.push({id:'campaign-beacons',ppm:37,rich:1.06,expose:.92,files})}
 // FACES=1: the four faces of every troop type, head and shoulders, as a guide for the painted portraits (RANKS_AND_ARMOR.md). The game doesn't use them.
 if(process.env.FACES)for(let n of Object.keys(TROOPS))if(have('troops/'+n+'.glb'))sets.push({id:'faces-'+n,faces:true,size:200,ppm:200,cols:4,files:[0,1,2].map(tier=>({id:n+'-'+tier,file:DIR+'troops/'+n+'.glb',tier,own:n==='cavalry',views:[0,1,2,3].map(look=>({name:tier+'-'+look,look}))}))});
 return sets}

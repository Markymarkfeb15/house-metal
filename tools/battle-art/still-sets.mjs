// What still.mjs photographs and which pictures share a sheet. A model that isn't there yet is left out.
import fs from 'node:fs';import path from 'node:path';
const DIR='assets/battle3d/models/',HOUSES=['metal','crimson','raven','frost','thorn','sun','dragon','moon','wolf','crown','stone','char','ashborne','vein','shade','free'];
export const TOWN_STYLES=['battlement','spire','steep','gabled','timber','dome','coast'];
const FIELD={trees:/^(tree|bush|rock)-/,places:/^(tent|campfire|stake-fence|farmhouse|haystack|well|cairn|broken-wall)$/,siege:/^(wall|gate-closed|gate-broken|tower)$/,camp:/^(torch|brazier|dropped-arms)$/};
export function stillSets(root){let have=f=>fs.existsSync(path.join(root,DIR+f)),sets=[],field=have('scenery')?fs.readdirSync(path.join(root,DIR+'scenery')).filter(f=>f.endsWith('.glb')).map(f=>f.slice(0,-4)).sort():[],one=n=>({id:n,file:DIR+'scenery/'+n+'.glb',...(/^(rock-|cairn|broken-wall|wall|tower|gate-|haystack)/.test(n)?{expose:.6}:/^(tent|well|farmhouse)$/.test(n)?{expose:.8}:{})});
 for(let [k,test] of Object.entries(FIELD)){let files=field.filter(n=>test.test(n)).map(n=>({...one(n),views:k==='siege'?[{name:n},{name:n+'-side',turn:90}]:[{name:n}]}));if(files.length)sets.push({id:'field-'+k,ppm:54,files})}
 // The rocks again, large and turned, for the crags of a mountain battle.
 {let rocks=field.filter(n=>/^rock-/.test(n)).map(n=>({...one(n),views:[{name:n,turn:35}]}));if(rocks.length)sets.push({id:'field-crags',ppm:92,files:rocks})}
 // Engines roll in five directions like a man, with one picture at rest, four of turning wheels and four of the shot.
 for(let n of ['catapult','ram','scorpion'])if(field.includes(n)){let views=[];for(let d=0;d<5;d++){let turn=d*45;views.push({name:'idle-0-'+d,turn,clip:'Idle',at:0});for(let k=0;k<4;k++)views.push({name:'walk-'+k+'-'+d,turn,clip:'Walk',at:(k+.01)/4});for(let k=0;k<4;k++)views.push({name:'attack-'+k+'-'+d,turn,clip:'Attack',at:[.05,.35,.6,.9][k]})}sets.push({id:'engine-'+n,ppm:54,files:[{...one(n),views}]})}
 // The siege tower rolls toward the wall, so three of the five directions do, and its bridge falls only when it stands square to it.
 if(field.includes('siege-tower')){let views=[];for(let d of [1,2,3]){let turn=d*45;views.push({name:'idle-0-'+d,turn,clip:'Idle',at:0});for(let k=0;k<4;k++)views.push({name:'walk-'+k+'-'+d,turn,clip:'Walk',at:(k+.01)/4})}for(let k=0;k<4;k++)views.push({name:'attack-'+k+'-2',turn:90,clip:'Attack',at:[.02,.35,.65,.98][k]});let files=[{...one('siege-tower'),views}];if(field.includes('siege-tower-broken'))files.push({...one('siege-tower-broken'),views:[{name:'wreck',turn:90}]});sets.push({id:'engine-siegetower',ppm:46,files})}
 for(let h of HOUSES){let f='castles/castle-'+h+'.glb';if(have(f))sets.push({id:'castle-'+h,ppm:13,rich:1.28,expose:.84,files:[{id:'castle-'+h,file:DIR+f,views:[1,2,3].map(stage=>({name:String(stage),stage,turn:-24}))}]})}
 // The hall of each castle again, larger, for the courtyard of a siege.
 for(let h of HOUSES){let f='castles/castle-'+h+'.glb';if(have(f))sets.push({id:'keep-'+h,ppm:46,rich:1.28,expose:.84,files:[{id:'keep-'+h,file:DIR+f,views:[{name:'1',stage:1,turn:-24}]}]})}
 for(let s of TOWN_STYLES){let files=[1,2,3].filter(k=>have('castles/town-'+s+'-'+k+'.glb')).map(k=>({id:'town-'+s+'-'+k,file:DIR+'castles/town-'+s+'-'+k+'.glb',views:[{name:String(k),turn:-24}]}));if(files.length)sets.push({id:'town-'+s,ppm:13,rich:1.28,expose:.9,files})}
 // Campaign farmsteads: one compact baked atlas, three seasonal original models and two upright views. No live 3D on the map.
 {let files=['green','autumn','snow'].filter(c=>have('scenery/farmstead-'+c+'.glb')).map(c=>({id:'farmstead-'+c,file:DIR+'scenery/farmstead-'+c+'.glb',views:[{name:c+'-0',turn:-24},{name:c+'-1',turn:24}]}));if(files.length)sets.push({id:'campaign-farms',ppm:27,rich:1.06,expose:.92,files})}
 return sets}

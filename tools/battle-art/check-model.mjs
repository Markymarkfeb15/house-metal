#!/usr/bin/env node
// Reads a character model and says in plain words what breaks the model spec in HOUSE_ART.md. Needs nothing installed.
//   node tools/battle-art/check-model.mjs assets/battle3d/models/troops/archer.glb
import fs from 'node:fs';import {createHash} from 'node:crypto';import path from 'node:path';import {fileURLToPath} from 'node:url';
export const BONES=['Hips','Spine02','Spine01','Spine','neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightUpLeg','RightLeg','RightFoot','RightToeBase'];
const LIMIT={bytes:2.5*1024*1024,riderBytes:4*1024*1024,triangles:90000,riderTriangles:140000,texture:1024};
// House art ticket 17: what a lord holds after changing weapon. Says in plain words what is wrong with one file of assets/battle3d/models/arms.
// `lord` is his own .glb and `hide` his list from arms.json.
export const ARMS_LIMIT={bytes:150*1024,triangles:8000,big:12000,bigOnes:['lord-0-mark','lord-11-vorrak-ironskull','lord-10-granite','lord-14-ollo-stonejaw']};
export function checkArms(file,lord,hide=[]){const bad=[],read=f=>{const b=fs.readFileSync(f);return JSON.parse(b.toString('utf8',20,20+b.readUInt32LE(12)))},id=path.basename(file,'.glb'),j=read(file),nodes=j.nodes||[],bytes=fs.statSync(file).size;
 if(bytes>ARMS_LIMIT.bytes)bad.push(Math.round(bytes/1024)+' KB (limit 150)');if(j.images?.length)bad.push('has picture textures');if(j.skins?.length||j.animations?.length)bad.push('has a skeleton or clips');
 const roots=(j.scenes?.[j.scene??0]?.nodes||[]).map(i=>nodes[i]);if(!roots.length)bad.push('is empty');
 for(const r of roots){if(!['RightHand','LeftHand','LeftForeArm'].includes(r.name))bad.push('has a loose node "'+r.name+'"');if(r.mesh!=null||!r.children?.length)bad.push(r.name+' has nothing under it');if(r.matrix||[...(r.translation||[]),...(r.rotation||[]).slice(0,3)].some(v=>Math.abs(v)>1e-6)||(r.scale||[]).some(v=>Math.abs(v-1)>1e-6))bad.push(r.name+' is moved, turned or scaled')}
 let tri=0;for(const n of nodes)if(n.mesh!=null)for(const p of j.meshes[n.mesh].primitives)tri+=j.accessors[p.indices??p.attributes.POSITION].count/3;const most=ARMS_LIMIT.bigOnes.includes(id)?ARMS_LIMIT.big:ARMS_LIMIT.triangles;if(tri>most)bad.push(Math.round(tri)+' triangles (limit '+most+')');
 if((j.materials||[]).some(m=>/^House/.test(m.name||'')))bad.push('has a House material');
 const names=new Set(read(lord).nodes.map(n=>n.name));if(!hide.length&&!/granite|ollo-stonejaw/.test(id))bad.push('hides nothing of the first weapon in arms.json');for(const n of hide)if(!names.has(n))bad.push('hides "'+n+'", which his figure does not have');return bad}
// Visual ticket 4: seven decorative castle/victory scenery models, all strict per-file ceilings.
export const VICTORY_PROP_LIMITS=Object.freeze({
 'victory-standard':[9000,250000], 'captured-arms':[14000,350000],
 'war-drum':[5000,120000], 'war-horn':[4000,100000],
 'wall-banner':[2500,80000], 'rubble-1':[4000,120000], 'rubble-2':[4000,120000]
});
// Gear ticket 2: measured from the seven unchanged ordinary models at 8402e7d.
// Each budget includes every mesh instance in all three tiers and both new outfits.
export const GEAR_BASE=Object.freeze({
 swordsman:[375472,38044,'Arming sword polished blade'],
 spearman:[379264,38964,'Spear broad silver leaf'],
 archer:[459720,31968,'Bow game prop'],
 cavalry:[827364,82486,'Mounted lance silver blade'],
 mage:[380564,25312,'Mage visual staff shaft'],
 axeman:[463648,35272,'Broad bearded axe head'],
 maceman:[511964,38976,'Mace steel core']
});
export function checkTroopGear(j,name,bytes,tri){
 const base=GEAR_BASE[name];if(!base)return [];
 let bad=[],nodes=j.nodes||[],roots=j.scenes?.[j.scene??0]?.nodes||[];
 if(bytes>base[0]+600000)bad.push('gear file adds '+(bytes-base[0])+' bytes (limit 600000)');
 if(tri>base[1]+20000)bad.push('gear adds '+(tri-base[1])+' triangles (limit 20000)');
 // Match the actual picture maker: a hidden ancestor also hides all its children.
 const tag=n=>/^(No)?Gear([AB])?(?![a-z])/.exec(n||'');
 function visible(gear,tier){
  const result=[];function walk(i,on,hand,piece,visited){
   if(visited.has(i)||!nodes[i])return;let n=nodes[i],m=tag(n.name),t=/^Tier(\d)/.exec(n.name||'');
   if(t)on=on&&Number(t[1])===tier;
   if(m){let chosen=!!gear&&(!m[2]||m[2]===gear);on=on&&(m[1]?!chosen:chosen);if(!m[1])piece=m[2]||''}
   if(n.name==='RightHand')hand=true;
   if(n.mesh!=null&&on&&j.meshes?.[n.mesh]?.primitives?.some(p=>j.accessors?.[p.indices??p.attributes?.POSITION]?.count>=3))result.push({n,hand,piece});
   const next=new Set(visited);next.add(i);for(let k of n.children||[])walk(k,on,hand,piece,next);
  }for(let i of roots)walk(i,true,false,'',new Set());return result;
 }
 const hasWeapon=items=>items.some(({n,hand})=>hand&&(n.name||'').replace(/^NoGear[AB]? /,'')===base[2]);
 for(let tier of [0,1,2]){
  let plain=visible(null,tier),a=visible('A',tier),b=visible('B',tier);
  if(!hasWeapon(plain))bad.push('plain tier '+tier+' must retain the original weapon on RightHand');
  if(!a.some(x=>x.piece==='A'))bad.push('tier '+tier+' has no visible GearA mesh');
  if(!b.some(x=>x.piece==='B'))bad.push('tier '+tier+' has no visible GearB mesh');
  if(plain.some(x=>x.piece)||a.some(x=>x.piece==='B')||b.some(x=>x.piece==='A'))bad.push('gear visibility overlaps in tier '+tier);
 }
 return bad;
}
// Visual ticket 6: added head variants measured from the exact post-gear source models.
// These are separate limits; the existing rig, tier, texture and gear checks still apply.
export const HEAD_BASE=Object.freeze({
 swordsman:[422628,40762,'Generic sculpted head'],
 spearman:[396756,39232,'Generic sculpted head'],
 archer:[577128,38372,'head'],
 cavalry:[1160220,95624,'Generic sculpted head'],
 mage:[498284,30508,'head'],
 axeman:[532204,37104,'Original stylized anatomical cranial sculpt'],
 maceman:[580340,41148,'Original stylized anatomical cranial sculpt']
});
export function checkTroopHeads(j,name,bytes,tri){
 const base=HEAD_BASE[name];if(!base)return [];
 let bad=[],nodes=j.nodes||[],roots=j.scenes?.[j.scene??0]?.nodes||[],parents=new Map(nodes.flatMap((o,i)=>(o.children||[]).map(c=>[c,i])));
 if(bytes>base[0]+250000)bad.push('head variants add '+(bytes-base[0])+' bytes (limit 250000)');
 if(tri>base[1]+6000)bad.push('head variants add '+(tri-base[1])+' triangles (limit 6000)');
 const mark=n=>/^(?:Tier([012]) )?Look([0123])(?: |$)/.exec(n||'');
 const beneath=(i,bone)=>{let seen=new Set();while(parents.has(i)&&!seen.has(i)){seen.add(i);i=parents.get(i);if(nodes[i]?.name===bone)return true}return false};
 let used=new Set(),visit=i=>{if(used.has(i)||!nodes[i])return;used.add(i);for(let k of nodes[i].children||[])visit(k)};for(let i of roots)visit(i);
 let meshes=[];
 for(let [i,n] of nodes.entries()){
  let label=n.name||'',m=mark(label),isHead=beneath(i,'Head'),isNeck=beneath(i,'neck');
  if(/^(?:No)?Gear[AB]?(?![a-z])/.test(label)&&/\bLook[0-3]\b/.test(label))bad.push('gear cannot carry a Look tag: '+label);
  if(/\bLook[0-9]\b/.test(label)&&!m)bad.push('invalid Look tag order: '+label);
  if(n.mesh==null)continue;
  if(isHead&&!m)bad.push('untagged Head mesh: '+label);
  if(!m)continue;
  if(!isHead&&!isNeck)bad.push('Look mesh must follow the shared Head or neck: '+label);
  if(!used.has(i)||!j.meshes?.[n.mesh]?.primitives?.some(p=>j.accessors?.[p.indices??p.attributes?.POSITION]?.count>=3)){bad.push('empty or unreachable Look mesh: '+label);continue}
  meshes.push({tier:m[1]==null?null:+m[1],look:+m[2],label:label.slice(m[0].length),head:isHead,mesh:n.mesh});
 }
 // Require the complete core, and visible headwear in every tier and look; original mage
 // hood and archer cloth hood span their tiers just as they did before gear.
 const cores=new Set();
 for(let look=0;look<4;look++)for(let tier=0;tier<3;tier++){
  let visible=meshes.filter(m=>m.look===look&&(m.tier==null||m.tier===tier)&&m.head);
  let core=visible.find(m=>m.tier==null&&(look===0?m.label.trim()===base[2]:/\b(?:face|complete sculpted head)\b/i.test(m.label)&&!/^.*(?:headwear|helmet|hood|hat)/i.test(m.label)));
  if(!core)bad.push('Tier'+tier+' Look'+look+' lacks a complete head core');else if(tier===0)cores.add(core.mesh);
  let hat=visible.some(m=>m.tier===tier)||look===0&&(name==='archer'||name==='mage')&&visible.some(m=>m.tier==null&&/hood/i.test(m.label));
  if(!hat)bad.push('Tier'+tier+' Look'+look+' lacks headwear');
 }
 if(cores.size!==4)bad.push('the four looks must have distinct complete head meshes');
 return bad;
}
// Rank ticket 2: exact post-head/gear source models (ranks 60ce245).
// Strip only appended Vet records and compare both original JSON and compressed
// BIN prefix. This makes the existing gear/head growth budgets independent of
// rank armor, and proves that hidden Vet leaves the original model intact.
export const VET_BASE=Object.freeze({
 swordsman:{"bytes":530932,"tri":46190,"counts":{"nodes":223,"meshes":162,"materials":28,"accessors":503,"bufferViews":384},"bin":323288,"buffer":323288,"jsonHash":"6bbeb8afe61e0b03580792c417f7e58e7b22cded9690c79a68b72b1ca5be11b4","binHash":"6c7831a1fb37423f5b3155ac4b0e562cb45b9a113e089a93c2bf8cc9bac06df2"},
 spearman:{"bytes":504664,"tri":44640,"counts":{"nodes":205,"meshes":147,"materials":29,"accessors":476,"bufferViews":354},"bin":311344,"buffer":311344,"jsonHash":"9378b31fdeb7ad1ce75af16a4e8759543b48d68b7765106e88e407c8db985c01","binHash":"0a2bae74748e1afc383770ab03a181b2e385caf6cbbfe5ecb8f6e782e5d77dd1"},
 archer:{"bytes":751144,"tri":44331,"counts":{"nodes":138,"meshes":107,"materials":57,"accessors":562,"bufferViews":450},"bin":522116,"buffer":522116,"jsonHash":"2860d68b4fc21c32707319b89e920cd5beae062427b7f299ab8f141672db5052","binHash":"59d186fd5e309379e2f5cddeb65e8d9e2ec475e6246d3ead74fb25ccf18ac056"},
 cavalry:{"bytes":1321064,"tri":101456,"counts":{"nodes":301,"meshes":230,"materials":49,"accessors":954,"bufferViews":667},"bin":994204,"buffer":994204,"jsonHash":"d831f0ef04bb20ae4ce03f88d6f34e5e1153ff5abd6b2ff598b999d54d9dd74a","binHash":"dec5dd5e4dd724294f343bdc98eddbdcf72eee71f92b1510ffab5f0214c0d98f"},
 mage:{"bytes":667160,"tri":36264,"counts":{"nodes":127,"meshes":98,"materials":56,"accessors":528,"bufferViews":418},"bin":452512,"buffer":452512,"jsonHash":"0fa64169fbbb9cb98c8aa7e5402cdee23b503cc1493ba7a1c250a22e9892ba3e","binHash":"8c9c55b3ad6551975fd94977e75db9506c2e134b30ac7f3c65d457e21ddadb28"},
 axeman:{"bytes":703716,"tri":42892,"counts":{"nodes":199,"meshes":165,"materials":42,"accessors":700,"bufferViews":556},"bin":435584,"buffer":435584,"jsonHash":"ef3d0554c5ea77d6c9841e977c479884e6b412856f4502028fc36c00a4a77c41","binHash":"967ace2fb138b718d94aec89a66539202baa81091cde39f55d40e27959d39b4e"},
 maceman:{"bytes":751884,"tri":46936,"counts":{"nodes":210,"meshes":173,"materials":43,"accessors":735,"bufferViews":580},"bin":470776,"buffer":470776,"jsonHash":"a0db627d61b109c80c2aaf233b7ba601008d024e74ab5c4b993d2ce99cfab705","binHash":"62b081b80c715e094a7de40bd8cf41d11c4d290cd04375b619c9f5a86b9e786f"},
});
// Rank ticket 10a: explicit upgraded type requirements. Unlisted types retain ticket 2 guard.
const REFINED_VET=Object.freeze({
 swordsman:{head:/helmet /,headCount:1,gearCount:{NoGearB:1,GearB:1},headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'42adbd56bb5264c8cf542d8c9d49a03c70ec0e0cd31d10db021ee37718903863',gear:{NoGearB:['HouseStone',/polished.*steel/i,/gold.*trim/i],GearB:['HouseStone',/polished.*steel/i,/gold.*trim/i]}},
 spearman:{head:/helmet /,headCount:1,gearCount:{NoGearB:1,NoGear:1,GearA:1,GearB:1},headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'42adbd56bb5264c8cf542d8c9d49a03c70ec0e0cd31d10db021ee37718903863',gear:{NoGearB:[/gold.*trim/i],NoGear:['HouseTassel',/polished.*steel/i,/gold.*trim/i],GearA:['HouseTassel',/polished.*steel/i,/gold.*trim/i],GearB:['HouseTassel',/polished.*steel/i,/gold.*trim/i]}},
 archer:{head:/helmet /,headCount:1,extraHeads:{'0:1':[['helmet retained hood','HouseHood'],['helmet natural hair at nape','Look1 natural hair']],'1:1':[['helmet natural hair at nape','Look1 natural hair']],'2:1':[['helmet natural hair at nape','Look1 natural hair']],'1:3':[['helmet retained mail coif','Original dark woven mail coif']]},headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'941c85370dddf4e749a36f35be9f3e3c55fdd51e686d8aaa35f6e21b3f27b554',gearCount:{Vet:1,NoGearB:1,NoGear:1,GearB:2},gear:{Vet:[/dark polished bow wood/i,/gold.*trim/i],NoGearB:[/gold.*trim/i],NoGear:['HouseCrest'],GearB:['HouseCrest',/gold.*trim/i]}},
 cavalry:{head:/helmet /,headCount:1,headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'67e7b55fcdb643db3b4bb1e5b09b19c1a9e39080eda10f07607c432f01ed24a5',gearCount:{NoGearA:1,GearA:1,NoGearB:1},gear:{NoGearA:['HousePennon',/polished.*steel/i,/gold.*trim/i],GearA:['HousePennon',/polished.*steel/i,/gold.*trim/i],NoGearB:[/polished.*steel/i,/gold.*trim/i]}},
 axeman:{head:/helmet |^fitted rear mail neck curtain$/,headCount:2,neckCurtain:true,headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'3ec982581bce8c93bf965fa3159ac849cf5218ed6fb73e2f3cbf3890d1d2e8b2',gearCount:{NoGearB:1,GearA:3,GearB:1},gear:{NoGearB:['HouseCrest',/polished.*steel/i,/gold.*trim/i],GearA:[/polished.*steel/i,/gold.*trim/i],GearB:['HouseCrest',/polished.*steel/i,/gold.*trim/i]}},
 maceman:{head:/helmet |^fitted rear mail neck curtain$/,headCount:2,neckCurtain:true,headMats:['HouseCrest',/polished.*steel/i,/gold.*trim/i],retained:'03cb295c638c436bd45bb8b03f4b994675b4a07c3bdd0f3964540821857b4bd4',gearCount:{NoGear:1,GearA:1,GearB:1},gear:{NoGear:['HouseStone',/polished.*steel/i,/gold.*trim/i],GearA:['HouseCrest',/polished.*steel/i,/gold.*trim/i],GearB:['HouseStone',/polished.*steel/i,/gold.*trim/i]}},
 mage:{head:/circlet /,headCount:1,extraHeads:{'0:2':[['circlet retained original wide hat','HouseHood']],'1:2':[['circlet retained original wide hat','Dark oiled belt and boot leather']],'2:2':[['circlet retained original wide hat','HouseHood']]},headMats:['HouseStone',/gold.*trim/i],retained:'d5280034ea0798c213579eebb6fecae85cfa6c4c5b29fd56641a0d155f4f8149',gearCount:{Vet:1,NoGear:1,GearA:1,GearB:1},gear:{Vet:[/gold.*trim/i],NoGear:[/gold.*trim/i,/bright pale crystal/i],GearA:[/gold.*trim/i,/bright storm blue crystal/i],GearB:['HouseStone',/gold.*trim/i,/bright pale crystal/i]}}
});
// Battle looks L4: the rider's second moves are animation-only additions. Restore the
// exact pre-L4 model only after proving every original JSON field and compressed byte
// is unchanged, so the existing Head/Gear/Vet budgets still check the same source.
const CAVALRY_MOVE_BASE={bytes:1500216,moves:17440,bin:1100664,fallback:1428012,accessors:1218,views:931,
 jsonHash:'7e25f9d30ec5388f011cf4d6585aefb2e35ef49ed38d46ef1e69860ab9e8d04a',
 binHash:'c22ecdea349328cc613b263425de389600030f533121d380d07a4c0d47115b80'};
export function checkCavalryMoves(j,bytes,bin){
 const b=CAVALRY_MOVE_BASE,bad=[],hash=v=>createHash('sha256').update(v).digest('hex'),same=(a,c)=>JSON.stringify(a)===JSON.stringify(c),old=JSON.parse(JSON.stringify(j));
 if(bytes<=b.bytes||bytes>b.bytes+150000)bad.push('second rider moves must add at most 150 KB');
 if(!same(j.animations?.map(a=>a.name),['Idle','Walk','Attack','Hit','Death','Attack2','Death2']))bad.push('cavalry must retain originals and append Attack2 and Death2');
 old.animations=old.animations?.slice(0,5);old.accessors=old.accessors?.slice(0,b.accessors);old.bufferViews=old.bufferViews?.slice(0,b.views);old.buffers[0].byteLength=b.bin;old.buffers[1].byteLength=b.fallback;
 if(hash(JSON.stringify(old))!==b.jsonHash||bin.length<b.bin||hash(bin.subarray(0,b.bin))!==b.binHash)bad.push('second rider moves changed existing geometry, clips or compressed bytes');
 const used=new Set();
 for(const [first,second,changed,hips] of [['Attack','Attack2',['Spine02','Head','RightArm','RightForeArm','RightHand'],false],['Death','Death2',['Hips','Spine02'],true]]){
  let a=j.animations?.find(x=>x.name===first),c=j.animations?.find(x=>x.name===second);if(!a||!c)continue;
  if(c.channels.length!==a.channels.length+(hips?1:0)||c.samplers.length!==a.samplers.length+(hips?1:0))bad.push(second+' changes the track layout');
  for(let i=0;i<c.channels.length;i++){let ch=c.channels[i],target=ch.target,node=j.nodes[target.node]?.name,sampler=c.samplers[ch.sampler],p=a.channels[i],src=p&&a.samplers[p.sampler],input=j.accessors[sampler?.input],out=j.accessors[sampler?.output],view=j.bufferViews[out?.bufferView],ext=view?.extensions?.EXT_meshopt_compression,baseInput=j.accessors[a.samplers[0].input],allowed=target.path==='rotation'&&changed.includes(node)||hips&&target.path==='translation'&&node==='Hips';
   if(p&&!same(ch,p)||!p&&!(hips&&target.path==='translation'&&node==='Hips'))bad.push(second+' has a changed channel: '+node);
   if(!same(input?.min,baseInput?.min)||!same(input?.max,baseInput?.max)||input?.count!==baseInput?.count||sampler?.interpolation!=='LINEAR')bad.push(second+' has wrong duration/timing for '+node);
   if(!allowed){if(!same(sampler,src))bad.push(second+' changed the old track for '+node);continue}
   if(sampler?.output<b.accessors||!out||out.count!==input?.count||out.type!==(target.path==='rotation'?'VEC4':'VEC3')||out.componentType!==5126||out.bufferView<b.views||!ext||ext.buffer!==0||ext.byteOffset<b.bin||ext.byteOffset+ext.byteLength>bin.length||ext.mode!=='ATTRIBUTES'||ext.count!==out.count||ext.byteStride!==(target.path==='rotation'?16:12))bad.push(second+' invalid new compressed rider track: '+node);
   used.add(sampler?.output);
  }
 }
 if(j.accessors.length!==b.accessors+used.size||j.bufferViews.length!==b.views+used.size||used.size!==8)bad.push('only the eight new rider tracks may be appended');
 return {bad,original:old};
}
export function checkTroopVet(j,name,bytes,tri,bin){
 if(name==='cavalry'&&j.animations?.some(a=>a.name==='Attack2'||a.name==='Death2')){
  // The older rules still say what they find in the rest of the model, whatever else is wrong with it.
  const x=checkCavalryMoves(j,bytes,bin),q=checkTroopVet(x.original,name,bytes===CAVALRY_MOVE_BASE.bytes+CAVALRY_MOVE_BASE.moves?CAVALRY_MOVE_BASE.bytes:bytes,tri,bin.subarray(0,CAVALRY_MOVE_BASE.bin));return {...q,bad:[...x.bad,...q.bad]};
 }
 const refined=REFINED_VET[name],base=VET_BASE[name],nodes=j.nodes||[],added=nodes.filter(n=>(refined?/^(?:(?:Tier[012](?: Look[0123])?|(?:No)?Gear[AB]?) )?Vet(?: |$)/:/^(?:Tier[012] )?Vet(?: |$)/).test(n.name||''));
 if(!base)return {bad:[],bytes,tri};
 if(!added.length)return {bad:['named troop armor missing all Vet parts'],bytes,tri};
 const bad=[],hash=b=>createHash('sha256').update(b).digest('hex'),count=base.counts.nodes,original=JSON.parse(JSON.stringify(j));
 if(bytes-base.bytes>220000)bad.push('named armor adds '+(bytes-base.bytes)+' bytes (limit 220000)');
 if(tri-base.tri>6000)bad.push('named armor adds '+(tri-base.tri)+' triangles (limit 6000)');
 if(bytes<base.bytes||tri<base.tri)bad.push('named armor cannot remove existing data');
 for(let k of Object.keys(base.counts)){if((j[k]||[]).length<base.counts[k])bad.push('named armor removed original '+k);original[k]=(original[k]||[]).slice(0,base.counts[k])}
 for(let n of original.nodes)if(n.children)n.children=n.children.filter(i=>i<count);
 original.buffers[0].byteLength=base.buffer;
 if(hash(JSON.stringify(original))!==base.jsonHash||bin.length<base.bin||hash(bin.subarray(0,base.bin))!==base.binHash)bad.push('named armor changed original model data instead of appending');
 let reachable=new Set(),visit=i=>{if(reachable.has(i)||!nodes[i])return;reachable.add(i);for(let c of nodes[i].children||[])visit(c)};for(let i of j.scenes?.[j.scene??0]?.nodes||[])visit(i);
 const parents=new Map(nodes.flatMap((n,i)=>(n.children||[]).map(c=>[c,i])));
 let seen=[],newTri=0;
 for(let i=count;i<nodes.length;i++){
  let n=nodes[i],m=/^Tier([012]) Vet (.+)$/.exec(n.name||''),helmet=refined&&/^Tier([012]) Look([0123]) Vet (.+)$/.exec(n.name||''),weapon=refined&&/^(?:(NoGear[AB]?|Gear[AB]) )?Vet (.+)$/.exec(n.name||'');
  if(helmet&&!refined.head.test(helmet[3]))bad.push('invalid named head piece: '+n.name);
  if(weapon&&!Object.hasOwn(refined.gear,weapon[1]||'Vet'))bad.push('unexpected named weapon gear: '+n.name);
  if((!m&&!helmet&&!weapon)||!reachable.has(i))bad.push('every added armor node must be a reachable Vet part: '+n.name);
  if(!m&&!helmet&&!weapon)continue;
  let at=i,anc=new Set(),ancestry=[];while(parents.has(at)&&!anc.has(at)){anc.add(at);at=parents.get(at);ancestry.push(nodes[at]?.name)}
  if(helmet?!ancestry.includes('Head'):ancestry.includes('Head'))bad.push('named helmet must attach to Head; no other named armor may attach there: '+n.name);
  if(weapon){const quiver=name==='archer'&&/^quiver (?:gold band|house fletching)$/.test(weapon[2]),spare=name==='axeman'&&weapon[1]==='GearA'&&/^finer Spare axe [123] decorative head$/.test(weapon[2]),horse=name==='cavalry'&&weapon[1]==='NoGearB'&&/^horse brow gold-edged silver plate$/.test(weapon[2]);let wanted=quiver?'Spine01':spare?(/axe 3/.test(weapon[2])?'Spine01':'Spine02'):horse?'HorseHead':'RightHand';if(!ancestry.includes(wanted))bad.push('named virtual weapon or ornament must use its original bone: '+n.name);}
  if(n.mesh==null)continue;
  if(n.mesh<base.counts.meshes)bad.push('named armor cannot relabel an original mesh: '+n.name);
  let ps=j.meshes?.[n.mesh]?.primitives||[],t=ps.reduce((v,p)=>v+(j.accessors[p.indices??p.attributes?.POSITION]?.count||0)/3,0);newTri+=t;
  if(!t)bad.push('empty named armor part: '+n.name);
  seen.push({tier:m?+m[1]:helmet?+helmet[1]:null,look:helmet?+helmet[2]:null,gear:weapon?(weapon[1]||'Vet'):null,label:m?m[2]:helmet?helmet[3]:weapon[2],ps});
 }
 if(added.length!==nodes.length-count||newTri!==tri-base.tri)bad.push('named armor growth must consist entirely of new Vet meshes');
 for(let tier=0;tier<3;tier++){
  const parts=seen.filter(x=>x.tier===tier),has=re=>parts.some(x=>re.test(x.label));
  if(!refined&&!has(/pauldron|shoulder|mantle/i))bad.push('Tier'+tier+' Vet needs gilded shoulders');
  if(refined){
   if(has(/pauldron|shoulder|mantle/i))bad.push('named troop must retain ordinary shoulders');
   for(let look=0;look<4;look++){const hel=parts.filter(x=>x.look===look),mat=hel.flatMap(x=>x.ps).map(p=>j.materials[p.material]?.name||'');let extra=refined.extraHeads?.[tier+':'+look]||[];if(hel.length!==refined.headCount+extra.length||!extra.every(([label,material])=>hel.some(x=>x.label===label&&x.ps.some(p=>j.materials[p.material]?.name===material)))||refined.neckCurtain&&!hel.some(x=>x.label==='fitted rear mail neck curtain'&&x.ps.some(p=>j.materials[p.material]?.name==='Medium gray linked mail'))||!refined.headMats.every(req=>mat.some(v=>typeof req==='string'?v===req:req.test(v))))bad.push('Tier'+tier+' Look'+look+' Vet needs fitted named headgear and required materials');}
  }
  if(!has(/collar|gorget/i))bad.push('Tier'+tier+' Vet needs a gilded collar');
  if(!has(/laurel/i))bad.push('Tier'+tier+' Vet needs chest laurel');
  if(!has(/bracer/i)||!has(/buckle/i))bad.push('Tier'+tier+' Vet needs gilded bracers and buckle');
  let cape=parts.filter(x=>/cape/i.test(x.label)).flatMap(x=>x.ps).map(p=>j.materials?.[p.material]?.name||'');
  if(!cape.includes('HouseCape')||!cape.some(x=>!/^House/.test(x)&&/gold|hem|gilt/i.test(x)))bad.push('Tier'+tier+' Vet needs HouseCape and a separate pale gold hem');
 }

 if(refined){
  for(let [gear,reqs] of Object.entries(refined.gear)){let w=seen.filter(x=>x.gear===gear),mat=w.flatMap(x=>x.ps).map(p=>j.materials[p.material]?.name||'');if(w.length!==refined.gearCount[gear]||!reqs.every(req=>mat.some(v=>typeof req==='string'?v===req:req.test(v))))bad.push(gear+' Vet needs a finer virtual weapon with required materials');}
  // The 24 retained rank ornaments are exactly those approved in ticket 2. Hash
  // raw geometry/accessor data + materials without remapped buffer and mesh indices.
  const retained=createHash('sha256'),append=o=>retained.update(JSON.stringify(o));
  for(const [i,n] of nodes.entries())if(/^Tier[012] Vet /.test(n.name||'')&&!/pauldron/.test(n.name)){
   const {mesh,...part}=n;append([part,nodes[parents.get(i)]?.name]);
   for(const p of j.meshes[mesh]?.primitives||[]){append([p.mode,j.materials[p.material]]);for(const [k,a] of Object.entries({...p.attributes,indices:p.indices})){const {bufferView,...acc}=j.accessors[a],v=j.bufferViews[bufferView];append([k,acc]);retained.update(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));}}
  }
  if(retained.digest('hex')!==refined.retained)bad.push(name+' changed retained cape, collar, laurel, bracers or buckle');
 }
 // The exact source hash is what entitles the candidate to independent budgets.
 // If anything else changed, leave the prior full checks in force as well.
 return {bad,bytes:bad.length?bytes:base.bytes,tri:bad.length?tri:base.tri};
}
// Rank ticket 3: the fifteen fixed-colour special units measured before any Vet parts
// at ba193a0. These independently preserve the whole original mesh, animation, skin and colour.
export const SPECIAL_VET_BASE=Object.freeze({
 "ashborne":{"bytes":410680,"tri":33142,"counts":{"nodes":154,"meshes":118,"materials":23,"accessors":397,"bufferViews":266},"bin":245436,"buffer":245436,"jsonHash":"7f7013309c1742720d3c9d7c7e87355d690d89bb30842580886ba0a4c4842f9e","binHash":"acaf8bdecb7e24eff2a11e51582bdbc8bd1ad41ff6d63ace99be386b97a7e04d"},
 "char":{"bytes":431636,"tri":29768,"counts":{"nodes":100,"meshes":70,"materials":25,"accessors":416,"bufferViews":272},"bin":278472,"buffer":278472,"jsonHash":"cecb2751f696bd025d0c0fdfc2b1ac0ecf523c3298cad16e575628bc49794239","binHash":"cda25740fb1820d402fe1c02bc5ccf9dff4545dbf02b18fa2cd1832d9e923d89"},
 "crimson":{"bytes":965408,"tri":100142,"counts":{"nodes":191,"meshes":140,"materials":41,"accessors":619,"bufferViews":324},"bin":737900,"buffer":737900,"jsonHash":"2d46369714e00cb1932f73a302103131f2e9ffc6556c9eec9d02ed029b39e491","binHash":"f45a055c0c5b271a9861791007f374ac5574fb7c63b12cecb9c30dcb95bdab75"},
 "crown":{"bytes":510740,"tri":41775,"counts":{"nodes":142,"meshes":98,"materials":22,"accessors":348,"bufferViews":223},"bin":367552,"buffer":367552,"jsonHash":"d89c15520decea53274da1cb703b38a7be0b31385bec7fdf54421cd6fe3a4051","binHash":"6e1a0e6cb1c37f308c3e68fb375a0384b6ca470975b7ced4e5af8c6877070560"},
 "dragon":{"bytes":493352,"tri":36694,"counts":{"nodes":112,"meshes":83,"materials":23,"accessors":380,"bufferViews":264},"bin":346364,"buffer":346362,"jsonHash":"ce7fb39f4c59b671361002af1838d1a5bf4a75fc9879c8e6902dec94a5a87f88","binHash":"56d19a9a28686f2061387bbbafe1bd1fedc42d52a77b78fffdba4783d573a804"},
 "frost":{"bytes":723428,"tri":79548,"counts":{"nodes":139,"meshes":103,"materials":27,"accessors":367,"bufferViews":238},"bin":572548,"buffer":572548,"jsonHash":"708829ec77cce7a4032f955f9981ddd7a8fa7b6cab42d039c36fc6a70a18a030","binHash":"4180b2bb8f020f1e96da675a09a785fa3e2c08b26bd0f1bbeceecbfb254563c9"},
 "metal":{"bytes":763048,"tri":75172,"counts":{"nodes":111,"meshes":82,"materials":24,"accessors":460,"bufferViews":307},"bin":593212,"buffer":593212,"jsonHash":"43a90b0f4664413e7d0f18244fa8936e42e2c030d2bee7d2fe372ca345925acc","binHash":"07700aebfe48bc1b7318f70a01bf540f94f8a7774e26718210400dbc19c259a3"},
 "moon":{"bytes":428356,"tri":28224,"counts":{"nodes":108,"meshes":79,"materials":22,"accessors":363,"bufferViews":252},"bin":287692,"buffer":287690,"jsonHash":"da9675b737bcf2474d6fef404fc855d47715a6d296c3adea5603810a4bb3100c","binHash":"80cf3b074a40134f57befe9c33826623fab2aee401af969d5ea281b500b1c16f"},
 "raven":{"bytes":376128,"tri":23993,"counts":{"nodes":103,"meshes":74,"materials":24,"accessors":358,"bufferViews":248},"bin":237524,"buffer":237524,"jsonHash":"05576f10d02a86439f7edda325e04db74d0edf1d4fa2a423a0ea8723ab4a414a","binHash":"b773dd82a1cf174f9cb2dd1cfcfa00947b49759456ac96d99a49283a2924d70c"},
 "shade":{"bytes":326388,"tri":23104,"counts":{"nodes":81,"meshes":48,"materials":24,"accessors":353,"bufferViews":207},"bin":201492,"buffer":201492,"jsonHash":"864ec8225ceaf4b16148a00df4a7f588586a6ef8296b4f88be17bac483080e99","binHash":"bd7511a40f10b0229039ef5c20a4a98c02fc773ee1139b1e750d7f89d494feca"},
 "stone":{"bytes":390796,"tri":22490,"counts":{"nodes":113,"meshes":84,"materials":25,"accessors":362,"bufferViews":251},"bin":248300,"buffer":248298,"jsonHash":"cd5a65e8f828497acd9acc05af559649f40b79fe387d5315e69a6990cdaca53b","binHash":"35b9317e5bf0fb0eb5b536da338cff6bad253820d29ad5a01d7b08d4602ef901"},
 "sun":{"bytes":1045564,"tri":97826,"counts":{"nodes":237,"meshes":182,"materials":40,"accessors":743,"bufferViews":425},"bin":765592,"buffer":765592,"jsonHash":"475d437850d84eac635406308db9275eaa6df61b11b54e350478a17c908d4601","binHash":"008e7f7e3c77b736a682dcdf4c39491e945e1a163c2af3f0b31ed28bdc81b79e"},
 "thorn":{"bytes":381184,"tri":23392,"counts":{"nodes":109,"meshes":80,"materials":24,"accessors":372,"bufferViews":259},"bin":237564,"buffer":237562,"jsonHash":"ad1e27fec8f119a2acccd444b0ac02e086b858d389d28fe88bf5a9568a6c2c59","binHash":"85b3f798041d5ad40ce9c1191326e8462b187c458944ce9ecd25c399b02ecb7c"},
 "vein":{"bytes":422912,"tri":27658,"counts":{"nodes":114,"meshes":85,"materials":22,"accessors":382,"bufferViews":269},"bin":273820,"buffer":273818,"jsonHash":"1f23d0257cc9e658726e34e24194963ee3e3a356aedc3d9d093947896cd63558","binHash":"988d601903cd75037755d951e48cd286b2f0e53a2c8c240f4d9a5063c44dc3a6"},
 "wolf":{"bytes":655740,"tri":60574,"counts":{"nodes":94,"meshes":65,"materials":32,"accessors":407,"bufferViews":258},"bin":507632,"buffer":507632,"jsonHash":"c5630691aad6075cd795e18c276a068b671de2dd282d228528e90a0b526d0790","binHash":"ae463fa455f032d840e119026fa3af5c515cd5a595f7c40e98b17adab0eb40f6"},
});
// Rank ticket 10c: each fixed-colour unit retains its exact previously approved
// non-shoulder overlays and uses reachable, class-specific head and visual prop additions.
const REFINED_SPECIAL=Object.freeze({
 "metal":{
  "retained":"bc1e02638ead18a7b828e8b30162d079b2daed9183985a1207953149827cfc2d",
  "head":6,
  "weapon":4,
  "dual":false
 },
 "crimson":{
  "retained":"04935b836f6f6804d108e4cefc5580c37456b3a2345174483718bdb62c552f5a",
  "head":8,
  "weapon":2,
  "dual":false
 },
 "raven":{
  "retained":"dbed681a815f85823b0fecb28fbbc3a1c7f49cd7af9774cb1e65dd38cc72129e",
  "head":5,
  "weapon":3,
  "dual":false
 },
 "frost":{
  "retained":"491063cd649fd3f9dc2e53a74d61d999b6986f6dd7b0d3ba2986aeb2a9392e15",
  "head":5,
  "weapon":3,
  "dual":false
 },
 "thorn":{
  "retained":"a53d788e9992e54783cb529c9d9622d645a96813b445ad1fb42ecf80e645f1c6",
  "head":2,
  "weapon":3,
  "dual":false
 },
 "sun":{
  "retained":"3a42ce685ad9a527a6a128b1846c0dd235bda327fbcb600503e67968effbcc25",
  "head":8,
  "weapon":3,
  "dual":false
 },
 "dragon":{
  "retained":"644d362aa2163755ec98cf207b5f31d894c903737b5316b9a7ecd19e61645e0e",
  "head":4,
  "weapon":4,
  "dual":false
 },
 "moon":{
  "retained":"00a4e3407303e182db028ad206058e7df29bb6c3a76f3f57f0ec6034e82abf55",
  "head":4,
  "weapon":4,
  "dual":false
 },
 "wolf":{
  "retained":"e8d7ee23c44fbe6c7076d5c1458ea459a206e6479eb6e325d93fe81e03cd49b1",
  "head":2,
  "weapon":6,
  "dual":true
 },
 "crown":{
  "retained":"869a4a2d1de52b7136b643d2a706f2f46b988d0505ff9dac037b25c222a1b50a",
  "head":9,
  "weapon":4,
  "dual":false
 },
 "stone":{
  "retained":"8b80355a1cdf048c104270d5ea842a56943e76bed4ef809e74d1e114445713b3",
  "head":1,
  "weapon":1,
  "dual":false
 },
 "char":{
  "retained":"5571a5ba34d97e52a43700a5f65170b50b956a7869f82430f32454df121ef4f4",
  "head":1,
  "weapon":1,
  "dual":false
 },
 "ashborne":{
  "retained":"86341c3e087971aaf6474d616cd10af3f7d868043ec770ee11424075b46d1838",
  "head":1,
  "weapon":2,
  "dual":true
 },
 "vein":{
  "retained":"877bf9c4319efe366388113d6b31ae2c31fb8d868e481b2dd882ad48c92a990e",
  "head":1,
  "weapon":1,
  "dual":false
 },
 "shade":{
  "retained":"07967ea72b99a880e2455d5d7b29f708c30a2652a45772c39436a925ba092b6d",
  "head":1,
  "weapon":2,
  "dual":true
 }
});
export function checkSpecialVet(j,name,bytes,tri,bin){
 const base=SPECIAL_VET_BASE[name],refined=REFINED_SPECIAL[name],nodes=j.nodes||[];
 if(!base)return [];
 const bad=[],hash=b=>createHash('sha256').update(b).digest('hex'),count=base.counts.nodes,original=JSON.parse(JSON.stringify(j)),added=nodes.filter(n=>/^Vet /.test(n.name||''));
 if(!added.length)bad.push('named house unit armor missing all Vet parts');
 if(bytes-base.bytes>150000)bad.push('named house unit armor adds '+(bytes-base.bytes)+' bytes (limit 150000)');
 if(tri-base.tri>4000)bad.push('named house unit armor adds '+(tri-base.tri)+' triangles (limit 4000)');
 if(bytes<base.bytes||tri<base.tri)bad.push('named house unit armor cannot remove existing data');
 for(let k of Object.keys(base.counts)){if((j[k]||[]).length<base.counts[k])bad.push('named house unit armor removed original '+k);original[k]=(original[k]||[]).slice(0,base.counts[k])}
 for(let n of original.nodes)if(n.children){n.children=n.children.filter(i=>i<count);if(!n.children.length)delete n.children}
 original.buffers[0].byteLength=base.buffer;
 if(hash(JSON.stringify(original))!==base.jsonHash||bin.length<base.bin||hash(bin.subarray(0,base.bin))!==base.binHash)bad.push('named house unit armor changed original model data instead of appending');
 if((j.materials||[]).some(m=>/^House/.test(m.name||'')))bad.push('named house units keep their own fixed colours, not House tint materials');
 let reachable=new Set(),visit=i=>{if(reachable.has(i)||!nodes[i])return;reachable.add(i);for(let c of nodes[i].children||[])visit(c)};for(let i of j.scenes?.[j.scene??0]?.nodes||[])visit(i);
 const parents=new Map(nodes.flatMap((n,i)=>(n.children||[]).map(c=>[c,i])));let seen=[],newTri=0;
 for(let i=count;i<nodes.length;i++){
  let n=nodes[i],m=/^Vet (.+)$/.exec(n.name||'');
  if(!m||!reachable.has(i))bad.push('every added house armor node must be a reachable Vet part: '+n.name);
  if(!m)continue;
  let at=i,anc=new Set(),ancestry=[];while(parents.has(at)&&!anc.has(at)){anc.add(at);at=parents.get(at);ancestry.push(nodes[at]?.name)}
  const helmet=/^helmet /.test(m[1]),weapon=/^weapon /.test(m[1]);
  if(helmet?!ancestry.includes('Head'):ancestry.includes('Head'))bad.push('named helmet must attach to Head; other parts cannot: '+n.name);
  if(weapon&&!ancestry.includes('RightHand')&&!(refined?.dual&&ancestry.includes('LeftHand')))bad.push('named virtual prop must follow original hand bone: '+n.name);
  if(n.mesh==null)continue;
  if(n.mesh<base.counts.meshes)bad.push('named armor cannot relabel an original mesh: '+n.name);
  const ps=j.meshes?.[n.mesh]?.primitives||[],t=ps.reduce((v,p)=>v+(j.accessors[p.indices??p.attributes?.POSITION]?.count||0)/3,0);newTri+=t;
  if(!t)bad.push('empty named armor part: '+n.name);seen.push({label:m[1],ps,ancestry});
 }
 if(added.length!==nodes.length-count||newTri!==tri-base.tri)bad.push('named house unit armor growth must consist entirely of new Vet meshes');
 const has=re=>seen.some(x=>re.test(x.label));
 if(has(/pauldron|shoulder|mantle/i))bad.push('named house unit must retain original shoulders and mantle');
 if(refined){
  const head=seen.filter(x=>/^helmet /.test(x.label)),weapon=seen.filter(x=>/^weapon /.test(x.label)),gold=x=>x.flatMap(y=>y.ps).some(p=>/gold|gilt/i.test(j.materials[p.material]?.name||''));
  if(head.length!==refined.head||!gold(head))bad.push('Vet needs exact finer helmet or hood with gold trim');
  if(weapon.length!==refined.weapon||!gold(weapon))bad.push('Vet needs exact finer decorative weapon with gold trim');
  if(refined.dual&&(!weapon.some(x=>x.ancestry.includes('RightHand'))||!weapon.some(x=>x.ancestry.includes('LeftHand'))))bad.push('Vet dual weapon must cover both original hand props');
  const retained=createHash('sha256'),append=o=>retained.update(JSON.stringify(o));
  for(const [i,n] of nodes.entries())if(/^Vet /.test(n.name||'')&&!/^Vet (?:helmet|weapon) /.test(n.name)&&!/pauldron|shoulder|mantle/i.test(n.name)){
   const {mesh,...part}=n;append([part,nodes[parents.get(i)]?.name]);
   for(const p of j.meshes[mesh]?.primitives||[]){append([p.mode,j.materials[p.material]]);for(const [k,a] of Object.entries({...p.attributes,indices:p.indices})){const {bufferView,...acc}=j.accessors[a],v=j.bufferViews[bufferView];append([k,acc]);retained.update(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));}}
  }
  if(retained.digest('hex')!==refined.retained)bad.push(name+' changed retained fixed-colour cape, collar, laurel, bracers, buckle or saddle fringe');
 }
 if(!has(/collar|gorget/i))bad.push('Vet needs gilded collar');
 if(!has(/laurel/i))bad.push('Vet needs chest laurel');
 if(!has(/bracer/i)||!has(/buckle/i))bad.push('Vet needs gilded bracers and buckle');
 const cape=seen.filter(x=>/cape|cloak/i.test(x.label)).flatMap(x=>x.ps).map(p=>j.materials?.[p.material]?.name||'');
 if(!cape.length||!cape.some(x=>/gold|hem|gilt/i.test(x)))bad.push('Vet needs fixed-colour cape or gilt hem overlay on an existing cloak');
 if(['crimson','sun'].includes(name)&&!has(/saddlecloth|caparison|saddle.*fringe/i))bad.push('mounted Vet needs gilded saddlecloth fringe');
 return bad;
}
function imageSize(b){if(b.toString('latin1',1,4)==='PNG')return [b.readUInt32BE(16),b.readUInt32BE(20)];
 if(b.toString('latin1',8,12)==='WEBP'){let k=b.toString('latin1',12,16);if(k==='VP8X')return [1+b.readUIntLE(24,3),1+b.readUIntLE(27,3)];if(k==='VP8 ')return [b.readUInt16LE(26)&16383,b.readUInt16LE(28)&16383];if(k==='VP8L'){let v=b.readUInt32LE(21);return [1+(v&16383),1+(v>>14&16383)]}}
 if(b[0]===255&&b[1]===216)for(let i=2;i<b.length-9;){if(b[i]!==255){i++;continue}let m=b[i+1];if(m>=192&&m<=207&&![196,200,204].includes(m))return [b.readUInt16BE(i+7),b.readUInt16BE(i+5)];i+=2+b.readUInt16BE(i+2)}return null}
export function checkModel(file){let bad=[],b;try{b=fs.readFileSync(file)}catch{return ['the file cannot be read']}
 if(b.length<20||b.toString('latin1',0,4)!=='glTF')return ['this is not a .glb file'];let n=b.readUInt32LE(12),j;try{j=JSON.parse(b.toString('utf8',20,20+n))}catch{return ['the .glb header is damaged']}let bin=b.subarray(20+n+8);
 let group=path.basename(path.dirname(file)),name=path.basename(file,'.glb');
 if(group==='scenery'&&/^province-(iron|farmland|horses|trade|mountain)$/.test(name)){
  if(j.skins?.length||j.animations?.length)bad.push('province landmarks must be static, with no skeleton');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((v,p)=>v+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0);
  if(!tri||tri>14000)bad.push('province landmark triangles: '+tri+' (limit 14000)');
  if(b.length>350000)bad.push('province landmark bytes: '+b.length+' (limit 350000)');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('province landmarks must use Meshopt');
  if(!(j.materials||[]).some(m=>/^House(?:Banner|Awning)/.test(m.name||'')))bad.push('province landmark needs a neutral owner-tint banner or awning');
  return bad;
 }
 if(group==='scenery'&&['torch','torch-hand','brazier','dropped-arms'].includes(name)){
  if(j.skins?.length||j.animations?.length)bad.push('this prop must be static, with no skeleton or animation');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((v,p)=>v+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0);
  if(!tri||tri>8000)bad.push('prop triangles: '+tri+' (limit 8000)');
  if(b.length>300000)bad.push('prop bytes: '+b.length+' (limit 300000)');
  if(name==='dropped-arms'){if(!(j.materials||[]).some(m=>m.name==='HouseShield'))bad.push('dropped shield needs HouseShield')}
  else if(!(j.materials||[]).some(m=>m.name==='Flame'&&m.emissiveFactor?.some(v=>v>0)))bad.push('the flame needs an emissive material named Flame');
  return bad;
 }
 if(group==='scenery'&&/^(ditch-stakes(?:-b)?|moat-edge(?:-b)?|crossing(?:-half)?|gate-inner-(?:closed|broken))$/.test(name)){
  const ditch=name.startsWith('ditch'),moat=name.startsWith('moat'),crossing=name.startsWith('crossing'),maxTri=ditch?6000:moat?3000:crossing?8000:15000,maxB=ditch?200000:moat?120000:crossing?250000:400000;
  if(j.skins?.length||j.animations?.length)bad.push('defense scenery must be static, with no skeleton');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((v,p)=>v+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0);
  if(!tri||tri>maxTri)bad.push('defense scenery triangles: '+tri+' (limit '+maxTri+')');if(b.length>maxB)bad.push('defense scenery bytes: '+b.length+' (limit '+maxB+')');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('defense scenery must use Meshopt');
  return bad;
 }
 if(group==='scenery'&&['oil-cauldron','gate-gallery','oil-kettle'].includes(name)){
  const cauldron=name==='oil-cauldron',kettle=name==='oil-kettle',maxTri=cauldron?12000:kettle?4000:10000,maxB=kettle?120000:300000;
  if(j.skins?.length)bad.push('the decorative prop must have no skeleton');
  if(!cauldron&&j.animations?.length)bad.push('this decorative prop must be static');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((v,p)=>v+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0);
  if(!tri||tri>maxTri)bad.push('decorative prop triangles: '+tri+' (limit '+maxTri+')');if(b.length>maxB)bad.push('decorative prop bytes: '+b.length+' (limit '+maxB+')');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('the prop must use Meshopt');
  if((cauldron||kettle)&&!(j.materials||[]).some(m=>m.name==='Oil'&&m.emissiveFactor?.some(v=>v>0)))bad.push('the separate oil surface needs a slightly emissive Oil material');
  if(cauldron){let clips=j.animations||[],names=clips.map(a=>a.name),attack=clips.find(a=>a.name==='Attack');
   if(names.length!==2||!['Idle','Attack'].every(c=>names.includes(c)))bad.push('cauldron needs Idle and Attack');
   for(const [node,property] of [['CauldronVisual','rotation'],['OilSurface','scale']]){const c=attack?.channels?.find(x=>x.target.path===property&&j.nodes[x.target.node]?.name===node);if(!c||Math.abs((j.accessors[attack.samplers[c.sampler].input].max?.[0]||0)-1)>.001)bad.push('the one-second visual Attack must animate '+node)}
   if(!(j.materials||[]).some(m=>m.name==='Flame'&&m.emissiveFactor?.some(v=>v>0)))bad.push('the stylized fire needs emissive Flame');
  }
  return bad;
 }
 // Battle Looks L3: the five dark-oak game props have a strict shared scenery budget.
 if(group==='scenery'&&['catapult','ram','scorpion','siege-tower','siege-tower-broken'].includes(name)){
  const meshes=j.meshes||[],nodes=j.nodes||[],materials=j.materials||[],clips=j.animations||[];
  const tri=nodes.reduce((n,o)=>n+(o.mesh==null?0:meshes[o.mesh].primitives.reduce((t,p)=>t+j.accessors[p.indices??p.attributes.POSITION].count/3,0)),0);
  if(!tri||tri>30000)bad.push('battle looks engine triangles: '+tri+' (limit 30000)');
  if(b.length>500000)bad.push('battle looks engine bytes: '+b.length+' (limit 500000)');
  if(j.skins?.length)bad.push('battle looks engine must not have a skeleton');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('battle looks engine must use Meshopt');
  const house=materials.findIndex(m=>m.name==='HouseCloth');
  if(house<0||!nodes.some(n=>n.mesh!=null&&meshes[n.mesh].primitives.some(p=>p.material===house)))bad.push('battle looks engine needs visible HouseCloth');
  const rgb=materials[house]?.pbrMetallicRoughness?.baseColorFactor?.slice(0,3)||[];
  if(rgb.length!==3||Math.min(...rgb)<.25||Math.max(...rgb)-Math.min(...rgb)>.25)bad.push('battle looks engine HouseCloth must be light neutral');
  const durations=name==='siege-tower-broken'?{}:{Idle:name==='siege-tower'?1.4:1.6,Walk:1,Attack:name==='siege-tower'?1:.9};
  if(clips.length!==Object.keys(durations).length||clips.some(a=>!Object.hasOwn(durations,a.name)||Math.abs(Math.max(...a.samplers.map(s=>j.accessors[s.input].max?.[0]||0))-durations[a.name])>.001))bad.push('battle looks engine original clip names and lengths must be retained');
  for(const im of j.images||[]){if(im.uri){bad.push('engine texture must be embedded');continue}const v=j.bufferViews[im.bufferView],size=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(size&&Math.max(...size)>LIMIT.texture)bad.push('engine texture exceeds '+LIMIT.texture+' px')}
 }
 // Battle Looks L5: six new original static buildings and cart, distinct from campaign-town models.
 if(group==='scenery'&&['town-house-1','town-house-2','town-house-3','town-smithy','town-chapel','town-cart'].includes(name)){
  const cart=name==='town-cart',maxTri=cart?6000:14000,maxBytes=cart?150000:350000;
  const nodes=j.nodes||[],meshes=j.meshes||[],materials=j.materials||[];
  const tri=nodes.reduce((n,o)=>n+(o.mesh==null?0:meshes[o.mesh].primitives.reduce((t,p)=>t+j.accessors[p.indices??p.attributes.POSITION].count/3,0)),0);
  if(!tri||tri>maxTri)bad.push('town scenery triangles: '+tri+' (limit '+maxTri+')');
  if(b.length>maxBytes)bad.push('town scenery bytes: '+b.length+' (limit '+maxBytes+')');
  if(j.skins?.length||j.animations?.length)bad.push('town scenery must be static, no skeleton or clips');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('town scenery must use Meshopt');
  if(!cart&&!nodes.some(n=>n.mesh!=null&&meshes[n.mesh].primitives.some(p=>/^Roof/.test(materials[p.material]?.name||''))))bad.push('town building needs visible Roof material for snow');
  if((j.images||[]).length)bad.push('original town art should use geometry/materials, not picture textures');
  return bad;
 }
 // Battle Looks L6: lightweight field props are static and retain seasonal tint slots.
 if(group==='scenery'&&/^(?:bank-[123]|hedge-[12]|rail-fence|fern-[12]|reeds-1|log-1|stump-1|debris-(?:shield|spear|helmet|arrows))$/.test(name)){
  const nodes=j.nodes||[],meshes=j.meshes||[],materials=j.materials||[];
  const prims=nodes.flatMap(n=>n.mesh==null?[]:meshes[n.mesh].primitives),tri=prims.reduce((n,p)=>n+j.accessors[p.indices??p.attributes.POSITION].count/3,0);
  if(!tri||tri>5000)bad.push('field scenery triangles: '+tri+' (limit 5000)');
  if(b.length>120000)bad.push('field scenery bytes: '+b.length+' (limit 120000)');
  if(j.skins?.length||j.animations?.length)bad.push('field scenery must be static without a skeleton');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('field scenery must use Meshopt');
  if(j.images?.length)bad.push('field scenery must use original geometry and materials, no picture textures');
  const uses=re=>prims.some(p=>re.test(materials[p.material]?.name||''));
  if(/^bank-|^log-|^stump-/.test(name)&&!uses(/^Grass/))bad.push('field bank and moss need Grass seasonal material');
  if(/^(?:hedge|fern|reeds)-/.test(name)&&!uses(/^Leaf/))bad.push('field foliage needs Leaf seasonal material');
  if(name==='debris-shield'&&!uses(/^HouseShield$/))bad.push('split shield needs neutral HouseShield');
  if(name==='debris-arrows'&&nodes.filter(n=>/^Five standing decorative arrow-stick silhouettes [1-5]$/.test(n.name||'')).length!==5)bad.push('debris-arrows must have five standing decorative silhouettes');
  // These native simple meshes have no transformed geometry nodes; accessors are in metres.
  const positions=prims.map(p=>j.accessors[p.attributes.POSITION]),min=[0,1,2].map(k=>Math.min(...positions.map(a=>a.min?.[k]??Infinity))),max=[0,1,2].map(k=>Math.max(...positions.map(a=>a.max?.[k]??-Infinity)));
  if(!Number.isFinite(min[1])||Math.abs(min[1])>.002)bad.push('field model is not grounded at y=0');
  if(/^(?:bank|hedge)-|^rail-fence$/.test(name)&&Math.abs(max[0]-min[0]-4)>.01)bad.push('repeating field model must be 4m long');
  let height=/^bank-/.test(name)?.8:/^hedge-/.test(name)?1.2:name==='rail-fence'?1:null;
  if(height!=null&&Math.abs(max[1]-height)>.03)bad.push('repeating field model height is wrong');
  return bad;
 }
 if(group==='scenery'&&['ladder','ladder-carried','siege-tower','siege-tower-broken','wall-walk','wall-walk-stair'].includes(name)){
  const ladder=name.startsWith('ladder'),tower=name.startsWith('siege-tower'),animated=name==='siege-tower';
  if(j.skins?.length)bad.push('siege scenery must have no skeleton');
  if(!animated&&j.animations?.length)bad.push('this siege scenery must be static');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((v,p)=>v+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0),maxTri=ladder?6000:tower?40000:15000,maxB=ladder?300000:tower?1200000:700000;
  if(!tri||tri>maxTri)bad.push('siege scenery triangles: '+tri+' (limit '+maxTri+')');if(b.length>maxB)bad.push('siege scenery bytes: '+b.length+' (limit '+maxB+')');
  if(animated){
   let clips=j.animations||[],names=clips.map(a=>a.name);if(names.length!==3||!['Idle','Walk','Attack'].every(c=>names.includes(c)))bad.push('the siege tower needs exactly Idle, Walk and Attack');
   const walk=clips.find(a=>a.name==='Walk'),attack=clips.find(a=>a.name==='Attack'),wheelChannels=walk?.channels?.filter(c=>c.target.path==='rotation'&&/^DecorativeWheel/.test(j.nodes[c.target.node]?.name||''))||[];
   if(new Set(wheelChannels.map(c=>c.target.node)).size!==4)bad.push('Walk must animate all four visual wheels');
   const bridge=attack?.channels?.find(c=>c.target.path==='rotation'&&j.nodes[c.target.node]?.name==='DrawbridgeVisual');
   if(!bridge||Math.abs((j.accessors[attack.samplers[bridge.sampler].input].max?.[0]||0)-1)>.001)bad.push('Attack must animate the visual bridge for one second');
   if(!(j.materials||[]).some(m=>m.name==='HouseCloth'))bad.push('the siege tower banner needs HouseCloth');
  }
  for(const im of j.images||[]){if(im.uri){bad.push('a texture is outside the file: '+im.uri.slice(0,40));continue}const v=j.bufferViews[im.bufferView],size=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(size&&Math.max(...size)>LIMIT.texture)bad.push('siege scenery texture exceeds '+LIMIT.texture+' px')}
  return bad;
 }
 if(group==='scenery'&&Object.hasOwn(VICTORY_PROP_LIMITS,name)){
  const [maxTri,maxBytes]=VICTORY_PROP_LIMITS[name],animated=name==='victory-standard',nodes=j.nodes||[],clips=j.animations||[],materials=j.materials||[];
  if(j.skins?.length)bad.push('victory scenery must have no skeleton');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('victory scenery must use Meshopt');
  let tri=nodes.reduce((n,o)=>n+(o.mesh==null?0:j.meshes[o.mesh].primitives.reduce((t,p)=>t+j.accessors[p.indices??p.attributes.POSITION].count/3,0)),0);
  if(!tri||tri>maxTri)bad.push('victory prop triangles: '+tri+' (limit '+maxTri+')');
  if(b.length>maxBytes)bad.push('victory prop bytes: '+b.length+' (limit '+maxBytes+')');
  if(animated){
   if(clips.length!==1||clips[0]?.name!=='Idle')bad.push('the standard needs exactly one Idle cloth animation');
   const clip=clips.find(a=>a.name==='Idle');if(clip){
    let time=Math.max(...clip.samplers.map(s=>j.accessors[s.input].max?.[0]??0));
    if(Math.abs(time-2)>.001||!clip.channels?.length)bad.push('standard Idle must animate for two seconds');
   }
  }else if(clips.length)bad.push('this victory prop must be static');
  let painted=materials.filter(m=>/^House/.test(m.name||'')&&nodes.some(n=>n.mesh!=null&&j.meshes[n.mesh].primitives.some(p=>materials[p.material]===m)));
  let expected=name==='captured-arms'?[/^HouseEnamel/,/^HouseCloth/]:name==='war-drum'?[/^HouseRim/]:name==='victory-standard'||name==='wall-banner'?[/^HouseCloth/]:[];
  if(expected.some(t=>!painted.some(m=>t.test(m.name)))||painted.some(m=>!expected.some(t=>t.test(m.name))))bad.push('victory prop has missing or unexpected house-tint materials');
  for(const im of j.images||[]){if(im.uri){bad.push('a texture is outside the file: '+im.uri.slice(0,40));continue}const v=j.bufferViews[im.bufferView],size=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(size&&Math.max(...size)>LIMIT.texture)bad.push('victory prop texture exceeds '+LIMIT.texture+' px')}
  return bad;
 }
 // Visual ticket 8: three source market miniatures, not baked into the game in this ticket.
 // Veteran ticket 2: only the three unlit campaign beacon hilltops.
 if(group==='scenery'&&/^beacon-(timber|stone|cairn)$/.test(name)){
  let nodes=j.nodes||[],materials=j.materials||[],roots=j.scenes?.[j.scene??0]?.nodes||[],fire=nodes.filter(n=>n.name==='Fire');
  if(j.skins?.length||j.animations?.length)bad.push('beacons must be static and unrigged');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('beacons must use Meshopt');
  if(b.length>300000)bad.push('beacon bytes: '+b.length+' (limit 300000)');
  let used=new Set(),visit=i=>{if(used.has(i)||!nodes[i])return;used.add(i);for(let c of nodes[i].children||[])visit(c)};for(let i of roots)visit(i);
  let tri=nodes.reduce((n,o,i)=>n+(o.mesh==null||!used.has(i)?0:j.meshes[o.mesh].primitives.reduce((t,p)=>t+j.accessors[p.indices??p.attributes.POSITION].count/3,0)),0);
  if(!tri||tri>10000)bad.push('beacon triangles: '+tri+' (limit 10000)');
  if(fire.length!==1||fire[0].mesh!=null||fire[0].skin!=null||fire[0].children?.length||!roots.includes(nodes.indexOf(fire[0]))||!fire[0].translation?.every(Number.isFinite))bad.push('exactly one empty scene-root Fire marker is required');
  if(nodes.some(n=>/^Flame|^Smoke|^Glow/.test(n.name||''))||materials.some(m=>/^Flame|^Smoke|^Glow/.test(m.name||'')||m.emissiveFactor?.some(x=>x>0)))bad.push('beacon must remain unlit; game draws fire and smoke');
  let painted=materials.filter(m=>/^House/.test(m.name||'')&&nodes.some((n,i)=>used.has(i)&&n.mesh!=null&&j.meshes[n.mesh].primitives.some(p=>materials[p.material]===m)));
  if(painted.length!==1||!/^HousePennant/.test(painted[0].name))bad.push('one visible HousePennant material is required');
  // These native static mesh nodes have baked geometry and only affine quantization
  // translation/scale on each leaf. Read their real metre bounds from accessors.
  let lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity],pileTop=-Infinity,pileTri=0;
  const norm=(v,a)=>!a.normalized?v:a.componentType===5122?Math.max(-1,v/32767):a.componentType===5123?v/65535:a.componentType===5120?Math.max(-1,v/127):a.componentType===5121?v/255:v;
  function bounds(i,parentT,parentS){
   let n=nodes[i];if(!n)return;if(n.matrix||n.rotation?.some((v,k)=>Math.abs(v-(k===3?1:0))>1e-6)){bad.push('beacon geometry must be baked in ground-centred coordinates');return}
   let trans=n.translation||[0,0,0],scale=n.scale||[1,1,1],t=trans.map((v,k)=>parentT[k]+v*parentS[k]),s=scale.map((v,k)=>v*parentS[k]);
   if(n.mesh!=null)for(let p of j.meshes[n.mesh].primitives){let a=j.accessors[p.attributes.POSITION];if(!a?.min||!a.max){bad.push('missing beacon geometry bounds');continue}for(let k=0;k<3;k++){let x=t[k]+s[k]*norm(a.min[k],a),y=t[k]+s[k]*norm(a.max[k],a);lo[k]=Math.min(lo[k],x,y);hi[k]=Math.max(hi[k],x,y);if(k===1&&/^Tall interlocked firewood/.test(n.name||'')){pileTop=Math.max(pileTop,x,y);pileTri+=j.accessors[p.indices??p.attributes.POSITION].count/3}}}
   for(let k of n.children||[])bounds(k,t,s)
  }for(let i of roots)bounds(i,[0,0,0],[1,1,1]);
  let w=hi[0]-lo[0],d=hi[2]-lo[2],f=fire[0]?.translation||[];
  if(w<5.999||w>7.001||d<5.999||d>7.001||Math.abs(lo[1])>.015||Math.abs((hi[0]+lo[0])/2)>.35||Math.abs((hi[2]+lo[2])/2)>.35)bad.push('beacon hilltop must be centred, grounded and 6–7 m across');
  if(hi[1]<6.999||hi[1]>9.001||f[1]<7||f[1]>9||!pileTri||Math.abs(pileTop-f[1])>.03||Math.abs(hi[1]-f[1])>.03||Math.abs(f[0])>.35||Math.abs(f[2])>.35)bad.push('Fire marker must sit at the 7–9 m centre of the woodpile top');
  if((j.images||[]).length)bad.push('beacon materials must be native untextured art');
  return bad;
 }
 if(group==='scenery'&&/^market-stall-[123]$/.test(name)){
  if(j.skins?.length||j.animations?.length)bad.push('market stalls must be static with no skeleton');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('market stalls must use Meshopt');
  let nodes=j.nodes||[],mats=j.materials||[],tri=nodes.reduce((n,o)=>n+(o.mesh==null?0:j.meshes[o.mesh].primitives.reduce((t,p)=>t+j.accessors[p.indices??p.attributes.POSITION].count/3,0)),0);
  if(!tri||tri>6000)bad.push('market triangles: '+tri+' (limit 6000)');
  if(b.length>150000)bad.push('market bytes: '+b.length+' (limit 150000)');
  let painted=mats.filter(m=>/^House/.test(m.name||'')&&nodes.some(n=>n.mesh!=null&&j.meshes[n.mesh].primitives.some(p=>mats[p.material]===m)));
  if(!painted.length||painted.some(m=>!/^HouseCloth/.test(m.name||'')))bad.push('market stalls need a visible HouseCloth awning tint, not other tinted parts');
  for(const im of j.images||[]){if(im.uri){bad.push('a texture is outside the file: '+im.uri.slice(0,40));continue}const v=j.bufferViews[im.bufferView],size=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(size&&Math.max(...size)>LIMIT.texture)bad.push('market texture exceeds '+LIMIT.texture+' px')}
  return bad;
 }
 if(group==='scenery'){if(j.skins?.length&&!['catapult','ram','scorpion'].includes(name))bad.push('scenery has a skeleton; it should be plain meshes');if(b.length>LIMIT.bytes)bad.push('the file is '+(b.length/1048576).toFixed(1)+' MB (limit 2.5)');return bad}
 // Ticket 14 architecture is static, not a character: enforce its own limits and required groups.
 if(group==='castles'){
  const castle=name.startsWith('castle-'),town=/^town-(battlement|spire|steep|gabled|timber|dome|coast)-[123]$/.test(name);
  if(!castle&&!town)bad.push('the architecture filename is not a castle or town');
  if(j.skins?.length||j.animations?.length)bad.push('architecture must be static, with no skeleton or animation');
  let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
  const tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((x,p)=>x+j.accessors[p.indices??p.attributes.POSITION].count/3,0),0),maxTri=castle?60000:40000,maxB=castle?1500000:900000;
  if(!tri||tri>maxTri)bad.push(Math.round(tri)+' triangles (architecture limit '+maxTri+')');
  if(b.length>maxB)bad.push(b.length+' bytes (architecture limit '+maxB+')');
  const nodes=j.nodes||[],mats=(j.materials||[]).map(m=>m.name||'');
  if(castle){for(let k of [1,2,3]){const stages=nodes.filter(o=>o.name==='Stage'+k);if(stages.length!==1||!(stages[0].children?.length||stages[0].mesh!=null))bad.push('castle needs one nonempty Stage'+k+' group')}
    if(!mats.some(m=>/^House(?:Banner|Flag)/.test(m)))bad.push('castle has no House banner or flag material');
    if(mats.some(m=>/^House/.test(m)&&!/^House(?:Banner|Flag)/.test(m)))bad.push('only castle banners and flags may use House materials');
  }else if(town){if(!mats.some(m=>/^HouseRoof/.test(m)))bad.push('town has no HouseRoof material');if(mats.some(m=>/^House/.test(m)&&!/^HouseRoof/.test(m)))bad.push('only town roofs may use House materials')}
  for(const im of j.images||[]){if(im.uri){bad.push('a texture is outside the file: '+im.uri.slice(0,40));continue}const v=j.bufferViews[im.bufferView],size=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(size&&Math.max(...size)>LIMIT.texture)bad.push('architecture texture exceeds '+LIMIT.texture+' px')}
  return bad;
 }
 let clips=(j.animations||[]).map(a=>a.name),joints=new Set((j.skins||[]).flatMap(s=>s.joints).map(i=>j.nodes[i].name)),rider=[...joints].some(x=>/^Horse/.test(x||''));
 let lack=BONES.filter(x=>!joints.has(x));if(lack.length)bad.push('missing bones: '+lack.join(', '));
 for(let c of rider?['Idle','Walk','Attack','Hit','Death']:['Idle','Walk'])if(!clips.includes(c))bad.push('missing the clip '+c+' (it has '+(clips.join(', ')||'none')+')');
 let used=new Map();for(let node of j.nodes||[])if(node.mesh!=null)used.set(node.mesh,(used.get(node.mesh)||0)+1);
 let tri=(j.meshes||[]).reduce((a,m,i)=>a+(used.get(i)||0)*m.primitives.reduce((x,p)=>x+(j.accessors[p.indices??p.attributes.POSITION].count)/3,0),0),maxTri=rider?LIMIT.riderTriangles:LIMIT.triangles,maxB=rider?LIMIT.riderBytes:LIMIT.bytes;
 let captive=group==='troops'&&['captive','captive-woman'].includes(name),tiers=group==='troops'&&!captive?1.5:1;if(tri>maxTri*tiers)bad.push(Math.round(tri)+' triangles (limit '+maxTri*tiers+(tiers>1?' for all three armor tiers together':'')+')');
 if(b.length>maxB*tiers)bad.push('the file is '+(b.length/1048576).toFixed(1)+' MB (limit '+(maxB*tiers/1048576).toFixed(1)+')');
 for(let im of j.images||[]){if(im.uri){bad.push('a texture is outside the file: '+im.uri.slice(0,40));continue}let v=j.bufferViews[im.bufferView],s=imageSize(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength));if(s&&Math.max(...s)>LIMIT.texture)bad.push('the texture '+(im.name||'')+' is '+s.join(' by ')+' (limit '+LIMIT.texture+')')}
 if(group==='troops'){if(!(j.materials||[]).some(m=>/^House/.test(m.name||'')))bad.push('no material name starts with House, so it cannot take house colours');if(!captive)for(let k of [0,1,2])if(!(j.nodes||[]).some(o=>new RegExp('^Tier'+k).test(o.name||'')))bad.push('no node name starts with Tier'+k+', so that armor tier shows nothing')}
 // Visual ticket 2: civilian scenery shares the ordinary humanoid rig and exact two movement clips.
 // Only this folder has the small civilian budgets; every existing model group keeps its limits.
 if(group==='folk'){
  if(!['farmer','goodwife','pedlar','shepherd','friar','miller'].includes(name))bad.push('folk filename is not one of the six town walkers');
  if(!tri||tri>12000)bad.push('folk triangles: '+tri+' (limit 12000)');
  if(b.length>300000)bad.push('folk bytes: '+b.length+' (limit 300000)');
  if(joints.size!==24||(j.skins||[]).some(s=>s.joints.length!==24))bad.push('folk need the shared 24-joint humanoid rig');
  if(clips.length!==2||!['Idle','Walk'].every(c=>clips.includes(c)))bad.push('folk need exactly Idle and Walk');
  if(!j.extensionsUsed?.includes('EXT_meshopt_compression'))bad.push('folk must use Meshopt');
  const mats=(j.materials||[]).filter(m=>/^House/.test(m.name||''));
  let cloth=mats.filter(m=>/^HouseCloth/.test(m.name||'')&&(j.nodes||[]).some(n=>n.mesh!=null&&j.meshes[n.mesh].primitives.some(p=>j.materials[p.material]===m)));
  if(!cloth.length||cloth.length!==mats.length)bad.push('folk need visible neutral HouseCloth, not house armor or other tint targets');
  for(let m of cloth){let rgb=(m.pbrMetallicRoughness?.baseColorFactor||[1,1,1]).slice(0,3);// Neutral undyed linen may be a lightly warm beige (linear RGB), not just gray.
   if(Math.max(...rgb)-Math.min(...rgb)>.25||Math.min(...rgb)<.25)bad.push('HouseCloth must be light neutral cloth');}
  if((j.nodes||[]).some(n=>n.mesh!=null&&(/^(?:Tier|Gear|NoGear|Weapon)/i.test(n.name||'')||/\b(?:sword|shield|helmet|armor|armour|dagger|spear|mace|warhammer|scabbard|breastplate|pauldron|gauntlet)\b/i.test(n.name||''))))bad.push('folk must not carry arms or wear armor');
 }
 if(group==='troops'){if(name==='cavalry'&&!['Attack2','Death2'].every(n=>clips.includes(n)))bad.push('cavalry needs Attack2 and Death2');const vet=checkTroopVet(j,name,b.length,tri,bin);bad.push(...vet.bad,...checkTroopGear(j,name,vet.bytes,vet.tri),...checkTroopHeads(j,name,vet.bytes,vet.tri));}
 if(group==='special')bad.push(...checkSpecialVet(j,name,b.length,tri,bin));
 if(captive){
  if(!(j.materials||[]).some(m=>/^HouseCloth/.test(m.name||'')))bad.push('the coat needs HouseCloth');
  if((j.nodes||[]).some(n=>/^Tier|weapon|shield/i.test(n.name||'')&&n.mesh!=null))bad.push('a captive must not have armor tiers, a weapon or shield');
  if(!(j.nodes||[]).some(n=>/empty.*scabbard/i.test(n.name||'')&&n.mesh!=null))bad.push('a captive needs an empty scabbard');
  for(let side of ['Left','Right']){let hand=(j.nodes||[]).find(n=>n.name===side+'Hand');if(!hand?.children?.some(i=>j.nodes[i].mesh!=null&&(j.nodes[i].name||'').startsWith(side+' virtual wrist rope half')))bad.push('the '+side+' wrist rope must follow its own hand')}
 }
 return bad}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){let files=process.argv.slice(2);if(!files.length){console.error('Which file? node tools/battle-art/check-model.mjs <file.glb>');process.exit(2)}let any=0;for(let f of files){let bad=checkModel(f);any+=bad.length;console.log((bad.length?'FIX   ':'GOOD  ')+f);for(let x of bad)console.log('      '+x)}process.exit(any?1:0)}

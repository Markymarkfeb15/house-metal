const officerFaceDetails=[
 ['#bb9478','#49382d','beard',3.02,false],['#77523d','#292421','beard',3.17,true],['#d8b08c','#a65e39','braid',2.72,false],['#ad8b72','#77736e','moustache',3.08,false],
 ['#c8a88d','#353231','clean',2.73,false],['#c9a17d','#b49b6e','beard',3.18,false],['#b99a7a','#443a32','braid',2.70,false],['#80583f','#322a24','clean',2.92,false],
 ['#c3a08b','#bcb9b2','elder',3.13,false],['#a17c60','#342c24','beard',3.15,false],['#8d624a','#312829','braid',2.77,false],['#c19f82','#6b503a','clean',2.81,false],
 ['#ca9a7e','#905c40','scar',3.07,false],['#b58d6d','#323034','moustache',2.86,false],['#d3ae91','#806d53','clean',2.69,false],['#a78062','#3e342e','goatee',3.01,false],
 ['#b39479','#b7b1a7','clean',3.02,false],['#c5a080','#a16943','beard',3.20,false],['#d4ad90','#a45c36','clean',2.78,false],['#946c51','#35302b','moustache',3.10,false],
 ['#af8c6d','#625d56','beard',3.20,false],['#c8ab8c','#b1a17f','clean',2.93,false],['#b69277','#77736c','braid',2.83,false],['#805b45','#342c25','goatee',3.02,true],
 ['#b19075','#75624d','beard',3.10,true],['#bd997f','#3a322a','clean',2.96,false],['#835a41','#392c24','clean',2.82,false],['#af8a70','#5c5349','beard',3.05,false],
 ['#c6a183','#a46c4a','clean',2.90,false],['#aa856e','#5b5043','moustache',3.10,false],['#d6b392','#c1ab83','braid',2.72,false],['#a17a5b','#392d24','beard',3.21,true]
];

// Alternate both portrait generations without modifying any campaign state.
// The first 16 allocated IDs contain eight originals and eight new faces;
// the second set of 16 fills in the remaining heads before any repeat.
// Gender matches the original tactical model routing in both halves.
function officerHeadIndex(id){let base=id%16;return base+16*(((id>>4)&1)^(base&1)^((base>>2)&1))}
function officerFaceVariant(id){return Math.floor(id/32)}
// Each officer now has one continuous painted bust, including the fitted neck and armor.
// Keep the older head-only atlas for miniature battlefield fallback, never use it for a portrait.
const officerFullAtlas=Array.from({length:32},(_,i)=>'assets/officer-portraits/officer-full-'+String(i).padStart(2,'0')+'.webp');
const officerFullImages=new Map(),officerFullTintCache=new Map();
function queueOfficerArtRefresh(){
 if(officerArtRefreshPending)return;
 officerArtRefreshPending=true;
 requestAnimationFrame(()=>{
  officerArtRefreshPending=false;
  if(S.tactical){if(!tacticalAnimating&&!tacticalPhasePending(S.tactical))renderTactical()}
  else if(!marchAnimation&&!heroJourney)render();else draw()
 })
}
function officerFullPortraitImage(id,cloth){
 let head=officerHeadIndex(id),key=head+':'+cloth,ready=officerFullTintCache.get(key);
 if(ready)return ready;
 let im=officerFullImages.get(head);
 if(!im){im=new Image();officerFullImages.set(head,im);im.onload=queueOfficerArtRefresh;im.src=officerFullAtlas[head]}
 if(!im.complete||!im.naturalWidth)return null;
 let c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;
 let g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);
 // Tint the painted plum fabric only; leave faces, hair, leather, steel and slate alone.
 let sw=document.createElement('canvas');sw.width=sw.height=1;let sg=sw.getContext('2d');
 sg.fillStyle=cloth;sg.fillRect(0,0,1,1);let target=sg.getImageData(0,0,1,1).data;
 let pixels=g.getImageData(0,0,c.width,c.height),d=pixels.data,light=(target[0]+target[1]+target[2])/3;
 for(let y=Math.floor(c.height*.45);y<c.height;y++)for(let x=0;x<c.width;x++){
  let i=(y*c.width+x)*4,[r,gg,b]=[d[i],d[i+1],d[i+2]],mix=Math.max(0,Math.min(1,(r-gg-6)/9,(b-gg+.5)/4,(b-r*.55)/6));
  if(mix<.03||!d[i+3])continue;
  let lum=(r+gg+b)/3;
  for(let j=0;j<3;j++){let v=Math.max(0,Math.min(255,lum+(target[j]-light)*.83));d[i+j]=Math.round(d[i+j]*(1-mix)+v*mix)}
 }
 g.putImageData(pixels,0,0);
 if(officerFullTintCache.size>=64)officerFullTintCache.delete(officerFullTintCache.keys().next().value);
 officerFullTintCache.set(key,c);return c
}

// New player candidates draw from distinct surnames and first names appropriate to their face.
// Existing officers and AI officer identities are untouched.
function nextPlayerOfficerIdentity(){
 const families=[...officerFamily,'Ashford','Hawke','Blackwood','Cedar','Winter','Reed','Oakley','Marsh','Whitlock','Wren','Alder','Ironwood','Frost','Brook','Redfern','Lark','Westfall','Grayson','Hart','Wolfsbane','Dunbar','Crosby','North','Ridge'];
 const men=[...officerGiven,'Eamon','Roderic','Wulfric','Hugh','Cedric','Berengar','Alaric','Giles','Osbert','Tristan','Duncan','Leofric'];
 const women=['Alina','Rowena','Mara','Edith','Beatrix','Elin','Isolde','Mira','Celia','Alys','Tamsin','Ysolda'];
 const used=new Set([...Object.keys(S.heroes),...S.officerQueue.map(q=>q.name),...(S.officerCandidates||[]).map(q=>q.name)]);
 const usedGiven=new Set([...used].map(n=>n.split(' ')[0].toLowerCase()));
 const usedFamilies=new Set([...used].map(n=>n.split(' ').at(-1).toLowerCase()));
 for(;;){
  let id=S.nextOfficer++,q={id},face=officerAppearance(q),given=OFFICER_WOMEN.includes(officerHeadIndex(face))?women:men;
  let order=Array.from({length:families.length},(_,i)=>families[(id-1+i)%families.length]);
  let surname=order.find(f=>!usedFamilies.has(f.toLowerCase()))??order[0];
  let first=Array.from({length:given.length},(_,i)=>given[(id-1+i)%given.length]).find(n=>!usedGiven.has(n.toLowerCase()))??given[(id-1)%given.length];
  let name=first+' '+surname;
  if(used.has(name)&&id>families.length*given.length)name+=' '+id;
  if(used.has(name))continue;
  return {id,name,officerFaceId:face}
 }
}

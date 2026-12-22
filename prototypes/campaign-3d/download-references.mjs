import {mkdir,writeFile} from 'node:fs/promises';
const assets=[
 ['captain.glb','https://vibeassets.io/download/9h7odik5fl'],
 ['knight.glb','https://vibeassets.io/download/lvj49vzlzd'],
 ['walk-rig.glb','https://vibeassets.io/download/zpepqtthci?combined=1']
];
await mkdir(new URL('./models/',import.meta.url),{recursive:true});
for(let [name,url] of assets){
 const r=await fetch(url,{signal:AbortSignal.timeout(60000)}); if(!r.ok)throw Error(name+' HTTP '+r.status);
 const bytes=new Uint8Array(await r.arrayBuffer());if(bytes.length<20||new TextDecoder().decode(bytes.slice(0,4))!=='glTF')throw Error(name+' not a binary glTF');
 await writeFile(new URL('./models/'+name,import.meta.url),bytes); console.log(name,bytes.length);
}

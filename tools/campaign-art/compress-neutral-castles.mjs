// Losslessly compress each native GLB stream. No quantization or changed geometry.
// Requires meshoptimizer 0.22.0, installed locally: npm install meshoptimizer@0.22.0
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const {MeshoptEncoder,MeshoptDecoder}=await import(process.env.MESHOPT_PACKAGE||'meshoptimizer');
await Promise.all([MeshoptEncoder.ready,MeshoptDecoder.ready]);
const dir=process.argv[2]||'assets/battle3d/models/scenery';
const out=process.argv[3]||dir;fs.mkdirSync(out,{recursive:true});
let rows=[];
for(let name of fs.readdirSync(dir).filter(n=>/^castle-campaign-site-.*-free\.glb$/.test(n)).sort()){
 let bytes=fs.readFileSync(path.join(dir,name)),len=bytes.readUInt32LE(12),j=JSON.parse(bytes.toString('utf8',20,20+len)),bin=bytes.subarray(28+len,28+len+j.buffers[0].byteLength);
 if(j.extensionsUsed?.includes('EXT_meshopt_compression'))throw Error('Already compressed: '+name);
 let accessorMap=new Map(j.accessors.map(a=>[a.bufferView,a])), chunks=[],off=0,hash=crypto.createHash('sha256'),memo=new Map();
 for(let vi=0;vi<j.bufferViews.length;vi++){
  let v=j.bufferViews[vi],a=accessorMap.get(vi);
  if(!a||a.byteOffset)throw Error('Unexpected buffer view '+vi);
  let stride=({5123:2,5125:4,5126:4})[a.componentType]*({SCALAR:1,VEC2:2,VEC3:3})[a.type],count=a.count,mode=v.target===34963?'INDICES':'ATTRIBUTES';
  if(count*stride!==v.byteLength)throw Error('Unexpected byte length');
  let src=bin.subarray(v.byteOffset??0,(v.byteOffset??0)+v.byteLength);hash.update(src);
  let key=mode+':'+stride+':'+count+':'+crypto.createHash('sha256').update(src).digest('hex'), ext=memo.get(key);
  if(!ext){
   const enc=MeshoptEncoder.encodeGltfBuffer(src,count,stride,mode);
   const dec=new Uint8Array(src.length);MeshoptDecoder.decodeGltfBuffer(dec,count,stride,enc,mode);
   if(!Buffer.from(dec).equals(src))throw Error('Decoded stream differs '+name+':'+vi);
   ext={buffer:0,byteOffset:off,byteLength:enc.length,mode,byteStride:stride,count};
   const padding=(4-enc.length%4)%4;chunks.push(Buffer.from(enc),Buffer.alloc(padding));off+=enc.length+padding;memo.set(key,ext);
  }
  v.buffer=1; v.extensions={...v.extensions,EXT_meshopt_compression:ext};
 }
 j.buffers=[{byteLength:off},{byteLength:bin.length,extensions:{EXT_meshopt_compression:{fallback:true}}}];
 j.extensionsUsed=[...(j.extensionsUsed||[]),'EXT_meshopt_compression'];j.extensionsRequired=[...(j.extensionsRequired||[]),'EXT_meshopt_compression'];
 let json=Buffer.from(JSON.stringify(j));json=Buffer.concat([json,Buffer.alloc((4-json.length%4)%4,32)]);
 let comp=Buffer.concat(chunks),head=Buffer.alloc(20),bh=Buffer.alloc(8);
 head.write('glTF');head.writeUInt32LE(2,4);head.writeUInt32LE(28+json.length+comp.length,8);head.writeUInt32LE(json.length,12);head.write('JSON',16);
 bh.writeUInt32LE(comp.length);bh.write('BIN\0',4);const result=Buffer.concat([head,json,bh,comp]);
 fs.writeFileSync(path.join(out,name),result);rows.push({name,original:bytes.length,compressed:result.length,views:j.bufferViews.length,uniqueStreams:memo.size,decodedSHA256:hash.digest('hex')})
}
const summary={models:rows.length,originalBytes:rows.reduce((s,r)=>s+r.original,0),compressedBytes:rows.reduce((s,r)=>s+r.compressed,0),decodedViews:rows.reduce((s,r)=>s+r.views,0),rows};
console.log(JSON.stringify(summary,null,2));

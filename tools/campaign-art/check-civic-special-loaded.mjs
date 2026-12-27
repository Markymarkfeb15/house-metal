// Independent decoded GLTF geometry bounds verification for posted native special civic arts.
import fs from 'node:fs';
import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
const data=JSON.parse(fs.readFileSync('tools/campaign-art/civic-special-bounds.json','utf8')),loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);let models=0,tiers=0,maxDelta=0;
for(let [h,roles] of Object.entries(data.houses))for(let [r,levels] of Object.entries(roles)){
 const p='assets/battle3d/models/scenery/civic-hall-'+h+'-'+r+'.glb',raw=fs.readFileSync(p),g=await loader.parseAsync(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength),'');g.scene.updateMatrixWorld(true);models++;
 for(let [l,meta] of Object.entries(levels)){let tier=g.scene.getObjectByName('CivicTier'+l);if(!tier)throw Error(p+' missing tier '+l);let b=new T.Box3().setFromObject(tier,true);for(let k=0;k<3;k++)for(let [x,y] of [[b.min.toArray()[k],meta.min[k]],[b.max.toArray()[k],meta.max[k]]]){let d=Math.abs(x-y);maxDelta=Math.max(maxDelta,d);if(d>.00015)throw Error(`${p} tier ${l} bounds ${d}`);}if(Math.abs(b.min.y)>.0001)throw Error('ungrounded tier '+p+' '+l);tiers++;}
}
console.log(JSON.stringify({models,tiers,maxDelta,grounded:true,decodedNativeGeometry:true}));

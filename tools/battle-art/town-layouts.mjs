// Decorative stage-one village arrangements. Reuse the five original native house meshes,
// materials and roofs in every architectural style. Normalised ground positions are
// relative to the original envelope, so the new pictures fit the existing map reservations.
export const TOWN_SMALL_LAYOUTS=Object.freeze({
 three:[[0,-.53,-.40,.94,-.08],[2,.53,-.42,.94,.10],[3,-.05,.54,.98,0]],
 four:[[0,-.57,-.53,.88,-.09],[1,.51,-.49,.90,.06],[3,-.43,.48,.92,.08],[4,.57,.53,.87,-.12]],
 six:[[0,-.67,-.59,.75,-.04],[1,0,-.57,.78,.03],[2,.66,-.60,.75,.06],[3,-.61,.53,.76,.08],[0,.05,.53,.71,-.11],[4,.67,.55,.75,.02]],
 split:[[0,-.66,-.54,.76,-.08],[1,-.13,-.57,.76,.06],[3,-.57,.40,.77,.03],[2,.62,-.27,.78,-.09],[4,.59,.63,.74,.12]]
});
export function applyTownSmallLayout(o,THREE,key){
 const slots=TOWN_SMALL_LAYOUTS[key];if(!slots)throw Error('Unknown small village layout '+key);
 const originals=o.children.filter(n=>/^HouseBuilding\d+$/.test(n.name));if(originals.length!==5)throw Error('Small village model needs its five original building nodes');
 o.updateMatrixWorld(true);const base=new THREE.Box3().setFromObject(o),halfX=(base.max.x-base.min.x)*.5,halfZ=(base.max.z-base.min.z)*.5,origin=base.getCenter(new THREE.Vector3());
 // Preserve original mesh/material assets rather than duplicating GLB files. Clone the
 // nodes (the sixth house uses a second copy of a different-sized original), keep their material/UVs.
 for(const n of originals)o.remove(n);
 const result=slots.map(([i,x,z,size,angle],k)=>{const n=originals[i].clone(true);n.name='HamletLot'+(k+1);n.rotation.y+=angle;o.add(n);return {n,x:x*halfX+origin.x,z:z*halfZ+origin.z,size,scale:n.scale.clone(),position:n.position.clone()}});
 let boxes;
 for(let pass=0;pass<12;pass++){
  boxes=result.map(q=>{
   q.n.position.copy(q.position);q.n.scale.copy(q.scale).multiplyScalar(q.size*Math.pow(.94,pass));o.updateMatrixWorld(true);
   let b=new THREE.Box3().setFromObject(q.n),c=b.getCenter(new THREE.Vector3());
   q.n.position.x+=q.x-c.x;q.n.position.z+=q.z-c.z;q.n.position.y-=b.min.y;o.updateMatrixWorld(true);
   return new THREE.Box3().setFromObject(q.n);
  });
  const fits=boxes.every(b=>b.min.x>=base.min.x-.03&&b.max.x<=base.max.x+.03&&b.min.z>=base.min.z-.03&&b.max.z<=base.max.z+.03&&b.max.y<=base.max.y+.03&&Math.abs(b.min.y)<.001);
  const clear=boxes.every((a,i)=>boxes.slice(i+1).every(b=>a.max.x+.12<=b.min.x||b.max.x+.12<=a.min.x||a.max.z+.12<=b.min.z||b.max.z+.12<=a.min.z));
  if(fits&&clear)return {count:slots.length,passes:pass+1,bounds:boxes.map(b=>[b.min.x,b.min.z,b.max.x,b.max.z])};
 }
 throw Error('Small village layout cannot fit the original drawing envelope: '+key);
}

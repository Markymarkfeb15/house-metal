#!/usr/bin/env python3
"""Rebuild shared castle-motif civic donors into an isolated directory; original repo assets never change."""
from pathlib import Path
import argparse,json,os,shutil,struct,subprocess
FAMILIES={
 'free-linear':('free','stables-long',['Hearthwick','Whitewater','Ashenbank','Stormhaven','Breakwater','Saltfang','Northgale']),
 'free-round':('free','magetower-rooftop',['Northpass','Willowbank','Winterbarrow']),
 'char-ridge':('char','stables-long',['Obsidian Pass']),
 'frost-linear':('frost',None,['Redwater']),
 'thorn-terrace':('thorn',None,['Kingsrest']),
}
def build_source(path,house,family,special):
 s=path.read_text()
 s=s.replace("import * as T from 'three';","import * as T from 'three';\nimport {familyArchitecture,restoreFamilyEave} from './civic-hero-family.mjs';")
 a=s.index('const houses=');b=s.index(';',a);s=s[:a]+f"const houses=['{house}']"+s[b:]
 if special:s=s.replace("const kinds=['stables-long','magetower-rooftop'];",f"const kinds=['{special}'];")
 s=s.replace("const box=(x,y,z,w,h,d,m)=>shape(new T.BoxGeometry(w,h,d),x,y,z,m);","const box=(x,y,z,w,h,d,m)=>family?family.box(x,y,z,w,h,d,m):shape(new T.BoxGeometry(w,h,d),x,y,z,m);")
 s=s.replace("const cyl=(x,y,z,r,r0,h,m,n=8)=>shape(new T.CylinderGeometry(r,r0,h,n),x,y,z,m);","const cyl=(x,y,z,r,r0,h,m,n=8)=>family?family.cyl(x,y,z,r,r0,h,m,n):shape(new T.CylinderGeometry(r,r0,h,n),x,y,z,m);")
 s=s.replace("const profile=profiles[style],heritage=!profile;","const profile=profiles[style],heritage=!profile;\n const family=familyArchitecture(T,{shape,mats,style,level,roofGeometry});")
 s=s.replace("function roof(x,y,z,w,d,h,m){","function roof(x,y,z,w,d,h,m){if(family)return family.roof(x,y,z,w,d,h,m);")
 s=s.replace("function hall(x,z,w,d,h,wall,roofmat,doors=1){if(heritage){","function hall(x,z,w,d,h,wall,roofmat,doors=1){if(family)return family.hall(x,z,w,d,h,wall,roofmat,doors);if(heritage){")
 if family=='free-round':s=s.replace("free:{roof:'rough-gable',wall:'plain-timber',tower:'timber-gable'}","free:{roof:'rough-gable',wall:'round-masonry',tower:'round-cone'}")
 if not special:
  s=s.replace("if(approvedStyles.has(h))return;","// Every rollout family locks to exact original extent.")
  s=s.replace("tools/campaign-art/civic-style-envelope.json","tools/campaign-art/civic-hall-bounds-original.json").replace("tools/campaign-art/civic-hall-bounds.json","tools/campaign-art/civic-family-bounds.json").replace("proof/style-envelope-clips.json","proof/civic-family-envelope-clips.json")
  s=s.replace("const e=lockedEnvelope.houses[h][k][l];let n=0,maxClip=0;","const e=lockedEnvelope.houses[h][k][l];let n=0,maxClip=0;restoreFamilyEave(T,root,e,mats,k);")
 else:
  s=s.replace("tools/campaign-art/civic-special-bounds.json","tools/campaign-art/civic-family-special-bounds.json")
  s=s.replace("const bounds={v:1","const oldEnvelope=JSON.parse(await fs.readFile('tools/campaign-art/civic-special-bounds-original.json','utf8'));\nconst bounds={v:1")
  s=s.replace("const tier=make(kind,l,house);root.add(tier);","const tier=make(kind,l,house);restoreFamilyEave(T,tier,oldEnvelope.houses[house][kind][l],mats,kind);const e=oldEnvelope.houses[house][kind][l];for(let m of tier.children){let p=m.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setXYZ(i,Math.max(e.min[0],Math.min(e.max[0],p.getX(i))),Math.max(e.min[1],Math.min(e.max[1],p.getY(i))),Math.max(e.min[2],Math.min(e.max[2],p.getZ(i))));p.needsUpdate=true;m.geometry.computeBoundingBox()}root.add(tier);")
 return s
def restore_banner(src,dst):
 def read(p):
  v=p.read_bytes();l=struct.unpack_from('<I',v,12)[0];return json.loads(v[20:20+l]),v[28+l:]
 o,_=read(src);n,bin=read(dst);banner=next((m for m in o['materials'] if m['name']=='HouseBanner'),None)
 if banner:
  for i,m in enumerate(n['materials']):
   if m['name']=='HouseBanner':n['materials'][i]=banner
 j=json.dumps(n,separators=(',',':')).encode();j+=b' '*((-len(j))%4)
 dst.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(j)+len(bin))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(bin),b'BIN\0')+bin)
def run(args,cwd,env):subprocess.run(args,cwd=cwd,env=env,check=True)
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[3]);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--deps',type=Path,required=True,help='node_modules containing three 0.160.1, meshoptimizer 0.22.0, esbuild and Playwright');ap.add_argument('--family',choices=[*FAMILIES,'all'],default='all');ap.add_argument('--skip-bake',action='store_true');ap.add_argument('--prepare-only',action='store_true');a=ap.parse_args()
 repo=a.repo.resolve();base=a.out.resolve();deps=a.deps.resolve()
 assert (repo/'tools/campaign-art/make-civic-halls.mjs').exists()
 for family in FAMILIES if a.family=='all' else [a.family]:
  house,special,_=FAMILIES[family];target=base/family;art=target/'tools/campaign-art';sc=target/'assets/battle3d/models/scenery';orig=target/'original-assets';proof=target/'proof';stills=target/'native-stills';raw=target/'raw'
  for d in [art,sc,orig,proof,stills,raw,target/'tools/battle-art']:d.mkdir(parents=True,exist_ok=True)
  if not (target/'node_modules').exists():os.symlink(deps,target/'node_modules')
  for p in (repo/'assets/battle3d/models/scenery').glob(f'civic-hall-{house}-*.glb'):shutil.copy2(p,orig/p.name);shutil.copy2(p,sc/p.name)
  for f in ['civic-hall-bounds.json','civic-special-bounds.json']:shutil.copy2(repo/'tools/campaign-art'/f,art/f.replace('.json','-original.json'))
  for f in ['still.mjs','page.src.js','moves.js','town-layouts.mjs']:shutil.copy2(repo/'tools/battle-art'/f,target/'tools/battle-art'/f)
  shutil.copy2(Path(__file__).with_name('civic-hero-family.mjs'),art/'civic-hero-family.mjs')
  shutil.copy2(repo/'tools/campaign-art/compress-civic-halls.mjs',art/'compress-civic-halls.mjs')
  (art/'make-civic-family-halls.mjs').write_text(build_source(repo/'tools/campaign-art/make-civic-halls.mjs',house,family,None))
  if special:(art/'make-civic-family-special.mjs').write_text(build_source(repo/'tools/campaign-art/make-civic-special.mjs',house,family,special))
  recipe="""const h=HOUSE,recipe=(kinds,kind='halls')=>({id:'castle-campaign-civic-'+kind+'-'+h,width:768,ppm:24,rich:1.28,expose:.84,files:kinds.map(k=>({id:'civic-hall-'+h+'-'+k,file:'assets/battle3d/models/scenery/civic-hall-'+h+'-'+k+'.glb',views:Array.from({length:6},(_,i)=>[-24,66].map((turn,r)=>({name:k+'-'+(i+1)+'-'+r,civicTier:i+1,turn}))).flat()}))});export function stillSets(){return [recipe(['armory','stables','magetower','barracks'])SPECIAL]}"""
  (target/'tools/battle-art/still-sets.mjs').write_text(recipe.replace('HOUSE',repr(house)).replace('SPECIAL',",recipe(['stables-long','magetower-rooftop'],'special')" if special else ''))
  if a.prepare_only:continue
  env={**os.environ,'CIVIC_FAMILY':family,'TOOLS_PATH':str(deps),'OUT':str(stills),'LANES':'2'}
  for name in ['halls']+(['special'] if special else []):run(['node',str(art/f'make-civic-family-{name}.mjs')],target,env)
  roles=['armory','stables','magetower','barracks']+([special] if special else [])
  for k in roles:
   name=f'civic-hall-{house}-{k}.glb';shutil.copy2(sc/name,raw/name)
  run(['node',str(art/'compress-civic-halls.mjs'),str(raw),str(sc)],target,env)
  for k in roles:
   n=f'civic-hall-{house}-{k}.glb';restore_banner(orig/n,sc/n)
  run(['node',str(repo/'tools/battle-art/check-model.mjs'),*[str(sc/f'civic-hall-{house}-{k}.glb') for k in roles]],target,env)
  if not a.skip_bake:run(['node',str(target/'tools/battle-art/still.mjs')],target,env)
  print(f'Built {family}: {target}')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Reproduce the approved Metalhold, Thornwall and Highmere native motif prototypes."""
from pathlib import Path
import argparse,importlib.util,os,shutil
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('family_runner',HERE/'make-site-motif-families.py');runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
def get_sources(repo,pilot):
 if pilot=='metalhold':return {'make-metalhold-hero-halls.mjs':(HERE/'make-metalhold-hero-halls.mjs').read_text()}
 s=runner.build_source(repo/'tools/campaign-art/make-civic-halls.mjs','raven','raven',None)
 s=s.replace("const houses=['raven'];","const houses=['raven','crimson'];").replace("// Every rollout family locks to exact original extent.","if(approvedStyles.has(h))return;")
 t=runner.build_source(repo/'tools/campaign-art/make-civic-special.mjs','raven','raven','stables-long')
 # The first approved Raven long-stable already has exact bounds without further special clipping.
 a=t.index("restoreFamilyEave(T,tier,oldEnvelope.houses[house][kind][l],mats,kind);const e=");b=t.index('root.add(tier);',a)
 t=t[:a]+"restoreFamilyEave(T,tier,oldEnvelope.houses[house][kind][l],mats,kind);"+t[b:]
 return {'make-civic-family-halls.mjs':s,'make-civic-family-special.mjs':t}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=HERE.parents[2]);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--deps',type=Path,required=True);ap.add_argument('--pilot',choices=['metalhold','thornwall-highmere','all'],default='all');ap.add_argument('--prepare-only',action='store_true');ap.add_argument('--skip-bake',action='store_true');a=ap.parse_args()
 repo=a.repo.resolve();deps=a.deps.resolve();out=a.out.resolve()
 for pilot in ['metalhold','thornwall-highmere'] if a.pilot=='all' else [a.pilot]:
  target=out/pilot;art=target/'tools/campaign-art';sc=target/'assets/battle3d/models/scenery';orig=target/'original-assets';proof=target/'proof';raw=target/'raw';stills=target/'native-stills'
  for d in [art,sc,orig,proof,raw,stills,target/'tools/battle-art']:d.mkdir(parents=True,exist_ok=True)
  if not (target/'node_modules').exists():os.symlink(deps,target/'node_modules')
  houses=['metal'] if pilot=='metalhold' else ['raven','crimson']
  roles={h:['armory','stables','magetower','barracks']+(['stables-long'] if h=='raven' else []) for h in houses}
  for h in houses:
   for p in (repo/'assets/battle3d/models/scenery').glob(f'civic-hall-{h}-*.glb'):shutil.copy2(p,orig/p.name);shutil.copy2(p,sc/p.name)
  for f in ['civic-hall-bounds.json','civic-special-bounds.json']:shutil.copy2(repo/'tools/campaign-art'/f,art/f.replace('.json','-original.json'))
  for f in ['still.mjs','page.src.js','moves.js','town-layouts.mjs']:shutil.copy2(repo/'tools/battle-art'/f,target/'tools/battle-art'/f)
  shutil.copy2(HERE/'civic-hero-family-v1.mjs',art/'civic-hero-family.mjs')
  shutil.copy2(repo/'tools/campaign-art/compress-civic-halls.mjs',art/'compress-civic-halls.mjs')
  sources=get_sources(repo,pilot)
  for n,s in sources.items():(art/n).write_text(s)
  recipe="""const recipe=(h,kinds,kind='halls')=>({id:'castle-campaign-civic-'+kind+'-'+h,width:768,ppm:24,rich:1.28,expose:.84,files:kinds.map(k=>({id:'civic-hall-'+h+'-'+k,file:'assets/battle3d/models/scenery/civic-hall-'+h+'-'+k+'.glb',views:Array.from({length:6},(_,i)=>[-24,66].map((turn,r)=>({name:k+'-'+(i+1)+'-'+r,civicTier:i+1,turn}))).flat()}))});export function stillSets(){return SETS}"""
  recipe=recipe.replace('SETS',"[recipe('metal',['armory','stables','magetower','barracks'])]" if pilot=='metalhold' else "[recipe('raven',['armory','stables','magetower','barracks']),recipe('crimson',['armory','stables','magetower','barracks']),recipe('raven',['stables-long','magetower-rooftop'],'special')]")
  (target/'tools/battle-art/still-sets.mjs').write_text(recipe)
  if a.prepare_only:continue
  env={**os.environ,'TOOLS_PATH':str(deps),'OUT':str(stills),'LANES':'2'}
  env.pop('CIVIC_FAMILY',None)
  for n in sources:runner.run(['node',str(art/n)],target,env)
  models=[f'civic-hall-{h}-{k}.glb' for h in houses for k in roles[h]]
  for n in models:shutil.copy2(sc/n,raw/n)
  runner.run(['node',str(art/'compress-civic-halls.mjs'),str(raw),str(sc)],target,env)
  for n in models:runner.restore_banner(orig/n,sc/n)
  runner.run(['node',str(repo/'tools/battle-art/check-model.mjs'),*[str(sc/n) for n in models]],target,env)
  if not a.skip_bake:runner.run(['node',str(target/'tools/battle-art/still.mjs')],target,env)
  print(f'Built {pilot}: {target}')
if __name__=='__main__':main()

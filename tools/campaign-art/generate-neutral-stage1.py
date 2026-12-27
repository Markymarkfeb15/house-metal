import argparse,json,importlib.util
from pathlib import Path
root=Path(__file__).resolve().parents[2];f=root/'tools/campaign-art/make-site-castles.py'
s=importlib.util.spec_from_file_location('site_generators',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
rows=json.loads((root/'tools/campaign-art/site-castle-designs.json').read_text());meta=root/'tools/campaign-art/site-castle-structures.json';old={r['site']:r for r in json.loads(meta.read_text())}
p=argparse.ArgumentParser();p.add_argument('sites',nargs='*');a=p.parse_args();wanted=set(a.sites)
rows=[r for r in rows if r['house']=='free' and (not wanted or r['name'].lower().replace(' ','-')in wanted)]
ns=importlib.util.spec_from_file_location('north',root/'tools/campaign-art/site-castle-recipes-north.py');north=importlib.util.module_from_spec(ns);ns.loader.exec_module(north)
ss=importlib.util.spec_from_file_location('south',root/'tools/campaign-art/site-castle-recipes-south.py');south=importlib.util.module_from_spec(ss);ss.loader.exec_module(south)
for row in rows:
 slug=row['name'].lower().replace(' ','-')
 if slug=='northpass':r=m.northpass()
 elif row['i'] in north.BUILDERS:r=north.BUILDERS[row['i']](m.Castle,row)
 else:r=south.build_south(m.Castle,[row])[0]
 for k,v in old[slug].items():
  if k not in r:r[k]=v
 old[slug]=r
 q=r['stageOneSettlement'];print(slug,'native projected',q['newProjectedAlpha'],'old',q['oldAlpha'],'ratio',round(q['newProjectedAlpha']/q['oldAlpha'],2),'homes',q['homeCount'],'promoted',q['promoted'],'bytes',r['bytes'],flush=True)
meta.write_text(json.dumps(sorted(old.values(),key=lambda r:r['siteIndex']),indent=2)+'\n')

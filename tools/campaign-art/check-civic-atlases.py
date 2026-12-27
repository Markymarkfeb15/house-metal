"""Validate all native civic atlas frames/metadata and adjacent distinct tiers."""
from pathlib import Path
from PIL import Image
import json,hashlib
rows=[]
for variant,nturns in [('halls',2),('compact',1)]:
 for p in sorted(Path('assets/battle3d/still').glob('castle-campaign-civic-'+variant+'-*.json')):
  j=json.load(open(p));im=Image.open(p.with_suffix('.webp')).convert('RGBA');mask=Image.open(p.with_name(p.stem+'-mask.webp')).convert('RGBA')
  assert im.size==mask.size==(j['w'],j['h']);assert j['ppm']==24;assert len(j['pics'])==24*nturns
  hashes={}
  for k,f in j['pics'].items():
   x,y,w,h,ox,oy=f;assert x>=0 and y>=0 and x+w<=j['w'] and y+h<=j['h']
   a=im.crop((x,y,x+w,y+h));assert a.getbbox() is not None;hashes[k]=hashlib.sha256(a.tobytes()).hexdigest()
  for kind in ['armory','stables','magetower','barracks']:
   for r in range(nturns):
    a=[hashes[f'{kind}-{n}-{r}'] for n in range(1,7)];assert len(set(a))==6,(p,kind,r)
  rows.append(dict(variant=variant,house=p.stem.split('-')[-1],pictures=24*nturns,decodedBytes=im.width*im.height*8,sourceBytes=sum(q.stat().st_size for q in [p,p.with_suffix('.webp'),p.with_name(p.stem+'-mask.webp')]),width=im.width,height=im.height))
assert len(rows)==32
summary=dict(sheets=len(rows),houses=16,renders=sum(r['pictures'] for r in rows),adjacentDistinct=16*4*3*5,maxDecodedBytes=max(r['decodedBytes'] for r in rows),allDecodedBytes=sum(r['decodedBytes'] for r in rows),sourceBytes=sum(r['sourceBytes'] for r in rows),rows=rows)
Path('proof/atlas-validation-grand.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='rows'},indent=2))

"""Measure actual native neutral first-stage occupancy and complete structures."""
import argparse,importlib.util,json,math
from pathlib import Path
from PIL import Image
import numpy as np
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--write',action='store_true');ap.add_argument('--report',type=Path);a=ap.parse_args()
root=Path(__file__).resolve().parents[2];art=root/'assets/battle3d/still';source=root/'tools/campaign-art';p=source/'site-castle-structures.json';meta=json.loads(p.read_text());lookup={x['site']:x for x in meta}
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('site_generators',source/'make-site-castles.py');north=load('north',source/'site-castle-recipes-north.py');south=load('south',source/'site-castle-recipes-south.py')
def count(c,*args,**kw):return [x['name'] for x in c._neutralGroups if x['stage']==1 and x['name'] in ('keep','squaretower','roundtower')]
m.Castle.finish=count
results=[];errors=[]
for row in json.loads((source/'site-castle-designs.json').read_text()):
 if row['house']!='free':continue
 slug=row['name'].lower().replace(' ','-');r=lookup[slug];q=r['stageOneSettlement']
 if slug=='northpass':orig=m.northpass()
 elif row['i'] in north.BUILDERS:orig=north.BUILDERS[row['i']](m.Castle,row)
 else:orig=south.build_south(m.Castle,[row])[0]
 moved=[x['type'] for x in q['promoted'] if x['type'] in ('keep','squaretower','roundtower')]
 total=len(orig)+len(moved)+q['homeCount']+(slug=='redcliff')
 n=math.sin((row['i']+1)*91.7+(7391+3)*17.3)*43758.5453;v='abcde'[int((n-math.floor(n))*5)]
 assert v==q['oldVariant']
 oldId='castle-campaign-start-free-'+v;f=art/oldId;oj=json.loads(f.with_suffix('.json').read_text());oldim=np.array(Image.open(f.with_suffix('.webp')).convert('RGBA'));x,y,w,h,*_=oj['pics']['1'];oldAlpha=int(np.count_nonzero(oldim[y:y+h,x:x+w,3]>128))
 assert oldAlpha==q['oldAlpha']
 f=art/r['id'];j=json.loads(f.with_suffix('.json').read_text());im=np.array(Image.open(f.with_suffix('.webp')).convert('RGBA'));mask=np.array(Image.open(str(f)+'-mask.webp').convert('RGBA'))
 assert im.shape==mask.shape and len(j['pics'])==3
 views=[]
 for stage in '123':
  sx,sy,sw,sh,*_=j['pics'][stage];pixels=im[sy:sy+sh,sx:sx+sw];mview=mask[sy:sy+sh,sx:sx+sw];active=(mview[:,:,3]>0)&(mview[:,:,0]>0)
  views.append({'stage':int(stage),'alpha128':int(np.count_nonzero(pixels[:,:,3]>128)),'ownerMaskPixels':int(np.count_nonzero(active)),'crop':[sw,sh]})
 ratio=views[0]['alpha128']/oldAlpha
 if ratio<.58 or total<3 or not (views[2]['alpha128']>views[1]['alpha128']>views[0]['alpha128']) or any(x['ownerMaskPixels']<1 for x in views):errors.append(slug)
 results.append({'site':slug,'siteIndex':row['i'],'oldVariant':oldId,'oldStage':'1','newId':r['id'],'oldAlpha128':oldAlpha,'oldCrop':[w,h],'newViews':views,'ratio':ratio,'originalComplete':orig,'promotedComplete':moved,'newServiceHomes':q['homeCount'],'newGuardTower':slug=='redcliff','stageOneCompleteStructures':total})
 if a.write:q.update(completeStructures=total,nativeAlpha128=views[0]['alpha128'],nativeRatio=ratio)
res={'metric':'Seeded 13ppm stage1 native pixels with alpha > 128; old main donor IDs, matched camera','count':len(results),'minimum':min(x['ratio']for x in results),'median':float(np.median([x['ratio']for x in results])),'errors':errors,'records':results}
assert len(results)==38
if a.report:a.report.write_text(json.dumps(res,indent=2)+'\n')
if a.write:p.write_text(json.dumps(meta,indent=2)+'\n')
print('neutral native starts',len(results),'minimum',res['minimum'],'median',res['median'],'errors',errors)
assert not errors

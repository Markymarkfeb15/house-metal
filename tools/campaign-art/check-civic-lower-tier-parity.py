"""Compare native rendered lower tiers with an archived previous atlas revision.
Source streams/material exactness is separately checked against raw donors.
Usage: python tools/campaign-art/check-civic-lower-tier-parity.py previous.zip
"""
from PIL import Image
import json,numpy as np,io,zipfile,sys
from pathlib import Path
z=zipfile.ZipFile(sys.argv[1]);rows=[];mismatches=[]
for variant,nturns in [('halls',2),('compact',1)]:
 for p in sorted(Path('assets/battle3d/still').glob('castle-campaign-civic-'+variant+'-*.json')):
  h=p.stem.split('-')[-1];q=str(p.with_suffix(''))
  before=Image.open(io.BytesIO(z.read(q+'.webp'))).convert('RGBA');bj=json.loads(z.read(q+'.json'))['pics'];after=Image.open(q+'.webp').convert('RGBA');aj=json.load(open(q+'.json'))['pics']
  for k in ['armory','stables','magetower','barracks']:
   for level in range(1,6):
    for r in range(nturns):
     f=f'{k}-{level}-{r}';a=bj[f];b=aj[f]
     if a[2:]!=b[2:]:mismatches.append([variant,h,f,a,b]);continue
     A=np.array(before.crop((a[0],a[1],a[0]+a[2],a[1]+a[3]))).astype('i2');B=np.array(after.crop((b[0],b[1],b[0]+b[2],b[1]+b[3]))).astype('i2')
     alpha=(A[:,:,3]>10)|(B[:,:,3]>10);delta=np.abs(A-B);rows.append({'variant':variant,'house':h,'frame':f,'meanRGBA':float(delta[alpha].mean()),'maxRGBA':int(delta.max()),'changedAlphaPixels':int(np.count_nonzero(A[:,:,3]!=B[:,:,3]))})
summary={'framesCompared':len(rows),'cropPivotMismatches':mismatches,'maxMeanRGBA':max(x['meanRGBA'] for x in rows),'maxAlphaPixelsChanged':max(x['changedAlphaPixels'] for x in rows),'rows':rows}
print({k:v for k,v in summary.items() if k!='rows'})
Path('proof/landmark-native-lower-tier-render-parity.json').write_text(json.dumps(summary,indent=2)+'\n')
assert len(rows)==960 and not mismatches and summary['maxAlphaPixelsChanged']==0

"""Check native atlas bounds, masks, pivots, and earlier prototype view continuity."""
import json,hashlib,sys
from pathlib import Path
from PIL import Image
import numpy as np
root=Path('assets/battle3d/still');old=Path(sys.argv[1]) if len(sys.argv)>1 else None;out=Path(sys.argv[2]) if len(sys.argv)>2 else None
rows=[];parity=[]
for p in sorted(root.glob('castle-campaign-civic-special-*.json')):
 base=p.stem;j=json.load(open(p));im=Image.open(p.with_suffix('.webp')).convert('RGBA');mask=Image.open(root/(base+'-mask.webp')).convert('RGBA');assert im.size==mask.size==(j['w'],j['h']) and j['ppm']==24
 expect={f'{r}-{l}-{v}' for r in ['stables-long','magetower-rooftop'] for l in range(1,7) for v in range(2)};assert set(j['pics'])==expect
 for name,(x,y,w,h,ox,oy) in j['pics'].items():
  assert x>=0 and y>=0 and x+w<=j['w'] and y+h<=j['h'] and w>0 and h>0 and 0<=ox<=w and 0<=oy<=h
  assert im.crop((x,y,x+w,y+h)).getchannel('A').getbbox() and mask.crop((x,y,x+w,y+h)).getchannel('A').getbbox()
 rows.append({'sheet':base,'views':len(j['pics']),'size':[j['w'],j['h']],'bytes':sum(q.stat().st_size for q in [p,p.with_suffix('.webp'),root/(base+'-mask.webp')])})
 if old and (old/p.name).exists():
  prev=json.load(open(old/p.name));previm=Image.open(old/p.with_suffix('.webp').name).convert('RGBA');prevmask=Image.open(old/(base+'-mask.webp')).convert('RGBA')
  for name,a in prev['pics'].items():
   b=j['pics'][name];assert a[2:]==b[2:],(base,name,a,b)
   def cut(im,q):x,y,w,h,_,_=q;return np.asarray(im.crop((x,y,x+w,y+h)),dtype=np.int16)
   aa,bb=cut(previm,a),cut(im,b);ma,mb=cut(prevmask,a),cut(mask,b);qual=(aa[:,:,3]>5)|(bb[:,:,3]>5);rgb=np.abs(aa[:,:,:3]-bb[:,:,:3])[qual];ad=np.abs(aa[:,:,3]-bb[:,:,3]);md=np.abs(ma[:,:,3]-mb[:,:,3]);parity.append({'sheet':base,'view':name,'identicalRGBA':bool(np.array_equal(aa,bb)),'meanVisibleRGBDelta':float(rgb.mean()),'maxAlphaDelta':int(ad.max()),'maxMaskAlphaDelta':int(md.max())})
print('native atlas sheets',len(rows),'views',sum(x['views'] for x in rows),'bytes',sum(x['bytes'] for x in rows),'prototype comparisons',len(parity),'identical',sum(x['identicalRGBA'] for x in parity),'max mean RGB delta',max((x['meanVisibleRGBDelta'] for x in parity),default=0),'max alpha delta',max((x['maxAlphaDelta'] for x in parity),default=0),'max mask alpha delta',max((x['maxMaskAlphaDelta'] for x in parity),default=0))
if out:out.write_text(json.dumps({'atlases':rows,'prototypeViewParity':parity},indent=2)+'\n')

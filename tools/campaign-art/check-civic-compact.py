"""Validate complete compact native atlas pack, measured slot geometry and reconstruction."""
from pathlib import Path
from PIL import Image
import json,numpy as np,sys,hashlib,collections
root=Path(__file__).resolve().parents[2];original=Path(sys.argv[1]);still=root/'assets/battle3d/still'
m=json.loads((root/'assets/battle3d/civic-compact-layouts.json').read_text());res=[];all_bytes=0;all_decoded=0;max_source=0;views=0;empty_slots=0;empty_masks=0;source_shas={}
def frame(im,p):x,y,w,h,ox,oy=p;return im.crop((x,y,x+w,y+h)),ox,oy
def bbox(layer):
 a,x,y=layer;return [-x,-y,a.width-x,a.height-y]
def draw(c,layer,anchor):
 a,x,y=layer;c.alpha_composite(a,(anchor[0]-x,anchor[1]-y))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for variant,stages in m['layouts'].items():
 name='castle-campaign-civic-'+variant.removeprefix('castle-campaign-');p=still/name;j=json.loads(p.with_suffix('.json').read_text());im=Image.open(p.with_suffix('.webp')).convert('RGBA');mask=Image.open(still/(name+'-mask.webp')).convert('RGBA')
 assert im.size==mask.size==(j['w'],j['h']) and j['ppm']==13
 all_bytes+=sum((still/(name+s)).stat().st_size for s in ['.json','.webp','-mask.webp']);decode=8*j['w']*j['h'];all_decoded+=decode;max_source=max(max_source,decode);assert decode<36_000_000
 orig=original/variant;oj=json.loads(orig.with_suffix('.json').read_text());oi=Image.open(orig.with_suffix('.webp')).convert('RGBA')
 source_shas[variant]={s:sha(original/(variant+s)) for s in ['.json','.webp','-mask.webp']}
 keys=[]
 for s,d in stages.items():
  keys.append(s+'-base');keys += [s+'-slot-'+str(i) for i in range(len(d['slots']))]+[c['view'] for c in d['cells']]
  old=frame(oi,oj['pics'][s]);base=frame(im,j['pics'][s+'-base']);slots=[frame(im,j['pics'][s+'-slot-'+str(i)]) for i in range(len(d['slots']))]
  bb=[bbox(x) for x in [old,base,*slots]];l,t=min(x[0] for x in bb),min(x[1] for x in bb);r,b=max(x[2] for x in bb),max(x[3] for x in bb)
  A=Image.new('RGBA',(r-l,b-t));B=A.copy();anchor=(-l,-t);draw(A,old,anchor);draw(B,base,anchor)
  for q in slots:
   if not np.any(np.array(q[0].getchannel('A'))>10):empty_slots+=1
   draw(B,q,anchor)
  av=np.array(A,dtype=np.int16);bv=np.array(B,dtype=np.int16);a=av[:,:,3]>20;c=bv[:,:,3]>20;union=a|c
  ma=float(np.mean(np.abs(av[:,:,:3]-bv[:,:,:3])[union]));xor=int(np.count_nonzero(a!=c));pct=100*xor/union.sum()
  res.append(dict(variant=variant,stage=s,meanColorDiff=round(ma,3),silhouetteXor=xor,xorPercent=round(pct,4),originalPixels=int(a.sum()),recombinedPixels=int(c.sum())))
  for k,cell in enumerate(d['cells']):
   masklayer=frame(im,j['pics'][cell['view']]);C=masklayer[0].getchannel('A')
   if not np.any(np.array(C)>10):empty_masks+=1
   # foreground mask cropped to cell screen (with 2px antialias margin)
   x,y,w,h,ox,oy=j['pics'][cell['view']];l,t,r,b=cell['screen'];assert (w==h==1 or (-ox>=13*l-3 and -oy>=13*t-3 and w-ox<=13*r+4 and h-oy<=13*b+4)),(variant,s,k)
 assert set(keys)==set(j['pics']),variant
 for k,v in j['pics'].items():
  x,y,w,h,ox,oy=v;assert x>=0 and y>=0 and w>0 and h>0 and x+w<=j['w'] and y+h<=j['h'],(variant,k,v)
 views+=len(keys)
assert len(m['layouts'])==82 and len(res)==114 and views==955
result={'sheets':82,'stages':len(res),'pictures':views,'compressedBytes':all_bytes,'maxSingleSourceBytes':max_source,'sumAllSourceBytes':all_decoded,'emptyOriginalSlots':empty_slots,'emptyOccluderMasks':empty_masks,'reconstruction':{'maxMeanColorDiff':max(x['meanColorDiff'] for x in res),'maxSilhouetteXorPercent':max(x['xorPercent'] for x in res),'meanSilhouetteXorPercent':sum(x['xorPercent'] for x in res)/len(res)},'samples':res,'originalStillSHA256':source_shas}
(root/'proof').mkdir(exist_ok=True)
(root/'proof'/'native-compact-QA.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('samples','originalStillSHA256')}))

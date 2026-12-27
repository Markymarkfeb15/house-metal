#!/usr/bin/env python3
"""One compact fit-view atlas, downsampled only from the exact native site stages.
No new silhouettes, rendering model, materials, or coordinates are synthesized.
The full 13ppm source sheets remain authoritative at detailed game zoom.
"""
import json
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'assets/battle3d/still'
ID='castle-campaign-site-overview'
PPM=4
source=json.loads((ROOT/'tools/campaign-art/site-castle-structures.json').read_text())
cells=[]
for row in source:
    name=row['id']
    meta=json.loads((DIR/(name+'.json')).read_text())
    assert meta['ppm']==13 and set(meta['pics'])=={'1','2','3'}
    color=Image.open(DIR/(name+'.webp')).convert('RGBA')
    mask=Image.open(DIR/(name+'-mask.webp')).convert('RGBA')
    for stage,f in sorted(meta['pics'].items()):
        x,y,w,h,ox,oy=f
        fac=PPM/meta['ppm']
        nw,nh=max(1,round(w*fac)),max(1,round(h*fac))
        c=color.crop((x,y,x+w,y+h)).resize((nw,nh),Image.Resampling.LANCZOS)
        # Average mask coverage across the same small source sample. The native
        # painter applies the continuous mask weight, preserving fractional tint.
        m=mask.crop((x,y,x+w,y+h)).resize((nw,nh),Image.Resampling.BOX)
        cells.append((name+'-'+stage,c,m,round(ox*fac),round(oy*fac)))
# Stable shelf packing; actual per-cell pivot offsets remain signed where needed.
W=1536;pad=2;x=y=pad;rowh=0;positions=[]
for name,c,m,ox,oy in cells:
    w,h=c.size
    if x+w+pad>W:x=pad;y+=rowh+pad;rowh=0
    positions.append((name,x,y,c,m,ox,oy));x+=w+pad;rowh=max(rowh,h)
H=y+rowh+pad
assert H<=2048 and W*H*8<18*1024*1024
color=Image.new('RGBA',(W,H),(0,0,0,0));mask=Image.new('RGBA',(W,H),(0,0,0,0));pics={}
for name,x,y,c,m,ox,oy in positions:
    color.paste(c,(x,y));mask.paste(m,(x,y));pics[name]=[x,y,*c.size,ox,oy]
# Fit color uses high-quality RGB compression with lossless alpha; the tint
# coverage mask is fully lossless. Source full-resolution art is untouched.
color.save(DIR/(ID+'.webp'),'WEBP',quality=90,alpha_quality=100,method=6)
mask.save(DIR/(ID+'-mask.webp'),'WEBP',lossless=True,method=5)
meta={'w':W,'h':H,'ppm':PPM,'pics':pics}
(DIR/(ID+'.json')).write_text(json.dumps(meta,separators=(',',':'))+'\n')
print(len(pics),'exact native frames',W,H,'decoded color+mask bytes',W*H*8,'compressed source bytes',sum((DIR/(ID+x)).stat().st_size for x in ('.json','.webp','-mask.webp')))

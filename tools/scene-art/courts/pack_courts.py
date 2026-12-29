"""Pack the nine backgrounds and twelve transparent game-lord poses.
Usage: python pack_courts.py /path/to/SCENE_WORK/out
The small doorway montage is generated from the three humble halls. The existing
hall manifest comes from throne-room.js, not a new copy of its original images.
"""
import sys,os,re,json
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[3]
A=root/'assets/scenes';W=Path(sys.argv[1]);data={}
def packed(im,p,quality,alpha=False):
    im=im.convert('RGBA' if alpha else 'RGB');im.thumbnail((2000,2000),Image.Resampling.LANCZOS)
    while True:
        im.save(p,quality=quality,method=6,alpha_quality=92)
        if p.stat().st_size<=420_000:break
        quality-=5
        if quality<35:raise RuntimeError(f'{p.name} exceeds picture budget')
    print(p.name,im.size,p.stat().st_size)
for h in (3,8,9):
    for t in (1,2,3):packed(Image.open(W/f'court-{h}-{t}.png'),A/f'court-{h}-{t}.webp',84)
    for i in range(4):packed(Image.open(W/f'ruler-{h}-{i}.png'),A/f'ruler-{h}-{i}.webp',88,True)
    data[h]=json.loads((W/f'ruler-{h}.json').read_text())
# Small, low-decode preview for the button; only the displayed court background is large.
im=Image.new('RGB',(720,170))
for j,h in enumerate((3,8,9)):
    pic=Image.open(A/f'court-{h}-1.webp');pic=pic.crop((0,round(pic.height*.25),pic.width,round(pic.height*.95)));pic.thumbnail((240,170),Image.Resampling.LANCZOS)
    im.paste(pic,(j*240,(170-pic.height)//2))
packed(im,A/'court-door.webp',78)
s=(A/'rival-courts.js').read_text()
hall=json.loads(re.search(r'/\*@lords\*/(\{.*?\});',(A/'throne-room.js').read_text()).group(1))
available=[h for h in (0,10,11,12,13,14) if all((A/f'hall-{h}-{lv}.webp').exists() for lv in range(1,7))]
for tag,value in [('courts',data),('halls',hall),('available-halls',available)]:
    s=re.sub(r'(/\*@'+tag+r'\*/)[^;]*;',lambda m:m.group(1)+json.dumps(value,separators=(',',':'))+';',s,count=1)
(A/'rival-courts.js').write_text(s)

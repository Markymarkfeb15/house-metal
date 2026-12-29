"""Pack the nine portrait backgrounds, twelve removable game-lord poses and six
playable houses' portrait crops from their unchanged throne-room originals.
Usage: python pack_courts.py /path/to/SCENE_WORK/out
Run with --reuse-only to refresh the crops when Claude updates a throne-room hall.
"""
import sys,re,json
from pathlib import Path
from PIL import Image, ImageFilter
root=Path(__file__).resolve().parents[3]
A=root/'assets/scenes';W=Path(sys.argv[1]);data={};ratio=1080/1900
reuse_only='--reuse-only' in sys.argv
def packed(im,p,quality,alpha=False,denoise=False):
    im=im.convert('RGBA' if alpha else 'RGB');im.thumbnail((2000,2000),Image.Resampling.LANCZOS)
    if denoise:
        # The native Cycles renderer also works on free system builds lacking
        # OIDN. Remove single-pixel sample noise before WebP compression.
        im=im.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.42))
    while True:
        im.save(p,quality=quality,method=6,alpha_quality=92)
        if p.stat().st_size<=180_000:break
        quality-=4
        if quality<26:raise RuntimeError(f'{p.name} exceeds portrait picture budget')
    print(p.name,im.size,p.stat().st_size,quality)
if not reuse_only:
    for h in (3,8,9):
        for t in (1,2,3):
            im=Image.open(W/f'court-{h}-{t}.png')
            if im.size!=(1080,1900):raise ValueError(f'court {h}/{t} has size {im.size}')
            packed(im,A/f'court-{h}-{t}.webp',84,denoise=True)
        for i in range(4):packed(Image.open(W/f'ruler-{h}-{i}.png'),A/f'ruler-{h}-{i}.webp',88,True)
        data[h]=json.loads((W/f'ruler-{h}.json').read_text())
    # Door glimpse: the three humble courts, cropped near their thrones.
    im=Image.new('RGB',(720,170))
    for j,h in enumerate((3,8,9)):
        pic=Image.open(A/f'court-{h}-1.webp')
        # 240:170 crop from the center of the portrait's architecture.
        half=pic.width*170/240/2;cy=pic.height*.42
        pic=pic.crop((0,round(cy-half),pic.width,round(cy+half))).resize((240,170),Image.Resampling.LANCZOS)
        im.paste(pic,(j*240,0))
    packed(im,A/'court-door.webp',78)
s=(A/'rival-courts.js').read_text()
hall=json.loads(re.search(r'/\*@lords\*/(\{.*?\});',(A/'throne-room.js').read_text()).group(1))
available=[h for h in (0,10,11,12,13,14) if all((A/f'hall-{h}-{lv}.webp').exists() for lv in range(1,7))]
reused={}
for h in available:
    reused[h]=[]
    x,y,w,ht=hall[str(h)][0];ch=ht/.25
    for lv in range(1,7):
        im=Image.open(A/f'hall-{h}-{lv}.webp')
        # The seated pose and the real architectural backdrop share one crop;
        # the original throne-room pictures are never changed.
        cw=ch*ratio/(im.width/im.height)
        yy=y+[0,.0196,.0196,.0098,0,-.0098,-.0197][lv]
        cx=x+w/2-cw/2;cy=yy-.389*ch
        crop=[cx,cy,cw,ch];reused[h].append([round(v,7) for v in crop])
        pic=im.transform((1080,1900),Image.Transform.EXTENT,
                         (cx*im.width,cy*im.height,(cx+cw)*im.width,(cy+ch)*im.height),Image.Resampling.BICUBIC)
        packed(pic,A/f'court-hall-{h}-{lv}.webp',84)
pairs=[('halls',hall),('available-halls',available),('reused',reused)]
if not reuse_only:pairs.append(('courts',data))
for tag,value in pairs:
    s=re.sub(r'(/\*@'+tag+r'\*/)[^;]*;',lambda m:m.group(1)+json.dumps(value,separators=(',',':'))+';',s,count=1)
(A/'rival-courts.js').write_text(s)

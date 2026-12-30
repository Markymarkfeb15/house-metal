"""Pack only S2's new native portrait courts; preserve all S1 manifest entries and images."""
import sys,re,json
from pathlib import Path
from PIL import Image,ImageFilter
root=Path(__file__).resolve().parents[3];A=root/'assets/scenes';W=Path(sys.argv[1]);houses=list(map(int,sys.argv[2:])) or [1,2,4,5,6,7]
def packed(im,p,quality,alpha=False,denoise=False):
 im=im.convert('RGBA' if alpha else 'RGB');im.thumbnail((2000,2000),Image.Resampling.LANCZOS)
 if denoise:im=im.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.42))
 while True:
  im.save(p,quality=quality,method=6,alpha_quality=92)
  if p.stat().st_size<=180000:break
  quality-=4
  if quality<26:raise RuntimeError(p.name+' exceeds portrait picture budget')
 print(p.name,im.size,p.stat().st_size,quality)
p=A/'rival-courts.js';s=p.read_text();rg=r'(/\*@courts\*/)(\{[^;]+\});';m=re.search(rg,s);data=json.loads(m.group(2))
for h in houses:
 for t in (1,2,3):
  im=Image.open(W/f'court-{h}-{t}.png');assert im.size==(1080,1900);packed(im,A/f'court-{h}-{t}.webp',84,denoise=True)
 for i in range(4):packed(Image.open(W/f'ruler-{h}-{i}.png'),A/f'ruler-{h}-{i}.webp',88,True)
 data[str(h)]=json.loads((W/f'ruler-{h}.json').read_text())
p.write_text(re.sub(rg,lambda m:m.group(1)+json.dumps(data,separators=(',',':'))+';',s,count=1))

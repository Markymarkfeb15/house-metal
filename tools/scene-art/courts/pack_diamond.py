from pathlib import Path
from PIL import Image,ImageFilter
import json,hashlib
r=Path(__file__).resolve().parents[3];W=r/'work';A=r/'assets/scenes'
log={}
def pack(src,dst,alpha=False,quality=86):
 im=Image.open(src).convert('RGBA' if alpha else 'RGB')
 if not alpha:assert im.size==(1080,1900)
 # Same packer denoising convention as S2 because this Blender has no OIDN.
 if not alpha:im=im.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.42))
 while True:
  im.save(dst,quality=quality,method=6,alpha_quality=92)
  if dst.stat().st_size<=180000:break
  quality-=4
  if quality<26:raise RuntimeError(str(dst))
 w,h=Image.open(dst).size;assert (w,h)==im.size
 log[dst.name]={'dimensions':[w,h],'bytes':dst.stat().st_size,'quality':quality,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()}
 if alpha:assert Image.open(dst).getchannel('A').getextrema()==(0,255)
for t in range(1,4):pack(W/f'court-diamond-{t}.png',A/f'court-15-{t}.webp')
if (W/'ruler-diamond.json').exists():
 for i in range(4):pack(W/f'ruler-diamond-{i}.png',A/f'ruler-15-{i}.webp',True,88)
 (A/'diamond-actors.json').write_text((W/'ruler-diamond.json').read_text())
(r/'logs/pack.json').write_text(json.dumps(log,indent=2));print(json.dumps(log,indent=2))

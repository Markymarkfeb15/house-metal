from pathlib import Path
from PIL import Image
import json,hashlib,sys
r=Path(__file__).resolve().parents[3];W=r/'work';A=r/'assets/scenes'
selected=list(map(int,sys.argv[1:])) or [0,1,2]
for i in selected:
 im=Image.open(W/f'ruler-diamond-{i}.png').convert('RGBA');quality=88;dst=A/f'ruler-15-{i}.webp'
 assert im.getchannel('A').getextrema()==(0,255)
 while True:
  im.save(dst,quality=quality,method=6,alpha_quality=92)
  if dst.stat().st_size<=180000:break
  quality-=4
  assert quality>=26
(A/'diamond-actors.json').write_text((W/'ruler-diamond.json').read_text())
log={}
for p in sorted(A.glob('*.webp')):
 im=Image.open(p);im.load()
 if p.name.startswith('court'):assert im.size==(1080,1900)
 else:assert im.getchannel('A').getextrema()==(0,255)
 assert p.stat().st_size<=180000
 log[p.name]={'dimensions':im.size,'size_bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(r/'logs/pack.json').write_text(json.dumps(log,indent=2))
print(json.dumps(log,indent=2))

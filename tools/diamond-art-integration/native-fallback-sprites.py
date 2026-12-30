"""Crop actual native baked standing frame into old 2D fallback sprite slot; no character recreation."""
from PIL import Image,ImageDraw
from pathlib import Path
import hashlib,json
p=Path('tools/diamond-art-integration/portrait-map.json');d=json.loads(p.read_text());alt={};proof=Image.new('RGB',(1400,680),'#202930');draw=ImageDraw.Draw(proof)
for i,n in enumerate(['Chase','Martha','Charlie','Ava']):
 for sec in [False,True]:
  if sec and n=='Ava':continue
  slug='lord-15-'+n.lower()+('-second' if sec else '');f=Path('assets/battle3d/close')/(slug+'.json');j=json.loads(f.read_text());im=Image.open(f.with_suffix('.webp')).convert('RGBA');x,y,w,h,*_=j['frames'][1];c=im.crop((x,y,x+w,y+h));c.thumbnail((288,288),Image.Resampling.LANCZOS);cv=Image.new('RGBA',(320,320));cv.paste(c,((320-c.width)//2,(320-c.height)//2));temp=Path('assets/art')/(slug+'-temp.webp');cv.save(temp,'WEBP',quality=94,method=6);hash=hashlib.sha256(temp.read_bytes()).hexdigest()[:16];name=temp.with_name(hash+'.webp');temp.rename(name);(alt if sec else d)[n]={'weapon':{'Chase':'Twin Scimitars','Martha':'Boulder Throw','Charlie':'Lightning'}.get(n),'sprite':str(name)} if sec else {**d[n],'sprite':str(name)}
  x0=i*350+15;y0=sec*335+23;proof.paste(cv,(x0,y0),cv);draw.text((x0,y0-14),n+(' secondary' if sec else ' primary'),fill='white')
p.write_text(json.dumps(d,indent=2));Path('tools/diamond-art-integration/secondary-sprite-map.json').write_text(json.dumps(alt,indent=2));proof.save('diamond-fallback-sprites-proof.png')

"""Pack only Diamond's playable hall assets. Other houses/levels and original
scene metadata must stay byte-identical. Optional standalone OIDN is used on the
RGB room images when the Blender build could not denoise; no actor alpha is edited.

Usage: SCENE_WORK=... OIDN_DENOISE=/path/to/oidnDenoise python pack_diamond_throne.py [level ...]
"""
import os,sys,subprocess,tempfile,json,re
from pathlib import Path
from PIL import Image
import numpy as np
W=Path(os.environ['SCENE_WORK']);A=Path(__file__).resolve().parent.parent.parent/'assets/scenes'

def denoise(source):
    im=Image.open(source).convert('RGB');tool=os.environ.get('OIDN_DENOISE')
    if not tool:return im
    with tempfile.TemporaryDirectory(dir=W) as td:
        i=Path(td)/'in.pfm';o=Path(td)/'out.pfm'
        a=np.asarray(im,dtype=np.float32)/255
        i.write_bytes(f'PF\n{im.width} {im.height}\n-1.0\n'.encode()+np.flipud(a).astype('<f4').tobytes())
        subprocess.run([tool,'--device','cpu','--filter','RT','--ldr',str(i),'--srgb','--quality','high','--threads','2','--output',str(o)],check=True,stdout=subprocess.DEVNULL)
        with o.open('rb') as f:
            assert f.readline().strip()==b'PF';w,h=map(int,f.readline().split());scale=float(f.readline());raw=np.frombuffer(f.read(),dtype='<f4' if scale<0 else '>f4').reshape(h,w,3)
        assert (w,h)==im.size
        return Image.fromarray(np.uint8(np.clip(np.flipud(raw)*255+.5,0,255)))

def pack_image(im,p,quality=80,alpha=False):
    # Same per-picture budget as the native hall test; never change resolution
    # except its separately cropped door preview.
    while quality>=55:
        im.save(p,quality=quality,method=6,alpha_quality=90)
        if p.stat().st_size<420000:break
        quality-=5
    else:raise RuntimeError('Image exceeds phone decode budget: '+str(p))
    print(p.name,im.size,p.stat().st_size,'bytes Q'+str(quality))

for level in map(int,sys.argv[1:] or list(range(1,7))):
    im=denoise(W/f'h15-{level}.png');assert im.size==(1980,1188)
    pack_image(im,A/f'hall-15-{level}.webp')
    w,h=im.size;door=im.crop((int(w*.06),int(h*.24),int(w*.94),int(h*.24+w*.88*.27))).resize((800,216),Image.Resampling.BICUBIC)
    pack_image(door,A/f'door-15-{level}.webp',quality=78)
d=json.loads((W/'lords/15.json').read_text())
for i in range(4):
    im=Image.open(W/f'lords/15-{i}.png').convert('RGBA');assert im.getextrema()[3][0]==0 and im.getextrema()[3][1]==255
    pack_image(im,A/f'lord-15-{i}.webp',quality=84,alpha=True)
p=A/'throne-room.js';s=p.read_text()
m=re.search(r'/\*@lords\*/(\{.*?\});',s);old=json.loads(m[1])
old['15']=[[d['lords'][str(i)][k] for k in 'xywh'] for i in range(4)]
s=s[:m.start(1)]+json.dumps(old,separators=(',',':'))+s[m.end(1):]
assert json.loads(re.search(r'/\*@seat\*/(\{.*?\});',s)[1])==d['seat'],'Diamond changed the native seats'
p.write_text(s)

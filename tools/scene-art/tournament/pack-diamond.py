"""Append only House Diamond's native tournament art; never rewrite accepted house 0–14 atlases."""
from pathlib import Path
import json,os,re
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[3];assets=root/'assets/scenes'
out=Path(os.environ.get('SCENE_WORK','/tmp/s3work'))/'out'
# Reuse the exact accepted warm rim/ground bounce finish without running its whole packer.
source=(Path(__file__).parent/'pack-refinements.py').read_text()
exec(source[source.index('def image_save'):source.index('js=assets/')])
js=assets/'grand-tournament.js';s=js.read_text()
actors=json.loads(re.search(r'/\*@actors\*/(.*?), VENUES=',s).group(1))
castles=json.loads(re.search(r'/\*@castles\*/(.*?);\nconst REFINED=',s).group(1))
names=sorted(p.stem for p in out.glob('lord-15-*.json'));assert len(names)==4
for slot,n in enumerate(names):
    actors[n]={**json.loads((out/(n+'.json')).read_text()),'slot':slot,'house':15}
for view,sz in [('front',(360,420)),('back',(360,420)),('champion',(340,420))]:
    atlas=Image.new('RGBA',(2*sz[0],2*sz[1]))
    for slot,n in enumerate(names):
        im=Image.open(out/(n+'-'+view+'.png')).convert('RGBA')
        if view!='champion' and not actors[n].get('creature'):im=solid_mount(im,actors[n][view],actors[n]['horseScale'])
        atlas.paste(im,(slot%2*sz[0],slot//2*sz[1]))
    image_save(atlas,assets/f'joust-{view}-15.webp',method=4)
castles['15']=json.loads((out/'castle-15.json').read_text())
image_save(Image.open(out/'castle-15.png').convert('RGBA').resize((250,188),Image.Resampling.LANCZOS),assets/'joust-castle-15.webp')
for label,data,after in [('actors',actors,', VENUES='),('castles',castles,r';\nconst REFINED=')]:
    s,n=re.subn(r'/\*@'+label+r'\*/.*?(?='+after+r')',lambda _:f'/*@{label}*/'+json.dumps(data,separators=(',',':')),s,count=1)
    assert n==1
js.write_text(s)
print('Packed four exact Diamond actor records, three atlases and one Diamond castle')

"""Pack bounded native renders into scene sprite sheets. Run after actors/venue."""
import json,glob,os,re
from pathlib import Path
from PIL import Image
out=Path(os.environ.get('SCENE_WORK','/tmp/s3work'))/'out'
root=Path(__file__).resolve().parents[3]
assets=root/'assets/scenes'
def save(im,name):
    dest=assets/(name+'.webp')
    for q in (87,82,77,70,62,54,46):
        im.save(dest,format='WEBP',quality=q,method=6)
        if dest.stat().st_size<420000:break
    assert dest.stat().st_size<420000,(name,dest.stat().st_size)
def read(name):return json.loads((out/(name+'.json')).read_text())
actors={};venues={};castles={}
for h in range(15):
    names=sorted(p.stem for p in out.glob(f'lord-{h}-*.json'))
    assert len(names)==4,(h,names)
    for direction,size in [('front',(360,420)),('back',(360,420)),('champion',(340,420))]:
        atlas=Image.new('RGBA',(size[0]*2,size[1]*2))
        for slot,name in enumerate(names):
            im=Image.open(out/(name+'-'+direction+'.png')).convert('RGBA')
            assert im.size==size,(name,im.size)
            atlas.paste(im,(slot%2*size[0],slot//2*size[1]))
            actors[name]={**read(name),'slot':slot,'house':h}
        save(atlas,f'joust-{direction}-{h}')
atlas=Image.new('RGBA',(1250,564))
for h in range(15):
    im=Image.open(out/f'castle-{h}.png').convert('RGBA').resize((250,188),Image.Resampling.LANCZOS)
    atlas.paste(im,(h%5*250,h//5*188))
    castles[h]=read(f'castle-{h}')
save(atlas,'joust-castles')
for t in range(1,4):
    venues[t]=read(f'venue-{t}')
    for thing in ['ground','stands']:
        save(Image.open(out/f'lists-{thing}-{t}.png').convert('RGBA'),f'joust-{thing}-{t}')
im=Image.open(out/'lance.png').convert('RGBA');box=im.getbbox();im=im.crop(box);save(im,'joust-lance')
im=Image.open(out/'laurel.png').convert('RGBA');im=im.crop(im.getbbox());save(im,'joust-laurel')
g=Image.open(out/'lists-ground-3.png').convert('RGBA');g.alpha_composite(Image.open(out/'lists-stands-3.png').convert('RGBA'));save(g.crop((80,150,820,520)).resize((560,280)), 'joust-door')
p=assets/'grand-tournament.js';s=p.read_text()
for label,data in [('actors',actors),('venues',venues),('castles',castles)]:
    pattern=r'/\*@'+label+r'\*/.*?(?=, (?:VENUES|CASTLES)=|;\nconst drawer)'
    s,n=re.subn(pattern,lambda _:f'/*@{label}*/'+json.dumps(data,separators=(',',':')),s,count=1)
    assert n==1,label
p.write_text(s)
print('Packed',len(actors),'native lords;',sum(p.stat().st_size for p in assets.glob('joust-*.webp')),'bytes')

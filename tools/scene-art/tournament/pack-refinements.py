"""Pack the four S3 review refinements only. Native actor poses and upper pixels stay intact.
With --packed-base rebuild lower-leg finishing from the original S3 git tree (not from
already finished sprites). Otherwise read each raw mounted PNG from SCENE_WORK/out.
"""
import argparse,io,json,os,re,subprocess,sys
from pathlib import Path
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[3];assets=root/'assets/scenes'
out=Path(os.environ.get('SCENE_WORK','/tmp/s3work'))/'out'
p=argparse.ArgumentParser();p.add_argument('--packed-base',default=None);p.add_argument('--mounts-only',action='store_true');args=p.parse_args()
base=args.packed_base
def image_save(im,path,maxbytes=180000,method=6):
    for lossless,q in [(True,100),(False,94),(False,88),(False,82),(False,76),(False,70)]:
        im.save(path,format='WEBP',lossless=lossless,quality=q,method=method)
        if path.stat().st_size<maxbytes:return
    raise ValueError((path,path.stat().st_size))
def solid_mount(im,pose,scale):
    """Finish the original antialiased, physically rendered legs, not an invented figure.
    Only the lowest native mount region is touched. The dense part of the silhouette stays
    fully opaque down to the hoof; warm ground bounce and a narrow inner rim preserve hoof/leg contrast in sun and shade.
    No pixel outside the native nonzero coverage mask is created.
    """
    ar=np.array(im.convert('RGBA'));h,w=ar.shape[:2];gy=pose['ground'][1]*h
    t=np.clip((np.arange(h)-gy+.16*h*scale/.82)/(.14*h*scale/.82),0,1)[:,None]
    mask=ar[:,:,3]>0
    # Natural edge coverage remains on the outside; strengthen the dense silhouette,
    # including the native thin fetlock and hoof edges where WebP resampling washed them out.
    alpha=ar[:,:,3].astype(float);alpha+=(255-alpha)*(.55*t)*(alpha>=160)
    alpha=np.where((alpha>=223)&(t>.66),255,alpha)
    ar[:,:,3]=np.where(mask,np.rint(alpha),0).astype('uint8')
    c=ar[:,:,:3].astype(float)
    # A narrow inner rim is computed from native alpha coverage; no new geometry.
    original=np.array(im.convert('RGBA'))[:,:,3];pad=np.pad(original,2,constant_values=0)
    mn=np.minimum.reduce([pad[0:h,2:w+2],pad[4:h+4,2:w+2],pad[2:h+2,0:w],pad[2:h+2,4:w+4]])
    rim=(1-mn.astype(float)/255)*(original>=190)
    blend=t[...,None]
    c=np.clip(c*(1-.04*blend)+blend*np.array([14,13,11])+blend*rim[...,None]*np.array([21,18,14]),0,255)
    ar[:,:,:3]=np.where(mask[...,None],np.rint(c),ar[:,:,:3]).astype('uint8')
    return Image.fromarray(ar,'RGBA')
js=assets/'grand-tournament.js';s=js.read_text();actors=json.loads(re.search(r'/\*@actors\*/(.*?), VENUES=',s).group(1))
for h in range(15):
    names=sorted((k for k,v in actors.items() if v['house']==h),key=lambda k:actors[k]['slot'])
    assert len(names)==4
    for direction in ['front','back']:
        dest=assets/f'joust-{direction}-{h}.webp'
        if base:
            raw=subprocess.check_output(['git','show',base+':'+str(dest.relative_to(root))],cwd=root)
            before=Image.open(io.BytesIO(raw)).convert('RGBA');assert before.size==(720,840)
        atlas=Image.new('RGBA',(720,840))
        for slot,name in enumerate(names):
            x,y=slot%2*360,slot//2*420
            im=before.crop((x,y,x+360,y+420)) if base else Image.open(out/(name+'-'+direction+'.png')).convert('RGBA')
            atlas.paste(solid_mount(im,actors[name][direction],actors[name]['horseScale']),(x,y))
        image_save(atlas,dest,method=4)
if args.mounts_only:sys.exit(0)
for name in ['fair','victory','laurel']:
    im=Image.open(out/(name+'-refined.png')).convert('RGBA')
    if name=='laurel':im=im.crop(im.getbbox())
    image_save(im,assets/f'joust-{name}.webp')
data={name:json.loads((out/(name+'-refined.json')).read_text()) for name in ['fair','victory']}
s,n=re.subn(r'/\*@refinements\*/.*?(?=;\nconst drawer)',lambda _:f'/*@refinements*/'+json.dumps(data,separators=(',',':')),s,count=1)
assert n==1
js.write_text(s)
print('Packed scoped S3 refinements; mount images and new native layers under 180 KB.')

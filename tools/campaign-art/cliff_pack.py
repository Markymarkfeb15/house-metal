# python cliff_pack.py in-prefix out-base  -> out-base.webp, out-base-roof.webp (roofs and banners alone, grey, for the owner's color) and a small pair, -far and -far-roof, for the zoomed-out map; prints size and the roof's corner
# The castle alone, with its shadow on the rock; the rock is the game's own mountain (see land() in cliff_kit.py).
import sys,numpy as np;from PIL import Image,ImageFilter
a,out=sys.argv[1:3];im=np.asarray(Image.open(a+'.png').convert('RGBA')).astype(float)/255;H,W=im.shape[:2]
m=np.asarray(Image.open(a+'-roof.png').convert('RGBA')).astype(float)/255;m=np.where(m[...,3]>0,m[...,0],0)
lit=[np.asarray(Image.open(f'{a}-lit{k}.png').convert('RGBA')).astype(float)/255 for k in(1,0)];lum=[q[...,:3].mean(-1)**2.2 for q in lit]
dark=np.where(lit[1][...,3]>.5,1-lum[0]/np.maximum(lum[1],.02),0).clip(0,1);dark=Image.fromarray((dark*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.6)).resize((W,H),Image.BICUBIC)
s=(np.asarray(dark)/255.-.06).clip(0,1)*.72;A=im[...,3];o=A+s*(1-A);rgb=(im[...,:3]*A[...,None]+np.array([22,30,42])/255*(s*(1-A))[...,None])/np.maximum(o,1e-4)[...,None]
base=Image.fromarray((np.dstack([rgb,o])*255).clip(0,255).astype('uint8'));g=im[...,:3].mean(-1)*1.15;rf=Image.fromarray((np.dstack([g,g,g,m*A])*255).clip(0,255).astype('uint8'));bb=rf.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
base.save(out+'.webp',quality=86,method=6);S=(W//3,H//3);base.resize(S,Image.LANCZOS).save(out+'-far.webp',quality=84,method=6);rf.resize(S,Image.LANCZOS).save(out+'-far-roof.webp',quality=82,method=6);rf.crop(bb).save(out+'-roof.webp',quality=84,method=6);print(out.split('/')[-1],base.size,'roof',list(bb[:2]),'art',base.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox())

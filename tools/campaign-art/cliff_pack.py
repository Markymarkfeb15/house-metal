# python cliff_pack.py in-prefix out-base  -> out-base.webp, out-base-roof.webp (roofs and banners alone, grey, for the owner's color); prints size and the roof's corner
import sys,numpy as np;from PIL import Image
a,out=sys.argv[1:3];im=np.asarray(Image.open(a+'.png').convert('RGBA')).astype(float);m=np.asarray(Image.open(a+'-roof.png').convert('RGB')).astype(float)[...,0]/255;f=np.asarray(Image.open(a+'-fade.png').convert('RGB')).astype(float)[...,0]/255
al=np.asarray(Image.open(a+'-fade.png').convert('RGBA')).astype(float)[...,3]/255;f=np.where(al>0,f/np.maximum(al,1e-3),0).clip(0,1);m=np.where(al>0,m/np.maximum(al,1e-3),0).clip(0,1)
# the rock also thins out toward the sides of the picture, along a ragged line
W=im.shape[1];x=np.minimum(np.arange(W),np.arange(W)[::-1])[None,:]/W;rng=np.random.default_rng(3);wave=np.interp(np.arange(im.shape[0]),np.arange(0,im.shape[0]+60,30),rng.random(len(np.arange(0,im.shape[0]+60,30))))[:,None]
e=((x-.012-.05*wave)/.09).clip(0,1);f=f*np.where(m>.5,1,e*e*(3-2*e));im[...,3]*=f;base=Image.fromarray(im.clip(0,255).astype('uint8'));g=im[...,:3].mean(-1)*1.15;r=np.dstack([g,g,g,m*im[...,3]]).clip(0,255).astype('uint8');rf=Image.fromarray(r);bb=rf.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
base.save(out+'.webp',quality=86,method=6);rf.crop(bb).save(out+'-roof.webp',quality=84,method=6);print(out.split('/')[-1],base.size,'roof',list(bb[:2]))

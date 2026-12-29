# pack_halls.py id ppm frame=picture ... : cuts rendered pictures into one still sheet (picture, owner's color mask, places). REN= where the renders are.
import sys,json,re,os,numpy as np
from PIL import Image
R=os.environ.get('REN','/tmp/b/');D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/battle3d/still/')
id,ppm,*S=sys.argv[1:];ppm=float(ppm);P=[]
for s in S:
    st,n=s.split('=');im=np.asarray(Image.open(R+n+'.png').convert('RGBA')).astype(float);m=np.asarray(Image.open(R+n+'-roof.png').convert('RGBA')).astype(float);al=m[...,3]/255;m=np.where(al>0,m[...,0]/255,0).clip(0,1)
    v=eval(re.search(r'VIEW (\(.*?\))',open(R+n+'.log').read())[1]);ppu=im.shape[1]/(v[1]-v[0]);g=im[...,:3].mean(-1,keepdims=True)*.92;im[...,:3]=im[...,:3]*(1-m[...,None])+g*m[...,None]
    A=Image.fromarray(im.clip(0,255).astype('uint8'));M=Image.fromarray(np.dstack([m*255,m*0,m*0]).astype('uint8'));k=ppm/ppu;z=(round(A.width*k),round(A.height*k));A=A.resize(z,Image.LANCZOS);M=M.resize(z,Image.LANCZOS)
    b=A.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();P.append((st,A.crop(b),M.crop(b),round(-v[0]*ppm-b[0]),round(v[3]*ppm-b[1])))
W=max(max(p[1].width for p in P),int(np.sqrt(sum((p[1].width+1)*(p[1].height+1) for p in P))*1.12));x=y=h=0;pics={};B=[]
for p in sorted(P,key=lambda p:-p[1].height):
    if x+p[1].width>W:x=0;y+=h+1;h=0
    B.append((p,x,y));pics[p[0]]=[x,y,p[1].width,p[1].height,p[3],p[4]];x+=p[1].width+1;h=max(h,p[1].height)
H=y+h;W=max(q[1]+q[0][1].width for q in B);O=Image.new('RGBA',(W,H));Q=Image.new('RGB',(W,H))
for p,x,y in B:O.paste(p[1],(x,y));Q.paste(p[2],(x,y))
O.save(D+id+'.webp',quality=88,method=6);Q.save(D+id+'-mask.webp',quality=80,method=4);json.dump({'v':1,'ppm':ppm,'w':W,'h':H,'pics':dict(sorted(pics.items()))},open(D+id+'.json','w'),separators=(',',':'))
print(id,W,H,'%.1f MB open'%(W*H*8/1e6),os.path.getsize(D+id+'.webp')//1024,'KB')

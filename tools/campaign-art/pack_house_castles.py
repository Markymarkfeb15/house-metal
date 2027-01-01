# The regular castles' pictures for the campaign map (HOUSE_CASTLES.md).
#   python pack_house_castles.py renders-dir [Castle Name ...]   packs the castles whose renders are in renders-dir (made by house_castles.py: <slug>-<level>[-snow].png, -roof.png, .log)
#   python pack_house_castles.py                                 only makes the small pictures for the far map again
# For each castle, level and season: a picture at 16 pixels a unit and one at 8 (assets/battle3d/still/castle-campaign-seat-...), each with the mask that says
# where the owner's color goes. Twelve small sheets hold every castle for the far map. assets/campaign3d/house-castles-art.js tells the game where everything is.
import sys,os,re,json,hashlib,numpy as np
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');D=os.path.join(ROOT,'assets/battle3d/still/');F=os.path.join(ROOT,'assets/campaign3d/house-castles-art.js');HEAD='// Written by tools/campaign-art/pack_house_castles.py. One line a castle: its gate, then for each level (s: winter) the size and foot point of its pictures.\nglobalThis.hmHouseCastles='
# where the street meets the castle's gate or bridge, in castle units from the middle: to the right, to the front
GATE={'Metalhold':(0,11.6),'Oakford':(0,9.9),'Ashenbank':(0,8.4),'Highmere':(12.4,.4),'Thornwall':(0,8.6),'Redwater':(0,9.9),'Stormhaven':(0,9.0),'Breakwater':(0,9.6),'Kingsrest':(0,9.8),'Windmere':(0,11.6),'Gullwatch':(0,9.4),'Elderwood':(0,9),'Southwatch':(14.2,0),'Crowfield':(13.6,0),'Stonehold':(0,12.6),'Charhold':(0,8.6),'Ashenhold':(0,8.6),'Northgale':(0,9.4),'Gloamwatch':(-9,9.7),'Coldwater':(0,9.6),'Vesperhold':(0,11.2),'Pinebarrow':(0,11.2),'Barleydale':(0,9.3)}
# castles with a file of their own (house-castles/<name>.py) say theirs there: NAME='Redcliff' and GATE=(0,9.5)
OWN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'house-castles')
for f in sorted(os.listdir(OWN)) if os.path.isdir(OWN) else []:
    if f.endswith('.py'):t=open(os.path.join(OWN,f)).read();GATE[re.search(r"^NAME='(.+?)'",t,re.M)[1]]=eval(re.search(r"^GATE=(\(.+?\))",t,re.M)[1])
PPM=16;FAR=4;KEYS=tuple(str(i)+s for s in('','s') for i in range(1,7));data=json.loads(open(F).read().split('hmHouseCastles=')[1].rstrip().rstrip(';')) if os.path.exists(F) else {'v':'','far':{},'seats':{}}
slug=lambda n:n.lower().replace(' ','-');stem=lambda n,k,half=0:D+'castle-campaign-seat-'+slug(n)+'-'+k[0]+('-snow' if 's' in k else '')+('-half' if half else '')
def save(im,m,f):im.save(f+'.webp',quality=86,method=6,alpha_quality=90);m.convert('RGB').save(f+'-mask.webp',quality=74,method=6)
def pack(R,n):
    # a look for each of the six levels: the gates of 1 to 3 are in house_rise.py, in house_small.py or in the castle's own file, 4 and 5 are a little smaller than 6 (house_castles.py)
    G=lambda f:re.search(r'^GATES=(.+)$',open(f).read(),re.M)[1];tools=os.path.dirname(OWN);own=os.path.join(OWN,slug(n)+'.py');rise=re.search(rf"^gate\('{slug(n)}',(.+)\)$",open(os.path.join(tools,'house_rise.py')).read(),re.M)
    s=eval(G(own)) if os.path.exists(own) else eval(rise[1]) if rise else eval(G(os.path.join(tools,'house_small.py')))[slug(n)]
    q=data['seats'].setdefault(n,{});q.pop('gate',None);old=q.get('at',{});q.update(gates={**{str(i+1):list(v) for i,v in enumerate(s)},**{k:[round(v*z,2) for v in GATE[n]] for k,z in(('4',.86),('5',.94),('6',1))}},at=dict(old),flag=dict(q.get('flag',{})),side=dict(q.get('side',{})))  # a level that is not in renders-dir keeps its picture
    for k in KEYS:
        r=f'{R}/{slug(n)}-{k[0]}'+('-snow' if 's' in k else '')
        if not os.path.exists(r+'-roof.png') or 'VIEW' not in open(r+'.log').read():continue
        v=eval(re.search(r'VIEW (\(.*?\))',open(r+'.log').read())[1]);im=np.asarray(Image.open(r+'.png').convert('RGBA')).astype(float);m=np.asarray(Image.open(r+'-roof.png').convert('RGBA')).astype(float);al=m[...,3]/255;m=np.where(al>0,m[...,0]/255,0).clip(0,1);ppu=im.shape[1]/(v[1]-v[0])
        g=im[...,:3].mean(-1,keepdims=True)*.92;im[...,:3]=im[...,:3]*(1-m[...,None])+g*m[...,None];A=Image.fromarray(im.clip(0,255).astype('uint8'));M=Image.fromarray(np.dstack([m*255,m*0,m*0]).astype('uint8'));out=[]
        for half,ppm in((0,PPM),(1,PPM/2)):
            z=(round(A.width*ppm/ppu),round(A.height*ppm/ppu));a=A.resize(z,Image.LANCZOS);b=M.resize(z,Image.LANCZOS);t=a.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();a=a.crop(t);b=b.crop(t);save(a,b,stem(n,k,half));out.append([a.width,a.height,round(-v[0]*ppm-t[0]),round(v[3]*ppm-t[1])])
            if half==0 and (os.path.getsize(stem(n,k)+'.webp')>110000 or a.width*a.height*8>4e6):print('TOO BIG',n,k,os.path.getsize(stem(n,k)+'.webp'),round(a.width*a.height*8/1e6,1))
            if half==0 and 's' not in k:
                # how wide the castle is at eight heights, for taps, and the tip of a tower on its left for the house's flag
                O=np.asarray(a.getchannel('A'))>90;w,hh,ox,oy=out[0];S=[]
                for j in range(8):
                    c=np.where(O[int(hh*(7-j)/8):max(int(hh*(8-j)/8),1)].any(0))[0];S+=[round((c[0]-ox)/ppm,1),round((c[-1]-ox)/ppm,1)] if len(c) else [0,0]
                T=O[:,:int(w*.36)];solid=np.array([T[y:y+3].sum(1).min() if y+3<hh else 0 for y in range(hh)]);y=int(np.argmax(solid>=5));c=np.where(T[y+1])[0];q['side'][k]=S;q['flag'][k]=[round((c.mean()-ox)/ppm,1),round((oy-y)/ppm,1)]
        q['at'][k]=out+old.get(k,[])[2:]
    return q
def far():
    for k in KEYS:
        P=[(n,Image.open(stem(n,k,1)+'.webp').convert('RGBA'),Image.open(stem(n,k,1)+'-mask.webp').convert('RGB')) for n in data['seats'] if k in data['seats'][n]['at']]
        if not P:continue
        z=FAR/(PPM/2);P=[(n,a.resize((round(a.width*z),round(a.height*z)),Image.LANCZOS),m.resize((round(a.width*z),round(a.height*z)),Image.LANCZOS)) for n,a,m in P];P.sort(key=lambda p:(-p[1].height,p[0]));W=1024;x=y=1;row=0;at={}
        for n,a,m in P:
            if x+a.width+1>W:x=1;y+=row+1;row=0
            at[n]=(x,y);x+=a.width+1;row=max(row,a.height)
        H=y+row+1;O=Image.new('RGBA',(W,H));Q=Image.new('RGB',(W,H))
        for n,a,m in P:O.paste(a,at[n]);Q.paste(m,at[n]);h=data['seats'][n]['at'][k];data['seats'][n]['at'][k]=h[:2]+[[*at[n],a.width,a.height,round(h[1][2]*z),round(h[1][3]*z)]]
        save(O,Q,D+'castle-campaign-seats-far-'+k[0]+('-snow' if 's' in k else ''));data['far'][k]=[W,H]
if __name__=='__main__':
    R=sys.argv[1] if len(sys.argv)>1 else None;N=sys.argv[2:] or list(GATE)
    if R:
        from multiprocessing import get_context
        N=[n for n in N if any(os.path.exists(f'{R}/{slug(n)}-{l}-roof.png') for l in range(1,7))]
        with get_context('fork').Pool() as p:data['seats'].update(zip(N,p.starmap(pack,[(R,n) for n in N])))
    far();data['seats']=dict(sorted(data['seats'].items()));h=hashlib.sha1()
    for f in sorted(os.listdir(D)):
        if f.startswith('castle-campaign-seat'):h.update(open(D+f,'rb').read())
    data['v']=h.hexdigest()[:8];j=lambda o:json.dumps(o,separators=(',',':'));open(F,'w').write(HEAD+'{"v":"'+data['v']+'","far":'+j(data['far'])+',"seats":{\n'+',\n'.join(j(n)+':'+j(q) for n,q in data['seats'].items())+'\n}};\n');print(len(data['seats']),'castles',os.path.getsize(F),'bytes')

# Puts the finished throne room pictures into the game: python pack_throne.py <work folder> [house ...]
# Halls and lords become .webp files in assets/scenes, and where each lord stands goes into throne-room.js.
import sys,os,json,re
from PIL import Image
W=sys.argv[1];A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/scenes');L={};seat={};T={};F={}
for h in map(int,sys.argv[2:] or [0,10,11,12,13,14]):
    for l in range(1,7):
        f='%s/h%d-%d.png'%(W,h,l)
        if os.path.exists(f):
            im=Image.open(f).convert('RGB')
            if im.width>=1900:w_,h_=im.size;im.crop((int(w_*.06),int(h_*.24),int(w_*.94),int(h_*.24+w_*.88*.27))).resize((800,216),3).save('%s/door-%d-%d.webp'%(A,h,l),quality=78,method=6);im.save('%s/hall-%d-%d.webp'%(A,h,l),quality=80,method=6);print(h,l,im.size,os.path.getsize('%s/hall-%d-%d.webp'%(A,h,l))//1024,'KB')
    f='%s/lords/%d.json'%(W,h)
    if os.path.exists(f):
        d=json.load(open(f));L[h]=[[d['lords'][str(i)][k] for k in 'xywh'] for i in range(4)];seat=d['seat']
        for i in range(4):im=Image.open('%s/lords/%d-%d.png'%(W,h,i));im.save('%s/lord-%d-%d.webp'%(A,h,i),quality=84,method=6,alpha_quality=90)
js=os.path.join(A,'throne-room.js');s=open(js).read();old=json.loads(re.search(r'/\*@lords\*/(\{.*?\});',s).group(1) or '{}');old.update({str(k):v for k,v in L.items()})
s=re.sub(r'/\*@lords\*/\{.*?\};',lambda m:'/*@lords*/'+json.dumps(old,separators=(',',':'))+';',s);s=re.sub(r'/\*@seat\*/\{.*?\};',lambda m:'/*@seat*/'+json.dumps(seat,separators=(',',':'))+';',s) if seat else s
for l in range(1,7):
    # pt-<level>.json: the same hall drawn tiny, only for its points
    f='%s/pt-%d.json'%(W,l)
    if os.path.exists(f):q=json.load(open(f));T[l]=[q[k][1] for k in('crown','dynasties','veterans')];F[l]=q['fires']
if F:s=re.sub(r'/\*@fires\*/\{.*?\};',lambda m:'/*@fires*/'+json.dumps({str(k):v for k,v in F.items()},separators=(',',':'))+';',s)
if T:o=json.loads(re.search(r'/\*@tags\*/(\{.*?\});',s).group(1));o.update({str(k):v for k,v in T.items()});s=re.sub(r'/\*@tags\*/\{.*?\};',lambda m:'/*@tags*/'+json.dumps(o,separators=(',',':'),sort_keys=True)+';',s)
open(js,'w').write(s)
print(sum(os.path.getsize(os.path.join(A,f)) for f in os.listdir(A))//1024,'KB in assets/scenes')

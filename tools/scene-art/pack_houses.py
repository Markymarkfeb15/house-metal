# Puts the "choose your house" pictures into the game: python pack_houses.py <work folder>
# ch-<house>.png and .json become assets/scenes/house-<house>.webp and the lords' places in choose-house.js.
import sys,os,json,re
from PIL import Image
W=sys.argv[1];TALL={10:1,11:1,14:3};A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/scenes');L={}
for h in(0,10,11,12,13,14,15):
    f='%s/ch-%d'%(W,h)
    if os.path.exists(f+'.png'):
        im=Image.open(f+'.png').convert('RGB');out='%s/house-%d.webp'%(A,h);w,g=im.size;im.crop((0,int(g*.52),w,int(g*.52)+int(w*.27))).resize((800,216),3).save('%s/house-door-%d.webp'%(A,h),quality=78,method=6);im.save(out,quality=80,method=6);L[h]=json.load(open(f+'.json'))['lords'];g=TALL.get(h);
        # Granite, Vorrak and Ollo stand a head and more above the rest
        if g is not None:q=L[h][g];q[3]=round(q[1]-(q[1]-q[3])*1.36,4)
        print(h,im.size,os.path.getsize(out)//1024,'KB')
js=os.path.join(A,'choose-house.js');s=open(js).read();s=re.sub(r'/\*@lords\*/\{.*?\};',lambda m:'/*@lords*/'+json.dumps({str(k):v for k,v in L.items()},separators=(',',':'))+';',s);open(js,'w').write(s)

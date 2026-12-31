# Puts the crowning's pictures into the game: python pack_crowning.py <work folder>
# cr-<house>-<a|b>.png become assets/scenes/crown-<house>-<a|b>.webp, and where the crown is goes into crowning.js.
import sys,os,json,re
from PIL import Image
W=sys.argv[1];A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/scenes');C={}
for h in(0,10,11,12,13,14,15):
    for k in 'ab':
        f='%s/cr-%d-%s'%(W,h,k)
        if os.path.exists(f+'.png'):
            im=Image.open(f+'.png').convert('RGB');out='%s/crown-%d-%s.webp'%(A,h,k);im.save(out,quality=80,method=6);print(h,k,im.size,os.path.getsize(out)//1024,'KB')
            if k=='a':C[h]=json.load(open(f+'.json'))['crown']
js=os.path.join(A,'crowning.js');s=open(js).read();s=re.sub(r'/\*@crown\*/\{.*?\};',lambda m:'/*@crown*/'+json.dumps({str(k):v for k,v in C.items()},separators=(',',':'))+';',s);open(js,'w').write(s)

# python cliff_wild.py castle.json seed [pass] -> castle-wild.json : the rock of a castle as nature left it, for the game (HM_CRAG_ROCK).
# Level places become broken crags and scree, smooth faces get ribs. The castle's own pictures stay as they are. `pass` also raises rock at both ends of a wall.
import sys,json,base64,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import numpy as np
from cliff_kit import fbm,ridged,smooth
f=sys.argv[1];s=float(sys.argv[2]);d=json.load(open(f));h=np.frombuffer(base64.b64decode(d['z']),'<u2').astype(float).reshape(d['h'],d['w'])/32
x,y=np.meshgrid(d['x']+np.arange(d['w'])*d['step'],d['y']+np.arange(d['h'])*d['step'])
if 'pass' in sys.argv[3:]:h=np.maximum(h,(6.4+2.6*(fbm(x*.3+s,y*.3,4)-.5)*2)*np.exp(-((abs(x)-11.5)/4.6)**4-((y-3)/5.2)**4))
gy,gx=np.gradient(h,d['step']);g=np.hypot(gx,gy);flat=smooth(.75,.25,g)*smooth(3.2,6.5,h)
for _ in range(2):flat=np.maximum(flat,(np.roll(flat,1,0)+np.roll(flat,-1,0)+np.roll(flat,1,1)+np.roll(flat,-1,1))/4)  # over the edge too
rough=np.clip(ridged(x*.24+s,y*.20+s,4)-.22,0,None)*4.4+(ridged(x*.40+s,y*.38,4)-.45)*1.9+(fbm(x*.9,y*.9+s,3)-.5)*1.1-.9
ribs=(ridged(x*.19+s,y*.09+s,4)-.45)*3.4+(fbm(x*.36+s,y*.22,4)-.5)*2.2
h=np.clip(h+rough*flat+ribs*smooth(3,11,h)*(1-flat*.6),0,None)
d['z']=base64.b64encode((h*32).round().astype('<u2').tobytes()).decode();json.dump(d,open(f.replace('.json','-wild.json'),'w'))

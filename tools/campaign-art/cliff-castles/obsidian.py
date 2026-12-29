"""Obsidian Pass (M2): the black wall, built into the two sides of its mountain pass.
python obsidian.py out-prefix [stage] [snow] [ppu] [samples]
Only the common rock height function is exported to landscape; rock is never castle art.
"""
import os,sys,math,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
import cliff_kit as K
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1];STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 6;SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 0;PPU=float(sys.argv[4]) if len(sys.argv)>4 else 12;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 28
X=(-31,31,-8,48);VIEW=(-25,26,-4,48)
# Local material, no shared kit changes: charcoal masonry with contrasting limestone bands.
base_material=K.material
def material(name,snow):
    if name!='obsidian':return base_material(name,snow)
    m=base_material('stone',snow);m.name='obsidian';br=next(x for x in m.node_tree.nodes if x.type=='TEX_BRICK');br.inputs['Color1'].default_value=(.095,.091,.10,1);br.inputs['Color2'].default_value=(.042,.047,.059,1);br.inputs['Mortar'].default_value=(.023,.028,.035,1);return m
K.material=material
# Pair of fractured buttresses; central pass stays open. Upper ledges seat the built-in towers.
PEAKS=[(-17,18,26,11,1.00),(16,19,29,12,.92),(-22,33,38,15,.92),(21,35,36,16,.91),(-14,3,8,8,.82),(14,4,9,8,.82)]
T=[(-12.8,4.5,5.8,5.0,4.2),(12.8,4.9,5.8,5.2,5.6),(-14.0,15.8,5.1,4.9,19),(14.0,16.2,5.1,5.1,21)]
def f(x,y):
    x=np.asarray(x);y=np.asarray(y);h=np.maximum(0,1.3*np.exp(-((x/21)**2+((y-7)/18)**2)))
    for px,py,z,R,p in PEAKS:
        dx=x-px;dy=y-py;a=np.arctan2(dy,dx);r=np.hypot(dx,dy*.95)+(fbm(x*.26+px,y*.25+py,4)-.5)*3.6+.75*np.sin(6*a+px*.33)
        h=np.maximum(h,z*np.clip(1-r/R,0,1)**p)
    for tx,ty,rx,ry,tz in T:
        d=(abs((x-tx)/rx)**2.7+abs((y-ty)/ry)**2.7)**(1/2.7);mix=1-smooth(.76,1.12,d);h=h+(tz-h)*mix
    # valley floor is the road datum, reaching into the pass.
    pass_cut=(1-smooth(5.5,8.2,abs(x)))*(1-smooth(27,36,y));h=h*(1-pass_cut)
    return h
def at(x,y):return float(f(np.array(x),np.array(y)))

def wall_to_cliff(y,h,x0,x1,thick,ban=0):
    # The foot drops into the rock, not suspended beside it. Keep the masonry silhouette level.
    wall((x0,y),(x1,y),-1.8,h,t=thick,slits=h>4,ban=ban,mat='obsidian')
    if h>7:box('trim',((x0+x1)/2,y-thick*.53,h*.48),(x1-x0,.23,.35))

def dark_tower(x,y,r,z0,z1,roof=0,flag_on=False,plain=False):
    n=28;lathe('obsidian',x,y,[(r*1.10,z0),(r*1.02,z0+1.0),(r,z1-1.05),(r*1.16,z1-.45),(r*1.16,z1)],n)
    lathe('trim',x,y,[(r*1.05,z1-.95),(r*1.17,z1-.78),(r*1.17,z1-.58)],n,False)
    crenels(x,y,r*1.16,z1,max(10,int(r*8)),.6,.26,'obsidian')
    if not plain:
        for z in np.arange(z1-2.0,z0+1.0,-3.1):
            for a in (-2.2,-1.57,-.91):window(x+r*math.cos(a),y+r*math.sin(a),z,.43,1.25,a)
    else:window(x,y-r,z1-1.5,.27,.65,-math.pi/2,'black')
    if roof:
        lathe('obsidian',x,y,[(r*.84,z1),(r*.84,z1+.85)],n);cone(x,y,r*.90,z1+.85,roof)
    if flag_on:flag(x,y,z1+(roof+1 if roof else .4),2.0,1.6,.85)

def arch_gate(y,half,height,depth,z0=0,grand=False):
    # Solid, visibly arched opening in the wall and a warm light beyond the portcullis.
    span=half*1.57;spring=height*.52;win=height*.83
    P=[(-span,0),(-half,0),(-half,spring)]+[(half*math.cos(a),spring+(win-spring)*math.sin(a)) for a in np.linspace(math.pi,0,19)[1:-1]]+[(half,spring),(half,0),(span,0),(span,height),(-span,height)]
    n=len(P);fy=y-depth/2;add('obsidian',[(x,fy,z0+z) for x,z in P]+[(x,fy+depth,z0+z) for x,z in P],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    # individually cut contrasting arch stones, with a second rim on the great gate
    for k in range(1 if not grand else 2):
        r=half+.20+k*.42;u=(win-spring)+.16+k*.42
        for a,b in zip(np.linspace(0,math.pi,16),np.linspace(0,math.pi,16)[1:]):
            m=(a+b)/2;box('trim',(r*math.cos(m),fy-.18-k*.08,z0+spring+u*math.sin(m)-.15),(.36 if not grand else .55,.42,.32 if not grand else .50),0)
        for s in (-1,1):box('trim',(s*r,fy-.18-k*.08,z0),(.30 if not grand else .45,.35,spring))
    box('trim',(0,fy-.05,z0+height-.3),(span*2+.22,.42,.30));
    for k in range(max(4,int(span*2))):box('obsidian',(-span+(k+.5)*span*2/max(4,int(span*2)),fy,z0+height),(.55,.45,.58))
    if grand:
        # recessed luminous gate; the metal bars remain visible against the light.
        add('ember',[(-half*.96,fy+depth*.83,z0),(half*.96,fy+depth*.83,z0),(half*.96,fy+depth*.83,z0+spring),(-half*.96,fy+depth*.83,z0+spring)],[(0,1,2,3)])
        lamp((0,fy+.8,z0+spring*.48),420)
    else:add('dark',[(-half,fy+depth*.5,z0),(half,fy+depth*.5,z0),(half,fy+depth*.5,z0+spring),(-half,fy+depth*.5,z0+spring)],[(0,1,2,3)])
    for i in range(6):box('dark',(-half+(i+.5)*half/3,fy+.25,z0),(.12 if not grand else .23,.20,spring+win*.15))
    for k in range(3):box('dark',(0,fy+.22,z0+(k+1)*spring/4),(half*2,.20,.17))

def fire(x,y,z,s=1):
    lathe('dark',x,y,[(.30*s,z),(.18*s,z+.6*s),(.45*s,z+1.2*s)],10);lathe('fire',x,y,[(.37*s,z+1.12*s),(.42*s,z+1.45*s),(.19*s,z+2.0*s),(.01,z+2.45*s)],10,False);lamp((x,y,z+1.9*s),90*s)

def steading(k):
    # Homes behind the gate, in the mouth of the pass.
    hut(-4.6,7.2,-.1,5.6,3.7,2.8,2.7,.10);hut(4.9,8.6,-.1,4.8,3.4,2.5,2.4,-.14)
    if k>1:hut(1.0,14.5,0,4.6,3.3,2.4,2.3,.05)
def black_hall(y,w,d,h,r,rows=1):
    # The lord's hall, of the same black stone, behind the gate.
    box('obsidian',(0,y,-.8),(w,d,h+.8));box('trim',(0,y,h-.3),(w+.35,d+.35,.35));gable(0,y,w,d,h,r)
    n=max(3,int(w/1.7))
    for q in range(rows):
        for k in range(n):window(-w/2+(k+.5)*w/n,y-d/2-.08,h-2.4-q*3.4,.46,1.7,-math.pi/2)
def build_castle(stage):
    # The two ends meet the front ledges and the central arch meets the road at 0,0.
    if stage==1:
        timbergate(0,0,0,3.2,3.8)
        for s in (-1,1):palisade([(s*2.1,0),(s*7.2,.4),(s*10.6,2.2)],2.5,.3)
        steading(1);lookout(-10.9,4.4,at(-10.9,4.4)-.3,6.4,1.9);return
    if stage==2:
        arch_gate(0,1.18,3.8,1.25);wall_to_cliff(0,3.0,-11.4,-1.8,.8);wall_to_cliff(0,3.0,1.8,11.4,.8)
        dark_tower(-10.8,2.3,1.25,at(-10.8,2.3)-1.2,8.0,2.0,flag_on=True,plain=True);black_hall(9.4,6.6,3.8,3.7,2.6);return
    if stage==3:
        arch_gate(0,1.55,5.8,1.7);wall_to_cliff(0,4.8,-12.4,-2.4,1.0);wall_to_cliff(0,4.8,2.4,12.4,1.0)
        for s in (-1,1):dark_tower(s*11.4,3.4,1.6,at(s*11.4,3.4)-1.8,10.0,2.2,flag_on=s<0)
        banner(0,-1.0,5.6,1.1,1.5);black_hall(10.0,8.0,4.4,5.6,3.0);return
    if stage==4:
        arch_gate(0,1.9,8.3,2.1);wall_to_cliff(0,7.2,-14,-3.0,1.25);wall_to_cliff(0,7.2,3.0,14,1.25)
        for s in (-1,1):
            dark_tower(s*12.4,4.5,1.95,at(s*12.4,4.5)-2,14.5,3.2,flag_on=True)
            banner(s*6.3,-.8,6.9,1.25,3.2)
        black_hall(11.0,9.6,5.0,11.0,3.8,2);return
    if stage==5:
        # The gate has become a gatehouse with towers of its own, and a keep looks over it.
        arch_gate(0,2.7,12.4,3.3,grand=True);wall_to_cliff(0,11.0,-14.6,-4.3,1.7,1);wall_to_cliff(0,11.0,4.3,14.6,1.7,1)
        for s in (-1,1):
            dark_tower(s*12.8,4.6,2.25,at(s*12.8,4.6)-2.4,19.0,4.4,True)
            dark_tower(s*4.9,-.1,1.4,-1.0,16.6,3.4,True);banner(s*8.3,-.95,10.2,1.35,4.2);fire(s*6.7,-.7,11.2,.75)
        black_hall(12.6,11.4,6.0,17.4,4.6,3)
        for s in (-1,1):dark_tower(s*5.9,10.4,1.25,-.8,20.0,3.4)
        return
    # Level 6 shifts the silhouette from a barrier to a fortified citadel over the pass.
    arch_gate(0,3.45,17.0,4.5,grand=True);wall_to_cliff(0,16,-15.1,-5.3,2.15,2);wall_to_cliff(0,16,5.3,15.1,2.15,2)
    for s in (-1,1):
        dark_tower(s*13.1,4.7,2.55,at(s*13.1,4.7)-2.8,24.0,5.5,True)
        dark_tower(s*5.8,-.2,1.62,-1.0,23.0,4.3,True)
        banner(s*5.8,-1.88,21.7,1.45,5.2)
        for x in (7.9,11.0):fire(s*x,-.9,16.3,.85)
    # The upper keep is supported by the massive gate itself. Black walls, warm windows, coloured roof.
    box('obsidian',(0,1.35,16.2),(9.7,5.6,8.7));box('trim',(0,1.35,24.6),(10.2,6.1,.42));gable(0,1.35,9.7,5.6,25.05,4.8)
    for k in range(5):window(-3.4+k*1.7,-1.48,19.5,.55,2.4,-math.pi/2)
    for k in range(3):window(-2.7+k*2.7,-1.48,22.5,.50,1.5,-math.pi/2)
    banner(0,-1.54,24.4,1.8,4.2)
    # A second wall behind closes the upper pass between its two tall cliff ledges.
    arch_gate(15.5,2.25,23.0,3,grand=True);wall_to_cliff(15.5,23,-14.6,-3.5,1.8,1);wall_to_cliff(15.5,23,3.5,14.6,1.8,1)
    for s in (-1,1):
        dark_tower(s*14.0,16.2,2.1,at(s*14,16.2)-2.0,33.3,5.2,True)
        fire(s*8.7,14.6,23.0,.8);fire(s*4.8,14.6,23.0,.75)
    # Short causeway over the valley, set on the existing heightfield.
    for y in np.arange(-2.8,19,.8):box('floor',(0,y,at(0,y)-.25),(4.8,.82,.32))

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    build_castle(STAGE);heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.04);build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW);print('VIEW',VIEW)

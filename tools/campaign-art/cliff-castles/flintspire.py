"""Flintspire (M3): a single great rock tooth, slowly carved into a keep.
Snow only. Usage: python flintspire.py out-prefix stage snow ppu samples.
The mountain height function is shared by every stage and entirely separate from castle meshes.
"""
import os,sys,math,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1]; STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 6;SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 1;PPU=float(sys.argv[4]) if len(sys.argv)>4 else 13;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 28
X=(-25,25,-8,51);VIEW=(-23,24,-4,77)
def f(x,y):
    x=np.asarray(x);y=np.asarray(y)
    # The actual spire is one rock formation, with an irregular tapered cross section.
    dx=x;dy=y-28.5;angle=np.arctan2(dy,dx);r=np.hypot(dx*1.12,dy*.72)
    rib=.8*np.sin(5*angle+.6)+.58*np.cos(9*angle+.9)+(fbm(x*.35,y*.32,4)-.5)*2.6
    rim=smooth(3.1,4.8,r);rad=r+rim*rib
    z=44*np.clip(1-(rad-4.0)/15.6,0,1)**.76
    # Coarse skirt at its foot and a small gate ledge at the road datum.
    skirt=2.5*np.exp(-((x/15)**2+((y-8)/16)**2));z=np.maximum(z,skirt)
    court=(1-smooth(2.9,5.0,abs(x)))*(1-smooth(2.7,6.0,abs(y-1.0)));z*=1-court
    # Guaranteed level footing under the small summit tower; the rest retains ribs.
    return np.maximum(z,np.where(r<3.55,44,0))
def at(x,y):return float(f(np.array(x),np.array(y)))
def front(x,z):
    # Locate the true front face of the immutable tooth at this elevation.
    Y=np.arange(-4.0,45.01,.12);V=f(np.full_like(Y,x),Y);where=np.flatnonzero(V>=z)
    if len(where)==0:raise ValueError('no rock at '+str((x,z)))
    return float(Y[where[0]])

def doorway(x,y,z,half=1.1,height=3.2,flag_on=False):
    w=half+1.0;spring=height*.55;H=height+.7;P=[(-w,0),(-half,0),(-half,spring)]+[(half*math.cos(a),spring+(height-spring)*math.sin(a)) for a in np.linspace(math.pi,0,13)[1:-1]]+[(half,spring),(half,0),(w,0),(w,H),(-w,H)];n=len(P)
    add('stone',[(x+a,y,z+b) for a,b in P]+[(x+a,y+1.5,z+b) for a,b in P],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    add('dark',[(x-half,y+.8,z),(x+half,y+.8,z),(x+half,y+.8,z+spring),(x-half,y+.8,z+spring)],[(0,1,2,3)])
    for k in range(5):box('dark',(x-half+(k+.5)*half*2/5,y+.21,z),(.11,.13,3.0))
    for s in (-1,1):box('trim',(x+s*(half+.16),y-.17,z),(.25,.30,spring))
    for a,b in zip(np.linspace(0,math.pi,13),np.linspace(0,math.pi,13)[1:]):
        t=(a+b)/2;box('trim',(x+(half+.16)*math.cos(t),y-.17,z+spring+(height-spring+.15)*math.sin(t)-.1),(.32,.33,.30))
    box('trim',(x,y,z+H),(w*2+.28,1.9,.24))
    if flag_on:flag(x+w*.72,y+.4,z+H+.2,1.7,1.38,.65)

def carve(x,z,width,height,balcony=False,grand=False):
    # Build a small carved masonry panel whose rear is embedded into the rock at both
    # top and bottom. The front is slightly proud so the arch windows stay visible.
    lo=min(front(x-width*.43,z+.25),front(x,z+.25),front(x+width*.43,z+.25))-.35
    hi=max(front(x-width*.43,z+height),front(x,z+height),front(x+width*.43,z+height))+.55
    d=hi-lo
    box('stone',(x,(lo+hi)/2,z-.55),(width,d,height+.65))
    for s in (-1,1):box('trim',(x+s*(width*.47),lo-.06,z),(width*.09,.36,height))
    n=1 if width<3.3 else max(2,int(width/1.45))
    for k in range(n):window(x+(k+.5)*width/n-width*.5,lo-.12,z+.36,.35 if not grand else .52,height*.62,-math.pi/2)
    box('trim',(x,lo-.05,z+height-.17),(width+.22,.42,.24))
    if balcony:
        # Corbelled ledge, deep enough to be useable; corbels reach the backing rock.
        box('floor',(x,lo+.16,z-.26),(width+.75,2.15,.28));box('stone',(x,lo-1.0,z),(width+.8,.25,.75))
        for k in range(max(3,int(width*1.35))):
            a=x-width*.5+(k+.5)*width/max(3,int(width*1.35));box('trim',(a,lo-1,z+.70),(.24,.26,.30));box('stone',(a,lo+.08,z-1.3),(.28,1.10,1.3),0,.06)
        for s in (-1,1):box('stone',(x+s*(width+.5)/2,lo+.01,z),(.25,2.05,.75))
    return lo

def stair_band(z0,z1,r0,r1,start_left=True,w=.88):
    # Follow the real rock surface with a zigzag stair from one side to the other.
    # Each tread is backed by at least one column of stone into the rock.
    n=max(8,int((z1-z0)/.22));P=[]
    for k in range(n+1):
        t=k/n;x=(-r0 if start_left else r0)*(1-t)+(r1 if start_left else -r1)*t;z=z0+(z1-z0)*t;y=front(x,z)-.48;P.append((x,y,z))
    for k in range(n):
        a=np.array(P[k]);b=np.array(P[k+1]);p=(a+b)/2;v=b-a;angle=math.atan2(v[1],v[0]);L=max(.28,math.hypot(v[0],v[1]));x,y,z=p;depth=max(.9,front(x,z)+.3-y)
        box('floor',(x,y+.2,z-.48),(L*1.15,w+depth*.45,.50),angle)
        box('stone',(x,y+.36,z-1.05),(L*1.1,w*.82,1.08),angle)
        box('trim',(x,y-.25,z-.58),(L*1.1,.18,1.03),angle)

def fire(x,y,z):
    lathe('dark',x,y,[(.45,z),(.23,z+.6),(.60,z+1.3)],12);lathe('fire',x,y,[(.45,z+1.3),(.57,z+1.65),(.35,z+2.45),(.02,z+3.0)],12,False);lamp((x,y,z+2.25),240)

ROWS=[(8.5,-3.8,3.6,3.0),(13.1,3.1,3.9,3.2),(17.4,-2.8,4.0,3.3),(21.6,1.4,4.8,3.3)]
HIGH=[(26,-2.5,5.9,3.2),(30.6,2.1,5.1,3.3),(35.2,-1.2,5.2,3.6),(40.0,0,5.3,3.1)]
FLANK=[(7.4,9.4,5.0,3.7),(8.6,-10.2,4.6,3.6),(14.6,-9.2,4.4,3.6),(15.6,9.0,4.6,3.7),(21.2,-7.4,3.9,3.5),(23.4,6.9,3.9,3.6),(29.6,-5.6,3.0,3.2)]
SLIM=[(-14.2,1.2,1.5,9.5),(14.0,1.0,1.5,8.8),(-12.6,9.0,1.3,9.6),(12.4,8.6,1.3,9.0),(-10.0,17.6,1.15,8.6),(10.0,18.6,1.15,8.4),(-7.3,26.4,1.0,7.6),(6.9,28.4,1.0,7.4)]
def middle(n,grand):
    for i,(z,x,w,h) in enumerate(ROWS[:n]):
        yy=carve(x,z,w,h,True,grand)
        if i%2==0:banner(x,yy-1.15,z+1.95,.72,2.1,off=.10)
        stair_band(z-3.5,z-.18,3.7,3.9,i%2==0,.91)
def upper(n):
    for i,(z,x,w,h) in enumerate(HIGH[:n]):
        yy=carve(x,z,w,h,True,True);stair_band(z-3.7,z-.18,2.8,2.95,i%2==0,.91)
        if i==1:banner(x,yy-1.12,z+2.8,.82,2.7)
def flanks(rooms,slim,up=1):
    for z,x,w,h in FLANK[:rooms]:yy=carve(x,z,w,h,True,True);banner(x,yy-1.12,z+h-.5,.8,2.4)
    for x,z,r,h in SLIM[:slim]:yy=front(x*.93,z+.5)+r*.35;tower(x*.93,yy,r,z-3.0,z+h*up,'cone',r*3.7,fl=r>1.2,ban=2.0 if r>1.2 else 0)
def castle(level):
    if level==1:
        # A miner's home at the foot of the tooth, and one small door in the rock.
        timbergate(0,-.6,0,3.0,3.6)
        for s in (-1,1):palisade([(s*2.0,-.6),(s*6.0,-.2),(s*9.4,1.6)],2.2,.3)
        x,y=-5.6,3.2;hut(x,y,at(x,y)-.3,5.4,3.6,2.7,2.7,.10);x,y=5.8,2.6;hut(x,y,at(x,y)-.3,4.4,3.2,2.3,2.2,-.12)
        carve(0,3.6,2.5,2.5);stair_band(.8,3.5,1.9,1.4,True,.9);return
    doorway(0,0,0,1.15,3.1,True) if level<5 else gatehouse(0,-.6,0,1.0 if level==6 else .86)
    carve(0,4.3,3.9,3.2,False,level>4);stair_band(1.6,4.2,2.3,2.3,True,.9)
    if level<5:
        for s in (-1,1):wall((s*2.4,.3),(s*(7.0+level),1.4),-.6,1.9+level*.45,t=.9,slits=False)
    if level==2:
        middle(1,False);x,y=5.8,3.6;hut(x,y,at(x,y)-.3,4.4,3.2,2.3,2.2,-.12);return
    if level==3:middle(3,False);flanks(0,2,.72);return
    if level==4:middle(4,False);flanks(2,2,.95);return
    middle(4,True)
    if level==5:
        upper(2);flanks(4,4);x=1.2;z=35.0;y=front(x,z);tower(x,y+1.0,1.45,z-3,z+7.5,'cone',4.6,fl=True,ban=1.8);return
    # Level 6: the whole width of the tooth is lived in, from a gate worthy of it to a tower on its point.
    upper(4);flanks(7,8)
    tower(0,28.5,2.75,42.5,53.2,'cone',8.3,lit=(-2.2,-1.57,-.93),fl=True,ban=3.8)
    z=43.0;y=front(0,z)-.66;box('floor',(0,y+.1,z-.35),(3.2,2.1,.37));fire(0,y-.44,z)

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    castle(STAGE);heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.06);build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW);print('VIEW',VIEW)

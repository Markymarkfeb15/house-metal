"""Stormcairn (M1): five separate rocky needles, with a network of airy stone arches.
Usage: python stormcairn.py out-prefix [stage 1..3] [snow 0|1] [ppu] [samples]
The world height function is independent of construction stage. Rock is a holdout only.
"""
import os,sys,json,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1]; STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 3
SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 0
PPU=float(sys.argv[4]) if len(sys.argv)>4 else 11
SPP=int(sys.argv[5]) if len(sys.argv)>5 else 24
# Each plateau is broad enough for its tower, but the tapered sides remain separate.
# x, y, plateau elevation, crown radius, foot radius, taper exponent
NEEDLES=[(-20,11,6,3.5,9.0,.74),(-10,23,17,3.6,8.0,.70),(0,34,32,4.4,10.1,.62),(11,24,20,3.6,8.4,.68),(20,12,11,3.5,8.3,.72)]
X=(-32,32,-8,51);VIEW=(-28,30,-4,79)
def f(x,y):
    x=np.asarray(x);y=np.asarray(y);h=np.maximum(0,2.2*np.exp(-((x/23)**2+((y-9)/17)**2)))
    for px,py,z,cap,foot,power in NEEDLES:
        dx=x-px;dy=y-py;angle=np.arctan2(dy,dx)
        q=np.hypot(dx*(1.05+.08*math.sin(px)),dy*(1.02+.10*math.cos(py)))
        # Eroded vertical ribs break the perfect round outline. The guaranteed flat crown
        # is still at least six units across, supporting the full tower footprint.
        edge=smooth(cap-.35,cap+.9,q)
        rib=.92*np.sin(5*angle+px*.48)+.55*np.sin(9*angle+py*.31)+.48*np.cos(3*angle-px*.21)
        noise=(fbm(x*.34+px,y*.33+py,4)-.5)*2.2
        distance=q+edge*(rib+noise*.75)
        slope=np.clip(1-(distance-cap)/(foot-cap),0,1)**(power*.78)
        needle=z*slope
        needle=np.maximum(needle,np.where(q<=3.05,z,0))
        h=np.maximum(h,needle)
    # The small gate court meets the map's road at the fixed datum.
    court=(1-smooth(3.3,5.0,abs(x)))*(1-smooth(3.4,6.2,abs(y-2)))
    return h+(np.zeros_like(h)-h)*court

def at(x,y):return float(f(np.array(x),np.array(y)))

def small_gate(stage):
    # A simple arch, not a gatehouse with two additional towers.
    w=2.5;h=3.2 if stage==1 else 4.1;z=0;y=0;depth=1.1
    P=[(-w,0),(-1.15,0),(-1.15,h*.54)]+[(1.15*math.cos(a),h*.54+1.15*math.sin(a)) for a in np.linspace(math.pi,0,13)[1:-1]]+[(1.15,h*.54),(1.15,0),(w,0),(w,h+.3),(-w,h+.3)]
    n=len(P);add('stone',[(u,y-depth/2,z+v) for u,v in P]+[(u,y+depth/2,z+v) for u,v in P],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    for sign in (-1,1):box('trim',(sign*2.13,y-.57,z),(.35,.35,h+.3))
    box('trim',(0,y,z+h+.1),(5.2,1.4,.24));
    for i in range(5):box('stone',(-2.0+i,y,z+h+.35),(.52,1.15,.40))
    for k in range(4):box('dark',(-.78+k*.52,y+.29,z),(.1,.13,h*.76))
    if stage>1:banner(1.9,y-.62,z+h-.2,.8,1.9)

def hut(x,y,stage):
    z=at(x,y);hall(x,y,4.0 if stage==1 else 6.3,2.7 if stage==1 else 3.6,z-1.2,z+(2.5 if stage==1 else 4.3),1.3 if stage==1 else 2.8,rows=1,nwin=2 if stage==1 else 3,ww=.42,wh=.8 if stage==1 else 1.4,butt=stage>1)

def road(points,w=1.1):
    # Follow the same rock surface rather than inventing floating stairs.
    for p,q in zip(points,points[1:]):
        x0,y0=p;x1,y1=q;n=max(2,int(math.hypot(x1-x0,y1-y0)/.48));rot=math.atan2(y1-y0,x1-x0);L=math.hypot(x1-x0,y1-y0)
        for k in range(n):
            t=(k+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;z=at(x,y)
            box('floor',(x,y,z-.34),(L/n*1.02,w,.43),rot)

def shaft(k,top,r,roof='cone',rh=None,grand=False):
    x,y,z,*_=NEEDLES[k];base=z-1.5;tower(x,y,r,base,top,roof,rh,lit=(-2.15,-1.57,-.88),fl=grand,ban=2.5 if grand else 0,levels=None if grand else [top-2.0,top-4.9] if top-base>6 else [top-2.0]);return (x,y,z)

def arch(a,b,z,z2,lamp_count=0,width=1.65):
    # Single span, supports meet the two shafts. Sky remains visible under the span.
    p=np.array(NEEDLES[a][:2],float);q=np.array(NEEDLES[b][:2],float);d=q-p;unit=d/np.linalg.norm(d);p+=unit*1.15;q-=unit*1.15
    rise=min(7.4,np.linalg.norm(q-p)*.40)
    bridge(p,q,z,1,width,.8,foot=lambda x,y:at(x,y),z2=z2,rise=rise)
    if lamp_count:
        nx,ny=-unit[1],unit[0]
        for i in range(lamp_count):
            t=(i+1)/(lamp_count+1);x,y=p*(1-t)+q*t;zz=z+(z2-z)*t
            for sign in (-1,1):
                px=x+sign*nx*(width*.43);py=y+sign*ny*(width*.43);box('dark',(px,py,zz+.24),(.20,.20,.90));box('gold',(px,py,zz+1.03),(.38,.38,.14));box('ember',(px,py,zz+1.15),(.30,.30,.40));lamp((px,py,zz+1.3),48)

def build_castle(stage):
    small_gate(stage);hut(-4.1,4.2,stage);road([(0,1),(-4,4),(-10,5),(-15,7),(-17.2,9)])
    if stage==1:
        shaft(0,11.0,1.10,'flat',grand=False);return
    # Stage II: recognizable three-tower working fortress, with two crossings.
    if stage==2:
        shaft(0,16,1.38,'flat');shaft(1,25,1.62,'flat');shaft(3,29,1.65,'flat')
        arch(0,1,13.4,19.8);arch(1,3,23.0,24.2,width=1.7);return
    # Stage III: five independent silhouettes. The summit has a narrow keep and a spire.
    shaft(0,22,1.66,'cone',5.0,True);shaft(1,34.5,1.92,'cone',6.0,True)
    shaft(3,38.5,1.98,'cone',6.5,True);shaft(4,25.5,1.55,'cone',4.8,True)
    x,y,z,*_=NEEDLES[2];hall(x,y,5.3,4.1,z-1.2,z+10.4,3.2,rows=2,nwin=3,ww=.48,wh=1.7)
    tower(x,y+.7,2.15,z-1.5,z+23.2,'cone',8.0,lit=(-2.1,-1.57,-.95),fl=True,ban=4.0)
    # Staggered connections: low, middle and high. Summit bridges meet opposing sides of the keep.
    arch(0,1,18.0,22.0,2);arch(4,3,22.0,27.0,2);arch(1,3,26.0,29.0,4,1.85)
    arch(1,2,31.7,35.0,2,1.85);arch(3,2,35.4,36.3,2,1.85)
    road([(0,1),(5,4),(10,6),(15,8),(17.3,10)])
    banner(0,y-2.12,z+10.2,1.4,3.6,off=.17)

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    build_castle(STAGE)
    heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.05)
    build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW)
    print('VIEW',VIEW)

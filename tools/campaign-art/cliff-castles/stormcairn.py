"""Stormcairn (M1): five separate rocky needles, with a network of airy stone arches.
Usage: python stormcairn.py out-prefix [castle level 1..6] [snow 0|1] [ppu] [samples]
The world height function is independent of construction stage. Rock is a holdout only.
"""
import os,sys,json,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1]; STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 6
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

def stone_hall(x,y,level):
    # The hall in the yard grows with the castle.
    z=at(x,y);w,d,h,r=[(5.2,3.4,2.9,2.4),(6.0,3.6,3.7,2.8),(6.8,3.9,4.6,3.1),(7.4,4.1,5.4,3.4),(7.8,4.2,6.4,3.8)][level-2];hall(x,y,w,d,z-1.3,z+h,r,rows=1 if h<5 else 2,nwin=3,ww=.44,wh=1.4,butt=level>3)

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

def yard(level):
    # Two homes on the grass in front of the needles: the first thing that stands here.
    hut(-7.4,5.2,at(-7.4,5.2)-.2,6.0,3.9,2.9,2.9,.12);hut_small=(7.0,5.8);hut(*hut_small,at(*hut_small)-.2,4.8,3.4,2.5,2.4,-.16)
def ring_wall(h,t=.95,mat='stone'):
    # Low wall that joins the gate to the feet of the outer needles.
    for s in (-1,1):
        P=[(s*2.4,0),(s*8.5,.9),(s*13.8,4.0)]
        for a,b in zip(P,P[1:]):z=min(at(*a),at(*b));wall(a,b,z-1.4,z+h,t=t,slits=False,mat=mat)
def fence():
    for s in (-1,1):
        P=[(s*2.0,0),(s*7.5,.7),(s*12.0,3.2),(s*13.2,7.4)]
        for a,b in zip(P,P[1:]):palisade([a,b],2.3,(at(*a)+at(*b))/2)

def build_castle(level):
    if level==1:
        timbergate(0,0,0,3.0,3.7);fence();yard(1);lookout(2.6,9.4,at(2.6,9.4)-.2,7.6,1.9);return
    if level==2:
        small_gate(1);ring_wall(2.3);yard(2);stone_hall(-1.2,8.2,2);shaft(0,12.0,1.35,'cone',3.4);road([(-3,1),(-8,3),(-13,6),(-17.2,9)]);return
    small_gate(2);ring_wall(3.0 if level<5 else 4.2,1.1);stone_hall(-5.2,5.2,level);road([(0,1),(-4,3.4),(-10,4.4),(-15,7),(-17.2,9)])
    if level==3:
        # The first bridge: from the low needle up to the next.
        shaft(0,15.5,1.45,'cone',3.8);shaft(1,23.4,1.6,'flat');arch(0,1,13.0,19.0);hut(7.0,5.8,at(7.0,5.8)-.2,4.8,3.4,2.5,2.4,-.16);return
    stone_hall(6.4,5.6,4)
    if level==4:
        # Three needles, two bridges, and roofs on the outer towers.
        shaft(0,17.5,1.5,'cone',4.2);shaft(1,26.5,1.7,'cone',4.6);shaft(3,29.5,1.7,'flat');arch(0,1,14.6,20.2);arch(1,3,23.6,24.6,width=1.7);banner(0,-.62,4.2,.9,1.9);return
    road([(0,1),(5,3.6),(10,5),(15,8),(17.3,10)])
    if level==5:
        # Four needles joined; the highest carries only a watch fire.
        shaft(0,19.5,1.58,'cone',4.6,True);shaft(1,30,1.82,'cone',5.4,True);shaft(3,33,1.85,'cone',5.8,True);shaft(4,21.5,1.5,'cone',4.4,True)
        arch(0,1,16.2,21.2,2);arch(4,3,16.8,24.0,2);arch(1,3,25.0,26.6,3,1.8)
        x,y,z,*_=NEEDLES[2];tower(x,y,1.9,z-1.5,z+7.0,'flat',lit=(-2.1,-1.57,-.95),fl=False);brazier(x,y,z+7.1,1.7);return
    # Level 6: five peaks, one castle. The summit has a narrow keep and a spire.
    shaft(0,22,1.66,'cone',5.0,True);shaft(1,34.5,1.92,'cone',6.0,True)
    shaft(3,38.5,1.98,'cone',6.5,True);shaft(4,25.5,1.55,'cone',4.8,True)
    x,y,z,*_=NEEDLES[2];hall(x,y,5.3,4.1,z-1.2,z+10.4,3.2,rows=2,nwin=3,ww=.48,wh=1.7)
    tower(x,y+.7,2.15,z-1.5,z+23.2,'cone',8.0,lit=(-2.1,-1.57,-.95),fl=True,ban=4.0)
    for q in (-1,1):tower(x+q*2.9,y-1.1,.95,z-1.0,z+13.2,'cone',4.2,lit=(-1.9,-1.2),fl=False)
    arch(0,1,18.0,22.0,2);arch(4,3,22.0,27.0,2);arch(1,3,26.0,29.0,4,1.85)
    arch(1,2,31.7,35.0,2,1.85);arch(3,2,35.4,36.3,2,1.85)
    for q in (-1,1):tower(q*3.4,.2,1.25,-1.0,8.2,'cone',4.0,fl=True,ban=1.8)
    banner(0,y-2.12,z+10.2,1.4,3.6,off=.17)

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    build_castle(STAGE)
    heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.05)
    build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW)
    print('VIEW',VIEW)

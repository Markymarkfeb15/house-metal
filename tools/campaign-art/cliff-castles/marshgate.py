"""Marshgate (M4): the crescent, a walled amphitheatre of halls above a still inner lake.
python marshgate.py out-prefix [stage] [snow] [ppu] [samples]
The visible rocks are the map's unchanged, common terrain height function; never castle meshes.
"""
import os,sys,math,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
import cliff_kit as K
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1];STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 3;SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 0;PPU=float(sys.argv[4]) if len(sys.argv)>4 else 13;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 28
X=(-31,31,-7,50);VIEW=(-25,27,-4,48)
# The lake has its own glassier water, distinct from the shared moving waterfall material.
base_material=K.material
def material(name,snow):
    m=base_material(name,snow)
    if name=='water':
        b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.045;b.inputs['Metallic'].default_value=.33;b.inputs['IOR'].default_value=1.333;b.inputs['Emission Strength'].default_value=0
        ramp=next(n for n in m.node_tree.nodes if n.type=='VALTORGB');ramp.color_ramp.elements[0].color=(.055,.15,.21,1);ramp.color_ramp.elements[1].color=(.081,.20,.26,1)
        noise=next(n for n in m.node_tree.nodes if n.type=='TEX_NOISE');noise.inputs['Scale'].default_value=.16;noise.inputs['Detail'].default_value=1.0
    return m
K.material=material
PEAKS=[(-19,19,19,13,.9),(19,19,19,13,.9),(-13,29,31,16,.93),(13,31,32,16,.94),(0,34,35,18,.94)]
# x,y,radius x/y, terrace floor for the crescent arc and the great hall.
T=[(0,14.7,6.5,4.8,.85),(-15,8.7,4.4,4.1,3.8),(15,8.7,4.4,4.1,3.8),(-12.0,16.5,4.4,4.2,5.2),(12.0,16.5,4.4,4.2,5.2),(-6.5,21,5.0,4.4,6.0),(6.5,21,5.0,4.4,6.0),(0,22.6,5,4.4,7.0)]
def f(x,y):
    x=np.asarray(x);y=np.asarray(y);z=np.maximum(0,1.4*np.exp(-((x/22)**2+((y-6)/19)**2)))
    for px,py,h,R,p in PEAKS:
        dx=x-px;dy=y-py;a=np.arctan2(dy,dx);d=np.hypot(dx,dy*.96)+(fbm(x*.29+px,y*.27+py,4)-.5)*3.5+.6*np.sin(6*a+px*.25);z=np.maximum(z,h*np.clip(1-d/R,0,1)**p)
    for tx,ty,rx,ry,tz in T:
        d=(abs((x-tx)/rx)**2.8+abs((y-ty)/ry)**2.8)**(1/2.8);k=1-smooth(.74,1.18,d);z=z+(tz-z)*k
    # A low, open court cut out of the cliff; the lake occupies the centre.
    court=(np.abs(x/11.0)**3+np.abs((y-6.4)/7.0)**3)**(1/3);z=z*(1-(1-smooth(.72,1.16,court)))
    gate=(1-smooth(2.8,4.6,abs(x)))*(1-smooth(2.1,4.5,abs(y)));z*=1-gate
    return z
def at(x,y):return float(f(np.array(x),np.array(y)))

def lake(stage):
    # shallow, reflective water in the excavated court; fixed footprint at every stage.
    cx,cy=0,6.9;rx,ry=9.0,5.1;z=.26;n=64;V=[(cx,cy,z)]+[(cx+rx*math.cos(2*math.pi*k/n),cy+ry*math.sin(2*math.pi*k/n),z) for k in range(n)];F=[(0,1+k,1+(k+1)%n) for k in range(n)];add('water',V,F)
    # Stages II and III add an elegant retaining curb, integrated with the court ground.
    if stage>1:
        for k in range(36):
            a=2*math.pi*k/36;b=2*math.pi*(k+1)/36;p=(rx*math.cos(a),cy+ry*math.sin(a));q=(rx*math.cos(b),cy+ry*math.sin(b));m=((p[0]+q[0])/2,(p[1]+q[1])/2);angle=math.atan2(q[1]-p[1],q[0]-p[0]);L=math.dist(p,q);box('trim',(m[0],m[1],z-.08),(L*1.12,.32,.24),angle)

def gate(stage):
    # One simple ceremonial doorway at the road datum, not another tower.
    half=1.15;h=2.75;w=2.2;y=0;z=0;P=[(-w,0),(-half,0),(-half,1.6)]+[(half*math.cos(t),1.6+1.05*math.sin(t)) for t in np.linspace(math.pi,0,13)[1:-1]]+[(half,1.6),(half,0),(w,0),(w,h+.45),(-w,h+.45)];n=len(P)
    add('stone',[(x,y-.45,z+a) for x,a in P]+[(x,y+.85,z+a) for x,a in P],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    for s in (-1,1):box('trim',(s*1.37,y-.57,z),(.21,.27,1.65))
    box('trim',(0,y,z+h+.40),(w*2+.22,1.65,.20));flag(1.55,y,z+h+.6,1.4,1.2,.5)
    if stage>2:
        for s in (-1,1):box('stone',(s*2.0,y-.13,z),(1.0,1.35,4.4));cone(s*2.0,y-.13,.63,4.42,1.7)

def hall_arc(x,y,w,d,height,angle,rows):
    z=at(x,y);hall(x,y,w,d,z-1.45,z+height,2.05 if rows==1 else 3.0,rot=angle,rows=rows,nwin=max(2,int(w/1.35)),ww=.48,wh=1.45 if rows==1 else 1.65,butt=True)
    return z

def walkway(p,q,w=1.2):
    x0,y0=p;x1,y1=q;L=math.dist(p,q);n=max(2,int(L/.5));rot=math.atan2(y1-y0,x1-x0)
    for k in range(n):t=(k+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;z=at(x,y);box('floor',(x,y,z-.24),(L/n*1.03,w,.33),rot)

def dome(x,y,z,r,h):
    # A ribbed, owner-coloured dome over the crescent's great hall.
    prof=[(r*1.03,z), (r,z+.4)]
    for a in np.linspace(.08,math.pi/2,14):prof.append((max(.02,r*math.cos(a)),z+.4+h*math.sin(a)))
    lathe('roof',x,y,prof,48)
    for a in np.linspace(0,2*math.pi,13)[:-1]:
        for k in range(12):
            t=(k+.5)/12*math.pi/2;x1=x+(r+.055)*math.cos(t)*math.cos(a);y1=y+(r+.055)*math.cos(t)*math.sin(a);z1=z+.4+h*math.sin(t);box('trim',(x1,y1,z1-.12),(.16,.16,.48),a)
    lathe('gold',x,y,[(.24,z+h+.4),(.16,z+h+1.2),(.02,z+h+2.1)],12)
    flag(x,y,z+h+1.5,1.5,1.6,.7)

def palace(stage):
    # The middle hall remains behind the lake throughout the castle's life.
    x,y=0,14.6;z=at(x,y)
    if stage==1:
        y=13.7;z=at(x,y);hall(x,y,4.3,2.5,z-.55,z+1.9,.9,rows=1,nwin=2,ww=.33,wh=.6,butt=False);return
    if stage==2:hall(x,y,7.7,4.8,z-1,z+6.0,3.1,rows=2,nwin=4,ww=.46,wh=1.3);return
    # Grandeur only at stage III: broad white stone drum, many arched lights, crowned with the dome.
    y=18.3;z=at(x,y);r=5.9;h=18.3;top=z+h
    lathe('stone',x,y,[(r*1.16,z-.9),(r*1.06,z+1.2),(r,z+2.3),(r,top-.4),(r*1.10,top)],52)
    for zz in (z+2.0,z+6.6,z+11.2,z+15.3):
        for a in np.linspace(-math.pi,-.05,7):window(x+r*math.cos(a),y+r*math.sin(a),zz,.69,2.5,a)
    for zz in (z+5.4,z+10.1,z+14.6,top-.35):lathe('trim',x,y,[(r*1.005,zz),(r*1.07,zz+.14),(r*1.07,zz+.34),(r*1.005,zz+.44)],48,False)
    for a in np.linspace(0,2*math.pi,13)[:-1]:lathe('trim',x+(r+.13)*math.cos(a),y+(r+.13)*math.sin(a),[(.24,z+.6),(.19,z+1),(.19,top-.75),(.30,top-.25)],8)
    lathe('stone',x,y,[(r*.89,top),(r*.89,top+3.2),(r*.96,top+3.55)],48)
    for a in np.linspace(-math.pi,0,7):window(x+r*.89*math.cos(a),y+r*.89*math.sin(a),top+.6,.55,1.8,a)
    dome(x,y,top+3.55,r*.94,6.4);banner(x,y-r-.08,z+16.8,1.4,4.5)

def build_castle(stage):
    lake(stage);gate(stage);palace(stage)
    if stage==1:return
    # Low wings hug the cliff in an open crescent. They start well below their final height.
    for s in (-1,1):
        if stage==2:
            hall_arc(s*9.0,15.7,6.6,3.5,3.8,-s*.5,1);walkway((s*2.1,11.8),(s*7.5,12.0));walkway((s*7.5,12.),(s*10.5,15.1));continue
        # The full arc uses three distinct curved sections, their bases sunk into the terraces.
        pts=[(s*15,8.7),(s*13,15.5),(s*8.5,20.0),(s*3.6,22.0)]
        for k,(a,b) in enumerate(zip(pts,pts[1:])):
            x=(a[0]+b[0])/2;y=(a[1]+b[1])/2;angle=math.atan2(b[1]-a[1],b[0]-a[0]);L=math.dist(a,b);zz=at(x,y);hall_arc(x,y,L+1.0,4.3,7.0+k*1.5,angle,2)
            # Arcades face the lake; pale lintels connect the curved halls visually.
            for j in range(4):
                t=(j+.5)/4;px=a[0]+(b[0]-a[0])*t;py=a[1]+(b[1]-a[1])*t;out=-math.pi/2+s*.35;window(px,py-2.28,at(px,py)+.6,.62,2.0,out)
        # At both tips a tall slim Moon-style tower with a ribbed dome.
        tx,ty=pts[0];tz=at(tx,ty);top=tz+18.0;tower(tx,ty,2.0,tz-1.8,top,'flat',fl=False,ban=3.0);lathe('stone',tx,ty,[(1.55,top),(1.55,top+1.45)],28);dome(tx,ty,top+1.45,1.75,5.0)
        # Low perimeter walks follow the court without cutting through water.
        for a,b in zip([(s*2.0,1.0),(s*8.8,2.9),(s*10.3,8),(s*9.1,12.4),(s*6,14)],[(s*8.8,2.9),(s*10.3,8),(s*9.1,12.4),(s*6,14),(s*2.5,14.6)]):walkway(a,b,1.15)

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    build_castle(STAGE);heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.04);build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW);print('VIEW',VIEW)

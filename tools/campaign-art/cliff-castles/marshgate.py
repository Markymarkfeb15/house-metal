"""Marshgate (M4): the crescent, a walled amphitheatre of halls above a still inner lake.
python marshgate.py out-prefix [stage] [snow] [ppu] [samples]
The visible rocks are the map's unchanged, common terrain height function; never castle meshes.
"""
import os,sys,math,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import bpy
from cliff_kit import *
from site_kit import crane,scaffold,rafters,rstump,heap,lift,plain
import cliff_kit as K
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT=sys.argv[1];STAGE=int(sys.argv[2]) if len(sys.argv)>2 else 6;SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 0;PPU=float(sys.argv[4]) if len(sys.argv)>4 else 13;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 28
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
T=[(0,15.6,9.5,4.4,1.0),(-15,8.7,4.4,4.1,3.8),(15,8.7,4.4,4.1,3.8),(-12.0,16.5,4.4,4.2,5.2),(12.0,16.5,4.4,4.2,5.2),(-6.5,21,5.0,4.4,6.0),(6.5,21,5.0,4.4,6.0),(0,22.6,5,4.4,7.0)]
def f(x,y):
    x=np.asarray(x);y=np.asarray(y);z=np.maximum(0,1.4*np.exp(-((x/22)**2+((y-6)/19)**2)))
    for px,py,h,R,p in PEAKS:
        dx=x-px;dy=y-py;a=np.arctan2(dy,dx);d=np.hypot(dx,dy*.96)+(fbm(x*.29+px,y*.27+py,4)-.5)*3.5+.6*np.sin(6*a+px*.25);z=np.maximum(z,h*np.clip(1-d/R,0,1)**p)
    for tx,ty,rx,ry,tz in T:
        d=(abs((x-tx)/rx)**2.8+abs((y-ty)/ry)**2.8)**(1/2.8);k=1-smooth(.74,1.18,d);z=z+(tz-z)*k
    # A low, open court cut out of the cliff; the lake occupies the centre.
    court=(np.abs(x/14.0)**2.6+np.abs((y-7.6)/7.4)**2.6)**(1/2.6);z=z*(1-(1-smooth(.72,1.16,court)))
    gate=(1-smooth(2.8,4.6,abs(x)))*(1-smooth(2.1,4.5,abs(y)));z*=1-gate
    return z
def at(x,y):return float(f(np.array(x),np.array(y)))

CX,CY,RX,RY=0,8.2,10.4,4.9;WATER=.30
def shore(a):
    # An uneven natural shore: the lake was here before the castle.
    k=1+.045*math.sin(3*a+.6)+.035*math.sin(5*a+2.1);return CX+RX*k*math.cos(a),CY+RY*k*math.sin(a)
def lake(level):
    n=96;R=[shore(2*math.pi*k/n) for k in range(n)];add('water',[(CX,CY,WATER)]+[(x,y,WATER) for x,y in R],[(0,1+k,1+(k+1)%n) for k in range(n)])
    if level<4:
        # Low levels: a few boulders and reeds along the edge.
        for k in range(26):
            a=2*math.pi*(k+.35*math.sin(k*5.1))/26;x,y=shore(a);u=.24+.22*abs(math.sin(k*2.7))
            if abs(x)>1.9:box('stone',(x*1.02,CY+(y-CY)*1.03,WATER-.3),(u*2.0,u*1.5,.3+u*.9),a+k,.35)
        return
    for k in range(60):
        a,b=2*math.pi*k/60,2*math.pi*(k+1)/60;p,q=shore(a),shore(b);m=((p[0]+q[0])/2,(p[1]+q[1])/2);box('stone',(m[0],m[1],WATER-.5),(math.dist(p,q)*1.12,.55,.85),math.atan2(q[1]-p[1],q[0]-p[0]))
def causeway(level):
    # From the gate on the south shore straight over the water to the castle's own shore.
    y0,y1=CY-RY-.7,CY+RY+.7;L=y1-y0
    if level==1:
        for k in range(int(L/.42)):box('wood',(0,y0+(k+.5)*.42,WATER+.42),(1.75,.36,.14),.03*math.sin(k*3.1))
        for k in range(6):
            for s in (-1,1):post(s*.85,y0+(k+.5)*L/6,WATER-.6,1.75,.13)
        return
    w=2.0 if level<4 else 2.7;h=.75 if level<4 else 1.05;n=5
    # Stone piers with open arches between them, seen from the side as dark water gaps.
    box('floor',(0,(y0+y1)/2,WATER+h-.32),(w,L,.32))
    for s in (-1,1):box('stone',(s*w/2,(y0+y1)/2,WATER+h-.35),(.26,L,.35+(.30 if level<4 else .55)))
    for k in range(n+1):box('stone',(0,y0+k*L/n,WATER-.5),(w+.5,.62,h+.25))
    if level>=4:
        for k in range(n+1):
            for s in (-1,1):box('trim',(s*(w/2+.05),y0+k*L/n,WATER+h+.1),(.42,.42,.75))
    if level>=5:
        for k in range(1,n):
            for s in (-1,1):
                x,y,z=s*(w/2+.05),y0+k*L/n,WATER+h+.85;box('ember',(x,y,z),(.30,.30,.42));lamp((x,y,z+.3),46)

def gate(level):
    # It stands on the south shore, on dry ground, where the road ends and the causeway begins.
    if level==1:timbergate(0,-.4,0,3.0,3.6);return
    if level==6:gatehouse(0,-.6,0,.98);return
    half=1.15;h=2.9 if level<4 else 3.7;w=2.3;y=-.4;P=[(-w,0),(-half,0),(-half,1.6)]+[(half*math.cos(t),1.6+1.05*math.sin(t)) for t in np.linspace(math.pi,0,13)[1:-1]]+[(half,1.6),(half,0),(w,0),(w,h+.45),(-w,h+.45)];n=len(P)
    add('stone',[(x,y-.7,a) for x,a in P]+[(x,y+.9,a) for x,a in P],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
    for s in (-1,1):box('trim',(s*1.37,y-.80,0),(.21,.27,1.65))
    box('trim',(0,y+.1,h+.40),(w*2+.22,1.85,.20))
    for k in range(5):box('stone',(-1.9+k*.95,y-.55,h+.6),(.5,.45,.5))
    if level>3:
        for s in (-1,1):tower(s*2.7,y+.1,1.05,-.8,6.2,'',2.8,fl=s>0)
def front_wall(level):
    h=[0,0,1.9,2.4,3.0,3.8,4.6][level]
    for s in (-1,1):
        P=[(s*2.3,-.3),(s*7.6,.3),(s*12.6,2.6),(s*14.6,6.4)]
        for a,b in zip(P,P[1:]):
            if level==1:palisade([a,b],2.2,(at(*a)+at(*b))/2)
            else:z=min(at(*a),at(*b));wall(a,b,z-1.3,z+h,t=.85 if level<4 else 1.15,slits=False)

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

def great_hall(level):
    # A broad stone hall whose back stands in the cliff: steep roof, buttresses, tall pointed lights, a round tower at each corner.
    y=16.6;z=at(0,14.7)
    w,d,h,r=(9.6,5.4,7.6,4.2) if level==4 else (11.0,5.8,8.6,4.4) if level==5 else (12.6,6.4,11.6,5.6)
    if level==4:
        # it is still going up: walls and bare rafters, a crane, no light in the windows
        box('stone',(0,y,z-1.6),(w,d,h+1.6));rafters(0,y,w,d,z+h,r);f=y-d/2;[window(k*1.75,f,z+q,.5,1.75,-math.pi/2,'dark') for k in(-2,-1,1,2) for q in(1.4,4.6)]
        for k in range(6):box('stone',(-w/2+k*w/5,f-.2,z-1.6),(.36,.5,h*.8),0,.05)
        window(0,f,z-.6,1.3,2.9,-math.pi/2,'dark');lift(scaffold,(-w/2,f-1.1),(w*.1,f-1.1),0,h+1.4,z=z);crane(w/2+1.6,f+1.0,z-1,h+6.4,6.0,math.pi*.93);return
    hall(0,y,w,d,z-1.6,z+h,r,rows=2,nwin=5 if level==4 else 7,ww=.5,wh=1.75,butt=True)
    # The porch the causeway leads to.
    f=y-d/2;box('stone',(0,f-.9,z-1.4),(3.4,2.2,5.0));gable(0,f-.9,3.4,2.2,z+3.6,2.0,math.pi/2);box('dark',(0,f-2.02,z-.9),(1.3,.1,2.9));box('trim',(0,f-2.0,z+2.0),(1.9,.22,.3))
    for s in (-1,1):box('trim',(s*.85,f-2.03,z-.9),(.24,.2,2.9))
    if level==4:return
    for s in (-1,1):
        tower(s*(w/2+.2),f+.7,1.35,z-1.8,z+h+(.6 if level==5 else 4.2),'' if level==5 else 'cone',5.4,fl=level==6,ban=2.0);banner(s*2.9,f-.35,z+h-.6,1.1,3.4)
    if level==6:
        # Over the middle of the roof a short eight sided tower with the lead dome of the old chapel, and a spire on it.
        yy=y+1.4;b=z+h+1.2;lathe('stone',0,yy,[(2.9,b-2.0),(2.9,b+4.4),(3.15,b+4.8)],8)
        for a in np.linspace(-math.pi,0,5)[:-1]+math.pi/8:window(2.72*math.cos(a),yy+2.72*math.sin(a),b+1.5,.62,2.1,a)
        lathe('trim',0,yy,[(3.0,b+4.3),(3.25,b+4.5),(3.25,b+4.9),(2.9,b+5.0)],8);dome(0,yy,b+4.7,2.6,2.9)
def homes():
    hut(-4.7,14.7,at(-4.7,14.7)-.3,5.6,3.6,2.8,2.7,.12);hut(4.6,15.0,at(4.6,15.0)-.3,4.8,3.3,2.4,2.3,-.14)
def wings(level):
    # Halls that follow the curve of the cliff round the lake.
    two=level>4
    for s in (-1,1):
        pts=[(s*15.2,9.4),(s*13.2,15.6),(s*8.2,19.4)]
        for k,(a,b) in enumerate(zip(pts,pts[1:])):
            if level==4 and k==0:continue
            x,y=(a[0]+b[0])/2,(a[1]+b[1])/2;hall_arc(x,y,math.dist(a,b)+.8,4.0,(5.2+k*1.3)*1.12 if level==6 else 4.8+k*.9,math.atan2(b[1]-a[1],b[0]-a[0]),2 if level==6 else 1)
        tx,ty=pts[0] if two else pts[1];tz=at(tx,ty);(tower if two else lambda *a,**k:(lathe('stone',tx,ty,[(1.95,tz-1.8),(1.7,tz+1),(1.6,tz+5-(s<0)*1.6)],26),lift(rstump,tx,ty,1.6,.4,3+s,wins=False,z=tz+4.7-(s<0)*1.6)))(tx,ty,1.9 if two else 1.6,tz-1.8,tz+[0,0,0,0,9.5,10.6,16.0][level],'' if level==5 else 'cone',5.6 if two else 4.2,fl=level!=5 or s<0,ban=2.6 if two else 0)
        if level==4 and s>0:lift(crane,0,0,0,5.0,4.6,math.pi*.9,x=tx,y=ty,z=tz+5)
        if level==6:
            tx,ty=pts[1];tz=at(tx,ty);tower(tx,ty+.6,1.6,tz-1.5,tz+17.5,'cone',5.4,fl=True,ban=2.4)

def build_castle(level):
    lake(level);gate(level);causeway(level);front_wall(level)
    if level==1:homes();lookout(-9.4,14.4,at(-9.4,14.4)-.2,6.6,1.9);return
    if level==2:hall(0,15.6,6.6,4.0,at(0,14.7)-1.2,at(0,14.7)+3.9,2.8,rows=1,nwin=3,ww=.44,wh=1.4,butt=False);hut(7.0,14.9,at(7.0,14.9)-.3,4.6,3.2,2.4,2.3,-.2);return
    if level==3:
        z=at(0,14.7);hall(0,16.0,8.2,4.6,z-1.3,z+5.6,3.4,rows=2,nwin=4,ww=.46,wh=1.4,butt=True)
        for s in (-1,1):hall_arc(s*8.6,16.4,5.6,3.4,3.4,-s*.5,1)
        tower(-5.0,15.2,1.45,z-1.5,z+10.0,'cone',3.8,fl=True);return
    great_hall(level);wings(level)

if OUT.endswith('.json'):
    with open(OUT,'w') as fp:json.dump(land(f,X),fp,separators=(',',':'))
else:
    build_castle(STAGE);plain();heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>.04);build(SNOW);scene(VIEW,PPU,SPP);render(OUT+'.png',OUT+'-roof.png',SNOW);print('VIEW',VIEW)

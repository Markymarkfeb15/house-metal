"""Willowbank: Raven's inward-facing ring of dark gables around a rookery."""
from house_kit import *
import house_kit as H
NAME='Willowbank'
GATE=(0,8.6)
GATES=((0,4.2),(0,5.8),(0,7.1))
def pigment():H.STYLE.update(stone=(.34,.33,.42),trim=(.46,.42,.50),floor=(.42,.40,.46))
def rookery(x,y,z,w,rh,n=4):
    # A central timber/stone lantern, visibly open so the rookery can be read.
    box('stone',(x,y,0),(w*.76,w*.76,z))
    for a,b in((0,-1),(1,0),(-1,0)):window(x+a*w*.38,y+b*w*.38,max(.9,z-2.7),.45,1.6,math.atan2(b,a))
    box('trim',(x,y,z),(w*1.08,w*1.08,.36))
    h=max(1.0,w*.74)
    for i in(-1,1):
        for j in(-1,1):box('stone',(x+i*w*.4,y+j*w*.4,z+.25),(.38,.38,h))
    pyramid(x,y,w,w,z+.25+h,rh,.45)
    for k in range(n):a=math.tau*k/max(1,n);rook(x+w*.55*math.cos(a),y+w*.55*math.sin(a),z+.43,.60 if w<3 else .95,a)
    if z>9:banner(x,y-w*.4,z-1.0,w*.36,min(4,z*.3),off=.24)
def inward(x,y,w,d,z,rh):
    # Gable ridge points at the central rookery rather than parallel to the wall.
    a=math.atan2(-y,-x);hall(x,y,w,d,0,z,rh,rot=a,ww=.38,wh=1.4,butt=False)
    u=np.array([math.cos(a),math.sin(a)]);c=np.array([x,y])+u*w/2
    window(c[0],c[1],z+rh*.20,.55,rh*.48,a)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level;a,b=((5.6,4),(7.4,5.5),(9.5,6.8))[n-1];P=poly(12,a,b)
    yard(P,.06,'grass')
    if n==1:
        fence(P,1.1,gap=(0,),gate=1.1)
        inward(-2.5,1.2,4.5,2.5,2.55,3.0)
        hut(2.9,1.9,2.6,2.1,1.8,1.0,rm='thatch')
        rookery(.9,-.8,2.2,1.45,1.7,3);hay(3.4,-2.2,.65);return
    ring_wall(P,0,1.9 if n==2 else 3.1,.65,gap=(0,),gate=1.35 if n==2 else 1.8)
    loc=[(-4.4,1.6),(4.5,1.6)] if n==2 else [(-5.8,1.7),(5.8,1.7),(0,4.8)]
    for x,y in loc:inward(x,y,4.4 if n==2 else 4.8,2.7 if n==2 else 3.0,3.3 if n==2 else 4.4,3.8 if n==2 else 4.6)
    rookery(0,0,4.7 if n==2 else 8.6,2.25 if n==2 else 2.85,2.6 if n==2 else 4.3,n+2)
    if n==3:arch(0,-6.65,0,2.0,2.95,1.0,3.4,4.3,glow=True)
    else:box('beam',(0,-5.35,2.0),(3.1,.34,.35));banner(0,-5.57,2.05,1.2,1.25)
def castle(size):
    pigment();s=size;lv=lambda *v:v[s-1]
    P=poly(14,12.9,8.5,0,.15);yard(P,.1);ring_wall(P,0,lv(3.7,5.0,6.2),.9,gap=(0,),gate=2.0,ban=(0,7,12))
    arch(0,-8.35,0,2.55,3.6,1.3,4.4,lv(5.5,6.4,7.4))
    # A dark ring rather than a line of towers. Its roofs all converge on the court.
    # Leave the southern wedge open at every level for the main street.
    angles=np.linspace(.1,2*PI-.1,10,endpoint=False);angles=[a for a in angles if not 4.24<a<5.17]
    if s==1:angles=angles[::2]+[2.55,5.85]
    for k,a in enumerate(angles):
        x=9.0*math.cos(a);y=6.1*math.sin(a)
        # stagger the height very slightly so the wing roofs are legible.
        inward(x,y,lv(4.4,5.0,5.4),lv(2.8,3.1,3.3),lv(5.2,7.4,9.8)+(k%3)*.45,lv(4.3,5.3,6.2)+(k%2)*.45)
    z=lv(11.7,17.2,25.0);rookery(0,.85,z,lv(3.25,3.55,4.1),lv(5.2,6.6,8.5),lv(5,7,9))
    if s>1:
        # High covered walks lead inward to the tower without hiding the ring.
        for side in(-1,1):
            A=(side*7.5,1.0);B=(side*2.0,1.0);zz=lv(0,8.6,12.8)
            bridge(A,B,zz,n=1,t=1.2,thick=.6,foot=lambda x,y,z=zz:z-.5,rise=1.9)
    if s==3:
        for a in(.64,2.48,3.45,5.8):
            x=11.4*math.cos(a);y=7.5*math.sin(a);sqtower(x,y,1.8,0,10.5,5.4,head=False,win=False,flare=.27)
        for i in(-1,1):rook(i*2.0,-1.1,31.4,.9,i)

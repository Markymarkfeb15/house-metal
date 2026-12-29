"""Redcliff: Crimson knights' four-tower tournament fortress."""
from house_kit import *
import house_kit as H
NAME='Redcliff'
GATE=(0,8.5)
GATES=((0,4.4),(0,5.8),(0,7.0))
def pigment():H.STYLE.update(stone=(1.28,.98,.74),trim=(1.12,.80,.58),floor=(1.05,.88,.68))
def tourney(x,y,w,d,n):
    yard(rect(w/2,d/2,x,y),.15,'sand')
    # A tilting rail divides two unobstructed riding lanes, always visible.
    for k in range(max(3,int(w))):
        xx=x-w*.43+w*.86*k/(max(3,int(w))-1)
        box('timber',(xx,y,.13),(.17,.17,.80+n*.055))
    box('cloth',(x,y,.36),(w*.88,.12,.32+n*.05))
    for s in(-1,1):flag(x+s*w*.43,y,.90+n*.055,.8,.82,.42)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.3,4.2;fence(rect(a,b),1.15,gap=(0,),gate=1.05);yard(rect(4.8,3.9),.05,'grass')
        rtower(-2.4,1.2,1.65,0,3.6,rh=2.7,ban=1.4,lit=(-1.57,))
        hut(2.2,1.7,3.3,2.2,1.9,1.1,rm='thatch');tourney(.7,-1.9,6.8,2.1,1);hay(3.8,-3.1,.6);return
    if n==2:
        a,b=7.7,5.5;yard(rect(a,b),.05);ring_wall(rect(a,b),0,2.15,.64,gap=(0,),gate=1.35)
        hall(1.8,2.4,6.8,3.3,0,3.6,2.8,ww=.45,wh=1.3);rtower(-4.3,2,2.0,0,6.3,rh=3.6,ban=2)
        tent(5.5,-3.5,1.1,2.7);tourney(-.4,-2.2,9.5,3.0,2);return
    a,b=9.5,6.7;yard(rect(a,b),.05);ring_wall(rect(a,b),0,3.2,.8,gap=(0,),gate=1.65)
    arch(0,-b-.25,0,1.9,2.8,1.0,3.1,4.0)
    rtower(-5.5,2.8,2.3,0,10.4,rh=5.0,ban=3.0,fl=True)
    hall(2.0,3.8,8.5,3.3,0,5.4,3.4,ww=.55,wh=1.7)
    tent(7,-3.7,1.15,3);tourney(-1.7,-2,12.2,3.8,3)
def castle(size):
    pigment();s=size;lv=lambda *v:v[s-1]
    a,b=12.1,8.2;P=rect(a,b);yard(P,.12)
    ring_wall(P,0,lv(4.0,5.1,6.2),.9,gap=(0,),gate=2.1,ban=(0,2))
    arch(0,-b-.16,0,2.6,3.6,1.3,4.2,lv(5.3,6.5,7.7))
    corners=[(-10.1,-5.5),(10.1,-5.5),(10.1,5.1),(-10.1,5.1)]
    z=lv((9.4,9.4,13.8,13.8),(14.5,14.5,21.0,19.0),(19.0,19.6,29.5,26.0))
    for i,(x,y) in enumerate(corners):
        rr=2.05 if i<2 else 2.6
        rtower(x,y,rr,0,z[i],rh=lv(4.7,6.3,8.1)+(i>=2)*lv(1.0,1.5,2.4),ban=lv(2.5,3.4,4.6),fl=i>=2)
    # High open galleries flank the arena; the rear spans across it like a grandstand.
    pairs=[(0,3),(1,2),(3,2)]
    for p,q in pairs:
        x1,y1=corners[p];x2,y2=corners[q]
        if p==3:z0=lv(7.7,12.8,17.4)
        else:z0=lv(6.2,9.8,14.2)
        u=np.array([x2-x1,y2-y1]);u=u/np.linalg.norm(u)
        A=(x1+u[0]*1.1,y1+u[1]*1.1);B=(x2-u[0]*1.1,y2-u[1]*1.1)
        bridge(A,B,z0,n=1 if p!=3 else 2,t=1.65,thick=.8,foot=lambda x,y,z=z0:z-1,rise=3.0)
        if s>1:
            arcade(A,B,z0+.25,lv(0,2.6,3.8),max(2,int(math.dist(A,B)/3.0)),.7,lit=False)
            c=((A[0]+B[0])/2,(A[1]+B[1])/2);r=math.atan2(B[1]-A[1],B[0]-A[0])
            gable(*c,math.dist(A,B),1.8,z0+.25+lv(0,2.6,3.8),lv(0,1.7,2.4),r,.18)
    # The center remains empty enough for a jousting field at every scale.
    tourney(0,-.8,16.5,6.1,s+3)
    tent(-7.5,-6.1,1.2,3.4);tent(7.6,-6.0,1.25,3.5)
    if s>1:
        tent(-7.4,3.4,1.0,2.6);tent(7.4,3.5,1.0,2.6)
        for x in(-3.0,3.0):banner(x,5.0,lv(0,11.4,16.0),1.45,lv(0,2.4,3.6))
    if s==3:
        # Upper spectator balcony on the back, not a fifth keep.
        bridge((-8.8,5.1),(8.8,5.1),23.2,n=2,t=1.7,thick=.65,foot=lambda x,y:22.2,rise=2.1)
        for x in(-5.4,0,5.4):flag(x,5.1,23.7,1.6,1.5,.8)

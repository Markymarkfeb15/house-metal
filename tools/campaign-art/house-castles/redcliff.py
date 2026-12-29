"""Redcliff: Crimson knights' four-tower tournament fortress."""
from house_kit import *
import house_kit as H
NAME='Redcliff'
GATE=(0,8.5)
GATES=((0,4.4),(0,5.8),(0,7.0))
def pigment():H.STYLE.update(stone=(1.28,.98,.74),trim=(1.12,.80,.58),floor=(1.05,.88,.68))
def stand(x,y,w,d,z,h,rot=0,rows=3):
    # Tiered seating and alternating cloth / pale linen roof stripes.  The stripes
    # follow the actual shallow roof, not ornaments on an otherwise blank roof.
    co,si=math.cos(rot),math.sin(rot)
    R=lambda u,v,t:(x+u*co-v*si,y+u*si+v*co,z+t)
    for k in range(rows):
        v=-d*.43+(k+.5)*d*.82/rows
        box('stone',R(0,v,0),(w,d/rows+.06,(k+1)*h*.13),rot)
        box('timber',R(0,v,(k+1)*h*.13),(w,.32,.16),rot)
    for u in np.linspace(-w*.46,w*.46,max(3,int(w/3))):
        for v in(-d*.43,d*.43):box('beam',R(u,v,0),(.19,.19,h+v*.20),rot)
    count=max(5,int(w*1.3))
    for k in range(count):
        u=-w*.53+k*w*1.06/count;v=u+w*1.06/count
        q=[R(u,-d*.58,h-d*.15),R(v,-d*.58,h-d*.15),R(v,0,h+d*.13),R(u,0,h+d*.13),
           R(u,d*.58,h+d*.08),R(v,d*.58,h+d*.08)]
        add('cloth' if k%2==0 else 'plaster',q,[(0,1,2,3),(3,2,5,4)])
        add('cloth' if k%2==0 else 'plaster',[q[0],q[1],R(v,-d*.58,h-d*.15-.26),R(u,-d*.58,h-d*.15-.26)],[(0,1,2,3)])
def tourney(x,y,w,d,n,z=.18):
    if z>.8:slab(rect(w/2,d/2,x,y),.03,z-.03,'stone',out=1.015,top='sand')
    yard(rect(w/2,d/2,x,y),z,'sand')
    # Striped barrier is wide and long enough to read at the phone's map size.
    posts=max(4,int(w*.72))
    for k in range(posts):
        xx=x-w*.46+w*.92*k/(posts-1)
        box('timber',(xx,y,z),(.25,.25,1.10+n*.16))
    for k in range(posts-1):
        ww=w*.92/(posts-1); xx=x-w*.46+ww*(k+.5)
        box('cloth' if k%2==0 else 'plaster',(xx,y,z+.38),(ww+.015,.29,.55+n*.13))
    for ss in(-1,1):
        flag(x+ss*w*.47,y,z+1.1+n*.16,1.2,1.15,.54)
        box('plaster',(x+ss*w*.44,y-d*.34,z+.005),(.25,d*.24,.035))
        box('plaster',(x+ss*w*.44,y+d*.34,z+.005),(.25,d*.24,.035))
def rack(x,y,n=3):
    box('beam',(x,y,.12),(1.5,.35,.92))
    for k in range(n):
        xx=x+(k-(n-1)*.5)*.35
        # exercise lances stored vertically, not a combat mechanism
        box('timber',(xx,y,.25),(.12,.12,2.0))
        lathe('gild',xx,y,[(.09,2.24),(.02,2.6)],5,False)
def low_gate(y,h):
    arch(0,y-.12,0,2.2,2.8,1.5,3.8,h,glow=False)
    for ss in(-1,1):
        rtower(ss*2.3,y+.30,.95,0,h+.9,rh=1.9,ban=1.6,lit=())
    box('trim',(0,y+.20,h-.18),(3.5,1.0,.28))
    for u in(-1.35,-.45,.45,1.35):box('stone',(u,y-.15,h),(.50,.36,.50))
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.3,4.2;fence(rect(a,b),1.15,gap=(0,),gate=1.05);yard(rect(4.8,3.9),.05,'grass')
        rtower(-2.4,1.2,1.65,0,3.6,rh=2.7,ban=1.4,lit=(-1.57,))
        hut(2.2,2.5,3.3,1.9,1.6,1.0,rm='thatch');tourney(.4,-1.65,7.6,3.25,1);stand(.7,.45,5.1,1.2,.07,1.7);tent(-4.1,-2.7,.70,1.9);hay(3.8,-3.1,.6);return
    if n==2:
        a,b=7.7,5.5;yard(rect(a,b),.05);ring_wall(rect(a,b),0,2.15,.64,gap=(0,),gate=1.35)
        hall(1.8,2.4,6.8,3.3,0,3.6,2.8,ww=.45,wh=1.3);rtower(-4.3,2,2.0,0,6.3,rh=3.6,ban=2)
        tent(5.5,-3.5,1.1,2.7);tourney(-.6,-2.25,10.0,4.0,2);stand(0,.45,7.1,1.5,.10,2.5);rack(5.7,-.7);return
    a,b=9.5,6.7;yard(rect(a,b),.05);ring_wall(rect(a,b),0,3.2,.8,gap=(0,),gate=1.65)
    arch(0,-b-.25,0,1.9,2.8,1.0,3.1,4.0)
    rtower(-5.5,2.8,2.3,0,10.4,rh=5.0,ban=3.0,fl=True)
    hall(2.0,3.8,8.5,3.3,0,5.4,3.4,ww=.55,wh=1.7)
    tent(7,-3.7,1.15,3);tourney(-.8,-2,13.6,5.8,3);stand(-1.0,1.05,11.0,1.8,.10,3.0);rack(6.9,-.5,4)
def castle(size):
    pigment();s=size;lv=lambda *v:v[s-1]
    a,b=12.1,8.2;P=rect(a,b);yard(P,.12)
    ring_wall(P,0,lv(2.5,2.7,3.0),.8,gap=(0,),gate=2.2,ban=(2,))
    low_gate(-b+.12,lv(3.7,4.2,4.8))
    corners=[(-10.1,-5.5),(10.1,-5.5),(10.1,5.1),(-10.1,5.1)]
    z=lv((5.4,5.4,13.8,13.8),(7.8,7.8,21.0,19.0),(10.0,10.6,27.8,25.0))
    for i,(x,y) in enumerate(corners):
        rr=2.05 if i<2 else 2.6
        rtower(x,y,rr,0,z[i],rh=(lv(2.8,3.3,4.0) if i<2 else lv(5.7,7.8,10.5)),ban=lv(2.5,3.4,4.6),fl=i>=2)
    # High open galleries flank the arena; the rear spans across it like a grandstand.
    pairs=[(0,3),(1,2),(3,2)]
    for p,q in pairs:
        x1,y1=corners[p];x2,y2=corners[q]
        if p==3:z0=lv(7.7,12.8,17.4)
        else:z0=lv(6.2,9.8,14.2)
        u=np.array([x2-x1,y2-y1]);u=u/np.linalg.norm(u)
        A=(x1+u[0]*1.1,y1+u[1]*1.1);B=(x2-u[0]*1.1,y2-u[1]*1.1)
        bridge(A,B,z0,n=1 if p!=3 else 2,t=1.65,thick=.8,foot=lambda x,y,z=z0:z-1,rise=3.0)
        # Striped awning and tiered seats up on each gallery, with visible pennants.
        c=((A[0]+B[0])/2,(A[1]+B[1])/2);r=math.atan2(B[1]-A[1],B[0]-A[0])
        stand(*c,math.dist(A,B),2.25,z0+.15,lv(2.3,3.0,3.5),r,3 if p==3 else 2)
        for t in(.20,.50,.80):
            xx=A[0]+(B[0]-A[0])*t;yy=A[1]+(B[1]-A[1])*t
            flag(xx,yy,z0+lv(2.55,3.2,3.7),1.1,1.05,.55)
    # The center remains empty enough for a jousting field at every scale.
    tourney(0,-.45,17.5,8.9,s+3,lv(1.2,2.0,2.8))
    # Low stands hug the outside edges instead of hiding the riding lanes.
    stand(-9.7,1.2,7.8,2.05,.14,2.2,PI/2,3);stand(9.7,1.2,7.8,2.05,.14,2.2,-PI/2,3)
    ramp('sand',(0,-7.0,.15),(0,-5.0,lv(1.2,2.0,2.8)),2.4,.1)
    for ss in(-1,1):
        for k in range(2+s):tent(ss*(4.1+k*1.48),-5.8,.68,2.3+.26*s)
        rack(ss*5.1,-3.8,4+s)
    if s>1:
        stand(0,5.30,12.8,2.0,.16,3.5,0,4);tent(-7.4,3.4,1.0,2.6);tent(7.4,3.5,1.0,2.6)
        for x in(-3.0,3.0):banner(x,5.0,lv(0,11.4,16.0),1.45,lv(0,2.4,3.6))
    if s==3:
        # Upper spectator balcony on the back, not a fifth keep.
        bridge((-8.8,5.1),(8.8,5.1),23.2,n=2,t=1.7,thick=.65,foot=lambda x,y:22.2,rise=2.1)
        stand(0,5.1,15.6,2.55,23.7,3.3,0,3)
        for x in(-5.4,0,5.4):flag(x,5.1,27.2,1.6,1.5,.8)

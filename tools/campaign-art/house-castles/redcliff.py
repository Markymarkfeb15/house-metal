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
def farmhorse(x,y,z=.1):
    ball('timber',x,y,z+.77,.68,.28,.36,n=16);ball('timber',x+.55,y,z+1,.27,.21,.35,n=12);ball('timber',x+.82,y,z+1.15,.31,.19,.20,n=12)
    for yy in(-.17,.17):
        for xx in(-.43,.41):box('timber',(x+xx,y+yy,z+.06),(.14,.14,.65));box('black',(x+xx,y+yy,z),(.20,.16,.13))
    for yy in(-.11,.11):horn('timber',x+.64,y+yy,z+1.27,.04,0,.25,.075,.3)
    box('black',(x+.38,y,z+1.14),(.17,.11,.49));horn('black',x-.60,y,z+.75,-.10,0,-.57,.07,.5)
def bare_rail(x,y,w,d,z=.12):
    yard(rect(w/2,d/2,x,y),z,'sand')
    for xx in np.linspace(x-w*.44,x+w*.44,8):box('log',(xx,y,z),(.24,.24,.82))
    box('plank',(x,y,z+.64),(w*.94,.15,.14))
def bench_stand(x,y,w,d,z,rot=0,rows=3):
    co,si=math.cos(rot),math.sin(rot)
    for k in range(rows):
        v=-d*.43+(k+.5)*d*.84/rows;c=(x-v*si,y+v*co,z)
        box('stone',c,(w,d/rows+.04,(k+1)*.36),rot);box('plank',(c[0],c[1],z+(k+1)*.36),(w,.34,.15),rot)
def plain_gallery(a,b,z,bare=True):
    u=np.array(b)-a;w=float(np.linalg.norm(u));u=u/w;x,y=(np.array(a)+b)/2;ang=math.atan2(u[1],u[0]);bridge(a,b,z,n=2,t=1.6,thick=.64,foot=lambda x,y:z-1,rise=1.7)
    for i in range(6):
        q=np.array(a)+u*(i+.5)*w/6
        for side in(-1,1):
            pt=q+np.array([-u[1],u[0]])*.68*side;box('beam',(pt[0],pt[1],z),(.19,.19,2.25))
    for s in(-1,1):box('plank',(x-u[1]*.72*s,y+u[0]*.72*s,z+2.05),(w,.20,.25),ang)
    if not bare:stand(x,y,w,2.1,z+.14,3.1,ang,3)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.6,4.2;P=rect(a,b);yard(P,.05,'grass');fence(P,1.02,gap=(0,),gate=1.1)
        hall(-2.1,1.7,5.05,3.25,.10,2.45,2.0,ww=.40,wh=1.25,butt=False);hut(3.45,1.8,2.65,2.45,1.35,1.1,PI/2,rm='thatch')
        fence(rect(1.95,1.28,2.85,-2.1),.68,gap=(2,),gate=.6);farmhorse(2.5,-2.1);hay(4.2,-1.8,.52);return
    if n==2:
        a,b=7.4,5.6;P=rect(a,b);yard(P,.06,'grass');palisade(P,0,1.85,gap=(0,),gate=1.45)
        hall(-2.9,2.7,6.2,4.85,.1,4.1,4.1,ww=.45,wh=1.52,butt=False);longhouse(4.1,.6,7.2,3.8,.12,2.8,2.55,rot=PI/2,mat='timber',horns=False,wins=4,rm='thatch')
        fence(rect(2.6,1.35,-2.7,-3.4),.7,gap=(2,),gate=.5);farmhorse(-3.0,-3.3);hay(5.9,-3.45,.7);return
    a,b=9.45,6.8;P=rect(a,b);yard(P,.06,'grass');ring_wall(P,0,2.8,.72,gap=(0,),gate=1.8)
    rtower(-4.55,2.1,2.95,0,11.0,rh=4.85,ban=1.8,fl=False);wall((-1.15,-1.4),(-1.15,5.9),0,1.8,.6,slits=False);bare_rail(3.1,-.90,8.4,4.2)
    hut(5.6,4.25,4.7,2.85,2.15,1.8,rm='thatch');arch(0,-6.8,0,1.85,2.8,.95,3.1,4.1,glow=False)
def construction(n):
    pigment();a,b=12.1,8.2;P=rect(a,b);yard(P,.10,'grass');ring_wall(P,0,2.45 if n==4 else 2.8,.8,gap=(0,),gate=2.2);low_gate(-b+.12,3.55 if n==4 else 4.1)
    L,R=(-10.1,5.1),(10.1,5.1)
    if n==4:
        rtower(*L,2.6,0,16.1,rh=6.3,ban=2.1,fl=False);drum(*R,2.6,0,15.2,head='crenel',rows=3);plain_gallery((-8.0,5.1),(8.0,5.1),8.55,True);bare_rail(0,-.75,16.7,7.8);bench_stand(-8.7,-1.8,5.9,1.7,.12,PI/2,2)
        for k in range(5):box('log',(7.2+k*.5,-4.8,.12),(2.9,.3,.28),PI/2)
        tent(8.2,-5.4,.75,2.3)
    else:
        for x,y,h,r in [(-10.1,-5.5,7.5,2.05),(10.1,-5.5,8.1,2.05),(-10.1,5.1,20.9,2.6),(10.1,5.1,22.2,2.6)]:rtower(x,y,r,0,h,rh=3.3 if y<0 else 7.2,ban=2.8 if y<0 else 3.3,fl=False)
        plain_gallery((-8.05,5.1),(8.05,5.1),12.8,False);zz=1.35;slab(rect(8.6,4.4,0,-.45),.04,zz-.02,'stone',top='sand')
        bare_rail(0,-.45,17.0,8.6,zz);bench_stand(-9.7,1.,7.7,2.05,.14,PI/2,3);bench_stand(9.7,1.,7.7,2.05,.14,-PI/2,3);ramp('sand',(0,-7.,.1),(0,-5.,zz),2.4,.1)
        for k in(-1,1):rack(k*5.2,-4.7,4)

def castle(size):
    if size<3:return construction(size+3)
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

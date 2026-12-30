"""Copperhill: the Wolf horn stair, overlapping crowned longhouse roofs."""
from house_kit import *
import house_kit as H
NAME='Copperhill'
GATE=(0,8.8)
GATES=((0,3.9),(0,5.4),(0,6.8))
def pigment():H.STYLE.update(stone=(.99,.88,.72),trim=(.78,.65,.52),floor=(.84,.74,.58))
def tube(mat,P,rad,n=28,interior=False):
    V=[]
    for k,p in enumerate(P):
        a=np.array(P[min(k+1,len(P)-1)])-P[max(0,k-1)];a/=np.linalg.norm(a)
        u=np.cross(a,(0,0,1));u/=np.linalg.norm(u);v=np.cross(a,u)
        V.extend([tuple(np.array(p)+rad[k]*(u*math.cos(t)+v*math.sin(t))) for t in np.linspace(0,2*PI,n,endpoint=False)])
    add(mat,V,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(P)-1) for k in range(n)])
def warhorn(x,y,z,L,R):
    # Curved copper sounding tube from the thin upper end to a flared hollow mouth over the gate.
    t=np.linspace(0,1,30)
    P=[(x+L*.99*math.sin(u*PI/2),y-L*u*.62,z+L*(.32*math.sin(PI*u)-.035*u+.42*u**3)) for u in t]
    rad=[R*(.15+.27*u+.58*u**4) for u in t]
    tube('copper',P,rad)
    # Dark internal lining below the open lip and rings along the curled tube.
    tube('black',P[-7:],[r*.84 for r in rad[-7:]])
    for u in(.22,.46,.72,.91,1.0):
        k=min(29,round(u*29));a=P[max(0,k-1)];b=P[min(k+1,29)]
        if k==29: a=tuple(np.array(P[k])-(np.array(P[k])-np.array(a))*.35);b=P[k]
        tube('gild',[a,b],[rad[k]*1.07,rad[k]*1.045])
    p,q=np.array(P[-1]),np.array(P[-2]);d=p-q;d/=np.linalg.norm(d);u=np.cross(d,(0,0,1));u/=np.linalg.norm(u);v=np.cross(d,u);r=rad[-1]
    V=[tuple(p+(u*math.cos(a)+v*math.sin(a))*rr) for rr in (r*1.06,r*.82) for a in np.linspace(0,2*PI,32,endpoint=False)]
    add('gild',V,[(k,(k+1)%32,(k+1)%32+32,k+32) for k in range(32)])
    # Support saddles sit under the horn; straps read as bronze rather than floating.
    for k in(6,17):
        px,py,pz=P[k]
        box('beam',(px,py,z-L*.27),(.34,.4,pz-z+L*.27))
def hallstep(x,y,w,d,z,h,rh,mat='timber'):
    box('stone',(x,y,z-.45),(w+.25,d+.3,.45))
    longhouse(x,y,w,d,z,z+h,rh,mat=mat,horns=True,wins=max(2,int(w/2.1)))
    for k in range(2):window(x+(k-.5)*w*.4,y-d*.5,z+h*.2,.48,h*.46,-PI/2)
def small_original(level):
    from house_small import hut,fence,logs
    pigment();n=level;a,b=((5.3,3.8),(7.4,5.2),(9.6,6.6))[n-1];P=rect(a,b);yard(P,.04,'grass')
    if n==1:fence(P,1.1,gap=(0,),gate=1.2)
    else:palisade(P,0,1.7 if n==2 else 2.45,gap=(0,),gate=1.6)
    w,d,z,h,rh=((5.0,2.7,.0,1.6,1.4),(6.2,3.0,.65,2.5,2.1),(8.0,3.5,1.6,3.2,2.8))[n-1]
    hallstep(-.7,1.25,w,d,z,h,rh)
    if n>1:hallstep(-1.6,-1.4,w*.75,d*.8,.1,1.7 if n==2 else 2.5,1.7 if n==2 else 2.3)
    warhorn(-3.4,.95,z+h+rh+.25,(3.4,5.2,7.0)[n-1],(.75,1.1,1.45)[n-1])
    hut(a-1.1,-b+1.5,2.0,2.6,1.5,1.0,PI/2,rm='thatch')
    logs(-a+1.2,-b+.8)
    if n==3:arch(0,-b,0,2,2.8,1.0,3.5,4.0,mat='timber',ring='iron',glow=False)
def castle_original(size):
    pigment();s=size;v=lambda *a:a[s-1];P=rect(13.7,8.35);yard(P,.04,'grass');palisade(P,0,v(2.7,3.5,4.1),gap=(0,),gate=2.2)
    # Three offset longhouses climb on real stone terraces; roof of each is under the next.
    lo=[(-3.7,-3.0,12.0,4.5,0,v(3.1,3.6,4.2),v(3.4,4.0,4.6)),(-.1,.9,13.4,4.9,v(2.7,3.5,4.2),v(3.8,4.9,6.0),v(4.0,4.6,5.2)),(2.3,4.7,14.2,4.7,v(5.8,8.6,12.0),v(4.4,5.5,6.5),v(4.4,5.2,6.0))]
    for x,y,w,d,z,h,rh in lo:
        slab(rect(w/2+.3,d/2+.2,x,y),0,z+.05,'stone',top='floor')
        hallstep(x,y,w,d,z,h,rh)
    x,y,w,d,z,h,rh=lo[-1]
    warhorn(-6.0,4.2,z+h+rh+.25,v(9.2,11.4,13.2),v(1.9,2.5,3.15))
    # Circuit stair has timber rails and distinct flights.
    for x,y0,y1,z0,z1 in ((-9.6,-6.6,-.8,.1,lo[1][4]+.1),(9.7,-.6,4.9,lo[1][4]+.1,lo[2][4]+.1)):
        ramp('plank',(x,y0,z0),(x,y1,z1),1.8,0)
        for f in np.linspace(.08,.95,7):box('beam',(x+.8,y0+(y1-y0)*f,z0+(z1-z0)*f),(.17,.17,.85))
    arch(0,-8.25,0,2.8,3.4,1.2,5.6,4.7,mat='timber',ring='iron',glow=False)
    for side in(-1,1):
        brazier(side*4.8,-7.0,.12,.7)
        if s>1:longhouse(side*11,-4.8,4.0,2.9,.1,v(0,3.2,4.2),v(0,2.8,3.8),rot=PI/2,horns=False,rm='thatch')
    if s==3:
        for side in(-1,1):flag(side*10.3,3.8,lo[-1][4]+3.0,2.5,1.9,.95)

def horn_stand(x,y,z,L,R):
    # A small independent sounding rack, not yet an architectural rooftop horn.
    box('beam',(x,y,z-.8),(.25,.25,1.4));box('beam',(x+L*.40,y-L*.24,z-.8),(.25,.25,1.15))
    warhorn(x,y,z,L,R)
def small(level):
    from house_small import hut,fence,logs,hay
    pigment();n=level;a,b=((5.3,3.8),(7.4,5.2),(9.6,6.6))[n-1];P=rect(a,b);yard(P,.04,'grass')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.25)
        hut(-1.85,1.15,5.55,3.65,2.85,3.0,PI/2,mat='timber')
        hut(2.8,1.65,3.65,2.3,1.8,1.2,rm='thatch')
        logs(2.45,-2.1);hay(-3.9,-2.6,.72);return
    if n==2:
        palisade(P,0,1.75,gap=(0,),gate=1.6)
        longhouse(-.85,2.1,10.8,3.9,.05,4.0,3.0,horns=False)
        hut(-4.2,-1.85,4.4,2.8,2.55,1.6,rm='roof')
        hut(4.9,-2.0,3.0,3.8,2.15,1.6,PI/2,rm='thatch')
        logs(.4,-2.6);return
    ring_wall(P,0,2.45,.66,gap=(0,),gate=1.8)
    sqtower(-4.0,1.3,4.8,0,10.9,4.8,head=False,win=True,b=4.9,mat='stone')
    slab(rect(4.7,2.9,3.9,2.55),0,1.4,'stone',top='floor')
    # First horn saddle in bare timber, no curved sounding tube.
    for x in(1.1,4.2,7.2):
        for y in(1.5,3.6):box('beam',(x,y,1.4),(.42,.42,1.8))
        box('beam',(x,2.55,2.9),(.43,2.3,.32))
    for j in range(5):box('copper',(3.0+j*.55,-3.2,.07),(2.2,.45,.13),PI/2)
    arch(0,-b,0,2.1,2.9,.8,3.7,3.9,mat='timber',ring='iron',glow=False)
def castle(size):
    if size==3:return castle_original(size)
    pigment();s=size;P=rect(13.6,8.35);yard(P,.04,'grass')
    palisade(P,0,2.8 if s==1 else 3.45,gap=(0,),gate=2.2)
    # Only two overlapping longhouses at L4, joined by a single staircase,
    # with room for later growth. L5 builds the third tall terrace foundation,
    # but leaves its hall timbers open rather than three complete roofs.
    z=5.25 if s==1 else 9.4
    lower=(-3.1,-2.55,11.6,4.75,.12,3.65 if s==1 else 4.4,3.4 if s==1 else 4.0)
    upper=(1.7,3.0,13.0,5.2,z,4.4 if s==1 else 5.9,4.0 if s==1 else 4.9)
    for x,y,w,d,zz,h,rh in (lower,upper):
        slab(rect(w/2+.25,d/2+.18,x,y),0,zz+.1,'stone',top='floor')
        hallstep(x,y,w,d,zz,h,rh)
    x,y,w,d,zz,h,rh=upper
    # Horn at L4 is an open form with exposed timber/copper hoops; L5 has a bare untrimmed shell.
    L,R=(7.0,1.7) if s==1 else (10.9,2.50)
    X,Y,Z=-4.9,3.35,zz+h+rh+.15
    ts=np.linspace(0,1,26)
    P0=[(X+L*.99*math.sin(u*PI/2),Y-L*u*.62,Z+L*(.32*math.sin(PI*u)-.035*u+.42*u**3)) for u in ts]
    rad=[R*(.15+.27*u+.58*u**4) for u in ts]
    if s==2:tube('copper',P0,rad);tube('black',P0[-6:],[r*.84 for r in rad[-6:]])
    for k in range(2,len(P0),4):
        p0=np.array(P0[k]);d=np.array(P0[min(k+1,25)])-np.array(P0[k-1]);d/=np.linalg.norm(d)
        u=np.cross(d,(0,0,1));u/=np.linalg.norm(u);v=np.cross(d,u);rr=rad[k]
        V=[tuple(p0+(u*math.cos(a0)+v*math.sin(a0))*r) for r in (rr*1.12,rr*.78) for a0 in np.linspace(0,2*PI,24,endpoint=False)]
        add('beam' if s==1 else 'copper',V,[(i,(i+1)%24,(i+1)%24+24,i+24) for i in range(24)])
        if s==1:box('beam',(p0[0],p0[1],Z-.8),(.26,.36,p0[2]-Z+.8))
    if s==1:
        for side in(-1,1):tube('beam',[(p[0],p[1]+side*r*.8,p[2]) for p,r in zip(P0,rad)],[.12]*len(P0),8)

    ramp('plank',(-9.6,-6.65,.1),(-9.6,2.65,z+.1),2.0,0)
    for f in np.linspace(.08,.95,8):box('beam',(-8.7,-6.65+9.3*f,.1+z*f),(.18,.18,1.0))
    if s==2:
        # A third wing foundation: open timber uprights and crossbeams, not
        # another finished gabled hall. The grand scene will roof this gallery.
        slab(rect(4.6,2.7,7.7,-2.2),0,3.1,'stone',top='floor')
        for xx in(3.7,6.4,9.1,11.7):
            for yy in(-4.6,.2):box('log',(xx,yy,3.1),(.42,.42,4.3))
            box('beam',(xx,-2.2,7.1),(.26,5.2,.28))
        for yy in(-4.6,.2):box('beam',(7.7,yy,7.1),(8.4,.3,.3))
    else:
        hut_ = __import__('house_small').hut
        hut_(8.2,-4.3,5.3,2.9,2.3,1.9,rm='thatch')
    arch(0,-8.25,0,2.8,3.4,1.2,5.6,4.7,mat='timber',ring='iron',glow=False)
    for side in(-1,1):brazier(side*4.8,-7.05,.12,.65)

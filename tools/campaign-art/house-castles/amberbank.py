"""Amberbank: ivory star fortress with an amber lantern at its heart."""
from house_kit import *
import house_kit as H
NAME='Amberbank'
GATE=(0,8.85)
GATES=((0,3.8),(0,5.65),(0,5.65))

def pigment():H.STYLE.update(stone=(1.34,1.30,1.23),trim=(1.20,1.15,1.08),floor=(1.14,1.1,1.0))

def star(a,b,inner=.58):
    # front notch and two forward arms; five sharp bastions, not a hexagonal keep.
    return [(a*(1 if k%2==0 else inner)*math.cos(-PI/2+PI/5+k*PI/5),b*(1 if k%2==0 else inner)*math.sin(-PI/2+PI/5+k*PI/5)) for k in range(10)]

def ring_strip(P,Q,z,mat):
    N=len(P);V=[(*p,z) for p in P+Q];add(mat,V,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)])

def lantern(x,y,r,z,h,stage):
    # round low amber-domed heart, slit lights; warm top window the signature.
    drum(x,y,r,0,z,rows=max(1,min(3,stage-1)),batter=.10,ban=2.1 if stage>3 else 0)
    dome(x,y,r*.94,z+.1,h,ribs=12,fin='bronze')
    top=z+h+.20;R=r*.34
    lathe('bronze',x,y,[(R*1.15,top-.25),(R*1.05,top),(R*1.05,top+.16)],24,False)
    lathe('black',x,y,[(R*.94,top+.12),(R*.94,top+r*.30)],24)
    for k,a in enumerate(np.linspace(0,2*PI,10,endpoint=False)):
        window(x+R*.94*math.cos(a),y+R*.94*math.sin(a),top+.16,R*.52,r*.23,a,'ember',False)
        box('bronze',(x+R*.98*math.cos(a),y+R*.98*math.sin(a),top+.14),(.15,.20,r*.31),a)
    lathe('bronze',x,y,[(R*1.10,top+r*.30),(R*.83,top+r*.37),(R*.32,top+r*.54),(.02,top+r*.60)],20,False)
    ball('ember',x,y,top+r*.63,r*.18,r*.18,r*.25,n=14);lamp((x,y-.3,top+.45),45+stage*18,(1,.55,.12))

def bastions(a,b,h,n):
    P=star(a,b,.42);Q=star(a*.90,b*.90,.49);R=star(a*.82,b*.82,.53)
    # steep thick stone talus slopes directly into all five geometric arrow-points.
    N=10;V=[(*p,z) for P0,z in ((P,.02),(Q,h*.37),(R,h)) for p in P0]
    add('stone',V,[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]+[(i+N,(i+1)%N+N,(i+1)%N+2*N,i+2*N) for i in range(N)])
    yard(R,h,'floor');Q2=star(a*.70,b*.70,.55);ring_strip(R,Q2,h+.06,'trim')
    for k in range(10):
        p=np.array(R[k]);q=np.array(R[(k+1)%N]);d=q-p;L=np.linalg.norm(d);ang=math.atan2(d[1],d[0]);m=max(2,int(L/.9))
        for j in range(m):
            c=p+d*((j+.5)/m);box('stone',(c[0],c[1],h+.1),(L/m*.53,.45,.55+.10*n),ang)
        # dark firing slits in the inclined upper faces
        p,q=np.array(Q[k]),np.array(Q[(k+1)%N]);d=q-p;ang=math.atan2(d[1],d[0])-PI/2
        for t in(.24,.56,.83):
            c=p+d*t;rr=np.array(R[k])+(np.array(R[(k+1)%N])-np.array(R[k]))*t;c=c*.72+rr*.28
            window(*c,h*.49,.35+.055*n,.7+.13*n,ang,'black',False)
    return R

def castle(size):
    if size<3:return phase(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=13.6,8.7;h=lv(5.6,7.4,9.0);R=bastions(a,b,h,s+3)
    ramp('floor',(0,-8.85,0),(0,-3.1,h+.2),3.0)
    arch(0,-4.1,h*.70,2.6,lv(3.9,4.6,5.6),1.45,4.5,lv(5.6,6.1,7),glow=False)
    for side in(-1,1):lion(side*1.8,-7.8,.1,.68+s*.12)
    # Five radial paths and low side pavilions accent the star points; the central dome is low, not a spire.
    for k in range(0,10,2):
        x,y=R[k];z=h+.05
        box('floor',(x*.62,y*.62,z),(.68,math.hypot(x,y)*.42,.12),math.atan2(y,x)-PI/2)
        if s>1 and y>-.5:
            rr=lv(0,.85,1.0);drum(x*.83,y*.83,rr,h,h+lv(0,1.55,2.25),rows=0,batter=.06);dome(x*.83,y*.83,rr*.91,h+lv(0,1.55,2.25),lv(0,.8,1.2),8,fin='bronze')
        if s==3 and k in(2,6):brazier(x*.87,y*.87,z,.65)
    lantern(0,.7,lv(3.5,4.15,4.75),h+lv(5.3,5.25,6.5),lv(3.7,4.3,5.0),s+3)
    flag(-3.3,3,h+lv(3.2,5,6.2),2.6,1.55,.88)

def phase(n):
    from house_small import fence,hut,hay,patch
    pigment()
    if n==1:
        # Straight, angular farmhouse + straw shed, no star or amber beacon.
        P=[(-4.8,-3.8),(3.8,-3.8),(5.4,.2),(3.25,4.1),(-3.7,4.1),(-5.0,1.3)]
        yard(P,.03,'grass');fence(P,1.1,gap=(0,),gate=1.3)
        box('stone',(.9,1.1,0),(4.75,3.7,2.65));pyramid(.9,1.1,5.2,4.1,2.65,2.25,.12,fin=False)
        window(.9,-.77,.1,.80,1.55,-PI/2,'ember');hut(-3.3,2.4,2.1,1.65,1.45,.95,rm='thatch');patch(-2.3,-1.1,2.5,1.9);return
    if n==2:
        P=rect(6.6,5.65);yard(P,.045,'floor');ring_wall(P,0,1.6,.7,gap=(0,),gate=1.6)
        # Low asymmetric L-villa, shaded courtyard and distinct tall enclosed roofline.
        hall(-2.8,2.1,5.4,4.9,0,4.9,3.4,ww=.58,wh=1.45)
        hut(3.0,2.25,5.0,3.55,3.1,1.75,mat='stone')
        hut(4.55,-1.4,2.6,4.55,2.4,1.5,mat='stone',rot=PI/2)
        pool(-1.4,-1.85,1.35,1.0,.11);hay(-4.25,-3,.55);return
    if n==3:
        # A plain single keep with two low sloping bastion foundations; no glowing dome.
        P=rect(7.4,5.65);yard(P,.05,'floor');ring_wall(P,0,3.0,.86,gap=(0,),gate=2.1)
        sqtower(.45,1.4,5.85,0,7.65,2.4,band='bronze',ban=1.7)
        arch(0,-5.65,.06,2.1,3.35,1.2,3.4,4.65,glow=False)
        for x,y,s in((4.95,.45,1),(-4.95,2.2,-1)):
            P0=[(x-s*1.75,y-1.15),(x+s*2.1,y),(x-s*1.75,y+2.0)]
            P1=[((a+x)*.5,(b+y)*.5,1.2) for a,b in P0];V=[(a,b,.05) for a,b in P0]+P1
            add('stone',V,[(0,1,4,3),(1,2,5,4),(2,0,3,5),(3,4,5)])
        return
    # The first three point-bastions at level four; a fourth constructed at five.
    a,b=13.6,8.7;h=4.4 if n==4 else 6.35;angles=[-PI/2+PI/5+k*2*PI/5 for k in range(5)]
    selected=(1,2,3) if n==4 else (0,1,2,3);outline=[]
    for k,t in enumerate(angles):
        radial=1.0 if k in selected else .57
        outline.append((a*radial*math.cos(t),b*radial*math.sin(t)));t+=PI/5
        outline.append((a*.52*math.cos(t),b*.52*math.sin(t)))
    rim=[(x*.87,y*.87) for x,y in outline];N=len(outline);V=[(*p,z) for Q,z in((outline,.02),(rim,h)) for p in Q]
    add('stone',V,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)]);yard(rim,h,'floor')
    for k,(p,q) in enumerate(zip(rim,rim[1:]+rim[:1])):
        if k in(8,9):continue
        wall(p,q,h,h+1.3,.75,slits=False) if k//2 in selected else box('trim',((p[0]+q[0])/2,(p[1]+q[1])/2,h),(math.dist(p,q),.36,.3),math.atan2(q[1]-p[1],q[0]-p[0]))
    ramp('floor',(0,-8.85,0),(0,-3.45,h+.1),2.45)
    arch(0,-3.95,h*.70,2.45,3.85,1.3,4.0,5.3,glow=False)
    if n==4:
        # Unroofed drum masonry and a scaffold frame; no glowing lantern at all.
        r=3.4;drum(0,.9,r,h,h+5.3,rows=1,batter=.10)
        for t in np.linspace(0,2*PI,8,endpoint=False):
            x,y=r*math.cos(t),.9+r*math.sin(t);box('timber',(x,y,h),(.24,.24,9.85))
            box('beam',(x,y,h+6.5),(.25,1.1,.22),t)
        box('timber',(0,.9,h+9.5),(r*1.9,.30,.30));box('timber',(0,.9,h+9.5),(.30,r*1.9,.30))
        hut(-5.65,2.1,3.0,2.6,2.4,1.25,mat='stone',z=h)
    else:
        # Low plain dome and unlit oculus, no gilded crown or amber top flame.
        drum(0,.72,4.05,h,h+8.0,rows=2,batter=.10);dome(0,.72,3.8,h+8.15,3.45,10,fin='stone')
        lathe('stone',0,.72,[(.65,h+11.35),(.60,h+11.65),(.38,h+11.73)],16,False)
        for k in (2,4,6):
            x,y=rim[k];hut(x*.73,y*.73,2.8,2.15,2.4,1.48,mat='stone',z=h)
def small(level):phase(level)

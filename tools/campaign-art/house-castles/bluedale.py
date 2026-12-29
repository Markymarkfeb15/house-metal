"""Bluedale: Raven's two leaning stone keeps linked by high stacked bridges."""
from house_kit import *
import house_kit as H
NAME='Bluedale'
GATE=(0,8.4)
GATES=((0,4.5),(0,5.6),(0,7.0))
def pigment():H.STYLE.update(stone=(.34,.33,.42),trim=(.46,.42,.50),floor=(.42,.40,.46))
def leaning(x,y,w,d,z,rh,shift,flagged=False):
    # Vertical section shifts inward smoothly, so it really leans without tapering.
    P=rect(w/2,d/2);a=[(x+u,y+v,0) for u,v in P];b=[(x+shift+u,y+v,z) for u,v in P];V=a+b
    F=[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(4,5,6,7)]
    U=[]
    for j in range(4):ll=math.dist(P[j],P[(j+1)%4]);U.append([(0,0),(ll,0),(ll,z),(0,z)])
    U.append([(0,0),(w,0),(w,d),(0,d)])
    add('stone',V,F,U)
    for zz in np.arange(2.5,z-1.6,3.4):
        xx=x+shift*zz/z
        for i in(-1,1):window(xx+i*w*.23,y-d/2-.03,zz,.43,1.7,-PI/2)
        window(xx+w/2,y,zz,.43,1.6,0)
    for zz in (1.0,z*.38,z*.70,z-.28):
        xx=x+shift*zz/z;box('trim',(xx,y,zz),(w+.2,d+.2,.19))
    xx=x+shift;gable(xx,y,d,w,z,rh,PI/2,.48)
    window(xx,y-d/2-.03,z+rh*.18,.56,rh*.35,-PI/2)
    for i in(-1,1):spike(xx+i*w*.44,y-d*.5,z-.04,2.2,.28)
    if flagged:flag(xx,y,z+rh+.45,2.0,1.65,.85)
    if z>11:banner(xx,y-d/2-.08,z-1.9,w*.35,min(4.5,z*.3),off=.15)
def span(a,b,z,w=1.45,roof=False):
    bridge(a,b,z,n=1,t=w,thick=.75,foot=lambda x,y:z-.6,rise=2.05)
    if roof:
        arcade(a,b,z+.2,2.8,max(2,int(math.dist(a,b)/2.8)),.56,lit=False)
        c=((a[0]+b[0])/2,(a[1]+b[1])/2)
        gable(*c,math.dist(a,b),w,z+3.0,1.8,math.atan2(b[1]-a[1],b[0]-a[0]),.25)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.7,4.2;P=rect(a,b);fence(P,1.05,gap=(0,),gate=1.15);yard(P,.05,'grass')
        hut(-2.7,1.1,3.9,2.8,2.5,3.15,PI/2,mat='stone')
        hut(3.0,1.3,2.8,2.2,1.8,1.25,rm='thatch')
        # Small footbridge across the dry central channel hints at the high bridges.
        yard(rect(.52,3.5,0,.1),.09,'earth')
        ramp('plank',(-1.25,.05,.25),(1.25,.05,.25),1.25,.08);hay(3.2,-2.1,.60)
        return
    a,b=(7.6,5.4) if n==2 else (9.5,6.8);P=rect(a,b);yard(P,.10);ring_wall(P,0,2.1 if n==2 else 3.3,.72,gap=(0,),gate=1.45 if n==2 else 1.75)
    if n==2:
        leaning(-4.2,1.8,3.8,4.0,4.4,3.9,.6)
        leaning(4.2,1.4,3.5,3.6,3.6,3.5,-.4)
        span((-2.1,1.5),(2.3,1.5),2.7,1.2)
        box('beam',(0,-5.4,2.2),(3.6,.35,.45));banner(0,-5.62,2.25,1.1,1.3)
    else:
        leaning(-5.7,1.4,4.2,4.4,9.5,5.0,1.0,True)
        leaning(5.6,1.6,4.0,4.0,4.8,4.0,-.6)
        span((-2.9,1.5),(3.1,1.5),4.6,1.35)
        arch(0,-6.75,0,1.95,2.9,1.0,3.2,4.3)
        hut(5.7,-3.9,2.8,2.0,1.9,1.3,rm='thatch')
def castle(size):
    pigment();s=size;lv=lambda *v:v[s-1]
    P=[(-12.8,-5.6),(-4.4,-8.1),(4.4,-8.1),(12.8,-5.6),(12.8,5.7),(4.0,8.3),(-4.0,8.3),(-12.8,5.7)]
    yard(P,.12);ring_wall(P,0,lv(4.1,5.3,6.1),.94,gap=(1,),gate=2.0,ban=(1,4,6))
    arch(0,-8.38,0,2.5,3.8,1.35,4.2,lv(5.6,6.5,7.5))
    lx,rx,y=-8.5,8.5,1.2;L=lv(13.8,17.5,26.0);R=lv(12.0,15.0,23.0);ls,rs=lv(1.4,2.2,3.6),lv(-1.0,-2.0,-3.0)
    leaning(lx,y,5.7,6.1,L,lv(7.0,7.8,9.5),ls,True)
    leaning(rx,y,5.3,5.9,R,lv(6.2,6.9,8.3),rs,True)
    for zz in lv([7.0],[7.0,13.0],[8.0,15.0,22.0]):
        xl=lx+ls*min(1,zz/L)+2.5;xr=rx+rs*min(1,zz/R)-2.4
        span((xl,y),(xr,y),zz,1.7,roof=s>1 and zz==lv(0,13.0,15.0))
    for side in(-1,1):
        hall(side*8.7,-3.8,4.4,3.3,0,lv(3.4,4.8,6.0),lv(3.4,4.0,4.8),rot=PI/2,ww=.4,wh=1.5,butt=False)
        rook(side*11.2,-2.0,lv(4.2,5.5,6.4),.75,side)
    if s>1:
        for x,y0 in [(-11.1,5.7),(11.1,5.7)]:
            sqtower(x,y0,2.15,0,lv(0,8.5,10.8),lv(0,4.4,5.6),head=False,win=False,flare=.25)
    if s==3:
        # Three lit bridge levels, and a small covered bridge over the gate.
        for k in(-1,1):spike(k*2.6,-8.1,7.5,3.5,.38)
        gable(0,-8.1,4.6,1.8,7.5,3.6,0,.3)
        for a in(-1,1):rook(a*3.3,1.2,22.5,.98,a)

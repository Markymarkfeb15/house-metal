"""Whitewater: the Crown fountain palace, a royal cascade down the central stair."""
from house_kit import *
import house_kit as H
NAME='Whitewater'
GATE=(0,9.0)
GATES=((0,3.85),(0,5.4),(0,6.9))
def pigment():H.STYLE.update(stone=(1.30,1.24,1.05),trim=(1.13,1.06,.91),floor=(1.12,1.08,.94))
def waterfall(w,y0,y1,z0,z1):
    # Continuous ribbon falling over real stone stair risers, ice in winter, lighter ripples on the treads.
    steps=max(3,int((z1-z0)*2.3));dy=(y1-y0)/steps;dz=(z1-z0)/steps
    for k in range(steps):
        y=y0+dy*k;z=z0+dz*k;cy=y+dy/2
        box('stone',(0,cy,0),(w+1.15,dy+.06,z+dz))
        box('trim',(0,cy,z+dz-.15),(w+1.45,dy+.13,.15))
        add('moat',[(-w*.48,y,z+dz+.055),(w*.48,y,z+dz+.055),(w*.48,y+dy,z+dz+.055),(-w*.48,y+dy,z+dz+.055)],[(0,1,2,3)])
        add('ice',[(-w*.48,y-.038,z+.02),(w*.48,y-.038,z+.02),(w*.48,y-.038,z+dz+.055),(-w*.48,y-.038,z+dz+.055)],[(0,1,2,3)])
        for side in(-1,1):
            box('trim',(side*(w*.5+.33),cy,z+dz+.25),(.45,dy+.1,.29))
        if k%2==0:
            box('ice',(math.sin(k)*w*.19,cy,z+dz+.07),(w*.18,.075,.024))
def crown_tower(x,y,r,z,h,roof,orn):
    # Clear crown cap on a palace tower with tall arched windows and family-color band.
    lathe('stone',x,y,[(r*1.15,z),(r*1.13,z+.4),(r,z+.8),(r,z+h)],32)
    for f in(.25,.64,.90):lathe('trim',x,y,[(r,z+h*f),(r*1.065,z+h*f+.1),(r,z+h*f+.3)],32,False)
    for a in(-2.5,-1.55,-.55,.1):
        for f in(.23,.59):
            if h>4:window(x+r*math.cos(a),y+r*math.sin(a),z+h*f,.59,h*.22,a)
    lathe('roof',x,y,[(r*.95,z+h),(r*.96,z+h+roof*.22),(r*.70,z+h+roof*.76),(r*.45,z+h+roof)],28,False)
    if orn:crowntop(x,y,z+h+roof*.66,r*.65)
    else:ball('gold',x,y,z+h+roof,r*.34)
def basin(w,b,y,z=.06,x=0):
    P=rect(w/2,b/2,x,y);yard(P,z,'moat')
    for a,c in zip(P,P[1:]+P[:1]):
        dx=c[0]-a[0];dy=c[1]-a[1]
        box('trim',((a[0]+c[0])/2,(a[1]+c[1])/2,z-.1),(math.hypot(dx,dy)+.22,.32,.41),math.atan2(dy,dx))
    for k in range(3):
        box('ice',(x+(k-1)*w*.22,y+.16*math.sin(k),z+.016),(w*.13,.06,.022))
def small_original(level):
    from house_small import hut,fence
    pigment();n=level;a,b=((5.55,3.8),(7.5,5.25),(9.5,6.8))[n-1];P=rect(a,b);yard(P,.015,'grass')
    if n==1:fence(P,1.1,gap=(0,),gate=1.4)
    else:ring_wall(P,0,1.65 if n==2 else 2.5,.68,gap=(0,),gate=1.45 if n==2 else 1.8)
    w,z,h=((2.0,1.3,2.7),(2.9,2.4,3.7),(3.6,3.9,5.3))[n-1]
    basin(w*1.65,1.35 if n<3 else 1.8,-b*.60)
    waterfall(w,-b*.46,.55,z0=.2,z1=z)
    # Source tower, roof in house color and fountain mouth under it.
    crown_tower(0,1.25,(1.40,1.8,2.2)[n-1],z,h,(1.0,1.6,2.1)[n-1],n>1)
    arch(0,.15,z-.40,w*.60,1.35,.70,w+1.2,1.65,glow=False)
    add('moat',[(-w*.34,-.23,z+.02),(w*.34,-.23,z+.02),(w*.34,-.23,z+1.15),(-w*.34,-.23,z+1.15)],[(0,1,2,3)])
    hut(a-1.45,1,2.55,2.15,1.65,1.1,PI/2,rm='thatch',mat='stone')
    if n>1:lion(-a*.61,-b*.63,.12,.55 if n==2 else .75,'gild')
    if n==3:arch(0,-b,0,2.7,2.8,1.1,4.2,4.1,glow=False)
def castle_original(size):
    pigment();s=size;v=lambda *a:a[s-1];a,b=13.65,8.65
    P=rect(a,b);yard(P,.04,'floor');ring_wall(P,0,v(2.8,3.5,4.0),.76,gap=(0,),gate=3.1)
    h0=v(5.6,8.8,12.1);w=v(5.2,6.5,7.6)
    basin(w*1.65,2.8,-6.8)
    waterfall(w,-5.5,1.65,.25,h0)
    # Side waterfalls meet the gate's basins; each is fed by a spillway at the upper palace.
    for side in(-1,1):
        x=side*5.0
        slab(rect(3.7,3.35,x,4.25),0,h0*.56,'stone',top='floor')
        hall(x,4.65,6.8,5.7,h0*.56,h0*.56+v(3.5,5.5,6.9),v(2.6,3.4,4.1),ww=.7,wh=1.8,rows=1 if s==1 else 2)
        arcade((side*4.5,2.0),(side*10.8,2.0),h0*.56,v(3.0,4.0,5.1),3,d=.6)
        # Terrace lateral spillways, visible below front windows.
        qx=side*(w*.5+.8)
        for j in range(8):
            yy=-5.2+(j+.5)*.79;zz=.2+h0*.40*j/8
            box('stone',(qx,yy,0),(1.35,.85,zz+.50))
            box('moat',(qx,yy,zz+.50),(1.00,.85,.05));box('ice',(qx,yy-.40,zz+.10),(1.00,.05,.45))
        basin(2.55,2.65,-6.35,x=qx)
        lion(side*5.7,-7.25,.18,.82 if s==1 else 1.02,'gild')
        crown_tower(side*7.5,5.0,v(1.7,2.15,2.6),h0*.56,v(5.2,8.5,11.0),v(1.55,2.42,3.2),True)
    crown_tower(0,4.5,v(2.25,2.8,3.5),h0,v(6,9.3,12),v(2.0,3.0,3.8),True)
    arch(0,1.8,h0-.65,w*.70,2.50,1.6,w+1.4,3.10,glow=False)
    add('moat',[(-w*.35,.97,h0+.02),(w*.35,.97,h0+.02),(w*.35,.97,h0+2.0),(-w*.35,.97,h0+2.0)],[(0,1,2,3)])
    # A short marble footbridge across the fountain apron leads from the central gate to the two arcades.
    arch(0,-8.6,0,3.1,3.7,1.2,5.0,4.9,glow=False)
    for side in(-1,1):
        brazier(side*3.15,-8.1,.14,.58)
        if s>1:flag(side*9.1,4.7,h0*.56+v(0,8.6,11.3),2.6,1.9,1.0)

def spout(x,y,z,w):
    # The fountain starts as a stone trough fed from a simple carved spout.
    box('stone',(x,y,z),(w,1.05,2.3))
    box('trim',(x,y,z+2.25),(w+.22,1.22,.2))
    window(x,y-.54,z+.75,w*.46,.68,-PI/2,'black',True)
    add('moat',[(x-w*.19,y-.57,z+.2),(x+w*.19,y-.57,z+.2),(x+w*.19,y-.57,z+1.12),(x-w*.19,y-.57,z+1.12)],[(0,1,2,3)])
    basin(w*1.45,1.35,y-1.02,z+.08,x=x)
def small(level):
    from house_small import hut,fence,patch
    pigment();n=level;a,b=((5.55,3.8),(7.5,5.25),(9.5,6.8))[n-1];P=rect(a,b);yard(P,.015,'grass')
    if n==1:
        fence(P,1.1,gap=(0,),gate=1.4)
        box('stone',(-1.35,1.65,.15),(5.45,3.05,3.85))
        box('roof',(-1.35,1.45,4.02),(5.95,3.65,.23))
        arcade((-3.85,-.22),(1.15,-.22),.1,2.9,3,d=.4)
        box('trim',(-1.35,-.15,3.16),(5.6,.95,.25))
        for xx in(-3.0,0.1):window(xx,.12,1.18,.5,1.3,-PI/2)
        box('trim',(-1.35,1.45,4.23),(6.03,3.75,.25))
        patch(2.5,-1.7,3.0,2.25)
        hut(a-1.15,1.35,2.35,1.9,1.5,1.1,PI/2,rm='thatch',mat='stone')
        return
    if n==2:
        ring_wall(P,0,1.8,.65,gap=(0,),gate=1.6)
        hall(2.0,2.65,9.2,3.5,0,3.65,2.25,ww=.5,wh=1.65,butt=False)
        hall(-4.9,.5,7.8,3.3,0,5.65,3.1,rot=PI/2,ww=.5,wh=1.4)
        hut(4.8,-1.7,3.5,2.8,2.1,1.8,rm='thatch',mat='stone')
        patch(.75,-2.1,2.8,2.4);return
    ring_wall(P,0,2.65,.72,gap=(0,),gate=1.9)
    # Dry foundation for the planned cascade; only the first three courses.
    for k in range(3):box('stone',(-3.3,-2.45+k*1.1,0),(5.2,1.2,.5+.55*k))
    box('stone',(-3.3,1.2,0),(5.5,2.2,2.25));box('floor',(-3.3,1.2,2.25),(5.45,2.15,.10))
    sqtower(5.7,2.0,5.1,0,8.9,4.5,b=4.9,head=False,win=True)
    hall(3.75,-2.35,4.8,2.9,0,2.7,2.0,ww=.5,wh=1.3)
    arch(0,-b,0,2.7,2.8,1.1,4.2,4.1,glow=False)
def castle(size):
    if size==3:return castle_original(size)
    pigment();s=size;a,b=13.55,8.65;P=rect(a,b);yard(P,.04,'floor');ring_wall(P,0,2.75 if s==1 else 3.5,.76,gap=(0,),gate=3.0)
    z=4.8 if s==1 else 8.25;w=5.15 if s==1 else 6.25
    if s==2:basin(w*1.65,2.55,-6.6);waterfall(w,-5.35,1.35,.25,z)
    else:
        for k in range(8):box('stone',(0,-5.1+k*.8,0),(w+1.1,.85,.45+z*(k+1)/8))
        for side in(-1,1):
            for yy in(-4.4,-1.9,.9):box('beam',(side*(w*.54+.5),yy,0),(.32,.32,5.6))
            box('beam',(side*(w*.54+.5),-1.8,5.0),(.26,6.3,.28))
    # Lower square hall rather than a crowned turret; masonry work in L4, plain cap L5.
    if s==1:
        sqtower(0,4.1,4.7,z,z+6.3,0,b=3.8,head=False,win=True)
        for x in(-1.65,1.65):box('beam',(x,4.1,z+6.3),(.23,.23,2.1))
        box('beam',(0,4.1,z+8.18),(3.8,.28,.25))
    else:
        lathe('stone',0,4.1,[(3.3,z),(3.05,z+.6),(2.8,z+10.7)],28)
        cone(0,4.1,2.95,z+10.7,2.3,16,finial=False)
    arch(0,1.6,z-.60,w*.70,2.5,1.3,w+1.25,3.15,glow=False)
    if s==2:add('moat',[(-w*.34,.9,z+.02),(w*.34,.9,z+.02),(w*.34,.9,z+1.95),(-w*.34,.9,z+1.95)],[(0,1,2,3)])
    if s==1:
        # Single finished source tower, two plain low wings on the ground:
        # no later flanking crowned turrets or high stepped Palace façade.
        for side in(-1,1):
            hall(side*6.1,3.85,6.7,4.3,.10,3.9,3.25,ww=.6,wh=1.6)
            lion(side*5.2,-7.05,.12,.68,'stone')
        arcade((-9.2,1.6),(-3.9,1.6),0,2.6,3,d=.52)
        arcade((3.9,1.6),(9.2,1.6),0,2.6,3,d=.52)
    else:
        # L5 has its right crown tower and a raised arcade wing; the left
        # tower site remains an open colonnaded terrace. L6 adds third crown
        # and the full grand symmetrical palace.
        for side in(-1,1):
            x=side*6.7;zz=z*.48
            slab(rect(4.8,4.35,x,3.7),0,zz,top='floor')
            arcade((side*4.1,1.5),(side*10.9,1.5),zz,4.35,3,d=.58)
            if side>0:
                hall(x,4.55,7.7,5.7,zz,zz+4.8,3.4,ww=.6,wh=1.7)
                lathe('stone',x,4.9,[(2.45,zz),(2.2,zz+.65),(2.05,zz+8.4)],28);cone(x,4.9,2.15,zz+8.4,2.45,14,finial=False)
            else:
                # Unroofed royal balcony with real supporting columns.
                box('floor',(x,3.7,zz+4.35),(7.4,4.0,.25))
                for u in(-1,1):
                    for k in range(4):box('trim',(x+u*3.4,2.2+k*.95,zz+4.35),(.38,.38,1.10))
        for side in(-1,1):lion(side*5.75,-7.05,.12,.95,'stone')
    # Dry footbridge over the front pool makes the developing palace walkable.
    ramp('floor',(0,-8.45,.10),(0,-5.55,.55),1.5,0)
    arch(0,-8.6,0,3,3.7,1.2,4.85,4.85,glow=False)
    for side in(-1,1):brazier(side*3.2,-8.0,.12,.6)

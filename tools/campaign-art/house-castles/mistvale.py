"""Mistvale: Crown's long ceremonial arched bridge and palace at its far end."""
from house_kit import *
import house_kit as H
NAME='Mistvale'
GATE=(0,8.9)
GATES=((0,3.7),(0,5.4),(0,6.9))
def pig():H.STYLE.update(stone=(1.28,1.22,1.09),trim=(1.12,1.08,.97),floor=(1.00,.96,.84))
def crown_palace(x,y,w,d,z,h,rt,big=False):
    box('stone',(x,y,z),(w,d,h))
    for u in np.linspace(-w*.32,w*.32,3):
        window(x+u,y-d*.5,z+h*.24,.52,h*.48,-PI/2,'glow')
    for u in (-1,1):
        box('trim',(x+u*w*.49,y-d*.5,z),(.45,.34,h))
        window(x+u*w*.49,y,z+h*.4,.62,h*.36,0 if u>0 else PI)
    pyramid(x,y,w,d,z+h,rt,flare=.38,prof=((1,0),(.78,.20),(.69,.65),(.55,.96),(.48,1)),fin=False)
    # Crown silhouette from distinctly separated gold battlement spikes above mansion roof.
    crowntop(x,y,z+h+rt*.92,w*.28)
    if big:
        for side in(-1,1):
            if w<7:continue
            sqtower(x+side*w*.35,y+d*.20,w*.26,z+h*.55,z+h+rt*.68,0,head=False,win=True)
            crowntop(x+side*w*.35,y+d*.20,z+h+rt*.68,w*.14)
def viaduct(x0,x1,y,z,n,w,rise):
    # Long open bridge. Geometric arches, slender piers, pilasters and continuous parapets.
    bridge((x0,y),(x1,y),z,n,w,.55,foot=lambda x,y:.0,rise=rise)
    span=(x1-x0)/n
    for k in range(n+1):
        x=x0+k*span
        for side in(-1,1):
            box('trim',(x,y+side*w*.43,z*.12),(.52,.56,z*.77))
            box('trim',(x,y+side*w*.48,z-.14),(.68,.65,.37))
            box('stone',(x,y+side*(w*.5-.1),z+.2),(.38,.32,.86))
        if k in(0,n) or k%2==0:
            for side in(-1,1):brazier(x,y+side*w*.38,z+.28,.39)
    for side in(-1,1):box('trim',((x0+x1)/2,y+side*(w*.5-.15),z+.45),(x1-x0,.26,.24))
def small_original(level):
    from house_small import hut,fence
    pig();n=level;a,b=((5.25,3.65),(7.4,5.25),(9.6,6.65))[n-1];P=rect(a,b)
    yard(P,.04,'grass')
    yard(rect(a*.90,1.1 if n<3 else 1.6,0,.7),.07,'moat')
    if n==1:fence(P,1.0,gap=(0,),gate=1.35)
    else:ring_wall(P,0,1.65 if n==2 else 2.6,.72,gap=(0,),gate=1.6)
    l,z,w=((5.5,1.25,1.75),(8.8,2.5,2.1),(12.3,3.7,2.7))[n-1]
    x0=-a+.65;x1=x0+l;yy=.85
    viaduct(x0,x1,yy,z,n+1,w,z*.65)
    crown_palace(x1+.2,yy,(2.9,3.7,4.75)[n-1],(2.5,3,3.6)[n-1],z,(1.75,2.8,4.2)[n-1],(1.05,1.6,2.25)[n-1])
    ramp('floor',(0,-b+.1,.10),(0,yy-w*.5,z+.08),1.35+n*.25,0)
    hut(-a+1.5,-b+1.05,2.45,1.75,1.45,1.1,rm='thatch',mat='stone')
    if n>1:lion(-a+1.0,yy,z+.2,.44 if n==2 else .60,'gild')
    if n==3:arch(0,-b,0,2.35,2.8,1.0,4.0,3.9,glow=False)
def castle_original(size):
    pig();s=size;v=lambda *a:a[s-1];a,b=13.8,8.7;P=rect(a,b);yard(P,.02,'grass')
    # River down the center of the estate, across the front-to-back diagonal of the approach.
    yard(rect(a*.98,3.65,0,.6),.04,'moat')
    ring_wall(P,0,v(2.8,3.3,4.0),.75,gap=(0,1,3),gate=2.5)
    z=v(5.0,7.2,9.6);d=v(3.5,4.2,5.0);y=.75;x0=-13.0;x1=8.0
    viaduct(x0,x1,y,z,v(4,5,6),d,z*.68)
    # Palace really sits on a raised abutment at the far end, not floating on arches.
    slab(rect(4.85,5.45,8.85,2.1),0,z+.2,'stone',top='floor')
    crown_palace(9.3,2.15,v(7.0,8.0,8.6),v(6.1,7.1,7.6),z+.15,v(6.3,9.8,13.8),v(3.4,4.2,5.1),s>1)
    # Entry stair onto the bridge. A ceremonial lion at each end, lamps and floor inlay.
    for side in(-1,1):lion(side*2.1,-7.65,.10,.86,'gild')
    arch(0,-8.65,0,2.9,3.7,1.05,4.8,5.1,glow=False)
    ramp('floor',(0,-8.0,.17),(0,y-d*.45,z+.18),2.65,0)
    for k in range(6+s):
        zz=.20+z*(k+.5)/(6+s);yy=-8+(y-d*.45+8)*(k+.5)/(6+s)
        for side in(-1,1):box('trim',(side*1.48,yy,zz),(.24,.24,1.00))
    for x in(-11.9,-6.6,-1.7,3.4):
        box('gold',(x,y,z+.21),(.42,d*.62,.05))
    if s>1:
        yb=-5.0
        for side in(-1,1):
            x=side*10.0
            hall(x,yb,5.4,3.0,0,v(0,3.6,5.0),v(0,2.4,3.2),ww=.5,wh=1.6)
    if s==3:
        flag(-12.8,y,z+1.0,2.8,1.95,1.0);flag(9.3,2.15,z+v(6.3,9.8,13.8)+v(3.4,4.2,5.1)+2.2,2.8,2.0,1.0)

def small(level):
    from house_small import hut,fence,patch,hay
    pig();n=level;a,b=((5.25,3.65),(7.4,5.25),(9.6,6.65))[n-1];P=rect(a,b)
    yard(P,.04,'grass')
    if n==1:
        fence(P,1.0,gap=(0,),gate=1.3)
        hut(1.75,.75,5.25,3.05,3.55,2.1,PI/2,mat='stone')
        hut(-2.95,1.75,2.55,1.95,1.5,1.0,rm='thatch',mat='stone')
        patch(-2.1,-1.7,3.25,2.1);return
    if n==2:
        ring_wall(P,0,1.9,.68,gap=(0,),gate=1.55)
        hall(-2.65,2.25,7.8,4.05,.1,3.65,2.15,ww=.5,wh=1.4)
        hall(4.85,.25,7.4,3.1,.1,5.4,3.15,rot=PI/2,ww=.5,wh=1.4)
        hut(-4.95,-3.2,2.6,2.0,1.8,1.2,rm='thatch',mat='stone')
        hay(-1.55,-3.2,.85);return
    yard(rect(a*.89,2.0,0,.65),.07,'moat');ring_wall(P,0,2.55,.70,gap=(0,),gate=1.8)
    sqtower(-4.9,3.7,5.2,0,7.7,3.7,head=False,win=True,b=4.8)
    # The surveyors lay only the low bridge pier foundations, no arch or deck.
    for x in(-7.6,-3.65,.3):
        box('stone',(x,.65,.05),(1.55,2.6,1.65));box('trim',(x,.65,1.65),(1.85,2.85,.24))
    for j in range(4):box('stone',(-6.8+j*.82,-3.5,0),(.64,.64,.45))
    arch(0,-b,0,2.4,2.9,.9,4.0,4.,glow=False)
def castle(size):
    if size==3:return castle_original(size)
    pig();s=size;a,b=13.8,8.6;P=rect(a,b);yard(P,.025,'grass');yard(rect(13.5,3.5,0,.7),.05,'moat')
    ring_wall(P,0,2.8 if s==1 else 3.5,.75,gap=(0,1,3),gate=2.5)
    z=5.4 if s==1 else 8.2;d=3.4 if s==1 else 4.3;y=.75
    # The long viaduct starts from the middle-left site. Two arches are not
    # yet built to the far left; palace is an ordinary finished hall at L4,
    # a single crowned tower on an otherwise unfinished base at L5.
    x0=-8.8 if s==1 else -11.25;x1=6.2 if s==1 else 7.4
    # Bridge structure grows from one side. Plain bridge; no lamp/gilt ceremonial fittings.
    if s==1:
        bridge((x0+1.0,y),(x1-2.9,y),z,2,d,.55,foot=lambda x,y:0,rise=z*.68)
        for xx in(np.linspace(x0-.9,x0+1.0,4)):
            for yy in(y-d*.38,y+d*.38):box('beam',(xx,yy,0),(.23,.23,z+.8))
            box('beam',(xx,y,z-.2),(.36,d,.32))
    else:
        bridge((x0,y),(x1,y),z,5,d,.55,foot=lambda x,y:0,rise=z*.68)
        for side in(-1,1):box('stone',((x0+x1)/2,y+side*(d*.5-.15),z+.2),(x1-x0,.25,.6))
        # A plain elevated gate crosses the working viaduct, not the final palace crowning.
        for xx in(-1.38,1.38):box('stone',(xx,y,z+.2),(.60,2.15,6.1))
        box('stone',(0,y,z+6.03),(3.4,2.45,.68));box('beam',(0,y,z+7.75),(3.55,.28,.25))
        for xx in(-1.45,1.45):box('beam',(xx,y,z+6.6),(.25,.25,1.35))
    # Two squat abutments and an empty arch footing where the length grows.
    slab(rect(4.75,4.6,8.6,2.0),0,z+.1,'stone',top='floor')
    if s==1:
        hall(8.6,2.15,7.6,5.15,z,z+6.7,3.9,ww=.65,wh=1.65)
        lion(7.4,-.75,z+.12,.68,'stone')
        box('stone',(-11.8,y,0),(1.15,2.9,z*.45))
    else:
        # Completed tall palace tower on one end but no widened royal roof or
        # its two additional crown turrets, latter reserved for grand L6.
        sqtower(8.9,3.20,6.7,z+.15,z+10.85,3.5,head=False,win=True,b=5.1)
        arcade((4.35,-.85),(12.45,-.85),z,3.15,4,d=.65)
        box('floor',(8.45,0.15,z+3.2),(8.0,2.25,.18))
        for xx in(-12.8,-10.7):box('stone',(xx,y,0),(.80,2.5,z*.55))
    ramp('floor',(0,-8.2,.1),(0,y-d*.43,z+.14),2.60,0)
    arch(0,-8.65,0,2.85,3.65,1,4.8,4.85,glow=False)
    for side in(-1,1):lion(side*2.4,-7.0,.1,.72 if s==1 else .87,'stone')
    # Unconnected work site / storage to the south-west, not full palace wings yet.
    hall(-10.3,-5.0,4.45,2.75,0,3.05 if s==1 else 3.6,2.6,ww=.45,wh=1.5)

"""Oldmill: a timber mill-fort on stilts, spanning its water race."""
from house_kit import *
import house_kit as H
NAME='Oldmill'
GATE=(0,9.0)
GATES=((0,3.45),(0,5.7),(0,5.95))
def pigment():H.STYLE.update(stone=(.98,.94,.78),trim=(.80,.74,.56),floor=(.80,.74,.56))
def beam_between(mat,a,b,width,depth=None):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=np.linalg.norm(u);v=np.cross(u,(0,1,0))
    if np.linalg.norm(v)<.01:v=np.cross(u,(0,0,1))
    v/=np.linalg.norm(v);w=np.cross(u,v);depth=depth or width
    V=[tuple(q+i*v*width/2+j*w*depth/2) for q in(a,b) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,V,[(0,1,2,3),(4,5,6,7)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)])
def millwheel(x,y,z,r,n,paddles):
    # Full open paddle wheel, with paired wooden rims and individual cross-paddles.
    # It turns in the plane of the race, not atop a mine hoist.
    N=40;thick=max(.18,r*.12);half=r*.23
    for side in(-1,1):
        yy=y+side*half;V=[]
        for rr,dy in ((r, -.11*r),(r,.11*r),(r-thick,.11*r),(r-thick,-.11*r)):
            V += [(x+rr*math.cos(a),yy+dy,z+rr*math.sin(a)) for a in np.linspace(0,2*PI,N,endpoint=False)]
        add('timber',V,[(j*N+i,j*N+(i+1)%N,((j+1)%4)*N+(i+1)%N,((j+1)%4)*N+i) for j in range(4) for i in range(N)])
        for a in np.linspace(0,2*PI,n,endpoint=False):
            p=(x+r*.14*math.cos(a),yy,z+r*.14*math.sin(a));q=(x+(r-thick*.35)*math.cos(a),yy,z+(r-thick*.35)*math.sin(a))
            beam_between('beam',p,q,max(.15,r*.085),max(.12,r*.07))
        ball('iron',x,yy+side*r*.09,z,r*.12,r*.09,r*.12)
    for a in np.linspace(0,2*PI,paddles,endpoint=False):
        px=x+r*.92*math.cos(a);pz=z+r*.92*math.sin(a)
        # cross-paddle is a wooden vane set across the race, clear of the hub.
        p=(px-r*.13*math.cos(a),y,pz-r*.13*math.sin(a));q=(px+r*.18*math.cos(a),y,pz+r*.18*math.sin(a))
        beam_between('log',p,q,r*.10,r*.56)
    beam_between('iron',(x,y-half*1.8,z),(x,y+half*1.8,z),r*.18)
def millrace(a,b,y,width):
    # Broad blue channel below the mill, with stone banks and timber sluice.
    yard(rect(a,width/2,0,y),.14,'moat')
    for ss in(-1,1):
        box('stone',(0,y+ss*(width/2+.19),-.08),(a*2,.40,.72))
        box('trim',(0,y+ss*(width/2+.24),.53),(a*2,.55,.18))
    # ripples are shallow lines in the water (not solid ground).
    for k in range(7):
        x=(k-3)*a*.24
        box('ice',(x,y+(-1)**k*width*.20,.155),(a*.10,.08,.035))
def millhall(x,y,w,d,z,h,rh):
    # The timber hall genuinely stands on piers over the water.
    for u in(-.42,-.14,.14,.42):
        for v in(-.37,.37):
            xx=x+u*w;yy=y+v*d
            box('stone',(xx,yy,-.04),(.75,.75,.9))
            box('log',(xx,yy,.8),(.46,.46,max(.4,z-.72)))
            if z>1.8:beam_between('beam',(xx,yy,.75),(xx+w*.14,yy,z-.14),.26)
    box('beam',(x,y,z-.16),(w+.38,d+.38,.32))
    longhouse(x,y,w,d,z,z+h,rh,mat='timber',horns=False,wins=max(3,int(w/2)))
    # Open rail deck and cloth mill banner on its downstream end.
    y0=y-d*.57;box('plank',(x,y0,z),(w,.75,.22))
    for u in np.linspace(-w*.48,w*.48,max(3,int(w))):
        box('beam',(x+u,y0,z+.20),(.14,.14,.95))
    box('beam',(x,y0,z+1.02),(w,.14,.17));banner(x+w*.34,y-d*.51,z+h-.1,.8,1.65,off=.15)
def sluice(x,y,z,w):
    for ss in(-1,1):box('beam',(x,y+ss*w*.43,.12),(.28,.28,z))
    box('beam',(x,y,z),(1.15,w+.45,.38))
    for k in range(5):box('plank',(x,y+(k-2)*w*.16,.35),(.22,w*.12,z*.58))
    box('beam',(x,y,z+.65),(.15,w*.68,.15));ball('iron',x,y,z+.65,.23)
def sack(x,y,z=.15,s=.5):
    ball('bone',x,y,z+s*.54,s*.60,s*.48,s*.75,n=10);box('timber',(x,y,z+s*1.20),(.22*s,.22*s,.16*s))
def natural_stream(a,y):
    # Crooked natural stream and five flat stepping stones. No mason's race.
    xs=np.linspace(-a,a,12);ends=[(x,y+.33*math.sin(x*1.2)) for x in xs]
    V=[(x,yy+q,.11) for x,yy in ends for q in(-.55,.55)]
    add('moat',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(xs)-1)])
    for i in range(4):
        ball('stone',.85,y-.63+i*.41,.17,.38,.28,.16,n=8)
def plank_channel(a,y,width):
    yard(rect(a,width/2,0,y),.12,'moat')
    for s in(-1,1):
        box('plank',(0,y+s*(width/2+.20),-.05),(2*a,.38,.60))
        for x in np.arange(-a+.3,a,.9):box('beam',(x,y+s*width*.58,.0),(.16,.16,.71))
def granary(x,y,z,w,d,h):
    for u in(-.37,.37):
        for v in(-.38,.38):
            box('log',(x+w*u,y+d*v,.05),(.30,.3,z))
    box('beam',(x,y,z-.12),(w+.25,d+.25,.26))
    longhouse(x,y,w,d,z,z+h,h*.82,mat='timber',horns=False,wins=2)
    stairs([(x,y-d*.77,.12),(x,y-d*.46,z)],.78)
def open_millhall(x,y,w,d,z,h,rh):
    # Stone piers, planked raised floor and full open timber roof trusses.
    for u in(-.42,-.14,.14,.42):
        for v in(-.37,.37):
            xx=x+u*w;yy=y+v*d;box('stone',(xx,yy,0),(.75,.75,.8))
            box('log',(xx,yy,.8),(.44,.44,z-.65))
    box('beam',(x,y,z-.16),(w+.38,d+.38,.32))
    for xx in np.linspace(x-w*.48,x+w*.48,5):
        for sign in(-1,1):
            yy=y+sign*d*.44;box('log',(xx,yy,z),(.38,.38,h))
            beam_between('beam',(xx,yy,z+h),(xx,y,z+h+rh),.30)
            beam_between('timber',(xx,yy,z+h),(xx,y-sign*d*.44,z+h),.18)
        beam_between('beam',(xx,y-d*.44,z+h),(xx,y+d*.44,z+h),.18)
    for yy,zz in ((y-d*.42,z+h),(y+d*.42,z+h),(y,z+h+rh)):
        beam_between('beam',(x-w*.52,yy,zz),(x+w*.52,yy,zz),.32)
    # Only the drive-house's lean-to is roofed; the enormous trusses are bare.
    yy=y+d*.28;gable(x+w*.34,yy,w*.30,d*.33,z+1.8,1.9,0,.14)
    box('timber',(x+w*.34,yy,z),(w*.30,d*.33,1.85))
def small(level):
    from house_small import fence,hut,hay,patch
    pigment();n=level
    if n==1:
        a,b=5.6,3.35;P=rect(a,b);yard(P,.045,'grass');fence(P,.90,gap=(0,),gate=1.1)
        natural_stream(a-.15,-1.05)
        hut(-2.0,1.38,4.85,2.4,1.55,1.42,mat='timber')
        hut(3.25,1.15,2.35,2.5,1.25,.92,PI/2,rm='thatch')
        patch(-3.0,-2.6,2.1,.9)
        return
    if n==2:
        a,b=7.5,5.55;P=rect(a,b);yard(P,.04,'grass')
        palisade(P,0,1.65,gap=(0,),gate=1.45)
        plank_channel(a-.4,-2.2,1.65)
        hut(2.45,1.8,7.0,4.1,2.45,2.45,mat='timber')
        granary(-4.8,1.2,1.15,2.8,3.4,3.7)
        for k in range(4):sack(-4.6+k*.7,-3.75,.12,.58)
        box('beam',(4.6,-4.05,.24),(2.3,1.10,.36));box('plank',(4.6,-4.05,.6),(1.95,.95,.55))
        for u in(-.7,.7):forwheel=4.6+u;ball('timber',forwheel,-4.05,.43,.36,.15,.36)
        return
    a,b=10.3,5.65;P=rect(a,b);yard(P,.05,'grass')
    ring_wall(P,0,2.7,.7,gap=(0,),gate=1.85)
    millrace(a-.45,b,-2.1,2.25)
    # A square timber keep on a stone foot, not a working mill.
    box('stone',(5.8,1.6,0),(5.0,4.7,1.45));sqtower(5.8,1.6,4.3,1.4,7.45,2.0,False,1.35,mat='timber',band='beam',win=True,head=False)
    arch(0,-b,0,1.8,2.6,1.0,3.0,3.6,glow=False)
    # Low axle plinth, hub and two spokes on the bank (nothing upright).
    box('stone',(-5.55,-.45,.05),(3.15,1.4,.85));box('beam',(-5.55,-.45,.90),(2.5,.55,.52))
    ball('iron',-5.5,-.45,1.52,.38,.38,.38,n=10)
    beam_between('beam',(-5.55,.78,.36),(-3.0,1.8,.36),.31)
    beam_between('beam',(-5.55,.78,.38),(-7.8,2.3,.38),.31)
    hut(-6.00,3.55,3.4,2.1,1.65,1.3,rm='thatch');sack(6.7,-4.3,.15,.7);sluice(a-1.1,-2.1,1.6,2.25)
def construction(n):
    from house_small import hut
    pigment();a,b=13.45,8.65;P=rect(a,b);yard(P,.04,'grass');ring_wall(P,0,3.0 if n==4 else 3.75,.88,gap=(0,1,3),gate=2.05)
    wy=-.65;w=3.7 if n==4 else 4.3;millrace(13.1,b,wy,w)
    for s in(-1,1):bridge((s*a,-w/2-.55),(s*a,w/2+.55),3.1 if n==4 else 3.7,n=1,t=.90,thick=.53,foot=lambda x,y:0,rise=1.8 if n==4 else 2.1)
    wx=-6.75;r=4.25 if n==4 else 5.75
    # Wheel rim & spokes first. The slats are absent until level 5.
    millwheel(wx,wy,r+.4,r,10 if n==4 else 12,0 if n==4 else 18)
    if n==4:
        for xx in(-11.3,-2.1):
            for yy in(-2.0,1.35):
                box('log',(xx,yy,0),(.4,.4,10.7))
                beam_between('timber',(xx,yy,1.8),(wx,yy,9.3),.20)
        for yy in(-2.0,1.35):beam_between('beam',(-11.35,yy,10.5),(-2.1,yy,10.5),.31)
        for zz in(4.1,7.4):
            for xx in(-11.3,-2.1):box('plank',(xx,-.30,zz),(1.35,4.3,.20))
        open_millhall(3.8,2.2,10.3,4.8,2.7,4.0,3.65)
        hut(7.7,5.8,3.9,2.15,2.15,1.75,rm='thatch')
        # Tall timber lifting crane above the bare wheel rim.
        box('log',(-10.7,2.8,.0),(.42,.42,16.0));beam_between('beam',(-10.7,2.8,15.7),(-4.8,2.8,15.7),.26);beam_between('beam',(-10.7,2.8,10.2),(-4.8,2.8,15.7),.19);beam_between('black',(-4.8,2.8,15.7),(-4.8,2.8,10.6),.07)
    else:
        millhall(3.25,1.85,11.0,5.9,3.5,5.65,8.55)
        # One completed mill hall, no second roof, mill tower or corner towers.
        box('stone',(-6.2,4.6,.15),(6.1,3.8,2.15))
        gable(-6.2,4.6,6.1,3.8,2.30,2.65,0,.32,mat='thatch')
        beam_between('beam',(-4.8,3.6,3.3),(-1.0,3.6,3.3),.42)
        for x in(-8.0,-5.7,-3.6):window(x,2.65,.6,.55,1.25,-PI/2)
    for s in(-1,1):box('log',(wx+s*.74,wy+1.55,.1),(.50,.50,r+.82))
    box('beam',(wx,wy+1.55,r+.3),(2.0,.70,.6))
    gatehouse(0,-7.85,0,.60 if n==4 else .72,depth=1.9)
    ramp('plank',(0,-6.45,.2),(0,-1.4,2.0 if n==4 else 2.7),2.1,.1)
    sluice(10.9,wy,2.65 if n==4 else 3.1,w)
    for i in range(3+n):sack(3.5+i*.93,-5.4,.15,.58)
    tent(-10.2,-5.4,.85,2.6)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=13.45,8.65;P=rect(a,b)
    yard(P,.04,'grass');ring_wall(P,0,lv(3.1,3.8,4.2),.90,gap=(0,1,3),gate=2.0)
    # Open millrace remains visible below the stilted hall, with a wide millwheel in front.
    wy=-.65;w=lv(3.6,4.2,4.8);millrace(13.1,b,wy,w)
    # The race runs beneath stone sluice arches built into each side wall.
    for ss in(-1,1):bridge((ss*a,-w/2-.55),(ss*a,w/2+.55),lv(3.2,3.8,4.3),n=1,t=.92,thick=.55,foot=lambda x,y:0,rise=lv(1.7,2.1,2.4))
    wx=-6.75;r=lv(4.65,5.65,6.40)
    millwheel(wx,wy,r+.4,r,lv(10,12,14),lv(15,18,20))
    millhall(3.2,1.8,lv(10.3,11.0,11.5),lv(4.9,5.6,6.5),lv(2.6,3.6,4.2),lv(4.4,6.1,8.0),lv(5.2,7.65,7.0))
    # The axle is on piers behind the wheel and joins the raised hall.
    for i in(-1,1):box('log',(wx+i*.70,wy+1.55,0),(.50,.50,r+.82))
    box('beam',(wx,wy+1.55,r+.3),(2.1,.70,.6))
    if s<3:hall(-6.9,4.5,7.0,3.55,.25,lv(3.1,4.5,6.3),lv(3.3,4.0,5.1),butt=False,ww=.42,wh=1.5)
    else:
        box('stone',(-6.9,4.5,.15),(7.0,3.55,5.1))
        for xx in(-9.2,-7.0,-4.8):window(xx,2.72,.9,.6,2.1,-PI/2)
        longhouse(-6.9,4.5,7.2,3.65,5.2,9.0,5.2,tier=True,mat='timber',horns=False,wins=4)
    # A short elevated timber walkway joins the drive housing to the main mill.
    if s>1:
        zz=lv(0,4.4,5.5);bridge((-3.6,3.8),(.0,3.0),zz,n=1,t=1.65,thick=.4,foot=lambda x,y:zz-.6,rise=1.5)
        for xx in np.linspace(-3.6,0,5):box('beam',(xx,3.25,zz+.1),(.15,.15,1.1))
    gatehouse(0,-7.8,0,lv(.61,.72,.82),depth=1.95)
    ramp('plank',(0,-6.5,.25),(0,-1.4,lv(1.8,2.7,3.6)),2.2,.1)
    sluice(10.9,wy,lv(2.6,3.1,3.8),w)
    for i in range(3+s):sack(3.5+i*1.06,-5.3,.15,.62)
    tent(-10.2,-5.4,.85,2.7);tent(9.7,-5.1,.87,2.8)
    if s>1:
        for k in(-1,1):sqtower(k*11.7,6.2,2.1,0,lv(0,6.2,8.7),lv(0,3.4,4.6),head=False,win=False,flare=.5)
        for k in(-1,1):flag(k*9.8,5.4,lv(0,10.8,14.0),1.9,1.6,.85)
    if s==3:
        # Elevated grain loft and additional millrace spill gates, not a second wheel.
        flag(-6.9,4.5,14.4,2.1,1.8,.70)
        sluice(-11.7,wy,3.2,w)
        for k in range(5):sack(-2.4+k*.80,5.8,.2,.65)

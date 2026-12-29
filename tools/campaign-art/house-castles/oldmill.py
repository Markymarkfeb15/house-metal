"""Oldmill: a timber mill-fort on stilts, spanning its water race."""
from house_kit import *
import house_kit as H
NAME='Oldmill'
GATE=(0,9.0)
GATES=((0,4.3),(0,5.7),(0,7.0))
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
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level;a,b=((5.5,4.2),(7.5,5.6),(9.6,6.9))[n-1];P=rect(a,b);yard(P,.04,'grass')
    if n==1:fence(P,1.05,gap=(0,),gate=1.15)
    else:ring_wall(P,0,1.9 if n==2 else 2.8,.75,gap=(0,),gate=1.45 if n==2 else 1.7)
    r=(1.70,2.75,3.75)[n-1];wx=(-2.65,-3.8,-4.75)[n-1];wy=-.30
    millrace(a-.35,b,wy,(1.6,2.3,2.8)[n-1])
    millwheel(wx,wy,r+.25,r,6+n*2,10+n*2)
    millhall((2.1,2.7,3.55)[n-1],1.5,(4.5,5.8,7.3)[n-1],(2.7,3.4,4.2)[n-1],(.85,1.45,2.2)[n-1],(1.65,2.45,3.4)[n-1],(2.0,2.7,3.5)[n-1])
    box('log',(wx,wy+.65,.1),(.55,.55,r+.4))
    sluice(a-1.0,wy,1.4 if n==1 else 2.25,(1.5,2.0,2.6)[n-1])
    ramp('plank',(0,-b+.5,.1),(0,-1.4,1.0 if n==1 else 1.5),1.25 if n==1 else 2.0,.05)
    hut(a-1.8,-b+1.5,2.4,1.8,1.45,1.0,rm='thatch')
    for i in range(n+1):sack(-.4+i*.60,-b+1.0,.15,.55)
    if n==3:arch(0,-b,0,1.8,2.8,1.0,3.1,4.2,glow=False)
def castle(size):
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

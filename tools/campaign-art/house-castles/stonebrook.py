"""Stonebrook — white moonstone terraces, cascading pools and ceremonial spillways."""
from house_kit import *
import house_kit as H
NAME='Stonebrook'
GATE=(0,8.8)
GATES=((0,3.75),(0,5.1),(0,6.7))

def tint():H.STYLE.update(stone=(1.38,1.34,1.25),trim=(1.16,1.12,1.05),floor=(1.25,1.24,1.16))

def stepped_basin(cx,cy,r,ry,z,n):
    # Marble retaining drum; its exposed face carries a continuous arched gallery.
    lathe('stone',cx,cy,[(r*1.23,0),(r*1.16,.24*z),(r*1.06,.60*z),(r*.98,z-.55),(r*1.03,z-.30),(r*1.05,z)],36)
    # elliptical basin proper lies on the widened circular platform.
    P=poly(32,r,ry,cx,cy);yard(P,z+.10,'moat')
    for p,q in zip(P,P[1:]+P[:1]):
        d=math.atan2(q[1]-p[1],q[0]-p[0]);c=((p[0]+q[0])/2,(p[1]+q[1])/2,z-.08)
        box('trim',c,(math.dist(p,q)*1.04,.36*r/4,.33),d)
    # Reflecting paths on the still water make the series read as distinct basins.
    for k in range(3):
        box('ice',(cx+(.12*k-.15)*r,cy-.2*ry+k*.10*ry,z+.105),(.42*r,.055*r,.022))
    for a in np.linspace(-PI*.92,-PI*.08,max(3,n)):
        if z>.8:window(cx+r*math.cos(a),cy+r*math.sin(a),max(.14,z*.34),.30*r/2,max(.35,z*.42),a,'hearth')
        if n>5:
            p=(cx+r*math.cos(a),cy+r*math.sin(a),z-.4)
            box('trim',p,(.48,.48,.38),a)

def cascade(x,y0,z0,y1,z1,w,sc):
    # Stone channel, pale blue sheet and individual foam fingers at the lower pool.
    # Four broad steps visually connect the higher and lower bodies of water.
    p=np.array((x,y0,z0));q=np.array((x,y1,z1))
    for k in range(4):
        a=p+(q-p)*k/4;b=p+(q-p)*(k+1)/4
        a[2]+=.13*sc;b[2]+=.13*sc
        ramp('stone',tuple(a-np.array((0,0,.38*sc))),tuple(b-np.array((0,0,.38*sc))),w+.55*sc,0)
        # actual waterfall plane is not a solid ice block.
        for j in range(5):
            u=(j-2)*w/5
            add('ice',[(x+u-w*.095,a[1],a[2]),(x+u+w*.095,a[1],a[2]),(x+u+w*.095,b[1],b[2]),(x+u-w*.095,b[1],b[2])],[(0,1,2,3)])
        for s in(-1,1):
            box('trim',(x+s*(w/2+.20*sc),a[1],min(a[2],b[2])-.21*sc),(.23*sc,abs(b[1]-a[1])+.26*sc,abs(b[2]-a[2])+.48*sc))
    for j in range(3):
        box('ice',(x+(j-1)*w*.21,y1-.22*sc,z1+.16*sc),(w*.18,.24*sc,.06*sc))

def pavilion(x,y,z,r,h,sc):
    # White column lantern pavilion, aqua pool above it, crescent-shaped water spout.
    drum(x,y,r,z,z+h*.70,head=None,rows=1,batter=.06)
    for a in np.linspace(-PI,PI,8,endpoint=False):window(x+r*math.cos(a),y+r*math.sin(a),z+h*.28,.50*sc,h*.45,a,'hearth')
    dome(x,y,r*1.06,z+h*.70,h*.30,ribs=8,mat='roof',fin='silver')
    crescent(x,y-r*.40,z+h+1.15*sc,.65*sc,'silver',.18*sc)


def bare_pool(cx,cy,r,ry,z,wet=False):
    lathe('stone',cx,cy,[(r*1.18,0),(r*1.08,z*.44),(r*.99,max(.18,z-.42)),(r*1.04,z)],30)
    P=poly(30,r,ry,cx,cy);yard(P,z+.06,'moat' if wet else 'sand')
    # No decorated gallery, silver rail or pavilion: only plain working terrace.
    for p,q in zip(P,P[1:]+P[:1]):
        box('trim',((p[0]+q[0])/2,(p[1]+q[1])/2,z-.05),(math.dist(p,q)*1.04,.28,.21),math.atan2(q[1]-p[1],q[0]-p[0]))
def phases(n):
    from house_small import fence,hut,patch,hay,logs
    tint();a,b=((5.35,3.75),(7.6,5.1),(9.55,6.7),(13.25,8.6),(13.5,8.6))[n-1]
    P=rect(a,b)
    if n>=5:yard(P,.06,'grass')
    else:
        # An irregular lived-in yard only beneath the buildings, not a solid slab.
        # Different footprints allow the new building plans to be legible in silhouette.
        yard(rect(a*.42,b*.40,-a*.27,b*.14),.05,'grass')
        if n>=3:yard(rect(a*.23,b*.22,a*.45,-b*.2),.055,'grass')
    if n==1:
        fence(P,1.0,gap=(0,),gate=1.05)
        hall(-1.65,1.2,5.4,3.65,.1,2.1,1.45,ww=.43,wh=1.25,butt=False)
        hut(3.58,1.2,2.3,2.2,1.5,.87,rm='thatch')
        patch(2.25,-1.65,3.2,1.8);hay(-3.1,-1.5,.54);return
    if n==2:
        ring_wall(P,0,1.30,.56,gap=(0,),gate=1.4)
        hall(-3.3,2.65,6.0,4.3,.12,3.4,2.8,ww=.46,wh=1.4,butt=False)
        hall(4.0,1.8,5.8,3.45,.1,2.65,1.4,rot=PI/2,ww=.42,wh=1.25,butt=False)
        hut(-4.5,-2.4,2.8,2.5,1.7,1.2,rm='thatch')
        lathe('stone',2,-2.7,[(.95,0),(.95,.8),(.67,.8),(.67,.15)],16,False);yard(poly(16,.65,.65,2,-2.7),.18,'moat')
        return
    ring_wall(P,0,(2.7,3.4,4.15)[n-3],.76,gap=(0,),gate=1.8 if n==3 else 2.)
    if n==3:
        sqtower(-6.0,2.65,4.6,0,7.3,2.8,ban=1.9,fl=False)
        bare_pool(3.5,-1.7,3.45,2.65,1.35)
        hut(5.7,3.6,3.6,2.7,2.1,1.4,rm='thatch')
        logs(1,-3.7,.42)
    elif n==4:
        # First pair of stone retaining drums, dry opened basins, one rough spill stair.
        bare_pool(0,-2.6,4.0,3.4,3.7,True);bare_pool(-3.8,.65,3.85,3.25,7.1,False)
        cascade(-3.8,-2.75,7.0,-3.9,3.7,2.3,.9)
        sqtower(-8.5,3.0,4.4,0,12.25,3.7,ban=2.0,fl=False)
        arcade((-10.5,5.0),(-4.9,5.0),0,3.55,3,.95,lit=False)
        for q in (-1,1):box('beam',(-3.8+q*3.55,.65,7.1),(.25,.25,2.1))
    else:
        # Four cascading basins are now in use; plain retaining stone, no pavilion or gilded crest.
        specs=[(0,-2.75,3.65,4.15),(-3.8,-.8,6.9,3.9),(-.9,2.5,15.2,3.75)]
        bare_pool(4.4,4.0,3.0,2.58,6.1,False)
        for x,y,z,r in specs:bare_pool(x,y,r,r*.86,z,True)
        for k in range(1,len(specs)):
            x,y,z,r=specs[k];lz=specs[k-1][2];cascade(x-.18*r,y-r-.13,z+.05,y-r-.9,lz+.15,r*.7,1.0)
        arcade((-10.9,4.9),(-4.6,4.9),0,5.1,3,1.1,lit=False)
        hall(8.7,2.8,4.7,4.3,.1,9.2,3.2,ww=.45,wh=1.4,butt=False)
    arch(0,-b+.13,0,2.4 if n==3 else 3.,3.35,1.2,4.4,4.5,ring='trim',glow=False)


def layout(n):
    if n<6:return phases(n)
    from house_small import fence,hut
    tint()
    a,b,sc=((5.45,3.55,.40),(7.8,5.0,.56),(9.65,6.7,.72),(13.25,8.6,.93),(13.5,8.6,1.0),(13.55,8.6,1.0))[n-1]
    P=rect(a,b);yard(P,.04,'grass' if n==1 else 'floor')
    if n==1:fence(P,1.05,gap=(0,),gate=1.05)
    else:ring_wall(P,0,(1.70,2.55,3.3,4.0,4.6)[n-2],.65 if n<4 else 1.0,gap=(0,),gate=1.4 if n<4 else 2.0)
    # Basins climb diagonally and do not form a single symmetric ziggurat.
    # Offsetting each terrace allows every blue sheet to be seen from the game camera.
    specs=[
      ((0,-1.9,1.0,2.25),(-.7,2.0,3.2,2.55)),
      ((0,-3.0,1.7,2.8),(-1.3,1.0,4.8,3.0),(.5,4.1,7.6,2.25)),
      ((0,-3.7,2.5,3.25),(-1.7,.1,6.1,3.2),(.9,3.8,10.6,2.5)),
      ((0,-4.0,3.3,3.55),(-2.8,-.1,7.1,3.2),(-.1,3.7,11.6,3.15),(4.4,4.5,15.5,2.30)),
      ((0,-3.2,3.5,3.85),(-3.5,-.5,7.8,3.7),(-.6,3.1,12.1,3.45),(4.3,4.1,16.8,2.65)),
      ((0,-2.8,3.7,4.15),(-3.8,-.8,7.1,4.0),(-.9,2.7,11.2,3.9),(4.6,4.4,15.7,3.25),(7.0,4.9,20.4,2.10))
    ][n-1]
    rr=[]
    for i,(xx,yy,z,r) in enumerate(specs):
        # positions and radii shrink on very early levels, heights are authored.
        f=.62 if n==1 else .78 if n==2 else .89 if n==3 else 1.0
        x,y=xx*f,yy*f;R=r*f;ry=R*.86
        stepped_basin(x,y,R,ry,z,3+n);rr.append((x,y,z,R,ry))
    # Each basin spills from a wide, highly visible front face. The sheet hugs
    # the outer marble profile rather than disappearing inside the stone drum.
    for i in range(1,len(rr)):
        lx,ly,lz,lr,lry=rr[i-1];hx,hy,hz,hr,hry=rr[i]
        W=max(.63,hr*.66);X=hx-.18*hr
        # Water exits the front rim, flows down the face, then spreads into the
        # lower pool. Rich blue centre and pale foam strips read at map scale.
        yFront=hy-hr-.13*sc;zTop=hz+.20;zBottom=lz+.24
        for j in range(7):
            u=(j-3)*W/7;ww=W*.49/7;mat='crystal' if j%3!=0 else 'ice'
            add(mat,[(X+u-ww,yFront,zTop),(X+u+ww,yFront,zTop),(X+u+ww,yFront-.19*hr,zBottom),(X+u-ww,yFront-.19*hr,zBottom)],[(0,1,2,3)])
        for side in(-1,1):
            box('trim',(X+side*(W/2+.16),yFront+.03,zTop-.55*sc),(.26*sc,.67*sc,.75*sc))
        box('ice',(X,yFront-.19*hr,zBottom-.04),(W*.85,.42*sc,.08*sc))
    # A single roofed shrine marks the summit. At L1 it is simply a white hut.
    X,Y,Z,R,_=rr[-1]
    if n==1:
        hut(a-1.35,-b+1.35,2.1,1.6,1.25,1.0,rm='thatch')
        longhouse(-a+1.25,b-1.05,2.1,1.55,.1,1.25,1.0,mat='stone',horns=False)
    else:
        pavilion(X,Y,Z+.2,max(.65,R*.39),(1.4,2.15,2.7,3.3,5.1)[n-2],sc)
        if n==2:hut(a-1.45,-b+1.3,2.0,1.6,1.2,1.0,rm='thatch')
    arch(0,-b+.1,0,(1.40+1.0*sc),(1.35+2.3*sc),1.1*sc,3.5*sc+.6,3.3*sc+.8,glow=False)
    if n>2:
        for s in(-1,1):
            x=s*a*.74;y=-b*.75
            box('stone',(x,y,.05),(1.4*sc,1.5*sc,2.0*sc));dome(x,y,.90*sc,2.05*sc,1.25*sc,6,fin='silver')
            banner(x,y-.6*sc,2.0*sc,.7*sc,1.4*sc)
    if n>=5:
        # The stone galleries support the open terraces rather than hiding the pools.
        arcade((-a*.75,b*.60),(a*.20,b*.60),0,3.6 if n==5 else 5.2,4,1.0)
        for k in range(4):box('silver',(-a*.71+k*.9,-b*.40,.15),(.33,.33,.50))
    if n==6:flag(X,Y,Z+5.7,2.,1.8,1.0)

def small(level):layout(level)
def castle(size):layout(size+3)

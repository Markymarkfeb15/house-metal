"""Thistledown: upside-down clinker longship roofing a Wolf marsh hall."""
from house_kit import *
import house_kit as H
NAME='Thistledown'
GATE=(0,8.75)
GATES=((0,3.6),(0,5.1),(0,6.65))
def pig():H.STYLE.update(stone=(.84,.82,.70),trim=(.70,.67,.55),floor=(.74,.72,.58))
def beam(mat,p,q,r):
    a=np.array(p,float);b=np.array(q,float);d=b-a;d/=np.linalg.norm(d);u=np.cross(d,(0,1,0))
    if np.linalg.norm(u)<.01:u=np.cross(d,(0,0,1))
    u/=np.linalg.norm(u);v=np.cross(d,u);V=[tuple(P+r*(u*math.cos(t)+v*math.sin(t))) for P in (a,b) for t in np.linspace(0,2*PI,8,endpoint=False)]
    add(mat,V,[(k,(k+1)%8,(k+1)%8+8,k+8) for k in range(8)])
def ship(x,y,L,B,z,Hh):
    # Closed upturned hull: 12 clinker strakes per side; narrow raised keel; bow and stern turn up.
    # Same boat-shaped signature at every level, with separate dark ribs across broad roof boards.
    xs=np.linspace(-1,1,30);N=len(xs);angles=np.linspace(0,PI,17);V=[]
    for u in xs:
        w=B*(.12+.88*math.cos(u*PI/2)**.53)
        sweep=z+Hh*(.07+abs(u)**5*.50)
        for t in angles:V.append((x+u*L,y+w*math.cos(t),sweep+Hh*(math.sin(t)**.9)*(.86-.43*abs(u)**3)))
    for k in range(16):
        sweepfaces=[(j*17+k,(j+1)*17+k,(j+1)*17+k+1,j*17+k+1) for j in range(N-1)]
        add('roof',V,sweepfaces)
        if k%2==0:
            for j in range(N-1):beam('beam',V[j*17+k],V[(j+1)*17+k],max(.045,B*.018))
    # timber end closure and outward carved keel edge.
    for j in (0,N-1):add('timber',[V[j*17+k] for k in range(17)],[tuple(range(17))])
    for k in range(0,N,4):
        for j in range(16):beam('timber',V[k*17+j],V[k*17+j+1],max(.05,B*.022))
    for j in range(N-1):beam('beam',V[j*17+8],V[(j+1)*17+8],max(.09,B*.035))
    # Tall carved curling prow and stern: timber figureheads shaped like animal necks, gold eyes.
    for side in(-1,1):
        tip=np.array([x+side*L,y,z+Hh*.78]);P=[tuple(tip+np.array([side*L*.07*math.sin(t*PI),0,Hh*(.67*t)])) for t in np.linspace(0,1,11)]
        for k in range(10):beam('timber',P[k],P[k+1],B*(.14-.008*k))
        ex,ey,ez=P[-1]
        ball('timber',ex-side*.12*B,ey,ez,B*.23,B*.19,B*.23)
        ball('gold',ex-side*B*.16,ey-B*.16,ez+B*.05,B*.048)
        ball('gold',ex-side*B*.16,ey+B*.16,ez+B*.05,B*.048)
        ball('timber',ex-side*B*.31,ey,ez-B*.05,B*.19,B*.12,B*.12)
def marsh(x,y,a,b):
    yard(poly(32,a,b,x,y),-.05,'moat')
    for k in range(9):
        ux=x+(k%4-1.5)*a*.50;uy=y+(k//4-.8)*b*.82
        box('ice',(ux,uy,.04),(a*.10,.06,.03))
def boat_hall(x,y,L,B,z,h,rh):
    for u in np.linspace(-.78,.78,5):
        for side in(-1,1):
            xx=x+u*L;yy=y+side*B*.65
            box('stone',(xx,yy,-.20),(.66,.66,.52))
            box('log',(xx,yy,.3),(.48,.48,z-.12))
            beam('beam',(xx,yy,.35),(xx+L*.12,yy,z),.13)
    box('plank',(x,y,z),(L*1.7,B*1.7,.28))
    box('timber',(x,y,z+.28),(L*1.62,B*1.60,h))
    for u in np.linspace(-.72,.72,6):
        for side in(-1,1):
            xx=x+u*L;yy=y+side*B*.80
            window(xx,yy,z+h*.32,max(.30,B*.18),h*.45,side*PI/2)
            box('beam',(xx-.38,yy,z+.3),(.18,.22,h))
    ship(x,y,L,B,z+h+.35,rh)
def small_original(level):
    from house_small import hut,fence,logs
    pig();n=level;a,b=((5.2,3.5),(7.4,5.0),(9.4,6.45))[n-1];P=rect(a,b)
    marsh(0,.3,a,b)
    if n==1:fence(P,1.1,gap=(0,),gate=1.4)
    else:palisade(P,0,1.7 if n==2 else 2.3,gap=(0,),gate=1.7)
    L,B,z,h,rh=((3.4,1.75,.85,1.45,1.5),(5.25,2.0,1.25,2.1,2.6),(6.8,2.75,1.75,3.2,3.3))[n-1]
    boat_hall(0,.95,L,B,z,h,rh)
    ramp('plank',(0,-b,.10),(0,.95-B*.82,z+.3),1.4+n*.24,0)
    hut(a-1.5,-b+.9,2.2,1.65,1.5,1.1,rm='thatch',z=.12)
    logs(-a+1.1,-b+.7)
    if n==3:arch(0,-b,0,2.0,2.8,.8,3.3,3.9,mat='timber',ring='iron',glow=False)
def castle_original(size):
    pig();s=size;v=lambda *a:a[s-1];a,b=14,8.35;P=rect(a,b);marsh(0,0,a,b)
    palisade(P,0,v(2.6,3.2,4),gap=(0,),gate=2.0)
    L,B,z,h,rh=v(9.4,11.0,12.35),v(4.0,4.6,5.0),v(2.7,3.8,5.0),v(4.1,5.7,7.4),v(5.1,6.7,8.2)
    boat_hall(0,1.5,L,B,z,h,rh)
    ramp('plank',(0,-b+.15,.12),(0,1.5-B*.81,z+.3),2.5,0)
    arch(0,-b,0,2.6,3.5,1.0,5.0,v(4.5,5.0,5.7),mat='timber',ring='iron',glow=False)
    for side in(-1,1):
        # Boardwalks and mooring posts flank the gate.
        box('plank',(side*5.0,-5.3,.3),(6.4,1.6,.35))
        for j in range(5):box('beam',(side*(2.4+j*1.22),-6.05,0),(.24,.24,1.65))
        brazier(side*3.4,-7.25,.16,.65)
        if s>1:longhouse(side*10.4,-5.5,4.0,2.4,.4,v(0,3.0,4.0),v(0,2.5,3.2),rot=PI/2,horns=False,rm='thatch')
    if s==3:
        flag(-9.2,1.5,z+h+rh*.80,2.5,2.0,1.1)
        flag(9.2,1.5,z+h+rh*.80,2.5,2.0,1.1)

def boat_rack(x,y,L,B,z,rh):
    # A small upturned vessel on two timber racks, separate from the main house.
    for u in(-.55,.55):
        for side in(-1,1):box('log',(x+u*L,y+side*B*.6,0),(.2,.2,z))
        box('beam',(x+u*L,y,z-.20),(.26,B*1.42,.22))
    ship(x,y,L,B,z,rh)
def phase_ship(x,y,L,B,z,Hh,finish):
    # A broad upturned timber hull under construction: curved clinker shell
    # already recognisable, but its forward prow and outer panels remain open.
    xs=np.linspace(-1,1,30);N=len(xs);angles=np.linspace(0,PI,17);V=[]
    for u in xs:
        w=B*(.12+.88*math.cos(u*PI/2)**.53);sweep=z+Hh*(.07+abs(u)**5*.50)
        for t in angles:V.append((x+u*L,y+w*math.cos(t),sweep+Hh*(math.sin(t)**.9)*(.86-.43*abs(u)**3)))
    for k in range(16):
        faces=[(j*17+k,(j+1)*17+k,(j+1)*17+k+1,j*17+k+1) for j in range(N-1) if finish and (j<finish or k<8)]
        add('roof',V,faces)
        if k%2==0:
            for j in range(N-1):beam('beam',V[j*17+k],V[(j+1)*17+k],max(.05,B*.018))
    for k in range(0,N,4):
        for j in range(16):beam('timber',V[k*17+j],V[k*17+j+1],max(.05,B*.023))
    for j in range(N-1):beam('beam',V[j*17+8],V[(j+1)*17+8],max(.09,B*.035))
    # A plain curved endpost is not carved or gilded until the finished L6.
    if not finish:return
    tip=np.array([x-L,y,z+Hh*.64])
    P=[tuple(tip+np.array([-L*.04*math.sin(t*PI),0,Hh*.36*t])) for t in np.linspace(0,1,11)]
    for k in range(10):beam('timber',P[k],P[k+1],B*(.14-.008*k))

def small(level):
    from house_small import hut,fence,logs
    pig();n=level;a,b=((5.2,3.5),(8.3,5.0),(9.4,6.45))[n-1];P=rect(a,b);yard(P,.03,'grass')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.25)
        marsh(-1.2,.95,3.5,2.35)
        for x in(-3.1,-.2):
            for y in(-.65,2.35):box('log',(x,y,-.1),(.42,.42,1.1))
        hut(-1.7,.85,4.3,3.45,2.25,2.15,rm='roof',z=.9)
        box('plank',(-1.7,-1.6,.8),(2.35,2.0,.2));ramp('plank',(-1.7,-3.0,.1),(-1.7,-1.6,.9),1.25,0)
        hut(3.65,1.55,2.1,2.7,1.45,1.05,PI/2,rm='thatch');logs(3.0,-2.0);return
    if n==2:
        palisade(P,0,1.8,gap=(0,),gate=1.65)
        marsh(2.65,-.8,4.2,3.15)
        longhouse(-3.05,1.75,8.2,4.6,.1,3.15,2.6,rot=PI/2,mat='timber',horns=False)
        hut(3.35,2.9,5.5,2.75,2.2,1.35,rm='roof')
        for j in range(4):box('log',(2.3+j*.86,-2.55,.02),(.28,.28,1.55))
        box('plank',(3.15,-.5,.42),(1.65,4.7,.25));return
    ring_wall(P,0,2.65,.72,gap=(0,),gate=1.8)
    sqtower(-6.1,2.1,4.8,0,9.0,4.5,head=False,win=True,mat='stone',b=5.3)
    marsh(3.35,-.65,4.85,3.85)
    # A keel and rib sockets are laid on the low timber slipway before a hull exists.
    for xx in(-.6,1.0,2.6,4.2,5.8,7.4):
        for yy in(-2.25,.95):box('log',(xx,yy,-.06),(.36,.36,1.05))
        box('beam',(xx,-.65,.85),(.38,3.6,.25))
    box('beam',(3.45,-.65,1.12),(9.4,.36,.42))
    ramp('plank',(0,-b,.05),(2.2,-2.25,1.0),1.4,0)
    arch(0,-b,0,2.05,2.8,.8,3.4,3.8,mat='timber',ring='iron',glow=False)
def castle(size):
    if size==3:return castle_original(size)
    pig();s=size;a,b=13.9,8.4;P=rect(a,b);yard(P,.03,'grass')
    palisade(P,0,2.7 if s==1 else 3.35,gap=(0,),gate=2.15)
    # L4 establishes a broad half-covered vessel hall over a narrow waterway;
    # a conventional annex still completes the compound. L5 covers the whole
    # stilt hall but leaves half the carved prow and its clinker boards exposed.
    L,B,z,h,rh=(8.1,3.4,2.5,5.0,6.1) if s==1 else (10.55,4.55,3.9,6.1,6.8)
    yy=1.75;marsh(0,yy,a*.94,4.0 if s==1 else 6.2)
    for u in np.linspace(-.78,.78,5):
        for side in(-1,1):
            xx=u*L; y=yy+side*B*.65;box('stone',(xx,y,-.1),(.6,.6,.55));box('log',(xx,y,.4),(.46,.46,z-.25));beam('beam',(xx,y,.45),(xx+L*.10,y,z),.14)
    box('plank',(0,yy,z),(L*1.70,B*1.72,.28));box('timber',(0,yy,z+.28),(L*1.62,B*1.60,h))
    for u in np.linspace(-.75,.75,6):
        for side in(-1,1):window(u*L,yy+side*B*.8,z+h*.31,.58,h*.45,side*PI/2)
    phase_ship(0,yy,L,B,z+h+.35,rh,0 if s==1 else 24)
    ramp('plank',(0,-8.1,.1),(0,yy-B*.81,z+.3),2.45,0)
    arch(0,-8.35,0,2.7,3.6,1.0,4.9,4.5 if s==1 else 5.1,mat='timber',ring='iron',glow=False)
    longhouse(-8.4,-4.4,6.05,3.5,.1,3.0 if s==1 else 4.0,2.6 if s==1 else 3.2,rot=PI/2,horns=False,rm='thatch')
    for k in range(6):box('beam',(5.0+k*.88,-5.9,0),(.22,.22,2.0))
    box('plank',(7.3,-5.2,.4),(6.5,1.7,.35));brazier(4.0,-7.0,.15,.65)

"""Westmere - the great upright rolling stone gate at a continuous drum-tower ring."""
from house_kit import *
import house_kit as H
NAME='Westmere'
GATE=(0,8.7)
GATES=((0,3.86),(0,5.65),(0,5.55))

def pigment():H.STYLE.update(stone=(1.34,1.30,1.24),trim=(1.18,1.14,1.05),floor=(1.15,1.1,1.0))

def wheel(x,y,r,zbase,thick,stage):
    # A carved granite door, on edge in a horizontal trench: neither shield nor water wheel.
    z=zbase+r;N=48
    prof=[(r*.0,-thick*.49),(r*.26,-thick*.49),(r*.80,-thick*.49),(r*.92,-thick*.47),(r,-thick*.22),(r,thick*.23),(r*.92,thick*.47),(r*.80,thick*.49),(r*.0,thick*.49)]
    V=[(x+u*math.cos(2*PI*k/N),y+v,z+u*math.sin(2*PI*k/N)) for u,v in prof for k in range(N)]
    for j in range(len(prof)-1):add('stone' if j not in(3,5) else 'trim',V,[(j*N+k,j*N+(k+1)%N,(j+1)*N+(k+1)%N,(j+1)*N+k) for k in range(N)])
    def face(r0,r1,mat,off):
        A=[(x+rr*math.cos(a),y-thick*.5-off,z+rr*math.sin(a)) for rr in (r0,r1) for a in np.linspace(0,2*PI,N,endpoint=False)];add(mat,A,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)])
    face(r*.87,r*.92,'bronze',.045);face(r*.60,r*.63,'trim',.07);face(r*.23,r*.29,'iron',.10)
    # radial wedge joints in a single solid stone door, banded by bronze pins
    for a in np.linspace(0,2*PI,12,endpoint=False):
        A=[(x+q*math.cos(a+b),y-thick*.5-.04,z+q*math.sin(a+b)) for q,b in((r*.33,-.018),(r*.85,-.007),(r*.85,.007),(r*.33,.018))];add('dark',A,[(0,1,2,3)])
        ball('bronze',x+.79*r*math.cos(a),y-thick*.5-.07,z+.79*r*math.sin(a),r*.052,.16,r*.052,12)
    # recognizable carved concentric boss, and heavy floor groove/paired iron track.
    ball('trim',x,y-thick*.5-.1,z,.24*r,.18*r,.24*r,n=24)
    ball('bronze',x,y-thick*.5-.24*r,z,.11*r,.11*r,.11*r,n=16)
    length=r*2.65;cx=x+r*.32 if x<0 else x-r*.32
    for yy in(y-thick*.72,y+thick*.72):
        box('trim',(cx,yy,zbase-.30),(length,.45,.34));box('iron',(cx,yy,zbase+.04),(length,.11,.11))
        for u in np.linspace(-length*.45,length*.45,6+stage):box('iron',(cx+u,yy,zbase+.14),(.12,.50,.1))
    # block-and-chain stops on the stone run, never detached from the base
    for u in(-r*.72,r*.65):box('stone',(x+u,y+thick*.8,zbase),(.85,1.0,.5+stage*.14))

def ward(a,b,h,r,stage):
    P=poly(12,a,b,0,.3);yard(P,.05,'grass')
    # A lower foreground curtain wall shows the enclosed green from the map camera.
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        hh=h*(.63 if p[1]+q[1]<0 else 1);p=np.array(p);q=np.array(q)
        if i==0:
            m=(p+q)*.5;d=(q-p)/np.linalg.norm(q-p);gap=2.45;wall(p,m-d*gap,0,hh,.9);wall(m+d*gap,q,0,hh,.9)
        else:wall(p,q,0,hh,.9)
    for i,(x,y) in enumerate(P):
        if i in (0,1):continue
        if stage<4 and i%2:continue
        zz=h+(1.0 if stage<3 else (-.65 if y<0 else 2.9+stage*.7))
        drum(x,y,r*(.8 if y<0 else 1),0,zz,rows=2 if zz>=7.4 else 1 if zz>=3.5 else 0,batter=.12,ban=2 if y<-2 and stage>3 else 0)
        if y>2 and i%2==0 and stage>=3:dome(x,y,r*.89,zz+.15,r*.75,8,fin='bronze')
    y=P[0][1];return y

def castle(size):
    if size<3:return phase(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=11.7,7.9;y=ward(a,b,lv(4.1,5.2,6.0),lv(1.2,1.55,1.85),s+3)
    # Facing camera, the mobile door is a dominant circle beside an empty gate, not a tower.
    wheel(-5.6,-6.40,lv(5.7,6.9,8.2),.22,lv(1.2,1.45,1.72),s+3)
    arch(0,y-.25,.05,2.75,lv(3.9,4.4,5.0),1.5,4.7,lv(5.25,6.0,6.7),glow=False)
    # Wide green garrison court remains empty, paths and original house pavilions run around its margins.
    box('floor',(-2.5,-3.6,.11),(1.4,8.0,.08));box('floor',(-4.4,2.2,.11),(7.4,1.3,.08));pool(-4.2,1.0,1.9,1.1,.12,water='moat')
    for x,y0 in((-8.1,1.3),(-3.9,5.4),(6.5,4.8))[:s+1]:
        z=lv(4.4,5.6,7.0);drum(x,y0,1.9,0,z,rows=1,batter=.1);dome(x,y0,1.8,z+.03,lv(1.9,2.6,3.1),10,fin='bronze')
    lion(-2.8,y-1,.15,.70+s*.08);lion(2.8,y-1,.15,.70+s*.08)
    if s>=2:
        # a taller rear rampart joins the heavy drums; no huge central core blocking the green yard
        xx,yy=1.6,5.2;drum(xx,yy,lv(0,2.65,3.15),.05,lv(0,12.6,15.8),rows=2,batter=.12,ban=3.1);dome(xx,yy,lv(0,2.3,2.8),lv(0,12.6,15.8),lv(0,2.6,3.2),12,fin='bronze');flag(xx,yy,lv(0,16.3,20.3),2.1,1.8,.9)

def rough_door(x,y,r,z,half=False):
    # Unfinished radial stonework. L4 still has its top half open and rough scaffolding;
    # L5 is a plain, low stone disc, without the carved boss, rivets or gold.
    count=24 if half else 48
    angles=np.linspace(PI,2*PI,count+1) if half else np.linspace(0,2*PI,count+1)
    pts=[(x+r*math.cos(t),z+r+r*math.sin(t)) for t in angles]
    for j in range(count):
        p,q=pts[j],pts[j+1]
        for yy in (y-.52,y+.52):add('stone',[(x,yy,z+r),(p[0],yy,p[1]),(q[0],yy,q[1])],[(0,1,2)])
        add('trim',[(p[0],y-.52,p[1]),(q[0],y-.52,q[1]),(q[0],y+.52,q[1]),(p[0],y+.52,p[1])],[(0,1,2,3)])
    # Two tracks embedded in the stone foundation (no decorative iron pins yet).
    for yy in (y-.9,y+.9):box('trim',(x,yy,z-.22),(r*2.05,.56,.28));box('iron',(x,yy,z+.06),(r*2.05,.13,.10))
    if half:
        for xx in (x-r*.9,x+r*.9):
            box('timber',(xx,y,z),(.31,.34,r*2.87));box('timber',(xx,y-1,z),(.26,.30,r*2.87));box('beam',(xx,y-.5,z+r*1.15),(.38,1.35,.24))
        box('beam',(x,y,z+r*2.84),(r*1.98,.4,.34));box('beam',(x,y-1,z+r*2.84),(r*1.98,.4,.34))
        for xx in (x-r*.48,x+r*.48):box('beam',(xx,y+.5,z),(.22,.25,r*.85))
def phase(n):
    from house_small import fence,hut,hay,logs,patch
    pigment()
    if n==1:
        P=poly(10,6.05,3.7,0,-.16);yard(P,.03,'grass');fence(P,1.0,gap=(0,),gate=1.3)
        # A simple round farmhouse; ordinary owner-colour roof and thatch barn.
        lathe('stone',1.15,.6,[(2.12,0),(2.04,.22),(2.0,1.85)],24,False)
        lathe('roof',1.15,.6,[(2.28,1.80),(2.13,1.99),(1.05,2.95),(.02,3.55)],24,False)
        window(1.15,-1.41,.13,.75,1.22,-PI/2,'ember')
        hut(-3.05,2.2,2.05,1.75,1.35,.9,rm='thatch');patch(-2.8,-1.1,1.8,1.65);hay(2.75,-1.7,.52)
        return
    if n==2:
        P=rect(4.6,5.6,0,-.05);yard(P,.035,'grass');fence(P,1.65,gap=(0,),gate=1.5)
        hall(1.1,3.3,5.2,3.95,0,8.8,3.2,ww=.62,wh=1.6)
        hut(-2.5,.0,3.0,4.5,2.5,1.6,rot=PI/2,mat='stone');hut(-2.5,-3.7,2.2,1.65,1.5,1.05,rm='thatch')
        patch(2.3,-2.9,2.4,1.7);return
    if n==3:
        P=rect(6.9,5.55);yard(P,.055,'grass');ring_wall(P,0,3.0,.92,gap=(0,),gate=1.85)
        sqtower(-4.65,2.38,4.6,0,7.4,2.6,band='bronze',ban=1.3)
        hut(3.65,2.15,4.15,2.7,2.35,1.5,mat='stone');arch(0,-5.55,.05,2.2,3.5,1.3,3.6,4.7,glow=False)
        # Track bed and flat cut stone blocks, still no upright wheel silhouette.
        for yy in(-4.15,-2.75):box('trim',(-4.1,yy,.06),(5.0,.54,.40));box('iron',(-4.1,yy,.46),(5.0,.10,.08))
        for xx in(-5.75,-4.3,-2.8):box('stone',(xx,-3.45,.10),(1.2,.94,.48))
        return
    a,b=11.7,7.9;P=poly(12,a,b,0,.30);yard(P,.055,'grass')
    h=4.0 if n==4 else 5.1
    ring_wall(P,0,h,.94,gap=(0,),gate=2.4)
    inds=(3,6,9) if n==4 else (2,3,4,6,8,9,10)
    for i in inds:
        x,y=P[i];z=h+(.5 if y<0 else (3.7 if n==4 else 5.4))
        drum(x,y,1.25 if n==4 else 1.5,0,z,rows=1,batter=.10)
        if n==5 and y>1 and i%2==0:dome(x,y,1.38,z+.09,1.66,8,fin='bronze')
    if n==4:
        hall(2.75,3.2,7,3.5,0,10.0,2.7,ww=.55,wh=1.6)
        hut(-5.3,3.1,3.8,2.6,2.2,1.5,mat='stone')
        # Separate lifting gantry on the rear yard gives the masons room to hoist unset blocks.
        for x,y in((-7.8,4.0),(-5.5,4.0),(-7.8,5.7),(-5.5,5.7)):box('timber',(x,y,0),(.34,.34,16.8))
        box('beam',(-6.65,4.85,16.5),(3.25,.42,.4));box('beam',(-6.65,4.85,13.1),(3.0,.35,.35));box('beam',(-6.65,4.85,8.7),(3.0,.35,.35));rough_door(-4.6,-5.45,5.3,.18,True)
    else:
        drum(2.1,4.85,2.2,0,13.0,rows=2,batter=.12);dome(2.1,4.85,2.05,13.1,1.82,8,fin='bronze')
        hall(-5.9,3.35,5.2,3.6,0,6.3,2.55,ww=.55,wh=1.6)
        rough_door(-5.0,-5.65,6.7,.17,False)
    arch(0,P[0][1]-.14,.06,2.6,3.8 if n==4 else 4.4,1.35,4.4,5.55 if n==4 else 6.2,glow=False)
def small(level):phase(level)

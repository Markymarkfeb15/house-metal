"""Amber Downs — an ascending ring hall whose ridged roof winds like a coiled dragon."""
from house_kit import *
import house_kit as H
NAME='Amber Downs'
GATE=(0,8.8)
GATES=((0,3.7),(0,5.1),(0,6.7))

def tint():H.STYLE.update(stone=(1.22,.67,.49),trim=(.76,.48,.28),floor=(.94,.68,.47))

def segment(mat,p,q,r0,r1,n=10):
    p,q=np.array(p,float),np.array(q,float);d=q-p;d/=np.linalg.norm(d);u=np.cross(d,(0,0,1))
    if np.linalg.norm(u)<.01:u=np.cross(d,(1,0,0))
    u/=np.linalg.norm(u);v=np.cross(d,u);V=[tuple(c+r*(u*math.cos(a)+v*math.sin(a))) for c,r in ((p,r0),(q,r1)) for a in np.linspace(0,2*PI,n,endpoint=False)];add(mat,V,[tuple(range(n)),tuple(range(n,2*n))]+[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)])

def dragon_head(x,y,z,sc):
    # A crenellated masonry beast head projects over the fire. Unlike a sculpted
    # animal, its hollow snout is an open architectural fire chamber.
    box('stone',(x,y,z),(3.1*sc,3.0*sc,1.6*sc))
    # Angular projecting snout, eyebrow, side eyes and snub nostrils.
    V=[(x+a*sc,y+b*sc,z+c*sc) for a,b,c in ((-1.48,-.7,.45),(1.48,-.7,.45),(1.10,-3.0,.65),(-1.10,-3.0,.65),(-1.35,-.7,1.55),(1.35,-.7,1.55),(.92,-3.0,1.30),(-.92,-3.0,1.30))]
    add('trim',V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
    box('stone',(x,y-.45*sc,z-.55*sc),(2.9*sc,2.8*sc,.45*sc))
    for s in(-1,1):
        box('stone',(x+s*1.15*sc,y-1.35*sc,z-.25*sc),(.54*sc,1.65*sc,1.0*sc))
        ball('ember',x+s*1.37*sc,y-.90*sc,z+1.38*sc,.30*sc,.28*sc,.24*sc);ball('black',x+s*.52*sc,y-3.02*sc,z+1.06*sc,.16*sc,.08*sc,.12*sc)
        horn('bronze',x+s*1.10*sc,y+.72*sc,z+1.45*sc,s*.75*sc,.45*sc,2.0*sc,.31*sc)
        for k in range(2):spike(x+s*(.45+.65*k)*sc,y-2.35*sc,z-.52*sc,.65*sc,.13*sc,'bone')
    flames(x,y-2.91*sc,z-.25*sc,.55*sc)
    segment('ember',(x,y-2.75*sc,z+.46*sc),(x,y-3.55*sc,z+.20*sc),.25*sc,.08*sc,5)

def spiral(sc,turns,rise,detail,finished=True):
    # Double curved masonry walls, roof panels and bronze ridge follow one smooth
    # continuously ascending spiral; the middle remains clear for the firewell.
    N=int(turns*45);V=[];F=[];sides=[[],[]];ridge=[];inner=[];outer=[]
    for k in range(N+1):
        t=k/N;a=-PI/2+t*turns*2*PI;r=(10.4-6.8*t)*sc
        x,y=r*math.cos(a),r*.68*math.sin(a)
        z=.45*sc+rise*t
        w=(1.3-.40*t)*sc
        X,Y=math.cos(a),.80*math.sin(a)
        p=(x-X*w,y-Y*w,z);q=(x+X*w,y+Y*w,z)
        roofz=z+(1.65+.2*t)*sc
        V.extend([(p[0],p[1],z+.0),(q[0],q[1],z+.0),(p[0],p[1],roofz),(q[0],q[1],roofz),(x,y,roofz+1.0*sc)])
        inner.append((p[0],p[1],roofz));outer.append((q[0],q[1],roofz));ridge.append((x,y,roofz+1.0*sc))
        # risers under outer arc act as pier-and-vault supports where the hall climbs.
        if k%5==0 and k<N:
            ra=math.atan2(Y,X);zz=max(.1,z-.15*sc)
            if zz>1.0*sc:
                box('stone',(x,y,0),(.70*sc,1.05*sc,zz),ra);box('trim',(x,y,zz-.18*sc),(1.1*sc,1.3*sc,.20*sc),ra)
            if detail:window(q[0],q[1],z+.33*sc,.61*sc,1.05*sc,ra,'hearth')
    wallfaces=[];roofaces=[]
    for k in range(N):
        a=k*5;b=a+5
        wallfaces.extend([(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)])
        roofaces.extend([(a+2,b+2,b+4,a+4),(a+4,b+4,b+3,a+3)])
    add('stone',V,wallfaces);add('roof',V,roofaces)
    for k in range(0,N,2):
        for arr in (inner,outer,ridge):segment('bronze',arr[k],arr[min(k+2,N)],.095*sc,.095*sc,5)
    for k in range(1,N,3 if detail else 5):
        x,y,z=ridge[k];a=-PI/2+k/N*turns*2*PI
        add('bronze',[(x-.36*sc*math.sin(a),y+.36*sc*math.cos(a),z),(x+.36*sc*math.sin(a),y-.36*sc*math.cos(a),z),(x+.25*sc*math.cos(a),y+.25*sc*math.sin(a),z+1.85*sc)],[(0,1,2)])
        horn('bronze',x,y,z,.38*sc*math.cos(a),.38*sc*math.sin(a),1.18*sc,.19*sc)
    x,y,z=ridge[-1]
    if finished:dragon_head(x,y,z-.65*sc,sc*1.10)


def coil_works(sc,turns,rise,roofed):
    # Plain masonry ramp under construction, without dragon scales, spines or head.
    N=int(48*turns);V=[]
    for k in range(N+1):
        t=k/N;a=-PI/2+t*turns*2*PI;r=(10.4-6.8*t)*sc
        x,y=r*math.cos(a),r*.68*math.sin(a);z=.42+rise*t;w=(1.3-.35*t)*sc
        p=(x-w*math.cos(a),y-w*.8*math.sin(a),z);q=(x+w*math.cos(a),y+w*.8*math.sin(a),z)
        V.extend([p,q,(p[0],p[1],z+1.8*sc),(q[0],q[1],z+1.8*sc),(x,y,z+2.85*sc)])
        if k%5==0 and k<N:
            box('stone',(x,y,.1),(1.15,1.15,max(.18,z)),a)
            if k%10==0:window(q[0],q[1],z+.3,.48,.96,a,'hearth')
    walls=[];roofs=[]
    for k in range(N):
        a,b=5*k,5*k+5
        walls.extend([(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),(a,a+1,b+1,b)])
        if roofed and k<N*.84:
            roofs.extend([(a+2,b+2,b+4,a+4),(a+4,b+4,b+3,a+3)])
        elif k%4==0:
            segment('beam',V[a+2],V[a+4],.12,.12,5);segment('beam',V[a+4],V[a+3],.12,.12,5)
    add('stone',V,walls)
    if roofs:add('roof',V,roofs)
def phases(n):
    from house_small import fence,hut,logs,patch,hay
    tint();a,b=((5.45,3.7),(7.5,5.1),(9.6,6.7),(13.2,8.6),(13.5,8.6))[n-1]
    P=rect(a,b)
    if n>=5:yard(P,.06,'grass')
    else:
        # An irregular lived-in yard only beneath the buildings, not a solid slab.
        # Different footprints allow the new building plans to be legible in silhouette.
        yard(rect(a*.40,b*.40,-a*.32,b*.16),.05,'grass')
        if n>=3:yard(rect(a*.23,b*.22,a*.45,-b*.2),.055,'grass')
    if n==1:
        fence(P,1.02,gap=(0,),gate=1.0)
        hut(-1.8,1.35,5.5,3.45,1.95,1.5,mat='stone',rm='roof')
        hut(3.6,1.15,2.2,2.4,1.45,1.25,PI/2,rm='thatch')
        logs(3.5,-1.55,.3);box('stone',(-3.3,-1.95,.1),(1.25,.95,.45));hay(-1.35,-1.7,.55);return
    if n==2:
        ring_wall(P,0,1.35,.52,gap=(0,),gate=1.35)
        hall(-3.45,2.3,5.9,4.65,.1,3.1,3.1,ww=.46,wh=1.3,butt=False)
        longhouse(4.5,-1.2,5.0,3.2,.15,2.35,1.5,rot=PI/2,mat='stone',horns=False)
        hut(-4.9,-2.2,2.95,2.4,1.6,1.0,rm='thatch');logs(-.5,-2.1,PI/2);return
    ring_wall(P,0,(2.65,3.4,4.25)[n-3],.78,gap=(0,),gate=1.8 if n==3 else 2.)
    if n==3:
        # foundation of the firewell and a quarter-circle run of unraised stone.
        sqtower(-6.2,3.2,4.4,0,6.2,2.85,ban=1.7,fl=False)
        lathe('stone',2,-1.55,[(2.65,0),(2.65,.62),(2.16,.62),(2.16,.12)],24,False)
        yard(poly(24,2.13,2.13,2,-1.55),.13,'earth')
        for a in np.linspace(-PI/2,.3,9):
            box('stone',(2+4.85*math.cos(a),-.4+3.7*math.sin(a),.12),(1.1,.95,.7),a)
        hut(4.8,3.7,4.25,3.4,2.25,1.45,rm='thatch')
    elif n==4:
        # First circuit reaches its initial height. No roof skin or finished head.
        coil_works(.93,.75,12.8,False)
        lathe('stone',0,.2,[(3.00,0),(3.00,1.0),(2.6,1.0),(2.6,.16)],28,False)
        yard(poly(24,2.6,2.6,0,.2),.17,'earth')
        hall(-8.75,3.4,4.3,4.1,.1,7.5,4.4,ww=.45,wh=1.25,butt=False)
        arcade((4.1,5.6),(9.9,5.6),0,3.5,3,.9,lit=False)
    else:
        coil_works(1,1.25,20.2,True)
        lathe('stone',0,.2,[(3.18,0),(3.18,1.0),(2.73,1.0),(2.73,.16)],28,False)
        yard(poly(24,2.73,2.73,0,.2),.16,'lava')
        hall(-8.2,3.8,5.8,3.65,.1,5.7,3.1,ww=.46,wh=1.3,butt=False)
        arcade((4.1,5.5),(10.0,5.5),0,5.0,3,1.,lit=False)
    arch(0,-b+.15,0,2.4 if n==3 else 3.0,3.3,1.3,4.4,4.4,ring='trim',glow=False)


def layout(n):
    if n<6:return phases(n)
    from house_small import fence,hut
    tint()
    sc,a,b,turns,rise=((.41,5.6,3.55,.85,3.15),(.57,7.9,5.1,1.15,4.0),(.71,9.55,6.65,1.48,7.0),(.94,13.1,8.6,1.85,11.0),(1.0,13.3,8.6,2.0,16.2),(1.0,13.5,8.6,2.0,22.5))[n-1]
    P=rect(a,b);yard(P,.04,'grass' if n==1 else 'floor')
    if n==1:fence(P,1.0,gap=(0,),gate=1)
    else:ring_wall(P,0,(1.9,2.9,3.5,4.3,4.7)[n-2],.55 if n<4 else .85,gap=(0,),gate=1.5 if n<4 else 2.0)
    # Inner circular firewell, rim of bronze and a glowing floor visible between coils.
    r=2.65*sc;lathe('stone',0,.25*sc,[(r*1.20,0),(r*1.20,.6*sc),(r,.6*sc),(r,.14*sc)],24,False)
    yard(poly(24,r,r,0,.25*sc),.16*sc,'lava')
    for k in range(3 if n<4 else 6):
        a0=k*2*PI/(3 if n<4 else 6);flames(r*.52*math.cos(a0),.25*sc+r*.52*math.sin(a0),.22*sc,.43*sc)
    spiral(sc,turns,rise,n>=3)
    arch(0,-b+.10,0,2.2*sc+0.5,2.4*sc+.65,1.0*sc,4.0*sc+.6,3.4*sc+.75,ring='bronze',tooth=3)
    if n<3:hut(a-1.5,-b+1.4,1.9,1.65,1.2,.95,rm='thatch')
    if n>=3:
        for s in(-1,1):brazier(s*a*.76,-b*.70,.12,.40*sc)
        # low attached smithing gallery and bronze pennants signal ritual fire.
        if n>=4:
            for s in(-1,1):banner(s*a*.82,-b*.83,3.7*sc,.80*sc,2.2*sc)
        if n>=5:
            for k in range(3):box('bronze',(-a*.75+k*.9*sc,b*.70,.2),(.5*sc,.65*sc,.35*sc))
    if n==6:
        flag(a*.55,b*.55,4.6,2.1,1.65,.9)

def small(level):layout(level)
def castle(size):layout(size+3)

"""Bluedale: Raven's two leaning stone keeps linked by high stacked bridges."""
from house_kit import *
import house_kit as H
NAME='Bluedale'
GATE=(0,8.4)
GATES=((0,4.5),(0,5.6),(0,7.0))
def pigment():H.STYLE.update(stone=(.34,.33,.42),trim=(.46,.42,.50),floor=(.42,.40,.46))
def raven_head(x,y,z,w,d,rh,side,refined=False):
    # Ridge runs toward the facing raven. A solid dark hooked beak emerges
    # from the gable, with a large round glowing eye on both sides of the head.
    gable(x,y,w,d,z,rh,0,.35,mat='roof',end='black')
    sx=x+side*w*.46;headz=z+rh*.56
    if refined:
        # Smooth elliptical cross sections bend downward into a single pointed
        # tip. At full scale the two hooks have over half a unit of clear air.
        # The heavy roots are fused to the dark gable; no box-like face plate.
        stations=((-.10,.08,.29,.22),(.00,.06,.27,.19),(.10,.095,.225,.155),
                  (.20,.070,.177,.115),(.29,-.012,.133,.087),
                  (.35,-.13,.090,.055),(.40,-.25,.045,.032),(.435,-.35,.007,.007))
        N=16;V=[]
        for u,zz,ry,rz in stations:
            for t in np.linspace(0,2*PI,N,endpoint=False):
                V.append((sx+side*w*u,y+d*ry*math.cos(t),headz+rh*(zz+rz*math.sin(t))))
        add('black',V,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(stations)-1) for j in range(N)]+[tuple(range(N)),tuple(range((len(stations)-1)*N,len(stations)*N))])
        # Both eyes sit directly on the sloping roof panels beside the hook.
        for ss in(-1,1):
            xx=sx-side*w*.13;yy=y+ss*d*.29;zz=z+rh*.47
            ball('black',xx,yy,zz,w*.155,d*.12,rh*.115,n=18)
            ball('gild',xx,yy+ss*d*.085,zz,w*.105,d*.065,rh*.081,n=18)
            ball('ember',xx,yy+ss*d*.125,zz,w*.065,d*.035,rh*.055,n=18)
        return
    # Sloping forehead over the beak, angular and dark rather than another turret.
    vertices=[(sx-side*w*.18,y+v*d*.32,headz+t*rh*.28) for t in(-.55,.76) for v in(-1,1)]
    # variable cross-sections: heavy root, straight upper beak, sharply downturned black tip
    V=[];N=4
    for u,z0,half,dep in ((0,headz,d*.35,rh*.30),(w*.32,headz+rh*.04,d*.23,rh*.20),(w*.68,headz-rh*.11,d*.13,rh*.10),(w*.72,headz-rh*.32,.06,.06)):
        V.extend((sx+side*u,y+i*half,z0+j*dep) for i,j in((-1,-1),(1,-1),(1,1),(-1,1)))
    add('black',V,[(k*4+j,k*4+(j+1)%4,(k+1)*4+(j+1)%4,(k+1)*4+j) for k in range(3) for j in range(4)]+[(0,1,2,3),(12,13,14,15)])
    for ss in(-1,1):
        # The eye is visibly set into its dark gable, not a white floating object.
        xx=sx-side*w*.10;yy=y+ss*d*.34
        ball('black',xx,yy,headz+rh*.13,w*.18,d*.14,rh*.16)
        ball('gild',xx,yy+ss*d*.10,headz+rh*.13,w*.11,d*.07,rh*.10)
        ball('ember',xx,yy+ss*d*.145,headz+rh*.13,w*.075,d*.04,rh*.076)
def perch(x,y,n=2):
    box('beam',(x,y,.12),(.22,.22,2.2));box('timber',(x,y,1.95),(1.8,.25,.20));rook(x,y,2.18,.36+.04*n,PI/2)
def leaning(x,y,w,d,z,rh,shift,flagged=False,refined=False):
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
    xx=x+shift;raven_head(xx,y,z,w,d,rh,1 if x<0 else -1,refined)
    window(xx,y-d/2-.03,z-.45,.56,.52,-PI/2)
    for i in(-1,1):spike(xx+i*w*.44,y-d*.5,z-.04,2.2,.28)
    if flagged:flag(xx,y,z+rh+.45,2.0,1.65,.85)
    if z>11:banner(xx,y-d/2-.08,z-1.9,w*.35,min(4.5,z*.3),off=.15)
def span(a,b,z,w=1.45,roof=False):
    bridge(a,b,z,n=1,t=w,thick=.75,foot=lambda x,y:z-.6,rise=2.05)
    if roof:
        arcade(a,b,z+.2,2.8,max(2,int(math.dist(a,b)/2.8)),.56,lit=False)
        c=((a[0]+b[0])/2,(a[1]+b[1])/2)
        gable(*c,math.dist(a,b),w,z+3.0,1.8,math.atan2(b[1]-a[1],b[0]-a[0]),.25)
def black_house(x,y,w,d,h,rh,rot=0,rm='roof'):
    from house_small import hut
    hut(x,y,w,d,h,rh,rot,mat='stone',rm=rm,over=.30)
def ironrod(mat,a,b,w):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=np.linalg.norm(u);v=np.cross(u,(0,1,0));v=np.cross(u,(0,0,1)) if np.linalg.norm(v)<.01 else v;v/=np.linalg.norm(v);q=np.cross(u,v)
    V=[tuple(p+w*(i*v+j*q)/2) for p in(a,b) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,V,[(0,1,2,3),(4,5,6,7)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)])
def lean_body(x,y,w,d,z,shift,roof=False,rh=0):
    P=rect(w/2,d/2);a=[(x+u,y+v,.08) for u,v in P];b=[(x+shift+u,y+v,z) for u,v in P];V=a+b
    add('stone',V,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(4,5,6,7)])
    for zz in np.arange(2.45,z-1.5,3.3):
        xx=x+shift*zz/z
        for q in(-1,1):window(xx+q*w*.23,y-d/2-.025,zz,.43,1.65,-PI/2)
    for zz in(1.,z*.42,z-.25):
        xx=x+shift*zz/z;box('trim',(xx,y,zz),(w+.19,d+.18,.22))
    if roof:
        xx=x+shift;gable(xx,y,w,d,z,rh,0,.32,mat='roof',end='black');side=1 if x<0 else -1;sx=xx+side*w*.48;head=z+rh*.52
        for q in(-1,1):ball('black',sx-side*w*.11,y+q*d*.30,head+.06,w*.11,d*.05,rh*.08,n=12)
        C=[(sx,y,head),(sx+side*w*.20,y,head+rh*.08),(sx+side*w*.34,y,head-rh*.065),(sx+side*w*.46,y,head-rh*.24)]
        for j in range(3):
            l=C[j];p=C[j+1];r0=d*(.29-j*.07);r1=d*(.22-j*.07)
            for q in(-1,0,1):ironrod('iron',(l[0],y+q*r0,l[2]+(.12*rh if q==0 else 0)),(p[0],y+q*r1,p[2]+(.10*rh if q==0 else 0)),.145)
            ironrod('iron',(l[0],y-r0,l[2]),(l[0],y+r0,l[2]),.13)
    else:
        xx=x+shift
        for side in(-1,1):box('stone',(xx+side*w*.48,y,z),(.28,d,.55));box('stone',(xx,y+side*d*.48,z),(w,.26,.55))
        yard(rect(w*.43,d*.43,xx,y),z+.04,'roof')
def bare_walk(a,b,z,w=1.4):
    bridge(a,b,z,n=1,t=w,thick=.46,foot=lambda x,y:z-.5,rise=1.3);d=np.array(b)-a;L=np.linalg.norm(d);u=d/L;v=np.array([-u[1],u[0]])
    for k in range(6):
        xy=np.array(a)+u*L*(k+.2)/6
        for q in(-1,1):
            pt=xy+q*v*w*.43;box('beam',(pt[0],pt[1],z),(.13,.13,.85))
    for q in(-1,1):
        A=np.array(a)+v*w*.43*q;B=np.array(b)+v*w*.43*q;ironrod('plank',(A[0],A[1],z+.8),(B[0],B[1],z+.8),.13)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.5,4.25;P=rect(a,b);yard(P,.06,'grass');fence(P,1.05,gap=(0,),gate=1.1);black_house(-2.0,1.5,3.65,3.15,3.55,2.8,PI/2);hut(3.1,1.65,2.6,2.2,1.4,1.15,rm='thatch');hay(3.5,-2.6,.58)
        for xx,yy in[(-4.1,-2.25),(-3.55,-2.05)]:box('log',(xx,yy,.12),(1.5,.31,.25),.46)
        return
    if n==2:
        a,b=7.55,5.5;P=rect(a,b);yard(P,.06,'grass');ring_wall(P,0,1.9,.63,gap=(0,),gate=1.45)
        black_house(4.15,2.3,3.65,4.,5.4,3.45);black_house(-4.35,.8,4.,4.35,2.9,2.85);width=4.8;z=2.15;box('stone',(0,1.1,.1),(width,1.9,.45));box('roof',(0,1.1,z),(width+.4,2.,.23))
        for x in(-2.35,-.85,.85,2.35):box('beam',(x,.25,.1),(.25,.25,z))
        return
    a,b=9.7,6.9;P=rect(a,b);yard(P,.06,'grass');ring_wall(P,0,3.05,.72,gap=(0,),gate=1.7)
    sqtower(-3.9,2.2,5.4,.08,11.1,5.2,fl=False,ban=1.45,head=True,flare=.23)
    x,y=5.15,1.;P=rect(2.85,2.55);V=[(x+u,y+v,.08) for u,v in P]+[(x+u-.43,y+v,2.35) for u,v in P];add('stone',V,[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)]+[(4,5,6,7)])
    for z in(.48,1.12,1.78):box('trim',(x-z*.18,y,z),(5.75,5.2,.14))
    arch(0,-6.75,0,1.95,2.9,1.,3.2,4.2,glow=False);hut(6.55,-3.4,3.4,2.,1.8,1.4,rm='thatch')
def construction(n):
    pigment();P=[(-12.8,-5.6),(-4.4,-8.1),(4.4,-8.1),(12.8,-5.6),(12.8,5.7),(4.,8.3),(-4.,8.3),(-12.8,5.7)]
    yard(P,.08,'grass');ring_wall(P,0,3.6 if n==4 else 5.1,.9,gap=(1,),gate=2.0);gatehouse(0,-7.65,0,.64 if n==4 else .73,depth=2.0);lx,rx,y=-8.5,8.5,1.2
    if n==4:
        L,R,ls,rs=20.0,14.5,1.8,-1.15;lean_body(lx,y,5.7,6.1,L,ls);lean_body(rx,y,5.3,5.9,R,rs);zz=7.3;xl=lx+ls*zz/L+2.7;xr=rx+rs*zz/R-2.5;bare_walk((xl,y),(xr,y),zz,1.6)
        xx=lx+ls-.7;yy=y-.9;box('log',(xx,yy,L+.04),(.41,.41,4.9));ironrod('beam',(xx,yy,L+4.7),(xx+4.8,yy,L+4.7),.27);ironrod('beam',(xx,yy,L+1.3),(xx+4.8,yy,L+4.7),.20);ironrod('black',(xx+4.8,yy,L+4.7),(xx+4.8,yy,L+.1),.055)
    else:
        L,R,ls,rs=19.2,16.7,2.55,-2.;lean_body(lx,y,5.7,6.1,L,ls,True,7.4);lean_body(rx,y,5.3,5.9,R,rs,True,6.65)
        for zz in(7.6,13.2):
            xl=lx+ls*zz/L+2.7;xr=rx+rs*zz/R-2.5;bare_walk((xl,y),(xr,y),zz,1.65)
    for s in(-1,1):black_house(s*8.8,-3.65,4.4,3.1,3.5 if n==4 else 4.2,2.9 if n==4 else 3.5,PI/2);perch(s*6.,-4.7,2)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1]
    P=[(-12.8,-5.6),(-4.4,-8.1),(4.4,-8.1),(12.8,-5.6),(12.8,5.7),(4.0,8.3),(-4.0,8.3),(-12.8,5.7)]
    yard(P,.12);ring_wall(P,0,lv(4.1,5.3,6.1),.94,gap=(1,),gate=2.0,ban=(1,4,6))
    gatehouse(0,-7.65,0,lv(.65,.73,.80),depth=2.0)
    perch(-5.0,-4.5,3);perch(5.0,-4.5,3);yard(rect(2.0,2.7,0,-2.2),.18,'earth')
    lx,rx,y=-8.5,8.5,1.2;L=lv(13.8,17.5,26.0);R=lv(12.0,15.0,23.0);ls,rs=lv(1.4,2.2,3.6),lv(-1.0,-2.0,-3.0)
    leaning(lx,y,5.7,6.1,L,lv(7.0,7.8,9.5),ls,True,s>=2)
    leaning(rx,y,5.3,5.9,R,lv(6.2,6.9,8.3),rs,True,s>=2)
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
        for a in(-1,1):
            rook(a*3.3,1.2,22.5,.98,a);brazier(a*4.9,-5.6,.12,.75);perch(a*6.9,-2.3,4)

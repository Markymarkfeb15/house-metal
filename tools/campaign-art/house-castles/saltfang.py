"""Saltfang - an open crystal mine with descending inhabited terraces and copper cranes."""
from house_kit import *
import house_kit as H
NAME='Saltfang'
GATE=(0,8.55)
GATES=((0,4.0),(0,5.4),(0,5.7))

def pigment():H.STYLE.update(stone=(.60,.78,1.08),trim=(.52,.66,.90),floor=(.62,.72,.88))

def beam(mat,a,b,r=.14,n=6):
    a=np.array(a,float);b=np.array(b,float);d=b-a;d/=np.linalg.norm(d);u=np.cross(d,(0,0,1))
    if np.linalg.norm(u)<.01:u=np.cross(d,(1,0,0))
    u/=np.linalg.norm(u);v=np.cross(d,u);P=[tuple(p+r*(u*math.cos(t)+v*math.sin(t))) for p in(a,b) for t in np.linspace(0,2*PI,n,endpoint=False)];add(mat,P,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)]+[tuple(range(n)),tuple(range(n,2*n))])

def crane(x,y,z,reach,tall,stage):
    # copper A-frame and articulated inward boom with two cable stays and suspended bucket.
    u=np.array((-.88 if x>0 else .88,-.35));u/=np.linalg.norm(u);v=np.array((-u[1],u[0]));q=np.array((x,y));tip=q+u*reach;top=q+u*.28
    for k in(-1,1):beam('copper',(*tuple(q+v*k*.68),z),(*top,z+tall),.17+.025*stage)
    beam('iron',(*q,z+.2),(*top,z+tall),.15)
    beam('copper',(*top,z+tall),(*tip,z+tall*.73),.22+.032*stage);beam('copper',(*q,z+tall*.39),(*tip,z+tall*.73),.13+.02*stage)
    beam('iron',(*top,z+tall+.2),(*tip,z+tall*.73),.085)
    rr=.34+stage*.045;lathe('iron',*q,[(rr*1.3,z),(rr,z+.45),(rr,z+1.15),(rr*1.3,z+1.35)],12)
    dow=z+tall*.73-(1.75+stage*.6);beam('iron',(*tip,z+tall*.73),(*tip,dow),.055+.005*stage)
    lathe('copper',*tip,[(rr*.62,dow-.85),(rr,dow-.55),(rr*1.07,dow-.03),(rr*.88,dow),(rr*.78,dow-.15)],14,False)
    beam('iron',(tip[0]-rr*.85,tip[1],dow),(tip[0],tip[1],dow+.48),.06);beam('iron',(tip[0]+rr*.85,tip[1],dow),(tip[0],tip[1],dow+.48),.06)

def terrace(rings,a,b,top,n,partial=False):
    # Cutaway excavation: the lowest glowing crystal floor is central. Five-sided slate benches climb out to the rear;
    # the front entry is low so the camera can see *into* the excavation instead of merely over a ring wall.
    N=16;theta=[-PI/2-PI/N+k*2*PI/N for k in range(N)]
    def ring(rad,z):
        return [(a*rad*math.cos(t),b*rad*math.sin(t)+.25,z*(.30+.70*((math.sin(t)+1)/2)**.8)) for t in theta]
    radii=np.linspace(.28,1,rings+1);heights=np.linspace(.16,top,rings+1);p0=ring(radii[0],heights[0]);yard([(x,y) for x,y,z in p0],.13,'black')
    for i in range(rings):
        inner=ring(radii[i],heights[i]);outer=ring(radii[i+1],heights[i]);upper=ring(radii[i+1],heights[i+1]);
        for k in range(N):
            j=(k+1)%N
            # Partially excavated quarry: east side has not been cut or faced yet.
            if partial and k in (2,3,4):continue
            # Leave the gate-facing wedge open through every bench. Vertical rock-cut sides
            # flank the descending road, rather than a fake arch in front of solid masonry.
            if k==0:
                for m1 in (k,j):
                    p,q=np.array(inner[m1]),np.array(upper[m1]);p0=(p[0],p[1],.15);q0=(q[0],q[1],.15);add('slate',[tuple(p),tuple(q),q0,p0],[(0,1,2,3)])
                continue
            # horizontal-like basalt bench then rock riser, irregular but tidy radial blocks
            add('slate' if i%2 else 'stone',[inner[k],inner[j],outer[j],outer[k]],[(0,1,2,3)])
            add('stone',[outer[k],outer[j],upper[j],upper[k]],[(0,1,2,3)])
            p,q=np.array(outer[k]),np.array(outer[j]);L=np.linalg.norm(q-p);c=(p+q)/2;angle=math.atan2(q[1]-p[1],q[0]-p[0]);box('trim',(c[0],c[1],c[2]+.02),(L,.18,.18),angle)
            if k not in(0,1,14,15) and (i%2==0 or n>=5):
                outerP=np.array(outer[k]);outerQ=np.array(outer[j]);upperP=np.array(upper[k]);upperQ=np.array(upper[j]);m=(outerP+outerQ)/2;u=(upperP+upperQ)/2
                # recessed illuminated house door/windows mapped directly onto inward-facing riser
                if u[2]-m[2]>.8:
                    dz=u[2]-m[2];ang=angle+PI/2;ox,oy=math.cos(ang),math.sin(ang)
                    xx,yy=m[0]+ox*.04,m[1]+oy*.04
                    window(xx,yy,m[2]+.10,min(.70,L*.28),min(dz*.80,1.7),ang,'glow')
                    if n>3 and L>2.6:
                        for d in(-.70,.70):window(xx+d*math.cos(angle),yy+d*math.sin(angle),m[2]+.21,.34,min(.80,dz*.64),ang)
        # one sloping track at the camera-side rim (low steps down, no bridge across the crystal).
        p,q=np.array(inner[1]),np.array(upper[1]);beam('copper',tuple(p+(.1,0,.10)),tuple(q+(.1,0,.10)),.045+n*.007)
    outer=ring(1,top)
    for k in range(N):
        j=(k+1)%N;p,q=outer[k],outer[j]
        if k==0 or (partial and k in (2,3,4)):continue
        # outside retaining buttresses down to ground, not a massive flat slab.
        add('stone',[p,q,(q[0]*1.02,q[1]*1.02,.0),(p[0]*1.02,p[1]*1.02,.0)],[(0,1,2,3)])
        if k not in(0,1,14,15):
            m=np.array(p)+.5*(np.array(q)-p);L=math.dist(p,q);angle=math.atan2(q[1]-p[1],q[0]-p[0]);box('stone',(m[0],m[1],m[2]-.35),(L+.08,.45,.8),angle)
    return ring(radii[-2],heights[-2]),outer


def crystal_floor(a,b,n):
    # unmistakable luminous blue mineral lode in the open bottom of the mine.
    crystal(0,.35,.17,lvv(n,[.8,1.25,1.6,2.2,2.75,3.2]),6)
    for k in range(3+n):
        t=2*PI*k/(3+n);r=.16*a;crystal(r*math.cos(t),.25+.16*b*math.sin(t),.20,.24+n*.12,5)
    lamp((0,.6,1.5+n*.15),60+n*40,(.20,.48,1))

def lvv(n,a):return a[n-1]

def castle(size):
    if size<3:return phase(size+3)
    pigment();s=size;n=s+3;lv=lambda *v:v[s-1];a,b=13.2,8.3;top=lv(9.6,13.2,17.2);_,outer=terrace(lv(3,4,5),a,b,top,n);crystal_floor(a,b,n)
    ramp('floor',(0,-8.55,.03),(0,-3.0,.33),2.25)
    arch(0,-8.15,.03,2.8,lv(4.2,5.0,5.5),1.4,5.0,lv(5.7,6.7,7.4),ring='copper',glow=False)
    # Low shrine and bunkhouses embedded in the blue slate benches. No wheel and no dominant above-ground keep.
    for i,(x,y,z) in enumerate(outer):
        if i in (2,4,6,8,10,12):
            if i in(2,12) and s==1:continue
            rr=lv(1.15,1.35,1.55);drum(x*.91,y*.88,rr,z-.85,z+lv(2.0,3.0,4.2),rows=1,batter=.06);dome(x*.91,y*.88,rr*.93,z+lv(2.0,3.0,4.2),lv(1.55,1.8,2.1),10,fin='copper')
    crane(a*.77,2.0,top*.78,lv(3.9,4.5,5.2),lv(5.0,6.6,8.4),n)
    crane(-a*.71,3.5,top*.85,lv(3.6,4.3,4.85),lv(4.7,6.0,7.3),n)
    if s==3:crane(-a*.12,6.45,top*.96,4.35,7.1,n)
    for x,y in((-4.5,-2.8),(4.5,-2.6)):
        box('timber',(x,y,.35),(1.0,.70,.48));box('iron',(x,y,.75),(1.1,.74,.11));crystal(x,y,.82,.5,5)
    flag(-a*.36,b*.72,top+2.3,lv(1.8,2.45,2.8),2.0,1.0)

def phase(n):
    # A flat slate settlement gradually becomes a quarry; the grand living terraces
    # and glowing crystals are not visible at all in the first two levels.
    from house_small import fence,hut,hay,logs,patch
    pigment()
    if n==1:
        P=rect(5.1,4.0);yard(P,.05,'grass');fence(P,1.08,gap=(0,),gate=1.15)
        # Lean-to slate cottage, a straight single sloping roof and thatched detached shed.
        box('stone',(1.4,1.55,.03),(5.25,3.55,2.5))
        add('roof',[(-1.4,-.36,2.54),(4.2,-.36,2.54),(4.2,3.5,3.95),(-1.4,3.5,3.95)],[(0,1,2,3)])
        end=[(-1.24,-.2,2.54),(-1.24,3.30,3.87),(-1.24,3.30,2.54)];add('stone',end,[(0,1,2)])
        window(1.4,-.24,.08,.86,1.5,-PI/2,'ember')
        hut(-3.5,2.25,2.15,1.8,1.45,1.0,rm='thatch');logs(-3.15,-1.4);patch(2.2,-1.75,2.4,1.5)
        return
    if n==2:
        P=rect(7.2,5.4);yard(P,.04,'floor');fence(P,1.7,gap=(0,),gate=1.5)
        # Slated longhouse on the west, detached store room on raised platform and small gate shed.
        hall(-3.75,.8,4.5,8.35,0,5.8,2.6,ww=.6,wh=1.5,rot=PI/2)
        hut(3.3,2.8,4.2,3.65,2.9,1.6,mat='stone',z=.45)
        hut(5.05,-2.95,2.1,2.25,1.8,1.1,rm='thatch')
        logs(.65,-2.1);hay(2.05,-.5,.6);return
    if n==3:
        P=rect(7.1,5.7);yard(P,.055,'floor');ring_wall(P,0,3.4,.78,gap=(0,),gate=1.85)
        sqtower(-2.6,1.95,4.8,0,7.35,2.6,band='copper',ban=1.25)
        arch(0,-5.7,.07,2.3,3.45,1.25,3.8,4.9,ring='copper',glow=False)
        # First cutting, not a circular pit: two low stepped retaining walls on a straight, open-sided quarry.
        for i,(x0,x1,y0,y1,z) in enumerate(((1.15,6.55,.75,4.5,.22),(1.75,6.55,2.4,4.5,.78),(2.25,6.55,3.45,4.5,1.45))):
            box('slate',((x0+x1)/2,(y0+y1)/2,0),(x1-x0,y1-y0,z))
        for x,y in((3.6,1.45),(5.45,1.6)):box('stone',(x,y,.20),(1.2,.8,.30))
        hut(4.65,-2.15,2.7,2.6,2.0,1.25,mat='stone');return
    a,b=13.2,8.3;top=8.7 if n==4 else 12.5
    # Open partial cut on L4: east wedge unexcavated; L5 deepening the cut by another tier.
    _,R=terrace(2 if n==4 else 3,a,b,top,n,partial=(n==4))
    ramp('floor',(0,-8.55,.03),(0,-3.0,.26),2.15)
    arch(0,-8.15,.03,2.6,4.05,1.35,4.45,5.75 if n==4 else 6.35,ring='copper',glow=False)
    # Cut-stone bunkhouses standing on rim benches; this is a working quarry, not a decorated citadel.
    for i in ((6,10) if n==4 else (4,6,8,10,12)):
        x,y,z=R[i];hut(x*.89,y*.86,3.15 if n==4 else 3.05,2.4,2.65 if n==4 else 3.15,1.35 if n==4 else 1.65,mat='stone',z=max(0,z-.35))
    if n==4:
        # Lift is a plain timber hoist rather than the completed copper crane.
        x,y,z=R[8];z=max(0,z)
        for dx in(-.95,.95):beam('timber',(x+dx,y,z),(x,y,z+4.65),.20)
        beam('timber',(x,y,z+4.65),(x,y-2.8,z+3.6),.20);beam('iron',(x,y-2.8,z+3.6),(x,y-2.8,z+.4),.06)
        box('timber',(x,y-2.8,z+.25),(.8,.7,.5))
        crystal(0,.55,.14,.7,5)
    else:
        crane(a*.72,2.5,top*.72,3.65,5.1,3)
        x,y,z=R[10];beam('timber',(x-1,y,z),(x,y,z+4.5),.22);beam('timber',(x+1,y,z),(x,y,z+4.5),.22);beam('timber',(x,y,z+4.5),(x+1,y-2.75,z+3.85),.22)
        # Bare low mineral cut, no glow or finished shrine/domed houses.
        for x,y in((0,.25),(.8,.55),(-.9,.7),(1.05,-.45)):crystal(x,y,.16,1.05 if x==0 else .56,5)
        flag(-a*.36,b*.72,top+1.35,1.65,1.15,.8)
def small(level):phase(level)

"""Wildmere — a dragon-shaped hall, vaulted wings enclosing its court."""
from house_kit import *
import house_kit as H
NAME='Wildmere'
GATE=(0,8.8)
GATES=((0,3.8),(0,5.05),(0,6.6))

def tint(): H.STYLE.update(stone=(1.28,.70,.55),trim=(.78,.47,.31),floor=(1.08,.79,.62))

def beam(mat,p,q,w):
    p,q=np.array(p,float),np.array(q,float);d=q-p;d/=np.linalg.norm(d);v=np.cross(d,(0,1,0))
    if np.linalg.norm(v)<.01:v=np.cross(d,(1,0,0))
    v*=w/2/np.linalg.norm(v);u=np.cross(d,v)
    V=[tuple(m+a*v+b*u) for m in (p,q) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,V,[(0,1,2,3),(4,7,6,5)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)])

def vaulted_wing(s,scale,z,h,panels,detail):
    # Each roof has a curved leading edge and five pointed membrane bays, like the
    # spread wing of a dragon. The ribs are continuous bronze structural rafters.
    def P(x,y,q):return (s*x*scale,y*scale,z+q*h)
    root=P(1.7,3.8,.90)
    edges=[P(5.4,5.6,.60),P(11.6,5.3,.79),P(13.1,1.1,.94),P(11.4,-4.2,.61),P(9.1,-7.3,.36),P(5.8,-6.0,.19)]
    # The bays curve under each claw-like rib, giving concave scalloped eaves.
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        a,b=np.array(a),np.array(b);r=np.array(root);v=[];f=[]
        for j in range(9):
            t=j/8;E=(1-t)*a+t*b;E[:2]+=((r-E)[:2])*.16*math.sin(t*PI);E[2]-=.40*scale*math.sin(t*PI)
            for k in range(7):
                u=k/6;m=r+(E-r)*u;m[2]-=h*.13*math.sin(u*PI)*math.sin(t*PI);v.append(tuple(m))
        for j in range(8):
            for k in range(6):
                n=j*7+k;f.append((n,n+1,n+8,n+7))
        add('roof',v,f)
        # roof thickness and bronze leading edge
        for j in range(8):
            p,q=v[j*7+6],v[(j+1)*7+6];beam('bronze',p,q,.21*scale)
        for j in range(5):
            t=j/5;q=(j+1)/5;p=r+(a-r)*t;b1=r+(a-r)*q
            beam('bronze',p,b1,.27*scale)
        # curved walls follow the inside of the wing; open hall court held by piers
        if i in (0,1,2,3,4):
            cx,cy=a[0],a[1];top=a[2]-.25*scale
            box('stone',(cx,cy,0),(.95*scale,.95*scale,top));box('trim',(cx,cy,top-.2*scale),(1.65*scale,1.65*scale,.22*scale))
            if detail:
                for k in range(1,max(2,int(top/(2.0*scale)))):
                    window(cx,cy-.49*scale,k*1.6*scale,.35*scale,.95*scale,-PI/2)
                horn('bronze',*a,s*.45*scale,-.25*scale,1.5*scale,.24*scale)
    beam('bronze',root,edges[-1],.27*scale)

def jaws(y,z,sc,tall):
    # An open gate actually under a masonry dragon jaw, with a brow, eyes and teeth.
    w=2.8*sc;hh=3.7*sc
    arch(0,y,z,w,hh,1.4*sc,5.4*sc,5.7*sc,ring='bronze',tooth=5,glow=True)
    box('stone',(0,y+.20*sc,z+hh),(4.6*sc,2.8*sc,1.30*sc))
    box('trim',(0,y-1.12*sc,z+hh+.25*sc),(3.5*sc,1.0*sc,.53*sc))
    for s in (-1,1):
        ball('ember',s*1.50*sc,y-1.38*sc,z+hh+1.15*sc,.31*sc,.15*sc,.31*sc)
        beam('bronze',(s*.9*sc,y-1.48*sc,z+hh+1.50*sc),(s*2.2*sc,y-1.30*sc,z+hh+1.85*sc),.35*sc)
        horn('bronze',s*2.0*sc,y+.2*sc,z+hh+1.15*sc,s*.9*sc,.6*sc,1.85*sc,.34*sc)
    if tall:banner(0,y-1.39*sc,z+hh+.8*sc,.8*sc,1.3*sc)

def spine(sc,high,length,base=.2):
    # Red masonry hall runs along the dragon's back. A long bronze-capped ridge
    # of successive scales catches the sun above it.
    hall(0,1.7*sc,8.2*sc,length*sc,base,high*.64,high*.36,rot=PI/2,ww=.42*sc,wh=1.4*sc,butt=False)
    # A decorated front sanctuary is unmistakably masonry, not a tent support.
    for tier in range(max(1,int((high*.64-1)/(2.45*sc)))):
        zz=.70*sc+tier*2.35*sc
        if zz+1.6*sc>high*.64:continue
        for q in (-1,0,1):
            window(q*2.15*sc,-2.43*sc,zz,.69*sc,1.55*sc,-PI/2,'hearth')
        box('bronze',(0,-2.47*sc,zz-.23*sc),(7.4*sc,.18*sc,.14*sc))
    for q in (-1,1):
        box('trim',(q*3.85*sc,-2.60*sc,.15),(0.70*sc,.60*sc,high*.64-.1))
    for y in np.linspace(-length*.34*sc,length*.57*sc,9):
        add('bronze',[(-.58*sc,y-.30*sc,high),(.58*sc,y-.30*sc,high),(0,y+.70*sc,high+2.2*sc),(0,y+.50*sc,high-.35*sc)],[(0,1,2),(1,3,2),(3,0,2),(0,3,1)])


def wing_works(s,scale,z,h,roofed=False):
    # Bronze ornament, wing membranes and dragon claws await completion.
    root=(s*1.7*scale,3.8*scale,z+h*.90)
    edges=[(s*x*scale,y*scale,z+q*h) for x,y,q in [(5.4,5.6,.60),(11.6,5.3,.79),(13.1,1.1,.94),(11.4,-4.2,.61),(9.1,-7.3,.36),(5.8,-6,.19)]]
    for j,e in enumerate(edges):
        beam('beam',root,e,.26*scale)
        box('stone',(e[0],e[1],0),(.85,.85,e[2]-.15))
        box('trim',(e[0],e[1],e[2]-.32),(1.18,1.18,.32))
        if j:
            p=edges[j-1]
            beam('plank',p,e,.18)
            if roofed and j<=3:
                add('roof',[root,p,e],[(0,1,2)])
            elif not roofed:
                # Temporary cross-braced boards hold the exposed rafters.
                for u in (.46,.70):
                    beam('plank',tuple(np.array(root)+(np.array(p)-root)*u),tuple(np.array(root)+(np.array(e)-root)*u),.20)
def phases(n):
    from house_small import fence,hut,logs,patch
    tint();a,b=((5.3,3.8),(7.3,5.05),(9.6,6.6),(13.2,8.6),(13.65,8.6))[n-1]
    P=rect(a,b)
    if n>=4:yard(P,.06,'grass')
    else:
        # An irregular lived-in yard only beneath the buildings, not a solid slab.
        # Different footprints allow the new building plans to be legible in silhouette.
        yard(rect(a*.60,b*.60,-a*.18,b*.12),.05,'grass')
        if n>=2:yard(rect(a*.35,b*.38,a*.45,-b*.2),.055,'grass')
    if n==1:
        fence(P,1.02,gap=(0,),gate=1.0)
        hall(-1.5,1.05,5.9,3.4,.08,2.5,2.22,ww=.4,wh=1.17,butt=False)
        hut(3.55,1.4,2.05,2.3,1.15,1.0,rm='thatch')
        logs(-3.3,-1.9,.2);patch(2.3,-1.65,2.5,1.4);return
    if n==2:
        palisade(P,0,1.85,gap=(0,),gate=1.35)
        hall(-2.9,1.7,6.6,5.3,.1,4.9,3.8,rot=PI/2,ww=.46,wh=1.4,butt=False)
        longhouse(3.9,1.9,6.2,3.4,.1,2.75,2.4,rot=PI/2,mat='stone',horns=False)
        hut(4.6,-2.2,3.0,2.5,1.85,.95,rm='thatch');logs(-4.4,-3);return
    ring_wall(P,0,(2.7,3.5,4.1)[n-3],.76,gap=(0,),gate=1.8 if n==3 else 2.)
    if n==3:
        # Solid keep, and TWO lines of only low footings for later wing piers.
        sqtower(4.8,2.8,4.4,0,11.9,4.4,ban=1.7,fl=False)
        for s in (-1,1):
            for x,y in [(4,3.3),(7.5,1.6),(6.3,-2.6)]:
                box('stone',(s*x,y,.08),(1.7,1.55,.85))
            beam('plank',(s*4,3,.83),(s*7.5,1.6,.83),.2)
        hut(-6.3,-.7,3.1,3.4,2.2,1.8,rm='thatch')
    elif n==4:
        # Sanctuary and exposed half-wing skeleton; no front dragon jaw.
        hall(-.3,2.0,8.4,8.2,.08,9.5,6.1,rot=PI/2,ww=.5,wh=1.45)
        wing_works(1,.94,2.7,6.9,False)
        for y in (4.5,1.7,-1.5,-4.6):box('stone',(-9.1,y,.1),(1.95,1.85,2.2))
        longhouse(-6.3,1.5,6.9,3.4,.1,4.25,2.9,rot=PI/2,mat='stone',horns=False)
        for p in [(-5.3,-4.8),(5.1,-4.8)]:logs(*p,.3)
    else:
        # Two wings stand but are unadorned. One still has visible exposed ribs.
        hall(0,1.8,8.2,8.7,.1,12.85,7.5,rot=PI/2,ww=.5,wh=1.5)
        wing_works(1,1,4.8,11.5,True);wing_works(-1,.92,3.9,10.0,True)
        for x in(-10.1,10.1):hall(x,5.4,3.2,3.0,.1,4.4,2.1,ww=.4,wh=1.3,butt=False)
    arch(0,-b+.15,0,2.4 if n==3 else 3.,3.3 if n==3 else 3.8,1.3,4.4,4.4,ring='trim',glow=False)


def layout(n):
    if n<6:return phases(n)
    from house_small import fence,hut
    tint()
    a,b,sc,z,h,hi=((5.6,3.6,.38,1.7,2.8,3.9),(7.6,5.1,.53,2.4,4.4,6.5),(9.8,6.7,.69,3.3,6.2,9.2),(13.3,8.6,.94,4.1,8.2,13.0),(13.6,8.6,1.0,4.7,12.0,17.5),(13.7,8.6,1.0,5.5,17.0,23.5))[n-1]
    P=rect(a,b);yard(P,.05,'grass' if n==1 else 'floor')
    if n==1:fence(P,1.0,gap=(0,),gate=1.0)
    else:ring_wall(P,0,(1.8,2.65,3.4,4.2,4.8)[n-2],.65 if n<4 else 1.0,gap=(0,),gate=1.35 if n<4 else 2.0)
    spine(sc,hi,8.7)
    for s in (-1,1):vaulted_wing(s,sc,z,h,5,n>2)
    jaws(-b+.12,0,sc*(1.18 if n>=4 else 1.0),n>2)
    # open central ceremonial flame and two masonry lamps; the courtyard is still readable.
    if n>1:
        for s in(-1,1):brazier(s*2.8*sc,-3.8*sc,.12,.43*sc if n<4 else .62*sc)
    if n<3:hut(a-1.4*sc,-b+1.3*sc,2.1*sc+1,1.6*sc+1,1.4*sc+.7,.8*sc+.5,rm='thatch')
    if n>=3:
        for s in (-1,1):
            box('stone',(s*a*.82,b*.72,0),(1.6*sc,1.65*sc,2.2*sc+n*.33))
            pyramid(s*a*.82,b*.72,1.7*sc,1.7*sc,2.2*sc+n*.33,1.7*sc,.3*sc)
            banner(s*a*.65,b*.52,3.5*sc+n*.45,.8*sc,1.9*sc)
    if n>=5:
        for s in(-1,1):
            z=hi*.78;ball('bronze',s*2.5,3.9,z,.52,.55,.52);horn('bronze',s*2.5,3.9,z,s*1.1,1.,4.0 if n==6 else 2.2,.48)
    if n==6:
        flag(0,2.7,hi+2.3,2.5,1.8,1.25)
        # back apse is visibly a separate high sanctuary, not merely enlarged perimeter.
        drum(0,5.2,2.4,0,hi*.77,head=None,rows=3,batter=.05)
        dome(0,5.2,2.4,hi*.77,4.2,ribs=9,fin='bronze')

def small(level): layout(level)
def castle(size): layout(size+3)

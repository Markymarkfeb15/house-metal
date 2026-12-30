"""Stormrest — two monumental crossed stone dragons over the gate."""
from house_kit import *
import house_kit as H
NAME='Stormrest'
GATE=(0,8.8)
GATES=((0,3.8),(0,5.15),(0,6.7))

def tint():H.STYLE.update(stone=(1.22,.66,.48),trim=(.78,.45,.27),floor=(1.0,.75,.57))
def neck(s,sc,h,zoff,detail,finished=True):
    # Two neck-shaped towers are founded on opposite wings. Their curved central
    # shafts cross at distinct depths, like two interlaced ribbed masonry arches.
    N=25;nr=10;V=[];F=[];sp=[]
    def center(t):
        return np.array((s*(-6.7+11.5*t), (1.7+s*1.85-3.6*t)*sc, 1.0*sc+h*(t**.76)+zoff*math.sin(PI*t*.65)),float)*np.array((sc,1,1))
    for k in range(N+1):
        t=k/N;c=center(t);d=center(min(1,t+.002))-center(max(0,t-.002));d/=np.linalg.norm(d);u=np.cross(d,(0,1,0));u/=np.linalg.norm(u);v=np.cross(d,u)
        r=(1.85-.55*t)*sc
        for a in np.linspace(0,2*PI,nr,endpoint=False):V.append(tuple(c+r*math.cos(a)*u+1.12*r*math.sin(a)*v))
        p=c+u*r;sp.append(tuple(p))
    for k in range(N):
        for j in range(nr):F.append((k*nr+j,k*nr+(j+1)%nr,(k+1)*nr+(j+1)%nr,(k+1)*nr+j))
    F.extend([tuple(range(nr)),tuple(range(N*nr,(N+1)*nr))]);add('stone',V,F)
    # Scale-like bronze straps around the crossing shafts; dark bronze ridgeline.
    for k in range(2,N,3):
        c=center(k/N)
        for j in range(nr):
            p=np.array(V[k*nr+j]);q=np.array(V[k*nr+(j+1)%nr]);m=(p+q)/2
            rr=(p+q)/2-c;rr/=np.linalg.norm(rr);m+=rr*.10*sc
            box('bronze',(m[0],m[1],m[2]-.14*sc),(.39*sc,.42*sc,.36*sc))
        x,y,z=sp[k];horn('bronze',x,y,z,s*.32*sc,.20*sc,.95*sc,.20*sc)
    # Lit arrow slits along the outward-facing shaft.
    for k in range(3,N,4):
        c=center(k/N);w=(1.85-.55*k/N)*sc
        window(c[0],c[1]-w*1.10,c[2]-.46*sc,.42*sc,1.05*sc,-PI/2,'hearth')
    c=center(1)
    if finished:head(*c,sc,s)
    else:
        x,y,z=c;box('stone',(x,y,z-.18*sc),(3.0*sc,2.8*sc,.85*sc));box('bronze',(x,y,z+.65*sc),(3.2*sc,3.0*sc,.20*sc))

def head(x,y,z,sc,s):
    # Pair of angular heads: roof-brows, gilded horns, open flame mouths.
    box('stone',(x,y,z-.22*sc),(3.55*sc,3.3*sc,1.65*sc))
    box('roof',(x,y+.48*sc,z+1.32*sc),(3.75*sc,2.3*sc,.55*sc))
    V=[(x+a*sc,y+b*sc,z+c*sc) for a,b,c in ((-1.63,-.6,.46),(1.63,-.6,.46),(1.05,-3.1,.46),(-1.05,-3.1,.46),(-1.50,-.6,1.54),(1.50,-.6,1.54),(.92,-3.1,1.22),(-.92,-3.1,1.22))]
    add('trim',V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
    box('stone',(x,y-1.25*sc,z-.70*sc),(2.75*sc,2.0*sc,.42*sc))
    for j in(-1,1):
        ball('ember',x+j*1.54*sc,y-.92*sc,z+1.26*sc,.33*sc,.26*sc,.28*sc);ball('black',x+j*.52*sc,y-3.13*sc,z+.99*sc,.17*sc,.10*sc,.11*sc)
        horn('bronze',x+j*1.32*sc,y+.72*sc,z+1.55*sc,j*.85*sc,.4*sc,2.1*sc,.35*sc)
        spike(x+j*.85*sc,y-2.23*sc,z-.70*sc,.65*sc,.18*sc,'bone')
    flames(x,y-3.14*sc,z-.22*sc,.53*sc)
    add('fire',[(x-.34*sc,y-3.0*sc,z+.50*sc),(x+.34*sc,y-3.0*sc,z+.50*sc),(x,y-4.10*sc,z+.12*sc)],[(0,1,2)])
    lamp((x,y-3.35*sc,z+.45*sc),70*sc,(1,.26,.03))


def neck_works(s,sc,h,zoff,started=True):
    # Uncarved masonry shaft with flat work deck, distinct from the finished dragon.
    N=28;nr=12;V=[]
    def c(t):
        return np.array((s*(-6.7+11.5*t)*sc,(1.7+s*1.85-3.6*t)*sc,1.*sc+h*t**.76+zoff*math.sin(PI*t*.65)))
    for i in range(N+1):
        t=i/N;v=c(t);d=c(min(1,t+.002))-c(max(0,t-.002));d/=np.linalg.norm(d);u=np.cross(d,(0,1,0));u/=np.linalg.norm(u);w=np.cross(d,u);r=(1.85-.55*t)*sc
        for a in np.linspace(0,2*PI,nr,endpoint=False):V.append(tuple(v+r*(u*math.cos(a)+1.12*w*math.sin(a))))
    F=[(k*nr+j,k*nr+(j+1)%nr,(k+1)*nr+(j+1)%nr,(k+1)*nr+j) for k in range(N) for j in range(nr)]
    F.extend([tuple(range(nr)),tuple(range(N*nr,(N+1)*nr))]);add('stone',V,F)
    x,y,z=c(1);box('plank',(x,y,z-.05),(3.4*sc,3.*sc,.27))
    for u in (-1,1):
        for v in (-1,1):box('beam',(x+u*1.45*sc,y+v*1.26*sc,z+.2),(.17,.17,.8))
        box('plank',(x,y+u*1.26*sc,z+.72),(3*sc,.14,.14))
def phases(n):
    from house_small import fence,hut,logs,hay
    tint();a,b=((5.35,3.8),(7.45,5.15),(9.7,6.7),(13.15,8.6),(13.5,8.6))[n-1]
    P=rect(a,b)
    if n>=5:yard(P,.06,'grass')
    else:
        # An irregular lived-in yard only beneath the buildings, not a solid slab.
        # Different footprints allow the new building plans to be legible in silhouette.
        yard(rect(a*.42,b*.40,-a*.27,b*.14),.05,'grass')
        if n>=3:yard(rect(a*.23,b*.22,a*.45,-b*.2),.055,'grass')
    if n==1:
        fence(P,1.,gap=(0,),gate=1.)
        longhouse(-1.4,.85,5.6,3.8,.1,1.9,1.5,rot=PI/2,mat='stone',horns=False)
        hut(3.65,1.1,2.4,2.45,1.35,1.05,rm='thatch')
        hay(3.2,-1.7,.55);logs(-2.9,-2,.3);return
    if n==2:
        palisade(P,0,1.38,gap=(0,),gate=1.4)
        hall(3.3,2.3,5.9,4.0,.1,3.6,3.1,ww=.47,wh=1.4,butt=False)
        hut(-4.7,-1.1,3.1,4.0,2.45,1.65,PI/2,mat='stone',rm='roof')
        hut(4.55,-2.25,2.4,2.5,1.75,.85,rm='thatch');logs(-.4,-2.3,.4);return
    ring_wall(P,0,(2.7,3.4,4.2)[n-3],.75,gap=(0,),gate=1.8 if n==3 else 2.)
    if n==3:
        sqtower(-6.8,2.8,3.65,0,6.65,3.0,ban=1.8,fl=False)
        # Twin foundations, no curved neck is visible yet.
        for s in(-1,1):
            box('stone',(s*6.35,2.25,.08),(4.25,4.2,1.35))
            box('trim',(s*6.35,2.25,1.3),(3.7,3.7,.32))
            box('plank',(s*6.35,2.25,1.66),(2.9,.24,.28))
        hut(-6.7,-2.3,3.6,2.9,2.1,1.5,rm='thatch')
    elif n==4:
        hall(-5.2,2.3,7.2,5.4,.1,7.0,4.25,ww=.47,wh=1.5)
        neck_works(1,.91,14.0,1.2)
        # Eastern foot has only the rough first trunk; not a second full crossing.
        box('stone',(6.4,1.1,0),(4.15,4.,4.9));box('plank',(6.4,1.1,4.9),(4.4,4.1,.3))
        for x in [4.75,8.15]:
            box('beam',(x,1.1,0),(.28,.28,7.6))
            box('plank',(x,1.1,6.2),(.35,3.75,.30))
        longhouse(7.0,4.2,5.2,3.4,.1,3.75,2.25,mat='stone',horns=False)
    else:
        for s in(-1,1):hall(s*6.0,3.15,5.85,4.7,.1,7.0,2.8,ww=.45,wh=1.4)
        neck_works(1,1,22.5,1.8);neck_works(-1,.96,16.4,-1.6)
        arcade((-6.5,5.3),(5.5,5.3),0,4.4,4,1.05,lit=False)
    arch(0,-b+.13,0,2.4 if n==3 else 3.0,3.35,1.3,4.4,4.5,ring='trim',glow=False)


def layout(n):
    if n<6:return phases(n)
    from house_small import fence,hut
    tint()
    sc,a,b,h,zoff=((.39,5.6,3.55,4.7,.65),(.53,7.5,5.1,7.0,1.1),(.70,9.7,6.7,10.5,1.5),(.92,13.2,8.6,14.5,1.7),(1.0,13.5,8.6,19.0,2.05),(1.0,13.6,8.6,25.0,2.4))[n-1]
    P=rect(a,b);yard(P,.05,'grass' if n==1 else 'floor')
    if n==1:fence(P,1.0,gap=(0,),gate=1.0)
    else:ring_wall(P,0,(1.7,2.5,3.3,4.2,4.7)[n-2],.65 if n<4 else .90,gap=(0,),gate=1.2 if n<4 else 2.0)
    for s in(-1,1):
        # split halls are the shoulders supporting the great pair of towers
        hall(s*6.0*sc,2.8*sc,5.8*sc,4.9*sc,.10,h*.31,2.5*sc,ww=.40*sc,wh=1.25*sc,butt=n>3)
        neck(s,sc,h,zoff*s,n>=3)
        if n>3:
            for k in range(2):
                y=(2.0+2.1*k)*sc;box('stone',(s*7.5*sc,y,0),(1.4*sc,1.15*sc,h*.26));pyramid(s*7.5*sc,y,1.6*sc,1.45*sc,h*.26,1.6*sc,.18*sc)
        if n>=5:
            # secondary buttresses extend from the first hall to the slanted necks
            fly((s*9.0*sc,1.6*sc),(s*4.8*sc,.2*sc),h*.27,h*.52,.75*sc)
    arch(0,-b+.10,0,2.15*sc+.45,2.80*sc+.65,1.20*sc,4.8*sc,4.15*sc+.7,ring='bronze',glow=True,tooth=3)
    if n<3:hut(a-1.35,-b+1.3,2.1,1.8,1.3,1.0,rm='thatch')
    if n>2:
        for s in(-1,1):brazier(s*2.5*sc,-b*.7,.12,.50*sc);banner(s*4.4*sc,-b+.12,2.8*sc+n*.32,.85*sc,1.8*sc)
    if n==6:
        # A stone gallery bridges the shoulders behind the crossing necks.
        arcade((-5.4,4.8),(5.4,4.8),0,6.0,4,1.2)
        hall(0,5.4,11.2,2.5,6.0,8.8,2.1,ww=.5,wh=1.3,butt=False)
        flag(-6.0,4.0,h*.31+2.8,2.1,1.7,1.05)

def small(level):layout(level)
def castle(size):layout(size+3)

"""Birch Hollow — full and new moons: moonstone and slate domes joined by a bridge."""
from house_kit import *
import house_kit as H
NAME='Birch Hollow'
GATE=(0,8.8)
GATES=((0,3.8),(0,5.1),(0,6.65))

def tint():H.STYLE.update(stone=(1.40,1.36,1.29),trim=(1.14,1.11,1.08),floor=(1.17,1.19,1.15))

def moon_dome(cx,cy,r,z,h,mat,ribs,bright):
    # The domes are nearly spherical architectural globes, not pointed eggs.
    # Lower curve remains visible above the columned podium.
    P=[(r*math.cos(t),z+h*.5+h*.5*math.sin(t)) for t in np.linspace(-PI*.39,PI/2*.998,28)]
    lathe(mat,cx,cy,P,46,True)
    lathe('silver',cx,cy,[(P[0][0]*.94,z+.01),(P[0][0]*1.04,z+.16),(P[0][0]*1.04,z+.28),(P[0][0]*.98,z+.40)],32,False)
    if bright:
        # a modest number of silver meridian seams, leaving the moon round.
        for j in range(ribs):
            a=j*2*PI/ribs
            for p,q in zip(P,P[1:]):
                rr=(p[0]+q[0])*.5+.05
                box('silver',(cx+rr*math.cos(a),cy+rr*math.sin(a),min(p[1],q[1])),(.07,.08,max(.06,abs(q[1]-p[1]))),a)
        ball('silver',cx,cy,z+h+.08,.22,.22,.27)
    return z+h

def crescent_on_dark(cx,cy,z,r,h):
    # Wrapped luminous crescent on the front-right quadrant of the dark globe.
    # A broad sliver can still be read in the small campaign view.
    C=[];N=42;W=8
    for j in range(N+1):
        t=j/N;theta=-1.34+2.68*t
        zz=z+h*(.50+.42*math.sin(theta));xx=cx+r*(.70*math.cos(theta)+.10)
        w=r*(.034+.21*math.sin(PI*t))
        for k in range(W+1):
            # Subdivide across the band so the curved surface is not cut by a
            # long planar chord. The second skin is embedded in the masonry.
            x=xx+w*(k/W-.5)
            q=((x-cx)/r)**2+((zz-z-h*.5)/(h*.5))**2;y=cy-r*math.sqrt(max(.02,1-q))-.16
            C.append((x,y,zz))
    F=[(j*(W+1)+k,j*(W+1)+k+1,(j+1)*(W+1)+k+1,(j+1)*(W+1)+k) for j in range(N) for k in range(W)]
    add('ice',C,F)
    Q=[(x,y+.24,z0) for x,y,z0 in C]
    V=C+Q;M=len(C);edge=[j*(W+1) for j in range(N+1)]+[N*(W+1)+k for k in range(1,W+1)]+[j*(W+1)+W for j in range(N-1,-1,-1)]+[k for k in range(W-1,0,-1)]
    add('silver',V,[(a,b,b+M,a+M) for a,b in zip(edge,edge[1:]+edge[:1])])

def low_bastion(x,y,r,z,h,sc,bright):
    mat='stone' if bright else 'slate'
    lathe(mat,x,y,[(r*1.13,z),(r*1.06,z+(h-z)*.22),(r,z+(h-z)*.45),(r,h-.35),(r*1.05,h-.13),(r*1.05,h)],34)
    lathe('silver',x,y,[(r*1.01,z+(h-z)*.25),(r*1.055,z+(h-z)*.25+.09*sc),(r*1.055,z+(h-z)*.25+.17*sc),(r*1.01,z+(h-z)*.25+.26*sc)],34,False)
    for a in np.linspace(-PI*.93,-PI*.07,5):
        window(x+r*math.cos(a),y+r*math.sin(a),z+max(.2,(h-z)*.37),.40*sc,max(.60,(h-z)*.35),a,'hearth')
    # owner-colour pennants on both palaces; white/dark stone stays astronomical.
    if h-z>2.3:banner(x,y-r,h-.35,.78*sc,1.60*sc)

def elevated_gallery(p,q,z,r,sc,count=3):
    # The bridge is open beneath, and has a roofed centre and silver rail.
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.linalg.norm(d);a=math.atan2(d[1],d[0]);u=d/L;v=np.array((-u[1],u[0]));c=(p+q)/2
    bridge(tuple(p),tuple(q),z,n=count,t=1.40*sc,thick=.48*sc,foot=lambda x,y:2,rise=max(.45*sc,z*.56))
    for s in(-1,1):
        for k in range(9):
            m=p+d*k/8+s*v*.67*sc;box('silver',(m[0],m[1],z+.08),(.14*sc,.14*sc,.58*sc),a)
        m=c+s*v*.67*sc;box('silver',(m[0],m[1],z+.53*sc),(L,.20*sc,.12*sc),a)
    if z>2.5:
        longhouse(c[0],c[1],L*.43,1.7*sc,z+.1,z+1.40*sc,1.1*sc,a,mat='stone',horns=False,wins=2)


def bare_moon_base(x,y,r,h,bright=True):
    mat='stone' if bright else 'slate'
    lathe(mat,x,y,[(r*1.10,0),(r*1.04,h*.25),(r,h*.55),(r,h-.25),(r*1.04,h)],32)
    for a in np.linspace(-PI*.94,-PI*.06,5):window(x+r*math.cos(a),y+r*math.sin(a),h*.22,.42,max(.8,h*.29),a,'hearth')
def moon_rafters(cx,cy,r,z,h):
    P=[(r*math.cos(t),z+h*.5+h*.5*math.sin(t)) for t in np.linspace(-PI*.39,PI/2*.995,18)]
    for j in range(8):
        a=j*2*PI/8
        for p,q in zip(P,P[1:]):
            # plain timber hoops with short aligned planks
            rr=(p[0]+q[0])*.5
            box('beam',(cx+rr*math.cos(a),cy+rr*math.sin(a),min(p[1],q[1])),(.18,.18,max(.16,abs(q[1]-p[1])+.15)),a)
def phases(n):
    from house_small import fence,hut,patch,logs,hay
    tint();a,b=((5.45,3.8),(7.55,5.1),(9.55,6.65),(13.1,8.55),(13.45,8.6))[n-1]
    P=rect(a,b)
    if n>=5:yard(P,.06,'grass')
    else:
        # An irregular lived-in yard only beneath the buildings, not a solid slab.
        # Different footprints allow the new building plans to be legible in silhouette.
        yard(rect(a*.60,b*.60,-a*.18,b*.12),.05,'grass')
        if n>=2:yard(rect(a*.35,b*.38,a*.45,-b*.2),.055,'grass')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.05)
        hut(-1.6,1.45,5.85,3.4,1.95,1.6,mat='stone',rm='roof')
        hut(3.7,1.25,2.25,2.35,1.45,.95,rot=PI/2,mat='timber',rm='thatch')
        patch(-1.8,-1.8,2.9,1.7);logs(3.1,-1.6,.6);return
    if n==2:
        ring_wall(P,0,1.8,.59,gap=(0,),gate=1.45)
        hall(-3.5,1.9,6.6,4.6,.1,3.4,2.1,rot=PI/2,ww=.48,wh=1.4,butt=False)
        longhouse(3.25,2.0,6.6,3.85,.1,3.1,1.6,mat='stone',horns=False,rm='slate')
        hut(4.1,-2.2,3.3,2.55,1.9,1.2,rm='thatch');logs(-4.4,-2.4,PI/2);return
    ring_wall(P,0,(2.6,3.4,4.2)[n-3],.76,gap=(0,),gate=1.8 if n==3 else 2.)
    if n==3:
        sqtower(4.9,2.65,4.55,0,9.1,3.3,ban=1.8,fl=False)
        # Round foundations are not elevated globes. Cut stone only.
        for x,y,r in [(-5.85,-1.9,3.0),(5.7,.2,2.65)]:
            lathe('stone' if x<0 else 'slate',x,y,[(r,0),(r,1.15),(r-.45,1.15),(r-.45,.12)],26,False)
            yard(poly(26,r-.48,r-.48,x,y),.12,'sand')
        hut(5.6,3.9,3.6,2.6,1.9,1.3,rm='thatch')
    elif n==4:
        bare_moon_base(-4.5,1.0,4.4,8.1,True)
        # An open ring and half-built frame: there is no round moon roof yet.
        lathe('stone',-4.5,1.0,[(4.4,8.1),(4.45,9.),(3.95,9.),(3.95,8.15)],32,False)
        for a in np.linspace(0,2*PI,8,endpoint=False):
            x,y=-4.5+3.8*math.cos(a),1.0+3.8*math.sin(a);box('beam',(x,y,8.2),(.25,.25,3.10),a)
        bare_moon_base(5.1,-.3,3.75,4.2,False)
        for x in (2.15,8.0):box('beam',(x,-.3,4.2),(.25,.25,4.15));box('plank',(x,-.3,7.5),(.28,5.2,.24))
        hall(0,4.65,7.3,3.35,.1,4.35,2.65,ww=.46,wh=1.4,butt=False)
    else:
        # White globe partly closed in bare stone; dark one is an exposed hoop frame. No crescent or gilded bridge.
        l,r=-5.7,5.7;r1,r2=4.85,4.1;h1,h2=10.25,7.25
        bare_moon_base(l,.9,r1,h1,True);bare_moon_base(r,-.2,r2,h2,False)
        # A smaller plain dome without bright seams, no full moon finish.
        dome(l,.9,r1,h1,r1*1.75,0,mat='stone',fin='stone')
        moon_rafters(r,-.2,r2,h2,r2*2.1)
        bridge((l+r1*.86,.9),(r-r2*.82,-.2),4.5,n=1,t=1.6,thick=.52,foot=lambda x,y:1,rise=3.1)
        hall(0,-4.8,6.0,3.5,.15,4.7,2.75,ww=.45,wh=1.3,butt=False)
    arch(0,-b+.13,0,2.35 if n==3 else 3.,3.4,1.2,4.4,4.5,ring='trim',glow=False)


def layout(n):
    if n<6:return phases(n)
    from house_small import fence,hut
    tint()
    a,b,sc,rr,gap,h,hD=((5.5,3.6,.40,1.54,3.8,1.18,2.05),(7.65,5.1,.56,2.15,5.5,2.25,3.35),(9.55,6.6,.71,2.90,7.0,3.55,5.4),(13.1,8.5,.93,4.45,9.5,5.8,8.2),(13.45,8.6,1.0,4.95,11.2,7.8,11.7),(13.65,8.6,1.0,5.35,12.2,10.4,15.5))[n-1]
    P=rect(a,b);yard(P,.04,'grass' if n==1 else 'floor')
    if n==1:fence(P,1.05,gap=(0,),gate=1.05)
    else:ring_wall(P,0,(1.7,2.5,3.2,4.0,4.7)[n-2],.55 if n<4 else .9,gap=(0,),gate=1.4 if n<4 else 2.)
    # Full moon stands high and left, new moon slightly lower and in front right.
    xL,xR=-gap/2,gap/2;yL=.9*sc;yR=-.2*sc
    h1=h+(n-1)*.66+(.75 if n==1 else 0);h2=(h+(n-1)*.42)*.86;r1=rr;r2=rr*.88;hD=r1*1.97
    low_bastion(xL,yL,r1,0,h1,sc,True)
    low_bastion(xR,yR,r2,0,h2,sc,False)
    moon_dome(xL,yL,r1,h1,hD,'stone',9 if n>3 else 5,True)
    moon_dome(xR,yR,r2,h2,r2*1.97,'slate',0,False);crescent_on_dark(xR,yR,h2,r2,r2*1.97)
    elevated_gallery((xL+r1*.75,yL),(xR-r2*.75,yR),max(.45,h2*.78),rr,sc,1 if n<3 else 2)
    # Small roofed owner-colour house, ancillary chapel or library remains visible.
    if n==1:
        hut(a-1.25,-b+1.35,2.0,1.7,1.2,.95,rm='thatch')
        longhouse(-a+1.20,-b+1.15,2.1,1.55,.13,1.22,.95,mat='stone',horns=False)
    elif n==2:
        hut(a-1.50,-b+1.35,2.0,1.65,1.2,.95,rm='thatch')
        longhouse(0,-b*.62,2.75,1.8,.10,1.7,1.35,mat='stone',horns=False)
    else:
        hall(0,-b*.55,3.4*sc+1,2.6*sc,.13,2.25*sc+n*.40,1.5*sc,ww=.35*sc,wh=1.1*sc,butt=False)
    arch(0,-b+.1,0,1.5+1.0*sc,1.4+2.5*sc,1.0*sc,3.4*sc+.75,3.3*sc+1.1,glow=False)
    # Phase stones around a small courtyard pool, one light and one dark.
    if n>2:
        pool(0,-b*.34,1.15*sc,1.*sc,.09,rim='silver')
        for i in(-1,1):ball('silver' if i<0 else 'slate',i*2.0*sc,-b*.52,.55*sc,.45*sc,.45*sc,.45*sc)
    if n>=5:
        for s in(-1,1):
            x=s*a*.81;y=b*.83;rtower(x,y,1.45*sc,0,4.5*sc if n==5 else 6.2*sc,roof='cone',rh=2.8*sc,ban=1.9*sc)
    if n==6:
        # Two observatory balconies on the front, separate from the two moons.
        for x,y,r,z in((xL,yL,r1,h1),(xR,yR,r2,h2)):
            box('silver',(x,y-r*.99,z*.58),(r*.95,1.5,.24))
            for j in range(5):box('silver',(x+(j-2)*r*.20,y-r*1.14,z*.58+.20),(.12,.15,.66))
        flag(xL,yL,h1+hD+.65,2.1,1.65,1.0)

def small(level):layout(level)
def castle(size):layout(size+3)

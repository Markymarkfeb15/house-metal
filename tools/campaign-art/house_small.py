# The small beginnings of the regular castles: levels 1, 2 and 3 of each (HOUSE_CASTLES.md, "The climb"). Mark, Dec 28: "I need the lower level castles to
# look a lot less working their way up to those grand castles." So level 1 is a homestead behind a fence, level 2 a strong house with a low wall, level 3 a
# small keep; each already carries the one idea its grand castle is known for. n is the level. Level 4 on is in house_castles.py.
from house_kit import *
import house_kit as H
from house_castles import style
# where the street meets each one's gate, in castle units from the middle: to the right, to the front
GATES=dict(metalhold=((0,5.2),(0,8.2),(0,9.8)),redwater=((0,5.3),(0,7.6),(0,8.7)),windmere=((0,5.2),(0,7.9),(0,9.5)),southwatch=((6.7,.9),(9.1,0),(11.3,0)),breakwater=((0,4.7),(0,5.6),(0,6.7)),gloamwatch=((-3.2,4.2),(-5.2,5.8),(-6.5,7.1)))
def pick(n,*v):return v[n-1]
def fence(P,h=1.1,gap=(),gate=0,mat='beam'):
    # posts and two rails
    n=len(P)
    for k in range(n):
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float);L=np.linalg.norm(q-p);u=(q-p)/L;a=math.atan2(u[1],u[0]);S=[(0,L)] if k not in gap else [(0,L/2-gate),(L/2+gate,L)]
        for s,e in S:
            m=max(1,round((e-s)/1.7))
            for i in range(m+1):c=p+u*(s+(e-s)*i/m);box(mat,(c[0],c[1],-.1),(.26,.26,h+.25),a)
            c=p+u*(s+e)/2;[box(mat,(c[0],c[1],h*f),(e-s,.14,.17),a) for f in(.42,.84)]
def hut(x,y,w,d,h,rh,rot=0,mat='timber',rm='roof',z=0,door=True,over=.5):
    # one room: posts at the corners, a door in the long side that faces the front (or the gable end when it is turned)
    co,si=math.cos(rot),math.sin(rot);R=lambda a,b:(x+a*co-b*si,y+a*si+b*co);box(mat,(x,y,z-.1),(w,d,h+.1),rot)
    for i in(-1,1):
        for j in(-1,1):c=R(i*w/2,j*d/2);box('beam' if mat!='stone' else 'stone',(*c,z-.1),(.34,.34,h+.1),rot)
    gable(x,y,w,d,z+h,rh,rot,over,rm,mat);o=rot-PI/2
    if door:c=R(-w*.18,-d/2);window(*c,z,.9,min(1.9,h*.8),o,'ember');c=R(w*.25,-d/2);window(*c,z+h*.42,.5,.95,o)
    for s in(-1,1):c=R(s*w/2,0);window(*c,z+h*.42,.5,1.0,rot+(0 if s>0 else PI))
def hay(x,y,s=1):lathe('thatch',x,y,[(1.0*s,0),(1.08*s,.6*s),(.75*s,1.2*s),(.05,1.75*s)],12,False)
def logs(x,y,rot=0):
    for r,z in((3,0),(2,.42),(1,.84)):[box('log',(x-(k-(r-1)/2)*.46*math.sin(rot),y+(k-(r-1)/2)*.46*math.cos(rot),z),(2.1,.42,.4),rot,.05) for k in range(r)]
def patch(x,y,w,d,rot=0):
    # a kitchen garden
    box('earth',(x,y,-.1),(w,d,.2),rot);co,si=math.cos(rot),math.sin(rot)
    for i in range(int(d/.8)):
        for k in range(int(w/.7)):a=(k+.5)*.7-w/2;b=(i+.5)*.8-d/2;ball('ivy',x+a*co-b*si,y+a*si+b*co,.2,.24,.24,.22,6)
def shields(x0,x1,y,z,r=.6,step=1.45):
    for k in range(int((x1-x0)/step)+1):
        x=x0+k*step
        for mt,q,o in(('trim',r,0),('cloth',r*.82,.05),('gold',r*.24,.10)):add(mt,[(x+q*math.cos(2*PI*i/16),y-o,z+q*math.sin(2*PI*i/16)) for i in range(16)],[tuple(range(16))])
def turret(x,y,r,z,cap='dome',z0=-.1):
    lathe('stone',x,y,[(r*1.12,z0),(r,z0+1),(r*.96,z-.8),(r*1.15,z-.3),(r*1.15,z)],22);[window(x+r*.98*math.cos(a),y+r*.98*math.sin(a),z-2.1,.38,1.2,a) for a in(-1.57,-.3)];dome(x,y,r*1.05,z+.15,r*1.3,8,onion=.12) if cap=='dome' else cone(x,y,r*1.1,z,cap,8)
def sail(x,y,q,w,h):
    # a yard and its sail, bellied by the wind
    box('beam',(x,y,q),(w,.26,.26));m=8;V=[]
    for j in range(6):
        for i in range(m+1):u=i/m-.5;V.append((x+u*w*.94,y-.15-.6*math.sin(j/5*PI)*math.cos(u*PI),q-h*j/5))
    add('cloth',V,[(j*(m+1)+i,(j+1)*(m+1)+i,(j+1)*(m+1)+i+1,j*(m+1)+i+1) for j in range(5) for i in range(m)]);add('gold',[(x-.42,y-.85,q-h*.5),(x,y-.85,q-h*.5-.55),(x+.42,y-.85,q-h*.5),(x,y-.85,q-h*.5+.55)],[(0,1,2,3)])

def metalhold(n):
    # one squat tower strapped with iron, and a stone bear at the gate from the first day
    style((.70,.78,.92),(.50,.55,.64),(.72,.76,.84));a,b=pick(n,(6.0,4.6),(7.6,5.7),(9.2,6.8))
    if n==1:
        palisade(rect(a,b),-.1,1.5,gap=(0,),gate=1.4);sqtower(-1.4,1.0,4.4,-.1,4.9,2.9,True,2.0,band='iron',win=False);window(-1.4,-1.2,0,1.1,2.0,-PI/2,'ember');window(.8,1.0,2.9,.42,1.2,0)
        hut(3.4,1.6,2.8,3.6,1.9,1.3,PI/2,rm='thatch');bear(2.1,-b-.6,-.1,.55);logs(-4.4,-2.6,.2);hay(4.2,-2.4,.8);return
    m=pick(n,0,1.3,1.8);moat(rect(a+m,b+m),m);slab(rect(a+.4,b+.4),-.4,.5,out=1.02,top='floor');Z=.5;oz=Z+pick(n,0,2.2,3.2);ring_wall(rect(a,b),Z-.3,oz,.9,gap=(0,),gate=pick(n,0,1.5,2.4));ramp('plank',(0,-b-m-.8,.35),(0,-b-.5,Z+.05),2.1,.15)
    for i in(-1,1):
        for j in(-1,1):sqtower(i*a,j*b,pick(n,0,1.7,2.4),Z-.9,oz+pick(n,0,.9,1.8),0,band='iron',win=False,spikes=n>2)
        bear(i*pick(n,0,2.6,3.0),-b-m-.8,-.1,pick(n,0,.6,.85)) if n>2 or i>0 else None
    if n==2:
        [box('iron',(i*1.5,-b,Z),(.6,1.2,3.4)) for i in(-1,1)];box('iron',(0,-b,Z+3.0),(3.6,.6,.5));banner(0,-b-.35,Z+3.1,1.1,1.1)
        hut(2.5,1.4,6.6,3.7,2.6,2.2,z=Z);sqtower(-3.8,1.6,4.2,Z,Z+6.6,3.6,True,2.4,band='iron');logs(5.0,-3.4,.1)
    else:
        arch(0,-b-.2,Z,2.0,2.9,1.2,2.8,4.4,ring='iron');hall(1.8,1.2,8.6,4.6,Z,Z+4.0,3.4,ww=.5,wh=1.5);sqtower(-4.6,2.2,4.5,Z,Z+9.6,4.8,True,3.2,band='iron')
def redwater(n):
    # pale halls with stepped gables, side by side: one, then two, then three
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4))
    def hl(x,w,y,d,z,h,z0):
        box('stone',(x,y,z0-.1),(w,d,z+.1));gable(x,y,d,w,z0+z,h,PI/2,.1);stepgable(x,y,d+.3,w,z0+z,h,PI/2,4,.5);f=y-d/2
        for q in np.arange(2.3 if z<4 else 2.5,z-1,2.6):[window(x+k*w*.24,f,z0+q,.42,1.5,-PI/2) for k in(-1,1)]
        window(x,f-.26,z0+z+.5,.6,h*.5,-PI/2);x>0 and [window(x+w/2,y+k*1.8,z0+z-1.9,.42,1.3,0) for k in(-1,0,1)]
    if n==1:
        hl(-.6,4.0,1.0,6.4,2.7,2.4,0);window(-.6,-2.2,0,1.0,1.9,-PI/2,'ember');P=rect(5.6,4.8);palisade(P,-.1,1.2,gap=(0,),gate=1.3);shields(-4.9,-1.9,-5.15,.75,.5,1.15);shields(2.0,5.0,-5.15,.75,.5,1.15);pool(3.6,.4,1.5,2.1,0,water='ice');hut(-4.0,2.6,1.9,2.6,1.4,.9,PI/2,rm='thatch',door=False);logs(3.6,3.4,.1);flag(-.6,-2.2,5.6,1.6,1.4,.8);return
    a,b,m=pick(n,0,(7.2,5.3,1.0),(9.0,6.0,1.4));moat(rect(a+m,b+m),m,water='ice');slab(rect(a+.3,b+.3),-.3,.5,out=1.02,top='floor');wz=pick(n,0,2.3,3.6);ring_wall(rect(a,b),.3,wz,.8,gap=(0,),gate=1.3);z=wz*.62;[shields(*r,-b-.5,z,.6,1.3) for r in((-a+.9,-1.9),(2.3,a-.7))];ramp('plank',(0,-b-m-.8,.3),(0,-b-.4,.55),2.0,.15)
    if n==2:[box('beam',(i*1.35,-b,.3),(.45,.9,3.3)) for i in(-1,1)];box('beam',(0,-b,3.4),(3.4,.6,.4));hl(-2.5,4.2,1.0,7.2,4.6,3.0,.5);hl(1.7,3.6,1.0,6.0,2.9,2.5,.5);window(-2.5,-2.6,.5,1.1,2.1,-PI/2,'ember');hut(5.4,2.4,2.1,3.6,1.8,1.2,PI/2,rm='thatch',z=.5,door=False);flag(-2.5,-2.6,8.9,1.8,1.6,.9)
    else:
        arch(0,-b-.2,.5,2.0,2.9,1.2,3.4,4.0);gable(0,-b-.2,1.2,3.4,4.5,2.2,PI/2,.1)
        for x,w,z,h in((-2.3,4.6,6.8,4.0),(2.4,4.4,5.0,3.5)):hl(x,w,1.2,7.6,z,h,.5)
        for x,y,r,z in((-8.7,-5.7,1.15,5.0),(8.7,-5.7,1.15,5.0),(-7.2,4.0,1.6,8.6)):rtower(x,y,r,.3,z,rh=r*3.6,fl=y>0,ban=0 if y<0 else 2)
def windmere(n):
    # one golden dome on a step of honey stone
    style((1.42,1.12,.68),(1.5,1.22,.80),(1.35,1.1,.72))
    def dm(y,r,z,h,s=1):
        lathe('stone',0,y,[(r*1.03,z-.1),(r*1.03,z+h-.5),(r*1.1,z+h-.3),(r*1.1,z+h)],30);[window(r*1.03*math.cos(a),y+r*1.03*math.sin(a),z+.5,.42*s,h*.55,a) for a in(-2.7,-2.2,-.94,-.44,.1)];dome(0,y,r,z+h+.1,r*1.08,12)
        f=y-r*1.03;box('stone',(0,f-.1,z),(r*.95,.7,h+.3));window(0,f-.46,z,r*.45,h*.72,-PI/2,'ember');disc('gild',0,f-.55,z+h+.5,r*.24,rays=12,rm='gild')
    if n==1:
        slab(rect(4.0,3.6,0,.6),-.1,.7,out=1.05,top='floor');dm(.9,2.3,.7,2.3);P=rect(5.8,4.8);[box('stone',c,s) for c,s in(((-3.6,-4.8,-.1),(4.4,.5,1.2)),((3.6,-4.8,-.1),(4.4,.5,1.2)),((-5.8,0,-.1),(.6,10.0,1.3)),((5.8,0,-.1),(.6,10.0,1.3)),((0,4.8,-.1),(12,.5,1.2)))]
        [box('trim',(s*1.4,-4.8,-.1),(.7,.7,1.7)) for s in(-1,1)];patch(-4.0,-2.6,2.2,2.6);hut(4.4,2.8,1.8,2.6,1.5,.9,PI/2,'plaster','thatch',door=False);banner(-1.4,-2.02,2.5,.6,1.1);return
    if n==2:
        slab(rect(7.6,5.8),-.1,1.4,out=1.03,top='floor');stairs([(0,-7.6,0),(0,-5.4,1.4)],3.0);[arcade(p,(q,-5.4),1.4,2.1,2) for p,q in(((-7.2,-5.4),-2.4),((2.4,-5.4),7.2))];dm(1.4,3.0,1.4,3.0,1.1);turret(-6.4,4.4,1.15,5.6);hut(5.4,3.0,2.6,3.4,2.0,1.1,PI/2,'plaster','thatch',z=1.4,door=False);[brazier(s*2.0,-7.4,0,.45) for s in(-1,1)];return
    slab(rect(9.4,6.8),-.1,2.4,out=1.03,top='floor');stairs([(0,-9.2,0),(0,-6.4,2.4)],3.6);[arcade(p,(q,-6.4),2.4,2.5,3) for p,q in(((-9.0,-6.4),-2.5),((2.5,-6.4),9.0))];arcade((8.95,-6.75),(8.95,6.4),2.4,2.56,6);box('stone',(0,1.8,2.2),(9.2,8.4,1.5));stairs([(0,-4.6,2.4),(0,-2.2,3.7)],2.6);dm(1.8,3.5,3.7,3.4,1.2)
    for s in(-1,1):turret(s*8.2,5.4,1.35,8.4);brazier(s*2.5,-8.8,0,.5)
def southwatch(n):
    # one longhouse with crossed gables and a fire that never goes out
    style((.98,.88,.72),(.8,.7,.55),(.72,.62,.46))
    def fire(x,y,s):
        for k in range(7):a=k*.9;horn('log',x+1.0*s*math.cos(a),y+1.0*s*math.sin(a),0,-.9*s*math.cos(a),-.9*s*math.sin(a),1.9*s,.18*s,.5)
        flames(x,y,.15,.8*s);lamp((x,y-.8,2.2*s),120*s)
    if n==1:fence(poly(9,6.8,5.2),1.2,gap=(2,),gate=1.2);longhouse(-.6,1.4,6.8,3.6,-.1,1.9,2.6,wins=3);window(-.6,-.4,0,1.0,1.6,-PI/2,'ember');fire(2.6,-2.6,.65);logs(-4.2,-2.0,.5);hay(-2.0,-3.2,.8);flag(-4.2,1.4,5.2,1.8,1.5,.9);return
    P=pick(n,0,poly(12,8.2,6.3),poly(12,10.4,7.7));f=min(p[1] for p in P);slab([(x*.94,y*.94) for x,y in P],-.1,.3,'earth',1.06,'earth');palisade(P,-.1,pick(n,0,2.2,3.0),gap=(0,),gate=pick(n,0,1.5,1.8))
    for s in(-1,1):g=pick(n,0,1.7,2.1);lathe('log',s*g,f,[(.42,0),(.36,pick(n,0,3.8,5.2))],10);horn('bone',s*g,f,pick(n,0,3.7,5.0),s*.8,-.4,1.6,.26,.9)
    if n==2:longhouse(-.4,1.9,8.8,4.4,.2,2.8,3.4,wins=4);window(-.4,-.3,.3,1.1,2.0,-PI/2,'ember');hut(5.2,-1.8,2.8,2.4,1.6,1.4,PI/2,rm='thatch',z=.2);fire(-.6,-3.4,.75);hay(-5.2,-2.4,.8);logs(-3.2,-3.6,.2);flag(-5.0,1.9,7.2,2,1.6,.9);porch(8.1,0,0,'timber',2.2,3.0);return
    slab(rect(6.4,3.4,.4,2.4),.2,1.7,out=1.06,top='floor');stairs([(0,-3.0,.3),(0,-1.0,1.7)],2.4);longhouse(.4,2.4,10.6,5.0,1.7,4.7,4.1,wins=5);longhouse(-6.4,-2.8,3.6,2.4,.3,2.2,2.4,rot=PI/2);hut(6.6,-2.4,2.8,2.6,1.7,1.5,PI/2,rm='thatch',z=.2);fire(0,-4.6,.85);flag(-4.9,2.4,10.0,2.2,1.8,1.0);porch(10.3,0,0,'timber',2.6,3.8)
HULL=[(-12.4,-4.6),(-6,-6.4),(5,-6.4),(10.6,-4.0),(14.4,0),(10.6,4.0),(5,6.4),(-6,6.4),(-12.4,4.6)]
def breakwater(n):
    # a ship caught in the ice: first of wood, then with a house of stone on its stern, then of stone altogether
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));k=pick(n,.48,.60,.75);z=pick(n,2.0,2.6,3.7);mt=pick(n,'timber','timber','stone');h=[(x*k,y*k*pick(n,.86,.9,.95)) for x,y in HULL];tip=h[4][0]
    P=[(x*1.16+.3*math.sin(i*3),y*1.45) for i,(x,y) in enumerate(h)];moat(P,1,water='ice') if n>1 else (yard(P,.02,'ice'),[box('ice',(P[i][0],P[i][1],-.1),(1.5,1.0,.5+.25*math.sin(i*5)),i*1.7,.15) for i in range(9)],[box('ice',((P[i][0]+P[i-1][0])/2,(P[i][1]+P[i-1][1])/2,-.1),(1.7,.9,.35),i*.9,.12) for i in range(9)])
    m=len(h);up=lambda x:pick(n,1.5,1.9,1.9) if x>tip-.1 else (.7 if x<h[0][0]+.1 else 0);V=[(x*.84-.3,y*.68,-.2) for x,y in h]+[(x+(.8 if x>tip-.1 else 0),y,z+up(x)) for x,y in h];add(mt,V,[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)],[[(0,0),(6,0),(6,z),(0,z)]]*m);yard([(x*.97,y*.97) for x,y in h],z-.15,'plank' if n<3 else 'floor')
    for i in range(m):
        p,q=np.array(V[m+i]),np.array(V[m+(i+1)%m]);d=q-p;r=math.atan2(d[1],d[0]);L=np.linalg.norm(d);N=max(2,int(L/.9))
        for j in range(N):
            c=p+d*(j+.5)/N;box(mt if n>2 else 'beam',(c[0],c[1],c[2]-.25),(L/N*1.04,.42,.5 if n<3 else .65),r)
            if n>2 and j%2==0:box(mt,(c[0],c[1],c[2]+.35),(L/N*.7,.42,.5),r)
        for f in((.35,.68) if n<3 else (.55,)):c=(p+q)/2;s=.84+.16*f;box('beam' if n<3 else 'trim',(c[0]*s-.3*(1-f),c[1]*(.68+.32*f),z*f),(L*s,.2,.2),r)
    horn('gold' if n>1 else 'beam',tip+.7,0,z+pick(n,1.2,1.6,1.7),1.2,0,pick(n,1.5,1.9,2.2),pick(n,.3,.36,.42),.8);y0=min(y for x,y in h);ramp('plank',(0,y0-2.0,.2),(0,y0*.94,z*pick(n,1,1,.42)),1.6,-.1)
    q=pick(n,6.4,9.0,12.6);lathe('log',.9,0,[(pick(n,.26,.3,.42),z-.3),(pick(n,.16,.18,.24),z+q)],8);sail(.9,-.3,z+q-.7,pick(n,4.2,5.8,7.6),pick(n,2.9,4.0,5.2));flag(.9,0,z+q-.2,1.4,1.4,.8)
    if n<3:
        shields(-4.2*k*1.6,-1.4,y0-.12,z-.35,.45,1.05);shields(1.6,4.6*k*1.4,y0-.12,z-.35,.45,1.05);x=h[0][0]+pick(n,1.8,2.7)
        if n==1:hut(x,0,2.4,2.9,1.3,1.2,0,z=z-.1,door=False)
        else:hall(x,0,3.8,4.6,z-.3,z+2.3,2.2,butt=False,ww=.42,wh=1.2);stepgable(x,0,3.9,4.6,z+2.3,2.2,0,4,.45);hut(4.6,.6,2.4,2.0,1.1,.9,0,z=z-.1,rm='thatch',door=False)
        return
    arch(0,y0+.1,1.3,1.8,2.4,1.0,2.6,3.2);[window(x,y0*.86-.08,z*.5,.42,.9,-PI/2) for x in(-6,-4,-2.4,2.4,4)];lathe('stone',.9,0,[(1.3,z-.3),(1.1,z+1.2),(.8,z+1.5)],16);x=-6.6;hall(x,0,4.6,5.4,z-.3,z+3.4,2.9,ww=.46,wh=1.4);stepgable(x,0,4.7,5.4,z+3.4,2.9,0,4,.5);hut(5.2,.4,2.6,2.2,1.3,1.1,0,'stone',z=z-.1,door=False)
def gloamwatch(n):
    # two houses on either side of a crack in the ground, and one way across
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));k=pick(n,.46,.58,.72);w=pick(n,1.5,1.9,2.6);D=8.4*k+.6;yard([(-w,-D),(w*.9,-D-.2),(w*.6,D),(-w*1.2,D)],.03,'black');[box('rubble',(s*w*(1.05+.1*math.sin(i*4)),v,-.2),(.75,.7,.55+.25*math.sin(i*9)),i) for i,v in enumerate(np.linspace(-D+.4,D-.4,pick(n,6,8,10))) for s in(-1,1)]
    A=[(-14.2*k,-6.6*k),(-9*k,-8.8*k),(-w-.7,-7.8*k),(-w-1.1,8.4*k),(-13.4*k,7.4*k)];B=[(w+.7,-7.8*k),(9*k,-9*k),(14.2*k,-5.6*k),(13*k,7.8*k),(w+.4,8.4*k)]
    def spire(x,y,r,z,h):lathe('stone',x,y,[(r*1.3,-.1),(r*1.05,1.6),(r*.95,z-.9),(r*1.25,z-.4),(r*1.25,z)],8);cone(x,y,r*1.1,z,h,8);[window(x+r*.95*math.cos(a),y+r*.95*math.sin(a),z-2.4,.28,1.3,a) for a in(-1.57,-.4)]
    def house(x,y,a,b,z,h,rot):box('stone',(x,y,-.1),(a,b,z+.1));gable(x,y,b if rot else a,a if rot else b,z,h,rot,.35);[window(x+s*a*.22,y-b/2,z*.38,.42,z*.45,-PI/2) for s in(-1,1)]
    if n==1:
        fence(A,1.1,gap=(1,),gate=.9,mat='log');fence(B,1.1,mat='log');house(-4.0,.8,2.6,3.4,2.5,2.9,PI/2);spire(-2.5,-.6,.62,4.8,3.4);house(4.2,.8,3.4,2.6,2.1,2.4,0);flag(4.2,.8,4.6,1.7,1.4,.8);box('plank',(0,-1.0,.55),(4.0,1.0,.16));[box('beam',(s*1.8,-1.0+j*.5,.0),(.16,.16,1.5)) for s in(-1,1) for j in(-1,1)];logs(-4.6,-2.4,.1);hay(4.6,-2.4,.7);return
    wz=pick(n,0,1.8,3.3)
    for Q in(A,B):
        yard(Q,.12);m=len(Q)
        for i in range(m):p,q=Q[i],Q[(i+1)%m];wall(p,q,0,wz,.8,slits=False);n>2 and (lathe('stone',p[0],p[1],[(1.1,-.1),(.9,1.6),(.85,wz+1.0),(1.0,wz+1.3)],8),cone(p[0],p[1],.95,wz+1.3,2.4,8))
    if n==2:
        house(-5.2,1.0,3.2,4.6,3.6,3.7,PI/2);spire(-3.4,-1.0,.75,7.2,4.4);house(5.0,1.2,3.8,3.2,2.8,3.2,0);flag(-3.4,-1.0,11.8,1.8,1.6,.9)
        box('plank',(-.1,-1.4,3.0),(6.4,1.3,.2));[box('beam',(-.1,-1.4+j*.62,3.7),(6.4,.12,.14)) for j in(-1,1)];[box('beam',(s,-1.4+j*.62,-.1 if abs(s)>2 else 3.1),(.18,.18,3.9 if abs(s)>2 else .7)) for s in(-2.9,-1,1,2.7) for j in(-1,1)];hut(5.2,-2.4,2.0,1.7,1.4,1.0,0,'stone','thatch')
    else:
        house(-6.4,1.0,3.8,5.6,5.2,4.8,PI/2);spire(-4.3,-1.2,.9,10.4,5.4);house(6.2,1.4,4.4,4.2,4.2,4.2,0);spire(7.9,3.4,1.1,11.2,6.0);flag(7.9,3.4,17.3,2.2,1.9,1.1);bridge((-3.9,-1.2),(3.8,-.8),4.6,1,1.7,.9,foot=lambda x,y:0,rise=2.0);[box('stone',(-.1+u,-1.0+u*.05+j*.75,4.6),(.45,.25,.8),.05) for u in np.linspace(-3.2,3.2,7) for j in(-1,1)]
    x=-9*k;y=-8.6*k;arch(x,y-.1,0,1.5,min(wz+.2,3.2),1.1,2.6,wz+1.0,glow=False);add('black',[(x-.7,y+.4,0),(x+.7,y+.4,0),(x+.7,y+.4,min(wz,3)),(x-.7,y+.4,min(wz,3))],[(0,1,2,3)])

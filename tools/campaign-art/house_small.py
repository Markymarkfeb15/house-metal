# The small beginnings of the regular castles: levels 1, 2 and 3 of each (HOUSE_CASTLES.md, "The climb"). Mark, Dec 28: "I need the lower level castles to
# look a lot less working their way up to those grand castles." So level 1 is a homestead behind a fence, level 2 a strong house with a low wall, level 3 a
# small keep; each already carries the one idea its grand castle is known for. n is the level. Level 4 on is in house_castles.py.
from house_kit import *
import house_kit as H
from house_castles import style
# where the street meets each one's gate, in castle units from the middle: to the right, to the front
GATES=dict(metalhold=((0,5.2),(0,8.2),(0,9.8)),redwater=((0,5.3),(0,7.6),(0,8.7)),windmere=((0,5.2),(0,7.9),(0,9.5)),southwatch=((6.7,.9),(9.1,0),(11.3,0)),breakwater=((0,4.7),(0,5.6),(0,6.7)),gloamwatch=((-3.2,4.2),(-5.2,5.8),(-6.5,7.1)),oakford=((0,5),(0,8.4),(0,8.6)),ashenbank=((0,4.6),(0,5.7),(0,7)),highmere=((6.2,.9),(8.7,-.4),(10.4,-.4)),thornwall=((0,4.6),(0,6),(0,6.9)),stormhaven=((0,3.6),(0,5.1),(0,6.2)),kingsrest=((0,4.7),(0,6.1),(0,7.5)),gullwatch=((0,4.8),(0,5.4),(0,7.4)),elderwood=((0,4.4),(0,5.8),(0,7.1)),crowfield=((5.8,1.4),(9,1.6),(11,0)),stonehold=((0,4.4),(0,6.4),(0,8.2)),charhold=((0,4.4),(0,5.7),(0,7.3)),ashenhold=((0,3.6),(0,5),(0,6.9)),northgale=((0,4.1),(0,5.2),(0,6.9)),coldwater=((0,4.7),(0,6),(0,7.8)),vesperhold=((0,4.6),(0,6.4),(0,8.4)),pinebarrow=((0,5.1),(0,6.6),(0,8.7)),barleydale=((0,4.8),(0,6.9),(0,7.8)))
POSTS=set()
def post(p,z0,z1,t,mat='stone'):
    k=(round(float(p[0]),2),round(float(p[1]),2))
    if k in POSTS:return
    POSTS.add(k);box(mat,(p[0],p[1],z0),(t*1.16,t*1.16,z1-z0+.07),0);box('trim',(p[0],p[1],z1+.07),(t*1.3,t*1.3,.14))
def ring_wall(P,z0,z1,t=1.0,gap=(),ban=(),mat='stone',gate=0):
    # like the kit's, with a post at each corner, since these small walls have few towers there
    H.ring_wall(P,z0,z1,t,gap,ban,mat,gate);[post(p,z0,z1,t,mat) for p in P]
def wall(p,q,z0,z1,t=.9,**k):H.wall(p,q,z0,z1,t,**k);post(p,z0,z1,t);post(q,z0,z1,t)
def pick(n,*v):return v[n-1]
def fence(P,h=1.1,gap=(),gate=0,mat='beam'):
    # posts and two rails
    n=len(P)
    for k in range(n):
        if k in gap and gate>50:continue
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
def oakford(n):
    # a smithy: forge, chimney and anvil first, the square tower after
    style((.70,.78,.92),(.50,.55,.64),(.62,.60,.60));a,b=pick(n,(5.6,4.8),(7.0,6.2),(8.2,7.2))
    if n==1:
        fence(rect(a,b),1.1,gap=(0,),gate=1.5);hut(-1.2,1.2,5.0,3.6,2.4,2.2,mat='stone',door=False);window(-2.0,-.6,0,1.7,1.9,-PI/2,'ember');window(.4,-.6,1.0,.5,1.0,-PI/2);chimney(1.9,2.4,.62,5.4,40);anvil(1.9,-2.6,-.1,.55);lamp((-2,-1.6,1.4),60,(1,.4,.12));logs(-4.0,-2.6,.2);hut(4.2,.8,1.8,2.4,1.5,1.0,PI/2,rm='thatch',door=False);flag(-3.7,1.2,4.7,1.5,1.4,.8);return
    yard(rect(a,b),.12);wz=pick(n,0,2.1,3.3);ring_wall(rect(a,b),0,wz,.9,gap=(0,),gate=pick(n,0,1.5,2.2));[sqtower(i*a,j*b,pick(n,0,1.6,2.2),-.1,wz+pick(n,0,.8,1.6),0,band='iron',win=False) for i in(-1,1) for j in(-1,1)]
    if n==2:
        [box('iron',(i*1.5,-b,0),(.6,1.1,3.2)) for i in(-1,1)];box('iron',(0,-b,2.9),(3.6,.6,.5));anvil(3.2,-b-1.6,-.1,.65);sqtower(-3.2,2.4,4.4,0,5.6,0,ban=2.2,band='iron');flag(-3.2,2.4,5.6);hut(2.9,2.6,6.0,3.6,2.5,2.2,mat='stone',door=False);window(1.8,.8,0,1.7,2.0,-PI/2,'ember');lamp((1.8,-.2,1.4),60,(1,.4,.12));chimney(5.6,4.6,.75,7.4,50);logs(5.0,-3.8,.1)
    else:
        arch(0,-b-.2,0,2.0,2.9,1.2,2.8,4.3,ring='iron');anvil(3.9,-b-1.8,-.1,.8);sqtower(-3.4,2.6,4.8,0,7.2,4.0,True,2.4,band='iron');hall(3.6,3.6,6.4,3.8,0,3.4,2.7,ww=.5,wh=1.4);chimney(6.2,5.8,.8,8.6,60);x,y=4.0,-1.8
        for s in(-1,1):box('iron',(x+s,y,0),(.36,.36,3.6))
        box('iron',(x,y,3.4),(2.7,.5,.5));box('iron',(x,y,1.6),(1.0,.8,1.2));box('stone',(x,y,0),(1.4,1.2,.7));box('lava',(x,y,.7),(1.0,.8,.2));lamp((x,y-1,1.8),50,(1,.4,.12))
def ashenbank(n):
    # it begins with a gate: one, then a stronger one, then a second behind it
    style((.70,.78,.92),(.50,.55,.64),(.66,.70,.78));k=pick(n,.46,.58,.71);P=[(-13.6*k,-7.9*k),(13.6*k,-7.9*k),(9.2*k,8.4*k),(-9.2*k,8.4*k)]
    def gate_(y,t,z,rh,hw,top):
        for s in(-1,1):sqtower(s*(t*.6+hw),y,t,-.1,z,rh,False,z*.28,band='iron',win=False,spikes=n>2)
        arch(0,y-.2,0,hw*1.5,top*.72,1.1,hw*2,top,ring='iron');[spike(-hw*.6+u*hw*.3,y-.2,top,.8,.09,'iron') for u in range(5)]
    y=P[0][1]
    if n==1:palisade(P,-.1,1.5,gap=(0,),gate=2.9);gate_(y,1.7,3.9,1.9,.95,2.7);hut(-1.6,1.6,4.6,3.0,2.0,1.7);hay(3.6,.4,.8);logs(-4.0,-1.4,.2);flag(-3.9,1.6,3.8,1.6,1.4,.8);return
    yard(P,.12);wz=pick(n,0,2.0,2.9)
    for i in range(1,4):wall(P[i],P[(i+1)%4],0,wz,.9)
    w=pick(n,3.4,3.6,3.7);[wall(*q,0,wz,.9) for q in((P[0],(-w,y)),((w,y),P[1]))];gate_(y,pick(n,0,2.2,2.3),pick(n,0,5.0,5.2),pick(n,0,2.4,2.4),1.1,pick(n,0,3.3,3.4))
    if n==2:hut(0,2.4,7.4,3.8,2.6,2.3,z=.1);hut(-5.2,-.8,2.2,2.6,1.6,1.1,PI/2,rm='thatch',door=False);logs(5.0,-1.0,.1);flag(3.6,2.4,5.2,1.8,1.6,.9)
    else:
        for s in(-1,1):sqtower(s*P[1][0],y,1.9,-.1,4.2,0,band='iron',win=False)
        y2=1.2;[wall(*q,0,4.6,1.0) for q in(((-7.4,y2),(-3.8,y2)),((3.8,y2),(7.4,y2)))];gate_(y2,2.7,8.6,3.6,1.25,5.2);hall(0,4.2,7.4,2.8,0,4.2,2.6,ww=.45,wh=1.4)
def highmere(n):
    # a round tower and the tents of the knights who came to it
    style((1.28,.98,.74),(1.12,.80,.58),(1.05,.88,.68))
    if n==1:fence(poly(9,6.2,5.0),1.1,gap=(2,),gate=1.2);rtower(-1.2,1.4,1.75,-.1,5.2,rh=3.8,fl=True,ban=1.8);window(-1.2,-.6,0,1.0,1.9,-PI/2,'ember');tent(2.4,-1.8,1.15,2.9);tent(-3.4,-2.2,.95,2.4);hut(2.6,2.2,2.6,2.0,1.6,1.1,-.5,rm='thatch',door=False);return
    P=pick(n,0,poly(9,7.6,5.9,0,.4),poly(10,9.2,6.9,0,.7));yard(P,.12);wz=pick(n,0,2.0,3.3);ring_wall(P,0,wz,.8,gap=(0,),gate=pick(n,0,1.3,1.9));y=P[0][1];porch(pick(n,0,7.5,9.1),.4,0,w=2.2,hh=pick(n,0,3.0,3.8))
    if n==2:[(lathe('stone',s*1.6,y,[(.7,-.1),(.6,3.0),(.75,3.3)],14),cone(s*1.6,y,.7,3.3,1.5,14)) for s in(-1,1)];drum(-.8,1.6,2.5,0,6.0,rows=1,batter=.14);cone(-.8,1.6,2.4,6.4,4.2);flag(-.8,1.6,11.2);window(-.8,-1.1,0,1.1,2.0,-PI/2,'ember');hut(4.0,1.4,3.6,2.6,2.0,1.6,-.7);tent(3.4,-2.9,1.1,2.8);tent(-4.6,-1.8,1.0,2.6)
    else:
        arch(0,y,0,2.0,3.0,1.2,2.8,4.4);[rtower(x,q,1.05,-.1,4.8,rh=2.9) for x,q in(P[0],P[1])];drum(0,2.0,3.1,0,7.6,rows=2,batter=.14);cone(0,2.0,3.0,8.0,5.4);flag(0,2.0,14.0);banner(0,-1.2,6.4,1.7,3.0,off=.3);rtower(3.2,3.6,1.1,-.1,10.4,rh=4.8,ban=1.6);hall(-5.2,1.2,3.8,2.8,0,3.4,2.4,rot=1.1);tent(5.2,-2.2,1.15,3.0);tent(-4.6,-3.2,1.0,2.6)
def thornwall(n):
    # one narrow black house with folded roofs, and the ravens already there
    style((.34,.33,.42),(.46,.42,.50),(.42,.40,.46))
    def kp(x,y,w,d,z,h):
        box('stone',(x,y,-.1),(w,d,z+.1));gable(x,y,d,w,z,h,PI/2,.35)
        for q in range(max(1,int((z-1.6)//2.6))):[window(x+i*w*.23,y-d/2,z-2.0-q*2.6,.32,1.35,-PI/2) for i in(-1,1)];window(x+w/2,y,z-2.0-q*2.6,.32,1.35,0)
        window(x,y-d/2,z+h*.12,.45,h*.24,-PI/2);[box('stone',(x+i*w/2,y+j*d/2,-.1),(.5,.5,z*.9),0,.05) for i in(-1,1) for j in(-1,1)]
    if n==1:fence(rect(5.4,4.4),1.3,gap=(0,),gate=1.3,mat='log');kp(-1.0,1.0,2.8,4.0,4.4,4.6);window(-1.0,-1.0,0,.9,1.7,-PI/2,'ember');hut(2.4,1.6,2.8,2.4,1.6,1.3,rm='thatch');[rook(u,v,z,.7,a) for u,v,z,a in((-1.0,-.4,9.1,.4),(1.6,-4.4,1.4,2),(3.0,1.2,3.0,1),(-4.4,-3.4,1.3,3))];flag(-1.0,2.8,8.8,1.6,1.4,.8);return
    a,b=pick(n,0,(7.4,4.4),(9.8,5.0));P=[(-a,-b+.8),(-2.8,-b-1.2),(2.8,-b-1.2),(a,-b+.8),(a-1,b),(-a+1,b)];yard(P,.12);wz=pick(n,0,2.0,3.7);ring_wall(P,0,wz,.8,gap=(1,),gate=1.3);g=-b-1.2
    if n==2:[spike(s*1.5,g,0,4.4,.42) for s in(-1,1)];kp(-2.6,1.0,3.2,4.6,6.2,5.6);kp(2.6,1.2,2.6,3.8,3.0,3.6);window(-2.6,-1.3,.1,1.0,1.9,-PI/2,'ember');hut(5.4,.6,1.8,2.4,1.5,1.0,PI/2,rm='thatch',door=False);[rook(u,v,z,.75,a) for u,v,z,a in((-2.6,-.8,11.9,.4),(2.6,-.4,6.7,2),(6.6,-3.4,2.7,1),(-.4,-2.6,13,3),(-6.4,-3.4,2.7,2))]
    else:
        arch(0,g-.1,0,1.8,3.2,1.1,3.2,5.0);[spike(s*1.8,g-.1,5.0,2.6,.36) for s in(-1,1)];kp(-3.6,1.2,3.4,5.2,7.6,6.4);kp(3.4,1.2,3.0,4.8,5.4,5.2);[box('stone',(x,y,-.1),(1.6,1.6,4.6)) for x,y in(P[0],P[3])];[spike(x,y,4.5,1.8,.6) for x,y in(P[0],P[3])];[rook(u,v,z,.85,a) for u,v,z,a in((-3.6,-1.0,14.2,.4),(3.4,-.8,10.8,2),(-.4,-2,16,3),(8.6,-4.0,6.4,2))]
def stormhaven(n):
    # a wall in one long bow with its back to the sea
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));k=pick(n,.46,.58,.72);X=[(-13.2+i*4.4)*k for i in range(7)];Y=[(-7.6+(x/k/13.2)**2*6.4)*k for x in X];bk=[(13.2*k,7.6*k),(-13.2*k,7.6*k)]
    def ice(p,q,z,m=5):
        r=math.atan2(q[1]-p[1],q[0]-p[0])
        for t in np.linspace(.12,.88,m):c=(p[0]+(q[0]-p[0])*t+math.sin(r)*.5,p[1]+(q[1]-p[1])*t-math.cos(r)*.5);add('ice',[(c[0]-.16,c[1],z),(c[0]+.16,c[1],z),(c[0],c[1],z-.6-.5*abs(math.sin(t*37)))],[(0,2,1)])
    if n==1:
        for i in range(6):
            if i in(2,3):continue
            p,q=(X[i],Y[i]),(X[i+1],Y[i+1]);box('rubble',((p[0]+q[0])/2,(p[1]+q[1])/2,-.1),(math.dist(p,q)*1.04,.9,1.5),math.atan2(q[1]-p[1],q[0]-p[0]));ice(p,q,1.3,4)
        x,y=0,-1.0;box('stone',(x,y,-.1),(3.2,3.6,3.9));gable(x,y,3.6,3.2,3.8,2.4,PI/2,.15);stepgable(x,y,3.8,3.2,3.8,2.4,PI/2,4,.45);window(x,y-1.8,0,1.0,1.9,-PI/2,'ember');window(x,y-2.05,3.9,.5,1.2,-PI/2);window(x+1.6,y,1.8,.42,1.1,0);hut(3.4,1.6,2.4,1.9,1.5,1.0,.2,rm='thatch',door=False);hut(-3.4,1.4,2.2,1.8,1.4,1.0,-.2,rm='thatch',door=False);flag(0,-2.6,6.9,1.6,1.4,.8);shields(-3.9,-2.3,-3.3,.8,.42,1.05);shields(2.6,4.2,-3.3,.8,.42,1.05);return
    yard(list(zip(X,Y))+bk,.12);wz=pick(n,0,2.3,3.9)
    for i in range(6):p,q=(X[i],Y[i]),(X[i+1],Y[i+1]);wall(p,q,0,wz,.9,slits=False);ice(p,q,wz-.3)
    y=Y[3]+1.2;Z=pick(n,0,5.2,8.8);w=pick(n,0,3.4,4.0);h=pick(n,0,2.7,3.7);box('stone',(0,y,0),(w,3.8,Z));gable(0,y,3.8,w,Z,h,PI/2,.15);stepgable(0,y,4.0,w,Z,h,PI/2,5,.5);window(0,y-2.15,Z+.4,.6,h*.45,-PI/2);arch(0,Y[3]-.5,0,1.7,2.6,1.1,w,pick(n,0,3.2,4.4));[window(j*w*.26,y-1.9,z,.42,1.4,-PI/2) for j in(-1,0,1) for z in np.arange(pick(n,0,3.5,4.8),Z-1.4,2.5)];[window(w/2,y+j,Z-2,.42,1.3,0) for j in(-1,1)]
    if n==2:[rtower(X[i],Y[i],1.05,-.1,4.0,rh=2.8,fl=True) for i in(0,6)];hut(4.2,2.0,4.0,2.4,2.0,1.6,.1,'stone');hut(-4.0,2.0,2.4,2.0,1.5,1.0,-.1,rm='thatch',door=False)
    else:[rtower(X[i],Y[i],1.2,-.1,z,rh=3.6,fl=i in(0,6),ban=1.6) for i,z in((0,5.4),(6,5.4),(2,6.8),(4,6.8))];[hall(s*4.7,2.6,5.6,3.0,0,3.4,2.4,ww=.42,wh=1.3) for s in(-1,1)]
def loft(x,y,z,w=2.4,rh=3.6,f=False):
    # a hut on tall legs
    [lathe('log',x+i*w*.42,y+j*w*.42,[(.24,-.1),(.2,z)],7) for i in(-1,1) for j in(-1,1)];[box('beam',(x,y,q),(w,w,.2)) for q in np.arange(1.8,z-.8,2.2)];box('beam',(x,y,z-.2),(w*1.45,w*1.45,.3));box('timber',(x,y,z+.1),(w*1.32,w*1.32,.9));box('beam',(x,y,z+.95),(w*1.4,w*1.4,.16));[box('beam',(x+i*w*.6,y+j*w*.6,z+1.0),(.2,.2,1.5)) for i in(-1,1) for j in(-1,1)];box('timber',(x,y,z+1.0),(w*.7,w*.7,1.5));window(x,y-w*.36,z+1.0,.6,1.1,-PI/2);pyramid(x,y,w*1.3,w*1.3,z+2.5,rh,.35,eave='beam');f and flag(x,y,z+2.5+rh+.3)
def kingsrest(n):
    # a hut on legs inside a ring of briars, and antlers over the way in
    style((.98,.94,.78),(.80,.74,.56),(.80,.74,.56));k=pick(n,.46,.60,.74);P=poly(14,13.8*k,9.8*k);hedge(P,pick(n,1.2,1.5,1.8),pick(n,.62,.75,.9),gap=(0,),gate=pick(n,1.2,1.5,1.7));g=P[0][1];q=pick(n,.5,.68,.84)
    for s in(-1,1):
        x=s*2.1*q;lathe('log',x,g,[(.36*q,-.1),(.3*q,4.2*q)],9);horn('bone',x,g,4.1*q,s*1.4*q,0,3.2*q,.24*q,.75);[horn('bone',x+s*.5*q,g,z*q,s*u*.6*q,-.2,1.2*q,.13*q,.6) for z,u in((4.8,1.6),(5.7,2.0))]
    box('beam',(0,g,3.6*q),(4.8*q,.36,.36))
    if n==1:loft(-1.6,1.0,3.2,2.2,2.9,True);hut(2.6,.8,3.0,2.4,1.7,1.4,rm='thatch');logs(2.0,-1.8,.3);hay(-3.8,-1.2,.7);return
    if n==2:longhouse(.6,.6,6.6,3.6,-.1,2.3,2.7,horns=False,wins=3);window(.6,-1.2,0,1.0,1.8,-PI/2,'ember');loft(-5.0,-.4,3.6,2.1,2.9);loft(4.0,3.8,6.0,2.4,3.6,True);tent(-2.6,-3.4,.8,2.2);logs(4.4,-2.2,.1);return
    S=poly(12,7.0,4.7,0,1.0);slab(S,-.1,1.7,out=1.06,top='grass');[ivy(S[i][0]*1.02,(S[i][1]-1)*1.03+1,0,2.2,1.5,math.atan2(S[i][1]-1,S[i][0]),i,9) for i in(1,2,4,9,11)];stairs([(0,-5.6,0),(0,-3.4,1.7)],2.0);longhouse(-.4,1.0,7.8,4.2,1.7,4.4,3.4,horns=False,wins=4);loft(-7.4,-1.0,4.4,2.3,3.2);loft(6.6,3.0,7.6,2.7,4.2,True);tent(-3.6,-5.0,.85,2.3)
def gullwatch(n):
    # a fire on a horned tower, and one hall with a spine along its back
    style((1.05,.66,.60),(.80,.46,.42),(.80,.60,.54))
    def back(p,q,z,d,h):
        p=np.array(p,float);q=np.array(q,float);c=(p+q)/2;r=math.atan2(*(q-p)[::-1]);hall(c[0],c[1],np.linalg.norm(q-p)+.7,d,-.1,z,h,rot=r,butt=False,ww=.38,wh=1.2)
        for t in np.linspace(.12,.88,4):m=p+(q-p)*t;u=(math.cos(r),math.sin(r));add('bronze',[(m[0]-.4*u[0],m[1]-.4*u[1],z+h-.15),(m[0]+.4*u[0],m[1]+.4*u[1],z+h-.15),(m[0]-.25*u[0],m[1]-.25*u[1],z+h+1.1),(m[0]+.08*u[1],m[1]-.08*u[0],z+h-.15)],[(0,1,2),(1,3,2),(3,0,2)])
    def head(x,y,r,T,h):
        lathe('stone',x,y,[(r*1.35,-.1),(r*1.1,T*.2),(r,T*.6),(r,T-r*.9),(r*1.3,T-r*.4),(r*1.3,T)],26);crenels(x,y,r*1.3,T,12,.45,.24);[window(x+r*1.03*math.cos(a),y+r*1.03*math.sin(a),z,.36,1.2,a) for z in np.arange(1.8,T-2.6,2.6) for a in(-1.57,-.4)];[horn('bronze',x+r*1.2*math.cos(a),y+r*1.2*math.sin(a),T-.3,r*.66*math.cos(a),r*.66*math.sin(a),h,r*.21,1.0) for a in np.linspace(.4,2*PI+.4,7)[:-1]];lathe('bronze',x,y,[(r*.4,T),(r*.3,T+.5),(r*.85,T+1.1),(r*.95,T+1.4)],18);flames(x,y,T+1.2,r*.62);lamp((x-.8,y-1.8,T+2.6),r*140,(1,.5,.18))
    if n==1:fence(poly(9,6.0,4.8),1.1,gap=(0,),gate=1.3);[horn('bone',s*1.5,-4.55,-.1,s*.7,0,2.8,.26,.9) for s in(-1,1)];back((-3.8,1.0),(.6,1.6),2.1,2.8,2.1);window(-1.8,-.15,0,.9,1.6,-PI/2+.13,'ember');head(3.2,.4,1.05,4.2,1.9);logs(-2.8,-2.4,.1);return
    k=pick(n,0,.60,.74);P=poly(11,13.0*k,9.2*k,0,.3);yard(P,.12);wz=pick(n,0,1.9,3.2);ring_wall(P,0,wz,.8,gap=(0,),gate=pick(n,0,1.4,1.6));g=P[0][1]
    if n==2:[horn('bronze',s*1.7,g,-.1,s*.9,0,4.4,.36,.9) for s in(-1,1)];back((-5.2,-.6),(-3.2,2.6),2.4,3.0,2.3);back((-2.8,3.2),(2.2,3.2),3.4,3.2,2.5);head(4.4,.0,1.4,6.4,2.8);hut(-1.6,-1.8,2.2,1.8,1.4,1.0,rm='thatch',door=False)
    else:
        arch(0,g,0,2.2,3.2,1.4,3.6,4.8,ring='bronze',tooth=7);[horn('bronze',s*1.6,g,4.6,s*1.1,.4,3.0,.34,.9) for s in(-1,1)];[horn('bronze',x+.6*math.cos(a),y+.6*math.sin(a),wz+.3,.5*math.cos(a),.5*math.sin(a),1.3,.16,.8) for x,y in P[2::2] for a in np.linspace(0,2*PI,5)[:-1]]
        back((-6.4,-1.8),(-6.0,1.6),3.2,3.2,2.8);back((-5.6,2.2),(-1.4,4.2),4.2,3.2,2.8);back((-1.0,4.4),(3.4,3.8),5.4,3.2,2.8);head(5.6,-.8,1.7,8.0,3.6)
def elderwood(n):
    # a still pool and one silver dome; the arches close round it later
    style((1.40,1.48,1.78),(1.25,1.36,1.70),(1.1,1.18,1.42))
    def rot(x,y,r,z,h,m):lathe('stone',x,y,[(r*1.08,-.1),(r,.6),(r,z-.3),(r*1.07,z-.1),(r*1.07,z)],30);[window(x+r*math.cos(a),y+r*math.sin(a),.7 if h>z*.5 else z*.45,.44,h,a) for a in np.linspace(-PI,.2,m)];dome(x,y,r*1.02,z+.1,r*1.1,12,fin='silver');crescent(x,y,z+r*1.1+1.6,r*.32,'silver')
    k=pick(n,.46,.58,.70)
    if n==1:yard(poly(24,5.8,4.5),.04);pool(0,-1.3,2.6,1.8);rot(0,2.0,1.75,3.0,1.6,8);window(0,.22,0,.9,1.8,-PI/2,'ember');hedge([(5.6*math.cos(a),.1+4.4*math.sin(a)) for a in np.linspace(-.5,PI+.5,9)]+[(-4.4,-2.6)],1.0,.5,gap=(8,9),gate=9);hut(3.6,1.8,2.0,1.8,1.4,1.0,.5,'plaster','thatch',door=False);[brazier(s*1.6,-3.6,0,.4) for s in(-1,1)];banner(-.95,.42,2.7,.5,1.1);return
    m=pick(n,0,8,10);cy=.2;R=[(12.2*k*math.cos(a),cy+8.6*k*math.sin(a)) for a in np.linspace(-.62,PI+.62,m)];yard(poly(28,13.4*k,9.8*k),.05);pool(0,-1.2,pick(n,0,3.6,4.8),pick(n,0,2.4,3.2))
    for p,q in zip(R,R[1:]):
        if n==2:arcade(q,p,0,2.7,2,d=.7);continue
        arcade((q[0]*.76,(q[1]-cy)*.72+cy),(p[0]*.76,(p[1]-cy)*.72+cy),0,3.0,2,d=.6);c=((p[0]+q[0])/2*.9,((p[1]+q[1])/2-cy)*.88+cy);r=math.atan2(q[1]-p[1],q[0]-p[0]);LL=math.dist(p,q);box('stone',(c[0],c[1],0),(LL*.98,1.9,3.9),r);gable(c[0],c[1],LL*1.05,2.0,3.9,1.3,r,.28)
    rot(0,pick(n,0,4.4,5.0),pick(n,0,2.3,2.8),pick(n,0,4.4,6.0),pick(n,0,2.2,2.6),10)
    for x,y in(R[0],R[-1]):
        T=pick(n,0,4.0,6.8);r=pick(n,0,.7,.95);lathe('stone',x,y,[(r*1.4,-.1),(r,1.2),(r*.95,T-.7),(r*1.35,T-.2),(r*1.35,T)],20);cone(x,y,r*1.15,T,pick(n,0,2.0,3.4),20,finial=False);crescent(x,y,T+pick(n,0,2.6,4.1),r*.55,'silver');n>2 and banner(x,y-r*1.1,T-1,.7,2.2,off=.15)
def manor(x,y,w,d,z,h,dorm=True):
    # a stately block under a bent roof
    box('stone',(x,y,-.1),(w,d,z+.1));box('trim',(x,y,z-.2),(w+.4,d+.4,.3));pyramid(x,y,w,d,z+.2,h,.2,False,prof=((1,0),(.86,.55),(.80,.78),(.30,1),(.02,1.02)));N=max(2,int(w/1.5));m=max(2,int(d/1.5))
    for q in np.arange(.7,z-1.3,2.4):[window(x+((k+.5)/N-.5)*w*.95,y-d/2,q,.46,1.4,-PI/2) for k in range(N)];[window(x+w/2,y+((k+.5)/m-.5)*d*.95,q,.46,1.4,0) for k in range(m)]
    for k in range(0,N,2) if dorm else ():u=x+((k+.5)/N-.5)*w*.86;box('trim',(u,y-d/2-.02,z+.3),(.7,.4,1.1));window(u,y-d/2-.24,z+.42,.34,.8,-PI/2)
def crowfield(n):
    # the same on both sides from the first day: a small royal manor with a garden
    style((1.36,1.32,1.34),(1.45,1.42,1.45),(1.3,1.22,1.12));a,b=pick(n,(5.8,4.8),(7.6,5.9),(9.4,6.8));slab(rect(a,b),-.2,.12,out=1.01,top='grass' if n<3 else 'floor');g=-b
    def bush(u,v,r):ball('ivy',u,v,r*.8,r)
    def fountain(y,s):pool(0,y,1.4*s,1.1*s,.1);lathe('trim',0,y,[(.4*s,.2),(.15*s,.6*s),(.15*s,1.3*s),(.6*s,1.5*s),(.65*s,1.7*s)],14);lathe('foam',0,y,[(.18*s,1.6*s),(.12*s,2.4*s),(.3*s,2.6*s),(.02,2.7*s)],8,False)
    if n==1:
        box('floor',(0,-1.4,.0),(1.6,6.6,.16));box('floor',(3.2,-1.4,.0),(5.2,1.3,.16));manor(0,1.8,6.2,3.2,2.9,1.9);window(0,.2,.1,1.0,2.0,-PI/2,'ember');flag(0,1.8,5.0,1.7,1.5,.9)
        for s in(-1,1):[bush(s*u,v,.5) for u,v in((1.8,-2.8),(3.6,-2.8),(1.8,-.4))];hedge([(s*5.6,-4.6),(s*1.4,-4.6)],.8,.36,seed=3);[box('trim',(s*1.1,g,-.1),(.5,.5,1.7))];ball('gold',s*1.1,g,1.75,.24)
        hedge([(5.6,4.6),(-5.6,4.6),(-5.6,-4.4)],.8,.36,gap=(2,),gate=99,seed=4);hedge([(5.6,4.4),(5.6,-.4)],.8,.36,gap=(1,),gate=99,seed=5);hedge([(5.6,-2.4),(5.6,-4.4)],.8,.36,gap=(1,),gate=99,seed=6);return
    [box('floor',c,s) for c,s in(((0,-2,.0),(2.0,b*1.3,.2)),((a*.5,-1.6,.0),(a,1.6,.2)))];ring_wall(rect(a,b),0,pick(n,0,1.5,2.7),.6,gap=(0,1),gate=1.6);porch(a,-1.6 if n==2 else 0,0,w=2.0,hh=pick(n,0,2.8,3.6))
    if n==2:
        manor(0,2.6,8.4,3.8,4.8,2.4);window(0,.7,.1,1.1,2.2,-PI/2,'ember');fountain(-2.2,.8)
        for s in(-1,1):manor(s*5.6,2.6,2.4,3.0,2.7,1.7,False);box('trim',(s*1.5,g,-.1),(.7,.7,2.4));ball('gold',s*1.5,g,2.6,.34);[bush(s*u,-3.6,.5) for u in(2.4,4.2,6.0)]
        flag(0,2.6,7.6);return
    fountain(-2.4,1.0);manor(0,3.8,12.6,4.2,4.7,2.6)
    for s in(-1,1):manor(s*7.4,3.0,3.0,5.4,3.6,2.0,False);[bush(s*u,-4.4,.55) for u in(3.0,5.0,7.0)];box('trim',(s*a,g,-.1),(1.2,1.2,3.4));ball('gold',s*a,g,3.6,.4)
    sqtower(0,3.4,3.8,-.1,7.6,4.2,True,2.8,head=False);arch(0,g-.1,0,2.0,2.9,1.1,3.6,4.2);disc('gold',0,g-.7,3.6,.36)
def stonehold(n):
    # one thick round tower that will not fall, and a lion
    style((1.34,1.30,1.24),(1.18,1.14,1.05),(1.15,1.1,1.0));k=pick(n,.46,.58,.70);P=poly(8,12.0*k,8.8*k,0,.3);g=P[0][1]
    if n==1:
        for i in range(8):
            p,q=np.array(P[i]),np.array(P[(i+1)%8]);d=q-p;r=math.atan2(d[1],d[0]);[box('rubble',(*(p+d*(j+.5)/4),-.1),(np.linalg.norm(d)/4*.96,.8,1.05+.2*math.sin(i*5+j*3)),r) for j in range(4) if not(i==0 and j in(1,2))]
        drum(-.2,.9,2.5,-.1,3.7,rows=0,batter=.2);[window(-.2+2.62*math.cos(q),.9+2.62*math.sin(q),1.7,.42,1.1,q) for q in(-2.3,-.7,0)];dome(-.2,.9,2.2,3.8,1.7,10);window(-.2,-1.9,0,1.1,1.9,-PI/2,'ember');lion(1.9,g-.6,-.1,.55);hut(3.6,1.4,1.8,1.8,1.4,.9,.3,'stone','thatch',door=False);flag(-.2,.9,6.8,1.5,1.4,.8);return
    slab([(x*1.05,y*1.05) for x,y in P],-.2,.4,out=1.03,top='floor');ring_wall(P,.3,pick(n,0,2.2,3.7),1.2,gap=(0,),gate=pick(n,0,1.6,1.9));[lion(s*2.6*pick(n,0,.9,1),g-pick(n,0,1.2,1.8),-.1,pick(n,0,.7,.9)) for s in(-1,1)]
    if n==2:[drum(x,y,1.15,.2,3.2,rows=0,batter=.2) for x,y in P[:2]];drum(0,1.2,3.1,.3,5.4,rows=1,batter=.16,ban=2.4);dome(0,1.2,2.8,5.5,2.2,12);window(0,-2.1,.4,1.2,2.2,-PI/2,'ember');flag(0,1.2,9.4);hut(-5.0,.6,1.9,2.2,1.5,1.0,-.2,'stone','thatch',door=False)
    else:[drum(x,y,1.6 if i>1 else 1.4,.2,5.0,rows=0,batter=.2,ban=1.6 if i<2 else 0) for i,(x,y) in enumerate(P) if i in(0,1,3,6)];arch(0,g-.2,.4,2.0,2.8,1.5,3.4,4.6);drum(0,1.2,3.5,.3,6.9,rows=1,batter=.16,ban=2.9);dome(0,1.2,3.1,7.0,2.5,14);flag(0,1.2,11.2)
def charhold(n):
    # a black forge hall with blades on its roof and a pit of fire before it
    style((.24,.22,.25),(.36,.30,.31),(.30,.26,.27));k=pick(n,.46,.60,.73);P=poly(9,13.0*k,9.2*k,0,.2);g=P[0][1]
    def forge(x,y,w,d,W,h,s):
        box('stone',(x,y,-.1),(w,d,W+.1));gable(x,y,d,w,W,h,PI/2,.35);[spike(x+i*w*.52,y+j*d*.52,-.1,W+s*(1.4 if j>0 else 1),w*.15) for i in(-1,1) for j in(-1,1)];[window(x+i*w*.27,y-d/2,.9,w*.12,W*.5,-PI/2,'ember') for i in(-1,1)];window(x,y-d/2,.0,w*.2,min(2.4,W*.6),-PI/2,'ember');window(x+w/2,y,W*.3,.5,W*.4,0,'ember');disc('ember',x,y-d/2-.06,W+h*.28,w*.14,rays=14,rm='bronze')
    if n==1:
        palisade(P,-.1,1.3,gap=(0,),gate=1.4);[spike(x,y,1.0,1.3,.12,'iron') for x,y in P];forge(-.8,1.4,3.6,3.2,3.0,2.9,2.0);lathe('stone',1.9,-2.0,[(1.0,-.1),(1.0,.5),(.8,.5),(.8,.2)],16,False);yard(poly(16,.8,.8,1.9,-2.0),.3,'lava');flames(1.9,-2.0,.3,.42);lamp((1.9,-2.8,1.4),90,(1,.35,.1));logs(-3.6,-2.2,.2);flag(-.8,2.8,5.8,1.6,1.4,.8);return
    yard(P,.12);wz=pick(n,0,2.1,3.6);ring_wall(P,0,wz,.9,gap=(0,),gate=pick(n,0,1.5,1.9));[spike(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,wz+.1,1.3,.16,'iron') for p,q in zip(P,P[1:]+P[:1]) if p!=P[0] for t in(.25,.5,.75)]
    r=[((0,-.6),(0,g+1.2))]+([((.6,-1.4),(4.6,-3.0))] if n>2 else [])
    for p,q in r:p=np.array(p);q=np.array(q);c=(p+q)/2;LL=np.linalg.norm(q-p);t=math.atan2(*(q-p)[::-1]);box('lava',(c[0],c[1],.1),(LL,.5,.12),t);[box('stone',(c[0]-math.sin(t)*s*.42,c[1]+math.cos(t)*s*.42,.1),(LL,.22,.36),t) for s in(-1,1)]
    lamp((0,-2.4,1.3),130,(1,.35,.1));[spike(s*1.9,g,-.1,pick(n,0,5.2,7.6),pick(n,0,.55,.7)) for s in(-1,1)]
    if n==2:forge(0,1.8,4.8,4.0,4.4,3.8,2.8);chimney(-4.4,1.8,.7,6.2,50);hut(4.4,1.0,2.2,2.0,1.5,1.0,rm='thatch',door=False);flag(0,3.6,8.4)
    else:arch(0,g,0,2.2,3.4,1.3,3.4,5.0,ring='iron');forge(0,2.0,6.2,4.8,6.8,5.0,4.6);[chimney(x,y,.9,z,60) for x,y,z in((-5.4,2.4,8.0),(5.4,2.8,9.4))];[sqtower(x,y,1.8,-.1,5.2,3.8,flare=.2,win=False) for x,y in(P[2],P[4],P[5],P[7])];flag(0,4.2,12.0)
def ashenhold(n):
    # a chapel that shows nothing, with one thin tower
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));k=pick(n,.46,.60,.74);P=poly(7,11.6*k,9.4*k,0,.5);g=P[0][1];wz=pick(n,1.5,2.5,4.7)
    def spire(x,y,r,z,h):lathe('stone',x,y,[(r*1.35,-.1),(r*1.05,1.8),(r*.95,z-.9),(r*1.25,z-.4),(r*1.25,z)],8);cone(x,y,r*1.1,z,h,8);[window(x+r*.95*math.cos(a),y+r*.95*math.sin(a),z-2.5,.26,1.4,a) for a in(-1.57,-.4)]
    def nave(x,y,w,d,W,h):box('stone',(x,y,-.1),(w,d,W+.1));gable(x,y,d,w,W,h,PI/2,.35);window(x,y-d/2,W*.42,w*.22,W*.5+h*.25,-PI/2);[window(x+w/2,y+j*d*.26,W*.3,.36,W*.5,0) for j in(-1,1)]
    w=pick(n,1.2,1.4,1.5)
    for i in range(7):
        p,q=P[i],P[(i+1)%7]
        if i==0:[(box('stone',((e+s*w)/2,g,-.1),(abs(e-s*w),.6,wz+.1)) if n==1 else wall((e,g) if s<0 else (w,g),(-w,g) if s<0 else (e,g),0,wz,.9,slits=False)) for s,e in((-1,p[0]),(1,q[0]))]
        elif n==1:box('stone',((p[0]+q[0])/2,(p[1]+q[1])/2,-.1),(math.dist(p,q)*1.02,.6,wz+.1),math.atan2(q[1]-p[1],q[0]-p[0]))
        else:wall(p,q,0,wz,.9,slits=False)
    if n==1:nave(-.6,1.0,2.6,4.6,3.0,3.0);window(-.6,-1.3,0,.7,1.1,-PI/2,'ember');spire(1.3,-.3,.6,5.4,3.6);hut(3.2,1.8,1.8,2.0,1.3,1.0,PI/2,'stone','thatch',door=False);flag(1.3,-.3,9.6,1.5,1.3,.8);return
    yard(P,.12)
    if n==2:[spike(s*1.7,g,0,4.8,.5,n=8) for s in(-1,1)];nave(-.4,1.4,3.4,5.8,4.8,4.0);spire(2.0,-.6,.78,8.4,4.8);spire(-2.9,3.4,.65,6.2,3.8);flag(2.0,-.6,13.8);hut(4.6,1.6,1.9,2.2,1.4,1.1,PI/2,'stone','thatch',door=False)
    else:
        arch(0,g-.1,0,1.4,3.4,1.3,2.8,5.8,glow=False);add('black',[(-.7,g+.5,0),(.7,g+.5,0),(.7,g+.5,3.4),(-.7,g+.5,3.4)],[(0,1,2,3)]);[(lathe('stone',x,y,[(1.1,-.1),(.9,1.6),(.85,6.0),(1.0,6.3)],8),cone(x,y,.95,6.3,3.4,8)) for x,y in P[1:]];nave(-.4,1.8,4.2,7.2,7.6,5.4);[fly((-.4+s*4.4,1.8+j*2.2),(-.4+s*2.1,1.8+j*2.2),3.8,6.4,.38) for s in(-1,1) for j in(-1,1)];spire(2.4,-1.4,.95,12.0,6.0);spire(-3.0,4.6,.95,10.0,5.4);flag(2.4,-1.4,18.7);banner(-.4,-1.95,7.0,.9,2.0,off=.2)
def northgale(n):
    # one hooded tower, standing alone
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));k=pick(n,.46,.58,.70);P=[(x*k,y*k) for x,y in((-13.2,-4.6),(-5,-8.4),(5,-8.4),(13.2,-4.6),(11.4,7.6),(-11.4,7.6))];g=P[1][1]
    def hood(x,y,r,z,hh,dx,dy):
        lathe('stone',x,y,[(r*1.5,-.1),(r*1.2,z*.18),(r*.96,z*.55),(r*.92,z-1.2),(r*1.18,z-.5),(r*1.18,z)],10);bentcone(x,y,r*1.14,z,hh,dx,dy);[window(x+s*r*.34,y-r*1.14,z-1.5,.26,.75,-PI/2) for s in(-1,1)];window(x+r*.95*math.cos(-1.0),y+r*.95*math.sin(-1.0),z*.4,.24,1.3,-1.0);z>6 and banner(x,y-r*1.12,z-2.4,r*.8,r*1.7,off=.2)
    if n==1:palisade(P,-.1,1.7,gap=(1,),gate=1.2);hood(-.9,1.0,1.45,5.0,4.4,2.0,.1);window(-.9,-.9,0,.8,1.6,-PI/2,'ember');hut(2.8,1.2,2.6,2.2,1.6,1.4,rm='thatch');logs(-3.6,-.4,.2);flag(4.1,1.2,2.9,1.6,1.4,.8);return
    yard(P,.12);wz=pick(n,0,2.2,4.0);w=1.4
    for i in range(6):
        p,q=P[i],P[(i+1)%6]
        if i==1:wall(p,(-w,g),0,wz,.9,slits=False);wall((w,g),q,0,wz,.9,slits=False)
        else:wall(p,q,0,wz,.9,slits=False)
        n>2 and i<4 and (lathe('stone',p[0],p[1],[(1.1,-.1),(.9,1.6),(.85,wz+.9),(1.0,wz+1.2)],8),bentcone(p[0],p[1],.95,wz+1.2,2.6,.8 if p[0]>0 else -.8,.1))
    if n==2:[spike(s*1.7,g,0,3.8,.5,n=8) for s in(-1,1)];hood(-1.4,1.4,1.8,7.2,5.4,2.4,.1);hood(3.2,1.2,1.3,4.6,3.8,1.6,.1);hut(-5.0,1.0,2.0,2.2,1.5,1.2,PI/2,'stone','thatch',door=False);flag(-5.0,1.9,2.6,1.6,1.4,.8)
    else:arch(0,g-.1,0,1.5,3.2,1.2,2.8,4.9,glow=False);add('black',[(-.75,g+.5,0),(.75,g+.5,0),(.75,g+.5,3.2),(-.75,g+.5,3.2)],[(0,1,2,3)]);hood(-.8,1.6,2.0,9.0,6.2,2.7,.1);hood(4.4,1.4,1.5,5.8,4.6,2.0,.1);hall(-4.8,2.4,4.4,2.8,0,3.4,2.8,ww=.26,wh=1.4)
def headframe(x,y,T,r,cr=True,two=False):
    # the timber frame over a shaft, with its wheel
    b=T*.19;lathe('stone',x,y,[(b,-.1),(b,.6),(b*.82,.6),(b*.8,.2)],18,False);yard(poly(18,b*.8,b*.8,x,y),.24,'black')
    for s in(-1,1):
        for q in(-1,1):
            a=np.array([x+s*b,y+q*b*.62,0]);e=np.array([x+s*b*.3,y+q*b*.24,T])
            for t in np.linspace(0,1,18):m=a+(e-a)*t;box('beam',tuple(m),(.32,.32,T/17+.06))
    for f in(.32,.62,.9):w=2*b*(1-.7*f);[box('beam',(x,y+q*b*(.62-.38*f),T*f),(w+.3,.24,.26)) for q in(-1,1)]
    [wheel(x,y+o,T+.4,r,'copper',0,6,.36) for o in((-.5,.5) if two else (-.3,))];[box('iron',(x+d,y,.3),(.08,.08,T)) for d in(-.2,.2)]
    if cr:crystal(x-b-.5,y-.4,-.1,b*.62);lamp((x,y-b-.6,1.0),50,(.3,.6,1))
def cart(x,y,r=0):box('iron',(x,y,.3),(1.1,.8,.6),r);crystal(x,y,.75,.45,5);[lathe('iron',x+s*.35,y-.42,[(.02,.2)],6,False) for s in(-1,1)]
def coldwater(n):
    # a shaft with a wheel over it, and what comes up glows blue
    style((.60,.78,1.08),(.52,.66,.90),(.62,.72,.88));a,b=pick(n,(5.8,4.6),(7.4,5.8),(9.2,6.8))
    if n==1:fence(rect(a,b),1.1,gap=(0,),gate=1.3);headframe(-2.6,.6,5.2,1.25);hut(2.2,1.4,4.0,2.8,2.0,1.7);cart(-.2,-2.0,.5);crystal(4.4,-2.4,-.1,.8);flag(4.2,1.4,3.9,1.6,1.4,.8);return
    P=[(-a,-b),(a,-b),(a,b*.57),(a*.67,b),(-a,b)];yard(P,.12);wz=pick(n,0,2.0,3.3);ring_wall(P,0,wz,.9,gap=(0,),gate=pick(n,0,1.4,2.0))
    A,B=np.array((-a*.36,-1.2)),np.array((0,-b+.8));r=math.atan2(*(B-A)[::-1]);[box('beam',(*(A+(B-A)*(j+.5)/8),.12),(.16,1.0,.1),r) for j in range(8)];cart(*(A+(B-A)*.5),r)
    if n==2:[box('beam',(s*1.5,-b,-.1),(.5,.9,3.4)) for s in(-1,1)];box('beam',(0,-b,3.2),(3.6,.6,.4));headframe(-3.6,1.0,7.0,1.6);drum(2.8,1.8,2.1,0,4.2,rows=1,batter=.14);dome(2.8,1.8,1.9,4.3,2.0,10,fin='copper');window(2.8,-.5,.1,1.0,1.9,-PI/2,'ember');hut(-3.8,4.2,4.2,2.2,1.8,1.4,door=False);flag(2.8,1.8,8.2)
    else:arch(0,-b-.2,0,2.0,2.9,1.2,3.0,4.2);[(drum(x,y,1.35,-.1,4.6,rows=0,batter=.2),dome(x,y,1.3,4.7,1.4,8,fin='copper')) for x,y in(P[0],P[1])];headframe(-4.6,1.2,9.0,2.0,two=True);sqtower(3.6,2.2,5.0,0,6.8,0,ban=2.4,b=4.4);[box('copper',(3.6,2.2,z),(5.3,4.7,.3)) for z in(2.8,)];dome(3.6,2.2,2.1,6.9,2.2,10,fin='copper');flag(3.6,2.2,11.2);hall(-4.8,4.9,6.0,2.8,0,3.8,2.6,ww=.45,wh=1.4)
def ropering(x,y,z,w,d):
    # a wrestling ring
    box('timber',(x,y,z),(w,d,.6));box('sand',(x,y,z+.6),(w-.3,d-.3,.06));[lathe('bronze',x+i*(w/2-.15),y+j*(d/2-.15),[(.17,z+.6),(.15,z+2.2),(.24,z+2.3),(.02,z+2.6)],8) for i in(-1,1) for j in(-1,1)]
    for q in(1.1,1.55,2.0):[box('cloth',(x,y+j*(d/2-.15),z+q),(w-.3,.08,.10)) for j in(-1,1)];[box('cloth',(x+i*(w/2-.15),y,z+q),(.08,d-.3,.10)) for i in(-1,1)]
    fighters(x,y,z+.62)
def fighters(x,y,z):
    for s in(-1,1):lathe('cloth' if s>0 else 'timber',x+s*.55,y+.15*s,[(.34,z),(.26,z+.95),(.02,z+1.0)],8,False);ball('timber',x+s*.4,y+.15*s,z+1.22,.22)
def vesperhold(n):
    # a ring of sand to fight in; the stone round it comes later
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));a,b=pick(n,(5.6,4.8),(7.0,6.0),(8.4,6.8))
    if n==1:
        yard(poly(26,3.0,2.7,-.6,-.7),.06,'sand');fence(poly(12,3.2,2.9,-.6,-.7),.9,gap=(0,),gate=.7);fighters(-.6,-.6,.08);[(lathe('beam',x,y,[(.1,-.1),(.08,3.2)],6),banner(x,y,3.1,.8,1.5,-PI/2,off=.12)) for x,y in((-3.4,-2.2),(2.2,-2.2))]
        hut(-1.6,3.2,4.4,2.2,1.8,1.5);hut(3.8,1.0,2.0,2.2,1.4,1.0,PI/2,rm='thatch',door=False);[box('log',(3.4,-1.6-k*.9,-.05),(1.8,.4,.45)) for k in range(2)];fence([(5.4,-4.0),(5.4,4.6),(-5.4,4.6),(-5.4,-4.0)],1.0,gap=(3,),gate=99);return
    slab(rect(a,b),-.2,.2,out=1.02,top='floor');R=pick(n,0,3.6,4.5);z=pick(n,0,1.9,3.1);x,y=0,pick(n,0,-.2,.4);S=pick(n,0,2,3);pr=[(R*1.03,.1),(R,z),(R*.93,z)]
    for i in range(S):pr+=[(R*.93-i*.62,z-.62*(i+1)),(R*.93-(i+1)*.62,z-.62*(i+1))]
    q=pr[-1][0];lathe('stone',x,y,pr+[(q,.4)],36,False);yard(poly(30,q+.02,q+.02,x,y),.42,'sand');fighters(x,y,.44)
    for i in range(16):
        t=2*PI*i/16;box('bronze' if i%2 else 'stone',(x+R*.965*math.cos(t),y+R*.965*math.sin(t),z),(.36,.4,.6),t);z>3 and math.sin(t)<.4 and window(x+R*1.0*math.cos(t),y+R*1.0*math.sin(t),.6,.6,1.8,t,'hearth');i%4==2 and (lathe('beam',x+R*.96*math.cos(t),y+R*.96*math.sin(t),[(.08,z),(.06,z+3)],6),banner(x+R*.96*math.cos(t),y+R*.96*math.sin(t),z+2.9,.7,1.4,-PI/2,off=.12))
    def fst(x,y,w,zz):sqtower(x,y,w,-.1,zz,0,b=w*.9,band='bronze',ban=1.6,win=False);[ball('stone',x+(j-1.5)*w*.26,y-w*.52,zz-.3,w*.13) for j in range(4)]
    if n==2:palisade(rect(a,b),0,1.8,gap=(0,),gate=1.6);fst(-6.4,-5.4,2.8,4.2);flag(-6.4,-5.4,4.2);hut(2.6,4.6,5.2,2.0,1.9,1.5,z=.2,door=False);[brazier(s*1.9,-b-.6,0,.5) for s in(-1,1)]
    else:ring_wall(rect(a,b),.1,2.5,.9,gap=(0,),gate=1.8);[fst(s*a*.96,-b*.95,3.0,4.3) for s in(-1,1)];arch(0,-b-.2,.1,2.2,3.0,1.4,4.0,4.6,ring='bronze',glow=False);add('bronze',[(-1.1,-b+.3,.1),(1.1,-b+.3,.1),(1.1,-b+.3,3.1),(-1.1,-b+.3,3.1)],[(0,1,2,3)]);hall(0,b-1.0,6.6,2.2,.1,3.5,1.9,ww=.42,wh=1.4);[brazier(s*2.7,-b-1.2,0,.6) for s in(-1,1)]
def pinebarrow(n):
    # a yard of sand with wooden men to hit, and one square tower to run up
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));a,b=pick(n,(5.6,5.0),(7.0,6.2),(8.4,7.4))
    def frame(x,y,w,h):[box('beam',(x+s*w/2,y,0),(.24,.24,h)) for s in(-1,1)];box('beam',(x,y,h),(w+.4,.24,.24));[box('timber',(x+u*w*.25,y,.2),(.08,.08,h-.2)) for u in(-1,0,1)]
    def climb(w,T,m):
        r=w/2+.7;C=[(-r,-r),(r,-r),(r,r),(-r,r)];z=.1;st=(T-2.4)/m
        for j in range(m):
            p,q=C[j%4],C[(j+1)%4];ramp('floor',(*p,z),(*q,z+st),1.1,z-.8);o=(q[1]-p[1],-(q[0]-p[0]));M=math.hypot(*o)
            for t in np.linspace(.1,.9,5):c=(p[0]+(q[0]-p[0])*t+o[0]/M*.48,p[1]+(q[1]-p[1])*t+o[1]/M*.48);box('stone',(c[0],c[1],z+st*t-.2),(.36,.36,.9))
            z+=st
    if n==1:fence(rect(a,b),1.1,gap=(0,),gate=1.4);sqtower(-2.0,1.8,3.0,-.1,4.6,2.2,True,1.6,band='bronze',win=False);window(-2.0,.3,0,.9,1.6,-PI/2,'ember');yard(rect(2.3,1.7,-2.2,-2.6),.06,'sand');[dummy(-3.4+j*1.3,-2.4,.05) for j in range(3)];frame(2.8,-2.2,2.4,2.8);hut(3.0,2.4,3.0,2.2,1.6,1.3,rm='thatch');return
    yard(rect(a,b),.12);wz=pick(n,0,1.8,2.8);ring_wall(rect(a,b),0,wz,.8,gap=(0,),gate=1.5);[yard(rect(a*.32,b*.28,i*a*.58,j*b*.55),.2,'sand') for i in(-1,1) for j in((-1,) if n==2 else (-1,1))];[dummy(-a*.58+(j-1)*1.5,-b*.5,.2) for j in range(3)];frame(a*.58,-b*.55,3.2,pick(n,0,3.2,3.8));w,T=pick(n,(3,4),(3.8,7.0),(4.4,8.4));y=pick(n,0,1.6,.6)
    if n==2:[box('bronze',(s*1.5,-b,-.1),(.6,.9,3.0)) for s in(-1,1)];box('bronze',(0,-b,2.8),(3.6,.6,.4));hut(4.6,4.0,3.6,2.4,1.8,1.4);hay(-5.0,3.6,.8)
    else:arch(0,-b-.2,0,2.0,2.8,1.3,3.8,4.2,ring='bronze',glow=False);add('bronze',[(-1.0,-b+.3,0),(1.0,-b+.3,0),(1.0,-b+.3,2.8),(-1.0,-b+.3,2.8)],[(0,1,2,3)]);[sqtower(i*a,j*b,2.4 if j<0 else 2.0,-.1,wz+1.7,0,band='bronze',ban=1.4 if j<0 else 0,win=False) for i in(-1,1) for j in(-1,)];[ball('stone',a*.58+(j-1)*1.4,b*.55,.55,.42) for j in range(3)];[dummy(-a*.58+(j-1)*1.4,b*.55,.2) for j in range(3)]
    before={m:len(q[0]) for m,q in K.M.items()};sqtower(0,0,w,0,T,0 if n>2 else 2.8,n==2,pick(n,0,2.0,2.6),band='bronze');climb(w,T,pick(n,0,2,3));n>2 and (box('stone',(0,0,T),(2.6,2.6,1.8)),pyramid(0,0,2.8,2.8,T+1.8,2.4,.45),flag(0,0,T+4.6))
    for m,q in K.M.items():q[0][before.get(m,0):]=[(v[0],v[1]+y,v[2]) for v in q[0][before.get(m,0):]]
def barleydale(n):
    # a wrestling ring between two stone knuckles; the ground under it rises until it is a gate
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56))
    def kn(x,y,r,z):lathe('stone',x,y,[(r*1.15,-.1),(r*1.04,z*.25),(r,z*.8),(r*1.06,z*.92),(r*.95,z*1.1),(r*.68,z*1.2),(.05,z*1.27)],24);lathe('bronze',x,y,[(r*1.01,z*.42),(r*1.08,z*.42),(r*1.08,z*.42+.4),(r*1.01,z*.42+.4)],24,False)
    if n==1:[kn(s*2.2,-4.2,.95,2.0) for s in(-1,1)];fence([(-3.2,-4.2),(-5.4,-4.0),(-5.4,4.4),(5.4,4.4),(5.4,-4.0),(3.2,-4.2)],1.1,gap=(5,),gate=99);ropering(-1.0,-.6,-.1,4.4,3.8);hut(-1.6,3.2,4.0,2.0,1.7,1.4,door=False);hut(3.8,1.6,1.9,2.2,1.5,1.0,PI/2,rm='thatch',door=False);[box('log',(3.2,-1.2-k*.9,-.05),(1.6,.4,.45)) for k in range(2)];lathe('beam',4.2,-2.8,[(.1,-.1),(.08,3.4)],6);banner(4.2,-2.8,3.3,.8,1.6,off=.12);return
    k=pick(n,0,.62,.77);z=pick(n,0,2.6,4.7);slab([(x*k,y*k) for x,y in((-10.6,-5.6),(10.6,-5.6),(10.6,6.4),(-10.6,6.4))],-.2,z,out=1.04,top='floor');g=-5.4*k;[kn((j-1.5)*5.2*k,g,2.6*k,z) for j in range(4) if n>2 or j in(0,3)]
    if n==2:stairs([(0,g-3.4,0),(0,g+.2,z)],2.6);ropering(-.6,-.2,z,4.6,3.6);hut(-3.0,2.8,4.4,1.9,1.7,1.4,z=z,door=False);hut(4.6,1.4,1.8,2.2,1.4,1.0,PI/2,rm='thatch',z=z,door=False);lathe('beam',5.6,-2.2,[(.1,z),(.08,z+3.4)],6);banner(5.6,-2.2,z+3.3,.9,1.7,off=.12);[brazier(s*2.2,g-2.8,0,.5) for s in(-1,1)]
    else:
        arch(0,-8.2*k,0,2.0,3.0,1.8,3.2,4.2,ring='bronze',glow=False);add('bronze',[(-1.0,-7.2*k,0),(1.0,-7.2*k,0),(1.0,-7.2*k,3),(-1.0,-7.2*k,3)],[(0,1,2,3)]);ropering(-.4,.2,z,5.4,4.2);[banner(s*7.8*k,-8.05*k,z-.4,1.2,2.0,off=.15) for s in(-1,1)];hut(-2.8,3.7,6.4,1.9,2.0,1.5,mat="stone",z=z,door=False);sqtower(6.4,3.4,2.6,-.1,z+3.2,2.6,True,1.8,band='bronze',win=False)
        for u,v,w,d in((-7.9,.4,.5,9),(7.9,-.8,.5,6)):[box('stone',(u,v+(i-2)*d/5.5,z-.1),(.5,.8,.9)) for i in range(5)]

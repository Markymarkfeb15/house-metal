# Small things for low castle levels (huts, fences, low walls), used by house_rise.py and by the castles in house-castles/, and Crowfield's levels 1 to 3.
# The other regular castles' levels 1 to 5 are in house_rise.py (HOUSE_CASTLES.md, "The climb").
from house_kit import *
import house_kit as H
from house_castles import style
# where the street meets each one's gate, in castle units from the middle: to the right, to the front
GATES=dict(crowfield=((5.8,1.4),(9,1.6),(11,0)))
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

HULL=[(-12.4,-4.6),(-6,-6.4),(5,-6.4),(10.6,-4.0),(14.4,0),(10.6,4.0),(5,6.4),(-6,6.4),(-12.4,4.6)]
def loft(x,y,z,w=2.4,rh=3.6,f=False):
    # a hut on tall legs
    [lathe('log',x+i*w*.42,y+j*w*.42,[(.24,-.1),(.2,z)],7) for i in(-1,1) for j in(-1,1)];[box('beam',(x,y,q),(w,w,.2)) for q in np.arange(1.8,z-.8,2.2)];box('beam',(x,y,z-.2),(w*1.45,w*1.45,.3));box('timber',(x,y,z+.1),(w*1.32,w*1.32,.9));box('beam',(x,y,z+.95),(w*1.4,w*1.4,.16));[box('beam',(x+i*w*.6,y+j*w*.6,z+1.0),(.2,.2,1.5)) for i in(-1,1) for j in(-1,1)];box('timber',(x,y,z+1.0),(w*.7,w*.7,1.5));window(x,y-w*.36,z+1.0,.6,1.1,-PI/2);pyramid(x,y,w*1.3,w*1.3,z+2.5,rh,.35,eave='beam');f and flag(x,y,z+2.5+rh+.3)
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
def ropering(x,y,z,w,d):
    # a wrestling ring
    box('timber',(x,y,z),(w,d,.6));box('sand',(x,y,z+.6),(w-.3,d-.3,.06));[lathe('bronze',x+i*(w/2-.15),y+j*(d/2-.15),[(.17,z+.6),(.15,z+2.2),(.24,z+2.3),(.02,z+2.6)],8) for i in(-1,1) for j in(-1,1)]
    for q in(1.1,1.55,2.0):[box('cloth',(x,y+j*(d/2-.15),z+q),(w-.3,.08,.10)) for j in(-1,1)];[box('cloth',(x+i*(w/2-.15),y,z+q),(.08,d-.3,.10)) for i in(-1,1)]
    fighters(x,y,z+.62)
def fighters(x,y,z):
    for s in(-1,1):lathe('cloth' if s>0 else 'timber',x+s*.55,y+.15*s,[(.34,z),(.26,z+.95),(.02,z+1.0)],8,False);ball('timber',x+s*.4,y+.15*s,z+1.22,.22)
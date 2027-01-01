# Things on a building site, for castles that are still going up: used by house_rise.py and by the mountain castles (cliff_castle.py).
from cliff_kit import *
import cliff_kit as K
PI=math.pi;LIT=(-2.35,-1.57,-.75,-.05)
def plain():
    # the mountain castles know fewer materials: say these parts in theirs
    for a,b in(('beam','wood'),('timber','wood'),('plank','wood'),('log','wood'),('iron','dark'),('earth','rubble')):
        if a in K.M:
            V,F,U=K.M.pop(a);q=K.M[b];o=len(q[0]);q[0].extend(V);q[1].extend(tuple(i+o for i in f) for f in F);q[2].extend(U)
def lift(f,*a,x=0,y=0,z=0,**k):
    # draw a thing somewhere higher than the ground
    n={m:len(v[0]) for m,v in K.M.items()};f(*a,**k)
    for m,v in K.M.items():b=n.get(m,0);v[0][b:]=[(p[0]+x,p[1]+y,p[2]+z) for p in v[0][b:]]
# ---- things on a building site ----
def crane(x,y,z,h,l,rot=0,load='stone'):
    box('beam',(x,y,z),(.4,.4,h));c,s=math.cos(rot),math.sin(rot);box('beam',(x+c*l*.32,y+s*l*.32,z+h),(l,.32,.34),rot);e=(x+c*l*.78,y+s*l*.78);box('iron',(*e,z+h-2.2),(.08,.08,2.2));box(load,(*e,z+h-3.1),(1.1,.8,.9),rot)
    for t in np.linspace(.1,.9,9):box('beam',(x+c*l*.4*t,y+s*l*.4*t,z+h-2.4*(1-t)),(.26,.26,.4))
def scaffold(p,q,z0,z1):
    # poles and decks along a wall from p to q
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.hypot(*d);u=d/L;r=math.atan2(d[1],d[0]);o=np.array((u[1],-u[0]));n=max(2,round(L/2.2))
    for k in range(n+1):c=p+d*k/n;box('beam',(*c,z0),(.22,.22,z1-z0),r)
    for z in np.arange(z0+2.4,z1,2.6):c=(p+q)/2;box('timber',(*c,z),(L+.5,1.0,.16),r);c=c+o*.4;box('beam',(*c,z+.9),(L+.4,.12,.12),r)
def scafround(x,y,r,z0,z1,a0=-2.9,a1=.5):
    n=max(4,int(r*(a1-a0)/2.0));P=[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(a0,a1,n+1)]
    for p in P:box('beam',(*p,z0),(.22,.22,z1-z0))
    for p,q in zip(P,P[1:]):
        L=math.dist(p,q);t=math.atan2(q[1]-p[1],q[0]-p[0]);c=((p[0]+q[0])/2,(p[1]+q[1])/2)
        for z in np.arange(z0+2.4,z1,2.6):box('timber',(*c,z),(L+.2,1.0,.16),t);box('beam',(*c,z+.9),(L+.2,.12,.12),t)
def shear(x,y,z,h,rot=0):
    # two leaning poles, a rope and a block
    for s in(-1,1):
        for t in np.linspace(0,1,14):box('beam',(x+s*h*.26*(1-t),y-h*.10*t,z+h*t-.1),(.30,.30,h/14+.2))
    box('iron',(x,y-h*.10,z+h*.42),(.09,.09,h*.58));box('stone',(x,y-h*.10,z+h*.42-.8),(1.1,.8,.8),rot)
def spiral(x,y,r,z0,z1,a0,a1,w=1.5):
    # the builders' ramp of earth and logs that winds up round a tower
    n=int(r*(a1-a0)/.9)
    for k in range(n):a=a0+(a1-a0)*(k+.5)/n;z=z0+(z1-z0)*(k+.5)/n;c=(x+r*math.cos(a),y+r*math.sin(a));box('earth',(*c,-.1),(w,1.15,z+.1),a,.04);box('plank',(*c,z),(w,1.0,.12),a)
def heap(x,y,s=1,seed=1,mat='stone'):
    r=np.random.default_rng(seed)
    for k in range(int(16*s)):a,d=r.uniform(0,6.3),r.uniform(0,1.5*s);b=r.uniform(.5,1.0);box(mat,(x+d*math.cos(a),y+d*.8*math.sin(a),max(0,(1.5*s-d)*.55)-.1),(b,b*.8,b*.6),a,.15)
def ragged(x,y,a,b,z,rot=0,seed=1,mat='stone',t=.8):
    # the last, uneven courses on top of a wall that is still going up
    r=np.random.default_rng(seed);co,si=math.cos(rot),math.sin(rot)
    for w,fx in((a,1),(b,0)):
        n=max(2,int(w/1.3))
        for s in(-1,1):
            h=r.uniform(.2,1.6)
            for k in range(n):
                h=float(np.clip(h+r.uniform(-.8,.8),0,1.9));u=((k+.5)/n-.5)*w;v=s*((b if fx else a)/2-t/2);p,q=(u,v) if fx else (v,u)
                if h>.15:box(mat,(x+p*co-q*si,y+p*si+q*co,z-.02),((w/n*.99,t,h) if fx else (t,w/n*.99,h)),rot)
def stump(x,y,a,b,z,seed=1,mat='stone',rot=0,wins=True,band=None):
    # a square tower as high as the masons have got
    box(mat,(x,y,-.1),(a,b,z+.1),rot);yy=z+.01;box('earth' if z<4.5 else 'black',(x,y,yy),(a-1.5,b-1.5,.02),rot);ragged(x,y,a,b,z,rot,seed,mat)
    if band:
        for q in np.arange(3.2,z-1,3.4):box(band,(x,y,q),(a+.2,b+.2,.4),rot)
    if wins:
        n=max(1,int(a/1.9))
        for q in np.arange(1.8,z-2.6,3.3):[window(x+((k+.5)/n-.5)*a*.86,y-b/2,q,.5,1.7,-PI/2,'black') for k in range(n)];window(x+a/2,y,q,.5,1.7,0,'black')
def rstump(x,y,r,z,seed=1,wins=True,n=22):
    lathe('stone',x,y,[(r*1.14,-.1),(r*1.03,z*.3),(r,z)],30);lathe('earth' if z<4.5 else 'black',x,y,[(r-.75,z+.01),(.02,z+.02)],20,False);g=np.random.default_rng(seed);h=.8
    for k in range(int(r*6)):
        a=2*PI*k/int(r*6);h=float(np.clip(h+g.uniform(-.7,.7),0,1.8))
        if h>.15:box('stone',(x+(r-.42)*math.cos(a),y+(r-.42)*math.sin(a),z-.02),(.84,2*PI*r/int(r*6)*1.0,h),a)
    if wins:
        for q in np.arange(1.8,z-2.4,3.2):[window(x+r*1.02*math.cos(a),y+r*1.02*math.sin(a),q,.5,1.7,a,'black') for a in LIT]
def rafters(x,y,w,d,z,h,rot=0,step=1.1):
    # a roof with only its frame up; the ridge runs along the local x axis
    co,si=math.cos(rot),math.sin(rot);R=lambda a,b:(x+a*co-b*si,y+a*si+b*co);n=max(3,round(w/step))
    for k in range(n+1):
        u=-w/2+w*k/n
        for s in(-1,1):
            for t in np.linspace(0,1,9):box('beam',(*R(u,s*d/2*(1-t)),z+h*t),(.2,max(.36,d/18),h/8+.1),rot)
        if k%2==0:box('beam',(*R(u,0),z+h*.45),(.16,d*.55,.18),rot)
    box('beam',(*R(0,0),z+h),(w+.4,.24,.26),rot)
def ladder(x,y,z0,z1,lean=1.0,ang=-PI/2):
    # against a face that looks toward ang
    ox,oy=math.cos(ang),math.sin(ang);n=max(4,int((z1-z0)/.5))
    for k in range(n):t=k/(n-1);m=(x+ox*lean*(1-t),y+oy*lean*(1-t),z0+(z1-z0)*t);box('beam',m,(.8,.10,.12),ang+PI/2);[box('beam',(m[0]-oy*s*.4,m[1]+ox*s*.4,m[2]-.1),(.11,.13,(z1-z0)/n+.12),ang+PI/2) for s in(-1,1)]

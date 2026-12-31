# Pieces for the buildings round a castle (barracks, armory, stables, mage tower, market), on top of house_kit.py.
# Same units, stone, light and scale as the castles. Every building stands with the middle of its ground at 0,0 and its front to -y.
from house_kit import *
import house_kit as H, cliff_kit as K
H.PLAIN.update({'bay':(.25,.105,.045,.55),'roan':(.42,.40,.40,.6),'cream':(.72,.60,.42,.6),'mane':(.045,.03,.025,.8),'straw':(.72,.52,.18,.95),'steel':(.42,.46,.52,.3),'leather':(.24,.12,.055,.75),'cobble':(.27,.28,.31,.95),'coal':(.03,.03,.035,.9),'red':(.50,.07,.04,.7),'green':(.16,.30,.07,.8),'orange':(.72,.30,.05,.7),'loaf':(.62,.36,.12,.8),'canvas':(.80,.76,.66,.9)})
H.METAL['steel']=.75
def style(stone,trim=None,floor=None):H.STYLE.update(stone=stone,trim=trim or stone,floor=floor or stone)
_all=H.material;DRY=('cobble','sand','earth','grass','straw','bay','roan','cream','mane','loaf','red','green','orange','coal','fire','ember','hearth')
H.material=K.material=lambda name,snow:_all(name,0 if name in DRY else snow)
class at:
    # with at(x,y,rot,s,z): everything built inside is scaled, turned and moved there
    def __init__(s,x,y,rot=0,k=1,z=0):s.p=(x,y,rot,k,z)
    def __enter__(s):s.n={m:len(q[0]) for m,q in K.M.items()};s.l=len(K.LAMPS)
    def __exit__(s,*e):
        x,y,r,k,z=s.p;c,i=math.cos(r)*k,math.sin(r)*k;T=lambda v:(x+v[0]*c-v[1]*i,y+v[0]*i+v[1]*c,z+v[2]*k)
        for m,q in K.M.items():n=s.n.get(m,0);q[0][n:]=[T(v) for v in q[0][n:]]
        K.LAMPS[s.l:]=[(T(p),w*k*k,c2) for p,w,c2 in K.LAMPS[s.l:]]
def rod(mat,p,q,r=.08,n=6):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);V=[]
    for c in(p,q):V+=[tuple(c+r*(u*math.cos(2*PI*k/n)+v*math.sin(2*PI*k/n))) for k in range(n)]
    add(mat,V,[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))])
def ground(a,b,mat='cobble',curb='stone',z=.08,c=0):
    yard(rect(a,b),z,mat)
    for x,y,w,d in((0,-b,2*a+.34,.34),(0,b,2*a+.34,.34),(-a,0,.34,2*b-.34),(a,0,.34,2*b-.34)):box(curb,(x,y,-.1),(w,d,.38))
def fence(p,q,h=1.2,mat='beam',n=None):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.hypot(*d);n=n or max(1,int(L/1.5));a=math.atan2(d[1],d[0]);c=(p+q)/2
    for k in range(n+1):m=p+d*k/n;box(mat,(m[0],m[1],0),(.24,.24,h+.15),a)
    for f in(.45,.88):box(mat,(c[0],c[1],h*f),(L,.12,.17),a)
def hay(x,y,rot=0,s=1,z=0):
    box('straw',(x,y,z),(1.5*s,.95*s,.85*s),rot,.05)
    for k in(-1,1):box('leather',(x+k*.4*s*math.cos(rot),y+k*.4*s*math.sin(rot),z-.01),(.09*s,.99*s,.88*s),rot,.04)
def barrel(x,y,s=1,z=0):lathe('timber',x,y,[(.34*s,z),(.45*s,z+.5*s),(.36*s,z+1.05*s)],12);[lathe('iron',x,y,[(r*s,z+q*s),(r*s,z+(q+.1)*s)],12,False) for r,q in((.42,.2),(.44,.72))]
def crate(x,y,s=1,rot=0,z=0):
    box('plank',(x,y,z),(1.0*s,1.0*s,.85*s),rot)
    for i in(-1,1):
        for j in(-1,1):box('timber',(x+.46*s*(i*math.cos(rot)-j*math.sin(rot)),y+.46*s*(i*math.sin(rot)+j*math.cos(rot)),z),(.16*s,.16*s,.92*s),rot)
def shield(x,y,z,r=.55,mat='cloth',rot=0,cross=0):
    # a round shield on a wall that faces the front, or a big one over crossed swords
    with at(x,y,rot,1,z):
        if cross:
            for i in(-1,1):
                rod('steel',(-i*r*1.45,-.10,-r*1.35),(i*r*1.45,-.10,r*1.45),.11*r+.03,4);rod('gold',(-i*r*1.45,-.12,-r*1.35),(-i*r*1.05,-.12,-r*.98),.10,6)
                b=np.array((-i*r*1.0,-.13,-r*.93));g=np.array((.36*r,0,-i*.36*r));rod('gold',b-g,b+g,.08,5)
        for m,q,o in(('iron',1,.14),(mat,.84,.20),('gold',.26,.27)):add(m,[(q*r*math.cos(2*PI*k/18),-o,q*r*math.sin(2*PI*k/18)) for k in range(18)],[tuple(range(18))])
        lathe_y('iron',0,-.02,0,r,.13)
def lathe_y(mat,x,y,z,r,t,n=18):
    V=[(x+r*math.cos(2*PI*k/n),y-o,z+r*math.sin(2*PI*k/n)) for o in(0,t) for k in range(n)];add(mat,V,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)])
def horse(x,y,rot=0,s=1,coat='bay',cloth=0,down=0,armor=0,z=0,mane='mane',rear=0):
    # stands along its own x axis, its head to +x
    with at(x,y,rot,s,z):
        ball(coat,-.05,0,1.62,1.05,.46,.50,16);ball(coat,.78,0,1.70,.46,.42,.52,14);ball(coat,-.85,0,1.70,.52,.47,.52,14)
        for i,(u,v) in enumerate(((.85,.24),(.85,-.24),(-.95,.26),(-.95,-.26))):
            k=.10*(1 if i%2 else -1);lathe(coat,u,v,[(.09,.18),(.10,.72),(.14,.85),(.22,1.5)],8);lathe('mane',u,v,[(.15,0),(.10,.22)],8)
        A=np.array((1.0,0,1.95));B=np.array((1.62,0,2.85)) if not down else np.array((1.85,0,1.55))
        for t in np.linspace(0,1,7):m=A+(B-A)*t;ball(coat,m[0],m[1],m[2],.34-.10*t,.27-.09*t,.36-.10*t,10)
        h=B+np.array((.36,0,-.10) if not down else (.28,0,-.42));ball(coat,*(B+np.array((.06,0,.04))),.26,.19,.26,10)
        for t in np.linspace(0,1,5):m=B+(h-B)*t*1.35;ball(coat if t<.95 else 'mane',m[0],m[1],m[2],.22-.06*t,.17-.04*t,.20-.05*t,10)
        for i in(-1,1):spike(B[0]-.02,B[1]+i*.11,B[2]+.16,.34,.07,coat,5)
        for t in np.linspace(0,1,9):m=A+(B-A)*t+np.array((-.24+.04*t,0,.20+.02*t));ball(mane,m[0],m[1],m[2],.17,.10,.22,7)
        for t in np.linspace(0,1,7):ball(mane,-1.36-.22*math.sin(t*2.4),0,1.95-1.15*t,.12+.05*math.sin(t*3),.11,.18,7)
        if cloth:
            ball('cloth',-.10,0,1.60,1.10,.54,.56,16);ball('cloth',.80,0,1.62,.50,.49,.58,14);ball('cloth',-.86,0,1.62,.57,.53,.58,14)
            for i in(-1,1):
                add('cloth',[(-1.35,i*.50,1.6),(1.18,i*.48,1.6),(1.22,i*.56,.72),(-1.40,i*.58,.72)],[(0,1,2,3),(3,2,1,0)]);add('gold',[(-1.40,i*.59,.72),(1.22,i*.57,.72),(1.22,i*.57,.84),(-1.40,i*.59,.84)],[(0,1,2,3),(3,2,1,0)])
            box('leather',(-.05,0,2.08),(.62,.60,.16));box('leather',(-.36,0,2.1),(.12,.5,.32))
        if armor:ball('steel',*(B+np.array((.10,0,.08))),.27,.21,.27,10);ball('steel',*(B+(h-B)*.6+np.array((.03,0,.05))),.20,.16,.19,8)
def dummy(x,y,rot=0,s=1):
    # a straw fighter to practice on
    with at(x,y,rot,s):
        rod('beam',(0,0,0),(0,0,1.3),.10);ball('straw',0,0,1.45,.40,.34,.58,12);ball('straw',0,0,2.25,.27,.27,.30,10);rod('straw',(-.95,0,1.72),(.95,0,1.72),.15,8);lathe('steel',0,0,[(.31,2.22),(.30,2.42),(.17,2.66),(.03,2.80)],12,False);box('leather',(0,0,1.18),(.84,.72,.13))
        shield(-.95,-.10,1.72,.46);rod('steel',(.95,-.12,1.55),(.98,-.42,2.9),.06,4)
def rack(x,y,rot=0,n=5,h=2.0,kind='spear'):
    with at(x,y,rot):
        w=n*.42
        for i in(-1,1):box('beam',(i*w/2,0,0),(.16,.5,h*.62))
        for q in(.25,.58):box('beam',(0,0,h*q),(w,.16,.14))
        for k in range(n):
            u=(k+.5)/n*w-w/2
            if kind=='spear':rod('timber',(u,-.18,.05),(u,.16,h*1.05),.05,5);spike(u,.17,h*1.04,.55,.10,'steel',4)
            else:rod('steel',(u,-.20,.10),(u,.10,h*.78),.075,4);rod('gold',(u-.20,.11,h*.78),(u+.20,.11,h*.78),.055,5);rod('leather',(u,.11,h*.78),(u,.15,h*.98),.06,5)
def anvil(x,y,rot=0,s=1,hot=1):
    with at(x,y,rot,s):
        lathe('timber',0,0,[(.52,0),(.48,.75)],12);box('iron',(0,0,.75),(.62,.46,.16));box('iron',(0,0,.9),(.36,.30,.26));box('iron',(0,0,1.14),(1.15,.50,.30));ball('iron',.62,0,1.30,.48,.17,.14,8)
        if hot:box('ember',(-.05,-.02,1.45),(.95,.13,.09),.35)
def grindstone(x,y,rot=0,s=1):
    with at(x,y,rot,s):
        for i in(-1,1):box('beam',(0,i*.34,0),(.95,.13,.95))
        n=20;V=[(.62*math.cos(2*PI*k/n),j*.15,1.05+.62*math.sin(2*PI*k/n)) for j in(-1,1) for k in range(n)];add('trim',V,[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]);rod('iron',(0,-.6,1.05),(0,.6,1.05),.07)
def ingots(x,y,rot=0,s=1,rows=3,mat='steel'):
    with at(x,y,rot,s):
        for r in range(rows):
            for k in range(rows-r+1):box(mat,((k-(rows-r)/2)*.42,0,r*.24),(.38,1.15,.22),0,.05)
def chimney(x,y,a,z0,z1,band='iron',hot=1,mat='stone'):
    # a tapering smith's stack with bands and fire in its mouth
    H=z1-z0;box(mat,(x,y,z0),(a*1.25,a*1.25,H*.30));box(mat,(x,y,z0+H*.28),(a*1.05,a*1.05,H*.60),0,.06*a);box(mat,(x,y,z1-.9),(a*1.22,a*1.22,.75));box('trim',(x,y,z1-1.02),(a*1.32,a*1.32,.16));box('trim',(x,y,z1-.16),(a*1.34,a*1.34,.18))
    if band:[box(band,(x,y,z0+H*q),(a*1.13,a*1.13,.24)) for q in(.40,.58,.76)]
    box('coal',(x,y,z1+.02),(a*.8,a*.8,.05))
    if hot:box('ember',(x,y,z1+.06),(a*.66,a*.66,.04));lathe('fire',x,y,[(a*.24,z1+.05),(a*.27,z1+.35),(.02,z1+1.0)],7,False);lamp((x,y-a*.2,z1+1.0),22)
def forge(x,y,z,w,h,ang=-PI/2,heat='lava'):
    # an open mouth full of fire in a wall that faces ang
    window(x,y,z,w,h,ang,'black');window(x+.05*math.cos(ang),y+.05*math.sin(ang),z+.02,w*.80,h*.66,ang,heat,False);ox,oy=math.cos(ang),math.sin(ang);window(x+.09*ox,y+.09*oy,z+.03,w*.46,h*.36,ang,'fire',False);lamp((x+1.1*ox,y+1.1*oy,z+h*.45),55)
def door(x,y,z,w,h,mat='plank'):
    window(x,y,z,w,h,-PI/2,'black');window(x,y-.03,z,w*.86,h*.93,-PI/2,mat,False);[box('iron',(x,y-.12,z+h*q),(w*.84,.05,.11)) for q in(.22,.58)]
def ironhall(x,y,w,d,z0,z1,h,rot=0,rows=1,band='iron',nwin=None,rm='roof',ww=.5,wh=1.5,cross=None):
    # a stone hall strapped with iron, under a steep roof; cross=(place along the ridge, width) adds a gabled front
    co,si=math.cos(rot),math.sin(rot);H=z1-z0;box('stone',(x,y,z0),(w,d,H),rot);box('stone',(x,y,z0),(w+.5,d+.5,min(.8,H*.2)),rot,.12);n=nwin or max(2,int(w/2))
    for k in range(n+1):a=k/n*w-w/2;[box(band,(x+a*co-s*d/2*si,y+a*si+s*d/2*co,z0),(.34,.30,H),rot) for s in(-1,1)]
    for s in(-1,1):[box(band,(x+s*w/2*co-j*d/2*si,y+s*w/2*si+j*d/2*co,z0),(.40,.40,H),rot) for j in(-1,1)]
    for q in((.52,) if rows==1 else (.36,.70)):box(band,(x,y,z0+H*q),(w+.16,d+.16,.24),rot)
    box('trim',(x,y,z1-.2),(w+.36,d+.36,.24),rot);out=rot-PI/2
    for r in range(rows):
        for k in range(n):a=(k+.5)/n*w-w/2;window(x+a*co+d/2*si,y+a*si-d/2*co,z1-(r+1)*(wh+.75)+.2,ww,wh,out)
        for k in(-1,1):window(x+w/2*co-k*d*.22*si,y+w/2*si+k*d*.22*co,z1-(r+1)*(wh+.75)+.2,ww,wh,rot)
    gable(x,y,w,d,z1,h,rot,.5,rm);window(x+w/2*co,y+w/2*si,z1+h*.16,.55,h*.42,rot);[box('trim',(x+(t-.5)*w*co,y+(t-.5)*w*si,z1+h-.02),(w/7*.6,.20,.30),rot) for t in np.linspace(.07,.93,7)]
    if cross:
        c,cw=cross;gx,gy=x+c*co+(d/2+.45)*si,y+c*si-(d/2+.45)*co;box('stone',(gx,gy,z0),(cw,1.6,H),rot);gable(gx,gy,1.6,cw,z1,h*.86,rot+PI/2,.35,rm)
        for s in(-1,1):box(band,(gx+s*cw/2*co+.8*si,gy+s*cw/2*si-.8*co,z0),(.34,.34,H),rot)
def lowwall(p,q,h=1.7,t=.7,spikes=True):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.hypot(*d);a=math.atan2(d[1],d[0]);c=(p+q)/2;box('stone',(c[0],c[1],0),(L,t,h),a);box('iron',(c[0],c[1],h*.52),(L,t+.12,.2),a);n=max(2,int(L/1.1))
    for k in range(n):
        m=p+d*(k+.5)/n;box('stone',(m[0],m[1],h),(L/n*.56,t,.5),a)
        if spikes and k%2==0:lathe('iron',m[0],m[1],[(.12,h+.5),(.02,h+1.2)],5,False)
def gem(x,y,z,s=1,mat='crystal',n=6):
    V=[(x+.0,y,z)]+[(x+r*s*math.cos(2*PI*k/n+o),y+r*s*math.sin(2*PI*k/n+o),z+h*s) for r,h,o in((.62,.75,.2),(.72,1.35,.2)) for k in range(n)]+[(x,y,z+2.7*s)];F=[(0,1+(k+1)%n,1+k) for k in range(n)]+[(1+k,1+(k+1)%n,1+n+(k+1)%n,1+n+k) for k in range(n)]+[(1+n+k,1+n+(k+1)%n,1+2*n) for k in range(n)];add(mat,V,F)
def hoop(x,y,z,r,tilt=0,face=0,mat='gold',t=.10,n=36):
    P=[]
    for k in range(n):a=2*PI*k/n;u,v,w=r*math.cos(a),r*math.sin(a)*math.cos(tilt),r*math.sin(a)*math.sin(tilt);P.append((x+u*math.cos(face)-v*math.sin(face),y+u*math.sin(face)+v*math.cos(face),z+w))
    for p,q in zip(P,P[1:]+P[:1]):rod(mat,p,q,t,5)
def awning(w,d,z,h,over=.45,n=11,y=0,mat='cloth',alt='canvas',drop=.75):
    # a pitched market canopy in stripes, with a scalloped edge
    W=w+2*over;b=d/2+over;s=W/n
    for k in range(n):
        x=-W/2+k*s;m=mat if k%2==0 else alt
        for q in(-1,1):add(m,[(x,y+q*b,z),(x+s,y+q*b,z),(x+s,y+q*b*.5,z+h*.58),(x,y+q*b*.5,z+h*.58)],[(0,1,2,3) if q<0 else (3,2,1,0)]);add(m,[(x,y+q*b*.5,z+h*.58),(x+s,y+q*b*.5,z+h*.58),(x+s,y,z+h),(x,y,z+h)],[(0,1,2,3) if q<0 else (3,2,1,0)])
        add(m,[(x,y-b,z),(x+s,y-b,z),(x+s,y-b-.02,z-drop*.7),(x+s/2,y-b-.02,z-drop),(x,y-b-.02,z-drop*.7)],[(0,4,3,2,1)])
    for q in(-1,1):add(mat,[(q*W/2,y-b,z),(q*W/2,y-b*.5,z+h*.58),(q*W/2,y,z+h),(q*W/2,y+b*.5,z+h*.58),(q*W/2,y+b,z)],[(0,1,2,3,4),(4,3,2,1,0)])
    box('beam',(0,y,z+h-.05),(W+.3,.16,.16));[lathe('gold',q*(W/2+.1),y,[(.05,z+h),(.17,z+h+.25),(.02,z+h+.75)],8,False) for q in(-1,1)]

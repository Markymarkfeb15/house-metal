# python cliff_castle.py design(A|B|C) out-prefix [castle level 1..6] [snow 0|1] [ppu] [samples]  -> out.png, out-roof.png and the rock's light with and without the castle (out-lit1.png, out-lit0.png) for cliff_pack.py ; an out-prefix ending in .json writes only the rock's shape for the game (HM_CRAG_ROCK in landscape.js)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import math,numpy as np
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cliff_kit import *
import cliff_kit as K
D,OUT=sys.argv[1:3];LEVEL=int(sys.argv[3]) if len(sys.argv)>3 else 6;STAGE=max(1,LEVEL-3);SNOW=int(sys.argv[4]) if len(sys.argv)>4 else 0;PPU=float(sys.argv[5]) if len(sys.argv)>5 else 14;SPP=int(sys.argv[6]) if len(sys.argv)>6 else 32
def inside(t,x,y):
    (cx,cy),(rx,ry)=t[0],t[1];return (abs((x-cx)/rx)**2.8+abs((y-cy)/ry)**2.8)**(1/2.8)
PAD={'D':(0,25.6,6.5)}.get(D,(0,-99,1))  # level ground for the light
WILD=False  # the game's mountain: ledges as nature left them, broken and sloping, because at the low levels nothing stands on them yet
def wild_ledge(h,x,y,t):
    (cx,cy),(rx,ry),z=t;hi=smooth(4,9,z);u=(x-cx)/rx;w=(y-cy)/ry;s=cx*1.7+z*3.1
    q=inside(t,x,y)+(fbm(x*.23+s,y*.23,4)-.5)*.95+(fbm(x*.7+s,y*.7+3,3)-.5)*.30;f=1-smooth(.92,1.12+.55*fbm(x*.3+s+9,y*.3,3),q)
    m=.72 if D=='C' else 1.;horn=m*np.clip(ridged(x*.20*m+s,y*.17*m+s,4)-.22,0,None)*smooth(-.35,.75,w)*(5.0+z*.08)*(1-.8*np.exp(-((x-PAD[0])**2+(y-PAD[1])**2)/PAD[2]**2))      # crags along the back of the ledge
    scree=(ridged(x*.33*m+s,y*.33*m,3 if D=='C' else 4)-.45)*2.1*m+(fbm(x*.9,y*.9+s,3)-.5)*1.1;slope=1.7*w-.8*u*math.sin(s)  # it slopes to the front and to one side
    scree=scree*(1-.75*np.exp(-((x-PAD[0])**2+(y-PAD[1])**2)/PAD[2]**2));return h+(z+horn+scree+slope-.6-h)*f
def terraces(h,x,y,T,edge=.16,rough=.10):
    if WILD:
        for t in T:
            if t[2]>4:h=wild_ledge(h,x,y,t)
        T=[t for t in T if t[2]<=4]
    for t in T:
        q=inside(t,x,y)+(fbm(x*.45+t[2],y*.45,3)-.5)*rough*2;f=1-smooth(1.0,1.0+edge,q);h=h+(t[2]-h)*f
    return h
def crag(x,y,peaks,amp=5):
    # peaks: x,y,height,reach,sharp ; the highest wins, cut by vertical ribs
    wx=x+(fbm(x*.16+3,y*.16,4)-.5)*7;wy=y+(fbm(x*.16+50,y*.16+9,4)-.5)*7;h=0
    for px,py,z,r,p in peaks:d=np.hypot(wx-px,(wy-py)*1.0)/r;h=np.maximum(h,z*np.clip(1-d,0,None)**p)
    n=ridged(x*.13+11,y*.10+4,5)-.42;n2=ridged(x*.42+20,y*.30+8,4)-.4
    return np.maximum(-1.5,h+n*np.minimum(amp,h*.45)+n2*np.minimum(1.6,h*.16)-1.2)
def ward(pts,z0,z1,r=1.35,up=2.6,roofs='cone',**k):
    # a curtain wall through the points with a tower at each, unless the point says None
    for a,b in zip(pts,pts[1:]):wall(a[:2],b[:2],z0-3,z1,ban=k.get('ban',0))
    for n,p in enumerate(pts):
        if len(p)>2:tower(p[0],p[1],p[2],z0-3.5,z1+p[3],p[4] if len(p)>4 else roofs,fl=len(p)>5 and p[5])
def climb(f,pts,w=1.5,fires=0,y0=6.):
    # a stair cut along the cliff's face: x and z are given, y is where the cliff reaches that height
    P=[]
    for (xa,za),(xb,zb) in zip(pts,pts[1:]):
        n=max(3,int(abs(xb-xa)/.5))
        for k in range(n):
            q=k/n;x=xa+(xb-xa)*q;z=za+(zb-za)*q;y=y0
            while float(f(np.array(x),np.array(y)))<z and y<40:y+=.1
            P.append([x,y,z])
    Y=np.array([p[1] for p in P]);Y=np.convolve(np.pad(Y,3,'edge'),np.ones(7)/7,'valid')-.7
    for k,p in enumerate(P):
        d=.0 if k+1==len(P) else math.atan2(Y[k+1]-Y[k],P[k+1][0]-p[0]);box('floor',(p[0],Y[k],p[2]-3),(.62,w,3),d)
        box('stone',(p[0]+math.sin(d)*w/2,Y[k]-math.cos(d)*w/2,p[2]-3.4),(.62,.34,3.95+(.32 if k%2 else 0)),d)
        if fires and k%fires==fires//2:brazier(p[0]+math.sin(d)*w/2,Y[k]-math.cos(d)*w/2,p[2]+.5,.5)
def keep(x,y,z,w,d,h,s=1,rows=3,spire=0):
    hall(x,y,w,d,z-1,z+h,3.6*s,rows=rows,nwin=max(3,int(w/1.7)),ww=.55*s,wh=1.7*s)
    for a in(-1,1):
        for b in(-1,1):tower(x+a*w/2,y+b*d/2,1.25*s,z-2,z+h+(2.4 if b<0 else 4.2)*s,rh=5*s)
    banner(x,y-d/2,z+h-.6,1.7*s,5.2*s,off=.3)
    if spire:tower(x+w*.10,y+d*.1,2.1*s,z+h-1,z+h+spire,rh=8.5*s,lit=(-2.3,-1.75,-1.2,-.7),fl=True,ban=3.2*s)
def guardian(x,y,z,q):
    # a crowned knight in stone, hands on the pommel of a great sword, a shield on the outer arm
    box('stone',(x,y,z),(4.6,4.2,1.3));box('trim',(x,y,z+1.3),(4.2,3.8,.35));b=z+1.6
    for s in(-1,1):lathe('statue',x+s*.72,y-.15,[(.80,b),(.62,b+.9),(.58,b+3.0),(.74,b+3.5),(.62,b+4.2),(.85,b+6.6)],14)  # legs in mail
    lathe('statue',x,y+.15,[(1.75,b+3.2),(1.62,b+5.2),(1.28,b+7.4),(1.22,b+8.2),(1.55,b+9.8),(1.72,b+10.9),(1.45,b+11.7),(.62,b+12.1),(.60,b+12.5)],22)  # surcoat and chest
    lathe('trim',x,y+.15,[(1.30,b+7.5),(1.42,b+7.7),(1.42,b+8.0),(1.28,b+8.2)],22,False)
    lathe('statue',x,y,[(.66,b+12.3),(.84,b+12.9),(.86,b+13.8),(.72,b+14.5),(.40,b+14.9),(.02,b+15.1)],18)  # helm
    box('black',(x,y-.82,b+13.45),(1.0,.14,.16));box('statue',(x,y-.86,b+12.7),(.16,.16,1.9))
    lathe('gold',x,y,[(.90,b+14.0),(.96,b+14.35)],18,False)
    for k in range(8):a=2*math.pi*(k+.5)/8;box('gold',(x+.92*math.cos(a),y+.92*math.sin(a),b+14.3),(.14,.26,.5),a)
    for s in(-1,1):
        lathe('statue',x+s*1.72,y+.05,[(.55,b+10.2),(.82,b+10.8),(.80,b+11.5),(.35,b+12.0),(.02,b+12.05)],12)
        for k in range(8):  # upper arm down, forearm in to the hilt
            t=k/7;px=x+s*(1.85-.05*t);box('statue',(px,y-.15-.35*t,b+10.6-2.3*t-.6),(.72,.78,.9))
            box('statue',(x+s*(1.78-1.45*t),y-.55-.95*t,b+7.8+.45*t),(.55,.60,.62),s*.5)
    box('statue',(x,y-1.62,b+.1),(.62,.20,7.6));box('trim',(x,y-1.76,b+.6),(.14,.10,6.6));box('gold',(x,y-1.62,b+7.7),(2.3,.36,.40));lathe('statue',x,y-1.62,[(.17,b+8.1),(.17,b+9.2),(.32,b+9.4),(.32,b+9.7),(.03,b+9.9)],10)
    sx=x+q*2.05;w=1.15;P=[(-w,1.5),(-w,0),(-w*.8,-1.5),(0,-2.9),(w*.8,-1.5),(w,0),(w,1.5)];add('trim',[(sx+a*1.14,y-.95,b+7.2+c*1.1) for a,c in P],[tuple(range(7))]);add('cloth',[(sx+a,y-1.03,b+7.2+c) for a,c in P],[tuple(range(7))]);add('gold',[(sx+a,y-1.10,b+7.0+c) for a,c in((0,-.75),(.5,0),(0,.75),(-.5,0))],[(0,1,2,3)])
def court(x,z,n,k=1,y=-1.4):
    # the yard behind the first gate at the low levels: 1 a fence, 2 a low plain wall, 3 a wall with two towers and a small gatehouse
    Q=lambda s,P:[(x+s*a*k,b) for a,b in P];A=[(2.0/k,y),(7.4,y+.9),(11.6,5.0),(12.4,8.4)]
    if n==1:
        timbergate(x,y,z)
        for s in(-1,1):palisade(Q(s,A)[::s],2.5,z)
    elif n==2:
        for s in(-1,1):
            W=Q(s,A)[::s]
            for a,b in zip(W,W[1:]):wall(a,b,z-3,z+2.6,slits=False)
            box('stone',(x+s*2.0,y-.1,z-2),(1.3,1.5,7.0));box('stone',(x+s*2.0,y-.1,z+5.0),(1.6,1.8,.4))
        box('stone',(x,y,z+3.6),(3.2,.9,1.0));box('wood',(x-1.25,y-.9,z),(.2,1.7,3.2),.3);banner(x,y-.5,z+4.5,1.0,1.9,off=.1)
    else:
        gatehouse(x,y,z,.85)
        for s in(-1,1):ward([(x+s*2.7,y+.1),(x+s*7.6*k,y+1.1,1.15,.7,'flat'),(x+s*12.0*k,5.4,1.35,1.9,'flat')][::s],z,z+3.5)
def mill():
    # a mill at the river's edge
    hut(8.0,-.6,0,4.4,3.0,2.7,2.3,-.12);wheel(4.6,-1.2,1.7,2.1,.9);box('wood',(6.0,-1.0,1.6),(2.6,.22,.22))
if D=='A':
    # The climbing citadel at Marrowkeep: walled courts up the cliff, joined by a stair lit with fires.
    # Stage 1: the gate court and the hall court. 2: the high court, the outer tower and its bridge. 3: the great keep and the fires all the way up.
    T=[((0,5.2),(13.5,6.6),1.5),((-7,15.5),(8.6,4.9),10.5),((7.4,22.5),(8.2,4.8),19.5),((-2.5,32),(9.4,6.0),30)]+[((17.6,14.6),(2.5,2.3),15.5)]
    P=[(-2,36,48,30,1.25),(-13,26,30,19,1.2),(12,29,36,21,1.15),(18,14,21,9.5,.8),(-20,17,15,13,1.2),(21,24,20,13,1.2),(0,14,14,20,1.0)]
    f=lambda x,y:terraces(crag(x,y,P)*smooth(-3.5,7,y+abs(x)*.10),x,y,T)
    if LEVEL==1:  # a fence, one plain tower and a hut under the bare cliff
        court(0,1.5,1);tower(6.4,6.2,1.7,0,9.2,rh=4.6,fl=True);hut(-5.6,6.0,1.5,rot=.10);hut(.4,8.8,1.5,3.6,2.6,2.3,2.0,-.08)
    elif LEVEL==2:  # a low stone wall and a hall
        court(0,1.5,2);tower(7.6,6.6,1.8,0,11.4,rh=5.4,fl=True,ban=2);hall(-5.4,6.4,6.6,3.6,1.5,5.0,2.5);hut(1.6,9.0,1.5,3.8,2.6,2.3,2.0)
    elif LEVEL==3:  # a proper gate, and a first post on the ledge above
        court(0,1.5,3);hall(-7.0,5.8,6.4,3.4,1.5,5.4,2.6);hall(7.4,5.6,4.4,3,1.5,4.8,2.1,rot=.10);tower(2.6,8.8,1.7,0,12.4,rh=5.6,fl=True,ban=2.2)
        stairs([(10.6,8.4,1.6),(11.6,11.6,5.2),(5.0,12.6,8.4),(.8,14.2,10.5)]);ward([(-13.4,13.2),(-6.2,11.0),(-1.6,12.2)],10.5,12.4);lookout(-4.2,14.6,10.5,5.2);hut(-9.4,15.8,10.5,4.4,2.8)
    else:
        gatehouse(0,-1.4,1.3)
        for s in(-1,1):ward([(s*4.1,-1.3),(s*9.0,.6,1.35,1.6),(s*13.0,5.6,1.5,3.4)],1.5,6.4)
        hall(-7.2,5.0,5,3,1.5,5.0,2.2);hall(7.6,5.4,4.2,3,1.5,4.6,2.0,rot=.12);hall(2.2,8.4,3.2,2.6,1.5,5,1.9)
        ward([(-15.0,16.4,1.45,4.5),(-12.0,11.4,1.35,2.4),(-6.2,10.3),(-.6,11.6,1.6,6.2,'cone',True)],10.5,14.6,ban=1)
        hall(-8.0,16.6,8.4,4.2,10.5,16.8,3.4,rows=1,ww=.6,wh=2.8)
        stairs([(10.6,8.4,1.6),(11.6,11.6,5.2),(5.0,12.6,8.4),(.8,14.2,10.5)])
        if STAGE>1:
            ward([(-.8,22.6,1.3,2.6),(2.6,18.2),(8.2,17.4,1.5,3.2),(13.2,19.0),(15.4,23.2,1.55,5.6,'cone',True)],19.5,23.4,ban=1)
            hall(7.6,23.6,7.2,4.0,19.5,25.4,3.8,rows=1,ww=.6,wh=2.8);tower(11.9,24.6,1.6,18,31.5,rh=7.5,fl=True)
            bridge((13.6,18.6),(17.4,15.2),19.0,1,1.7,.7,foot=lambda x,y:10);tower(17.7,14.6,1.9,12,24.5,rh=6.6,fl=True,ban=2.6)
            stairs([(-2.6,17.6,10.6),(-3.6,20.8,15),(-.2,21.6,19.5)])
        if STAGE>2:
            ward([(-11.6,33,1.5,4.6),(-8.6,27.4,1.4,2.6),(-2.4,26.0),(3.4,27.0,1.4,3.0),(6.8,32.4,1.5,5.4)],30,33.8,ban=1)
            keep(-2.4,33,30,8.6,5.6,12.5,1.08,3,spire=9.5)
            stairs([(3.6,25.8,19.6),(6.6,28.6,25),(4.2,30,30)])
        if STAGE>1:
            tower(-15.5,24.0,1.7,14,28 if STAGE==2 else 30.5,rh=6.5,fl=True,ban=2.4)
            climb(f,[(-12.5,12.5),(-17.2,17.5),(-13.0,22.0)]+([(-5.4,29.6)] if STAGE>2 else []),fires=6 if STAGE>2 else 0,y0=17.5)
    view=(-29.5,29.5,-5,75);X=(-30,30,-7,60)
if D=='B':
    # The waterfall castle at Hearthwick: two castles on twin crags, a great bridge between them, the falls below.
    # Stage 1: the river gate and the hall on the left crag. 2: the right crag's ward and the great bridge. 3: the high keep, the tall towers, the bridge lamps and the lower crossing.
    T=[((-11,4.6),(9.0,5.8),1.5),((-12.8,20),(7.6,6.4),21),((12.8,21.5),(8.6,6.8),25),((13.2,8.5),(5.6,3.6),9)]
    P=[(-13.6,21,34,15.5,.72),(13.6,23,40,17,.72),(0,46,46,24,1.1),(-24,14,14,11,1.1),(25,16,16,12,1.1),(13.6,8,13,9,.8),(-11,4,3,12,.6)]
    gorge=lambda x,y:1-.95*np.exp(-np.abs((x-.4)/5.3)**3)*smooth(29.5,28.2,y)
    f=lambda x,y:terraces(np.where((np.abs(x-.4)<5.6)&(y>28),np.minimum(crag(x,y,P,4),29+(y-29)*2.6+np.abs(x-.4)*1.2),crag(x,y,P,4))*smooth(-4,5,y+abs(x)*.05)*gorge(x,y),x,y,T,.13)
    # the falls: over the lip, down the gorge in two leaps, into a pool among the rocks
    path=[(33.6,35.4),(30.6,35.2),(29.2,34.4),(28.4,31.5),(27.9,22),(27.2,15.6),(26.0,14.6),(24.0,14.2),(23.2,13.0),(22.6,6),(21.8,2.2),(17,1.7),(12,1.3),(6,1.0),(1.6,.75)];V=[];F=[]
    for (ya,za),(yb,zb) in zip(path,path[1:]):
        for k in range(8):
            q=k/8;y=ya+(yb-ya)*q;z=za+(zb-za)*q;w=2.3+.05*max(0,34-z)+(0 if y>22 else (22-y)*.05);V+=[(.4+u*w,y-.45*(1-u*u),z+.12*math.sin(k*2+u*5)) for u in(-1,-.5,0,.5,1)]
    m=len(V)//5
    for k in range(m-1):F+=[(5*k+j,5*k+5+j,5*k+6+j,5*k+1+j) for j in range(4)]
    add('water',V,F);lathe('water',.4,3.2,[(.1,.85),(4.5,.80)],28,False)
    if LEVEL<4:
        for x,y,z,s in((-2.6,29.2,32.4,2.6),(3.3,29.4,32.2,2.8),(-1.6,30.6,34.6,1.9),(.6,31.0,34.9,2.1),(2.4,30.7,34.5,1.8)):box('rubble',(x,y,z),(s,s*.9,s),x*1.7,.45)
    else:
        if STAGE==1:
            for x,y,z,s in((-2.6,29.2,32.4,2.6),(3.3,29.4,32.2,2.8),(-1.6,30.6,34.6,1.9),(.6,31.0,34.9,2.1),(2.4,30.7,34.5,1.8)):box('rubble',(x,y,z),(s,s*.9,s),x*1.7,.45)
        # the water gate: a carved arch in the cliff where the river comes out
        if STAGE>1:
            A=[(-4.4,0),(-2.7,0),(-2.7,2.6)]+[(2.7*math.cos(t),2.6+2.7*math.sin(t)) for t in np.linspace(math.pi,0,15)[1:-1]]+[(2.7,2.6),(2.7,0),(4.4,0),(4.4,6.6),(0,9.2),(-4.4,6.6)]
            n=len(A);yy=30.3;add('stone',[(.4+a,yy,34.2+b) for a,b in A]+[(.4+a,yy+6,34.2+b) for a,b in A],[tuple(range(n))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)])
            add('black',[(-2.4,yy+3.6,34),(3.2,yy+3.6,34),(3.2,yy+3.6,41),(-2.4,yy+3.6,41)],[(0,1,2,3)])
            for a,b in zip(np.linspace(0,math.pi,14),np.linspace(0,math.pi,14)[1:]):m=(a+b)/2;box('trim',(.4+3*math.cos(m),yy-.15,36.6+3*math.sin(m)),(.6,.5,.6))
            for s in(-1,1):box('stone',(.4+s*4.5,yy,30),(1.5,1.7,11.4));cone(.4+s*4.5,yy,.85,41.4,4);window(.4+s*4.5,yy-.85,37.6,.45,1.4,-math.pi/2)
            gable(.4,yy+2.4,5.6,8.8,40.8,3.2,math.pi/2,.5,end='trim')
    for y,z,n,w in((25.0,14.4,16,2.8),(20.4,1.9,30,3.6)):  # spray where the water lands
        for k in range(n):
            r=K.rng.uniform(.35,.95);lathe('foam',.4+K.rng.uniform(-w,w),y-K.rng.uniform(0,2.6),[(.02,z-r*.4),(r*.8,z),(r,z+r*.5),(r*.7,z+r),(.02,z+r*1.25)],10,False)
    for a in np.linspace(math.pi*.95,math.pi*2.05,14):box('rubble',(.4+4.8*math.cos(a),3.2+4.1*math.sin(a),-.6),(1.4,1.1,1.6+.5*math.sin(a*7)),a*3,.25)
    for x,y,s in((-2.6,9.5,1.5),(3.6,11.5,1.7),(-2.9,15.5,1.8),(3.2,17.5,1.4),(1.9,6.6,.9)):box('rubble',(x,y,.2),(s,s*.8,s*1.1),x*2,.3)
    if LEVEL==1:  # a fenced yard beside the falls: one plain tower and a hut
        court(-11,1.5,1,.72);tower(-15.6,5.8,1.65,0,9.0,rh=4.6,fl=True);hut(-9.4,6.2,1.5,rot=-.06)
    elif LEVEL==2:  # a low wall, a hall and the mill on the river
        court(-11,1.5,2,.72);tower(-16.2,6.2,1.75,0,11.2,rh=5.4,fl=True,ban=2);hall(-10.6,6.6,5.6,3.4,1.5,4.8,2.4);mill()
    elif LEVEL==3:  # the river gate, and a first post up on the left crag
        court(-11,1.5,3,.72);hall(-14.4,6.0,5.0,3.2,1.5,5.2,2.3);tower(-8.4,7.2,1.65,0,12.2,rh=5.6,fl=True,ban=2.2);mill()
        stairs([(-15.6,8.2,1.6),(-18.4,11.0,8),(-19.6,15.0,15),(-19.0,18.4,21)],1.2);ward([(-17.4,15.4),(-11.8,13.8),(-7.8,15.6)],21,22.8);lookout(-9.8,17.6,21,5.0);hut(-14.6,18.6,21,4.2,2.8)
    else:
        gatehouse(-11,-1.6,1.3);ward([(-15.1,-1.4),(-19.6,3.4,1.4,3)],1.5,6);ward([(-6.9,-1.4),(-4.2,2.2,1.4,3.6)],1.5,6);hall(-15,5.6,4.4,3,1.5,5,2.1);hall(-8.4,5.6,4,2.8,1.5,4.8,2)
        stairs([(-15.6,8.2,1.6),(-18.4,11.0,8),(-19.6,15.0,15),(-19.0,18.4,21)],1.2)
        # the left crag: the great hall over the gorge
        up=0 if STAGE==1 else 1
        ward([(-20.2,21,1.5,2.6+1.8*up),(-17.8,14.6,1.35,2.6),(-11.8,13.4),(-6.2,15.6,1.7,4.2+3.3*up,'cone',True)],21,25.2,ban=up)
        hall(-13,21.6,8,4.4,21,28,3.8,ww=.6,wh=3)
        tower(-16.6,24.6,1.7 if STAGE<3 else 2.1,19,{1:31,2:34,3:40}[STAGE],rh=7 if STAGE<3 else 9,fl=STAGE>1,ban=3)
        # the right crag
        if STAGE==1:
            tower(12.8,20.5,2.3,22,33.5,rh=7.5,fl=True,ban=3);ward([(8.4,17.4),(12.6,16.4),(17,17.6)],25,27.4);hall(13.2,9.0,4.6,3,9,12.4,2.2)
        else:
            ward([(7.8,9.4,1.4,3.2),(9.8,5.4),(16.2,5.2,1.5,2.4,'cone',True),(18.8,9.4)],9,12.8,ban=1);hall(13.2,9.4,5,3,9,13,2.4)
            ward([(5.6,17,1.75,5.5+3*(STAGE>2),'cone',True),(11.0,14.6),(17.0,15.2,1.4,2.8),(21.2,21.4,1.5,3+2*(STAGE>2))],25,29.2,ban=1)
            if STAGE==2:keep(13.2,23,25,8.4,5.6,8.4,.95,2)
            else:keep(13.2,23,25,9.0,5.9,13,1.1,3,spire=11)
            # the great bridge over the falls
            bridge((-5.4,17.4),(4.6,17.8),24.4,1,3.2,1.3,foot=lambda x,y:14,rise=5.2)
            for x in(-3.9,-.4,3.2):
                for s in(-1,1):
                    if STAGE>2:brazier(x,17.6+s*1.45,24.9,.62)
            banner(-.4,15.95,24.6,1.5,2.6,off=.16)
        if STAGE>2:
            bridge((-4.0,3.6),(7.6,8.6),7.4,2,2.0,.8,foot=lambda x,y:0,z2=9.2)
    lamp((.4,24,5),500,(.6,.8,1))
    view=(-29.5,29.5,-5,68);X=(-33,33,-8,62)
if D=='C':
    # The Gate of the mountain (Mark, Dec 28): a gate carved into the cliff, wards above it, and the keep on the summit.
    # Stage 1: the gate, its forecourt and a first ward. 2: the stone guardians, both wings, the galleries and a keep. 3: the high keep with its spire, the outer towers and the fires.
    T=[((0,2.4),(14.5,5.4),2.6),((0,20.5),(16.5,5.6),30)]+[((0,30),(9.6,6.2),37)]
    P=[(0,34,50,33,1.0),(-20,20,30,16,.9),(20,21,33,17,.9),(-27,12,14,10,1),(27,12,15,10,1)]
    def f(x,y):
        h=crag(x,y,P,5)*smooth(3.5,12,y+abs(x)*.03+(fbm(x*.3,y*.1,3)-.5)*3);h=np.maximum(h,crag(x,y,[(0,2,3.5,24,.7)],1));h=terraces(h,x,y,T)
        # the carved bay for the great gate
        b=smooth(6.4,5.6,abs(x))*smooth(16.2,15.6,y)
        if WILD:  # a cleft in the cliff with a slope of fallen rock at its back
            d=(ridged(x*.34+5,y*.10+h*.05,4)-.45)*3.2+(fbm(x*.8,y*.5,3)-.5)*1.6;b=smooth(6.6+d*.5,4.9+d*.5,abs(x))*smooth(17.2+d,12.4+d,y);h=h+(fbm(x*.24,y*.18+2,3)-.5)*3.2*smooth(6,12,h)
        return h+(np.minimum(h,2.6)-h)*b
    if LEVEL<4:
        # a small house of stone shuts the mouth of the cave; it grows with each level until the great gate is cut
        W=5.75;H,aw,ah,fy={1:(5.0,1.25,2.0,12.6),2:(8.6,1.7,3.4,12.2),3:(13.6,2.4,6.4,11.6)}[LEVEL];z=2.6;rh={1:3.2,2:3.8,3:4.2}[LEVEL]
        Q=[(-W,0),(-aw,0),(-aw,ah)]+[(aw*math.cos(t),ah+aw*1.25*math.sin(t)) for t in np.linspace(math.pi,0,15)[1:-1]]+[(aw,ah),(aw,0),(W,0),(W,H),(-W,H)]
        add('stone',[(a,fy,z+b) for a,b in Q],[tuple(range(len(Q)))]);add('floor',[(-aw,fy-.3,z+.15),(aw,fy-.3,z+.15),(aw,fy+2.6,z+.15),(-aw,fy+2.6,z+.15)],[(0,1,2,3)])
        add('hearth',[(-aw*.8,fy+2.4,z),(aw*.8,fy+2.4,z),(aw*.8,fy+2.4,z+ah*.9),(-aw*.8,fy+2.4,z+ah*.9)],[(0,1,2,3)]);add('black',[(-aw-.2,fy+2.6,z),(aw+.2,fy+2.6,z),(aw+.2,fy+2.6,z+ah+aw*1.4),(-aw-.2,fy+2.6,z+ah+aw*1.4)],[(0,1,2,3)]);lamp((0,fy+1.2,z+ah*.6),130*LEVEL)
        for a,b in zip(np.linspace(0,math.pi,14),np.linspace(0,math.pi,14)[1:]):m=(a+b)/2;box('trim',(aw*1.12*math.cos(m),fy-.12,z+ah+aw*1.38*math.sin(m)-.2),(.5,.5,.5))
        gable(0,(fy+17.2)/2,17.2-fy,2*W,z+H,rh,math.pi/2,.45,'thatch' if LEVEL==1 else 'roof')
        for q in(-1,1):
            if LEVEL>1:window(q*(aw+1.7),fy-.02,z+H*.55,.55,1.5,-math.pi/2)
            if LEVEL>2:box('stone',(q*5.7,fy-.4,z),(1.3,1.5,H+.4));cone(q*5.7,fy-.4,.8,z+H+.4,3.8);banner(q*4.1,fy-.1,z+H-.6,1.1,4.2,off=.12);brazier(q*3.3,fy-2.0,z,.8)
        if LEVEL>1:banner(0,fy-.1,z+H+1.6,1.1,2.4,off=.14)
        window(0,fy-.02,z+H-1.1,.6,1.7,-math.pi/2) if LEVEL>2 else None
        if LEVEL==1:court(0,2.6,1,.92,-3.6);tower(8.6,4.2,1.65,0,9.6,rh=4.6,fl=True);hut(-8.2,4.4,2.6,rot=.08)
        if LEVEL==2:court(0,2.6,2,.92,-3.6);tower(9.4,4.6,1.75,0,12.2,rh=5.4,fl=True,ban=2);hall(-9.0,4.6,5.4,3.4,2.6,6.2,2.4)
        if LEVEL==3:court(0,2.6,3,.92,-3.6);hall(-9.6,4.4,5.2,3.2,2.6,6.8,2.4);hall(9.6,4.4,5.2,3.2,2.6,6.8,2.4)
    else:
        fy=11.4;W=5.8;H=24
        P2=[(-W,0),(-3.6,0),(-3.6,10)]+[(3.6*math.cos(t),10+5.6*math.sin(t)) for t in np.linspace(math.pi,0,17)[1:-1]]+[(3.6,10),(3.6,0),(W,0),(W,H),(0,H+4.6),(-W,H)]
        add('stone',[(a,fy,2.4+b) for a,b in P2],[tuple(range(len(P2)))]);add('trim',[(a*1.04,fy-d,2.4+H+b) for d in(.45,-.2) for a,b in((-W,-.2),(0,4.5),(W,-.2),(W,.5),(0,5.3),(-W,.5))],[(0,1,4,5),(1,2,3,4),(5,4,10,11),(4,3,9,10)])
        add('black',[(-3.7,fy+3.4,2.4),(3.7,fy+3.4,2.4),(3.7,fy+3.4,19),(-3.7,fy+3.4,19)],[(0,1,2,3)])
        lamp((0,fy+1.6,8.5),700);lamp((0,fy+2.9,4.2),160)
        add('floor',[(-3.7,fy,2.95),(3.7,fy,2.95),(3.7,fy+3.4,2.95),(-3.7,fy+3.4,2.95)],[(0,1,2,3)])
        # the hall inside: columns, and light from its far door
        for k in range(4):lathe('trim',(-1.35 if k%2 else 1.35)*(1+(k//2)*.7),fy+3.1,[(.3,2.4),(.22,3),(.22,9),(.34,9.6)],10)
        add('hearth',[(-.95,fy+3.35,2.4),(.95,fy+3.35,2.4)]+[(.95*math.cos(t),fy+3.35,5.6+1.25*math.sin(t)) for t in np.linspace(0,math.pi,9)],[tuple(range(11))])
        for q in(-1,1):box('stone',(q*3.65,fy+1.7,2.4),(.5,3.4,14),0)
        for r,d in((3.6,.0),(4.15,-.28),(4.7,-.56)):
            for a,b in zip(np.linspace(0,math.pi,20),np.linspace(0,math.pi,20)[1:]):
                m=(a+b)/2;box('trim',(r*1.03*math.cos(m),fy+d,12.3+(r*1.03+2.0)*math.sin(m)-.2),(.62,.7,.62))
            for s in(-1,1):lathe('trim',s*(r+.1),fy+d,[(.42,2.4),(.42,3),(.28,3.2),(.28,11.8),(.42,12.1),(.42,12.6)],12)
        box('gold',(0,fy-.7,18.9),(.9,.5,1.3));box('gold',(0,fy-.85,19.2),(1.5,.3,.45))
        for q in(-1,1):
            box('stone',(q*5.9,fy-.4,2.4),(1.5,1.8,H+.4),0);cone(q*5.9,fy-.4,.9,2.8+H,5)
            banner(q*5.9,fy-1.3,24.5,1.3,8.5,off=.12)
            if STAGE>1:guardian(q*9.6,7.4,1.6,q)
            if STAGE>2 or q<9:
                for y in((2.4,-2.6) if STAGE>2 else (2.4,)):brazier(q*4.0,y+3.4,2.6)
        for k in range(5):window(-3.2+k*1.6,fy,20.2,.62,2.4,-math.pi/2)
        if STAGE>1:banner(0,fy,26.6,1.6,3.4,off=.2)
        for k in range(9):box('floor',(0,10.6-k*.62,2.62-k*.02),(8.2+k*.25,.66,.9-k*.09))
        rngp=np.linspace(4.6,-4.2,11)
        for a,b in zip(rngp,rngp[1:]):
            for q in range(5):box('floor',((q-2)*1.15+.2*math.sin(a*9+q),(a+b)/2,2.35-(.0 if a>-2 else (-2-a)*.5)),(1.08,.84,.42),.03*math.sin(q*5+a*3))
        # galleries cut into the cliff
        for q in(-1,1):
            for z,n in {1:[(24.4,3)],2:[(18.7,4),(24.4,4)],3:[(18.7,5),(24.4,4)]}[STAGE]:
                for k in range(n):
                    x=q*(8.2+k*1.75);yy=8.
                    while float(f(np.array(x),np.array(yy)))<z+1.4 and yy<30:yy+=.12
                    window(x,yy-.35,z,.72,1.9,-math.pi/2);box('trim',(x,yy-.2,z-.35),(1.5,1.0,.3));box('trim',(x,yy-.1,z+2.15),(1.5,.9,.25))
        top=33 if STAGE==1 else 34
        if STAGE==1:ward([(-10.4,20.6,1.5,2.6),(-7.2,15.6),(0,14.6),(7.2,15.6),(10.4,20.6,1.5,2.6)],30,top)
        else:ward([(-16,21.6,1.6,5.5 if STAGE>2 else 3,'cone',True),(-13.0,15.8,1.5,3.4),(-6.6,14.9),(0,14.6),(6.6,14.9),(13.0,15.8,1.5,3.4),(16,21.6,1.6,5.5 if STAGE>2 else 3,'cone',True)],30,top,ban=1)
        for q in(-1,1):tower(q*6.2,15.0,1.7,25,{1:37.5,2:39,3:41.5}[STAGE],rh=6.5,fl=STAGE==1)
        if STAGE==1:hall(0,21.0,8.4,4.2,30,35.8,3.6,ww=.6,wh=2.6)
        else:
            hall(-10.4,21.4,6.6,3.8,30,35.6,3.2,ww=.55,wh=2.4);hall(10.4,21.4,6.6,3.8,30,35.6,3.2,ww=.55,wh=2.4)
            # the great stair from the ward to the keep
            for k in range(20):box('floor',(0,20.0+k*.38,30+k*.36-2),(4.6-k*.05,.42,2.2))
            for q in(-1,1):
                for k in range(20):box('stone',(q*(2.5-k*.025),20.0+k*.38,30+k*.36-2),(.34,.42,2.75))
                box('stone',(q*2.55,19.7,29.5),(.8,.8,2.6));brazier(q*2.55,19.7,32.0,.7)
            # rock-side walls for the keep's own terrace
            ward([(-8.4,29.2,1.2,2.2),(-2.6,27.0)],37,39.6);ward([(2.6,27.0),(8.4,29.2,1.2,2.2)],37,39.6)
            if STAGE==2:keep(0,31.0,37,8.2,5.4,8.6,.95,2)
            else:keep(0,31.0,37,9.4,6,11.5,1.12,3,spire=11)
        for s in(-1,1):ward([(s*15.0,2.2,1.6,3.4 if STAGE>1 else 1.6,'cone',STAGE>1),(s*11.6,-2.0),(s*6.4,-2.8,1.4,2.0)],2.2,6)
    view=(-31,31,-6,84);X=(-34,34,-8,58)
if D=='D':
    # The beacon of the south at Pearlstrand: one giant lighthouse on a snowy crag, with wards around its foot.
    # Levels 1 and 2: huts and a small church on the ledges, no light. 3: the first courses of the light. 4: half way up, in scaffolding. 5: a tall bare tower without its lantern. 6: the great light with its lantern room, bridges and fires.
    T=[((0,4.6),(13.0,6.0),1.5),((-9.5,15.2),(6.8,4.4),10),((9.8,16.6),(6.6,4.6),14),((0,26),(10.4,7.4),23),((-20.5,20),(3.2,3.0),21)]
    P=[(0,27,38,25,.85),(-20.5,20,29,8,.8),(16,24,25,16,.95),(-10,16,18,14,.8),(10,17,21,14,.8),(22,15,15,10,.9),(0,5,4,18,.6)]
    f=lambda x,y:terraces(crag(x,y,P,4)*smooth(-3.5,6,y+abs(x)*.08),x,y,T,.13)
    if LEVEL in(4,5):
        gatehouse(0,-1.8,1.3,.84 if LEVEL==4 else .92)
        for s in(-1,1):ward([(s*4.1,-1.7),(s*9.0,.4,1.35,.9,''),(s*13.2,5.4,1.5,1.8,'')],1.5,5.2 if LEVEL==4 else 5.6)
        hall(-7.4,5.4,5,3,1.5,5,2.2);hall(7.6,5.6,4.4,3,1.5,4.6,2.0)
    elif LEVEL>5:
        gatehouse(0,-1.8,1.3)
        for s in(-1,1):ward([(s*4.1,-1.7),(s*9.0,.4,1.35,1.8),(s*13.2,5.4,1.5,3.4)],1.5,6.2)
        hall(-7.4,5.4,5,3,1.5,5,2.2);hall(7.6,5.6,4.4,3,1.5,4.6,2.0)
    else:
        court(0,1.5,LEVEL)
        if LEVEL==1:hut(-5.6,5.6,1.5,rot=.08);hut(5.4,6.8,1.5,4.0,2.8,2.4,2.1,-.1);hut(-9.4,15.4,10,3.8,2.6,2.2,2.0,.1)
        if LEVEL==2:hall(-5.6,6.0,6.0,3.4,1.5,4.8,2.4);hut(6.2,6.2,1.5);hut(-10.2,15.2,10,3.8,2.6,2.2,2.0,.1)
        if LEVEL==3:hut(-10.2,15.2,10,3.8,2.6,2.2,2.0,.1)
    if LEVEL in(2,3,4):  # a small church on the higher ledge
        hall(9.6,16.6,5.2,3.2,14,18.2,2.6,butt=False,wh=1.7);box('stone',(6.6,16.2,13.6),(2.0,2.0,7.2));gable(6.6,16.2,2.0,2.0,20.8,2.2,math.pi/2,.25)
        if LEVEL==3:hall(-7.2,5.6,5.8,3.4,1.5,5.4,2.5);hall(7.2,5.8,4.6,3,1.5,4.8,2.2)
    if LEVEL>2:stairs([(10.4,8.2,1.6),(12.8,11.0,7.5),(12.0,14.2,14)],1.4)
    L={1:5,2:7.5,3:13,4:21,5:29,6:37}[LEVEL];R={1:2.6,2:3.0,3:3.5,4:4.0,5:4.6,6:5.2}[LEVEL];bx,by,bz=0,26.6,22
    r=lambda q:R*(1-.40*q**.85)
    if LEVEL<3:pass
    elif LEVEL<6:
        # the light goes up: the foot, then half its height in decks, then the bare shaft
        from site_kit import rstump,scafround,crane,lift,plain
        R=5.2;h={3:4.2,4:16,5:25}[LEVEL];q=h/37;r=lambda t:R*(1-.40*(t*q)**.85)
        lathe('stone',bx,by,[(R*1.42,bz-4),(R*1.36,bz+1.4),(R*1.12,bz+2.2)],40);lathe('trim',bx,by,[(R*1.36,bz+1.2),(R*1.42,bz+1.5),(R*1.36,bz+1.9),(R*1.12,bz+2.2)],40,False);lathe('stone',bx,by,[(r(k/20)*1.05,bz+2+(h-2)*k/20) for k in range(21)],40);window(bx,by-R*1.12-.25,bz+1.9,1.7,min(3.6,h-2.6),-math.pi/2,'ember')
        for k in range(int(h/3.6)):t=(k+.6)/int(h/3.6);a=-math.pi/2+(.62 if k%2 else -.62);window(bx+(r(t)*1.05+.12)*math.cos(a),by+(r(t)*1.05+.12)*math.sin(a),bz+2+(h-2)*t-.8,.62,1.7,a,'glow' if LEVEL==5 else 'black')
        z=bz+h
        if LEVEL<5:
            lift(rstump,bx,by,r(1)*1.05,.5,4,wins=False,z=z-.4)
            crane(bx-1.0,by+.4,z,7.0,8.4,.15)
        if LEVEL==4:scafround(bx,by,r(.5)*1.05+1.1,bz+4.6,z+1.6,-3.0,.3)
        if LEVEL==5:
            g=r(1)*1.05;lathe('stone',bx,by,[(g,z-1.6),(g*1.28,z-.4),(g*1.4,z),(g*1.4,z+.4)],40);crenels(bx,by,g*1.4,z+.4,18,.8,.34);flag(bx,by,z+.4,3.0,2.6,1.4);banner(bx,by-r(.5)*1.05,bz+14,2.2,5.0,off=.35)
        plain()
    else:
        # the light: a tapering tower with broad bands in the owner's color
        r=lambda q:R*(1-.40*q**.85);n=26;top=bz+L
        lathe('stone',bx,by,[(R*1.42,bz-4),(R*1.36,bz+1.4),(R*1.12,bz+2.2)],40)
        lathe('trim',bx,by,[(R*1.36,bz+1.2),(R*1.42,bz+1.5),(R*1.36,bz+1.9),(R*1.12,bz+2.2)],40,False)
        lathe('stone',bx,by,[(r(k/n)*1.05,bz+2+(L-2)*k/n) for k in range(n+1)],40)
        bands={1:0,2:0,3:1}.get(LEVEL,STAGE)
        for k in range(bands):
            a=(k+.62)/(bands+.35);b=a+.17-.02*bands;lathe('roof',bx,by,[(r(a+(b-a)*q/5)*1.05+.07,bz+2+(L-2)*(a+(b-a)*q/5)) for q in range(6)],40,False)
            for e in(a,b):lathe('trim',bx,by,[(r(e)*1.05+.02,bz+2+(L-2)*e-.18),(r(e)*1.05+.24,bz+2+(L-2)*e),(r(e)*1.05+.02,bz+2+(L-2)*e+.18)],40,False)
        for k in range(int(L/3.1)):
            q=(k+.55)/int(L/3.1);a=-math.pi/2+(.62 if k%2 else -.62);window(bx+(r(q)*1.05+.12)*math.cos(a),by+(r(q)*1.05+.12)*math.sin(a),bz+2+(L-2)*q-.6,.62,1.7,a)
        # its door, up a few steps
        window(bx,by-R*1.12-.25,bz+1.9,1.7,3.6,-math.pi/2,'ember')
        # the gallery on corbels
        g=r(1)*1.05;lathe('stone',bx,by,[(g,top-1.6),(g*1.28,top-.4),(g*1.5,top),(g*1.5,top+.5)],40)
        for k in range(26):a=2*math.pi*k/26;box('trim',(bx+g*1.22*math.cos(a),by+g*1.22*math.sin(a),top-1.3),(g*.42,.26,1.1),a)
        crenels(bx,by,g*1.5,top+.5,20,.8,.34)
        if LEVEL<4:brazier(bx,by,top+.5,1.35 if LEVEL<3 else 1.75)
        elif STAGE==1:
            lathe('dark',bx,by,[(1.0,top+.5),(.7,top+1.2),(1.9,top+2.4),(2.1,top+2.8)],16);lathe('fire',bx,by,[(1.8,top+2.6),(2.0,top+3.6),(1.3,top+5.2),(.5,top+6.8),(.03,top+8.2)],14,False);lamp((bx,by-2.5,top+5),900)
        else:
            h={2:4.6,3:6.2}[STAGE];lathe('beacon',bx,by,[(g*.78,top+.5),(g*.82,top+.5+h)],28,False)
            for k in range(10):a=2*math.pi*(k+.5)/10;lathe('trim',bx+g*.98*math.cos(a),by+g*.98*math.sin(a),[(.24,top+.5),(.2,top+.9),(.2,top+h),(.32,top+h+.5)],8)
            lathe('stone',bx,by,[(g*.9,top+h+.4),(g*1.22,top+h+.7),(g*1.22,top+h+1.3)],32);crenels(bx,by,g*1.2,top+h+1.3,16,.5,.26)
            cone(bx,by,g*.92,top+h+1.5,8.5 if STAGE==3 else 6.4);flag(bx,by,top+h+(10.4 if STAGE==3 else 8.2),2.6,2.6,1.4)
            for a in(-2.3,-1.57,-.8):lamp((bx+(g+3)*math.cos(a),by+(g+3)*math.sin(a),top+h*.6),420,(1,.72,.36))
    banner(bx,by-r(.30)*1.05,bz+2+(L-2)*.34,2.2,5.6,off=.35) if STAGE>2 else None
    # the ward around the light's foot
    if LEVEL==3:ward([(-6.0,21.2),(0,19.6),(6.0,21.2)],23,24.6)
    elif LEVEL<3:pass
    elif LEVEL==4:ward([(-8.6,22.6,1.3,1.0,''),(-4.4,19.6),(4.4,19.6),(8.6,22.6,1.3,1.0,'')],23,25.2);hall(-9.8,15.8,6.0,3.4,10,14.6,2.8,ww=.5,wh=2.0)
    elif LEVEL==5:
        ward([(-10.0,25.0,1.45,2.6,''),(-7.4,20.2,1.35,1.4,''),(0,18.6),(7.4,20.2,1.35,1.4,''),(10.0,25.0,1.45,2.6,'')],23,26.2)
        ward([(-15.6,16.2,1.4,1.6,''),(-12.8,11.6,1.3,1.0,''),(-6.8,11.2),(-4.0,14.2,1.35,1.6,'')],10,13.2);hall(-9.8,15.8,6.6,3.8,10,14.8,3.0,ww=.55,wh=2.2);hall(10.2,17.2,6.2,3.8,14,18.6,3.0,ww=.55,wh=2.2);ward([(4.6,15.6,1.35,1.6,''),(7.4,12.6),(13.0,12.9,1.35,1.4,'')],14,17.2)
    else:
        ward([(-10.4,25.4,1.55,5.0+2*(STAGE>2),'cone',True),(-7.4,20.2,1.35,2.8),(0,18.6),(7.4,20.2,1.35,2.8),(10.4,25.4,1.55,5.0+2*(STAGE>2),'cone',True)],23,26.8,ban=1)
        ward([(-15.6,16.2,1.4,3.4),(-12.8,11.6,1.3,2.2),(-6.8,11.2),(-4.0,14.2,1.35,3)],10,13.8,ban=1);hall(-9.8,15.8,6.6,3.8,10,15.4,3.2,ww=.55,wh=2.4)
        ward([(4.6,15.6,1.35,3),(7.4,12.6),(13.0,12.9,1.35,2.4),(16.0,17.0,1.5,4.6,'cone',True)],14,17.8,ban=1);hall(10.2,17.2,6.2,3.8,14,19.2,3.2,ww=.55,wh=2.4)
        tower(-20.5,19.6,1.8,19,30 if STAGE==2 else 33,rh=7,fl=True,ban=2.6);bridge((-18.9,20.4),(-11.6,24.2),23.6,2,1.8,.8,foot=lambda x,y:12)
    if STAGE>2:
        for q in(-1,1):
            for x,y,z in((3.3,-3.6,1.6),(4.9,18.2,26.9)):brazier(q*x,y,z,.85)
        climb(f,[(5.0,15.0),(9.0,18.6),(6.2,22.8)],1.4,5,18)
    view=(-29.5,29.5,-5,{1:80,2:80,3:80}[STAGE]);X=(-33,33,-8,58)
base_f=f
if OUT.endswith('.json'):  # only the rock's shape, for the game's own mountain (the same at every stage)
    import json;WILD=True;json.dump(land(f,X),open(OUT,'w'));sys.exit()
heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>-.9)
build(SNOW);scene(view,PPU,SPP)
if os.environ.get('DRAFT'):bpy.context.scene.render.image_settings.file_format='PNG';bpy.context.scene.render.filepath=OUT+'.png';bpy.ops.render.render(write_still=True);sys.exit()  # a quick look, with a rock
render(OUT+'.png',OUT+'-roof.png',SNOW)
print('VIEW',view)

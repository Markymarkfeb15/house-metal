# Levels 1 to 5 of the places in hall_sites2.py (level 6 is drawn there). Each building starts as something a few people could put up in a week and only
# level 6 is the showpiece: 1 to 3 are drawn here, 4 and 5 are the great one with its best parts missing, and a little smaller.
import os,re,math,numpy as np,hall_sites2 as Z
globals().update({k:v for k,v in vars(Z).items() if not k.startswith('__')})
from house_small import hut  # one room with posts, a door and small windows
BOX={};_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/campaign3d/house-places.js')).read()
for m in re.finditer(r'^ (\w+):\{label:.*?parts:\{(.*?)\}',_t,re.M):BOX[m[1].lower()]={p[1]:[float(v) for v in p[2].split(',')] for p in re.finditer(r'(\w+):\[([^\]]*)\]',m[2])}
def mid(D,R):l,r,t,b=BOX[D][R];return (l+r)/2,-(t+b)/2
def big(D,R,k,dx=0,dy=0,z=0):
    # the great building at a share k of its size, moved by dx, dy
    n={m:len(q[0]) for m,q in K.M.items()};s=len(K.LAMPS);getattr(getattr(Z,D),R)();c=np.array((*mid(D,R),0.));d=np.array((dx,dy,z),float);f=lambda v:tuple(c+(np.array(v,float)-c)*k+d)
    for m,q in K.M.items():i=n.get(m,0);q[0][i:]=[f(v) for v in q[0][i:]]
    K.LAMPS[s:]=[(f(p),w*k*k,o) for p,w,o in K.LAMPS[s:]]
# ---- pieces for small places ----
def shed(w,d,h,rh,x=0,y=0,roof='thatch',post='log',back='timber'):
    # a roof on posts, closed at the back
    with at(x,y):
        [lathe(post,i*w/2,j*d/2,[(.24,-.1),(.20,h)],7) for i in(-1,1) for j in(-1,1)];back and box(back,(0,d/2-.15,0),(w,.3,h));gable(0,0,w,d,h,rh,0,.6,roof,'timber')
def pen(w,d,mat='log',gap=1):P=[(-w,d*.3),(-w,-d),(-gap,-d)];[fence((q*a[0],a[1]),(q*b[0],b[1]),1.2,mat) for q in(-1,1) for a,b in zip(P,P[1:])]
def horns(x,y,z,w,h,m='bronze'):[horn(m,x+q*w,y,z,q*h*.45,-.05,h,h*.12+.05,.9,9) for q in(-1,1)]
def lit(x,y,w=1.0,h=2.0):window(x,y,.1,w,h,-PI/2,'black');window(x,y-.08,.1,w*.72,h*.8,-PI/2,'glow',False);lamp((x,y-1.4,1.6),24)
def shard(x,y,s=1):rocks(x,y,1.5*s,1.0*s,7,.6*s,3,'stone');gem(x,y,.4*s,s*.9);lamp((x,y-1.6*s,2.2*s),70*s,(.25,.6,1))
def men(n,y=-2.6,w=2.4):[dummy(-w*(n-1)/2+w*k,y-.5*(k%2),.1,1.25) for k in range(n)]
def torch(x,y,h=2.6):lathe('log',x,y,[(.2,0),(.16,h)],7);flames(x,y,h,.42);lamp((x,y-.7,h+.7),26)
def tools(n):
    anvil(-1.6,-2.8,.2,1.5);barrel(3.0,-1.6,1.1)
    if n>1:rack(-4.2,-1.8,.5,3,2.1,'sword')
    if n>2:anvil(1.8,-3.2,-.3,1.5);ingots(3.8,-3.2,.2,1.0,2)
# ---- Gullwatch ----
def maw(x,y,z,r):
    # a round furnace mouth with teeth
    hoop(x,y-.1,z,r,PI/2,0,'bronze',.13*r**.6,28);lathe_y('lava',x,y,z,r*.95,.2,24);ball('fire',x,y-.15,z-.2*r,.55*r,.12,.4*r,12);lamp((x,y-2.2,z),90*r)
    for k in range(5):a=(k-2)*.36;tooth(x+r*.93*math.sin(a),y-.28,z+r*.93*math.cos(a),-.55*r,.16*r);tooth(x+r*.93*math.sin(a)*.9,y-.28,z-r*.93*math.cos(a),.42*r,.14*r)
class gullwatch:
    def armory(n):
        with at(28.0,-25.0,math.radians(-34)):
            patch((4.6,5.4,6.4)[n-1],(3.6,4.2,5.0)[n-1],'earth',4)
            if n==1:box('stone',(0,1.2,0),(3.0,2.2,2.6),0,.12);maw(0,.02,1.35,.85);horns(0,.6,2.5,1.1,1.5);lathe('stone',0,1.6,[(.8,2.4),(.6,4.6),(.75,4.8)],10);rod('beam',(-3.4,2.0,0),(-3.4,2.0,3.2),.16,6);tools(1);hay(3.4,1.8,.2,.8)
            elif n==2:hut(0,2.2,6.4,4.6,3.2,3.2,0,'stone','roof',0,False);maw(-1.2,-.22,1.6,1.15);horns(-1.2,-.1,2.8,1.4,1.7);window(2.2,-.12,1.0,.7,1.4,-PI/2);chimney(1.6,3.0,1.4,3,8.0);tools(2)
            else:hall(0,4.2,8.4,6.4,0,5.2,4.8,rot=PI/2,ww=.7,wh=1.9);maw(0,-.18,2.7,1.95);horns(0,-.2,5.4,2.6,2.6);Z.gullwatch.spines((0,1.0),(0,7.8),9.8,5,1.6);chimney(1.4,5.6,2.0,5,13.0);tools(3);rack(4.6,-1.4,-.5,4,2.3)
    def barracks(n):
        with at(-33.0,-11.0,T):
            patch((5.0,5.8,8.0)[n-1],(3.8,4.4,5.2)[n-1],'earth',6)
            if n==1:tent(-1.8,1.6,1.8,4.4);men(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            elif n==2:hut(0,2.0,7.0,3.8,2.8,3.0,0,'timber','roof');horns(0,.0,4.4,1.0,1.6);men(3);torch(4.4,-.6);rack(-4.4,-.6,.4,4,2.2)
            else:hall(-.8,2.8,10.4,5.0,0,4.6,4.2,ww=.6,wh=1.8);Z.gullwatch.spines((-5.6,2.8),(4.0,2.8),8.6,5,1.5);Z.gullwatch.toothgate(-.8,.24,2.0,3.0);Z.gullwatch.tower(5.6,1.8,1.5,7.2,.6,2.2);men(4);torch(-6.6,-3.0);rack(-6.2,-.6,.4,4,2.3)
    def stables(n):
        with at(-24.0,-53.0,T):
            patch((5.0,6.0,8.0)[n-1],(3.6,4.4,5.4)[n-1],'straw',8)
            if n==1:shed(4.6,2.6,2.8,1.4,-.6,1.8);horse(-.4,.4,-1.3,1.35,'bay');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            elif n==2:shed(7.4,3.4,3.2,2.0,0,2.0,'roof','log');horns(0,.4,4.6,.8,1.3);[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'cream'))];pen(5.4,4.0);hay(-4.0,.6,.3,1.0)
            else:
                box('stone',(0,3.4,0),(12.0,1.8,4.0));box('black',(0,2.4,0),(11.4,.4,3.4));gable(0,2.6,12.0,4.2,4.2,3.0,0,.4);Z.gullwatch.spines((-5.4,2.6),(5.4,2.6),7.1,5,1.3);[lathe('stone',u,.8,[(.45,0),(.32,.6),(.30,3.4),(.5,4.0)],10) for u in(-5.6,-1.9,1.9,5.6)];[horse(u,1.0,-1.5,1.4,c,q) for u,c,q in((-3.8,'mane',1),(0,'bay',0),(3.8,'roan',1))];pen(7.2,4.6);hay(-5.6,-1.8,.3,1.1)
    def magetower(n):
        with at(37.0,25.0,T):
            patch((3.8,4.4,5.0)[n-1],(2.8,3.2,3.6)[n-1],'earth',9)
            if n==1:tent(-1.8,.8,1.4,3.4);lathe('stone',1.4,0,[(1.2,-.1),(.9,.8),(.8,1.8)],10);horns(1.4,0,1.6,.6,1.9);gem(1.4,0,1.8,.8);lamp((1.4,-1.6,3),70,(.25,.6,1))
            elif n==2:lathe('stone',0,.4,[(2.6,-.1),(2.3,.8),(2.2,4.4)],20);cone(0,.4,2.5,4.4,3.2,18);window(0,-1.86,.1,1.2,2.2,-PI/2,'crystal');horns(0,.3,6.6,.35,2.0);gem(0,.3,7.4,.95);lamp((0,-1.6,8.6),110,(.25,.6,1))
            else:
                lathe('stone',0,0,[(3.4,-.1),(3.0,1.0),(2.3,3.0),(2.1,8.6),(2.8,9.6),(2.8,10.2)],24);crenels(0,0,2.8,10.2,12,.45,.3);[horn('bronze',2.5*math.cos(a),2.5*math.sin(a),9.6,.5*math.cos(a),.5*math.sin(a),4.0,.4,-1.0,10) for a in [.4+2*PI*k/4 for k in range(4)]];gem(0,0,11.0,1.3);lamp((0,-3,13),200,(.25,.6,1));window(0,-2.96,.1,1.4,2.5,-PI/2,'crystal');[window(2.16*math.cos(a),2.16*math.sin(a),5.4,.6,1.7,a,'crystal') for a in(-2.2,-1.3,-.4)]
# ---- Southwatch ----
def beehive(x,y,s):
    lathe('stone',x,y,[(1.7*s,-.1),(1.65*s,.7*s),(1.2*s,2.0*s),(.7*s,3.2*s),(.6*s,5.6*s),(.75*s,5.8*s)],16,False);window(x,y-1.68*s,.1,1.2*s,1.4*s,-PI/2,'black');window(x,y-1.76*s,.1,.8*s,1.0*s,-PI/2,'lava',False);lamp((x,y-3*s,1.4*s),110*s)
class southwatch:
    def armory(n):
        with at(16.0,-47.0,T):
            patch((4.6,5.8,7.2)[n-1],(3.6,4.4,5.2)[n-1],'earth',4)
            if n==1:beehive(-1.4,1.2,.85);[rod('log',(u,2.6,0),(u,2.6,3.2),.16,6) for u in(1.0,4.0)];add('cloth',[(.6,2.9,3.4),(4.4,2.9,3.4),(4.2,.2,2.4),(.8,.2,2.4)],[(0,1,2,3),(3,2,1,0)]);[lathe('log',2.0+.5*k,1.8,[(.24,0),(.24,.9)],7) for k in range(4)];tools(1)
            elif n==2:shed(8.0,4.6,3.8,3.0,0,1.4,'shingle','log',None);beehive(-1.6,1.4,1.15);box('stone',(2.0,2.0,0),(2.4,1.4,1.8),0,.08);tools(2)
            else:
                shed(12.0,6.6,4.8,4.4,0,1.8,'roof','log',None);beehive(-2.6,1.8,1.9);box('stone',(3.0,3.0,0),(4.4,1.8,2.4),0,.08);forge(3.0,2.05,.1,1.8,2.0);lamp((3,0,2),70);tools(3);barrel(-6.0,-2.0,1.1)
                for q in(-1,1):
                    for e in(-1,1):rod('timber',(q*6.5,1.8+e*3.8,4.2),(q*6.5,1.8-e*1.0,10.6),.22,6)
    def barracks(n):
        with at(37.0,1.0,T):
            patch((5.4,6.6,8.6)[n-1],(4.2,4.8,5.6)[n-1],'earth',6)
            if n==1:tent(-2.4,1.6,1.6,3.8);tent(1.6,2.2,1.4,3.4);men(2,-1.8);torch(3.8,-.6);Z.southwatch.stakes([(-5.0,2.0),(-5.0,-2.6),(-2.0,-3.4)],(),1.6)
            elif n==2:Z.southwatch.longhouse(7.4,3.8,2.6,3.2,3,'shingle',0,0,2.6);lit(0,.4,1.3,2.1);men(3);torch(-3.6,-3.6);torch(3.6,-3.6);Z.southwatch.stakes([(-6.0,2.0),(-6.0,-3.4)],(),1.8)
            else:Z.southwatch.longhouse(11.4,5.0,3.2,4.2,5,'roof',0,0,3.4);lit(0,.6,1.6,2.6);horns(0,.5,3.6,1.1,1.7,'bone');shield(0,.45,3.9,.7,cross=1);men(4);[torch(q*3.2,-4.6) for q in(-1,1)];[Z.southwatch.stakes([(q*8.0,2.6),(q*8.0,-4.4),(q*4.0,-4.8)],(),2.0) for q in(-1,1)];rack(-6.4,-.8,.3,4,2.3)
    def stables(n):
        with at(47.0,38.0,T):
            patch((5.4,6.6,8.4)[n-1],(3.8,4.6,5.6)[n-1],'straw',8)
            if n==1:horse(.6,.2,.3,1.35,'roan');pen(4.8,3.4,'log');[rod('log',(q*3.2-1,2.6,0),(q*1.6-1,2.4,2.8),.15,6) for q in(-1,1)];add('shingle',[(-4.4,3.0,2.6),(2.0,3.0,2.6),(1.8,.8,1.9),(-4.2,.8,1.9)],[(0,1,2,3),(3,2,1,0)]);hay(-3.2,1.6,.2,.9);hay(3.6,1.6,.4,.9)
            elif n==2:shed(7.6,3.8,3.2,2.8,0,2.2,'shingle','log');[horse(u,.8,-1.5,1.35,c,q) for u,c,q in((-1.8,'bay',0),(1.8,'mane',1))];pen(6.0,4.2);hay(4.6,.6,.3,1.0)
            else:
                shed(12.0,5.0,3.8,4.2,0,2.6,'roof','log');[lathe('log',u,.1,[(.28,0),(.24,3.8)],7) for u in(-2,2)];[horse(u,1.0,-1.5,1.4,c,q) for u,c,q in((-4.0,'bay',1),(0,'cream',0),(4.0,'mane',1))];pen(7.6,5.0);hay(-6.0,-2.0,.3,1.2)
                for q in(-1,1):
                    for e in(-1,1):rod('timber',(q*6.5,2.6+e*3.0,3.2),(q*6.5,2.6-e*.9,9.0),.2,6)
    def magetower(n):
        x,y=mid('southwatch','magetower')
        with at(x,y,T):
            patch((4.2,4.8,5.6)[n-1],(3.0,3.4,4.0)[n-1],'earth',9)
            if n==1:Z.southwatch.longhouse(3.6,2.8,2.2,2.2,1,'shingle',0,-1.8,1.6);lathe('wolfb',2.2,-.2,[(1.3,-.1),(1.2,.9),(1.0,1.0)],10)
            elif n==2:lathe('stone',0,.4,[(2.9,-.1),(2.6,.8),(2.5,4.0),(2.9,4.4),(2.9,4.8)],18);window(0,-2.12,.1,1.3,2.3,-PI/2,'crystal');[window(2.52*math.cos(a),.4+2.52*math.sin(a),1.8,.6,1.4,a,'crystal') for a in(-2.4,-.7)]
            else:lathe('stone',0,.4,[(3.9,-.1),(3.5,1.0),(3.3,6.4),(3.9,7.0),(3.9,7.6)],20);window(0,-3.16,.1,1.5,2.7,-PI/2,'crystal');[window(3.34*math.cos(a),.4+3.34*math.sin(a),3.2,.7,1.9,a,'crystal') for a in(-2.5,-2.0,-1.1,-.6)];crenels(0,.4,3.9,7.6,14,.46,.3)
        with at(x+(2.0,.1,.1)[n-1],y+(-1.0,.4,.4)[n-1],T-.5,(.17,.27,.36)[n-1]*1.3,(1.0,4.7,7.5)[n-1]):Z.southwatch.wolf()
# ---- Crowfield: the pieces start as carvings a man could lift ----
def board(n,q=3.2):
    for i in range(-n,n+1):
        for j in range(-1,2):abs(i)+abs(j)<n+2 and box('marble' if (i+j)%2 else 'slate',(i*q,j*q*.9,-.35),(q,q*.9,.50))
def promote(n):
    # a pawn that walks the whole board: pawn, taller pawn, bishop, and from level 4 the queen
    if n<3:
        with at(0,0,0,(.42,.66)[n-1]):Z.crowfield.pawn('marble',1);gem(0,0,14.6,1.9);lamp((0,-3,16),160*n*.5,(.25,.6,1))
        return
    m='marble'
    with at(0,0,0,.80):
        Z.crowfield.foot(m,3.8);lathe(m,0,0,[(2.4,3.0),(1.6,5.4),(1.25,9.0),(1.4,11.0),(2.3,11.8),(2.3,12.3),(1.5,12.7),(1.9,14.2),(1.8,16.0),(1.1,18.2),(.35,19.4)],30);hoop(0,0,12.0,2.35,0,0,'gold',.18,28);[window(0,-r,z,w,h,-PI/2,'crystal') for r,z,w,h in((3.65,.35,1.6,2.4),(1.62,5.4,.8,1.8))];add('coal',[(-.2,-1.95,14.2),(.5,-1.90,14.2),(1.5,-1.0,17.0),(1.0,-1.2,17.2)],[(0,1,2,3),(3,2,1,0)]);gem(0,0,19.0,1.5);lamp((0,-3,21),200,(.25,.6,1))
class crowfield:
    def armory(n):
        x,y=mid('crowfield','armory')
        with at(x,y,T):
            if n<3:patch((4.8,5.8)[n-1],(3.6,4.2)[n-1],'earth',4)
            if n==1:shed(4.4,2.8,2.8,1.5,-1.4,1.8);box('stone',(-1.4,2.0,0),(2.6,1.6,2.0),0,.1);forge(-1.4,1.15,.1,1.5,1.5);lamp((-1.4,-1,1.6),80);tools(1)
            elif n==2:hut(-2.2,2.0,4.8,4.0,2.8,2.4,0,'stone','roof');tools(2)
            else:board(2);hut(-3.6,2.4,5.2,4.4,3.4,3.0,0,'stone','roof');rack(-5.6,-1.6,.3,4,2.2,'sword')
        with at(x+(3.0,2.2,1.6)[n-1],y+(.4,-.2,.4)[n-1],T,(.24,.38,.56)[n-1]*1.16):Z.crowfield.rook(n)
    def barracks(n):
        x,y=mid('crowfield','barracks')
        with at(x,y,T):
            if n<3:patch((5.0,6.2)[n-1],(3.8,4.4)[n-1],'earth',6)
            else:board(2,3.4)
            if n==1:tent(-2.0,1.4,1.6,4.0);men(2,-1.8);torch(4.0,-.8)
            elif n==2:hut(-1.4,2.0,6.4,3.8,2.8,2.6,0,'stone','roof');men(3);torch(-4.8,-1.8)
            else:hall(0,2.4,10.6,4.6,.1,4.4,3.6,butt=True,ww=.6,wh=1.7);lit(0,.0,1.5,2.5);men(4);rack(-5.4,-1.0,.3,4,2.2)
            for u,k in((((2.4,.40),),((3.6,.56),),((4.8,.72),))[n-1]):
                with at(u,1.0 if n<3 else .2,0,k):Z.crowfield.pawn('marble',1)
    def stables(n):
        x,y=mid('crowfield','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.8)[n-1],(3.8,4.4,5.2)[n-1],'straw',8)
            if n==1:shed(4.4,2.8,2.8,1.5,-1.0,1.8);horse(-.8,.4,-1.3,1.35,'cream');pen(4.6,3.4,'timber');lathe('stone',3.0,1.0,[(.9,-.1),(.7,1.6)],10)
            elif n==2:shed(7.2,3.6,3.2,2.2,-.6,2.0,'roof','timber');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-2.4,'cream',0),(1.0,'mane',1))];pen(5.8,4.2,'timber');lathe('stone',4.2,1.0,[(1.3,-.1),(1.0,2.4)],12)
            else:box('stone',(0,3.4,0),(12.0,1.8,4.2));box('black',(0,2.4,0),(11.4,.4,3.4));gable(0,2.6,12.0,4.0,4.2,2.8,0,.4);[lathe('marble',u,.9,[(.45,0),(.32,.5),(.30,3.0),(.5,4.0)],10) for u in(-5.6,-2.4,2.4,5.6)];box('stone',(0,2.0,0),(3.6,3.6,6.4));lit(0,.18,1.8,3.0);[horse(u,1.0,-1.5,1.4,c,q) for u,c,q in((-4.0,'cream',1),(4.0,'mane',0))];pen(7.2,4.8,'timber',2);hay(-5.6,-1.8,.3,1.1)
            with at((3.0,4.2,0)[n-1],(1.0,1.0,2.0)[n-1],0,(.16,.24,.38)[n-1],(1.6,2.4,6.3)[n-1]):Z.crowfield.knight()
    def magetower(n):
        x,y=mid('crowfield','magetower')
        with at(x,y,T):
            if n<3:patch((4.2,4.8)[n-1],(3.0,3.4)[n-1],'earth',9)
            else:board(1,3.8)
            if n==1:tent(-1.8,1.0,1.3,3.2)
            if n==2:hut(-2.2,1.4,3.6,3.2,2.6,2.2,0,'stone','roof')
        with at(x+(1.6,1.6,0)[n-1],y+(-.6,-.6,0)[n-1],T,1):promote(n)
# ---- Charhold: a crack that smokes, and every level the mountain is a little higher ----
class charhold:
    def armory(n):
        x,y=mid('charhold','armory')
        with at(x,y,T):
            dirt([(p*(6.4,7.6,9.0)[n-1]*math.cos(a),p*(4.6,5.4,6.2)[n-1]*math.sin(a)) for a,p in zip(np.linspace(0,2*PI,23)[:-1],.86+.2*np.random.default_rng(4).random(22))],'crust')
            if n==1:Z.charhold.basalt(0,2.2,2.4,2.8,2);ribbon('lava',[(-2.4,.4),(-.4,-.2),(1.2,.3),(2.8,-.4)],.42,.14);lamp((0,-1,1.4),70,(1,.42,.14));box('stone',(-.2,1.0,0),(2.4,1.4,1.8),0,.1);forge(-.2,.25,.1,1.4,1.3);[ball('smoke',1.6+.4*k,1.6+.2*k,3.4+1.2*k,.5+.2*k,.5+.2*k,.4+.15*k,9) for k in range(3)];tools(1)
            elif n==2:hut(-3.4,1.0,4.4,3.6,2.8,2.4,0,'stone','roof');tools(2)
            else:hut(-5.0,-.6,5.4,4.2,3.4,2.8,0,'stone','roof');forge(-3.4,-2.74,.1,1.5,1.9);rack(-7.4,-3.2,.3,4,2.2,'sword');anvil(-2.0,-4.8,.2,1.5);barrel(1.6,-4.8,1.1)
        if n>1:big('charhold','armory',(0,.24,.40)[n-1],(0,2.2,2.0)[n-1],(0,1.4,2.4)[n-1])
    def barracks(n):
        x,y=mid('charhold','barracks')
        with at(x,y,T):
            dirt([(p*(5.2,6.4,8.4)[n-1]*math.cos(a),p*(3.8,4.6,5.4)[n-1]*math.sin(a)) for a,p in zip(np.linspace(0,2*PI,23)[:-1],.86+.2*np.random.default_rng(6).random(22))],'crust')
            if n==1:tent(-1.8,1.6,1.7,4.0);men(2,-1.6);[spike(u,2.4-.3*abs(u-3),0,2.6,.36,'basalt',5) for u in(1.4,2.6,3.8)];torch(3.6,-1.4)
            elif n==2:hut(0,2.0,6.6,3.8,3.0,2.6,0,'stone','roof');[spike(-2.4+1.2*k,2.0,5.4,1.4,.2,'steel',4) for k in range(5)];men(3);torch(-4.6,-1.6)
            else:ironhall(0,2.8,9.4,4.2,0,4.4,3.2,band='basalt',nwin=3);[spike(-3.6+1.2*k,2.8,7.4,2.0 if k%2 else 1.3,.28,'steel',4) for k in range(7)];lit(0,.6,1.7,2.7);men(4);ribbon('lava',[(-7,-3.8),(-3,-4.4),(1,-3.9),(6.4,-4.4)],.34,.14);lamp((0,-5,1.6),50,(1,.42,.14));rack(-5.8,-.6,.4,4,2.3)
    def stables(n):
        x,y=mid('charhold','stables')
        with at(x,y,T):
            dirt([(p*(5.2,6.4,8.0)[n-1]*math.cos(a),p*(3.8,4.6,5.4)[n-1]*math.sin(a)) for a,p in zip(np.linspace(0,2*PI,23)[:-1],.86+.2*np.random.default_rng(8).random(22))],'crust');Z.charhold.basalt((-3.0,-4.2,-5.0)[n-1],(2.0,2.8,3.4)[n-1],(1.6,2.4,3.4)[n-1],(3.2,5.2,7.4)[n-1],2)
            if n==1:shed(4.4,2.8,2.8,1.4,.8,1.8,'roof');horse(.8,.4,-1.4,1.35,'mane',mane='red');pen(4.6,3.2,'iron')
            elif n==2:shed(7.0,3.4,3.2,1.9,1.0,2.0,'roof','iron','basalt');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-.6,'mane',1),(2.6,'bay',0))];pen(5.8,4.2,'iron')
            else:shed(11.0,4.2,3.8,2.4,0,2.2,'roof','iron','basalt');[box('basalt',(u,2.0,0),(.6,2.8,3.6)) for u in(-1.8,1.8)];[horse(u,.8,-1.5,1.4,c,q) for u,c,q in((-3.6,'mane',1),(0,'bay',0),(3.6,'mane',1))];pen(7.2,4.8,'iron');hay(-5.4,-2.2,.3,1.1)
    def magetower(n):
        x,y=mid('charhold','magetower')
        with at(x,y,T):
            if n==1:tent(-2.4,.6,1.2,3.0);Z.charhold.basalt(1.2,.2,1.9,2.6,7);gem(1.2,.2,2.2,.9);lamp((1.2,-1.6,3.6),80,(.25,.6,1))
            if n==2:hut(-3.4,.4,3.0,2.8,2.4,2.0,0,'stone','roof');Z.charhold.basalt(1.0,.2,2.6,4.6,7);spike(1.6,.8,0,9.4,.9,'basalt',5);gem(.4,-.2,4.6,1.1);lamp((.4,-2.6,6.4),120,(.25,.6,1))
        if n==3:big('charhold','magetower',.58)
# ---- Thornwall: whatever the wreck dropped ----
def planks(x,y,w,d,h):
    # a lean-to of ship's planks on two posts
    for k in range(int(w/1.1)):u=x-w/2+1.1*(k+.5);add('hull' if k%2 else 'hullb',[(u-.52,y,h),(u+.52,y,h),(u+.52,y-d-.4*(k*7%3),h-1.2),(u-.52,y-d-.4*(k*7%3),h-1.2)],[(0,1,2,3),(3,2,1,0)])
    [rod('hullb',(x+q*(w/2-.4),y-d+.2,0),(x+q*(w/2-.4),y-d+.2,h-1.1),.18,6) for q in(-1,1)]
def steep(x,y,w,d,h,rh,rows=1):
    # the castle's own shape, small: a narrow house with a tall folded roof, its gable to the front
    box('stone',(x,y,-.1),(w,d,h+.1),0,.03);gable(x,y,d,w,h,rh,PI/2,.35);[box('stone',(x+i*w/2,y+j*d/2,-.1),(.5,.5,h*.92),0,.05) for i in(-1,1) for j in(-1,1)];window(x,y-d/2-.02,h+rh*.10,.5,rh*.26,-PI/2);[window(x+q*w*.25,y-d/2-.02,h*.52,.42,1.5,-PI/2) for q in((-1,1) if rows else ())]
class thornwall:
    def armory(n):
        x,y=mid('thornwall','armory')
        with at(x,y,T):
            patch((4.8,5.8,6.8)[n-1],(3.6,4.4,5.0)[n-1],'earth',4)
            if n==1:box('stone',(-.4,1.6,0),(2.8,1.8,2.2),0,.1);forge(-.4,.65,.1,1.5,1.6);lamp((-.4,-1.4,1.6),80);planks(-.4,2.4,5.0,2.6,3.8);tools(1)
            elif n==2:steep(-1.4,2.2,4.4,4.8,4.0,4.2);forge(-1.4,-.26,.1,1.7,2.0);lamp((-1.4,-2,1.6),90);chimney(2.0,3.4,1.4,0,7.4);tools(2)
            else:steep(-.8,2.6,6.2,6.2,6.4,6.0);forge(-.8,-.56,.1,2.1,2.8);lamp((-.8,-2.4,1.8),120);chimney(3.8,4.2,1.8,0,11.6);planks(-.8,-.4,5.4,2.6,4.6);tools(3)
    def barracks(n):
        with at(-2.0,-37.0,T):
            patch((5.2,6.4,8.4)[n-1],(4.0,4.6,5.4)[n-1],'earth',6)
            if n==1:tent(-2.2,1.6,1.7,4.0);men(2,-1.8);torch(-4.0,-1.4)
            elif n==2:hut(-.4,2.0,7.0,4.0,3.0,3.0,0,'stone','roof');men(3);torch(-4.6,-1.6)
            else:box('stone',(0,2.8,0),(11.4,5.0,4.6),0,.04);gable(0,2.8,11.4,5.0,4.6,4.6,0,.5);lit(0,.28,1.7,2.8);[window(u,.27,1.4,.6,1.9,-PI/2) for u in(-4.4,-2.6,2.6,4.4)];men(4);[torch(q*6.6,-3.4) for q in(-1,1)];rack(-6.4,-.8,.3,4,2.3)
            with pose(((3.2,1.2,-.4),(2.0,1.8,4.4),(.6,2.6,7.0))[n-1],roll=(-28,8,8)[n-1],pitch=(38,26,22)[n-1],k=(.34,.46,.72)[n-1]):Z.thornwall.anchor()
    def stables(n):
        x,y=mid('thornwall','stables')
        with at(x,y,T):
            patch((5.0,6.0,7.6)[n-1],(3.6,4.4,5.2)[n-1],'straw',8)
            if n==1:planks(-.6,3.0,5.0,3.0,3.6);horse(-.4,.6,-1.3,1.35,'mane');pen(4.4,3.2,'timber');hay(3.0,1.6,.3,.9)
            elif n==2:shed(7.2,3.6,3.4,3.2,0,2.0,'roof','hullb','stone');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'mane',1),(1.8,'roan',0))];pen(5.6,4.0,'timber')
            else:box('stone',(0,3.8,0),(11.6,1.4,4.6));shed(11.6,4.4,4.6,4.4,0,2.4,'roof','stone','black');[box('stone',(u,.3,0),(.8,1.0,4.6),0,.06) for u in(-5.6,-1.9,1.9,5.6)];[horse(u,.6,-1.5,1.4,c,q) for u,c,q in((-3.8,'mane',1),(0,'mane',0),(3.8,'roan',1))];pen(7.0,4.8,'iron');hay(-5.4,-2.2,.3,1.1)
    def magetower(n):
        x,y=mid('thornwall','magetower')
        with at(x,y,T):
            patch((4.0,4.4,5.0)[n-1],(3.0,3.2,3.6)[n-1],'earth',9);h=(5.4,8.6,13.0)[n-1];r=(.5,.62,.85)[n-1]
            if n==1:tent(-2.4,.6,1.3,3.2)
            if n==3:lathe('stone',0,0,[(3.2,-.1),(2.8,1.0),(2.4,2.4),(2.3,6.6),(2.8,7.2),(2.8,7.8)],22);crenels(0,0,2.8,7.8,12,.42,.28);window(0,-2.9,.1,1.4,2.5,-PI/2,'crystal');[window(2.34*math.cos(a),2.34*math.sin(a),3.8,.6,1.7,a,'crystal') for a in(-2.3,-.8)]
            else:rocks(0,0,1.8,1.3,8,.8,3,'stone')
            tube('hullb',[(0,0,0),(.2,0,h*.6),(.4,0,h)],[r,r*.85,r*.7],10);lathe('hull',.4,0,[(.6*r*2,h-.2),(r*2.0,h+.3),(r*2.1,h+1.3),(r*1.9,h+1.3),(.1,h+.5)],14,False);hoop(.4,0,h+1.3,r*2.1,0,0,'gold',.1,18);gem(.4,0,h+.8,r*1.35);lamp((.4,-2.4,h+2),70*n,(.25,.6,1))
            if n>1:z=h-1.0;w=1.6*n;rod('hullb',(-w,0,z-.2),(w,0,z+.2),.16,6);[add('cloth' if k%2 else 'sail',[(-w+w*2*k/5,-.1,z),(-w+w*2*(k+1)/5,-.1,z),(-w+w*2*(k+1)/5,-.5,z-2.0-.6*(k%3)),(-w+w*2*k/5,-.5,z-2.3-.5*((k+1)%3))],[(0,1,2,3),(3,2,1,0)]) for k in range(5)]
            [rod('beam',(q*2.6,-.8+k,0),(.35,0,h*.9),.05,4) for q in(-1,1) for k in(0,1.6)]
# ---- Stormhaven: snow first, then ice ----
def frost(x,y,r,h,n,seed):Z.stormhaven.shards(x,y,r,h,n,seed)
class stormhaven:
    def armory(n):
        x,y=mid('stormhaven','armory')
        with at(x,y,T):
            patch((4.8,5.8,7.0)[n-1],(3.6,4.4,5.2)[n-1],'snowy',4)
            if n==1:box('stone',(-.6,1.6,0),(3.0,1.9,2.2),0,.1);window(-.6,.62,.1,1.5,1.6,-PI/2,'black');window(-.6,.54,.1,1.0,1.1,-PI/2,'bluefire',False);lamp((-.6,-1.4,1.6),90,(.25,.65,1));shed(4.6,3.2,3.2,1.6,-.6,1.4,'shingle','log',None);tools(1)
            elif n==2:hut(-1.0,2.2,6.6,4.4,3.2,2.8,0,'stone','roof');window(-2.4,-.10,.1,1.5,1.8,-PI/2,'black');window(-2.4,-.18,.1,1.0,1.3,-PI/2,'bluefire',False);lamp((-2.4,-2,1.6),90,(.25,.65,1));Z.stormhaven.icicles((-4.4,-.4,3.2),(2.4,-.4,3.2),8,.8,4);frost(4.0,1.2,.9,2.4,4,3);tools(2)
            else:
                hall(0,2.8,10.6,5.6,0,4.6,4.2,butt=True,ww=.6,wh=1.7);Z.stormhaven.icicles((-5.6,-.3,4.6),(5.6,-.3,4.6),14,1.1,4)
                for u in(-1.6,1.6):window(u,-.06,.1,1.8,2.4,-PI/2,'black');window(u,-.14,.1,1.3,1.8,-PI/2,'bluefire',False);lamp((u,-2,1.8),90,(.25,.65,1))
                frost(-5.6,-.6,1.1,3.2,4,3);tools(3);rod('steel',(3.6,2.4,6.4),(3.9,2.4,10.6),.22,4);rod('gold',(3.0,2.4,10.4),(4.8,2.4,10.8),.16,6);rod('leather',(3.9,2.4,10.6),(4.0,2.4,12.2),.18,6)
    def barracks(n):
        x,y=mid('stormhaven','barracks')
        with at(x,y,T):
            patch((5.2,6.4,8.2)[n-1],(4.0,4.6,5.4)[n-1],'snowy',6)
            if n==1:tent(-1.8,1.6,1.8,4.2);men(2,-1.8);torch(3.4,.4);[shield(1.4+1.0*k,1.6-.2*k,.7,.55,'cloth' if k%2 else 'ice') for k in range(3)]
            elif n==2:hut(0,2.2,7.0,4.0,3.0,2.8,0,'stone','roof');[shield(u,.05,1.4,.62,'cloth' if k%2 else 'ice') for k,u in enumerate((-2.9,.5,1.7,2.9))];men(3);torch(-4.6,-1.4)
            else:hall(0,2.8,10.6,4.6,0,4.4,3.8,butt=False);Z.stormhaven.icicles((-5.6,.3,4.5),(5.6,.3,4.5),14,1.1,4);[shield(u,.42,1.7,.82,'cloth' if k%2 else 'ice') for k,u in enumerate((-4.6,-3.0,3.0,4.6))];lit(0,.45,1.6,2.6);men(4);torch(-6.4,-3.0);torch(6.4,-3.0)
    def stables(n):
        x,y=mid('stormhaven','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.8)[n-1],(3.6,4.4,5.2)[n-1],'snowy',8);wave=lambda w,s:[add(mt,[(u,yy*s+(.35 if mt=='iced' else 0),zz*s-(.2 if mt=='iced' else 0)) for u in np.linspace(-w,w,9) for yy,zz in((4.6,0),(5.2,2.4),(4.4,5.0),(2.4,6.6),(.2,6.2),(-1.0,4.8))],[f if mt=='ice' else f[::-1] for k in range(8) for j in range(5) for f in [(k*6+j,k*6+j+1,k*6+7+j,k*6+6+j)]]) for mt in('ice','iced')]
            if n==1:shed(4.8,3.0,2.9,1.6,-.4,1.8,'shingle');horse(-.2,.4,-1.3,1.35,'white',mane='snowy');pen(4.6,3.2,'timber')
            elif n==2:shed(7.2,3.4,3.2,2.0,0,2.2,'roof','log');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'white',1),(1.8,'cream',0))];pen(5.8,4.2,'timber');frost(-4.6,2.2,1.0,2.8,4,5)
            else:wave(6.0,.86);[lathe('stone',u,-.4,[(.5,0),(.36,.5),(.34,3.6),(.55,4.2)],12) for u in(-5.6,0,5.6)];[box('stone',(q*6.0,2.2,0),(.8,4.4,4.2),0,.04) for q in(-1,1)];[horse(u,1.0,-1.5,1.4,c,q) for u,c,q in((-3.4,'white',1),(0,'cream',0),(3.4,'white',1))];pen(7.2,4.8,'timber');hay(-5.6,-2.4,.3,1.1)
    def magetower(n):
        x,y=mid('stormhaven','magetower')
        with at(x,y,T):
            patch((4.0,4.4,5.0)[n-1],(3.0,3.2,3.6)[n-1],'snowy',9)
            if n==1:tent(-2.0,.8,1.3,3.2);frost(1.6,.2,1.1,1.6,5,2);rod('ice',(1.6,-.2,0),(1.6,-.2,2.6),.26,6);Z.stormhaven.flake((1.6,-.3,4.2),1.5,3)
            elif n==2:lathe('stone',0,.4,[(2.6,-.1),(2.3,.8),(2.2,4.2)],20);cone(0,.4,2.5,4.2,2.6,18);window(0,-1.9,.1,1.2,2.2,-PI/2,'crystal');Z.stormhaven.icicles((-1.6,-1.9,4.2),(1.6,-1.9,4.2),6,.8,2);Z.stormhaven.flake((0,-.2,8.6),2.3,4)
            else:lathe('stone',0,0,[(3.3,-.1),(2.9,1.0),(2.3,2.6),(2.2,7.0),(2.8,7.8),(2.8,8.4)],24);crenels(0,0,2.8,8.4,12,.42,.28);lathe('roof',0,0,[(2.3,8.5),(1.4,10.2),(.9,11.4)],18,False);window(0,-2.9,.1,1.4,2.5,-PI/2,'crystal');[window(2.26*math.cos(a),2.26*math.sin(a),4.2,.6,1.8,a,'crystal') for a in(-2.3,-1.2,-.4)];Z.stormhaven.flake((0,-.4,14.4),3.4,5)
# ---- Kingsrest: first the bud ----
def bud(x,y,z,s,open_=0):
    if open_:
        with at(x,y,0,1,0):Z.kingsrest.rose(0,0,z,s,.55)
        return
    ball('rose',x,y,z+.8*s,.75*s,.75*s,1.1*s,12);[ball('stemb',x+.45*s*math.cos(a),y+.45*s*math.sin(a),z+.3*s,.35*s,.35*s,.55*s,8) for a in(0,2.1,4.2)]
def creep(P,r,seed):Z.kingsrest.briar(spl(P,5),[r*(1-.55*k/(5*(len(P)-1))) for k in range(5*(len(P)-1)+1)],seed,3,.7,lv=True,n=9)
class kingsrest:
    def armory(n):
        x,y=mid('kingsrest','armory')
        with at(x,y,T):
            patch((4.8,5.8,7.0)[n-1],(3.6,4.4,5.2)[n-1],'earth',4)
            if n==1:shed(5.0,3.4,3.2,2.0,-.4,1.8);box('stone',(-.4,2.4,0),(2.6,1.6,2.0),0,.1);forge(-.4,1.55,.1,1.5,1.5);lamp((-.4,-1,1.6),80);tools(1);creep([(2.6,.4,-.3),(2.8,.6,1.6),(2.2,1.2,3.2),(1.0,1.8,4.4)],.22,3)
            elif n==2:hut(-.6,2.2,6.6,4.4,3.2,3.2,0,'timber','roof');box('stone',(-2.4,-.1,0),(2.4,1.0,2.8),0,.05);forge(-2.4,-.62,.1,1.4,1.8);lamp((-2.4,-2,1.6),80);chimney(1.4,3.0,1.3,3,7.8);tools(2);creep([(3.2,-.4,-.3),(3.4,-.1,2.0),(3.0,.8,3.8),(2.2,2.0,5.6)],.28,4)
            else:box('stone',(0,2.6,0),(9.4,5.6,1.2));box('timber',(0,2.6,1.1),(9.2,5.4,3.6));gable(0,2.6,9.4,5.6,4.7,4.8,0,.6,'roof','timber');[box('log',(u,-.12,1.1),(.4,.3,3.6)) for u in np.linspace(-4.5,4.5,6)];box('stone',(0,-.2,0),(4.4,1.0,4.0),0,.05);[forge(q*1.1,-.72,.1,1.6,2.4) for q in(-1,1)];lamp((0,-2.4,1.8),120);chimney(1.4,4.0,1.7,4,12.4);tools(3);creep([(-4.9,-.6,-.4),(-5.0,-.2,2.6),(-4.4,1.0,5.4),(-3.4,2.4,8.4)],.42,5);bud(-3.4,2.0,8.6,.7)
    def barracks(n):
        x,y=mid('kingsrest','barracks')
        with at(x,y,T):
            patch((5.2,6.4,8.2)[n-1],(4.0,4.6,5.4)[n-1],'earth',6)
            if n==1:tent(-1.8,1.6,1.7,4.0);men(2,-1.8);torch(-4.0,-1.2);[rod('timber',(3.2+q*.7,.6,0),(3.2,.5,2.6),.1,5) for q in(-1,1)];lathe_y('straw',3.2,.3,1.8,1.0,.16,16);lathe_y('red',3.2,.16,1.8,.5,.12,14)
            elif n==2:hut(0,2.0,7.2,3.8,2.9,3.0,0,'timber','roof');men(3);torch(-4.8,-1.4);creep([(3.8,-.2,-.3),(4.0,.2,1.8),(3.6,1.2,3.6),(3.2,2.0,5.6)],.24,6);bud(3.2,1.9,5.4,.45)
            else:box('timber',(0,2.8,0),(11.4,4.6,4.0));box('stone',(0,2.8,0),(11.8,5.0,1.0));gable(0,2.8,11.4,4.6,4.0,4.2,0,.6,'roof','timber');[box('log',(u,.42,0),(.4,.3,4.0)) for u in np.linspace(-5.6,5.6,7)];lit(0,.25,1.6,2.7);[window(u,.4,1.4,.7,1.6,-PI/2) for u in(-4.6,-2.8,2.8,4.6)];men(4);rack(-6.6,-.8,.3,4,2.3);creep([(6.2,-.2,-.4),(6.3,.3,2.6),(5.9,1.6,5.2),(5.6,2.8,8.0)],.36,7);bud(5.6,2.6,7.8,.7)
    def stables(n):
        x,y=mid('kingsrest','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.8)[n-1],(3.6,4.4,5.2)[n-1],'straw',8)
            if n==1:shed(4.8,3.0,2.9,1.8,-.4,1.8);horse(-.2,.4,-1.3,1.35,'cream');pen(4.6,3.2);creep([(2.4,2.8,-.3),(2.7,2.9,1.6),(1.8,2.6,3.6)],.2,3)
            elif n==2:shed(7.4,3.6,3.2,2.6,0,2.0,'roof','log');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'bay',1),(1.8,'cream',0))];pen(5.8,4.2);creep([(-4.2,3.4,-.3),(-4.6,3.0,2.4),(-3.6,2.4,5.0),(-1.4,2.0,6.4)],.28,4)
            else:shed(12.0,4.8,3.8,3.8,0,2.4,'roof','log');[lathe('log',u,0,[(.28,0),(.24,3.8)],7) for u in(-2,2)];[horse(u,.9,-1.5,1.4,c,q) for u,c,q in((-4.0,'bay',1),(0,'cream',0),(4.0,'mane',1))];pen(7.4,4.8);hay(-5.8,-2.2,.3,1.1);creep([(-6.8,4.4,-.4),(-7.4,3.8,3.4),(-5.6,2.8,7.4),(-1.6,2.6,9.2),(2.6,2.8,8.6)],.42,5)
    def magetower(n):
        x,y=mid('kingsrest','magetower')
        with at(x,y,T):
            patch((4.0,4.4,5.0)[n-1],(3.0,3.2,3.6)[n-1],'earth',9)
            if n==1:tent(-2.0,.8,1.3,3.2);creep([(1.6,0,-.3),(2.2,.1,1.4),(1.6,0,3.0),(1.4,-.1,4.0)],.24,3);bud(1.4,-.1,3.8,.8);gem(1.4,-.9,3.9,.55);lamp((1.4,-2,5),60,(.25,.6,1))
            elif n==2:lathe('stone',0,.4,[(2.4,-.1),(2.1,.8),(2.0,4.6)],20);cone(0,.4,2.3,4.6,2.6,18);window(0,-1.7,.1,1.2,2.2,-PI/2,'crystal');creep([(2.2,-.8,-.3),(2.5,.2,2.0),(1.6,1.6,4.0),(.4,.8,6.4),(.1,.2,7.6)],.30,4);bud(.1,.2,7.4,1.3);gem(.1,-1.0,7.8,.9);lamp((0,-2.6,9),110,(.25,.6,1))
            else:lathe('stone',0,0,[(3.4,-.1),(3.0,1.0),(2.5,2.0),(2.3,8.0),(2.9,8.8),(2.9,9.4)],24);crenels(0,0,2.9,9.4,12,.42,.28);window(0,-2.9,.1,1.4,2.5,-PI/2,'crystal');[window(2.4*math.cos(a),2.4*math.sin(a),4.8,.6,1.8,a,'crystal') for a in(-2.2,-1.2,-.4)];Z.kingsrest.coil(0,0,3.6,.2,10.6,1.2,.62,.4,13,1.6,26,big=.6);bud(0,.4,10.6,.62,1);gem(0,-1.4,11.6,1.1);lamp((0,-3.4,13.4),180,(.25,.6,1))
# ---- Windmere: every building keeps its place on the ring ----
def disc_(x,y,z,r):Z.disc('sunny',x,y,z,r,.14,20,rays=10)
class windmere:
    def armory(n):
        x,y=Z.windmere.on(-24,(21.0,21.4,22.4)[n-1])
        with at(x,y,math.radians(-8)):
            patch((4.6,5.6,6.6)[n-1],(3.6,4.2,5.0)[n-1],'sand',4)
            if n==1:box('stone',(0,1.4,0),(3.0,2.0,2.6),0,.1);disc_(0,.36,1.7,.95);window(0,.30,.1,1.2,1.1,-PI/2,'black');window(0,.22,.1,.8,.8,-PI/2,'lava',False);lamp((0,-1.6,1.4),80);tools(1);[rod('log',(q*2.6,2.8,0),(q*2.6,2.8,3.4),.15,6) for q in(-1,1)];add('canvas',[(-3.0,3.2,3.6),(3.0,3.2,3.6),(3.0,.6,2.9),(-3.0,.6,2.9)],[(0,1,2,3),(3,2,1,0)])
            elif n==2:box('stone',(0,2.4,0),(6.4,4.4,3.6),0,.05);box('trim',(0,2.4,3.5),(6.9,4.9,.4));dome(0,2.4,1.7,3.9,1.5);disc_(0,.0,2.6,1.2);forge(-1.9,.16,.1,1.3,1.7);forge(1.9,.16,.1,1.3,1.7);lamp((0,-1.6,1.6),90);chimney(2.2,3.6,1.2,3,7.0);tools(2)
            else:lathe('stone',0,3.0,[(4.0,-.1),(3.8,.8),(3.7,5.0),(4.1,5.4),(4.1,5.9)],28);dome(0,3.0,3.7,5.9,3.6);box('stone',(0,-.2,0),(5.2,2.0,6.4),0,.04);disc_(0,-1.24,4.7,1.7);forge(-1.2,-1.26,.1,1.6,2.2);forge(1.2,-1.26,.1,1.6,2.2);lamp((0,-3.4,1.8),130);chimney(4.0,4.6,1.4,0,8.6);tools(3)
    def barracks(n):
        x,y=Z.windmere.on(-140,(21.6,22,22.4)[n-1])
        with at(x,y,math.radians(-140+90)*.62):
            patch((5.0,6.2,8.0)[n-1],(3.8,4.4,5.2)[n-1],'sand',6)
            if n==1:tent(-1.8,1.6,1.7,4.0);men(2,-1.8);torch(3.4,.2)
            elif n==2:box('stone',(0,2.2,0),(7.0,3.4,3.0),0,.04);gable(0,2.2,7.0,3.4,3.0,1.8,0,.5);lit(-1.0,.42,1.3,2.2);window(1.8,.44,1.1,.7,1.3,-PI/2);men(3);torch(-4.4,-1.2)
            else:box('stone',(0,3.4,0),(11.0,2.6,4.0));box('black',(0,2.0,0),(10.4,.3,3.4));[lathe('stone',u,.6,[(.5,0),(.36,.5),(.32,3.4),(.55,4.0)],12) for u in np.linspace(-5.2,5.2,6)];gable(0,2.4,11.2,4.6,4.1,2.2,0,.4);men(4);rack(-5.8,-1.6,.3,4,2.3);disc_(0,.0,5.0,.8)
    def stables(n):
        with at(-28.0,19.6,T):
            patch((5.0,6.2,7.8)[n-1],(3.6,4.4,5.2)[n-1],'straw',8)
            if n==1:shed(4.8,3.0,2.9,1.4,-.4,1.8);horse(-.2,.4,-1.3,1.35,'cream');pen(4.6,3.2)
            elif n==2:shed(7.4,3.6,3.3,1.6,0,2.0,'roof','stone','stone');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'cream',1),(1.8,'bay',0))];pen(5.8,4.2)
            else:box('stone',(0,3.4,0),(12.4,2.2,4.6));box('black',(0,2.2,0),(11.8,.4,3.8));box('stone',(0,1.0,3.6),(12.6,1.0,1.4));box('trim',(0,2.6,4.9),(13.0,4.4,.3));[lathe('stone',u,1.0,[(.5,0),(.36,.5),(.32,2.9),(.55,3.6)],12) for u in(-6.0,-3.0,0,3.0,6.0)];dome(0,3.0,1.6,5.2,1.7);[horse(u,1.0,-1.5,1.4,c,q) for u,c,q in((-4.4,'cream',1),(-1.4,'bay',0),(4.4,'mane',1))];pen(7.2,4.8);hay(-5.8,-2.2,.3,1.1)
        # planks over the river until there is a bridge of stone
        if n<3:[box('plank' if k%3 else 'timber',(-28.6,-3.0+1.0*k,.5),(3.0+.2*(k%2),.86,.22)) for k in range(17)];[box('log',(-28.6+q*1.2,5.0,.1),(.4,17.0,.4)) for q in(-1,1)]
        else:Z.windmere.bridge()
    def magetower(n):
        x,y=Z.windmere.on(45,22.6)
        with at(x,y,math.radians(-8)):
            patch((4.0,4.6,5.2)[n-1],(3.0,3.4,3.8)[n-1],'sand',9)
            if n==1:tent(-2.6,.8,1.2,3.0)
            elif n==2:lathe('stone',-2.8,.6,[(1.9,-.1),(1.7,.6),(1.6,3.2)],18);dome(-2.8,.6,1.6,3.2,1.4);window(-2.8,-1.1,.1,1.0,1.9,-PI/2,'crystal')
            k=(.22,.36,.54)[n-1]
        with at(x+(1.4,1.2,0)[n-1],y-.2,math.radians(-8),1.14*k):Z.windmere.blade(n)
def ring(n,a0,a1):
    # the ring as people walk it, before anybody lays it in stone
    street([(29.0*math.cos(math.radians(a)),29.0*math.sin(math.radians(a))+Z.windmere.UP) for a in np.linspace(a0,a1,9)],5.0,('sand','trim','stone'),seed=5)
# ---- Elderwood: a small moon first ----
def sickle(x,y,z,s):crescent(x,y,z,s,'silver')
class elderwood:
    def armory(n):
        with at(21.0,-62.0,T):
            patch((4.8,5.8,7.0)[n-1],(3.6,4.4,5.2)[n-1],'earth',4)
            if n==1:lathe('stone',0,1.4,[(1.6,-.1),(1.5,.6),(1.0,1.8),(.6,2.6),(.55,4.2),(.75,4.4)],16);window(0,-.16,.1,1.1,1.2,-PI/2,'black');window(0,-.24,.1,.8,.8,-PI/2,'lava',False);lamp((0,-1.8,1.4),80);sickle(0,1.4,5.0,.5);tools(1);hay(3.2,1.6,.2,.8)
            elif n==2:lathe('stone',-.6,1.8,[(3.2,-.1),(3.0,.6),(2.9,3.4)],22);cone(-.6,1.8,3.2,3.4,2.8,20);sickle(-.6,1.8,6.9,.55);forge(-.6,-1.16,.1,1.6,1.9);lamp((-.6,-3,1.6),90);chimney(2.6,2.6,1.2,0,6.4);tools(2)
            else:
                m=7;A=[math.radians(200-150*k/m) for k in range(m+1)]
                for a,b in zip(A,A[1:]):
                    q=(a+b)/2;R=5.2;c=(R*math.cos(q),R*.92*math.sin(q)+1.0);L=R*abs(b-a)*1.12;w=2.6;box('stone',(c[0],c[1],0),(L,w,4.2),q+PI/2);gable(c[0],c[1],L*1.02,w,4.2,2.2,q+PI/2,.3);window(c[0]-(w/2+.03)*math.cos(q),c[1]-(w/2+.03)*math.sin(q),1.2,.7,1.9,q+PI,'hearth')
                lathe('stone',0,1.0,[(2.2,-.1),(2.0,1.0),(1.2,3.0),(.85,4.4),(.8,8.8),(1.1,9.2)],20);flames(0,1.0,9.0,.5);window(0,-1.2,.1,1.5,1.6,-PI/2,'black');window(0,-1.28,.1,1.1,1.2,-PI/2,'lava',False);lamp((0,-3,1.8),130);tools(3)
    def barracks(n):
        x,y=mid('elderwood','barracks')
        with at(x,y,T):
            patch((5.2,6.4,8.2)[n-1],(4.0,4.6,5.4)[n-1],'earth',6)
            if n==1:tent(-1.8,1.6,1.7,4.0);sickle(-1.8,1.6,5.0,.42);men(2,-1.8);torch(3.4,.2)
            elif n==2:hut(0,2.0,7.0,3.8,3.0,2.8,0,'stone','roof');sickle(0,2.0,6.6,.55);men(3);torch(-4.6,-1.4)
            else:
                box('stone',(0,2.6,0),(10.6,4.0,4.4),0,.02);W=[(5.3*math.cos(t),.56,4.4+3.4*math.sin(t)) for t in np.linspace(0,PI,15)];add('stone',W,[tuple(range(15)),tuple(range(14,-1,-1))]);V=[(5.5*math.cos(t),yy,4.4+3.6*math.sin(t)) for yy in(.3,4.9) for t in np.linspace(0,PI,15)];F=[(k,k+1,16+k,15+k) for k in range(14)];add('roof',V,F+[f[::-1] for f in F]);tube('silver',[(a,.3,c) for a,b,c in V[:15]],.18,6)
                sickle(0,.3,6.0,.8);lit(0,.5,1.7,2.8);[window(u,.54,1.2,.7,1.9,-PI/2) for u in(-4.2,-2.6,2.6,4.2)];men(4);rack(-6.2,-.8,.3,4,2.3);[torch(q*6.6,-3.4) for q in(-1,1)]
    def stables(n):
        x,y=mid('elderwood','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.4)[n-1],(3.6,4.4,5.2)[n-1],'straw',8)
            if n==1:shed(4.8,3.0,2.9,1.6,-.4,1.8);horse(-.2,.4,-1.3,1.35,'white');pen(4.6,3.2,'timber')
            else:
                r,h=((3.0,3.0),(4.4,4.4))[n-2];lathe('stone',0,1.6,[(r+.2,-.1),(r,.4),(r,h),(r+.3,h+.3)],28);(cone(0,1.6,r+.5,h+.3,2.6,24) if n<3 else dome(0,1.6,r+.1,h+.3,3.2,12,'roof',fin='silver'));sickle(0,1.6,h+(3.3 if n<3 else 4.4),.5 if n<3 else .7);[window((r+.04)*math.cos(a),1.6+(r+.04)*math.sin(a),.1,1.5,h*.7,a,'black') for a in((-2.4,-1.57,-.75) if n<3 else (-2.75,-2.0,-1.25,-.5))]
                [horse(u,v,a,1.35,c,q) for u,v,a,c,q in((-3.4,-1.8,.3,'white',1),(2.8,-2.2,PI-.3,'cream',0),(-.6,-3.2,.1,'bay',0))[:n]];pen((5.4,6.8)[n-2],(4.2,4.8)[n-2],'trim')
    def magetower(n):
        x,y=mid('elderwood','magetower')
        with at(x,y,T):
            patch((4.0,4.4,4.8)[n-1],(3.0,3.2,3.4)[n-1],'earth',9)
            if n==1:tent(-2.2,.8,1.3,3.2);lathe('stone',1.6,0,[(1.1,-.1),(.8,.6),(.5,1.2),(.45,2.4),(.8,2.8)],14)
            elif n==2:lathe('stone',0,.2,[(2.5,-.1),(2.2,.8),(2.1,4.4),(2.4,4.8)],20);window(0,-1.98,.1,1.2,2.2,-PI/2,'crystal');lathe('roof',0,.2,[(2.5,4.8),(1.2,6.0),(.9,6.6)],18,False)
            else:lathe('stone',0,0,[(3.4,-.1),(3.0,1.0),(2.2,2.4),(1.9,6.0),(1.8,9.4),(2.5,10.4),(2.5,11.0)],24);crenels(0,0,2.5,11.0,12,.40,.26);window(0,-2.9,.1,1.4,2.5,-PI/2,'crystal');[window(2.0*math.cos(a),2.0*math.sin(a),z,.6,1.8,a,'crystal') for z in(4.4,7.4) for a in(-2.2,-1.1)];hoop(0,0,6.4,1.98,0,0,'silver',.14,24)
            k=(.22,.40,.62)[n-1]
            with at((1.6,0,0)[n-1],(0,.2,0)[n-1],0,k,(3.9,8.2,14.4)[n-1]):Z.elderwood.moon(0,n)
# ---- Stonehold: field stones, then drums ----
def field(P,h=.8,seed=1):
    # a low wall of loose stones
    g=np.random.default_rng(seed)
    for p,a in even([np.append(q[:2],0) for q in spl(P,6)],.8):[ball('stone' if g.random()>.3 else 'menhir',p[0]+.2*(g.random()-.5),p[1]+.2*(g.random()-.5),.28+.42*k,.48,.38,.32,6) for k in range(int(h/.4))]
class stonehold:
    def armory(n):
        x,y=mid('stonehold','armory')
        with at(x,y,T):
            patch((4.8,5.8,7.0)[n-1],(3.6,4.4,5.2)[n-1],'earth',4)
            if n==1:field([(-3.0,.2),(-2.8,2.4),(0,3.4),(2.8,2.4),(3.0,.4)],1.4,3);lathe('stone',0,1.6,[(1.5,-.1),(1.4,1.0),(.9,1.9),(.8,2.4)],12);window(0,.16,.1,1.2,1.2,-PI/2,'black');window(0,.08,.1,.8,.8,-PI/2,'lava',False);flames(0,1.6,2.2,.4);lamp((0,-1.6,1.4),90);tools(1)
            elif n==2:Z.stonehold.fort(-.4,1.8,3.0,3.4,1,1);forge(-.4,-1.5,.1,1.6,1.9);lamp((-.4,-3,1.6),90);chimney(2.8,2.6,1.2,0,6.0);tools(2)
            else:Z.stonehold.fort(0,2.0,4.4,5.4,1,1);[box('stone',(4.7*math.cos(a),2.0+4.7*math.sin(a),0),(1.4,1.0,4.2),a,.18) for a in(-2.3,-.85)];box('stone',(0,-2.6,0),(3.4,1.2,4.0),0,.1);forge(0,-3.25,.1,2.0,2.7);lamp((0,-5,2),130);chimney(3.6,4.6,1.6,0,9.4);tools(3)
    def barracks(n):
        x,y=mid('stonehold','barracks')
        with at(x,y,T):
            patch((5.2,6.4,8.4)[n-1],(4.0,4.6,5.6)[n-1],'earth',6)
            if n==1:tent(-1.8,1.6,1.7,4.0);men(2,-1.6);field([(-4.4,1.2),(-4.6,-1.6),(-2.0,-3.4),(1.6,-3.4),(4.4,-1.8)],.9,4);torch(3.4,.6)
            elif n==2:Z.stonehold.fort(0,2.0,2.8,3.8,1,1);lit(0,-1.05,1.3,2.2);men(3);field([(-5.4,2.0),(-5.8,-1.6),(-3.0,-4.2)],1.2,4);field([(5.4,2.0),(5.8,-1.6),(3.0,-4.2)],1.2,5)
            else:
                Z.stonehold.fort(0,3.0,3.8,5.6,1,1);lit(0,-1.05,1.7,2.8)
                for q in(-1,1):box('stone',(q*5.4,3.0,0),(4.4,2.4,3.4),0,.06);[box('stone',(q*(4.0+1.3*k),2.0,3.4),(.6,.5,.6)) for k in range(4)];Z.stonehold.fort(q*7.6,2.4,1.8,4.6);box('stone',(q*7.6,-1.6,0),(1.2,5.6,1.8),0,.06)
                men(4)
    def stables(n):
        x,y=mid('stonehold','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.8)[n-1],(3.6,4.4,5.2)[n-1],'straw',8)
            if n==1:shed(4.8,3.0,2.8,1.2,-.4,1.8,'turf','log','stone');horse(-.2,.4,-1.3,1.35,'bay');field([(-4.6,1.0),(-4.8,-2.6),(-1.4,-3.4)],.9,6);field([(4.4,1.0),(4.6,-2.6),(1.4,-3.4)],.9,7)
            elif n==2:shed(7.6,3.8,3.2,1.6,0,2.0,'turf','stone','stone');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'bay',1),(1.8,'cream',0))];field([(-5.8,1.4),(-6.0,-3.0),(-1.6,-4.2)],.9,6);field([(5.8,1.4),(6.0,-3.0),(1.6,-4.2)],.9,7)
            else:box('stone',(0,4.4,0),(12.6,1.2,3.8),0,.05);[box('stone',(u,2.0,0),(1.2,5.4,3.8),0,.05) for u in(-6.0,6.0)];[box('stone',(u,-.2,0),(.9,1.0,3.6),0,.1) for u in(-2.0,2.0)];box('black',(0,3.6,0),(11.0,.6,3.2));gable(0,2.2,13.0,5.8,3.8,2.6,0,.5,'turf','stone');[ball('leaf' if k%3 else 'red',-6+1.3*k,.4+.8*(k%3),5.0+.55*(k%3),.35,.35,.3,6) for k in range(10)];[horse(u,.8,-1.5,1.4,c,q) for u,c,q in((-4.0,'bay',1),(0,'cream',0),(4.0,'mane',1))];pen(7.2,4.8);hay(-5.6,-2.4,.3,1.1)
    def magetower(n):
        x,y=mid('stonehold','magetower')
        with at(x,y,T):
            patch((4.2,4.8,6.0)[n-1],(3.2,3.6,4.4)[n-1],'earth',9)
            if n==1:tent(-2.4,.6,1.2,3.0);Z.stonehold.menhir(1.2,.6,5.6,2.0,.1,.03,5);gem(1.0,-1.0,.4,.8);lamp((1.0,-2.4,1.8),70,(.25,.6,1));rocks(1.0,-1.0,1.1,.7,6,.45,2,'menhir')
            elif n==2:[Z.stonehold.menhir(q*2.2,.4,7.4,2.6,.05*q,-.03*q,5+q) for q in(-1,1)];gem(0,.2,2.2,1.1);lathe('stone',0,.2,[(1.2,-.1),(1.0,1.2),(1.1,1.7)],14);lamp((0,-2.4,4.4),130,(.25,.6,1));window(-2.2,-1.0,.3,.9,1.7,-PI/2,'crystal')
        if n==3:big('stonehold','magetower',.52)
# ---- Ashenhold: the figure is a shrine by the road first ----
def lancet(x,y,z,w,h):
    # a window that ends in a point
    add('hearth',[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h*.6),(x,y,z+h),(x-w/2,y,z+h*.6)],[(0,1,2,3,4)]);tube('trim',[(x-w/2,y-.04,z),(x-w/2,y-.04,z+h*.6),(x,y-.04,z+h),(x+w/2,y-.04,z+h*.6),(x+w/2,y-.04,z)],.10,5)
class ashenhold:
    def armory(n):
        x,y=mid('ashenhold','armory')
        with at(x,y,T):
            patch((4.8,5.8,7.0)[n-1],(3.6,4.4,5.2)[n-1],'coal',4)
            if n==1:box('stone',(0,1.6,0),(2.8,1.8,2.6),0,.1);gable(0,1.6,1.8,2.8,2.6,2.0,PI/2,.2,'stone');forge(0,.65,.1,1.4,1.6);lamp((0,-1.4,1.6),90);tools(1);[rod('beam',(q*3.0,1.8,0),(q*3.0,1.8,2.2),.13,5) for q in(-1,1)]
            elif n==2:steep(0,2.2,4.0,5.2,3.8,3.8,0);forge(0,-.46,.1,1.7,2.1);lamp((0,-2.4,1.8),100);chimney(0,4.0,1.3,4,9.4);tools(2)
            else:steep(0,2.6,5.0,8.0,6.4,5.0,0);lancet(0,-1.46,5.0,1.4,3.4);forge(0,-1.46,.1,2.0,2.9);lamp((0,-3.6,2),130);[lancet(q*0,0,0,.01,.01) for q in()];[window(2.54,v,2.2,.7,3.0,0,'hearth') for v in(.6,3.0,5.2)];chimney(0,5.6,1.7,6,14.4);tools(3)
    def barracks(n):
        x,y=mid('ashenhold','barracks')
        with at(x,y,T):
            patch((5.2,6.4,8.4)[n-1],(4.0,4.6,5.4)[n-1],'coal',6)
            if n==1:tent(-1.8,1.6,1.6,4.6);men(2,-1.8);torch(3.4,.2)
            elif n==2:hut(0,2.0,7.0,3.6,3.2,3.6,0,'stone','roof',0,False);lit(0,.18,1.3,2.4);men(3);torch(-4.6,-1.4);torch(4.6,-1.4)
            else:box('stone',(0,2.8,0),(11.0,4.4,5.4),0,.04);gable(0,2.8,11.0,4.4,5.4,4.4,0,.4);lit(0,.56,1.6,3.0);[box('stone',(u,.5,0),(.6,.7,5.0),0,.1) for u in(-5.2,-2.0,2.0,5.2)];[window(u,.56,2.8,.34,1.8,-PI/2,'hearth') for u in(-3.6,3.6)];men(4);[torch(q*6.4,-3.4) for q in(-1,1)]
    def stables(n):
        x,y=mid('ashenhold','stables')
        with at(x,y,T):
            patch((5.0,6.2,7.8)[n-1],(3.6,4.4,5.2)[n-1],'coal',8)
            if n==1:shed(4.8,3.0,2.8,2.2,-.4,1.8,'shingle');horse(-.2,.4,-1.3,1.35,'mane');pen(4.6,3.2,'timber')
            elif n==2:shed(7.4,3.4,3.4,2.8,0,2.0,'roof','stone','stone');[horse(u,.6,-1.5,1.35,c,q) for u,c,q in((-1.8,'mane',1),(1.8,'bay',0))];pen(5.8,4.2,'iron')
            else:
                box('stone',(0,3.6,0),(12.4,1.6,4.6));box('black',(0,2.6,0),(11.8,.5,4.0));gable(0,2.2,12.4,4.6,4.7,3.4,0,.3);[lathe('stone',u,.4,[(.4,0),(.26,.5),(.24,3.2),(.45,4.0)],8) for u in(-6.0,-3.6,-1.2,1.2,3.6,6.0)];[tube('stone',[(u-1.1,.4,3.6),(u-.6,.4,4.4),(u,.4,4.9),(u+.6,.4,4.4),(u+1.1,.4,3.6)],.2,6) for u in(-4.8,-2.4,0,2.4,4.8)];[horse(u,.7,-1.5,1.4,c,q) for u,c,q in((-3.6,'mane',1),(0,'mane',0),(3.6,'bay',1))];pen(7.2,4.8,'iron')
    def magetower(n):
        x,y=mid('ashenhold','magetower')
        with at(x,y,T):
            if n<3:patch((4.2,4.8)[n-1],(3.0,3.4)[n-1],'coal',9)
            if n==1:tent(-2.4,.8,1.2,3.4);[ball('hearth',u,-1.4,.25,.14,.14,.2,6) for u in(.4,2.0,3.0)]
            if n==2:hut(-3.4,.6,3.4,3.0,2.8,2.8,0,'stone','roof')
        big('ashenhold','magetower',(.22,.36,.56)[n-1],(1.6,1.8,0)[n-1],(-.2,-.2,0)[n-1])
CUT={4:(.76,.85),5:(.88,.93)}  # tall showpieces, long halls
class to:
    # below level 4 a street goes on to the door of the small building, which stands in the middle of the great one's ground
    def __init__(s,D,R):s.c=np.array(mid(D,R));s.f=Z.street,Z.lay
    def __enter__(s):
        def more(P):
            P=[tuple(p[:2]) for p in P];e=np.array(P[-1],float);d=s.c-e;L=np.linalg.norm(d);return P+[tuple(e+d*(1-min(1,3.4/L)))] if L>5 else P
        a,b=s.f;Z.street=lambda P,*q,**k:a(more(P),*q,**k);Z.lay=lambda P,*q,**k:b(more(P),*q,**k)
    def __exit__(s,*e):Z.street,Z.lay=s.f
def draw(D,R,n):
    g=getattr(Z,D)
    if D=='windmere':return sundial(R,n)
    if R.startswith('road') and n<4 and D not in('crowfield','stormhaven'):
        with to(D,R[5:]):getattr(g,R)()
        return
    if R.startswith('road') or R=='market':getattr(g,R)();return
    if n<4:getattr(globals()[D],R)(n)
    else:big(D,R,CUT[n][R in('barracks','stables')])
def sundial(R,n):
    # the ring is part of the ground: it is never made smaller, and before level 4 it is a trodden way
    W=Z.windmere;arc=W.arc;ARC=dict(armory=(-44,-4),barracks=(-166,-117),magetower=(28,62))
    if R=='market':return W.market()
    if R.startswith('road'):
        if n>3:return getattr(W,R)()
        a=math.radians(-114);street([(9*math.cos(a),9*math.sin(a)+W.UP),(20*math.cos(a),20*math.sin(a)+W.UP),(27.6*math.cos(a),27.6*math.sin(a)+W.UP)],3.8,('sand','trim','stone'),seed=4)
        return ring(n,-114,-154) if R=='road_barracks' else ring(n,-114,-34)
    if n<4:return getattr(windmere,R)(n)
    if R in ARC:arc(*ARC[R])
    if R=='stables':W.bridge();b=W.bridge;W.bridge=lambda:None
    W.arc=lambda *q,**k:None;k=CUT[n][R in('barracks','stables')];big('windmere',R,k if R!='barracks' else .97)

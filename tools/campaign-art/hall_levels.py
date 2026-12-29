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
            for u,k in((((2.4,.40),),((3.6,.56),),((-4.6,.66),(4.6,.66)))[n-1]):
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
        with at(x+(1.6,1.6,0)[n-1],y+(-.6,-.6,0)[n-1],T,(.25,.38,.58)[n-1]*1.29):Z.crowfield.queen(n)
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
            else:Z.charhold.basalt(4.6,4.4,2.8,5.6,5);shed(11.0,4.2,3.8,2.4,0,2.2,'roof','iron','basalt');[box('basalt',(u,2.0,0),(.6,2.8,3.6)) for u in(-1.8,1.8)];[horse(u,.8,-1.5,1.4,c,q) for u,c,q in((-3.6,'mane',1),(0,'bay',0),(3.6,'mane',1))];pen(7.2,4.8,'iron');hay(-5.4,-2.2,.3,1.1)
    def magetower(n):
        x,y=mid('charhold','magetower')
        with at(x,y,T):
            if n==1:tent(-2.4,.6,1.2,3.0)
            if n==2:hut(-3.4,.4,3.0,2.8,2.4,2.0,0,'stone','roof')
        big('charhold','magetower',(.27,.40,.56)[n-1],(1.2,1.0,0)[n-1],0)
CUT={4:(.76,.85),5:(.88,.93)}  # tall showpieces, long halls
def draw(D,R,n):
    if R.startswith('road') or R=='market':getattr(getattr(Z,D),R)();return
    if n<4:getattr(globals()[D],R)(n)
    else:big(D,R,CUT[n][R in('barracks','stables')])
HAS=('gullwatch','southwatch','crowfield','charhold')

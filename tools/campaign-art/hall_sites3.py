# The next places, one castle to a class: the same scene, units and rules as hall_sites.py and hall_sites2.py. Run them through hall_sites.py.
# Level 6 is drawn here; levels 1 to 5 are in hall_climb2.py, by the climb in HOUSE_HALLS.md.
from hall_sites2 import *
import hall_sites2 as Z2
HS.SMOOTH+=['bell','foam','turf','shell','tide','pearl','lips','oxhorn','rubbed']
H.PLAIN.update({'anvil':(.15,.165,.20,.38),'hammer':(.23,.25,.30,.34),'bell':(.30,.21,.085,.42),'foam':(.86,.93,.96,.9),'hot':(1.0,.30,.04,.5),'char':(.12,.11,.12,.9),'wave':(.50,.77,.88,.30),
 'shell':(.84,.66,.53,.42),'lips':(.90,.56,.56,.30),'tide':(.30,.46,.78,.42),'pearl':(.95,.86,.90,.22),'oxhorn':(.60,.43,.24,.36),'rubbed':(.72,.33,.15,.28),'night':(.07,.09,.24,.5),'molten':(1.0,.42,.08,.4)})
H.METAL.update({'rubbed':.7,'anvil':.55,'hammer':.6,'bell':.6})
_mat3=H.material
def _bare(name,snow):return _mat3(name,0 if name in('shell','tide','lips','pearl','oxhorn','rubbed') else snow)  # snow slides off a shell, a horn and polished copper
H.material=K.material=_bare
def spot(x,y,k=1.0,rot=T):return at(x,y,rot,k)
SPOT={  # the middle of each building's own ground, for its levels 1 to 5
 'oakford':{'armory':(-33.0,-43.0),'stables':(-4.0,-57.6),'barracks':(-8.0,-102.0),'magetower':(-38.0,10.0)},
 'breakwater':{'barracks':(-37.0,-27.0),'armory':(9.0,-49.0),'stables':(-31.0,-66.0),'magetower':(-43.0,10.0)},
 'barleydale':{'armory':(-6.0,-46.0),'barracks':(-37.0,-32.0),'stables':(-43.0,-68.0),'magetower':(37.0,-32.0)},
 'northgale':{'armory':(-31.0,-27.0),'barracks':(-1.0,-49.0),'stables':(-38.0,16.0),'magetower':(24.0,62.0)},
 'ashenbank':{'armory':(-9.0,-50.0),'barracks':(-33.0,-84.0),'stables':(-60.0,-59.0),'magetower':(-36.0,-23.0)},
 'redwater':{'armory':(-30.0,-42.0),'barracks':(4.0,-52.0),'stables':(37.0,-36.0),'magetower':(57.0,12.0)},
 'gloamwatch':{'armory':(-15.0,-30.0),'barracks':(19.0,-31.0),'stables':(9.0,-56.0),'magetower':(28.0,8.0)},
 'vesperhold':{'armory':(-10.0,-58.0),'barracks':(41.5,-58.0),'stables':(16.0,-86.0),'magetower':(29.5,-28.0)},
 'marshgate':{'armory':(-39.0,-5.5),'barracks':(20.0,-58.0),'stables':(-27.0,-35.0),'magetower':(-4.0,-35.0)},
 'pearlstrand':{'armory':(18.0,-34.0),'barracks':(-53.0,-30.5),'stables':(50.0,-36.0),'magetower':(-30.5,-24.0)},
 'glenwatch':{'armory':(-33.0,-20.0),'barracks':(26.0,-1.0),'stables':(24.0,-36.0),'magetower':(-54.0,-25.0)},
 'copperhill':{'armory':(-30.0,-24.0),'barracks':(10.0,-38.0),'stables':(-44.0,-52.0),'magetower':(-63.0,-28.0)}}
def to(D,R,P,gap=5.0):
    # the street as far as the small building of levels 1 and 2, which stands in the middle of its ground
    if LV>2:return P
    q=np.array(SPOT[D][R]);p=np.array(P[-1],float);d=q-p;n=np.linalg.norm(d);return P+[tuple(p+d*(1-gap/n))] if n>gap+1 else P
def link(c,d,w,a,b,r,mat):
    # one link round c: long way d, wide way w
    tube(mat,[tuple(np.array(c)+np.array(d)*a*math.cos(t)+np.array(w)*b*math.sin(t)) for t in np.linspace(0,2*PI,19)],r,9)
def chain(P,step=3.0,r=.55,mat='bronze',a=2.35,b=1.35,n=None):
    # a chain of big links along P, every second one turned
    L=[np.array(p,float) for p in spl(P,12)];D=np.concatenate(([0],np.cumsum([np.linalg.norm(q-p) for p,q in zip(L,L[1:])])));m=int(D[-1]/step)
    for j in range(m if n is None else min(m,n)):
        f=lambda d:np.array([np.interp(d,D,[p[i] for p in L]) for i in range(3)]);c=f((j+.5)*step);d=f((j+1)*step)-f(j*step);d/=np.linalg.norm(d);u=np.cross(d,(0,0,1.));u=u/np.linalg.norm(u) if np.linalg.norm(u)>.05 else np.array((1.,0,0));v=np.cross(u,d);link(c,d,v if j%2 else u,a,b,r,mat)
def foam(x,y,a,b,seed=1,n=26):
    # broken water round something that stands or pulls in the sea
    g=np.random.default_rng(seed)
    for k in range(n):t=2*PI*k/n+.1*g.random();q=.88+.22*g.random();ball('foam',x+a*q*math.cos(t),y+b*q*math.sin(t),.02,.5+.7*g.random(),.35+.4*g.random(),.12+.14*g.random(),8)
class oakford:
    # Oakford, House Metal: a giant's smithy. A hammer as long as the castle hangs over the road, and the stables are in the anvil it falls on.
    def look():style((.72,.80,1.0),(.52,.58,.72),(.62,.70,.86))
    def strap(p,q,w,h,mat='beam',n=5):
        # one great beam from p to q with iron bands
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);pitch=-math.degrees(math.asin(d[2]/L));yaw=math.degrees(math.atan2(d[1],d[0]))
        with pose(tuple((p+q)/2),0,pitch,yaw):
            box(mat,(0,0,-h/2),(L,w,h));[box('iron',((t-.5)*L,0,-h/2-.14),(.9,w+.28,h+.28)) for t in np.linspace(.05,.95,n)];[box('plank',(0,s*(w/2+.02),-h/2+h*f),(L,.06,.1)) for s in(-1,1) for f in(.3,.66)]
    def head(x,y,z,k=1.0):
        # the hammer's head: faces above and below, a waist between, rings round it
        with at(x,y,0,k,z):
            box('hammer',(0,0,0),(7.6,6.2,1.1),0,-.25);box('hammer',(0,0,1.1),(8.1,6.7,2.0));box('hammer',(0,0,3.1),(8.1,6.7,1.4),0,.9);box('hammer',(0,0,4.5),(5.9,4.6,3.2));box('hammer',(0,0,7.5),(7.4,6.0,2.6),0,.5)
            [box('gold',(0,0,q),(w,d,.34)) for q,w,d in((2.1,8.5,7.1),(8.0,7.8,6.4))];[box('iron',(s*3.6,0,4.4),(.5,5.2,3.4)) for s in(-1,1)]
    def armory():
        # the forge hall, the wheel that lifts the tail, and the hammer on its two towers
        with spot(-33.0,-43.0):
            ground(13.4,8.0,'cobble');ironhall(-3.4,4.4,16.0,6.8,0,7.0,5.0,nwin=6);[forge(u,.85,.1,2.3,3.4) for u in(-8.4,-5.2,1.4)];lamp((-4,-2.2,2.6),260);chimney(-10.6,6.6,2.3,0,17.0);chimney(-7.2,8.2,1.9,4,14.6);chimney(4.0,7.4,1.9,4,14.0)
            for q in(-1,1):sqtower(9.0,-1.4+q*4.0,2.7,0,14.4,roof=0,band='iron',win=False,spikes=True);pyramid(9.0,-1.4+q*4.0,2.6,2.6,14.6,2.8,.4)
            rod('steel',(9.0,-6.6,12.6),(9.0,3.8,12.6),.85,14);[lathe_y('gold',9.0,y,12.6,1.25,.4,18) for y in(-6.8,-3.9,1.1)]
            oakford.strap((-9.6,-1.4,7.4),(31.0,-1.4,22.6),2.1,2.3)
            with pose((31.0,-1.4,22.4),0,-16,0,1.05):oakford.head(0,0,-5.6)
            # the cam wheel at the tail
            wheel(-9.6,-3.4,4.9,4.6,'timber',0,8,.9);[box('iron',(-9.6+4.9*math.cos(a),-3.4,4.9+4.9*math.sin(a)-.5),(1.1,1.5,1.1)) for a in np.linspace(0,2*PI,7)[:-1]];rod('steel',(-9.6,-5.0,4.9),(-9.6,-.6,4.9),.5,10);[box('beam',(-9.6+s*1.5,-4.9,0),(.6,.6,5.4),0) for s in(-1,1)]
            anvil(-3.0,-4.6,.2,1.6);anvil(1.6,-5.2,-.3,1.6);rack(5.0,-5.6,-.2,4,2.4,'sword');barrel(-5.6,-5.6,1.2);ingots(12.2,-5.4,.3,1.4,3)
    def stables():
        # the anvil: horns at both ends, stalls where its waist is, and a bar of hot iron across the top
        with spot(-4.0,-57.6):
            ground(11.6,7.6,'straw');z=5.6
            box('anvil',(0,2.4,0),(17.0,7.0,.9),0,.5);box('anvil',(0,2.8,.8),(13.0,5.6,z-.8),0,.5);box('anvil',(0,2.4,z),(17.6,8.2,1.3),0,-.9);box('anvil',(0,2.4,z+1.3),(19.0,9.8,3.2));box('steel',(0,2.4,z+4.5),(18.4,9.2,.22));[box('gold',(0,2.4,z+q),(19.24,10.04,.3)) for q in(1.5,)]
            n=18;V=[]
            for j,t in enumerate(np.linspace(0,1,8)):
                r=(1-t**1.7)*2.3+.12;[V.append((-9.4-8.4*t,2.4+r*1.55*math.cos(2*PI*i/n),z+2.6+1.5*t+r*.95*math.sin(2*PI*i/n))) for i in range(n)]
            add('anvil',V,[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(7) for i in range(n)]+[tuple(range(7*n,8*n))]);box('anvil',(11.2,2.4,z+2.6),(4.4,6.0,1.9))
            box('hot',(1.6,2.2,z+4.7),(11.0,2.3,1.1),.10,.16);box('ember',(1.8,2.1,z+5.7),(9.0,1.5,.25),.10,.2);box('fire',(3.6,2.1,z+5.9),(4.2,1.0,.25),.10,.2);[rod('fire',(3.0+(1.0+.5*(k%3))*math.cos(k*.7),2.0+1.0*math.sin(k*.7),z+6.0),(3.0+(2.6+1.2*(k%3))*math.cos(k*.7),2.0+2.2*math.sin(k*.7),z+6.8+1.4*(k%2)),.07,4) for k in range(9)];lamp((2.4,-.6,z+7.4),330);lamp((2.4,2,z+8),120)
            for k in range(5):u=-4.8+2.4*k;window(u,-.02,.9,1.7,3.5,-PI/2,'black',False);[box('steel',(u+s*1.1,-.1,.8),(.3,.3,4.2)) for s in(-1,1)]
            [window(u,-2.55,z+2.0,.8,1.7,-PI/2,'glow') for u in(-7,-4.2,-1.4,1.4,4.2,7)];[rod('steel',(s*8.6,-2.0,0),(s*8.6,-2.0,z+1.3),.34,8) for s in(-1,1)]
            [horse(u,-.9,a,1.35,c,cl) for u,a,c,cl in((-4.8,-1.5,'bay',1),(-2.4,-1.7,'mane',0),(2.4,-1.4,'cream',1),(4.8,-1.6,'bay',0))];horse(-5.4,-4.9,.2,1.4,'mane',1);horse(4.6,-5.0,PI-.2,1.4,'bay',0);fence((-11.0,-7.3),(11.0,-7.3),1.4,'iron');hay(8.4,-3.8,.3,1.3);hay(-9.2,-3.2,.1,1.2)
    def barracks():
        # a square yard between four iron-strapped towers, and the hall with the great shield on its front
        with spot(-8.0,-102.0):
            ground(11.0,8.4,'sand');ironhall(0,5.4,14.0,5.6,0,7.4,5.4,nwin=6,cross=(0,5.2));door(0,1.6,.1,2.4,3.8);lamp((0,-.6,3),70);shield(0,1.5,6.2,1.9,cross=1)
            for x,y,h in((-9.2,5.4,12.6),(9.2,5.4,12.6),(-9.2,-6.0,8.0),(9.2,-6.0,8.0)):sqtower(x,y,3.2,0,h,roof=4.6 if y>0 else 3.4,band='iron',spikes=True,ban=3.0 if y>0 else 0)
            for q in(-1,1):box('stone',(q*9.2,-.4,0),(1.5,8.4,4.4));[box('stone',(q*9.2,-3.8+1.7*k,4.4),(1.5,.9,.8)) for k in range(5)];box('stone',(q*5.2,-6.2,0),(5.0,1.5,3.6));[box('stone',(q*(3.4+1.5*k),-6.2,3.6),(.8,1.5,.7)) for k in range(3)];brazier(q*2.0,-7.2,0,1.3)
            [dummy(u,v,.1*u,1.35) for u,v in((-6.0,-1.4),(-2.4,-3.0),(2.2,-1.6),(6.0,-3.0))];rack(-5.6,1.4,.2,5,2.4);rack(5.6,1.4,-.2,5,2.4,'sword')
    def magetower():
        # the smith's tongs stand on a strapped tower and hold up the crystal as if it had just come out of the fire
        with spot(-38.0,10.0):
            sqtower(0,0,5.6,0,13.6,roof=0,band='iron',spikes=True);window(0,-3.3,.1,1.9,3.2,-PI/2,'black');window(0,-3.4,.1,1.4,2.6,-PI/2,'crystal',False);lamp((0,-5.2,2),60,(.25,.6,1));[window(u,-2.86,z,.8,2.0,-PI/2,'crystal') for z in(5.0,9.2) for u in(-1.3,1.3)];[window(2.86,u,z,.8,2.0,0,'crystal') for z in(5.0,9.2) for u in(-1.2,1.2)]
            for s in(-1,1):tube('hammer',spl([(s*-1.0,0,13.4),(s*-.5,0,15.6),(s*.9,0,17.4),(s*3.4,0,19.8),(s*3.6,0,23.0),(s*1.7,0,26.0)],7),[.95-.014*k for k in range(36)],10);box('hammer',(s*1.9,0,25.0),(1.1,1.7,1.9),0,.2)
            lathe_y('gold',.1,-.9,16.6,1.25,.5,18);lathe_y('steel',.1,-1.25,16.6,.6,.3,12);gem(0,-.1,20.2,2.1);lamp((0,-3.4,22.6),420,(.25,.6,1));lamp((0,-2,26),80,(.25,.6,1))
    def market():
        for x,y,a in((-34.0,-78.0,0),(-26.6,-81.4,-.05),(-34.6,-87.0,.04))[:LV]:stall(x,y,T+a,1.05,'iron','cobble','stone',goods=('red','steel','loaf'))
    def road_armory():street(to('oakford','armory',[(-2,-3),(-5.4,-12),(-10,-20),(-15,-27),(-18,-33),(-19,-38)]),4.4,lamp_=HS.metalhold.lantern,seed=3)
    def road_stables():street(to('oakford','stables',[(-2,-3),(-5.4,-12),(-5,-22),(-1.6,-32),(.6,-41),(1.0,-49)]),4.4,lamp_=HS.metalhold.lantern,seed=5)
class breakwater:
    # Breakwater, House Frost: the castle is a white ship caught in the ice, and behind it comes the fleet that froze with it.
    def look():style((1.10,1.20,1.38),(.88,1.02,1.22),(.96,1.06,1.18))
    def ship(L,W,H,rise=2.4,ice=1.0,rows=1,prow=1):
        # a hull of white stone with a blunt stern to the left and a bow to the right, lying in broken ice; gives back half its width at x
        P=[(-.50,-.72),(-.30,-1),(.16,-1),(.36,-.66),(.50,0),(.36,.66),(.16,1),(-.30,1),(-.50,.72)];hull=[(x*L,y*W/2) for x,y in P];n=len(hull);g=np.random.default_rng(int(L*7+W))
        if ice:
            Q=[(x*1.13+(2.0 if x>.3*L else 0),y*1.32) for x,y in hull];yard(Q,.06,'iced')
            for k in range(n):
                (a,b),(c,d)=Q[k],Q[(k+1)%n]
                for t in np.linspace(0,1,max(2,int(math.hypot(c-a,d-b)/2.0)))[:-1]:x,y=a+(c-a)*t,b+(d-b)*t;box('ice' if g.random()>.4 else 'snowy',(x,y,-.3),(1.3+g.random(),1.0+.6*g.random(),.5+.5*g.random()),g.random()*3,.12)
        up=lambda x:H+(rise*max(0,(x/L-.12)/.38)**1.6)+(rise*.42 if x<-.45*L else 0)
        V=[(x*.84-.3,y*.72,-.2) for x,y in hull]+[(x+(1.5 if x>.48*L else 0),y,up(x)) for x,y in hull];add('stone',V,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],[[(0,0),(6,0),(6,H),(0,H)]]*n);yard([(x*.97,y*.97) for x,y in hull],H-.1,'plank')
        for k in range(n):
            p,q=np.array(V[n+k]),np.array(V[n+(k+1)%n]);d=q-p;m=max(2,int(np.linalg.norm(d)/1.15));r=math.atan2(d[1],d[0])
            for i in range(m):c=p+d*(i+.5)/m;box('stone',(c[0],c[1],c[2]-.9),(np.linalg.norm(d)/m*1.04,.6,1.25),r);i%2==0 and box('trim',(c[0],c[1],c[2]+.35),(np.linalg.norm(d)/m*.66,.55,.55),r)
            for f in(.40,.74):c=(p+q)/2;s=.84+.16*f;box('trim',(c[0]*s,c[1]*(.72+.28*f),c[2]*f),(np.linalg.norm(d)*s,.34,.3),r)
        if prow:horn('gold',.5*L+2.0,0,H+rise-.2,1.5,0,2.8,.5,.8)
        return lambda x:max(0,np.interp(x/L,[-.5,-.3,.16,.36,.5],[.72,1,1,.66,0]))*W/2
    def face(W,z,H):return -W/2*(.72+.28*z/H)-.10
    def sail(x,y,z,w,h,mast=None,bow=1.1):
        # a square sail full of a wind that stopped, on its yard; frost hangs from it
        m=8;V=[];box('beam',(x,y,z),(w*1.06,.36,.36))
        for j in range(7):
            for i in range(m+1):u=i/m-.5;V.append((x+u*w*(1-.06*math.sin(j/6*PI)),y-.3-bow*math.sin(j/6*PI)*math.cos(u*PI),z-h*j/6))
        add('cloth',V,[(j*(m+1)+i,(j+1)*(m+1)+i,(j+1)*(m+1)+i+1,j*(m+1)+i+1) for j in range(6) for i in range(m)]);c=y-.42-bow;q=min(w,h)*.2;add('gold',[(x-q*.8,c,z-h*.5),(x,c,z-h*.5-q),(x+q*.8,c,z-h*.5),(x,c,z-h*.5+q)],[(0,1,2,3)])
        Z2.stormhaven.icicles((x-w*.45,y-.35,z-h),(x+w*.45,y-.35,z-h),max(5,int(w*1.5)),1.2,int(w*3))
    def mast(x,y,z0,z1,r=.55,top=1):lathe('beam',x,y,[(r,z0),(r*.7,z1)],12);[lathe('gold',x,y,[(r*1.02,z),(r*1.02,z+.28)],12,False) for z in(z0+2.2,z0+4.6)];top and(lathe('plank',x,y,[(r*.8,z1-3.0),(r*2.4,z1-2.2),(r*2.4,z1-1.4)],14),flag(x,y,z1))
    def barracks():
        # the longship: shields along its side and the troops' hall on deck
        with spot(-37.0,-27.0):
            W,Hh=10.0,4.8;b=breakwater.ship(28,W,Hh,3.0)
            hall(-3.6,.6,14.0,6.0,Hh-.3,Hh+4.6,4.2,ww=.7,wh=2.2);stepgable(-3.6,.6,14.2,6.0,Hh+4.6,4.2,0,5);breakwater.mast(6.6,0,Hh,Hh+17.0);breakwater.sail(6.6,-.6,Hh+14.4,9.0,7.4)
            [shield(x,breakwater.face(W,3.9,Hh)-.35,4.3,.98,'cloth' if k%2 else 'ice') for k,x in enumerate(np.linspace(-9.6,3.6,8))];[window(x,breakwater.face(W,1.2,Hh),.9,.7,1.5,-PI/2,'glow') for x in(-8.6,-6.0,1.4,3.8)]
            arch(-2.2,breakwater.face(W,1,Hh)+.1,.1,2.4,3.0,1.0,3.4,3.6);ramp('plank',(-2.2,-8.6,.1),(-2.2,-4.6,.5),2.4,.0)
            with at(0,-9.0):[dummy(u,v,.1*u,1.35) for u,v in((-8.4,-.2),(-5.2,-1.4),(1.6,-1.2),(5.0,-.2))];rack(-11.4,.8,.3,5,2.4);rack(8.0,-.4,-.3,5,2.4,'sword')
    def armory():
        # the fire ship: its gun ports are forge mouths and its masts are chimneys
        with spot(9.0,-49.0):
            W,Hh=10.6,5.4;b=breakwater.ship(26,W,Hh,2.8);hall(-2.0,1.0,13.0,6.0,Hh-.3,Hh+3.2,3.6,ww=.7,wh=1.6);stepgable(-2.0,1.0,13.2,6.0,Hh+3.2,3.6,0,5)
            for x,h in((-5.4,20.0),(-.6,23.0),(4.0,19.0)):rtower(x,1.6,1.5,Hh,h-2.4,roof=None);lathe('coal',x,1.6,[(1.3,h-2.3),(1.3,h-2.2)],14);flames(x,1.6,h-2.5,1.0);lamp((x,0,h),90)
            for x in(-8.0,-4.4,-.8,2.8):box('stone',(x,-4.9,-.1),(3.1,2.8,4.6),0,.12);box('trim',(x,-4.9,4.4),(3.2,2.9,.35));forge(x,-6.24,.1,2.2,3.5)
            lamp((-2,-8.8,2.4),320);anvil(-5.6,-8.8,.2,1.6);anvil(-.2,-8.8,-.3,1.6);rack(4.6,-8.0,-.2,4,2.4,'sword');barrel(-8.4,-8.2,1.2);ingots(2.2,-9.0,.2,1.2,3)
    def stables():
        # the horse barge: broad and low, stalls cut in its side, hay on deck under an awning that froze stiff
        with spot(-31.0,-66.0):
            W,Hh=12.0,5.6;b=breakwater.ship(27,W,Hh,2.2);f=breakwater.face(W,1.6,Hh)
            for k in range(5):u=-8.2+3.6*k;window(u,f-.02,.1,2.3,4.0,-PI/2,'black');[box('trim',(u+s*1.5,f-.1,0),(.5,.5,4.4)) for s in(-1,1)]
            box('beam',(-4.0,0,Hh-.1),(.1,.1,.1));[rod('beam',(x,y,Hh-.2),(x,y,Hh+(5.4 if y>0 else 3.8)),.24,7) for x in(-9.6,-3.4,2.8) for y in(-4.2,4.2)];n=12;V=[]
            for i in range(n+1):
                for j in range(7):t=j/6;u=-10.4+14.0*i/n;V.append((u,-5.2+10.4*t,Hh+3.7+1.7*t+.9*math.sin(t*PI)-.35*math.sin(i*PI/3)**2))
            for i in range(n):add('cloth' if i%2 else 'canvas',[V[i*7+j] for j in range(7)]+[V[i*7+7+j] for j in range(7)],[(j,j+1,j+8,j+7) for j in range(6)]+[(j,j+7,j+8,j+1) for j in range(6)])
            Z2.stormhaven.icicles((-10.2,-5.2,Hh+3.7),(3.4,-5.2,Hh+3.7),20,1.3,3);[hay(u,v,.3*k,1.3,Hh) for k,(u,v) in enumerate(((-8.0,-2.0),(-5.6,-2.6),(-1.0,-2.2)))];[(barrel(5.6,-2.4,1.2,Hh),barrel(6.8,-1.6,1.1,Hh))]
            [horse(u,f-1.2,a,1.4,c,cl,mane='snowy' if c=='white' else 'mane') for u,a,c,cl in((-8.2,-1.5,'white',1),(-4.6,-1.7,'cream',0),(-1.0,-1.4,'white',1),(2.6,-1.6,'roan',0))];horse(-4.0,-10.2,.2,1.4,'white',0);horse(4.6,-9.6,PI-.3,1.4,'cream',1);fence((-11,-12.2),(9.0,-12.2),1.3,'timber');hay(8.4,-8.8,.2,1.2)
    def magetower():
        # the light ship: one tall white mast of a tower, and the crystal is its lantern
        with spot(-43.0,10.0):
            W,Hh=8.0,4.4;b=breakwater.ship(17,W,Hh,2.4);lathe('stone',-.6,0,[(3.3,Hh-.3),(2.9,Hh+1.4),(2.2,Hh+6),(1.9,Hh+14),(2.9,Hh+15.4),(2.9,Hh+16.2)],26);crenels(-.6,0,2.9,Hh+16.2,12,.46,.3);z=Hh+16.3
            [window(-.6+r*math.cos(a),r*math.sin(a),q,.8,2.2,a,'crystal') for q,r in((Hh+2.6,2.72),(Hh+7.0,2.16),(Hh+11.4,1.98)) for a in(-2.3,-1.5,-.6)]
            for k in range(6):a=PI/6+k*PI/3;rod('silver',(-.6+2.1*math.cos(a),2.1*math.sin(a),z),(-.6+2.1*math.cos(a),2.1*math.sin(a),z+4.6),.17,6)
            gem(-.6,0,z+.3,1.9);cone(-.6,0,2.3,z+4.6,4.4,14);lamp((-.6,-3.2,z+2.4),420,(.25,.6,1));lamp((-.6,-3,z+6),100,(.25,.6,1))
            for s in(-1,1):rod('leather',(-.6+s*1.6,-.3,Hh+15),(s*7.4-.2,-.3,Hh+(1.6 if s>0 else .8)),.09,4)
            breakwater.sail(4.4,-.4,Hh+7.6,4.6,3.8,bow=.7);rod('beam',(4.4,0,Hh),(4.4,0,Hh+9.4),.3,8);window(-2.2,breakwater.face(W,1,Hh),.2,1.7,2.9,-PI/2,'black');window(-2.2,breakwater.face(W,1,Hh)-.08,.2,1.2,2.3,-PI/2,'crystal',False);lamp((-2.2,-6,2),50,(.25,.6,1));[window(u,breakwater.face(W,2,Hh),1.6,.6,1.3,-PI/2,'crystal') for u in(1.0,3.0)]
    def boat(x,y,a,k):
        # a rowing boat hauled onto the ice, its awning over the goods
        with at(x,y,a,1.05):
            S=[(-3.6,.5),(-2.6,1.25),(0,1.5),(2.2,1.2),(3.8,.1)];V=[];m=5
            for u,w in S:V+=[(u,w*math.cos(t),.25+1.3*(1-math.sin(t))+(.5 if abs(u)>3 else 0)) for t in np.linspace(0,PI,m)]
            F=[(i*m+j,i*m+j+1,i*m+m+j+1,i*m+m+j) for i in range(4) for j in range(m-1)];add('timber',V,F+[f[::-1] for f in F]);[rod('beam',(i*2.2,j*1.1,.6),(i*2.2,j*1.1,4.4),.15,6) for i in(-1,1) for j in(-1,1)];awning(4.8,2.9,4.3,1.6,n=9,alt='snowy');box('plank',(0,-.3,1.1),(4.6,1.7,.5));[ball(('red','ice','loaf','orange')[(j+k)%4],-1.9+.55*j,-.7,1.8,.27,.27,.27,8) for j in range(8)]
    def market():
        for k,(x,y,a) in enumerate(((27.0,-31.0,0),(33.6,-35.4,-.1),(28.0,-41.0,.08))[:LV]):breakwater.boat(x,y,T+a,k)
    def lead(P,n):
        # a lane cut open through the ice: blue plates with white edges, buoy lanterns along it
        if LV<3:street(P,3.6,('cobble','stone','snowy'),seed=n);return
        street(P,4.4,('ice','iced','ice'),curb='snowy',lamp_=lambda x,y,a:(lathe('timber',x,y,[(.5,0),(.62,.6),(.4,1.2)],10),rod('iron',(x,y,1),(x,y,3.4),.09,5),ball('hearth',x,y,3.7,.42,.42,.5,9),lamp((x,y-.6,3.8),32)),seed=n)
    def road_barracks():breakwater.lead(to('breakwater','barracks',[(-2,-3),(-7,-11),(-14,-17),(-20,-21.5),(-25,-24.5)]),2)
    def road_armory():breakwater.lead(to('breakwater','armory',[(-2,-3),(-4,-13),(-1,-23),(3.0,-32),(5.4,-41)]),3)
class barleydale:
    # Barleydale, House Shade: the castle is a fist, and it holds the end of a bronze chain. What pulls at the other end is out in the sea.
    def look():style((.95,.93,.60),(.66,.60,.36),(.82,.80,.56))
    def block(x,y,w,d,h,rot=0,z=0,top=1,band=(.34,.8)):
        # a squat olive block bound in bronze
        with at(x,y,rot,1,z):
            box('stone',(0,0,0),(w+.8,d+.8,min(1.4,h*.25)),0,.28);box('stone',(0,0,0),(w,d,h));[box('bronze',(0,0,h*q),(w+.26,d+.26,.5)) for q in band];[box('bronze',(i*w/2,j*d/2,0),(.7,.7,h)) for i in(-1,1) for j in(-1,1)]
            if top:
                box('stone',(0,0,h),(w+1.0,d+1.0,.9));n=int((w+1)/1.5);m=int((d+1)/1.5);[box('stone',(((k+.5)/n-.5)*(w+1),j*(d/2+.3),h+.9),((w+1)/n*.58,.5,.8)) for k in range(n) for j in(-1,1)];[box('stone',(i*(w/2+.3),((k+.5)/m-.5)*(d+1),h+.9),(.5,(d+1)/m*.58,.8)) for k in range(m) for i in(-1,1)]
    def armory():
        # the winch house: the fires below turn a bronze drum on the roof, and it hauls the chain in link by link
        with spot(-6.0,-46.0):
            ground(11.4,7.8,'cobble');barleydale.block(-1.4,2.2,15.0,8.6,8.0);[forge(u,-2.15,.1,2.5,3.9) for u in(-6.4,-2.6,3.6)];lamp((-2,-4.8,2.8),300);[window(u,-2.2,5.2,.8,1.7,-PI/2,'hearth') for u in(-7.4,-4.5,-.6,1.4,5.6)]
            for q in(-1,1):box('stone',(1.6,2.2+q*3.9,8.8),(6.0,1.2,5.2),0,.5);box('bronze',(1.6,2.2+q*3.9,13.4),(2.6,1.5,.6))
            lathe_y('bronze',1.6,2.2,12.6,3.5,6.4,26);[lathe_y('gild',1.6,2.2+q*3.1,12.6,4.3,.5,26) for q in(-1,1)];add('bronze',[(1.6+3.6*math.cos(2*PI*k/28),-1.24,12.6+3.6*math.sin(2*PI*k/28)) for k in range(28)],[tuple(range(28)),tuple(range(27,-1,-1))]);[rod('gild',(1.6+1.1*math.cos(a),-1.5,12.6+1.1*math.sin(a)),(1.6+3.4*math.cos(a),-1.5,12.6+3.4*math.sin(a)),.28,6) for a in np.linspace(0,2*PI,7)[:-1]];ball('gild',1.6,-1.5,12.6,1.3,.7,1.3,16);ball('coal',1.6,-2.1,12.6,.5,.25,.5,10);[box('beam',(1.6+4.9*math.cos(a),-1.6,12.6+4.9*math.sin(a)-.4),(1.0,.9,1.0)) for a in np.linspace(0,2*PI,11)[:-1]]
            [link((1.6+3.95*math.cos(a),2.2+u,12.6+3.95*math.sin(a)),(-math.sin(a),0,math.cos(a)),(0,1,0) if k%2 else (math.cos(a),0,math.sin(a)),1.25,.8,.3,'bronze') for u in(-1.5,1.2) for k,a in enumerate(np.linspace(-.3,PI+.4,7))]
            chimney(-7.0,4.6,2.2,8.6,17.0,'bronze');chimney(-4.2,5.4,1.8,8.6,15.0,'bronze');anvil(-4.6,-5.6,.2,1.6);anvil(.6,-6.0,-.3,1.6);rack(6.8,-4.6,-.4,4,2.4,'sword');barrel(-9.4,-4.4,1.2);ingots(8.6,-5.6,.3,1.3,3,'bronze')
    def chain():
        # its own picture, so a tap on the winch house finds the house
        globals()['chain']([(-1.6,-46.5,16.8),(6.0,-48.4,14.6),(16.0,-50.8,9.6),(27.0,-53.6,4.2),(38.0,-56.4,-.6)],3.1,.58);foam(37.4,-56.0,4.4,3.0,4);foam(37.4,-56.0,2.2,1.5,5,12);ball('foam',38.0,-56.6,.0,1.3,1.0,.5,10)
    def barracks():
        # the capstan: the troops' round hall, and the bars they push to drill
        with spot(-37.0,-32.0):
            yard(poly(34,13.6,10.4),.10,'sand');[box('stone',(13.6*math.cos(a),10.4*math.sin(a),-.05),(1.5,.7,.5),math.atan2(10.4*math.cos(a),-13.6*math.sin(a))) for a in np.linspace(0,2*PI,48)[:-1]]
            r=5.6;lathe('stone',0,1.0,[(r+.7,-.1),(r+.3,1.0),(r,1.6),(r-.3,6.6),(r+.7,7.6),(r+.7,8.6)],32);[lathe('bronze',0,1.0,[(q,z),(q,z+.6)],32,False) for q,z in((r+.12,2.0),(r-.02,5.6))];crenels(0,1.0,r+.7,8.6,20,.8,.5);lathe('bronze',0,1.0,[(4.0,8.6),(3.8,10.6),(4.6,11.2),(4.6,12.6),(3.4,13.4),(.1,13.8)],24);ball('gild',0,1.0,14.0,1.1,1.1,.9,14)
            for k in range(10):
                a=2*PI*k/10+.16;c,s=math.cos(a),math.sin(a);rod('beam',(4.2*c,1+4.2*s,11.9),(9.6*c,1+9.6*s*.92,10.2),.46,8);rod('bronze',(8.6*c,1+8.6*s*.93,10.5),(9.8*c,1+9.8*s*.92,10.1),.60,8);rod('leather',(9.3*c,1+9.3*s*.92,10.2),(9.3*c,1+9.3*s*.92,1.5),.10,4)
                if s<.35:dummy(9.3*c,1+9.3*s*.92-.5,a+PI/2,1.35)
            [window((r-.1)*math.cos(a),1+(r-.1)*math.sin(a),2.9,1.0,2.2,a,'glow') for a in(-2.5,-2.0,-1.14,-.64)];window(0,1-r-.12,.1,2.5,4.0,-PI/2,'black');window(0,1-r-.22,.1,1.9,3.3,-PI/2,'glow',False);lamp((0,-7,3),70);shield(0,1-r-.5,6.2,1.2,cross=1)
            rack(-10.2,-3.4,.7,5,2.4);rack(10.2,-3.4,-.7,5,2.4,'sword')
    def stables():
        # five links stand half in the ground, and the stalls are in their arches
        with spot(-43.0,-68.0):
            ground(12.0,6.8,'straw')
            for k in range(5):
                u=-8.8+4.4*k;tube('bronze',[(u+2.5*math.cos(t),-.9,7.4*math.sin(t)**.9) for t in np.linspace(.0,PI,17)],.74,10);box('stone',(u-2.2,2.0,0),(.9,5.6,5.4));k==4 and box('stone',(u+2.2,2.0,0),(.9,5.6,5.4));window(u,-.55,.1,3.2,5.4,-PI/2,'black',False)
            box('stone',(0,5.2,0),(19.0,1.2,6.2));box('black',(0,1.9,0),(18.0,4.6,5.0));n=14;m=8;V=[]
            for i in range(n+1):
                for j in range(m+1):t=j/m;V.append((-10.2+20.4*i/n,-1.1+7.4*t,6.3+1.5*math.sin(t*PI)+.3*math.cos(i*PI*10/n)))
            add('roof',V,[(i*(m+1)+j,i*(m+1)+m+1+j,i*(m+1)+m+2+j,i*(m+1)+j+1) for i in range(n) for j in range(m)],[[(i,j),(i+1,j),(i+1,j+1),(i,j+1)] for i in range(n) for j in range(m)]);add('trim',[V[i*(m+1)] for i in range(n+1)]+[(V[i*(m+1)][0],V[i*(m+1)][1],V[i*(m+1)][2]-.5) for i in range(n+1)],[(i,n+1+i,n+2+i,i+1) for i in range(n)]);[add('stone',[V[i*(m+1)+j] for j in range(m+1)]+[(V[i*(m+1)+m][0],V[i*(m+1)+m][1],5),(V[i*(m+1)][0],V[i*(m+1)][1],5)],[tuple(range(m+3)),tuple(range(m+2,-1,-1))]) for i in(0,n)]
            [horse(u,-1.5,a,1.42,c,cl) for u,a,c,cl in((-8.8,-1.5,'bay',1),(-4.4,-1.7,'cream',0),(0,-1.4,'mane',1),(4.4,-1.6,'bay',0),(8.8,-1.5,'roan',1))];horse(-5.0,-5.0,.2,1.4,'cream',1);horse(4.4,-5.2,PI-.2,1.4,'bay',0);fence((-11.6,-6.6),(11.6,-6.6),1.4);hay(-10.0,-4.4,.3,1.3);hay(9.6,-4.2,.1,1.2)
    def magetower():
        # a mooring post as tall as a keep stands in the surf with the chain round its neck; the mage lives in it
        with spot(37.0,-32.0):
            rocks(0,0,6.4,5.0,22,1.3,3,'stone');foam(0,-.4,8.0,6.2,2,34);lathe('stone',0,0,[(5.4,-.4),(4.9,1.6),(4.2,2.6),(3.7,6),(3.5,12.6),(3.9,13.6)],28);lathe('bronze',0,0,[(3.9,13.4),(5.4,14.6),(5.6,15.8),(5.2,16.6),(3.4,17.2)],28);[lathe('bronze',0,0,[(r,z),(r,z+.55)],28,False) for r,z in((3.95,5.2),(3.72,9.0))];lathe('stone',0,0,[(3.0,17.0),(2.7,18.4),(3.1,18.9)],20)
            for k in range(6):a=k*PI/3+.3;horn('bronze',2.6*math.cos(a),2.6*math.sin(a),18.8,.5*math.cos(a),.5*math.sin(a),4.2,.42,-.9)
            gem(0,-.1,19.0,2.0);lamp((0,-3.4,21.4),440,(.25,.6,1));[window((3.62)*math.cos(a),3.62*math.sin(a),z,.9,2.2,a,'crystal') for z in(6.4,10.2) for a in(-2.2,-1.3,-.4)];window(0,-4.35,2.2,1.9,3.2,-PI/2,'black');window(0,-4.45,2.2,1.4,2.6,-PI/2,'crystal',False);lamp((0,-6.4,4),60,(.25,.6,1));ramp('stone',(0,-4.4,2.2),(-3.4,-7.8,.2),2.0)
            [link((4.15*math.cos(a),4.15*math.sin(a),12.0+.16*k),(-math.sin(a),math.cos(a),0),(0,0,1) if k%2 else (math.cos(a),math.sin(a),0),1.5,.95,.36,'bronze') for k,a in enumerate(np.linspace(-PI,PI*.8,12))]
        chain([(13.6,-5.0,6.0),(20.0,-12.6,5.4),(27.0,-21.6,7.6),(33.4,-29.2,12.4)],2.7,.46,a=2.0,b=1.15)
    def market():
        for x,y,a in((-15.6,-64.6,0),(-8.4,-67.8,-.05),(-16.0,-72.8,.04))[:LV]:stall(x,y,T+a,1.05,'timber','cobble','stone',goods=('orange','loaf','red'))
    def way(P,n):
        if LV<3:street(P,3.6,('stone','floor','cobble'),seed=n);return
        street(P,4.4,('stone','trim','floor'),edge=lambda x,y,a,j,q:box('bronze' if j%4==0 else 'stone',(x,y,-.05),(.98,.5,.62 if j%4==0 else .42),a),lamp_=lambda x,y,a:(lathe('stone',x,y,[(.6,0),(.5,1.6)],8),lathe('bronze',x,y,[(.3,1.6),(.85,2.4),(.8,2.6)],12),flames(x,y,2.5,.5),lamp((x,y-.6,3.4),34)),seed=n)
    def road_barracks():barleydale.way(to('barleydale','barracks',[(-2,-3),(-6,-10),(-12,-15),(-18,-20),(-25.6,-27.0)]),2)
    def road_armory():barleydale.way(to('barleydale','armory',[(-2,-3),(-4,-12),(-5,-21),(-6,-30),(-7,-38)]),3)
class northgale:
    # Northgale, House Ashborne: the north wind has bent every roof here. The lighthouse on the shore is dark on the land's side, and only from the sea can you see its fire.
    def look():style((.52,.50,.52),(.40,.38,.40),(.44,.41,.40))
    def cap(x,y,r,z,h,lean=1.0,n=10):bentcone(x,y,r,z,h,r*1.5*lean,-.35*r*lean,n)
    def turret(x,y,r,z,h,lit=1):
        lathe('stone',x,y,[(r*1.35,-.1),(r*1.05,min(3,z*.2)),(r*.95,z-1.2),(r*1.25,z-.5),(r*1.25,z)],10);northgale.cap(x,y,r*1.1,z,h);lit and [window(x+r*.97*math.cos(a),y+r*.97*math.sin(a),z-3.8,.45,2.0,a,'hearth') for a in(-1.57,-.4)]
    def smithy():box('stone',(-7.2,2.6,0),(6.4,6.2,7.4));northgale.cap(-7.2,2.6,3.5,7.4,8.0,1.0,8);box('trim',(-7.2,2.6,7.0),(6.9,6.7,.5));forge(-7.2,-.55,.1,2.8,4.2);lamp((-7.2,-3,2.8),150)
    def armory():
        # the fog bell: it hangs in a stone arch over the forge, and the fire keeps it warm enough to ring all winter
        with spot(-31.0,-27.0):
            ground(12.0,7.6,'coal','trim')
            for q in(-1,1):box('stone',(3.2+q*6.0,2.0,0),(2.6,4.4,15.0),0,.35);box('stone',(3.2+q*7.4,2.0,0),(1.6,3.2,9.0),0,.3);spike(3.2+q*6.0,2.0,15.0,4.4,.9,'trim',4);[window(3.2+q*6.0,-.1,z,.6,2.4,-PI/2,'hearth') for z in(4.0,9.4)]
            P=[(3.2+5.4*math.cos(t),2.0,13.2+6.2*math.sin(t)**.85) for t in np.linspace(.02,PI-.02,15)];tube('stone',P,1.25,8);spike(3.2,2.0,19.6,4.6,.8,'trim',4);box('beam',(3.2,2.0,14.6),(10.4,1.2,1.2));[box('iron',(3.2+u,2.0,14.4),(.7,1.5,1.7)) for u in(-3.4,0,3.4)]
            x,y,z=3.2,2.0,5.4;lathe('bell',x,y,[(4.3,z),(4.35,z+.5),(3.7,z+1.6),(3.0,z+3.6),(2.7,z+5.6),(2.5,z+7.0),(1.6,z+8.0),(.6,z+8.4)],32);[hoop(x,y,z+h,r,0,0,'gild',.16,32) for h,r in((.9,4.2),(1.5,3.85),(6.4,2.68))];lathe('coal',x,y,[(3.6,z+.05),(.1,z+.06)],20);ball('iron',x,y-.2,z-.3,1.0,1.0,1.2,12);rod('iron',(x,y,z),(x,y,z+2),.3,6);lathe('bell',x,y,[(.8,z+8.2),(.8,z+9.4)],10)
            lathe('stone',x,y,[(4.6,-.1),(4.4,1.2),(3.8,1.4)],24);lathe('lava',x,y,[(3.5,1.42),(.1,1.5)],20);flames(x,y,1.4,1.5);[flames(x+2*math.cos(a),y+1.6*math.sin(a),1.3,1.0) for a in(-2.4,-.8,.6,2.4)];lamp((x,y-4.2,3.4),420);lamp((x,y-1.6,4),160)
            northgale.smithy();anvil(-8.6,-4.4,.2,1.6);anvil(-3.0,-5.2,-.3,1.6);rack(9.4,-4.6,-.3,4,2.4,'sword');barrel(-11.0,-3.2,1.2);ingots(4.6,-5.8,.2,1.2,3)
    def barracks():
        # a long hall in the lee of its own ribs: they rise behind it and bend over the roof
        with spot(-1.0,-49.0):
            box('stone',(0,3.4,0),(17.0,6.6,7.2),0,.04);box('trim',(0,3.4,6.8),(17.4,7.0,.5));gable(0,3.4,17.0,6.6,7.2,5.0,0,.4)
            for q in(-1,1):northgale.turret(q*9.2,.2,1.7,11.0,8.0);northgale.turret(q*9.2,6.8,1.5,13.4,8.4,0)
            for u in(-5.2,5.2):box('stone',(u,1.2,7.0),(2.4,2.6,3.6));window(u,-.14,7.9,.8,2.0,-PI/2,'hearth');northgale.cap(u,1.2,1.75,10.6,5.0,1.0,8)
            box('stone',(0,1.0,0),(5.2,3.6,11.6));[window(v,-.84,8.2,.7,2.4,-PI/2,'hearth') for v in(-1.1,1.1)];box('trim',(0,1.0,11.2),(5.8,4.2,.5));northgale.cap(0,1.0,3.2,11.7,11.0,1.0,8)
            [box('stone',(u,-.1,0),(.9,1.0,6.6),0,.16) for u in(-8.0,-5.2,-2.4,2.4,5.2,8.0)];[window(u,.05,3.4,.55,2.4,-PI/2,'hearth') for u in(-6.6,-3.8,3.8,6.6)];arch(0,-.9,0,2.4,4.6,1.0,4.0,6.4,ring='trim',glow=False);window(0,-1.46,.1,2.0,3.9,-PI/2,'black');window(0,-1.54,.1,1.3,2.9,-PI/2,'hearth',False);lamp((0,-2.8,3),60)
            with at(0,-5.4):
                ground(10.4,4.2,'coal','trim');[dummy(u,v,.1*u,1.35) for u,v in((-6.6,-.4),(-2.4,-1.8),(2.2,-.4),(6.4,-1.7))];rack(-8.4,2.2,.3,5,2.4);rack(8.4,2.2,-.3,5,2.4,'sword');[(lathe('iron',u,-3.6,[(.5,0),(.2,.5),(.18,3.4),(.7,4.0)],8),flames(u,-3.6,3.8,.6),lamp((u,-4.4,4.6),40)) for u in(-9.8,9.8)]
    def stables(ks=range(7),caps=range(7)):
        # the stalls curl round a yard like a hand round a candle, each under a hood of its own
        with spot(-38.0,16.0):
            yard(poly(28,11.4,8.6,0,-.6),.10,'straw')
            for k in ks:
                a=math.radians(206-32.5*k);x,y=8.2*math.cos(a),-.2+6.4*math.sin(a);o=a+PI
                with at(x,y,o+PI/2):box('stone',(0,1.0,0),(4.4,3.6,4.8),0,.05);window(0,-.84,.1,2.3,3.8,-PI/2,'black')
                k in caps and northgale.cap(x+.6*math.cos(a),y+.6*math.sin(a),2.55,4.8,5.2+.5*(k%2),.9,8)
            [horse(u,v,a,1.4,c,cl) for u,v,a,c,cl in((-5.2,1.0,-.6,'mane',1),(-.6,3.4,-1.6,'mane',0),(4.6,1.6,-2.4,'bay',1),(-2.4,-2.4,.3,'mane',1),(3.0,-3.4,PI-.4,'mane',0))];P=[(10.8*math.cos(t),-.8+8.0*math.sin(t)) for t in np.linspace(-PI+.25,-.25,9)];[fence(p,q,1.3,'iron') for p,q in zip(P,P[1:])];hay(-7.4,-3.4,.3,1.2);hay(7.4,-2.6,.2,1.2)
    def magetower():
        # the lighthouse: stone shutters toward the land, and the crystal burning behind them for the sea
        with spot(24.0,62.0,1.0,math.radians(-10)):
            rocks(0,1,7.0,5.2,20,1.6,3,'stone');lathe('stone',0,0,[(6.0,-.2),(5.4,1.6),(4.6,3.2),(3.9,9),(3.3,18),(3.1,24),(4.6,26.0),(4.6,26.8)],12);[lathe('trim',0,0,[(r,z),(r,z+.5)],12,False) for r,z in((4.1,8.6),(3.5,17.0))];crenels(0,0,4.6,26.8,16,.5,.3)
            gem(0,1.4,27.0,2.5);lamp((0,5.0,29.6),900,(.25,.6,1));lamp((5.0,1.4,29),260,(.25,.6,1));lamp((-5.0,1.4,29),260,(.25,.6,1))
            n=9
            for k in range(n):a=-PI+.42+(PI-.84)*k/(n-1);box('stone',(3.3*math.cos(a),3.0*math.sin(a)-.1,26.8),(1.0,.55,5.4),a+PI/2+.34)
            [window(3.0*math.cos(a),-.1+2.9*math.sin(a),28.0,.22,3.0,a,'crystal',False) for a in(-2.2,-1.57,-.95)];[box('stone',(s*3.5,1.8,26.8),(.7,.9,5.4)) for s in(-1,1)];box('trim',(0,.4,32.0),(8.0,7.0,.5));northgale.cap(0,.4,3.9,32.4,9.0,1.0,10)
            window(0,-5.0,1.8,1.9,3.4,-PI/2,'black');window(0,-5.1,1.8,1.3,2.6,-PI/2,'crystal',False);lamp((0,-7,3.6),50,(.25,.6,1));ramp('stone',(0,-5.0,1.8),(0,-9.0,.05),2.4);[window(r*math.cos(a),r*math.sin(a),z,.6,2.0,a,'crystal') for z,r,a in((11.4,3.78,-1.3),(20.0,3.24,-1.8))]
    def market():
        for x,y,a in((-37.0,-44.6,0),(-29.6,-47.6,-.05),(-22.4,-50.8,-.08))[:LV]:stall(x,y,T+a,1.05,'dark','coal','stone',goods=('orange','loaf','red'))
    def road_armory():Z2.ashenhold.ashway(to('northgale','armory',[(-2,-3),(-6,-10),(-12,-15),(-18,-19),(-21.6,-22)]),2)
    def road_barracks():Z2.ashenhold.ashway(to('northgale','barracks',[(-2,-3),(-3,-13),(-2.6,-23),(-1.4,-32),(-1,-40)]),3)
def gear(mat,x,y,z,r,t,n=14,flat=0,a0=0,tooth=.16,holes=5,inner='black'):
    # a cogwheel: standing with its face to the front, or lying flat with its face up
    P=[]
    for k in range(n):
        for da,q in((-.30,1-tooth),(-.20,1),(.20,1),(.30,1-tooth)):a=a0+2*PI*(k+da)/n;P.append((r*q*math.cos(a),r*q*math.sin(a)))
    m=len(P);f=(lambda u,v,w:(x+u,y+v,z+w)) if flat else (lambda u,v,w:(x+u,y-w,z+v));V=[f(u,v,0) for u,v in P]+[f(u,v,t) for u,v in P];c=[f(0,0,0),f(0,0,t)];F=[(k,(k+1)%m,(k+1)%m+m,k+m) for k in range(m)];
    add(mat,V+c,F+[(2*m+1,m+k,m+(k+1)%m) for k in range(m)])
    for k in range(holes):
        b=a0+2*PI*k/holes+.3;u,v=r*.54*math.cos(b),r*.54*math.sin(b);h=r*.21
        if inner:add(inner,[f(u+h*math.cos(g),v+h*math.sin(g),t+.03) for g in np.linspace(0,2*PI,17)[:-1]],[tuple(range(16))])
    for q,w in((.26,.5),(.13,.9)):
        add('steel' if q>.2 else 'gold',[f(r*q*math.cos(g),r*q*math.sin(g),t+w*e) for e in(0,1) for g in np.linspace(0,2*PI,19)[:-1]],[(k,(k+1)%18,(k+1)%18+18,k+18) for k in range(18)]+[tuple(range(18,36))])
class ashenbank:
    # Ashenbank, House Metal: an iron clock lies in the snow before the gates. Each building is one of its hours, and the great wheel turns between them.
    C=(-34.5,-51.0);R=17.0
    def look():style((.72,.80,.98),(.52,.58,.70),(.66,.72,.84))
    def dial():
        # the ring with its hours, the great wheel, and the two hands
        cx,cy=ashenbank.C;R=ashenbank.R;r0=R-3.4
        with at(cx,cy):
            n=60;A=np.linspace(0,2*PI,n+1)
            for r1,r2,h,mt in((r0,R,.35,'iron'),(r0+.5,r0+.9,.42,'steel'),(R-.9,R-.5,.42,'steel')):add(mt,[(q*math.cos(a),q*math.sin(a),h) for q in(r1,r2) for a in A],[(k,n+1+k,n+2+k,k+1) for k in range(n)]);add(mt,[(r2*math.cos(a),r2*math.sin(a),z) for z in(-.1,h) for a in A],[(k,k+1,n+2+k,n+1+k) for k in range(n)]);add(mt,[(r1*math.cos(a),r1*math.sin(a),z) for z in(-.1,h) for a in A],[(k+1,k,n+1+k,n+2+k) for k in range(n)])
            for h in range(12):
                a=h*PI/6;c,d=math.cos(a),math.sin(a);big=h%3==0
                for o in((-.42,.42) if big else (0,)):box('gold' if big else 'steel',((r0+1.7)*c-o*1.5*d,(r0+1.7)*d+o*1.5*c,.36),(2.1,.5,.16),a)
                lathe('iron',(R+.9)*c,(R+.9)*d,[(.5,-.1),(.4,1.5),(.6,1.8)],8);(h%3) and (ball('hearth',(R+.9)*c,(R+.9)*d,2.2,.42,.42,.5,8),lamp(((R+.9)*c,(R+.9)*d-.6,2.4),30))
            yard(poly(40,r0,r0),.05,'cobble');gear('hammer',0,0,.1,9.2,1.5,20,1,.06,.13,6,'coal');gear('bronze',8.3,7.1,.1,3.8,1.2,11,1,.1,.18,0);gear('bronze',-9.7,-4.7,.1,3.4,1.2,10,1,.2,.18,0)
            # the hands, on one post; they stand at ten to two
            lathe('iron',0,0,[(1.9,1.5),(1.5,3.0),(1.1,3.2),(1.1,4.0)],16);lathe('gold',0,0,[(1.3,4.0),(1.1,4.6),(.1,5.0)],14)
            for a,L,w,z in((math.radians(146),8.4,1.25,3.3),(math.radians(28),12.6,.85,3.75)):
                c,d=math.cos(a),math.sin(a);P=[(-3.0,w*.8),(0,w),(L*.68,w*.55),(L*.68,w*1.5),(L,0)];P=P+[(u,-v) for u,v in P[-2::-1]];V=[(u*c-v*d,u*d+v*c,z+q) for q in(0,.5) for u,v in P];k=len(P);F=[(j,(j+1)%k,(j+1)%k+k,j+k) for j in range(k)];add('gold',V,F+[tuple(range(k,2*k))])
    def armory():
        # three o'clock: the wheelwright's hall, driven by its own cogs
        with spot(-9.0,-50.0):
            ground(10.4,7.4,'cobble');ironhall(0,3.0,15.0,7.0,0,7.4,5.0,nwin=6);[forge(u,-.68,.1,2.4,3.6) for u in(-5.2,5.2)];lamp((-5,-3.2,2.8),150);lamp((5,-3.2,2.8),150);chimney(-5.8,5.4,2.2,0,17.0);chimney(5.8,5.4,2.2,0,15.0)
            box('stone',(0,.2,0),(6.0,2.2,10.6));pyramid(0,.2,6.6,3.0,10.6,3.2,.4);gear('hammer',0,-1.0,6.3,3.9,.7,16,0,.1,.15,6);gear('bronze',-4.9,-.9,9.3,2.1,.6,10,0,.2,.2,0);gear('bronze',4.9,-.9,9.3,2.1,.6,10,0,.1,.2,0);door(0,-.95,.1,1.9,2.6)
            anvil(-2.6,-4.4,.2,1.6);anvil(2.6,-4.6,-.3,1.6);rack(8.0,-3.4,-.4,4,2.4,'sword');barrel(-8.4,-4.2,1.2);ingots(6.0,-5.6,.3,1.3,3)
    def barracks():
        # six o'clock: one square keep of a hall, a bell on its roof that strikes the hour
        with spot(-33.0,-84.0):
            ground(11.4,7.6,'sand');ironhall(0,3.4,17.0,7.2,0,8.0,5.4,nwin=7)
            for q in(-1,1):sqtower(q*8.8,2.6,3.6,0,11.4,roof=4.2,band='iron',spikes=True,ban=3.0)
            box('stone',(0,1.0,0),(5.6,4.0,13.4));[box('iron',(q*2.7,-.9,0),(.5,.5,13.4)) for q in(-1,1)];box('trim',(0,1.0,13.2),(6.2,4.6,.5));[box('iron',(i*2.4,1.0+j*1.6,13.6),(.6,.6,3.6)) for i in(-1,1) for j in(-1,1)];lathe('bell',0,1.0,[(1.7,13.9),(1.65,14.2),(1.1,15.2),(.9,16.3),(.2,16.8)],20);pyramid(0,1.0,6.4,4.8,17.2,4.0,.4)
            lathe_y('canvas',0,-1.05,9.6,2.0,.2,26);hoop(0,-1.2,9.6,2.0,PI/2,0,'gold',.2,28);[box('iron',(1.62*math.cos(a),-1.2,9.6+1.62*math.sin(a)-.12),(.24,.1,.24)) for a in np.linspace(0,2*PI,13)[:-1]];rod('iron',(0,-1.3,9.6),(-1.0,-1.3,10.4),.13,5);rod('iron',(0,-1.3,9.6),(.3,-1.3,11.2),.1,5)
            door(0,-1.05,.1,2.4,3.8);lamp((0,-3.4,3),70);[dummy(u,v,.1*u,1.35) for u,v in((-7.0,-3.0),(-3.4,-4.6),(3.4,-3.0),(7.0,-4.6))];rack(-9.6,-3.2,.3,5,2.4);rack(9.6,-3.2,-.3,5,2.4,'sword');[brazier(q*2.0,-5.6,0,1.2) for q in(-1,1)]
    def stables():
        # nine o'clock: half a cogwheel stands in the ground, and the stalls are cut through it
        with spot(-60.0,-59.0):
            ground(11.4,7.0,'straw');n=11;R=8.8;P=[]
            for k in range(n):
                for da,q in((-.30,.86),(-.20,1),(.20,1),(.30,.86)):a=PI*(k+.5+da)/n;P.append((R*q*math.cos(a),.95*R*q*math.sin(a)))
            P=[(R*.86,0)]+P+[(-R*.86,0)];m=len(P);V=[(u,y,v) for y in(-.6,5.2) for u,v in P];F=[(k,k+1,k+1+m,k+m) for k in range(m-1)];add('hammer',V,F+[tuple(range(m)),tuple(range(m,2*m))])
            tube('gold',[(6.9*math.cos(a),-.72,6.9*.95*math.sin(a)) for a in np.linspace(0,PI,25)],.17,7);[box('steel',(5.9*math.cos(a),-.7,5.6*math.sin(a)-.2),(.5,.2,.5)) for a in np.linspace(.2,PI-.2,9)]
            for u,h in((-5.0,3.6),(-1.7,4.4),(1.7,4.4),(5.0,3.6)):window(u,-.64,.1,2.3,h,-PI/2,'black')
            gear('steel',0,-.62,6.1,1.25,.3,9,0,0,.2,0);[horse(u,-1.4,a,1.38,c,cl) for u,a,c,cl in((-5.0,-1.5,'bay',1),(-1.7,-1.7,'mane',0),(1.7,-1.4,'cream',1),(5.0,-1.6,'bay',0))];horse(-5.0,-5.0,.2,1.4,'mane',1);horse(4.4,-5.2,PI-.2,1.4,'bay',0);fence((-11.0,-6.7),(11.0,-6.7),1.4,'iron');hay(9.8,-3.0,.3,1.3);hay(-9.8,-2.8,.1,1.2)
    def magetower():
        # twelve o'clock: the clock's case, and the crystal is the pendulum
        with spot(-36.0,-23.0):
            box('stone',(0,0,0),(7.0,6.0,2.0),0,.1);door(0,-3.0,.1,1.5,1.7);[box('stone',(i*2.5,j*2.0,2.0),(1.2,1.2,15.0)) for i in(-1,1) for j in(-1,1)];box('stone',(0,2.2,2.0),(5.4,.8,15.0));box('black',(0,1.75,2.2),(4.0,.1,14.4));[box('iron',(0,j*2.05,z),(6.4,1.4,.5)) for z in(2.0,16.6) for j in(-1,1)];[box('iron',(i*2.5,0,z),(1.4,5.2,.5)) for z in(2.0,9.4,16.6) for i in(-1,1)]
            box('stone',(0,0,17.0),(7.2,6.2,6.4));[box('iron',(i*3.5,j*3.0,17.0),(.6,.6,6.4)) for i in(-1,1) for j in(-1,1)];lathe_y('canvas',0,-3.15,20.2,2.5,.2,28);hoop(0,-3.3,20.2,2.5,PI/2,0,'gold',.22,30);[box('iron',(2.05*math.cos(a),-3.3,20.2+2.05*math.sin(a)-.14),(.28,.1,.28)) for a in np.linspace(0,2*PI,13)[:-1]];rod('iron',(0,-3.45,20.2),(-1.2,-3.45,21.1),.15,5);rod('iron',(0,-3.45,20.2),(.5,-3.45,22.2),.12,5)
            pyramid(0,0,8.0,7.0,23.4,7.0,.45);rod('gold',(.2,-.6,16.8),(-1.0,-.6,9.4),.2,7);gem(-1.1,-.6,3.9,1.9);lamp((-1,-3.6,6.4),420,(.25,.6,1));lamp((-1,.8,7),120,(.25,.6,1));[lathe('iron',q*4.6,-3.4,[(.45,0),(.3,.5),(.25,3.0),(.6,3.4)],8) for q in(-1,1)];[(ball('crystal',q*4.6,-3.4,3.9,.5,.5,.6,8),lamp((q*4.6,-4.2,4),36,(.25,.6,1))) for q in(-1,1)]
    def market():
        for x,y,a in((-9.0,-77.0,0),(-1.6,-80.4,-.05),(-9.6,-86.0,.04))[:LV]:stall(x,y,T+a,1.05,'iron','cobble','stone',goods=('red','steel','loaf'))
    def road_armory():street(to('ashenbank','armory',[(0,-3),(-.6,-12),(-2.4,-22),(-4.6,-32),(-6.0,-41)]),4.4,lamp_=HS.metalhold.lantern,seed=3)
    def road_magetower():street(to('ashenbank','magetower',[(-2,-3),(-9,-10),(-17,-16),(-25,-21.5),(-31.4,-25)]),4.4,lamp_=HS.metalhold.lantern,seed=5)
class redwater:
    # Redwater, House Frost: the sea came over the land one night and froze. The buildings ride on the crests of its waves.
    def look():style((1.16,1.28,1.52),(.96,1.12,1.38),(1.02,1.12,1.30))
    LIP=1.3
    def wave(L=26,D=12,h=3.6,lip=5.0,seed=1,foamy=1):
        # one frozen wave running to the right: a long back, a flat shoulder to build on, and the crest that curls over
        lip=max(.1,lip*redwater.LIP);foamy=foamy and redwater.LIP>.9;g=np.random.default_rng(seed);x0=-L/2;P=[(x0,0),(x0+L*.10,h*.42),(x0+L*.22,h*.86),(x0+L*.32,h),(x0+L*.68,h),(x0+L*.77,h+lip*.34),(x0+L*.86,h+lip*.80),(x0+L*.94,h+lip),(x0+L*1.02,h+lip*.80),(x0+L*1.045,h+lip*.46),(x0+L*.985,h+lip*.56),(x0+L*.925,h+lip*.34),(x0+L*.90,h*.80),(x0+L*.93,h*.30),(x0+L*1.0,0)]
        m=len(P);S=7;V=[]
        for j in range(S):
            t=j/(S-1);y=-D/2+D*t;w=1-.34*abs(2*t-1)**2.4
            for k,(u,z) in enumerate(P):V.append((u*(.90+.10*w)+.5*math.sin(t*5+seed),y,z*w if k>4 else z*(.82+.18*w)))
        F=[(j*m+k,j*m+m+k,j*m+m+k+1,j*m+k+1) for j in range(S-1) for k in range(m-1)];add('wave',V,F+[tuple(range(m-1,-1,-1)),tuple((S-1)*m+k for k in range(m))])
        for j in range(S-1):
            a,b=np.array(V[j*m+7]),np.array(V[j*m+m+7])
            for q in(0,.5):
                c=a+(b-a)*q;ball('snowy',c[0]+.2,c[1],c[2]+.1,1.15,.95,.62,9);foamy and [ball('snowy',c[0]+1.0+1.1*g.random(),c[1]+g.random()-.5,c[2]-.5-1.3*g.random(),.42,.42,.36,7) for _ in range(2)]
        for k in range(26):
            a=2*PI*k/26;u,v=(L*.56)*math.cos(a)+.3,(D*.62)*math.sin(a);box('snowy' if k%3 else 'ice',(u,v,-.3),(1.5+g.random(),1.1+.6*g.random(),.5+.45*g.random()),g.random()*3,.14)
        for k in range(7):t=(k+.5)/7;ribbon('iced',[(x0+L*(.10+.1*t),-D*.5-.02,.3+.32*h*t),(x0+L*.5,-D*.5-.06,h*(.18+.6*t)),(x0+L*.86,-D*.5-.02,h*(.16+.7*t))],.01,0)
        return h
    def prow(x,y,z,s=1,d=1):[horn('trim',x,y,z,d*2.4*s,0,3.4*s,.5*s,.9)]
    def armory():
        with spot(-30.0,-42.0):
            h=redwater.wave(27,13,3.8,5.6,2);hall(-2.4,1.0,11.0,6.4,h-.3,h+5.0,4.6,nwin=5,ww=.7,wh=2.0);stepgable(-2.4,1.0,11.2,6.4,h+5.0,4.6,0,5);[window(u,-6.1,.3,2.5,3.2,-PI/2,'black') for u in(-6.4,-2.4,1.6)]
            for u in(-6.4,-2.4,1.6):box('stone',(u,-6.0,-.1),(3.6,2.0,4.6),0,.12);forge(u,-6.96,.1,2.4,3.5)
            lamp((-2.4,-9.4,2.6),330);chimney(-6.0,3.2,2.0,h,h+12.4);chimney(.8,3.2,1.8,h,h+10.8);anvil(-4.6,-9.2,.2,1.6);anvil(1.4,-9.4,-.3,1.6);rack(5.4,-8.6,-.4,4,2.4,'sword');barrel(-8.8,-8.6,1.2);ingots(4.0,-10.0,.2,1.2,3)
    def barracks():
        with spot(4.0,-52.0):
            h=redwater.wave(29,13,4.4,6.2,5);hall(-3.0,1.2,13.4,6.0,h-.3,h+5.0,4.6,nwin=6,ww=.7,wh=2.2)
            for k,q in enumerate((-1,1)):stepgable(-3.0+q*3.4,-.4,5.4,4.4,h+5.6,4.4,PI/2,5)
            [(box('stone',(-3.0+q*3.4,-.4,h-.3),(4.4,5.2,6.0)),window(-3.0+q*3.4,-3.02,h+1.4,1.6,3.4,-PI/2,'glow'),shield(-3.0+q*3.4,-3.2,h+6.6,1.1,'cloth')) for q in(-1,1)];rtower(-10.0,1.6,1.9,h-1.2,h+9.6,roof='cone',rh=5.0);flag(-10.0,1.6,h+14.4)
            [box('trim',(-3.0,-4.4-1.0*k,h-.2-.62*(k+1)),(3.6,1.2,.62)) for k in range(7)];[shield(-9.2+1.9*k,-6.75,3.0,.8,'cloth' if k%2 else 'ice') for k in range(3)];[shield(1.8+1.9*k,-6.75,3.0,.8,'cloth' if k%2 else 'ice') for k in range(3)]
            [dummy(u,v,.1*u,1.35) for u,v in((-8.6,-9.4),(1.6,-10.2),(5.2,-9.0))];rack(-11.6,-8.0,.3,5,2.4);rack(8.4,-8.4,-.3,5,2.4,'sword')
    def stables():
        with spot(37.0,-36.0):
            h=redwater.wave(27,12,5.6,4.6,8)
            for k in range(4):u=-7.8+3.7*k;box('stone',(u,-5.6,-.1),(3.3,1.8,5.3),0,.06);window(u,-6.56,.1,2.2,4.0,-PI/2,'black')
            stepgable(-3.0,1.0,13.0,5.4,h+2.6,3.2,0,4);box('stone',(-3.0,1.0,h-.3),(13.0,5.4,3.0));gable(-3.0,1.0,13.0,5.4,h+2.6,3.2,0,.1);[window(-8.0+2.5*k,-1.74,h+.5,.8,1.5,-PI/2,'glow') for k in range(5)]
            [horse(-7.8+3.7*k,-7.6,a,1.4,c,cl,mane='snowy' if c=='white' else 'mane') for k,a,c,cl in((0,-1.5,'white',1),(1,-1.7,'cream',0),(2,-1.4,'white',1),(3,-1.6,'roan',0))];horse(-3.0,-10.6,.2,1.4,'white',0);horse(5.4,-10.2,PI-.3,1.4,'cream',1);fence((-11.6,-12.4),(8.6,-12.4),1.3,'timber');hay(8.0,-8.4,.2,1.2);hay(-11.4,-8.6,.1,1.1)
    def magetower():
        # out in the sea, on the highest wave of all
        with spot(57.0,12.0):
            foam(0,-.6,10.6,7.4,2,34);h=redwater.wave(19,11,5.2,9.4,11);lathe('stone',-2.0,.6,[(3.5,h-1.2),(3.0,h+1.4),(2.4,h+4),(2.2,h+12),(3.1,h+13.2),(3.1,h+14.0)],26);crenels(-2.0,.6,3.1,h+14.0,12,.46,.3);z=h+14.1
            [window(-2.0+r*math.cos(a),.6+r*math.sin(a),q,.8,2.2,a,'crystal') for q,r in((h+2.6,2.72),(h+7.6,2.34)) for a in(-2.3,-1.5,-.7)];gem(-2.0,.6,z,2.1);lamp((-2.0,-2.8,z+2.4),440,(.25,.6,1));lamp((1.4,0,z+1),120,(.25,.6,1))
            # the crest closes over it like a hand
            tube('wave',spl([(4.6,1.6,h-1.0),(6.3,1.5,h+7.0),(5.8,1.4,h+13.0),(4.2,1.2,h+17.6),(.8,1.0,h+21.0),(-2.8,.8,h+21.2)],7),[max(.35,2.5-.062*k) for k in range(37)],11);[ball('snowy',*p,1.1,1.0,.7,8) for p in((5.2,1.2,h+15.6),(3.4,1.1,h+19.0),(1.0,1.0,h+21.6),(-1.0,.9,h+21.9))];Z2.stormhaven.icicles((-2.6,.8,h+20.9),(3.4,1.0,h+17.6),7,1.5,5);window(-2.0,-5.4,.6,1.7,2.9,-PI/2,'black');window(-2.0,-5.5,.6,1.2,2.3,-PI/2,'crystal',False);lamp((-2,-7.4,2),50,(.25,.6,1))
    def market():
        for k,(x,y,a) in enumerate(((-32.0,-64.0,0),(-25.2,-67.6,-.1),(-31.4,-72.6,.08))[:LV]):breakwater.boat(x,y,T+a,k)
    def road_armory():breakwater.lead(to('redwater','armory',[(-2,-3),(-7,-11),(-12,-18),(-16,-25),(-19.6,-33)]),2)
    def road_barracks():breakwater.lead(to('redwater','barracks',[(0,-3),(.4,-13),(1,-23),(1.4,-32),(1.8,-38)]),3)
class gloamwatch:
    # Gloamwatch, House Ashborne: there is nothing to see here but doors. The halls are under the grass, and one tall chimney tells you that they are there.
    def look():style((.54,.52,.54),(.42,.40,.42),(.46,.43,.42))
    def mound(a,b,h,seed=1,x=0,y=0,front=-99):
        # a low hill with grass on it
        g=np.random.default_rng(seed);n,m=36,7;V=[]
        for j in range(m+1):
            t=j/m
            for i in range(n):q=2*PI*i/n;w=1+.05*math.sin(3*q+seed)+.03*math.sin(7*q);r=math.cos(t*PI/2)**.72;yy=y+b*w*r*math.sin(q);V.append((x+a*w*r*math.cos(q),yy if yy>front else front+.12*(yy-front),-.1+h*math.sin(t*PI/2)**1.15))
        add('turf',V,[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(m) for i in range(n)]);[ball('leaf' if k%3 else 'stem',x+a*r*math.cos(q)*.96,y+b*r*math.sin(q)*.96,h*math.sqrt(max(0,1-r*r))*.98,.4+.2*g.random(),.4,.28,6) for k in range(16) for q,r in((PI*g.random(),.3+.6*g.random()),)]
    def portal(x,y,w,h,deep=3.0,mat='black',inner='glow',cap=1):
        # walls that cut into the hill, and the door at the end of them
        [box('stone',(x+q*(w/2+.55),y-deep/2+.6,-.1),(1.1,deep+1.2,h+1.0),0,.0) for q in(-1,1)];cap and box('stone',(x,y+.8,-.1),(w+3.6,1.6,h+2.6));cap and (box('trim',(x,y-.1,h+2.2),(w+4.2,2.2,.55)),spike(x-w/2-1.5,y-.2,h+2.7,2.2,.42,'trim',4),spike(x+w/2+1.5,y-.2,h+2.7,2.2,.42,'trim',4));arch(x,y-.15,0,w,h*.72,.7,w+1.2,h+1.0,ring='trim',glow=False);window(x,y-.56,.1,w*.94,h,-PI/2,mat);inner and window(x,y-.64,.1,w*.62,h*.74,-PI/2,inner,False)
    def light(x,y,h=2.6,c='hearth'):lathe('iron',x,y,[(.42,0),(.16,.4),(.13,h)],7);ball(c,x,y,h+.4,.40,.40,.5,8);lathe('iron',x,y,[(.5,h+.8),(.08,h+1.2)],6);lamp((x,y-.7,h+.5),42,(1,.62,.28) if c=='hearth' else (.25,.6,1))
    def armory():
        with spot(-15.0,-30.0):
            gloamwatch.mound(12.6,8.6,6.4,3,0,2.0,-2.4);yard(poly(22,9.6,4.6,0,-5.6),.07,'coal')
            for u,w in((-5.0,3.0),(0,3.6),(5.0,3.0)):gloamwatch.portal(u,-3.2,w,4.0,2.2,'black',None,0);forge(u,-3.78,.1,w*.86,3.9)
            lamp((0,-7.2,2.8),420);box('stone',(0,-2.5,0),(16.6,1.7,6.2));box('trim',(0,-3.0,6.0),(17.4,2.4,.55));[spike(u,-3.2,6.5,2.2,.42,'trim',4) for u in(-7.8,-2.6,2.6,7.8)]
            # the chimney, the one thing that stands up
            lathe('stone',-6.6,4.6,[(3.0,2.6),(2.4,6.0),(1.9,14),(1.6,25.0),(2.2,26.0),(2.2,27.0)],10);[lathe('trim',-6.6,4.6,[(r,z),(r,z+.5)],10,False) for r,z in((2.2,9.4),(1.85,17.4))];[spike(-6.6+2.0*math.cos(a),4.6+2.0*math.sin(a),26.8,2.6,.36,'trim',4) for a in np.linspace(0,2*PI,7)[:-1]];lathe('coal',-6.6,4.6,[(1.5,26.9),(.1,26.95)],10);flames(-6.6,4.6,26.6,1.3);lamp((-6.6,1.6,28.4),220);[window(-6.6+r*math.cos(a),4.6+r*math.sin(a),z,.5,2.2,a,'hearth') for z,r,a in((11.0,2.02,-1.5),(19.0,1.76,-1.5),(15.0,1.86,-.6))]
            anvil(-2.6,-7.2,.2,1.6);anvil(2.6,-7.6,-.3,1.6);rack(8.2,-5.6,-.4,4,2.4,'sword');barrel(-8.0,-6.0,1.2);ingots(5.8,-8.0,.3,1.3,3);[gloamwatch.light(x,y) for x,y in((-9.8,-3.0),(9.8,-2.4),(6.0,6.0))]
    def sword(x,y,z,h,a=0,tilt=0):
        # a sword for a giant, driven point down into the hill: only level 6 has them
        with at(x,y,a,1,z):
            t=lambda q:tilt*q
            for q,w in((-1,1),(1,1)):add('hammer',[(t(0)-.95,0,0),(t(0),-.42*w*q*-1,0),(t(0)+.95,0,0),(t(h)+1.15,0,h),(t(h),-.42*w*q*-1,h),(t(h)-1.15,0,h)],[(0,1,4,5),(1,2,3,4)] if q<0 else [(1,0,5,4),(2,1,4,3)])
            box('bell',(t(h),0,h),(5.2,1.1,.8),0,.12);[ball('bell',t(h)+q*2.6,0,h+.4,.62,.62,.62,10) for q in(-1,1)];rod('char',(t(h),0,h+.6),(t(h+3.4),0,h+3.4),.46,9);ball('bell',t(h+3.9),0,h+3.9,.85,.7,.85,12)
    def barracks():
        with spot(19.0,-31.0):
            gloamwatch.sword(0,4.4,5.6,9.6);gloamwatch.sword(-6.0,3.4,3.9,7.6,.12,-.16);gloamwatch.sword(6.0,3.4,3.9,7.6,-.12,.16)
            gloamwatch.mound(13.4,8.0,6.0,7,0,2.6,-2.2);yard(poly(24,10.8,5.2,0,-5.4),.07,'coal');gloamwatch.portal(0,-2.8,4.6,5.2,3.2);lamp((0,-6.0,3),80)
            # slits of light in the slope, and a walk along the top
            [(box('stone',(u,v,z-.6),(2.2,1.6,2.2),0,.1),window(u,v-.82,z-.1,1.2,1.1,-PI/2,'hearth',False)) for u,v,z in((-7.2,-1.6,2.4),(7.2,-1.6,2.4),(-4.6,1.0,4.6),(4.6,1.0,4.6))];[banner(q*3.9,-3.0,7.4,.9) if 0 else None for q in(-1,1)]
            [dummy(u,v,.1*u,1.35) for u,v in((-7.0,-5.4),(-3.6,-7.4),(3.6,-7.4),(7.0,-5.4))];rack(-9.6,-4.6,.5,5,2.4);rack(9.6,-4.6,-.5,5,2.4,'sword');[gloamwatch.light(x,y) for x,y in((-2.9,-9.0),(2.9,-9.0),(-11.2,1.0),(11.2,1.0),(0,8.4))]
    def stables():
        with spot(9.0,-56.0):
            gloamwatch.mound(12.0,6.6,5.6,5,0,2.6,-.4);yard(poly(24,10.8,4.8,0,-4.0),.07,'straw')
            for u in(-7.2,-2.4,2.4,7.2):gloamwatch.portal(u,-1.0,2.6,3.7,1.4,'black',None,0)
            box('stone',(0,-.3,0),(19.6,1.6,5.6));box('trim',(0,-.8,5.4),(20.4,2.3,.55));[spike(u,-1.0,5.9,2.0,.40,'trim',4) for u in(-9.6,-4.8,0,4.8,9.6)]
            [horse(u,-3.0,a,1.38,c,cl) for u,a,c,cl in((-7.2,-1.5,'mane',1),(-2.4,-1.7,'bay',0),(2.4,-1.4,'mane',1),(7.2,-1.6,'mane',0))];horse(-4.4,-6.0,.2,1.4,'mane',1);horse(4.6,-6.4,PI-.2,1.4,'bay',0);P=[(10.8*math.cos(t),-4.2+5.0*math.sin(t)) for t in np.linspace(-PI+.1,-.1,10)];[fence(p,q,1.3,'iron') for p,q in zip(P,P[1:])];hay(9.0,-4.6,.3,1.1);[gloamwatch.light(x,y) for x,y in((-10.6,2.0),(10.6,2.0),(0,7.4))]
    def magetower():
        # the mage's well: steps go down round it, and blue light comes up
        with spot(28.0,8.0):
            gloamwatch.mound(9.4,7.2,3.1,9,0,.8,-4.2);lathe('stone',0,0,[(5.0,1.2),(4.8,3.8),(5.3,4.2),(5.3,4.9),(3.9,4.9),(3.9,3.0)],20,False);lathe('crystal',0,0,[(3.9,3.7),(.1,3.75)],20);crenels(0,0,5.1,4.9,16,.5,.3)
            [tube('trim',spl([(5.0*math.cos(a),4.6*math.sin(a),4.4),(5.9*math.cos(a),5.4*math.sin(a),8.0),(4.6*math.cos(a),4.2*math.sin(a),11.6),(1.3*math.cos(a),1.2*math.sin(a),14.4)],6),[.85-.038*k for k in range(19)],7) for a in(PI*.25,PI*.75,PI*1.25,PI*1.75)];lathe('trim',0,0,[(1.5,14.0),(1.3,14.8),(.1,15.2)],8);spike(0,0,15.0,2.8,.5,'trim',4);gem(0,0,8.2,2.2);lamp((0,-3.0,8.6),460,(.25,.6,1));lamp((0,0,5.4),420,(.25,.6,1));gloamwatch.portal(0,-4.6,2.2,2.9,1.8,'black','crystal');lamp((0,-7.4,2),60,(.25,.6,1));[gloamwatch.light(x,y,2.6,'crystal') for x,y in((-5.4,-6.0),(5.4,-6.0),(-9.0,1.0),(9.0,1.0))]
    def market():
        for x,y,a in((-21.0,-50.0,0),(-14.2,-53.0,-.06),(-20.4,-59.0,.05))[:LV]:stall(x,y,T+a,1.0,'dark','coal','stone',goods=('orange','loaf','red'))
    def path(P,n):street(P,3.8,('coal','cobble','floor'),curb=None if 0 else 'trim',lamp_=lambda x,y,a:gloamwatch.light(x,y,2.2),every=6.4,seed=n)
    def road_armory():gloamwatch.path(to('gloamwatch','armory',[(-2,-3),(-4.4,-9),(-7.4,-15),(-10,-21),(-11,-25)]),2)
    def road_barracks():gloamwatch.path(to('gloamwatch','barracks',[(1,-3),(3,-9),(7.4,-14.6),(12,-19),(14.6,-23)]),3)
class vesperhold:
    # Vesperhold, House Shade: a ring of sand with no walls, and four buildings that face each other across it like four fighters, fists up.
    C=(16.0,-58.0)
    def look():style((.94,.95,.64),(.72,.70,.44),(.82,.80,.56))
    def fist(x,y,z,s=1,d=1):
        # a bronze gauntlet, closed, on top of a tower
        with at(x,y,0,s,z):
            lathe('bronze',0,0,[(1.75,0),(1.5,.5),(1.25,1.6),(1.7,2.1),(1.5,2.3)],14);lathe('gild',0,0,[(1.45,1.2),(1.5,1.6)],14,False);ball('bronze',0,.15,3.7,1.95,1.55,1.75,16)
            for k in range(4):u=-1.38+.92*k;ball('bronze',u,-1.25,3.35,.50,.75,1.0,12);ball('bronze',u,-.75,4.75,.50,1.05,.62,12);ball('gild',u,-1.55,4.55,.30,.28,.30,8)
            tube('bronze',spl([(d*1.9,-.4,2.5),(d*1.7,-1.7,2.6),(d*.3,-2.15,2.9)],5),[.58,.58,.57,.56,.55,.54,.52,.5,.47,.43,.35],10)
    def guard(x,y,a,h,s=1,d=1,k=1):
        # one arm of a fighter: a square tower bound in bronze and its fist
        sqtower(x,y,a,0,h,roof=0,band='bronze',win=False);k and vesperhold.fist(x,y,h+.2,s,d)
    def ring(rows=3,quad=(0,1,2,3),fires=1,men=4,rings=1):
        x,y=vesperhold.C
        with at(x,y,0,.84):
            yard(poly(44,13.0,13.0),.10,'sand');n=44
            for k in range(n):a=2*PI*k/n;gap=min(abs((a-g+PI)%(2*PI)-PI) for g in(0,PI/2,PI,1.5*PI));gap>.16 and [0 for _ in(0,)] and [box('stone' if j else 'trim',((13.6+1.5*j)*math.cos(a),(13.6+1.5*j)*math.sin(a),-.1),(1.5,2.0+.22*j,.9+.9*j),a) for j in range(rows if int(a//(PI/2)) in quad else min(rows,1))]
            if rings:hoop(0,0,.16,9.4,0,0,'bronze',.22,48);hoop(0,0,.16,3.2,0,0,'bronze',.18,30);[dummy(u,v,w,1.5) for u,v,w in((-2.0,.6,0),(2.0,-.4,PI),(-6.4,5.0,-.6),(6.2,-5.6,2.4))[:men]]
            for k in range(8 if fires else 0):
                a=PI/8+k*PI/4;u,v=17.8*math.cos(a),17.8*math.sin(a);lathe('stone',u,v,[(1.1,-.1),(.9,.6),(.7,4.6)],10);lathe('bronze',u,v,[(.5,4.5),(1.35,5.6),(1.2,5.8)],14);flames(u,v,5.6,.85);lamp((u,v-1.2,6.8),90)
    def armory():
        with spot(-10.0,-58.0):
            ground(9.6,7.6,'cobble');barleydale.block(0,2.6,11.0,7.6,7.6,band=(.88,));gable(0,2.6,8.6,5.4,8.0,4.0,0,.1);[forge(u,-1.25,.1,2.6,4.0) for u in(-3.0,3.0)];lamp((0,-4.0,2.8),320);chimney(-3.4,5.4,2.0,6,16.0,'bronze');chimney(3.4,5.4,2.0,6,16.0,'bronze')
            [vesperhold.guard(q*7.4,-1.4,3.4,8.6 if q<0 else 10.4,.95,-q) for q in(-1,1)];anvil(-1.6,-5.0,.2,1.6);anvil(2.4,-5.2,-.3,1.6);barrel(-4.6,-5.0,1.2);ingots(5.0,-5.8,.3,1.3,3,'bronze')
    def barracks():
        with spot(41.5,-58.0):
            ground(10.0,7.8,'sand');barleydale.block(0,3.0,13.0,7.0,9.0);box('stone',(0,3.0,9.8),(7.6,5.0,4.4));pyramid(0,3.0,8.4,5.8,14.2,4.2,.4);[window(u,-.56,4.2,.8,2.4,-PI/2,'glow') for u in(-4.6,-2.8,2.8,4.6)];[window(u,.46,11.0,.7,2.0,-PI/2,'glow') for u in(-2.2,0,2.2)];arch(0,-.6,0,2.8,4.4,1.0,4.6,6.2,ring='bronze',glow=False);window(0,-1.16,.1,2.3,4.0,-PI/2,'black');lamp((0,-3.4,3),70)
            [vesperhold.guard(q*8.0,-1.8,3.6,10.6 if q<0 else 8.4,1.0,-q) for q in(-1,1)];[dummy(u,v,.1*u,1.35) for u,v in((-3.4,-4.6),(0,-5.8),(3.4,-4.6))];rack(-5.8,-5.6,.3,4,2.4);rack(5.8,-5.6,-.3,4,2.4,'sword')
    def stables():
        with spot(16.0,-86.0):
            ground(11.6,7.0,'straw');barleydale.block(0,3.6,17.0,5.6,6.2,top=0,band=(.9,));gable(0,3.6,17.4,6.2,6.2,3.4,0,.4);[window(u,.74,.1,2.3,3.9,-PI/2,'black') for u in(-6.0,-2.0,2.0,6.0)];[box('bronze',(u,.5,0),(.5,.6,5.4)) for u in(-8.0,-4.0,0,4.0,8.0)]
            [vesperhold.guard(q*9.8,-1.0,3.2,6.6 if q<0 else 8.2,.92,-q) for q in(-1,1)];[horse(u,-.9,a,1.38,c,cl) for u,a,c,cl in((-6.0,-1.5,'bay',1),(-2.0,-1.7,'cream',0),(2.0,-1.4,'mane',1),(6.0,-1.6,'bay',0))];horse(-3.6,-4.8,.2,1.4,'cream',1);horse(4.0,-5.0,PI-.2,1.4,'bay',0);fence((-7.8,-6.7),(7.8,-6.7),1.4);hay(7.4,-3.8,.3,1.2)
    def magetower():
        # the tallest of the four, and the crystal is in its raised hand
        with spot(29.5,-28.0):
            barleydale.block(0,0,6.2,5.6,14.6,band=(.25,.58,.92));[window(u,-2.84,z,.9,2.4,-PI/2,'crystal') for z in(4.9,9.9) for u in(-1.4,1.4)];window(0,-2.86,.1,1.9,3.3,-PI/2,'black');window(0,-2.96,.1,1.3,2.6,-PI/2,'crystal',False);lamp((0,-4.8,2),60,(.25,.6,1))
            lathe('bronze',0,0,[(2.4,15.4),(2.1,16.2),(1.7,18.2),(2.3,19.0)],14);box('bronze',(0,.2,18.8),(4.2,3.0,2.2),0,.06);[tube('bronze',spl([(-1.7+1.13*k,-.2+.9*(k in(1,2)),20.6),(-2.1+1.4*k,.7,22.8),(-1.5+1.0*k,.1,25.0)],5),[.62-.03*j for j in range(12)],8) for k in range(4)];tube('bronze',spl([(2.2,-.8,19.8),(3.5,-1.1,21.4),(2.4,-1.2,23.6)],5),[.62-.03*j for j in range(12)],8);gem(0,-.7,20.6,1.9);lamp((0,-4.0,22.6),440,(.25,.6,1));[ball('gild',-1.7+1.13*k,-1.3,20.5,.5,.4,.5,8) for k in range(4)]
    def market():
        for x,y,a in((42.0,-95.0,0),(49.0,-98.6,-.05),(42.0,-104.0,.04))[:LV]:stall(x,y,T+a,1.05,'timber','cobble','stone',goods=('orange','loaf','red'))
    def road_ring():barleydale.way([(1,-3),(2.6,-12),(6,-22),(10.4,-32),(14,-45)],3)
    def road_armory():vesperhold.road_ring()
class marshgate:
    # Marshgate, House Moon: a pool in the marsh, and the moon that was fished out of it stands over the water. Each of the other buildings wears a piece of the night.
    def look():style((1.40,1.48,1.78),(1.25,1.36,1.70),(1.1,1.18,1.42))
    def moon(x,y,z,R,w,mat='silver',a0=205,a1=335,n=40,back=0):
        # a crescent with its horns up: thick in the middle, a point at each end
        P=[(x+R*math.cos(a),y+back*math.sin(a),z+R*math.sin(a)) for a in np.radians(np.linspace(a0,a1,n))];tube(mat,P,[max(.05,w*math.sin(PI*k/(n-1))**.75) for k in range(n)],14)
    def lampion(x,y,h=2.8):lathe('silver',x,y,[(.55,0),(.24,.5),(.2,h),(.5,h+.4)],12);ball('pearl',x,y,h+1.0,.62,.62,.62,12);lamp((x,y-.9,h+1.0),45,(.75,.85,1))
    def armory():
        # an observatory with a fire in it: the great spyglass is its chimney
        with spot(-39.0,-5.5):
            yard(poly(30,9.8,7.6,0,-1.0),.10,'floor');lathe('stone',0,2.4,[(7.0,-.1),(6.7,.8),(6.4,1.0),(6.4,7.2),(6.9,7.7),(6.9,8.3)],40);dome(0,2.4,6.6,8.3,5.8,16,'roof',fin='silver')
            for a in(-PI/2-.72,-PI/2,-PI/2+.72):
                with at(6.36*math.cos(a),2.4+6.36*math.sin(a),a+PI/2):forge(0,-.1,.1,2.5,3.7)
            lamp((0,-7.4,2.8),330);[window(6.44*math.cos(a),2.4+6.44*math.sin(a),4.9,.7,1.7,a,'hearth') for a in(-2.66,-1.93,-1.21,-.48,.1,3.05)]
            # the slit in the dome, and the glass
            with pose((.6,2.6,10.6),0,50,26):
                lathe('silver',0,0,[(1.5,-2.0),(1.7,0),(1.7,5.0)],20);[lathe('gold',0,0,[(r,z),(r,z+.5)],20,False) for r,z in((1.86,.6),(1.86,4.6),(2.2,8.8),(2.75,13.0))];lathe('silver',0,0,[(2.05,5.0),(2.05,9.2)],20);lathe('silver',0,0,[(2.4,9.2),(2.5,13.4)],20,False);lathe('fire',0,0,[(2.3,13.0),(.1,13.05)],20)
            lamp((10.5,3.0,21.6),170);[ball('steam',10.4+.9*k,7.0+.3*k,20.4+1.7*k,1.0+.3*k,1.0+.3*k,.8+.22*k,10) for k in range(4)]
            anvil(-3.0,-6.6,.2,1.6);anvil(2.6,-7.0,-.3,1.6);rack(-7.4,-4.6,.5,4,2.4,'sword');barrel(7.0,-4.4,1.2);ingots(5.0,-6.4,.3,1.2,3);[marshgate.lampion(x,y) for x,y in((-9.0,-2.0),(9.0,-2.0))]
    def barracks():
        # a long hall with the new moon lying on its roof
        with spot(20.0,-58.0):
            ground(11.6,7.8,'sand','trim');hall(0,3.0,17.0,6.4,0,7.6,4.6,nwin=7,ww=.8,wh=2.8);[rtower(q*8.6,3.0,1.8,0,10.0,roof=None) for q in(-1,1)];[(dome(q*8.6,3.0,1.95,10.2,2.2,10,'roof',fin='silver')) for q in(-1,1)]
            box('stone',(0,-.6,0),(5.0,1.8,7.4));gable(0,-.6,1.9,5.0,7.4,2.6,PI/2,.3);window(0,-1.54,.1,2.8,4.6,-PI/2,'black');window(0,-1.62,.1,2.1,3.8,-PI/2,'glow',False);lamp((0,-4,3),70)
            # the moon and the men who keep watch in it
            marshgate.moon(0,3.0,18.6,8.6,1.9,a0=190,a1=350);box('stone',(0,3.0,8.0),(4.2,3.6,3.6),0,.2);lathe('stone',0,3.0,[(1.3,11.6),(1.2,15.2),(1.7,15.8),(1.7,16.5)],18);crenels(0,3.0,1.7,16.5,7,.5,.3);ball('pearl',0,3.0,18.6,1.5,1.5,1.5,18);lamp((0,-.6,19),260,(.75,.85,1))
            [dummy(u,v,.1*u,1.35) for u,v in((-7.6,-3.4),(-3.6,-5.2),(3.6,-4.4),(7.6,-3.2))];rack(-9.8,-4.6,.3,5,2.4);rack(9.8,-4.8,-.3,5,2.4,'sword');[marshgate.lampion(x,y) for x,y in((-3.0,-7.0),(3.0,-7.0))]
    def phase(x,y,z,r,f):
        # a round of night with the moon in it: f 0 is new, 1 is full
        hoop(x,y-.1,z,r,PI/2,0,'silver',.24,26);add('night',[(x+r*math.cos(t),y-.14,z+r*math.sin(t)) for t in np.linspace(0,2*PI,25)[:-1]],[tuple(range(24))]);n=18;q=1-2*f;V=[(x+r*.84*math.sin(t),y-.24,z+r*.84*math.cos(t)) for t in np.linspace(0,PI,n)]+[(x+q*r*.84*math.sin(t),y-.24,z+r*.84*math.cos(t)) for t in np.linspace(PI,0,n)]
        f and add('pearl',V,[(k,k+1,2*n-2-k,2*n-1-k)[::-1] for k in range(n-1)])
    def stables():
        # four round stalls, and over their doors the moon grows from new to full
        with spot(-27.0,-35.0):
            ground(11.4,6.8,'straw','trim')
            for k in range(4):
                u=-7.8+5.2*k;h=5.6+.9*k;lathe('stone',u,2.6,[(2.9,-.1),(2.75,.8),(2.6,1.0),(2.6,h+2.2),(2.95,h+2.6),(2.95,h+3.1)],24);dome(u,2.6,2.8,h+3.1,1.3+.75*k,10,'roof',fin='silver');window(u,-.02,.1,2.3,3.9,-PI/2,'black');marshgate.phase(u,-.1,h+.5,1.35,(.10,.34,.60,1)[k])
            lamp((0,-3.5,5),60,(.75,.85,1));[horse(-7.8+5.2*k,-1.5,a,1.4,c,cl,mane='snowy' if c=='white' else 'mane') for k,a,c,cl in((0,-1.5,'white',1),(1,-1.7,'cream',0),(2,-1.4,'white',1),(3,-1.6,'bay',0))];horse(-4.6,-4.6,.2,1.4,'white',1);horse(4.8,-4.8,PI-.2,1.4,'cream',0);fence((-10.8,-6.5),(10.8,-6.5),1.4,'trim');hay(9.4,-3.4,.3,1.2)
    def magetower():
        # two slim towers hold the full moon over the pool, and the crystal hangs in the middle of it
        with spot(-4.0,-35.0):
            lathe('trim',0,0,[(9.0,-.1),(9.0,.5),(8.1,.5),(8.1,1.0),(7.2,1.0),(7.2,1.5),(6.3,1.5),(6.3,.9)],48,False);lathe('crystal',0,0,[(6.3,1.05),(.1,1.06)],40);lamp((0,0,3.4),260,(.3,.62,1))
            for q in(-1,1):
                x=q*8.2;lathe('stone',x,1.6,[(2.3,-.1),(2.1,.9),(1.75,1.2),(1.65,11.4),(2.15,12.1),(2.15,12.9)],22);dome(x,1.6,2.1,12.9,2.5,10,'roof',fin='silver');[window(x+1.74*math.cos(a),1.6+1.74*math.sin(a),z,.7,1.9,a,'crystal') for z in(4.6,8.4) for a in(-2.1,-1.1)];window(x,-.12,.1,1.3,2.5,-PI/2,'black')
            tube('silver',[(8.0*math.cos(t),1.6,15.0+8.0*math.sin(t)) for t in np.linspace(0,2*PI,61)],.72,12);tube('pearl',[(7.1*math.cos(t),1.5,15.0+7.1*math.sin(t)) for t in np.linspace(0,2*PI,61)],.26,8)
            [rod('silver',(0,1.6,15.0+q*3.0),(0,1.6,15.0+q*7.4),.13,6) for q in(-1,1)];gem(0,1.6,12.6,2.6);lamp((0,-2.6,15.4),560,(.3,.62,1));[ball('silver',8.0*math.cos(t),1.6,15.0+8.0*math.sin(t),1.05,1.0,1.05,12) for t in(PI/2,PI/4,3*PI/4,-PI/2)];[marshgate.lampion(x,y) for x,y in((-5.6,-8.0),(5.6,-8.0))]
    def market():
        for x,y,a in((2.0,-62.0,0),(-5.4,-59.0,.05),(1.4,-70.0,-.04))[:LV]:stall(x,y,T+a,1.05,'trim','floor','trim',alt='roof' if 0 else 'canvas',goods=('red','ice','loaf'))
    def road_magetower():elderwood_way([(0,2.2),(-.4,-7),(-2.0,-16),(-3.4,-25)],2)
    def road_armory():elderwood_way([(0,2.2),(-4.4,-4.6),(-12,-7.4),(-20,-8.2),(-28.4,-7.4)],3)
def elderwood_way(P,n):street(P,4.2,('stone','floor','trim'),curb='trim',lamp_=lambda x,y,a:marshgate.lampion(x,y,2.2),every=7.6,seed=n)
class pearlstrand:
    # Pearlstrand, its own lord's: everything here came out of the sea. The crystal is the pearl.
    def look():style((1.16,1.20,1.34),(.98,1.06,1.26),(1.06,1.10,1.22))
    def scallop(x,y,z,R,H,roll=0,rot=0,n=9,lip=.80,A=1.22,bands=4,inner=1,deep=.06,m=14):
        # one half of a shell: its hinge at the back, its ribs run from there to the scalloped lip. H up is a roof, H down a bowl; roll opens it about the hinge
        w=8*n;yh=R*.95
        def S(d,mats):
            V=[]
            for j in range(m+1):
                u=j/m
                for i in range(w+1):
                    a=-A+2*A*i/w;rb=abs(math.cos(n*PI*(i/w)))**.7;r=(R*1.92*math.cos(a*.74)**.55)*(1+.055*(1-rb)*u)*u;h=(H*math.sin(PI*(deep+lip*u))*(1-.62*abs(a/A)**3.2))+(1-rb)*.034*R*u*(1 if H>0 else -1);V.append((r*math.sin(a),-r*math.cos(a),h-d))
            for q,mt in mats:add(mt,V,[((j*(w+1)+i,j*(w+1)+i+1,(j+1)*(w+1)+i+1,(j+1)*(w+1)+i) if H<0 else ((j+1)*(w+1)+i,(j+1)*(w+1)+i+1,j*(w+1)+i+1,j*(w+1)+i)) for j in range(m) for i in range(w) if q(j)])
        with at(x,y,rot):
            with pose((0,yh,z),roll,0,0):
                S(0,((lambda j:j%bands==bands-1,'tide'),(lambda j:j%bands!=bands-1,'shell')));inner and S(.16 if H>0 else -.16,((lambda j:1,'lips'),));[ball('shell',q*R*.24,.1,H*.1,R*.24,R*.11,R*.10,10) for q in(-1,1)]
    def snail(x,y,a=5.3,rot=0,stripes=1):
        # a coiled shell standing on its edge: its mouth is a gate at the ground, and the coil rises behind
        with at(x,y,rot):
            k=.150;zc=a*1.46;f=lambda t:a*math.exp(-k*t);P=[(f(t)*math.sin(t),0,zc-f(t)*math.cos(t)) for t in np.linspace(0,5.2*PI,110)];Q=[.475*f(t) for t in np.linspace(0,5.2*PI,110)]
            P=[(-a*1.10,0,a*.80),(-a*1.0,0,a*.80),(-a*.78,0,a*.74),(-a*.40,0,a*.58)]+P;Q=[a*.80,a*.77,a*.70,a*.56]+Q;n=5;c=0
            for b in range(0,len(P)-1,n):e=min(len(P)-1,b+n);tube('tide' if stripes and (b//n)%3==2 and b<80 else 'shell',P[b:e+1],Q[b:e+1],24)
            x0=-a*1.10;r=a*.80;tube('lips',[(x0,r*math.cos(t),a*.80+r*math.sin(t)) for t in np.linspace(0,2*PI,41)],.5,9);add('black',[(x0-.06,-.96*r*math.cos(t),a*.80+.96*r*math.sin(t)) for t in np.linspace(0,2*PI,41)[:-1]],[tuple(range(40))])
            if stripes:
                for t in np.arange(1.5,4.6,.42):q=f(t)*1.44;e=f(t)*1.44+1.7*f(t)/a;tube('tide',[(q*math.sin(t)*.97,0,zc-q*.97*math.cos(t)),((q+e)/2*math.sin(t),0,zc-(q+e)/2*math.cos(t)),(e*math.sin(t),0,zc-e*math.cos(t))],[.62*f(t)/a,.36*f(t)/a,.04],8)
    def nacre(x,y,h=2.6):lathe('stone',x,y,[(.6,0),(.3,.5),(.24,h),(.6,h+.3)],10);ball('pearl',x,y,h+.85,.6,.6,.6,12);lamp((x,y-.9,h+1),45,(.8,.9,1))
    def armory():
        # the forge hall, and the great shell on its end: the fire is in the shell's mouth, and it breathes out at the top
        with spot(18.0,-34.0):
            ground(13.0,7.6,'cobble');hall(-7.0,3.4,10.0,6.4,0,6.8,4.8,nwin=4,ww=.8,wh=2.2);chimney(-10.4,5.4,1.9,0,14.4);[forge(u,.0,.1,2.3,3.4) for u in(-9.4,-5.6)];lamp((-7.4,-3,2.6),230)
            pearlstrand.snail(5.4,1.6,6.0,PI*.36)
            with at(5.4,1.6,PI*.36-PI/2):forge(0,-6.72,.4,4.6,6.0);lamp((0,-9.4,3.6),300);lamp((0,-6.8,3),60)
            anvil(-3.4,-5.0,.2,1.6);anvil(-7.2,-5.4,-.3,1.6);rack(-11.6,-4.0,.4,4,2.4,'sword');barrel(8.4,-5.4,1.2);barrel(9.6,-5.0,1.1);ingots(-10.0,-6.4,.3,1.2,3);[pearlstrand.nacre(x,y) for x,y in((-12.4,-7.0),(12.4,-7.0))]
    def barracks():
        # one great shell for a roof, held up on columns over the hall
        with spot(-53.0,-30.5):
            yard(poly(34,11.8,9.2,0,-1.0),.10,'sand');P=[(8.0*math.cos(a),2.6+5.4*math.sin(a)) for a in np.linspace(0,2*PI,25)[:-1]];slab(P,-.1,7.2,'stone');slab([(1.04*x,2.6+1.04*(y-2.6)) for x,y in P],6.6,7.3,'trim')
            [window(8.0*math.cos(a)*1.005,2.6+5.4*math.sin(a)*1.01,1.4,1.0,3.6,math.atan2(math.sin(a)/5.4,math.cos(a)/8.0),'glow') for a in(-2.75,-2.4,-2.08,-1.06,-.74,-.39)];window(0,-2.9,.1,2.8,4.6,-PI/2,'black');window(0,-2.98,.1,2.1,3.8,-PI/2,'glow',False);lamp((0,-5.4,3),80)
            pearlstrand.scallop(0,1.0,6.6,10.4,6.2,0,0,11,.74)
            for a in np.linspace(-PI+.34,-.34,8):lathe('trim',9.6*math.cos(a),1.0+7.6*math.sin(a),[(.75,-.1),(.5,.6),(.42,8.0),(.8,8.8)],12)
            [dummy(u,v,.1*u,1.35) for u,v in((-6.6,-8.0),(-2.4,-9.0),(2.4,-9.0),(6.6,-8.0))];rack(-10.4,-5.0,.5,5,2.4);rack(10.4,-5.0,-.5,5,2.4,'sword')
    def stables():
        # a row of cockles, a horse in each
        with spot(50.0,-36.0):
            ground(11.6,6.8,'straw','stone')
            for k in range(4):
                u=-8.1+5.4*k;box('stone',(u,3.0,-.1),(4.7,4.6,4.5),0,.04);window(u,.66,.1,2.5,3.9,-PI/2,'black');pearlstrand.scallop(u,2.4,3.9,3.1,4.6,-8,0,7,.74,bands=3,m=10)
            lamp((0,-3.4,4),60);[horse(-8.1+5.4*k,-1.0,a,1.4,c,cl,mane='snowy' if c=='white' else 'mane') for k,a,c,cl in((0,-1.5,'white',1),(1,-1.7,'bay',0),(2,-1.4,'cream',1),(3,-1.6,'white',0))];horse(-4.6,-4.5,.2,1.4,'white',1);horse(4.8,-4.7,PI-.2,1.4,'bay',0);fence((-11.0,-6.5),(11.0,-6.5),1.4,'timber');hay(9.8,-3.4,.3,1.2)
    def magetower():
        # a round tower with an oyster on it as wide as a hall, and the oyster is open
        with spot(-30.5,-24.0):
            yard(poly(26,7.6,6.0,0,-.8),.10,'floor');lathe('stone',0,0,[(5.0,-.1),(4.7,.9),(4.2,1.2),(3.9,10.4),(4.8,11.8),(4.8,12.5)],32);[window(4.06*math.cos(a),4.06*math.sin(a),z,.9,2.3,a,'crystal') for z in(3.8,7.6) for a in(-2.5,-1.9,-1.24,-.6)];window(0,-4.3,.1,1.9,3.2,-PI/2,'black');window(0,-4.4,.1,1.3,2.5,-PI/2,'crystal',False);lamp((0,-6.4,2),60,(.25,.6,1))
            pearlstrand.scallop(0,0,15.4,6.9,-4.4,0,0,10,.84,deep=0);pearlstrand.scallop(0,0,15.4,6.9,4.0,-98,0,10,.84,deep=0)
            ball('crystal',0,-1.2,15.6,2.7,2.7,2.7,24);lamp((0,-6.6,18.6),520,(.3,.62,1));lamp((0,1.4,19.4),260,(.3,.62,1));[ball('pearl',u,v,13.6,.7,.7,.7,10) for u,v in((-3.4,-3.4),(3.6,-3.0),(-.6,-5.6))]
    def market():
        for x,y,a in((36.0,-58.0,0),(43.4,-61.6,-.05),(36.4,-66.6,.04))[:LV]:stall(x,y,T+a,1.05,'timber','floor','stone',goods=('ice','red','loaf'))
    def strand(P,n):street(P,4.2,('stone','sand','floor'),curb='trim',lamp_=lambda x,y,a:pearlstrand.nacre(x,y,2.0),every=7.4,seed=n)
    def road_magetower():pearlstrand.strand(to('pearlstrand','magetower',[(-1.4,3.4),(-5.4,-4.6),(-12.6,-11.6),(-22.4,-18.6)]),2)
    def road_armory():pearlstrand.strand(to('pearlstrand','armory',[(1.4,3.4),(4.8,-7),(8.8,-16.4),(12.6,-25)]),3)
class glenwatch:
    # Glenwatch, House Sun: the sun's own chariot comes down the hill from the gate, and there are stables in it.
    def look():style((1.24,1.02,.70),(1.10,.80,.44),(1.12,.92,.64))
    def sun(x,y,z,r,R,n=12,t=.5,mat='sunny',face='gild'):
        # a sun's disc with pointed rays, flat to the front
        lathe_y(face,x,y,z,r,t,34);hoop(x,y-t*.4,z,r*.94,PI/2,0,'gold',.20,34)
        for k in range(n):
            a=2*PI*k/n+PI/2;L=R if k%2==0 else r+(R-r)*.6;w=.8*PI/n;c,i=math.cos,math.sin;add(mat,[(x+r*.96*c(a-w),y,z+r*.96*i(a-w)),(x+r*.96*c(a+w),y,z+r*.96*i(a+w)),(x+L*c(a),y,z+L*i(a)),(x+r*1.0*c(a),y-.5,z+r*1.0*i(a))],[(0,3,2),(3,1,2)][::1])
    def rays(x,y,z,r0,r1,n=12,mat='sunny'):
        # pointed rays round a ball, seen from the front and from behind
        for k in range(n):
            a=2*PI*k/n+PI/n;L=r1 if k%2==0 else r0+(r1-r0)*.62;w=.55*PI/n;c,i=math.cos,math.sin;V=[(x+r0*c(a-w),y,z+r0*i(a-w)),(x+r0*c(a+w),y,z+r0*i(a+w)),(x+L*c(a),y,z+L*i(a)),(x+r0*c(a),y-.35,z+r0*i(a))];add(mat,V,[(1,3,0),(3,1,2),(0,3,2)])
    def torchy(x,y,h=3.0):lathe('stone',x,y,[(.6,0),(.34,.5),(.28,h),(.7,h+.5)],10);flames(x,y,h+.3,.5);lamp((x,y-1,h+1.4),50)
    def armory():
        # the sun lights this forge: a burning glass on a tower throws it onto the hearth on the roof
        with spot(-33.0,-20.0):
            ground(11.4,7.2,'cobble');box('stone',(-3.0,2.8,0),(13.0,6.6,6.6));slab(rect(6.9,3.7,-3.0,2.8),6.4,7.1,'trim');[box('stone',(-9.0+1.5*k,-.5,7.1),(.9,.6,.9)) for k in range(9)];[box('stone',(-9.0+1.5*k,6.1,7.1),(.9,.6,.9)) for k in range(9)];[forge(u,-.52,.1,2.5,3.8) for u in(-7.2,-3.6,0)];lamp((-3.6,-4.0,2.8),330)
            sqtower(7.4,2.8,4.2,0,15.0,roof=0,band='gild',win=True);[rod('gold',(-7.4+q*2.0,2.8,15.2),(-6.4+q*4.4,2.8,19.6),.34,8) for q in(-1,1)] if 0 else None
            with pose((7.0,2.4,20.2),30,14,0):
                hoop(0,0,0,4.4,0,0,'gold',.52,40);lathe('ice',0,0,[(4.3,0),(3.0,.34),(.1,.5)],34);hoop(0,0,0,5.1,0,0,'gild',.18,40);[ball('gold',4.9*math.cos(a),4.9*math.sin(a),0,.6,.6,.6,10) for a in np.linspace(0,2*PI,9)[:-1]]
            [rod('gold',(7.4+q*2.0,2.8,15.0),(7.0+q*4.6,2.4,20.2-q*1.2),.40,8) for q in(-1,1)]
            # the light, and where it falls
            a,b=np.array((6.4,2.4,19.8)),np.array((-4.0,2.8,8.6));tube('glow',[tuple(a+(b-a)*t) for t in np.linspace(0,1,9)],[2.0*(1-t)+.22 for t in np.linspace(0,1,9)],14) if 0 else tube('glow',[tuple(a+(b-a)*t) for t in np.linspace(.04,1,9)],[.50*(1-t)+.16 for t in np.linspace(0,1,9)],10)
            lathe('stone',-4.0,2.8,[(2.7,7.0),(2.4,7.6),(2.5,8.8)],20,False);lathe('lava',-4.0,2.8,[(2.3,8.4),(.1,8.45)],20);flames(-4.0,2.8,8.3,1.3);lamp((-4,0,11),330)
            anvil(-5.6,-4.8,.2,1.6);anvil(-1.6,-5.0,-.3,1.6);rack(4.4,-4.4,-.3,4,2.4,'sword');barrel(7.4,-3.6,1.2);ingots(-9.2,-5.2,.3,1.2,3,'gild')
    def barracks():
        # the guard's hall, and the sun comes up over its front with spears for rays
        with spot(26.0,-1.0):
            ground(11.2,7.4,'sand');hall(0,3.2,17.0,6.2,0,6.6,4.0,nwin=7,ww=.9,wh=2.8);box('stone',(0,.2,0),(8.0,1.8,8.6));[box('stone',(-3.4+1.7*k,-.3,8.6),(1.0,.7,.9)) for k in range(0)]
            n=11
            for k in range(n):
                a=PI*(k+.5)/n;L=10.8 if k%2 else 8.8;rod('timber',(3.6*math.cos(a),.0,8.4+3.6*math.sin(a)),(L*math.cos(a),0,8.4+L*math.sin(a)),.22,8);c,i=math.cos(a),math.sin(a);add('sunny',[((L-.3)*c-.62*i,0,8.4+(L-.3)*i+.62*c),((L-.3)*c+.62*i,0,8.4+(L-.3)*i-.62*c),((L+2.8)*c,0,8.4+(L+2.8)*i),((L+.3)*c,-.3,8.4+(L+.3)*i)],[(1,3,0),(3,1,2),(0,3,2)])
            V=[(0,-.9,8.4)]+[(4.6*math.cos(a),-.9,8.4+4.6*math.sin(a)) for a in np.linspace(0,PI,26)];add('sunny',V,[(0,k+1,k+2)[::-1] if 0 else (0,k+2,k+1) for k in range(25)]);slab([(4.6*math.cos(a),0) for a in(0,)]*0 or rect(4.6,.9,0,0),8.2,8.7,'gold');tube('gold',[(4.6*math.cos(a),-.7,8.4+4.6*math.sin(a)) for a in np.linspace(0,PI,26)],.34,8)
            window(0,-.74,.1,2.9,4.8,-PI/2,'black');window(0,-.82,.1,2.2,4.0,-PI/2,'glow',False);lamp((0,-3.6,3),80);lamp((0,-5,12),120);[rtower(q*9.2,2.4,1.5,0,9.0,roof=None) for q in(-1,1)];[ball('sunny',q*9.2,2.4,9.3,1.5,1.5,1.7,16) for q in(-1,1)]
            [dummy(u,v,.1*u,1.35) for u,v in((-6.4,-3.6),(-2.6,-5.2),(2.6,-5.2),(6.4,-3.6))];rack(-9.6,-4.4,.3,5,2.4);rack(9.6,-4.6,-.3,5,2.4,'sword')
    def stables():
        # the chariot: the stalls are in its car, and four golden horses are off down the hill with it
        with spot(24.0,-36.0):
            yard(poly(36,20.6,8.0,1.0,-1.2),.08,'straw' if 0 else 'sand')
            with at(-10.6,2.4):
                box('stone',(-1.0,0,1.4),(15.0,7.2,6.6));slab(rect(7.9,4.0,-1.0,0),1.0,1.7,'gold');slab(rect(7.9,4.0,-1.0,0),7.8,8.5,'gold');[window(u,-3.64,1.7,2.3,4.1,-PI/2,'black') for u in(-6.6,-3.4,-.2)];[box('gold',(u,-3.7,1.6),(.45,.4,6.2)) for u in(-8.2,-5.0,-1.8,1.4)]
                gable(-2.4,0,11.6,7.0,8.4,4.0,0,.2);ramp('plank',(-3.4,-7.0),(-3.4,-3.6),9.0) if 0 else [box('plank',(-3.4,-4.5-.9*k,1.2-.42*k),(9.6,.95,.34)) for k in range(4)]
                # the front of the car curls up and back
                V=[];n=14;m=9
                for j in range(m+1):
                    t=j/m;z=1.4+12.6*t;r=4.3*(1-.10*t);off=6.2+1.9*math.sin(PI*t*.9)-2.0*t*t
                    for i in range(n+1):a=-PI*.56+1.12*PI*i/n;V.append((off+r*.62*math.cos(a),r*math.sin(a)*(1-.30*t*t),z+1.6*t*math.cos(a)))
                add('sunny',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]);tube('gold',[V[m*(n+1)+i] for i in range(n+1)],.42,10)
                box('plank',(4.0,0,1.6),(5.2,7.5,6.0))
                for q in(-1,1):
                    Y=q*5.0;tube('gold',[(3.6+4.7*math.cos(t),Y,5.2+4.7*math.sin(t)) for t in np.linspace(0,2*PI,41)],.50,10);tube('sunny',[(3.6+3.9*math.cos(t),Y,5.2+3.9*math.sin(t)) for t in np.linspace(0,2*PI,41)],.22,8);[rod('gold',(3.6,Y,5.2),(3.6+4.6*math.cos(t),Y,5.2+4.6*math.sin(t)),.27,8) for t in np.arange(8)*PI/4+.2];ball('gild',3.6,Y+q*.3,5.2,1.25,.8,1.25,16)
                glenwatch.sun(-8.6,-3.9,9.9,0,0,2) if 0 else None;lathe('gold',-2.4,0,[(.5,12.3),(.3,13.2),(.26,16.0)],10);ball('sunny',-2.4,0,17.4,1.7,1.7,1.7,18);glenwatch.rays(-2.4,0,17.4,1.6,4.2,12);lamp((-2.4,-3.4,18.0),160);lamp((-3.4,-7.4,4),80)
            rod('gold',(-3.0,2.4,4.6),(12.0,1.4,5.6),.40,10)
            for k,(u,v,re) in enumerate(((7.4,6.6,.55),(10.2,3.2,1.0),(13.2,-.4,.55),(16.0,-4.0,1.0))):horse(u,v,-.05,3.2,'sunny',0,mane='gold',rear=re,z=.2);rod('leather',(u+2.2,v,7.4+1.5*re),(-1.4,2.4,12.4),.09,4)
            [horse(-10.6+u,-2.4,a,1.4,c,0,z=1.4) for u,a,c in((-6.6,-1.5,'bay'),(-3.4,-1.7,'cream'),(-.2,-1.4,'mane'))];horse(-17.6,-5.6,.2,1.4,'bay',1);hay(-18.0,-2.0,.2,1.2)
    def magetower():
        # a slim round tower, and the crystal is the sun on top of it
        with spot(-54.0,-25.0):
            yard(poly(24,6.4,5.0,0,-.6),.10,'floor');lathe('stone',0,0,[(4.2,-.1),(3.9,.9),(3.4,1.2),(2.8,13.4),(3.7,14.8),(3.7,15.6)],30);[window((3.3-.05*z)*math.cos(a)*1.0,(3.3-.05*z)*math.sin(a),z,.9,2.3,a,'crystal') for z in(4.4,9.2) for a in(-2.3,-1.57,-.8)];window(0,-3.66,.1,1.8,3.1,-PI/2,'black');window(0,-3.76,.1,1.2,2.4,-PI/2,'crystal',False);lamp((0,-5.6,2),60,(.25,.6,1));[lathe('gild',0,0,[(r,z),(r,z+.5)],30,False) for r,z in((3.30,7.6),(3.02,12.4))]
            dome(0,0,3.5,15.6,2.2,12,'sunny',fin='gold');z=22.4;rod('gold',(0,0,17.6),(0,0,19.4),.5,10);tube('gold',[(4.0*math.cos(t),0,z+4.0*math.sin(t)) for t in np.linspace(0,2*PI,49)],.46,10)
            for k in range(16):
                a=2*PI*k/16+PI/16;L=7.8 if k%2 else 6.2;w=.15;c,i=math.cos,math.sin;add('sunny',[(4.2*c(a-w),0,z+4.2*i(a-w)),(4.2*c(a+w),0,z+4.2*i(a+w)),(L*c(a),0,z+L*i(a)),(4.6*c(a),-.45,z+4.6*i(a))],[(1,3,0),(3,1,2),(0,3,2)])
            gem(0,0,z-2.9,2.5);lamp((0,-4.0,z),560,(.3,.62,1))
    def market():
        for x,y,a in((6.0,-50.0,0),(12.6,-54.0,-.05),(5.6,-59.0,.04))[:LV]:stall(x,y,T+a,1.05,'timber','floor','stone',goods=('orange','loaf','red'))
    def way(P,n):street(P,4.4,('stone','sand','floor'),curb='trim',lamp_=lambda x,y,a:glenwatch.torchy(x,y,2.2),every=7.8,seed=n)
    def road_stables():glenwatch.way(to('glenwatch','stables',[(2,-4),(5.0,-11),(7.0,-18),(8.6,-25)]),2)
    def road_armory():glenwatch.way(to('glenwatch','armory',[(-2,-4),(-8,-10.6),(-15,-14.6),(-21.6,-16.4)]),3)
class copperhill:
    # Copperhill, House Wolf: they drink to everything here. A giant's horn lies on the forge, and it pours copper.
    def look():style((1.0,.86,.70),(.70,.50,.34),(.86,.74,.60))
    def cask(x,y,z,r,L,open_=1,mat='timber'):
        # a barrel on its side, its end to the front; y is its front
        with pose((x,y,z),90,0,0):
            lathe(mat,0,0,[(r*.86,0),(r*.96,-L*.22),(r,-L*.5),(r*.96,-L*.78),(r*.86,-L)][::-1],26,False);lathe(mat,0,0,[(r*.86,-L),(.1,-L-.01)][::-1],26)
            [lathe('rubbed',0,0,[(r*q+.1,-L*t-.3),(r*q+.1,-L*t+.3)],26,False) for q,t in((.87,.04),(.97,.26),(.97,.74),(.87,.96))]
            if not open_:lathe(mat,0,0,[(r*.80,-.3),(.1,-.28)],26)
        if open_:lathe_y('black',x,y+.9,z,r*.84,.1,24)
    def torchy(x,y,h=3.0):lathe('log',x,y,[(.2,0),(.16,h)],7);flames(x,y,h,.42);lamp((x,y-.7,h+.7),40)
    def armory():
        with spot(-30.0,-24.0):
            ground(15.4,8.0,'cobble','log' if 0 else 'stone');box('stone',(-4.6,3.0,0),(17.6,7.4,5.4),0,.02);box('beam',(-4.6,3.0,5.4),(18.6,8.4,.8));[box('beam',(u,-.9,0),(.9,.9,5.8)) for u in(-13.0,-8.8,-4.6,-.4,3.8)];[forge(u,-.78,.1,2.5,3.8) for u in(-10.9,-6.7,-2.5)];window(1.7,-.78,.1,2.2,3.7,-PI/2,'black');lamp((-6.6,-4.2,2.8),360)
            # the horn
            P=spl([(-16.6,3.0,23.4),(-18.4,3.0,18.4),(-17.0,3.0,13.0),(-11.6,3.0,10.2),(-4.0,3.0,10.2),(4.4,3.0,9.6),(9.6,3.0,8.2)],10);n=len(P);r=[.12+4.3*(k/(n-1))**.92 for k in range(n)];q=int(n*.24);tube('char',P[:q+1],r[:q+1],22);tube('oxhorn',P[q:],r[q:],26)
            for t in(.24,.46,.70,.97):
                k=min(n-2,int(t*(n-1)));a,b=np.array(P[k-1]),np.array(P[k+1]);d=(b-a)/np.linalg.norm(b-a);c=np.array(P[k]);tube('rubbed',[tuple(c-d*.55),tuple(c-d*.5),tuple(c+d*.5),tuple(c+d*.55)],[r[k]*.9,r[k]+.26,r[k]+.30,r[k]*.9],26)
            e=np.array(P[-1]);d=e-np.array(P[-3]);d/=np.linalg.norm(d)
            with pose(tuple(e+d*.02),0,90-math.degrees(math.asin(d[2])),0):lathe('molten',0,0,[(4.0,.22),(.1,.24)],26);hoop(0,0,.1,4.55,0,0,'rubbed',.42,36)
            x=e[0];ribbon('molten',[(x+.4,2.4,5.4),(x+1.2,2.3,4.4),(x+1.6,2.2,2.6),(x+1.7,2.1,1.4)],2.2,0);tube('molten',[(x+.2,2.6,5.0),(x+1.3,2.4,4.0),(x+1.7,2.2,2.6),(x+1.8,2.0,1.2)],[1.1,.95,.85,1.0],12);lamp((x+3,-2,5),420,(1,.5,.16))
            lathe('stone',x+2.0,1.6,[(3.6,-.1),(3.4,1.5),(2.8,1.6),(2.8,1.0)],22,False);lathe('molten',x+2.0,1.6,[(2.8,1.25),(.1,1.3)],22);ribbon('molten',[(x+.2,-.4,.5),(x-1.4,-2.6,.3),(x-4.6,-4.2,.22)],1.0,0)
            anvil(-7.4,-5.0,.2,1.6);anvil(-2.4,-5.4,-.3,1.6);rack(-12.4,-4.8,.4,4,2.4,'sword');barrel(-14.4,-3.4,1.3);ingots(4.0,-5.8,.3,1.4,3,'rubbed');ingots(1.2,-6.2,.1,1.2,3,'rubbed')
    def barracks():
        # the mead hall, shingled with the shields of everyone who ever drank in it
        with spot(10.0,-38.0):
            ground(11.6,8.0,'sand','stone');w,d,h,H_=17.0,8.0,5.2,7.4;box('log',(0,2.8,0),(w,d,h));[rod('log',(-w/2,2.8-d/2-.05,.5+.9*k),(w/2,2.8-d/2-.05,.5+.9*k),.46,8) for k in range(5)];gable(0,2.8,w,d,h,H_,0,.9,end='log');[box('beam',(u,2.8-d/2-.3,0),(.8,.8,h+.4)) for u in(-8.4,-4.4,4.4,8.4)]
            [window(u,-1.66,1.8,1.1,2.2,-PI/2,'glow') for u in(-6.4,6.4)];arch(0,-1.7,0,3.0,4.0,1.0,4.6,5.8,mat='timber',ring='rubbed',glow=False);window(0,-2.2,.1,2.4,3.8,-PI/2,'black');window(0,-2.3,.1,1.7,3.1,-PI/2,'glow',False);lamp((0,-4.6,3),80)
            # the shields, row over row up the slope
            a=math.atan2(H_,d/2);C=('red','oxhorn','cloth','rubbed','iron','bone')
            for j in range(4):
                for k in range(8):
                    u=-7.6+2.17*(k+.5*(j%2));t=(.9+2.15*j)/math.hypot(H_,d/2)
                    if u>8.0:continue
                    with pose((u,2.8-(d/2)*(1-t)-.5*math.sin(a),h+H_*t+.5*math.cos(a)),math.degrees(a),0,0):m=C[(k*2+j*3)%6];lathe(m,0,0,[(1.16,0),(1.12,.22),(.5,.42),(.1,.5)],20);lathe('rubbed' if m!='rubbed' else 'iron',0,0,[(.42,.4),(.36,.7),(.1,.86)],12);hoop(0,0,.1,1.14,0,0,'iron',.10,20)
            [tube('oxhorn',spl([(q*w/2+q*.6,2.8,h+H_-.4),(q*w/2+q*2.8,2.8,h+H_+.6),(q*w/2+q*3.6,2.8,h+H_+3.2),(q*w/2+q*2.8,2.8,h+H_+5.4)],6),[max(.06,.85-.045*k) for k in range(19)],10) for q in(-1,1)]
            [dummy(u,v,.1*u,1.35) for u,v in((-6.8,-4.2),(-3.0,-6.0),(3.0,-6.0),(6.8,-4.2))];rack(-10.0,-4.6,.3,5,2.4);rack(10.0,-4.8,-.3,5,2.4,'axe' if 0 else 'sword')
    def stables():
        # the biggest casks in the land, emptied in one winter: a horse in each of the low ones, hay in the two on top
        with spot(-44.0,-52.0):
            ground(11.6,7.2,'straw','stone');[copperhill.cask(-7.0+7.0*k,-.6,3.5,3.6,8.4) for k in range(3)];[copperhill.cask(-3.5+7.0*k,.0,9.5,3.4,7.6,0) for k in range(2)];[box('beam',(u,2.8,0),(1.0,8.0,1.4),0,.2) for u in(-10.2,-3.5,3.5,10.2)]
            for u in(-3.5,3.5):window(u,-.12,8.0,1.9,2.6,-PI/2,'glow');[rod('beam',(u+q*1.9,-.5,.1),(u+q*1.9,-.5,.1),.1,4) for q in()]
            lathe('rubbed',0,-.9,[(.5,6.2),(.3,6.6)],10) if 0 else None;[horse(-7.0+7.0*k,-2.0,a,1.5,c,cl) for k,a,c,cl in((0,-1.5,'bay',1),(1,-1.7,'mane',0),(2,-1.4,'cream',1))];horse(-4.0,-5.0,.2,1.4,'mane',1);horse(4.6,-5.2,PI-.2,1.4,'bay',0);fence((-11.0,-6.9),(11.0,-6.9),1.4,'log');hay(9.8,-4.0,.3,1.2);lamp((0,-4,3),60);rod('beam',(8.2,-.4,0),(5.0,-.2,7.4),.18,6);rod('beam',(9.6,-.4,0),(6.4,-.2,7.4),.18,6);[rod('beam',(8.2-3.2*t,-.4,7.4*t),(9.6-3.2*t,-.4,7.4*t),.12,5) for t in np.linspace(.1,.95,8)]
    def magetower():
        # a copper still, tall as a tower: what drips from its neck is the crystal
        with spot(-63.0,-28.0):
            yard(poly(24,7.4,5.6,.8,-.6),.10,'cobble');lathe('stone',-1.0,0,[(4.6,-.1),(4.3,1.0),(4.0,5.4),(4.5,5.8),(4.5,6.5)],28);window(-1.0,-4.2,.1,2.0,3.4,-PI/2,'black');window(-1.0,-4.3,.1,1.4,2.7,-PI/2,'crystal',False);[window(-1.0+4.1*math.cos(a),4.1*math.sin(a),2.2,.8,2.0,a,'crystal') for a in(-2.4,-.75)]
            lathe('rubbed',-1.0,0,[(3.7,6.5),(4.9,8.2),(5.2,10.2),(4.7,12.6),(3.2,14.6),(2.0,16.0),(1.6,18.0)],36,False);[lathe('bronze',-1.0,0,[(r,z),(r,z+.5)],36,False) for r,z in((5.02,8.2),(4.86,12.1),(2.0,15.9))];[window(-1.0+5.1*math.cos(a),5.1*math.sin(a),9.2,1.0,1.9,a,'crystal') for a in(-2.3,-1.57,-.84)]
            P=spl([(-1.0,0,17.6),(-.9,0,20.8),(1.0,0,22.9),(3.6,-.4,22.0),(5.2,-.8,18.6),(5.9,-1.0,15.6)],8);tube('rubbed',P,[1.62-.021*k for k in range(len(P))],16);lathe('bronze',5.95,-1.0,[(1.0,14.6),(1.15,15.0),(.9,15.9)],14);gem(5.95,-1.0,8.4,2.3);lamp((6,-4.4,11.6),520,(.3,.62,1));lathe('stone',5.95,-1.0,[(2.4,-.1),(2.2,1.9),(1.8,2.0),(1.8,1.4)],18,False);lathe('crystal',5.95,-1.0,[(1.8,1.6),(.1,1.62)],18);lamp((6,-3.4,3),110,(.3,.62,1));[box('beam',(5.95+q*2.6,0,0),(.6,.6,7.4)) for q in(-1,1)] if 0 else None
    def market():
        for x,y,a in((18.0,-60.0,0),(11.0,-63.0,.05),(18.4,-69.0,-.04))[:LV]:stall(x,y,T+a,1.05,'log','cobble','stone',goods=('orange','loaf','red'))
    def way(P,n):street(P,4.2,('cobble','stone','floor'),curb='log' if 0 else 'stone',lamp_=lambda x,y,a:copperhill.torchy(x,y,2.4),every=7.0,seed=n)
    def road_armory():copperhill.way(to('copperhill','armory',[(-2,-4),(-5.4,-9.6),(-10.0,-15),(-15,-20)]),2)
    def road_barracks():copperhill.way(to('copperhill','barracks',[(1,-4),(3.0,-11),(5.0,-18),(6.8,-26)]),3)

# Levels 1 to 5 of the places in hall_sites3.py, by the climb in HOUSE_HALLS.md: 1 and 2 humble, at 3 the first of the showpiece is laid, at 4 it is half up,
# at 5 it stands but bare. Level 6 is in hall_sites3.py.
import numpy as np,hall_sites as HS,hall_sites2 as Z,hall_sites3 as Z3,hall_climb as C
globals().update({k:v for k,v in vars(Z3).items() if not k.startswith('__')});globals().update({k:v for k,v in vars(C).items() if not k.startswith('__')})
def G(D,R,rot=T):return lambda lv=6,**q:great(D,R,lv,rot=rot,**q)
def boards(x,y,w,d,z,n=3):
    # a platform on posts in the water
    deck(x,y,w,d,z);[rod('log',(x+(i/(n-1)-.5)*w*.94,y+q*d*.46,-.5),(x+(i/(n-1)-.5)*w*.94,y+q*d*.46,z+.5),.24,6) for i in range(n) for q in(-1,1)]
class oakford:
    # the hall first, then the beam goes up, and the hammer's head comes last
    def armory(n):
        g=G('oakford','armory')
        if n<4:
            with plot('oakford','armory'):
                if n==1:yardof(1,'cobble',4,(5.4,),(4.2,));shed(5.6,3.6,3.2,1.9,-.6,2.0,'roof');box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1);ingots(3.6,1.6,.3,1.0,2)
                if n==2:yardof(2,'cobble',4,(5.4,6.6),(4.2,5.0));ironhut(-.6,2.6,7.4,4.6,3.6,3.0);forge(-2.5,.25,.1,1.7,2.3);lamp((-2.5,-1.7,1.6),70);chimney(2.6,4.0,1.6,0,9.0);tools(2);shed(3.4,2.6,2.6,1.2,5.2,-.4,'roof','beam',None);logs(5.4,-3.4,.1,3.2)
                if n==3:
                    yardof(3,'cobble',4,(5.4,6.6,12.4),(4.2,5.0,8.0));[blocks(9.0,-1.4+q*4,2,0,'stone',1.2) for q in(-1,1)];oakford_beam=Z3.oakford.strap;oakford_beam((-4.0,-6.0,2.3),(10.6,-5.2,2.3),1.9,1.9,n=3)
                    [box('beam',(u,-5.6,0),(.8,3.0,.5)) for u in(-2.4,3.4,9.0)]
        if n==3:g(k=.86,dx=-1.6,dy=1.4,keep=[[(1,0,0,5.0),(0,-1,0,-.6)]],drop=('timber','hammer','gold','beam','cobble','leather'),minus=((-14,14,-14,20,13.2,60),(-9.4,-6.4,6.6,10,4,60)))
        if n==4:
            g(k=.94,drop=('timber','hammer','gold','beam','leather'),keep=[[(1,0,0,12.4)]],minus=((6,12,-9,8,10.4,60),(-9.2,-5.2,6.4,10,10.4,60),(-18,-8.6,-6,-2.4,-1,12,('iron','steel')),(-12,8.6,-2.6,-.2,6,30,('iron',)),(-7,8,-9,-2,-1,3,('wood','steel','iron','hot'))))
            with plot('oakford','armory',.94):
                scaf(9.0,-1.4,5.0,13.2,13.0,0,3.4);crane(3.6,-1.4,9.0,5.0,.2,'block',.3);Z3.oakford.strap((-10.4,-5.4,2.3),(6.0,-5.9,2.3),1.9,1.9,n=3);[box('beam',(u,-5.6,0),(.8,3.0,.5)) for u in(-8.6,-2.4,3.4)]
        if n==5:
            g(k=.97,drop=('gold','timber','hammer'),keep=[[(1,0,0,27.0)]],minus=((-18,-7.0,-6,-2.4,-1,12,('iron','beam','steel')),(-9.2,-5.2,6.4,10,3,60),(2.2,5.8,5.6,9.2,3,60),(6,12,-9,8,14.5,60,('roof',))))
            with plot('oakford','armory',.97):blocks(-9.6,-4.2,3,.1);[rod('leather',(-9.4,-1.4+q*.9,7.2),(-9.8+.6*q,-3.4,1.4),.12,4) for q in(-1,1)]
    def stables(n):
        g=G('oakford','stables')
        with plot('oakford','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8);horse(-.4,.4,-1.3,1.35,'bay');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.2,0,2.0,'roof','iron','stone');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'cream'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==3:gable(0,2.6,14.4,6.4,5.2,3.4,0,.5,'roof','timber');[rod('steel',(u,-.6,0),(u,-.6,5.3),.2,6) for u in(-6.8,6.8)]
            if n==4:scaf(6.6,2.2,6.4,9.0,8.6,0,3.0);crane(-9.8,5.4,11.6,5.6,.3,'block',.3);logs(7.6,-4.6,.1,3.6);deck(2.4,2.4,9.0,8.2,5.7)
        if n==3:g(k=.96,keep=under(5.3),drop=('gold','steel'),lamps=0,minus=((-20,-5.4,-14,-4,-1,3),(5.4,20,-14,-4,-1,3)),turn={})
        if n==4:g(k=.92,keep=[[(1,0,0,-2.4)],[(-1,0,0,2.4),(0,0,1,5.6)]],drop=('gold','hot','fire','ember'),lamps=0,minus=((-30,-9.55,-14,14,5.7,30,('anvil',)),(-14,14,-14,-2.4,7.0,9.6,('glow','trim','stone'))))
        if n==5:g(k=.96,drop=('gold','hot','fire','ember'),lamps=0,minus=((-30,-9.55,-14,14,5.7,30,('anvil',)),(9.55,30,-14,14,5.7,30,('anvil',)),(-14,14,-14,-2.4,7.0,9.6,('glow','trim','stone'))))
    def barracks(n):
        g=G('oakford','barracks')
        with plot('oakford','barracks'):
            if n==1:yardof(1,'sand',6,(5.0,),(3.8,));tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            if n==2:yardof(2,'sand',6,(5.0,6.2),(3.8,4.6));ironhut(0,2.2,8.0,4.2,3.2,3.2,0,3);door(0,.1,.1,1.5,2.4);men_(3);torch(4.6,-.8);rack(-4.6,-.8,.4,4,2.2)
            if n==3:[box('stone',(q*8.0,-1.0,0),(1.1,9.0,1.6)) for q in(-1,1)];[fence((q*8.2,-5.8),(q*2.2,-5.8),2.0,'iron') for q in(-1,1)];torch(-2.0,-6.6);torch(2.0,-6.6)
            if n==4:scaf(9.0,5.2,5.4,5.4,8.6,0,3.4);scaf(-9.0,-5.8,5.2,5.2,5.6,0,3.0);blocks(4.6,-4.4,2);logs(-3.0,-7.6,.1)
        if n==3:g(k=.90,dy=.6,keep=[[(0,-1,0,-1.0),(1,0,0,7.05),(-1,0,0,7.05)]],drop=('gold',),minus=((-3.2,3.2,-4,3,4.0,20,('steel','iron','cloth','stone','trim','roof','gable')),))
        if n==3:
            with plot('oakford','barracks',.9,dy=.6):[dummy(u,v,.1*u,1.35) for u,v in((-5.4,-1.8),(-1.8,-3.2),(2.2,-1.8),(5.6,-3.2))]
        if n==4:g(k=.95,drop=('gold','cloth','fire','ember'),keep=steps(None,7.0,8.0),minus=((-12,-6.6,-9,-3,5.4,30),(6.6,12,-9,-3,5.4,30),(-12,-6.6,2,9,12.4,30),(-3.2,3.2,-4,1.8,4.4,9.6,('steel','iron'))),lamps=.5)
        if n==5:g(k=.97,drop=('gold','cloth'),minus=((-12,-7.0,-9,-3.6,.3,30),(7.0,12,-9,-3.6,.3,30),(-12,-6.0,-9,-2.8,5.4,30),(6.0,12,-9,-2.8,5.4,30),(-3.4,3.4,-4,1.9,4.4,40),(6.6,12,2,9,10.4,30),(-12,-6.6,2,9,13.6,30,('roof','iron'))))
        if n==5:
            with plot('oakford','barracks',.97):[(box('stone',(q*9.2,-6.0,0),(3.5,3.5,4.6),0,.03),box('trim',(q*9.2,-6.0,4.6),(3.9,3.9,.5))) for q in(-1,1)];[brazier(q*9.2,-6.0,5.1,1.0) for q in(-1,1)];pyramid(9.2,5.4,4.4,4.4,10.3,3.4,.4)
    def magetower(n):
        g=G('oakford','magetower')
        with plot('oakford','magetower'):
            if n==5:brazier(0,0,13.6,1.2);gem(0,0,15.0,.9);lamp((0,-2,16.4),70,(.25,.6,1))
            if n==1:yardof(1,'cobble',9,(4.2,),(3.0,));glowtent(-1.4,.6)
            if n==2:yardof(2,'cobble',9,(4.2,4.6),(3.0,3.4));box('stone',(0,.6,0),(4.2,4.0,4.2),0,.06);pyramid(0,.6,5.0,4.8,4.2,3.0);window(0,-1.5,.1,1.2,2.2,-PI/2,'crystal');[box('iron',(q*2.1,-1.4,0),(.4,.4,4.2)) for q in(-1,1)];lamp((0,-3,1.6),30,(.25,.6,1))
            if n==3:pyramid(0,0,6.6,6.6,7.4,4.2,.5)
            if n==4:scaf(0,0,7.8,7.8,12.0,0,3.6);crane(0,0,7.0,5.0,-.5,'beam',.35,13.6);deck(0,0,5.6,5.6,13.5)
        if n==3:g(k=.94,keep=under(7.4),drop=('gold',),lamps=.4)
        if n==4:g(k=.97,keep=under(13.0),drop=('gold',),lamps=.5)
        if n==5:g(k=.97,drop=('gold','hammer'),minus=((-9,9,-9,9,15.9,60),),lamps=.4)
    def market(n):
        for x,y,a in((-34.0,-78.0,0),(-26.6,-81.4,-.05),(-34.6,-87.0,.04))[:n]:stall(x,y,T+a,1.0 if n<5 else 1.05,'timber' if n<3 else 'iron','earth' if n<3 else 'cobble','stone' if n>2 else 'earth',goods=('red','steel','loaf'))
LOW=lambda L_,H_:[[(1,0,0,.16*L_)],[(-1,0,0,-.16*L_),(0,0,1,H_+.35)]]
class breakwater:
    # keels on the ice first, then hulls, and the sails and fires last
    def keel(L_,W,rot=0,n=7,up=3.6):
        # the ribs of a ship on its blocks
        rod('beam',(-L_*.46,0,.7),(L_*.44,0,.7),.42,8);tube('beam',spl([(L_*.44,0,.7),(L_*.5,0,1.6),(L_*.53,0,up+1.6)],5),.36,7);tube('beam',spl([(-L_*.46,0,.7),(-L_*.49,0,1.6),(-L_*.5,0,up+1.0)],5),.36,7)
        for k in range(n):
            u=-.40*L_+.76*L_*k/(n-1);w=W/2*(1-.55*max(0,(u/L_-.1)/.3)**2)*(.86 if k==0 else 1);tube('beam',spl([(u,-w,up),(u,-w*.86,up*.45),(u,-w*.4,.8),(u,0,.6),(u,w*.4,.8),(u,w*.86,up*.45),(u,w,up)],4),.24,6)
        [box('stone',(u,0,0),(1.0,1.6,.5)) for u in np.linspace(-.36*L_,.36*L_,4)]
    def armory(n):
        g=G('breakwater','armory')
        with plot('breakwater','armory'):
            if n==1:yardof(1,'snowy',4,(5.2,),(4.0,));shed(5.4,3.4,3.1,1.9,-.6,2.0,'roof');box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1)
            if n==2:yardof(2,'snowy',4,(5.2,6.4),(4.0,4.8));hut(-.8,2.6,7.0,4.6,3.5,3.4,0,'stone','roof');forge(-2.6,.2,.1,1.6,2.1);lamp((-2.6,-1.6,1.6),80);chimney(2.4,3.6,1.5,0,8.6);tools(2)
            if n==3:
                yardof(3,'snowy',4,(5,6,13.4),(4,5,7.4));hut(-6.6,2.6,7.4,4.8,3.8,3.6,0,'stone','roof');forge(-8.4,.1,.1,1.7,2.2);forge(-5.4,.1,.1,1.7,2.2);lamp((-7,-1.8,1.8),110);chimney(-9.6,3.6,1.5,0,9.2);anvil(-4.4,-3.4,.2,1.5);rack(-10.0,-2.0,.3,4,2.2,'sword')
                with at(5.0,.6):breakwater.keel(15,7.4,0,6)
                logs(3.0,-5.6,.1)
            if n==4:scaf(-.6,1.6,4.8,4.8,14.4,0,4.0);crane(6.8,1.0,8.6,5.4,-.6,'block',.3,5.4);anvil(-5.6,-8.8,.2,1.6);logs(4.0,-8.4,.1)
        if n==4:g(k=.95,keep=[[(0,0,1,6.0)],[(0,0,-1,-6.0),(-1,0,0,2.2),(1,0,0,1.0),(0,0,1,13.0)]],drop=('gold','fire','ember','roof','flame'),minus=((-9.6,-2.3,-3,5,5.35,40),(1.1,6.4,-3,5,5.35,40),(-3,1.2,-3,0,5.35,9)),lamps=.4)
        if n==5:
            g(k=.97,keep=LOW(26,5.4),drop=('gold','fire','flame','coal'),minus=((-3.1,1.9,-1.4,4.6,14,40),(-2.3,1.1,0,3.4,6.6,40,('stone','glow','trim','iron','black','ember')),(2.1,6.4,-1.2,4,4.9,40)),lamps=.6)
            with plot('breakwater','armory',.97):blocks(5.4,-.4,2,.2,'stone',1.1);logs(6.0,2.2,.1,3.0)
    def barracks(n):
        g=G('breakwater','barracks')
        with plot('breakwater','barracks'):
            if n==1:yardof(1,'snowy',6,(5.0,),(3.8,));tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            if n==2:yardof(2,'snowy',6,(5.0,6.2),(3.8,4.6));hut(0,2.0,7.6,4.0,3.0,3.4,0,'timber','roof');men_(3);torch(4.6,-.6);rack(-4.6,-.6,.4,4,2.2)
            if n==3:
                yardof(3,'snowy',6,(5,6,13.6),(4,5,7.0));breakwater.keel(24,9.0,0,9,4.0);scaf(-5.0,3.8,8.0,2.4,4.4,0,2.4);men_(4,-6.6,2.6,-2);rack(8.0,-5.6,-.3,4,2.3,'sword');logs(8.4,4.4,.1)
            if n==4:scaf(-3.6,.8,15.6,7.6,8.0,0,3.6);crane(8.0,0,9.4,5.6,-.5,'beam',.35,4.8)
        if n==4:g(k=.95,drop=('gold','cloth','icicle','silver'),bare=('roof',),own={'roof':steps(None,-5.0,0)},keep=[[(1,0,0,4.6)],[(-1,0,0,-4.6),(0,0,1,6.6)]],minus=((-12,6,-5.6,-4.4,3.2,5.6,('ice','steel','iron','trim')),(-20,20,-9,9,9.3,40,('stone','trim','beam','cloth'))),lamps=.5)
        if n==5:g(k=.97,keep=LOW(28,4.8),drop=('gold',),minus=((-20,20,-9,9,14.2,40),(3.6,20,-6,6,5.2,40,('beam','cloth','plank','gold','leather')),(2.0,12,-2.8,-.7,6,30),(-12,5.0,-6.4,-5.15,3.2,5.4,('ice','steel','iron','cloth','timber','wood'))))
    def stables(n):
        g=G('breakwater','stables')
        with plot('breakwater','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8);horse(-.4,.4,-1.3,1.35,'white');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.2,0,2.0,'roof','log');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'white'),(1.8,'cream'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==3:
                with at(7.2,1.0):breakwater.keel(12,9.0,0,4,4.6)
                shed(11.0,7.6,5.8,2.2,-5.6,1.4,'roof','log',None)
            if n==4:scaf(6.0,-4.0,9.0,4.4,5.0,0,2.6);logs(6.0,0,.1,4,'log');crane(8.0,2.0,7.0,5.0,PI-.6,'beam',.3,5.4)
        if n==3:g(k=.92,dx=-1.0,keep=[[(1,0,0,1.8),(0,0,1,5.2)]],drop=('gold','cloth','canvas','ice','iced'),minus=((-20,20,-14,-10.9,-1,3),),lamps=0)
        if n==3:
            with plot('breakwater','stables',.92,dx=-1.0):box('plank',(1.5,0,0),(.4,10.4,5.3));yard([(-14,-6),(2.6,-7.0),(2.6,6.4),(-14,5)],.05,'snowy')
        if n==4:g(k=.93,keep=[[(1,0,0,-3.2)],[(-1,0,0,3.2),(0,0,1,3.4)]],drop=('gold','cloth','canvas','icicle'),minus=((-12,5,-7,7,5.7,14),))
        if n==5:
            g(k=.97,keep=LOW(27,5.6),drop=('gold','cloth','canvas'),minus=((-12,5,-7,7,7.9,14),(-12,8,-5,5,5.7,20,('beam',))))
            with plot('breakwater','stables',.97):
                with at(-6.0,0,0,1,5.5):shed(5.4,5.0,2.6,1.6,0,0,'thatch','log',None)
    def magetower(n):
        g=G('breakwater','magetower')
        with plot('breakwater','magetower'):
            if n==1:yardof(1,'snowy',9,(4.2,),(3.0,));glowtent(-1.4,.6)
            if n==2:yardof(2,'snowy',9,(4.2,4.6),(3.0,3.4));glowhut(-.4,.4,2.4,3.8,3.2);blocks(3.2,.4,2,.2,'ice')
            if n==3:
                yardof(3,'snowy',9,(4,5,8.6),(3,3.4,5.4));lathe('stone',-1.0,.6,[(3.5,-.1),(3.0,1.2),(2.3,5.4),(2.1,9.4)],24);cone(-1.0,.6,2.7,9.4,4.6,18);window(-1.0,-2.5,.1,1.4,2.5,-PI/2,'black');window(-1.0,-2.58,.1,1.0,2.0,-PI/2,'crystal',False);[window(-1+2.3*math.cos(a),.6+2.3*math.sin(a),5.4,.7,1.7,a,'crystal') for a in(-2.3,-1.57,-.7)];lamp((-1,-4,2),40,(.25,.6,1))
                with at(1.6,-.6):breakwater.keel(13,6.6,0,5,3.0)
            if n==4:scaf(-.6,0,5.6,5.6,14.0,0,3.6);crane(-.6,0,5.4,4.6,-.5,'block',.35,15.0);deck(-.6,0,4.6,4.6,14.9)
        if n==4:g(k=.96,keep=under(14.6),drop=('gold','cloth','leather','icicle'),minus=((2,9,-3,3,5.2,20),),lamps=.5)
        if n==5:
            g(k=.97,keep=[[(1,0,0,2.7),(0,0,1,15.4)],[(-1,0,0,-2.7),(0,0,1,4.75)]],drop=('gold','leather'),lamps=.3)
            with plot('breakwater','magetower',.97):cone(-.6,0,2.6,15.2,4.6,16)
    def market(n):
        for x,y,a in((27.0,-31.0,0),(33.6,-35.4,-.1),(28.0,-41.0,.08))[:n]:stall(x,y,T+a,1.0,'timber','snowy','snowy',goods=('red','ice','loaf')) if n<3 else Z3.breakwater.boat(x,y,T+a,0)
class barleydale:
    # the winch is built, the chain is laid out on the ground, and at last something takes the other end of it
    def armory(n):
        g=G('barleydale','armory')
        with plot('barleydale','armory'):
            if n==1:yardof(1,'cobble',4,(5.2,),(4.0,));shed(5.4,3.4,3.1,1.9,-.6,2.0,'thatch');box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1)
            if n==2:yardof(2,'cobble',4,(5.2,6.4),(4.0,4.8));Z3.barleydale.block(-.8,2.6,7.0,4.6,3.8,top=0,band=(.4,));gable(-.8,2.6,7.4,5.0,3.8,3.2,0,.5,'roof','stone');forge(-2.6,.2,.1,1.6,2.1);lamp((-2.6,-1.6,1.6),80);chimney(2.0,4.0,1.5,0,9.0,'bronze');tools(2)
            if n==3:
                # the drum waits in front on its blocks
                [box('beam',(6.0+q*1.6,-4.0,0),(.9,5.0,.6)) for q in(-1,1)];lathe_y('bronze',6.0,-4.0,3.2,2.6,4.6,24);lathe_y('timber',6.0,-4.1,3.2,2.1,4.6,20);logs(-6.4,-6.0,.1)
            if n==4:scaf(1.6,2.2,10.4,11.4,12.2,0,4.0);crane(-5.0,2.6,8.0,6.0,-.2,'beam',.4,9.0);chain([(-3.0,-6.2,.5),(2.0,-6.9,.5),(6.4,-5.8,.5),(10.0,-6.6,.5)],2.9,.5,a=2.1,b=1.2)
        if n==3:g(k=.90,dx=-2.2,dy=1.4,keep=under(9.9),cut=((-30,30,-30,-2.6,-1,40),(11.4,90,-40,20,-9,40)),drop=('gild','beam','leather','foam'),minus=((-2,6,-3,7,9.5,20),),lamps=.7)
        if n==4:g(k=.95,drop=('gild','beam','foam'),cut=((11.4,90,-40,30,-9,40,('bronze',)),(5.4,60,-30,30,9.9,40,('bronze',)),(-9.0,8.0,-3,8,16.3,40,('bronze',))),minus=((-10,-2.6,2,9,12.6,40),(-4,7,-2.6,7,9.9,40,('bronze',))),lamps=.8)
        if n==4:
            with plot('barleydale','armory',.95):lathe_y('bronze',1.6,2.2,12.6,3.5,6.4,26)
        if n==5:
            g(k=.98,drop=('gild','foam'),cut=((12.2,90,-40,30,-9,40),(5.2,60,-30,30,9.9,40,('bronze',))),minus=((-10,-5.6,2,9,14.4,40),))
    def chain(n):
        if n==5:globals()['chain']([(1.4,-47.3,13.0),(4.0,-48.6,7.4),(8.6,-51.6,1.0),(14.4,-52.8,.6),(19.4,-50.4,.6)],3.1,.56)
    def barracks(n):
        g=G('barleydale','barracks')
        with plot('barleydale','barracks'):
            if n==1:yardof(1,'sand',6,(5.0,),(3.8,));tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            if n==2:yardof(2,'sand',6,(5.0,6.2),(3.8,4.6));hut(0,2.0,7.6,4.0,3.0,3.2,0,'timber','thatch');men_(3);torch(4.6,-.6);rack(-4.6,-.6,.4,4,2.2)
            if n==3:cone(0,.9,6.0,6.2,5.6,24,'thatch');ball('bronze',0,.9,11.6,.5,.5,.6,10);men_(4,-6.8,2.8)
            if n==4:scaf(0,.95,10.4,10.4,10.6,0,3.6);deck(0,.95,8.0,8.0,9.3);crane(0,1,6.4,5.6,-.6,'beam',.35,9.3);logs(-8.4,-5.4,.1);logs(8.0,-4.6,-.3)
        if n==3:g(k=.94,keep=under(6.5),drop=('gild','beam','leather'),cut=((-30,30,-30,-7.4,-1,20,('stone','sand')),),minus=((-20,20,-20,20,-1,4.6,('wood','cloth','thatch','steel','straw')),))
        if n==4:g(k=.93,keep=under(9.4),drop=('gild','beam','leather'))
        if n==5:
            g(k=.96,keep=under(13.9),drop=('gild','leather','beam'),minus=((-20,20,-20,20,13.45,20),(-20,20,-20,-5.2,8.9,20,('bronze',)),(-20,-5.2,-20,20,8.9,20,('bronze',)),(5.2,20,-20,20,8.9,20,('bronze',)),(-20,20,6.9,20,8.9,20,('bronze',))))
            with plot('barleydale','barracks',.96):logs(-9.4,-4.8,.2,5.0);logs(9.0,-4.6,-.3,5.0)
    def stables(n):
        g=G('barleydale','stables')
        with plot('barleydale','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8);horse(-.4,.4,-1.3,1.35,'bay');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.2,0,2.0,'thatch','log','stone');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'cream'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==3:shed(8.6,5.0,5.0,2.6,6.0,1.8,'thatch','log','stone');[horse(u,-.6,-1.5,1.38,c) for u,c in((4.0,'bay'),(7.6,'roan'))]
            if n==4:crane(8.6,3.0,9.4,6.0,PI-.5,'beam',.35);logs(7.0,-4.8,.1);scaf(3.0,2.2,8.0,6.4,6.4,0,3.1)
        if n==3:g(k=.94,keep=[[(1,0,0,.7)]],turn={'roof':'thatch'})
        if n==4:g(k=.96,keep=[[(1,0,0,-1.4)],[(-1,0,0,1.4),(0,0,1,.5)]],own={'roof':steps(0),'trim':steps(0)})
        if n==5:
            g(k=.97,keep=[[(1,0,0,7.3)],[(-1,0,0,-7.3),(0,0,1,.5)]],turn={'roof':'thatch'},own={'roof':steps(None,4.4,0),'trim':steps(None,4.4,0)})
            with plot('barleydale','stables',.97):blocks(9.0,1.2,2,.1,'stone');hay(8.6,-2.2,.3,1.1)
    def magetower(n):
        g=G('barleydale','magetower')
        with plot('barleydale','magetower'):
            if n<3:boards(0,0,8.4 if n<2 else 9.6,6.2 if n<2 else 7.0,1.5);ladder((2.6,-3.6,-.2),(2.6,-3.2,1.6))
            if n==1:
                with at(0,0,0,1,1.5):glowtent(-1.4,.6)
            if n==2:
                with at(0,0,0,1,1.5):glowhut(-.6,.6,2.4,3.8,3.2,'cone','stone','thatch')
            if n==3:cone(0,0,4.5,8.0,5.0,24,'thatch');foam(0,-.4,7.4,5.6,2,22)
            if n==4:scaf(0,0,8.6,8.6,12.4,0,3.8);deck(0,0,6.4,6.4,12.8);crane(0,0,6.6,5.0,-.5,'block',.35,12.8)
        drop=('gild','foam')
        if n==3:g(k=.94,keep=under(8.4),drop=drop,cut=((-60,-6.4,-60,60,-2,60),),lamps=.5)
        if n==4:g(k=.97,keep=under(12.8),drop=drop,cut=((-60,-6.4,-60,60,-2,60),),minus=((-9,9,-9,9,10.9,14,('bronze',)),),lamps=.5)
        if n==5:
            g(k=.99,keep=under(19.0),drop=drop,cut=((-60,-6.4,-60,60,-2,60),),minus=((-9,9,-9,9,10.9,13.3,('bronze',)),(-9,9,-9,9,18.4,60,('crystal',))),lamps=.4)
            with plot('barleydale','magetower',.99):gem(0,-.1,18.4,1.0);lamp((0,-2,20),90,(.25,.6,1));foam(0,-.4,8.0,6.2,2,34)
    def market(n):
        for x,y,a in((-15.6,-64.6,0),(-8.4,-67.8,-.05),(-16.0,-72.8,.04))[:n]:stall(x,y,T+a,1.0 if n<5 else 1.05,'log' if n<3 else 'timber','earth' if n<3 else 'cobble','stone' if n>2 else 'earth',goods=('orange','loaf','red'))
class northgale:
    # straight roofs first; the wind bends them one by one. The bell is cast cold, and the light is the last thing lit
    def armory(n):
        g=G('northgale','armory')
        with plot('northgale','armory'):
            if n==1:yardof(1,'coal',4,(5.2,),(4.0,));shed(5.4,3.4,3.1,1.9,-.6,2.0,'roof');box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1)
            if n==2:yardof(2,'coal',4,(5.2,6.4),(4.0,4.8));hut(-.8,2.6,7.0,4.6,3.6,4.2,0,'stone','roof');forge(-2.6,.2,.1,1.6,2.1);lamp((-2.6,-1.6,1.6),80);chimney(2.4,3.6,1.5,0,8.8);tools(2)
            if n==3:
                # the pit the bell is cast in
                yardof(3,'coal',4,(5,6,12.0),(4,5,7.6));lathe('stone',4.0,.6,[(4.4,-.1),(4.2,1.5),(3.6,1.6),(3.4,.6)],24);lathe('lava',4.0,.6,[(3.5,.75),(.1,.8)],20);lamp((4,-3.2,3.0),200);crane(9.4,3.6,10.4,5.8,PI+.4,'block',.4);blocks(9.0,-4.6,2);ingots(-1.0,-5.0,.3,1.2,3)
            if n==4:scaf(3.2,2.0,15.6,6.0,12.6,0,4.0);crane(3.2,2.0,5.4,5.6,-.5,'block',.3,12.8);logs(-6.0,-6.4,.1)
            if n==4:
                # cast, and waiting on the ground
                with at(8.6,-5.2,0,.62):lathe('bell',0,0,[(4.3,0),(4.35,.5),(3.7,1.6),(3.0,3.6),(2.7,5.6),(2.5,7.0),(1.6,8.0),(.6,8.4),(.6,9.2)],32)
        if n in(3,4):
            def sm():
                with plot('northgale','armory'):Z3.northgale.smithy()
            g(k=.95,fn=sm,drop=('gold',))
        if n==4:g(k=.95,keep=[[(0,0,1,11.4)]],drop=('gild','bell','fire','gold','roof'),minus=((-2,8.5,-3,7,2,60),(5,12,-7,-3,-1,4),(-11,-4.2,-1.2,6,-1,40)),lamps=.5)
        if n==5:
            g(k=.97,keep=[[(0,0,1,13.0)],[(0,0,-1,-13.0),(1,0,0,-3.9)],[(0,0,-1,-13.0),(-1,0,0,3.9),(0,0,1,16.2),(0,-1,0,-99)]],drop=('gild','fire','gold','lava'),own={'bell':FAR},turn={'bell':'iron'},minus=((-5,12,0,5,15.1,30,('trim','stone','beam','iron')),),lamps=.35)
            with plot('northgale','armory',.97):[box('trim',(3.2+q*6.0,2.0,12.9),(2.9,4.4,.5)) for q in(-1,1)];box('beam',(3.2,2.0,15.4),(14.6,1.0,.9));[box('beam',(3.2+q*6.0,2.0,13.3),(1.0,1.4,2.2)) for q in(-1,1)];[box('beam',(3.2+q*6.0,2.0,14.6),(1.2,1.6,1.0)) for q in(-1,1)]
    def barracks(n):
        g=G('northgale','barracks')
        with plot('northgale','barracks'):
            if n==1:yardof(1,'coal',6,(5.0,),(3.8,));tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            if n==2:yardof(2,'coal',6,(5.0,6.2),(3.8,4.6));hut(0,2.0,7.6,4.0,3.0,4.0,0,'stone','roof');men_(3);torch(4.6,-.6);rack(-4.6,-.6,.4,4,2.2)
            if n==4:scaf(0,1.0,7.4,5.6,12.0,0,3.8);logs(-9.0,-1.0,.1,3.4);blocks(9.6,-.6,2);crane(0,1,5.0,4.8,-.5,'block',.3,11.8)
        if n==3:
            with plot('northgale','barracks'):
                box('stone',(0,2.6,0),(14.4,6.0,6.0),0,.04);box('trim',(0,2.6,5.6),(14.8,6.4,.5));gable(0,2.6,14.4,6.0,6.0,5.4,0,.5);[box('stone',(u,-.5,0),(.9,1.0,5.4),0,.16) for u in(-6.6,-3.4,3.4,6.6)];[window(u,-.42,2.6,.55,2.2,-PI/2,'hearth') for u in(-5.0,5.0)]
                arch(0,-.5,0,2.4,4.2,1.0,3.8,5.6,ring='trim',glow=False);window(0,-1.06,.1,1.9,3.5,-PI/2,'black');window(0,-1.14,.1,1.2,2.6,-PI/2,'hearth',False);lamp((0,-2.8,3),60);Z3.northgale.turret(-8.4,1.0,1.6,8.4,6.6)
            g(k=.95,keep=[[(0,1,0,-2.2),(0,0,1,6)]],drop=('gold','fire'),lamps=0)
        if n==4:g(k=.96,keep=[[(1,0,0,7.4),(-1,0,0,7.4),(0,0,1,11.6)],[(-1,0,0,-7.4),(0,0,1,7.2)],[(1,0,0,-7.4),(0,0,1,10.4)]],drop=('gold','fire'),minus=((-7,-3.4,-.6,3.4,7.0,40),(3.4,7,-.6,3.4,7.0,40),(-14,-7.2,-4,10,8.0,40,('roof',)),(7.2,14,-4,10,5.0,40,('roof',)),(-7.6,7.6,-2,9,11.5,40)),lamps=.6)
        if n==5:g(k=.99,drop=('gold',),minus=((-12,-5,4.9,9,7.4,40,('roof',)),(-12,-7,4.9,9,-1,40),(7,14,4.9,9,-1,40),(-3.6,3.9,-2.6,4,11.5,40),(-4,7.6,-4,4,16.2,40)))
        if n==5:
            with plot('northgale','barracks',.99):pyramid(0,1.0,6.0,4.4,11.5,6.0)
    def stables(n):
        g=G('northgale','stables')
        with plot('northgale','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8,'thatch');horse(-.4,.4,-1.3,1.35,'mane');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.4,0,2.0,'roof','log','stone');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'bay'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==4:scaf(8.0,1.0,4.6,5.0,5.6,0,2.8);blocks(8.6,-4.4,2);crane(4.4,8.0,7.4,4.6,-.9,'block',.3)
        S=Z3.northgale.stables
        if n==3:g(k=.92,fn=lambda:S((0,1,2),(0,1,2)),drop=('gold','cloth'))
        if n==4:
            g(k=.96,fn=lambda:S(range(6),(0,1,2)),drop=('gold','cloth'))
        if n==5:g(k=.97,fn=lambda:S(range(6),(0,1,2,3,4)),drop=('gold',))
        if n>3:
            with plot('northgale','stables',.96):
                for k in range(3 if n<5 else 5,6):
                    a=math.radians(206-32.5*k);box('plank',(8.2*math.cos(a),-.2+6.4*math.sin(a),4.75),(4.4,3.8,.3),a+PI*1.5)
    def magetower(n):
        R=math.radians(-10);g=G('northgale','magetower',R)
        with plot('northgale','magetower',1,R):
            if n<3:rocks(0,.6,4.8 if n<2 else 5.4,3.6,14,.9,3,'stone');yard(poly(18,4.4 if n<2 else 4.8,3.2 if n<2 else 3.5),.5,'stone')
            if n==1:
                with at(0,0,0,1,.5):glowtent(-1.2,.4)
            if n==2:
                with at(0,0,0,1,.5):glowhut(-.2,.4,2.5,4.2,4.0)
            if n==3:Z3.northgale.cap(0,0,4.2,11.6,6.6,1.0,10)
            if n==4:scaf(0,0,9.0,9.0,18.4,0,4.0);deck(0,0,6.4,6.4,19.4);crane(0,0,6.0,5.0,-.5,'block',.35,19.4)
        if n==3:g(k=.95,keep=under(11.8),lamps=.4)
        if n==4:g(k=.97,keep=under(19.2),lamps=.4)
        if n==5:
            g(k=.97,keep=under(23.6),lamps=.4)
            with plot('northgale','magetower',.97,R):lathe('stone',0,0,[(3.1,23.4),(3.9,24.2),(3.9,24.8)],12);crenels(0,0,3.9,24.8,12,.5,.3);lathe('plank',0,0,[(3.7,24.8),(.1,24.85)],14)
    def market(n):
        for x,y,a in((-37.0,-44.6,0),(-29.6,-47.6,-.05),(-22.4,-50.8,-.08))[:n]:stall(x,y,T+a,1.0 if n<5 else 1.05,'log' if n<3 else 'dark','earth' if n<3 else 'coal','stone' if n>2 else 'earth',goods=('orange','loaf','red'))
# ---- levels 1 and 2 of any building: a shed and then a house, in the castle's own materials ----
B_=('stone','trim','roof','glow','black','ember','coal','fire','iron','hearth','cloth','gold','beam','leather')
def humble(D,R,n,ground_='earth',wall='stone',rm='roof',post='log',shed_='roof',coats=('bay','mane','cream'),rot=T,z=0):
    sd={'armory':4,'barracks':6,'stables':8,'magetower':9}[R]
    with plot(D,R,1,rot):
        with at(0,0,0,1,z):
            if R=='armory':
                yardof(n,ground_,sd,(5.2,6.4),(4.0,4.8))
                if n==1:shed(5.4,3.4,3.1,1.9,-.6,2.0,shed_,post);box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1)
                else:hut(-.8,2.6,7.0,4.6,3.5,3.4,0,wall,rm);forge(-2.6,.2,.1,1.6,2.1);lamp((-2.6,-1.6,1.6),80);chimney(2.4,3.6,1.5,0,8.6);tools(2)
            if R=='barracks':
                yardof(n,ground_ if ground_!='cobble' else 'sand',sd,(5.0,6.2),(3.8,4.6))
                if n==1:tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
                else:hut(0,2.0,7.6,4.0,3.0,3.4,0,wall,rm);men_(3);torch(4.6,-.6);rack(-4.6,-.6,.4,4,2.2)
            if R=='stables':
                yardof(n,'straw',sd,(5.0,6.2),(3.6,4.6))
                if n==1:shed(4.8,2.8,2.9,1.6,-.6,1.8,'thatch',post);horse(-.4,.4,-1.3,1.35,coats[0]);pen(4.4,3.2);hay(3.0,1.4,.3,.9)
                else:shed(7.8,3.6,3.4,2.3,0,2.0,shed_,post,wall);[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,coats[1]),(1.8,coats[2]))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if R=='magetower':
                yardof(n,ground_,sd,(4.2,4.6),(3.0,3.4))
                if n==1:glowtent(-1.4,.6)
                else:glowhut(-.4,.4,2.4,3.8,3.2,'cone',wall,rm)
def stalls(P,n,post=('log','timber'),floor=('earth','cobble'),curb=('earth','stone'),goods=('red','steel','loaf')):
    [stall(x,y,T+a,1.0 if n<5 else 1.05,post[n>2],floor[n>2],curb[n>2],goods=goods) for x,y,a in P[:n]]
class ashenbank:
    # the houses first, then the ring is laid, then the wheel; the hands and the faces come last
    def dial(n):
        if n<3:return
        g=lambda **q:great('ashenbank','armory',6,fn=Z3.ashenbank.dial,lamps=0,**q)
        M=('gold','hearth')
        if n==3:
            g(drop=M+('hammer','bronze','steel','coal'),keep=[[(0,0,1,.5)]],cut=((-60,60,-60,60,-5,-4),),own={'iron':[[(-.91,.41,0,23.5)]]},minus=((-60,60,-60,60,.55,60),))
            with at(*Z3.ashenbank.C):logs(-3.0,4.0,.3);blocks(5.0,-3.0,2,.3,'iron');crane(1.0,1.0,8.4,6.0,.6,'block',.4)
        if n==4:g(drop=M+('bronze',),minus=((-60,60,-60,60,1.9,60,),))
        if n==4:
            with at(*Z3.ashenbank.C):crane(-1.0,1.4,9.0,6.0,-.5,'block',.35,1.5);scaf(3.0,-2.0,4.0,4.0,3.6,.2)
        if n==5:g(drop=M,minus=((-60,60,-60,60,1.95,60,('gold','iron','hammer')),))
    def armory(n):
        g=G('ashenbank','armory');mid_=((-3.7,3.7,-2.2,1.8,10.55,40),(-3.7,3.7,-2.3,-.95,2.7,40,('hammer','black','steel','gold','coal')),(-8,-2.6,-2.2,-.72,6.6,12,('steel',)),(2.6,8,-2.2,-.72,6.6,12,('steel',)))
        if n<3:return humble('ashenbank','armory',n,'cobble')
        if n==3:
            g(k=.84,drop=('gold','bronze'),minus=mid_+((-9,9,3,8,12.9,40),(-9,9,4.2,7.6,9.0,40,('stone','trim','ember','iron','fire','coal')),),cut=((-3.1,3.1,-1.1,.7,6.0,40,('stone',)),))
            with plot('ashenbank','armory',.84):Z3.gear('hammer',6.8,-5.4,.1,2.4,.6,14,1,0,.15,6);logs(-6.0,-6.4,.1)
        if n==4:
            g(k=.92,drop=('gold','bronze'),minus=mid_+((2,9,4.2,7.6,9.0,40,('stone','trim','ember','iron','fire','coal')),),cut=((-3.1,3.1,-1.1,.7,8.4,40,('stone',)),),bare=('roof',),own={'roof':steps(None,-3.4,0)})
            with plot('ashenbank','armory',.92):scaf(0,-.4,6.8,3.4,8.8,0,3.0);crane(0,.4,6.2,5.0,-.5,'block',.3,8.8);scaf(5.8,5.4,3.6,3.4,11.0,0,3.6)
        if n==5:
            g(k=.95,drop=('gold','bronze'),minus=mid_+((2,9,4.2,7.6,9.0,40,('stone','trim','ember','iron','fire','coal')),))
            with plot('ashenbank','armory',.95):[box('stone',(-2.4+1.6*k,-.6,10.6),(.9,.8,.9)) for k in range(4)];lathe_y('black',0,-1.0,6.3,2.3,.15,26);hoop(0,-1.1,6.3,2.4,PI/2,0,'iron',.3,26);rod('steel',(0,-.9,6.3),(0,-2.2,6.3),.5,10);Z3.gear('hammer',7.6,-5.0,.1,3.0,.6,16,1,0,.15,6)
    def barracks(n):
        g=G('ashenbank','barracks')
        if n<3:return humble('ashenbank','barracks',n,'sand')
        if n==3:g(k=.86,drop=('gold','bell','canvas','cloth'),keep=[[(1,0,0,6.9),(-1,0,0,6.9)]],minus=((-4.4,4.4,-3,5,13.1,40),(-3,3,-2,-1.02,6.5,12.5)),cut=((-3.4,3.4,-1.3,3.3,8.2,13.5,('stone','iron')),))
        if n==4:
            g(k=.93,drop=('gold','bell','canvas','cloth','fire','ember'),keep=steps(7.0,-6.9,None,6.9,9.6),minus=((-4.4,4.4,-3,5,13.1,40),(-3,3,-2,-1.02,6.5,12.5)),cut=((-3.4,3.4,-1.3,3.3,11.4,13.5,('stone','iron')),))
            with plot('ashenbank','barracks',.93):scaf(0,1.0,7.0,5.4,12.0,0,3.6);crane(0,1,5.0,4.6,-.5,'block',.3,12.0);logs(-7.4,-6.4,.1);blocks(7.6,-6.0,2)
        if n==5:
            g(k=.96,drop=('gold','bell','canvas','cloth'),minus=((-4.4,4.4,-3,5,13.3,40),(-3,3,-2,-1.02,6.5,12.5),(-12,-6.6,0,6,11.9,40,('roof','iron')),(6.6,12,0,6,11.9,40,('roof','iron'))))
            with plot('ashenbank','barracks',.96):[box('stone',(-2.5+1.66*k,-1.0,13.6),(.9,.7,.9)) for k in range(4)]
    def stables(n):
        g=G('ashenbank','stables')
        if n<3:return humble('ashenbank','stables',n,'straw','stone',coats=('bay','mane','cream'))
        if n==3:
            g(k=.9,drop=('hammer','gold','steel'),minus=((-20,20,-1.2,-.1,-1,20),))
            with plot('ashenbank','stables',.9):
                box('stone',(0,2.4,0),(14.4,5.4,4.9));gable(0,2.4,14.4,5.4,4.9,3.2,0,.5);[window(u,-.36,.1,2.1,3.6,-PI/2,'black') for u in(-5.0,-1.7,1.7,5.0)]
        if n==4:
            g(k=.93,drop=('gold','steel'),own={'hammer':[[(1,0,0,1.6)]]},minus=((1.6,20,-1.2,-.1,-1,20),))
            with plot('ashenbank','stables',.93):scaf(4.8,2.2,6.4,6.4,6.6,0,3.2);crane(-9.6,5.6,10.4,6.6,.2,'block',.3);logs(7.0,-4.0,.1);deck(4.8,2.2,5.6,5.6,4.0)
        if n==5:
            g(k=.96,drop=('gold','steel'),own={'hammer':[[(1,0,0,3.5)]]},minus=((3.5,20,-1.2,-.1,-1,20,),(-2,2,-1.4,-.1,5.2,8)))
            with plot('ashenbank','stables',.96):box('stone',(3.4,2.3,0),(.5,5.9,7.4));box('black',(5.8,1.4,.1),(4.0,.2,3.6));shed(4.6,5.4,4.0,1.8,6.0,2.2,'roof','log','stone')
    def magetower(n):
        g=G('ashenbank','magetower')
        if n<3:return humble('ashenbank','magetower',n,'cobble')
        if n==3:
            g(k=.94,keep=under(9.9),drop=('gold','canvas','crystal'),lamps=.3)
            with plot('ashenbank','magetower',.94):box('stone',(0,0,2.0),(5.2,4.2,7.6));[window(u,-2.14,4.6,.9,2.4,-PI/2,'crystal') for u in(-1.1,1.1)];pyramid(0,0,7.4,6.4,9.9,4.6,.5)
        if n==4:
            g(k=.97,keep=under(16.5),drop=('gold','canvas','crystal'),lamps=.3)
            with plot('ashenbank','magetower',.97):scaf(0,0,8.4,7.4,16.4,0,4.0);deck(0,0,6.4,5.6,17.2);crane(0,0,6.0,5.0,-.5,'block',.35,17.2);gem(0,-.6,2.2,.9);lamp((0,-3,3.4),90,(.25,.6,1))
        if n==5:
            g(k=.97,keep=under(17.4),drop=('gold','canvas'),minus=((-3,3,-2,1,2.4,20,('crystal',)),),lamps=.3)
            with plot('ashenbank','magetower',.97):pyramid(0,0,7.6,6.6,17.2,5.4,.45);gem(0,-.6,2.2,1.1);lamp((0,-3,3.6),130,(.25,.6,1))
    def market(n):stalls(((-9.0,-77.0,0),(-1.6,-80.4,-.05),(-9.6,-86.0,.04)),n,('timber','iron'))
class redwater:
    # level ground first; then the water comes, a low swell, a wave that is not yet over, and the crest
    def swell(D,R,L_,W,h,seed,k):
        with plot(D,R,k):Z3.redwater.wave(L_,W,h,.1,seed,0)
    def rise(R,n,L_,W,h,lip,seed,k,drop=(),minus=(),fl=.3,**q):
        # the finished one with its crest no higher than fl, a share of the last
        c=Z3.redwater;c.LIP=fl
        try:great('redwater',R,6,k=k,drop=('gold','icicle')+tuple(drop),minus=tuple(m if len(m)>6 else tuple(m)+(B_,) for m in minus),**q)
        finally:c.LIP=1.3
    def armory(n):
        if n<3:return humble('redwater','armory',n,'snowy')
        a=(27,13,3.8,5.6,2)
        if n==3:
            redwater.rise('armory',3,*a,.84,minus=((-.8,2.4,1.4,5.1,3.9,60),(-7.4,-4.6,1.9,4.6,11.4,60),(-12,9,-3,8,12.2,60,('iron','log','timber','steel','dark','cloth','black','trim','ember','fire','hearth','beam','bronze','cream'))),fl=.02,lamps=.7)
        if n==4:
            redwater.rise('armory',4,*a,.92,minus=((-.8,2.4,1.4,5.1,3.9,60),),fl=.12,bare=('roof',),lamps=.8)
            with plot('redwater','armory',.92):scaf(.9,3.2,3.6,3.6,13.0,0,3.6);crane(8.8,1.0,9.0,5.0,PI-.5,'block',.3,3.4);logs(7.0,-9.0,.1)
        if n==5:redwater.rise('armory',5,*a,.96,minus=((-.8,2.4,1.4,5.1,3.9,60),),fl=.34,lamps=.9)
    def barracks(n):
        if n<3:return humble('redwater','barracks',n,'snowy')
        a=(29,13,4.4,6.2,5)
        if n==3:redwater.rise('barracks',3,*a,.84,drop=('cloth',),minus=((-14,-7.9,-1,4,3.4,60),(-15,-5,-4,6,14.6,60,('iron','log','timber','steel','dark','cloth','black','trim','ember','fire','hearth','beam','bronze','cream')),(-10,5,-3.5,2.2,10.4,60,('stone','trim')),(-14,12,-7.6,-6.3,2,4,('ice','steel','iron','cloth')),(-14,12,-3.9,-3.03,9.4,13,('steel','iron','cloth','ice'))),fl=.02)
        if n==4:
            redwater.rise('barracks',4,*a,.92,drop=('cloth',),minus=((-14,-7.9,-1,4,9.0,60),(-15,-5,-4,6,14.6,60,('iron','log','timber','steel','dark','cloth','black','trim','ember','fire','hearth','beam','bronze','cream')),(-14,12,-7.6,-6.3,2,4,('ice','steel','iron','cloth')),(-14,12,-3.9,-3.03,9.4,13,('steel','iron','cloth','ice'))),fl=.12,bare=('roof',))
            with plot('redwater','barracks',.92):scaf(-10.0,1.6,5.2,5.2,9.6,0,3.2);crane(9.0,1.4,9.0,5.4,PI-.5,'beam',.3,3.6);logs(6.4,-10.2,.1)
        if n==5:redwater.rise('barracks',5,*a,.96,minus=((-14,-7.9,-1,4,12.4,60),(-15,-5,-4,6,14.6,60,('iron','log','timber','steel','dark','cloth','black','trim','ember','fire','hearth','beam','bronze','cream')),(-14,12,-7.6,-6.3,2,4,('ice','steel','iron','cloth'))),fl=.34)
        if n==5:
            with plot('redwater','barracks',.96):rtower(-10.0,1.6,1.9,11.6,12.6,roof=None)
    def stables(n):
        if n<3:return humble('redwater','stables',n,'snowy','stone',coats=('white','white','cream'))
        a=(27,12,5.6,4.6,8)
        if n==3:
            redwater.rise('stables',3,*a,.84,minus=((-14,8,-2.4,5,5.2,60),(1.4,5,-7,-4,-1,6)),fl=.02)
            with plot('redwater','stables',.84):shed(12.0,4.6,2.6,2.0,-3.0,.6) if 0 else gable(-3.0,-4.9,12.4,3.6,5.2,1.8,0,.4)
        if n==4:
            redwater.rise('stables',4,*a,.92,minus=((-14,8,-2,5,8.2,60),),fl=.12)
            with plot('redwater','stables',.92):scaf(-3.0,1.0,14.0,6.6,9.6,0,3.2);crane(8.4,1.0,8.6,5.0,PI-.5,'beam',.3,5.0)
        if n==5:redwater.rise('stables',5,*a,.96,fl=.34,minus=((-11,-8.9,-3,5,8.2,60,('stone','trim')),(2.9,5,-3,5,8.2,60,('stone','trim'))))
    def magetower(n):
        if n<3:
            with plot('redwater','magetower'):
                foam(0,-.4,7.4,5.4,2,22);yard(poly(20,6.4,4.6),.24,'snowy')
            return humble('redwater','magetower',n,'snowy',z=.3)
        g=G('redwater','magetower')
        cut=((-20,40,-20,20,-9,-8.9),)
        if n==3:
            g(k=.86,keep=under(13.4),drop=('wave','gold','snowy','ice'),lamps=.4)
            with plot('redwater','magetower',.86):Z3.redwater.wave(19,11,5.2,.1,11,0);cone(-2.0,.6,3.2,13.2,4.8,18)
        if n==4:
            g(k=.92,keep=under(17.4),drop=('wave','gold','snowy','ice'),lamps=.4)
            with plot('redwater','magetower',.92):Z3.redwater.wave(19,11,5.2,3.6,11,0);scaf(-2.0,.6,6.6,6.6,17.0,0,3.8);deck(-2.0,.6,5.2,5.2,17.5);crane(-2.0,.6,5.4,4.6,-.5,'block',.35,17.5)
        if n==5:
            g(k=.95,keep=[[(1,0,0,2.4),(0,0,1,20.4)]],drop=('wave','gold','snowy','ice'),minus=((-9,9,-9,9,19.0,60,('crystal',)),),lamps=.4)
            with plot('redwater','magetower',.95):Z3.redwater.wave(19,11,5.2,6.4,11,1);gem(-2.0,.6,19.4,1.0);lamp((-2,-1.4,21),80,(.25,.6,1))
    def market(n):
        for x,y,a in((-32.0,-64.0,0),(-25.2,-67.6,-.1),(-31.4,-72.6,.08))[:n]:stall(x,y,T+a,1.0,'timber','snowy','snowy',goods=('red','ice','loaf')) if n<3 else Z3.breakwater.boat(x,y,T+a,0)
class gloamwatch:
    # houses on the grass first. Then they dig: an open pit, a hill over the first door, and the chimney last
    def armory(n):
        g=G('gloamwatch','armory');W=Z3.gloamwatch
        if n<3:return humble('gloamwatch','armory',n,'coal')
        ch=(-10,-3.2,1.4,8,2.4,60,('stone','trim','coal','hearth','ember','fire','flame'))
        if n==3:
            with plot('gloamwatch','armory',.9):
                yardof(3,'coal',4,(5,6,9.6),(4,5,6.6));W.mound(7.4,5.6,5.2,3,-2.6,2.4,-1.4);W.portal(-2.6,-2.0,3.2,3.8,2.0,'black',None);forge(-2.6,-2.58,.1,2.6,3.6);lamp((-2.6,-5.4,2.4),200);heap(6.8,1.6,2.6,'spoil',3);crane(5.0,-2.4,7.6,4.6,.9,'block',.35);tools(1);chimney(-.4,3.6,1.5,3.0,8.0)
        if n==4:
            g(k=.93,minus=(ch,(2.4,7.6,-8,-1.6,-1,7)),drop=('gold',),lamps=.6)
            with plot('gloamwatch','armory',.93):scaf(-6.6,4.6,5.4,5.4,12.0,0,3.2);lathe('stone',-6.6,4.6,[(3.0,2.6),(2.4,6.0),(2.1,10.0)],10);crane(6.4,-3.4,6.6,4.4,1.2,'block',.35)
        if n==5:
            g(k=.96,minus=((-10,-3.2,1.4,8,12.8,60),),drop=('gold','fire','flame'),lamps=.8)
            with plot('gloamwatch','armory',.96):lathe('stone',-6.6,4.6,[(2.1,10.0),(1.95,12.8),(2.4,13.4),(2.4,14.0)],10);lathe('coal',-6.6,4.6,[(1.9,14.0),(.1,14.05)],10);[ball('smoke',-6.2+.5*k,4.8,15.2+1.5*k,.8+.3*k,.8+.3*k,.6+.2*k,10) for k in range(3)]
    def barracks(n):
        g=G('gloamwatch','barracks');W=Z3.gloamwatch
        if n<3:return humble('gloamwatch','barracks',n,'coal')
        if n==3:
            with plot('gloamwatch','barracks',.9):
                yardof(3,'coal',6,(5,6,10.4),(4,5,6.6));W.mound(7.6,5.4,4.2,7,-2.0,2.4,-1.2);W.portal(-2.0,-1.8,2.8,3.3,1.8);lamp((-2.0,-4,2),50);heap(7.0,2.4,2.8,'spoil',5);heap(8.4,-.6,1.8,'spoil',6);men_(4,-4.6,2.6);rack(-8.2,-2.4,.4,4,2.3);logs(6.4,-3.0,.2)
        if n==4:
            g(k=.93,minus=((3.0,9,-3,3,1,8,('stone','hearth','trim','ember')),(-9,-3.0,-3,3,1,8,('stone','hearth','trim','ember'))),drop=('leaf','stem','hammer','bell','char'),lamps=.5,own={'turf':[[(1,0,0,4.6)]]})
            with plot('gloamwatch','barracks',.93):heap(8.6,2.4,3.2,'spoil',5);scaf(7.0,3.4,5.0,5.0,4.6,0,2.4);crane(9.6,-1.0,7.4,4.6,2.4,'beam',.35)
        if n==5:g(k=.96,minus=((3.0,9,-3,3,1,9,('stone','hearth','trim','ember')),(-9,-3.0,-3,3,1,9,('stone','hearth','trim','ember')),(-14,-8,0,3,0,9,('iron','hearth')),(8,14,0,3,0,9,('iron','hearth')),(-1,1,8,9,3,12,('iron','hearth'))),drop=('trim','leaf','stem','hammer','bell','char'),lamps=.6)
    def stables(n):
        g=G('gloamwatch','stables');W=Z3.gloamwatch
        if n<3:return humble('gloamwatch','stables',n,'straw','stone',coats=('mane','mane','bay'),shed_='thatch')
        if n==3:
            g(k=.9,drop=('turf','leaf','stem','trim','iron'),keep=[[(1,0,0,.4),(0,0,1,5.0)],[(-1,0,0,-.4),(0,0,1,.3)]],minus=((-.9,13,-9,9,.1,9,('mane','bay','coal','roan','leather','cloth','gold','cream','hearth')),(-13,13,1.2,9,2,12,('hearth',))),lamps=.3)
            with plot('gloamwatch','stables',.9):shed(10.6,4.4,4.6,2.2,-4.8,2.0,'thatch','log','stone');P=[(10.8*math.cos(t),-4.2+5.0*math.sin(t)) for t in np.linspace(-PI+.1,-.1,10)];[fence(p,q,1.3,'log') for p,q in zip(P,P[1:])];heap(7.0,1.2,2.4,'spoil',3)
        if n==4:
            g(k=.94,drop=('leaf','stem','trim'),own={'turf':[[(1,0,0,-1.0)]]},keep=[[(1,0,0,4.8)],[(-1,0,0,-4.8),(0,0,1,.3)]],minus=((3.3,13,-9,9,.1,9,('mane','bay','coal','roan','leather','cloth','gold','cream','hearth')),(-13,13,1.2,9,2,12,('hearth',))),lamps=.4)
            with plot('gloamwatch','stables',.94):scaf(7.0,.6,5.0,4.6,4.6,0,2.4);heap(3.4,3.4,2.8,'spoil',4);heap(6.6,4.6,2.0,'spoil',7)
        if n==5:
            g(k=.96,drop=('leaf','stem','trim'),own={'turf':[[(1,0,0,4.7)]]},keep=[[(1,0,0,4.8)],[(-1,0,0,-4.8),(0,0,1,.3)]],minus=((-12,-10,1,3,0,9,('hearth',)),(3.3,13,-9,9,.1,9,('mane','bay','coal','roan','leather','cloth','gold','cream','hearth')),(-1,1,7,8,2,12,('hearth',))),lamps=.6)
            with plot('gloamwatch','stables',.96):box('stone',(4.7,2.6,0),(.6,7.4,4.6));shed(5.2,4.6,4.0,1.8,7.6,1.4,'thatch','log','stone');horse(7.4,-1.8,-1.5,1.38,'mane')
    def magetower(n):
        g=G('gloamwatch','magetower');W=Z3.gloamwatch
        if n<3:return humble('gloamwatch','magetower',n,'coal')
        if n==3:
            with plot('gloamwatch','magetower',.94):W.mound(7.6,5.4,2.6,9,0,.4,-3.2);lathe('stone',0,0,[(3.4,1.4),(3.0,3.4),(2.8,5.6)],20);cone(0,0,3.5,5.6,4.0,18);W.portal(0,-3.6,1.9,2.5,1.4,'black','crystal');lamp((0,-6,2),50,(.25,.6,1));[window(2.9*math.cos(a),2.9*math.sin(a),3.6,.7,1.5,a,'crystal') for a in(-2.3,-.8)]
        if n==4:
            g(k=.95,keep=under(5.9),drop=('leaf',),minus=((-6.4,6.4,-6,6,5.2,30,('trim',)),),lamps=.4)
            with plot('gloamwatch','magetower',.95):crane(0,3.0,9.0,5.0,-.9,'beam',.3,3.4);scaf(0,0,9.4,8.4,6.6,0,3.0)
        if n==5:
            g(k=.97,keep=under(8.9),drop=('leaf',),minus=((-9,9,-9,9,7.6,60,('crystal',)),),lamps=.5)
            with plot('gloamwatch','magetower',.97):gem(0,0,4.0,1.3);lamp((0,-2.0,6),150,(.25,.6,1));[ball('trim',5.72*math.cos(a),5.24*math.sin(a),8.8,.86,.86,.55,10) for a in(PI*.25,PI*.75,PI*1.25,PI*1.75)]
    def market(n):stalls(((-21.0,-50.0,0),(-14.2,-53.0,-.06),(-20.4,-59.0,.05)),n,('log','dark'),('earth','coal'),goods=('orange','loaf','red'))
class vesperhold:
    # four plain houses round a patch of sand; the ring gets its seats, the houses get their arms, and the fists come last
    def ring(n):
        x,y=Z3.vesperhold.C;f=Z3.vesperhold.ring
        if n<3:
            with at(x,y,0,.84):
                patch(5.0+3.0*n,5.0+3.0*n,'sand',3,34)
                if n==2:P=[(11.4*math.cos(a),11.4*math.sin(a)) for a in np.linspace(.3,2*PI-.3,19)];[fence(p,q,1.2,'log') for p,q in zip(P,P[1:])];[dummy(u,0,w,1.4) for u,w in((-1.8,0),(1.8,PI))]
            return
        if n==3:
            f(1,fires=0,men=2,rings=0)
            with at(x,y,0,.84):[torch(15.6*math.cos(a),15.6*math.sin(a)) for a in(PI/4,3*PI/4,-PI/4,-3*PI/4)]
        if n==4:
            f(3,(1,),fires=0,men=3,rings=0)
            with at(x,y,0,.84):[torch(15.8*math.cos(a),15.8*math.sin(a),3.0) for a in(PI/4,-PI/4,-3*PI/4)];blocks(5.0,15.6,2,.2);crane(11.4,15.4,8.4,6.0,PI-.4,'block',.35)
        if n==5:
            f(2,fires=0,men=4,rings=0)
            with at(x,y,0,.84):[(lathe('stone',17.2*math.cos(a),17.2*math.sin(a),[(.9,-.1),(.6,.6),(.5,2.8)],8),flames(17.2*math.cos(a),17.2*math.sin(a),2.7,.55),lamp((17.2*math.cos(a),17.2*math.sin(a)-1,3.6),50)) for a in(PI/8+k*PI/4 for k in range(8))]
    def arms(D,R,x,y,hs,a,n,k,rows=()):
        # the two towers: at 4 in their poles, at 5 finished with flat heads
        with plot(D,R,k):
            for q,h in zip((-1,1),hs):
                if n==4:sqtower(q*x,y,a,0,h*.62,roof=0,band='bronze',win=False);scaf(q*x,y,a+1.6,a+1.6,h*.92,0,3.0)
                if n==5:sqtower(q*x,y,a,0,h*.8,roof=0,band='bronze',win=False);flames(q*x,y,h*.8+.3,.8);lamp((q*x,y-1.6,h*.8+1.4),70)
    def armory(n):
        g=G('vesperhold','armory');gone=((-14,-5.55,-4,1.4,-1,40),(5.55,14,-4,1.4,-1,40),(-14,14,-6,2.6,8.4,40,('bronze','gild')))
        if n<3:return humble('vesperhold','armory',n,'cobble',shed_='thatch')
        if n==3:g(k=.9,drop=('gold','gild'),keep=under(8.6),minus=gone+((-6,6,3,8,8.0,40),),lamps=.8)
        if n==3:
            with plot('vesperhold','armory',.9):gable(0,2.6,11.8,8.4,8.6,3.6,0,.3,'thatch')
        if n==4:g(k=.94,drop=('gold','gild'),minus=gone+((1.6,6,3.6,8,8.0,40),),bare=('roof',),own={'roof':steps(None,-1.0,0)},lamps=.9);vesperhold.arms('vesperhold','armory',7.4,-1.4,(8.6,10.4),3.4,4,.94)
        if n==5:g(k=.96,drop=('gold','gild'),minus=gone+((1.6,6,3.6,8,8.0,40),));vesperhold.arms('vesperhold','armory',7.4,-1.4,(8.6,10.4),3.4,5,.96)
    def barracks(n):
        g=G('vesperhold','barracks');gone=((-14,-6.0,-5,-.05,-1,40),(6.0,14,-5,-.05,-1,40))
        if n<3:return humble('vesperhold','barracks',n,'sand','timber','thatch')
        if n==3:
            g(k=.9,drop=('gold','gild'),keep=under(7.0),minus=((-14,-6.7,-5,1.4,-1,40),(6.7,14,-5,1.4,-1,40),(-14,14,-6,2.2,8.3,40,('bronze','gild'))))
            with plot('vesperhold','barracks',.9):gable(0,3.0,13.8,7.8,7.0,4.0,0,.3,'thatch')
        if n==4:
            g(k=.94,drop=('gold','gild'),keep=under(11.0),minus=((-14,-6.7,-5,1.4,-1,40),(6.7,14,-5,1.4,-1,40),(-14,14,-6,2.2,8.3,40,('bronze','gild')),(-4,4,0,6,9.9,40)));vesperhold.arms('vesperhold','barracks',8.0,-1.8,(10.6,8.4),3.6,4,.94)
            with plot('vesperhold','barracks',.94):scaf(0,3.0,8.4,5.8,13.0,0,4.3);crane(0,3.4,5.0,4.8,-.5,'block',.3,11.0)
        if n==5:g(k=.96,drop=('gold','gild'),minus=((-14,-6.7,-5,1.4,-1,40),(6.7,14,-5,1.4,-1,40),(-14,14,-6,2.2,8.3,40,('bronze','gild')),(-5,5,-1,7,13.9,40)));vesperhold.arms('vesperhold','barracks',8.0,-1.8,(10.6,8.4),3.6,5,.96)
        if n==5:
            with plot('vesperhold','barracks',.96):box('trim',(0,3.0,13.8),(8.2,5.6,.5));[box('stone',(-3.4+1.36*k,.5,14.3),(.8,.5,.8)) for k in range(6)]
    def stables(n):
        g=G('vesperhold','stables');gone=((-14,-7.9,-4,.9,.3,40),(7.9,14,-4,.9,.3,40),(-14,14,-6,2.6,6.3,40,('bronze','gild')))
        if n<3:return humble('vesperhold','stables',n,'straw',shed_='thatch')
        if n==3:g(k=.88,drop=('gold','gild'),turn={'roof':'thatch'},keep=[[(1,0,0,4.1)],[(-1,0,0,-4.1),(0,0,1,.3)]],minus=gone+((-14,-8.6,-4,3,.3,40),(2.6,12,-7,-3.0,.1,5,('bay','mane','roan','cream','coal','leather','cloth'))))
        if n==4:
            g(k=.94,drop=('gold','gild'),bare=('roof',),own={'roof':steps(None,0,0)},minus=gone);vesperhold.arms('vesperhold','stables',9.8,-1.0,(6.6,8.2),3.2,4,.94)
        if n==5:g(k=.96,drop=('gold','gild'),minus=gone);vesperhold.arms('vesperhold','stables',9.8,-1.0,(6.6,8.2),3.2,5,.96)
    def magetower(n):
        g=G('vesperhold','magetower')
        if n<3:return humble('vesperhold','magetower',n,'cobble','stone','thatch')
        if n==3:
            g(k=.92,keep=under(8.4),lamps=.4)
            with plot('vesperhold','magetower',.92):pyramid(0,0,7.4,6.8,8.4,4.4,.5,mat='thatch')
        if n==4:
            g(k=.96,keep=under(13.0),lamps=.4)
            with plot('vesperhold','magetower',.96):scaf(0,0,8.4,7.8,13.0,0,3.8);deck(0,0,6.0,5.4,13.2);crane(0,0,6.0,5.0,-.5,'block',.35,13.2)
        if n==5:
            g(k=.97,keep=under(16.6),drop=('gold','gild'),minus=((-2.4,2.4,-2.4,2.4,15.5,40,('bronze','crystal','gild')),),lamps=.4)
            with plot('vesperhold','magetower',.97):lathe('bronze',0,0,[(2.0,15.4),(1.6,16.4)],14);gem(0,0,16.4,1.1);lamp((0,-2,18),90,(.25,.6,1))
    def market(n):stalls(((42.0,-95.0,0),(49.0,-98.6,-.05),(42.0,-104.0,.04)),n,('log','timber'),goods=('orange','loaf','red'))
class marshgate:
    # round huts in the marsh; the pool is dug, its two towers go up, the domes close, and the moons come last
    def armory(n):
        g=G('marshgate','armory');gone=('silver','gold','fire','steam','pearl')
        if n<3:return humble('marshgate','armory',n,'cobble')
        if n==3:
            g(k=.86,keep=under(6.0),drop=gone,lamps=.8)
            with plot('marshgate','armory',.86):lathe('trim',0,2.4,[(6.8,5.6),(6.8,6.3)],36);cone(0,2.4,6.9,6.2,5.0,26);chimney(4.4,4.6,1.5,4,11.6)
        if n==4:
            g(k=.93,keep=under(8.4),drop=gone,own={'roof':[[(0,0,1,11.0)]]},bare=('roof',),lamps=.9)
            with plot('marshgate','armory',.93):scaf(0,2.4,11.0,11.0,12.0,7.6,4.0);crane(0,2.4,5.4,5.4,-.5,'block',.3,12.0)
        if n==5:
            g(k=.96,drop=gone,lamps=.9)
            with plot('marshgate','armory',.96):chimney(0,2.4,2.2,12.4,17.2)
    def barracks(n):
        g=G('marshgate','barracks');gone=('silver','pearl');tw=((-12,-6.6,.6,6,-1,60),(6.6,12,.6,6,-1,60));mid_=((-2.6,2.6,.6,5.2,7.9,60,('stone','trim')),)
        if n<3:return humble('marshgate','barracks',n,'sand')
        if n==3:
            g(k=.84,drop=gone,minus=tw+mid_+((-3.0,3.0,-2.2,.5,.5,60),))
            with plot('marshgate','barracks',.84):window(0,-.3,.1,2.4,4.0,-PI/2,'black');window(0,-.4,.1,1.7,3.2,-PI/2,'glow',False)
        if n==4:
            g(k=.92,drop=gone,own={'roof':steps(None,-1.0,0)},bare=('roof',),minus=mid_+((-12,-6.6,.6,6,7.0,60),(6.6,12,.6,6,5.0,60)))
            with plot('marshgate','barracks',.92):[scaf(q*8.6,3.0,4.8,4.8,10.0,0,3.4) for q in(-1,1)];crane(-3.0,3.0,5.0,5.0,-.5,'beam',.3,9.6)
        if n==5:g(k=.96,drop=gone,minus=mid_)
    def stables(n):
        g=G('marshgate','stables');gone=('silver','pearl','night')
        if n<3:return humble('marshgate','stables',n,'straw','stone',coats=('white','cream','white'))
        if n==3:
            g(k=.88,drop=gone,own={m:[[(1,0,0,-.1),(0,0,1,7.8)],[(-1,0,0,.1),(0,0,1,1.5)]] for m in('stone','trim')}|{'roof':[[(0,0,1,-9)]]},minus=((-.1,12,-1,9,.3,60),(0.4,3.6,-3.4,-.2,.3,8)))
            with plot('marshgate','stables',.88):[cone(u,2.6,3.1,7.6,3.0,20) for u in(-7.8,-2.6)];shed(9.6,4.6,4.4,3.0,5.2,2.2,'roof','timber','stone')
        if n==4:
            g(k=.94,drop=gone,keep=[[(1,0,0,-.1),(0,0,1,8.2)],[(-1,0,0,.1),(1,0,0,5.2),(0,0,1,5.4)],[(-1,0,0,-5.2),(0,0,1,3.2)]],own={'roof':[[(0,0,1,-9)]]})
            with plot('marshgate','stables',.94):scaf(-5.2,2.6,10.6,6.4,8.4,0,2.8);scaf(5.2,2.6,10.6,6.4,10.0,0,3.3);crane(-10.6,-1.4,9.6,6.0,.4,'block',.3)
        if n==5:g(k=.96,drop=gone,own={'roof':[[(0,0,1,-9)]]},minus=tuple((-10.5+5.2*k,-5.1+5.2*k,-1.5,7,8.75+.9*k,60) for k in range(4)))
        if n==5:
            with plot('marshgate','stables',.96):[lathe('trim',-7.8+5.2*k,2.6,[(2.95,8.6+.9*k),(2.6,8.9+.9*k),(.1,9.3+.9*k)],24) for k in range(4)]
    def magetower(n):
        g=G('marshgate','magetower');gone=('silver','pearl')
        if n<3:return humble('marshgate','magetower',n,'cobble')
        if n==3:
            g(k=.84,drop=gone+('crystal',),keep=[[(1,0,0,-5.9),(0,0,1,7.0)],[(-1,0,0,5.9),(0,0,1,1.6)]],own={'roof':[[(0,0,1,-9)]]},lamps=.2)
            with plot('marshgate','magetower',.84):cone(-8.2,1.6,2.3,7.0,4.2,18);window(-8.2-.9,-.02,3.6,.8,1.9,-PI/2,'crystal');lathe('moat',0,0,[(6.3,1.0),(.1,1.01)],36)
        if n==4:
            g(k=.92,drop=gone,own={'roof':[[(0,0,1,-9)]]},keep=[[(1,0,0,0),(0,0,1,10.4)],[(-1,0,0,0),(0,0,1,7.4)]],minus=((-3,3,-1,4,7,40,('crystal',)),),lamps=.35)
            with plot('marshgate','magetower',.92):scaf(-8.2,1.6,5.6,5.6,11.4,0,3.8);scaf(8.2,1.6,5.6,5.6,8.4,0,2.8);crane(8.2,1.6,5.6,5.4,PI-.4,'block',.3,8.4)
        if n==5:
            g(k=.96,drop=gone,minus=((-3,3,-1,4,7,40,('crystal',)),),lamps=.5)
            with plot('marshgate','magetower',.96):lathe('stone',0,0,[(1.5,1.0),(1.1,1.6),(.9,3.0),(1.3,3.4)],14);gem(0,0,3.5,1.2);lamp((0,-2,5.4),150,(.3,.62,1))
    def market(n):stalls(((2.0,-62.0,0),(-5.4,-59.0,.05),(1.4,-70.0,-.04)),n,('timber','trim'),('earth','floor'),('earth','trim'),goods=('red','ice','loaf'))
class pearlstrand:
    # plain houses by the sea first, then round halls with columns; the shells come last, and only then does the oyster open
    def armory(n):
        g=G('pearlstrand','armory');gone=('tide','pearl');shell_=('shell','lips');mouth=((.2,14,-8.6,8,-1,60,('black','trim','lava','hearth','ember','fire','stone','iron','steel','coal')),)
        if n<3:return humble('pearlstrand','armory',n,'cobble')
        if n==3:g(k=.86,drop=gone+shell_,minus=mouth+((-12,-9,3.4,7.4,9.0,60,('stone','trim','ember','fire','iron','black','coal','lava','hearth','steel')),(7,11,-7,-4,.0,60),),keep=[[(1,0,0,1.4)],[(-1,0,0,-1.4),(0,0,1,.3)]],lamps=.8)
        if n==4:
            g(k=.92,drop=gone+('lips',),own={'shell':[[(0,0,1,4.6)]]},minus=mouth,lamps=.9)
            with plot('pearlstrand','armory',.92):scaf(6.4,1.0,9.0,9.0,9.4,0,3.2);crane(-1.6,6.0,13.0,8.0,-.4,'block',.3)
        if n==5:
            g(k=.95,drop=gone,own={'shell':[[(0,0,1,7.4)]]})
            with plot('pearlstrand','armory',.95):deck(6.6,2.6,7.6,7.0,7.6);shed(6.6,2.6,7.0,6.0,10.0,1.4,'roof','timber') if 0 else gable(6.6,2.6,8.2,7.0,7.8,3.4,PI*.36,.3)
    def barracks(n):
        g=G('pearlstrand','barracks');gone=('shell','tide','lips')
        col=lambda *z:((-12,-8.3,-8,8,-1,60,('trim',)),(8.3,12,-8,8,-1,60,('trim',)),(-12,12,-8,-3.4,-1,60,('trim',)))
        if n<3:return humble('pearlstrand','barracks',n,'sand')
        if n==3:
            g(k=.82,drop=gone,minus=col())
            with plot('pearlstrand','barracks',.82):
                with at(0,2.6):V=[(1.12*8.0*math.cos(a),1.12*5.4*math.sin(a),7.0) for a in np.linspace(0,2*PI,29)[:-1]];add('roof',V+[(0,0,11.6)],[(k,(k+1)%28,28) for k in range(28)])
        if n==4:
            g(k=.92,drop=gone)
            with plot('pearlstrand','barracks',.92):scaf(0,2.0,15.0,8.6,9.6,7.4,2.4);crane(0,2.0,5.4,6.0,-.5,'beam',.3,9.8);logs(-8.6,-8.0,.2)
        if n==5:
            g(k=.95,drop=gone)
            with plot('pearlstrand','barracks',.95):
                with at(0,1.0):V=[(10.6*math.cos(a),8.6*math.sin(a),8.7) for a in np.linspace(0,2*PI,37)[:-1]]+[(7.0*math.cos(a),5.7*math.sin(a),10.6) for a in np.linspace(0,2*PI,37)[:-1]];add('roof',V+[(0,0,12.4)],[(k,(k+1)%36,36+(k+1)%36,36+k) for k in range(36)]+[(36+k,36+(k+1)%36,72) for k in range(36)]);ball('trim',0,0,12.5,.7,.7,.9,12)
    def stables(n):
        g=G('pearlstrand','stables');gone=('shell','tide','lips')
        if n<3:return humble('pearlstrand','stables',n,'straw','stone',coats=('white','bay','white'))
        if n==3:
            g(k=.88,drop=gone,minus=((-.2,12,-2.4,7,.3,60),))
            with plot('pearlstrand','stables',.88):gable(-5.4,3.0,10.6,5.0,4.4,2.6,0,.4);shed(9.6,4.6,4.0,2.8,5.2,2.2,'roof','timber','stone')
        if n==4:
            g(k=.94,drop=gone)
            with plot('pearlstrand','stables',.94):[scaf(q*5.4,3.0,10.4,5.8,6.6,0,3.2) for q in(-1,1)];crane(-9.0,3.0,5.4,5.0,-.5,'beam',.3,6.8)
        if n==5:
            g(k=.96,drop=gone)
            with plot('pearlstrand','stables',.96):[pyramid(-8.1+5.4*k,3.0,5.2,5.0,4.4,2.6,.35) for k in range(4)]
    def magetower(n):
        g=G('pearlstrand','magetower');gone=('shell','tide','lips','pearl');ball_=((-3,3,-5,2,12.6,40,('crystal',)),)
        if n<3:return humble('pearlstrand','magetower',n,'cobble')
        if n==3:
            g(k=.90,drop=gone,keep=under(6.6),minus=ball_,lamps=.15)
            with plot('pearlstrand','magetower',.90):cone(0,0,4.9,6.6,5.6,24)
        if n==4:
            g(k=.94,drop=gone,keep=under(11.6),minus=ball_,lamps=.15)
            with plot('pearlstrand','magetower',.94):scaf(0,0,9.0,9.0,12.0,4.0,4.0);deck(0,0,7.0,7.0,12.2);crane(0,0,6.0,5.6,-.5,'block',.3,12.2);gem(0,-1.6,12.4,.7)
        if n==5:
            g(k=.95,drop=gone,minus=ball_,lamps=.2)
            with plot('pearlstrand','magetower',.95):f=Z3.pearlstrand.scallop;f(0,0,14.6,6.9,-3.4,0,0,10,.90,deep=0);f(0,0,14.9,6.9,3.4,0,0,10,.90,deep=0,bands=99);lamp((0,-8,15),60,(.25,.6,1))
    def market(n):stalls(((36.0,-58.0,0),(43.4,-61.6,-.05),(36.4,-66.6,.04)),n,goods=('ice','red','loaf'))
class glenwatch:
    # barns on the hill; then towers, and a car on wheels that goes nowhere: the sun and its horses come last
    def armory(n):
        g=G('glenwatch','armory');lens=((-2,14,-5,9,17.0,60),(-2.6,6.4,1,5,8.4,60,('glow',)),(1,14,-5,9,15.2,60,('gold','gild','ice')));tw=((4.4,12,-.6,6,-1,60),)
        if n<3:return humble('glenwatch','armory',n,'cobble')
        if n==3:
            g(k=.86,drop=('gold','gild','ice'),keep=under(6.5),minus=lens+tw+((-7.0,-1.0,-.2,6,7.0,60),),lamps=.7)
            with plot('glenwatch','armory',.86):gable(-3.0,2.8,13.6,7.0,6.5,4.2,0,.3);chimney(-8.0,5.4,1.7,0,12.6)
        if n==4:
            g(k=.93,drop=('ice',),keep=[[(-1,0,0,-4.5),(0,0,1,9.6)],[(1,0,0,4.5)]],minus=lens+((-7.0,-1.0,-.2,6,7.0,60),),lamps=.8)
            with plot('glenwatch','armory',.93):scaf(7.4,2.8,6.4,6.4,11.4,0,3.8);crane(7.4,2.8,6.0,6.0,PI+.4,'block',.3,11.4);chimney(-8.0,5.0,1.7,6,13.0)
        if n==5:
            g(k=.96,drop=('ice',),minus=lens+((-7.0,-1.0,-1.5,6,8.9,60,('flame','fire','ember','hearth')),),lamps=.8)
            with plot('glenwatch','armory',.96):chimney(-8.0,5.0,1.7,6,13.4)
    def barracks(n):
        g=G('glenwatch','barracks');spears=((-16,-4.4,-1.4,1.1,6.0,60,('timber','sunny')),(4.4,16,-1.4,1.1,6.0,60,('timber','sunny')),(-5,5,-1.4,1.1,12.6,60));tw=((-12,-7.0,.4,6,-1,60),(7.0,12,.4,6,-1,60));front=((-4.4,4.4,-1.6,1.3,6.9,60),)
        if n<3:return humble('glenwatch','barracks',n,'sand')
        if n==3:g(k=.84,drop=('sunny','gold'),minus=spears+tw+front,own={'stone':[[(0,1,0,1.2),(0,0,1,5.8)],[(0,-1,0,-1.2)]]})
        if n==4:
            g(k=.92,drop=('sunny','gold'),minus=spears+((-5,5,-1.6,1.3,8.2,60),),own={'roof':steps(None,1.0,0),'stone':steps(-7.2,6.0,None,7.2,5.0)},bare=('roof',))
            with plot('glenwatch','barracks',.92):scaf(0,-.2,9.6,3.0,11.4,0,3.8);[scaf(q*9.2,2.4,4.4,4.4,8.8,0,3.0) for q in(-1,1)];crane(1.0,-.2,5.0,5.0,-.4,'block',.3,11.4)
        if n==5:g(k=.96,drop=('gold',),minus=spears+((-5,5,-1.6,1.3,8.8,60),(-12,-7,0,5,8.9,60,('sunny',)),(7,12,0,5,8.9,60,('sunny',))))
        if n==5:
            with plot('glenwatch','barracks',.96):[box('stone',(-3.3+1.65*k,.2,8.6),(1.0,1.6,1.2)) for k in range(5)];[cone(q*9.2,2.4,1.8,9.0,3.4,18) for q in(-1,1)]
    def stables(n):
        g=G('glenwatch','stables');team=((-2.6,26,-9,10,.5,60),(-16,40,-9,10,13.0,60));X,Y=-10.6,2.4;wheels=((-13.0,-2.2,-9,-1.5,.15,11,('gold','sunny','gild','plank')),(-13.0,-2.2,5.9,9,.15,11,('gold','sunny','gild','plank')))
        if n<3:return humble('glenwatch','stables',n,'straw','stone')
        yd={'sand':[[(0,0,1,-9)]]};yard_=lambda k:yard(poly(28,10.6,7.4,X+.4,-.4),.08,'sand')
        if n==3:
            g(k=.88,drop=('sunny','gold','gild','leather'),keep=[[(1,0,0,-6.4),(0,0,1,5.6)]],own=yd,minus=team+((-9.4,-2,-3,7,-1,8,('plank',)),))
            with plot('glenwatch','stables',.88):yard_(0);gable(X-1.9,Y,13.6,7.6,5.6,4.0,0,.3,'thatch');box('stone',(X+4.2,Y,0),(.5,7.2,5.6))
        if n==4:
            g(k=.94,drop=('sunny','gild','leather'),own={'roof':steps(None,X-3.0,0),'gold':[[(0,0,1,8.6)]]}|yd,bare=('roof',),minus=team+((-12,-2.4,-9,-1.9,5.2,60,('gold',)),))
            with plot('glenwatch','stables',.94):yard_(0);scaf(X+4.4,Y,6.0,8.0,10.0,0,3.4);crane(X+9.6,Y-1.0,10.0,7.0,2.6,'block',.35);logs(2.0,-4.6,.3)
        if n==5:
            g(k=.97,drop=('leather',),minus=team+((-14.6,-11.4,0,5,12.0,60),),own={'sunny':[[(0,0,1,8.6)]],'gold':[[(0,0,1,10.6)]]}|yd)
            with plot('glenwatch','stables',.97):yard_(0);rod('timber',(X+8.0,Y,1.6),(X+15.0,Y,.5),.36,8)
    def magetower(n):
        g=G('glenwatch','magetower');top=((-9,9,-5,5,17.6,60),)
        if n<3:return humble('glenwatch','magetower',n,'cobble')
        if n==3:
            g(k=.90,keep=under(7.4),drop=('sunny','gild'),minus=top,lamps=.12)
            with plot('glenwatch','magetower',.90):cone(0,0,4.0,7.4,5.2,22)
        if n==4:
            g(k=.95,keep=under(12.2),drop=('sunny',),minus=top,lamps=.12)
            with plot('glenwatch','magetower',.95):scaf(0,0,8.0,8.0,13.0,4.3,4.3);deck(0,0,6.0,6.0,13.2);crane(0,0,6.0,5.4,-.5,'block',.3,13.2)
        if n==5:
            g(k=.97,drop=('sunny',),keep=under(15.8),minus=top,lamps=.14)
            with plot('glenwatch','magetower',.97):crenels(0,0,3.7,15.6,11,.6,.34);gem(0,0,15.6,1.2);lamp((0,-3,17.6),130,(.3,.62,1))
    def market(n):stalls(((6.0,-50.0,0),(12.6,-54.0,-.05),(5.6,-59.0,.04)),n,goods=('orange','loaf','red'))
class copperhill:
    # log houses, and one cask; the hall gets its roof and the still its belly, and the horn, the shields and the crystal come last
    def armory(n):
        g=G('copperhill','armory');pour=((6,16,-3.4,7,1.35,9.6,('molten','hot')),);H_='oxhorn'
        if n<3:return humble('copperhill','armory',n,'cobble','timber',shed_='thatch')
        if n==3:
            g(k=.84,drop=('molten','oxhorn','char','rubbed'),minus=((6,16,-3,7,-.2,3,('stone','trim')),),keep=[[(1,0,0,4.4),(0,0,1,6.3)],[(-1,0,0,-4.4),(0,0,1,.3)]],lamps=.55)
            with plot('copperhill','armory',.84):gable(-4.6,3.0,18.6,8.6,6.1,4.6,0,.3,'thatch');chimney(1.4,5.6,1.8,0,13.0)
        if n==4:
            g(k=.92,drop=('molten','char'),own={'oxhorn':[[(-1,0,0,-3.4)]]},minus=((-22,3.0,-3,9,6.4,40,('rubbed',)),),lamps=.6)
            with plot('copperhill','armory',.92):[(rod('beam',(u,-1.0,6.0),(u,.6,10.4),.34,6),rod('beam',(u,7.0,6.0),(u,5.4,10.4),.34,6),rod('beam',(u,-.4,7.6),(u,6.4,7.6),.28,6)) for u in(-12.4,-8.0,-3.6,.6)];scaf(7.0,3.0,7.0,10.0,13.4,0,4.4);crane(-4.0,3.0,8.4,7.0,-.2,'beam',.35,6.2)
        if n==5:
            g(k=.96,drop=('molten','char'),own={'oxhorn':[[(-1,0,0,6.2)]]},minus=((-22,-5.8,-3,9,6.4,40,('rubbed',)),),lamps=.65)
            with plot('copperhill','armory',.96):
                with pose((-6.2,3.0,10.2),0,-90,0):lathe('plank',0,0,[(3.3,0),(.1,.05)],24);hoop(0,0,0,3.3,0,0,'beam',.3,26)
                chimney(-10.8,4.6,2.0,5.6,14.6)
    def barracks(n):
        g=G('copperhill','barracks');gone=((-12,12,-3.4,9,4.3,60,('red','oxhorn','cloth','rubbed','iron','bone')),(-14,14,0,6,10,60,('oxhorn',)))
        if n<3:return humble('copperhill','barracks',n,'sand','timber','thatch')
        if n==3:
            g(k=.82,drop=('rubbed',),minus=gone+((-12,12,-3,9,5.2,60,('roof','log','trim','gold')),))
            with plot('copperhill','barracks',.82):gable(0,2.8,17.0,8.0,5.2,5.4,0,.8,'thatch','log')
        if n==4:
            g(k=.92,minus=gone,own={'roof':steps(None,-2.0,0)},bare=('roof',))
            with plot('copperhill','barracks',.92):scaf(4.4,2.8,8.6,9.6,8.0,0,4.0);crane(8.8,-3.6,10.0,7.0,2.2,'beam',.35);logs(-7.6,-6.2,.1)
        if n==5:g(k=.96,minus=gone)
    def stables(n):
        g=G('copperhill','stables');up=((-9,9,-2,9,7.4,60),(4.6,10,-1,.2,-.5,8,('beam',)))
        if n<3:return humble('copperhill','stables',n,'straw','timber',shed_='thatch')
        if n==3:
            g(k=.88,minus=up+((-3.3,12,-1.8,9,.3,60),(-1.4,1.6,-3.6,-1,.1,6)),keep=[[(1,0,0,-3.3)],[(-1,0,0,3.3),(0,0,1,3.9)]])
            with plot('copperhill','stables',.88):shed(12.0,5.0,4.2,3.0,3.8,2.4,'thatch','log','timber')
        if n==4:
            g(k=.94,minus=up)
            with plot('copperhill','stables',.94):scaf(0,3.4,15.0,6.4,8.6,7.0,1.6);crane(8.6,5.4,13.0,8.6,2.9,'block',.3) if 0 else crane(0,3.4,6.0,5.4,-.4,'beam',.3,8.8)
        if n==5:
            g(k=.96,minus=up)
            with plot('copperhill','stables',.96):gable(0,3.0,11.0,7.0,7.4,3.0,0,.3,'thatch','plank')
    def magetower(n):
        g=G('copperhill','magetower');neck=((-3.4,9,-4,4,16.6,60),(4.5,9,-4,2,3,60),(3.4,9,-4,2,-1,2.6,('crystal','stone')))
        if n<3:return humble('copperhill','magetower',n,'cobble')
        if n==3:
            g(k=.90,keep=under(6.3),drop=('rubbed','bronze'),minus=neck,lamps=.14)
            with plot('copperhill','magetower',.90):cone(-1.0,0,5.0,6.2,5.0,22)
        if n==4:
            g(k=.95,keep=under(9.8),minus=neck,lamps=.14)
            with plot('copperhill','magetower',.95):scaf(-1.0,0,11.4,11.0,11.6,0,3.9);crane(-1.0,0,6.4,6.0,-.4,'block',.3,11.6)
        if n==5:
            g(k=.97,keep=under(15.9),minus=neck,lamps=.2)
            with plot('copperhill','magetower',.97):lathe('rubbed',-1.0,0,[(2.0,15.8),(1.7,17.6)],20);lathe('bronze',-1.0,0,[(2.3,17.4),(2.3,18.0),(.9,19.4),(.05,20.0)],20);gem(4.9,-2.6,.2,1.0);lamp((4.9,-4.6,2),60,(.3,.62,1))
    def market(n):stalls(((18.0,-60.0,0),(11.0,-63.0,.05),(18.4,-69.0,-.04)),n,('log','dark') if 0 else ('log','timber'),goods=('orange','loaf','red'))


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
            g(k=.94,drop=('timber','hammer','gold'),keep=[[(1,0,0,22.0)]],minus=((6,12,-9,8,13.9,60,('iron','stone','roof','trim','floor')),(-9.2,-5.2,6.4,10,10.4,60),(-18,-8.6,-6,-2.4,-1,12,('iron','steel'))))
            with plot('oakford','armory',.94):scaf(9.0,-1.4,5.0,13.2,13.0,0,3.4);crane(14.6,3.6,12.0,6.0,PI+.9,'block',.3);logs(-6.4,-6.4,.1);blocks(4.6,-6.6,2)
        if n==5:
            g(k=.98,drop=('gold','timber'),minus=((-18,-7.0,-6,-2.4,-1,12,('iron','beam','steel')),(-9.2,-5.2,6.4,10,3,60),(2.2,5.8,5.6,9.2,3,60),(6,12,-9,8,14.5,60,('roof',))))
            with plot('oakford','armory',.98):blocks(-9.6,-4.2,3,.1);[rod('leather',(-9.4,-1.4+q*.9,7.2),(-9.8+.6*q,-3.4,1.4),.12,4) for q in(-1,1)]
    def stables(n):
        g=G('oakford','stables')
        with plot('oakford','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8);horse(-.4,.4,-1.3,1.35,'bay');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.2,0,2.0,'roof','iron','stone');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'cream'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==3:gable(0,2.6,14.4,6.4,5.2,3.4,0,.5,'roof','timber');[rod('steel',(u,-.6,0),(u,-.6,5.3),.2,6) for u in(-6.8,6.8)]
            if n==4:scaf(-10.4,2.2,5.0,8.0,9.6,0,3.2);crane(10.6,6.0,13.6,5.0,PI+.6,'block',.3);logs(7.6,-4.6,.1,3.6)
        if n==3:g(k=.96,keep=under(5.3),drop=('gold','steel'),lamps=0,minus=((-20,-5.4,-14,-4,-1,3),(5.4,20,-14,-4,-1,3)),turn={})
        if n==4:g(k=.95,drop=('gold','hot','fire','ember'),lamps=0,minus=((-30,-9.55,-14,14,5.7,30,('anvil',)),(9.55,30,-14,14,5.7,30,('anvil',)),(-14,14,-14,-2.4,7.0,9.6,('glow','trim','stone'))))
        if n==5:g(k=.98,drop=('gold','hot','fire','ember'),lamps=0,minus=((9.55,30,-14,14,5.7,30,('anvil',)),))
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
        if n==5:g(k=.98,drop=('gold','cloth'),minus=((-12,-6.6,-9,-3,5.4,30),(6.6,12,-9,-3,5.4,30),(-3.2,3.2,-4,1.8,4.4,9.6,('steel','iron')),(6.6,12,2,9,13.6,30,('roof','iron')),(-12,-6.6,2,9,13.6,30,('roof','iron'))))
        if n==5:
            with plot('oakford','barracks',.98):[box('stone',(q*9.2,-6.0,5.3),(3.4,3.4,.5)) for q in(-1,1)];[brazier(q*9.2,-6.0,5.8,1.0) for q in(-1,1)]
    def magetower(n):
        g=G('oakford','magetower')
        with plot('oakford','magetower'):
            if n==5:[ball('hammer',s*3.42,0,19.9,.72,.72,.5,12) for s in(-1,1)]
            if n==1:yardof(1,'cobble',9,(4.2,),(3.0,));glowtent(-1.4,.6)
            if n==2:yardof(2,'cobble',9,(4.2,4.6),(3.0,3.4));box('stone',(0,.6,0),(4.2,4.0,4.2),0,.06);pyramid(0,.6,5.0,4.8,4.2,3.0);window(0,-1.5,.1,1.2,2.2,-PI/2,'crystal');[box('iron',(q*2.1,-1.4,0),(.4,.4,4.2)) for q in(-1,1)];lamp((0,-3,1.6),30,(.25,.6,1))
            if n==3:pyramid(0,0,6.6,6.6,7.4,4.2,.5)
            if n==4:scaf(0,0,7.8,7.8,12.0,0,3.6);crane(0,0,7.0,5.0,-.5,'beam',.35,13.6);deck(0,0,5.6,5.6,13.5)
        if n==3:g(k=.94,keep=under(7.4),drop=('gold',),lamps=.4)
        if n==4:g(k=.97,keep=under(13.0),drop=('gold',),lamps=.5)
        if n==5:g(k=1.0,keep=under(20.0),drop=('gold',),minus=((-9,9,-9,9,15,60,('crystal',)),),lamps=.4)
    def market(n):
        for x,y,a in((-34.0,-78.0,0),(-26.6,-81.4,-.05),(-34.6,-87.0,.04))[:n]:stall(x,y,T+a,1.0 if n<5 else 1.05,'timber' if n<3 else 'iron','earth' if n<3 else 'cobble','stone' if n>2 else 'earth',goods=('red','steel','loaf'))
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
            g(k=.98,drop=('gold','fire','coal','flame'),cut=((-3.2,1.4,-1,4,14.6,40),))
            with plot('breakwater','armory',.98):lathe('trim',-.6,1.6,[(1.62,14.3),(1.75,14.8),(.1,14.9)],16)
    def barracks(n):
        g=G('breakwater','barracks')
        with plot('breakwater','barracks'):
            if n==1:yardof(1,'snowy',6,(5.0,),(3.8,));tent(-1.8,1.6,1.8,4.4);men_(2,-1.8);torch(3.2,.8);rack(2.2,1.6,0,3,2.0)
            if n==2:yardof(2,'snowy',6,(5.0,6.2),(3.8,4.6));hut(0,2.0,7.6,4.0,3.0,3.4,0,'timber','roof');men_(3);torch(4.6,-.6);rack(-4.6,-.6,.4,4,2.2)
            if n==3:
                yardof(3,'snowy',6,(5,6,13.6),(4,5,7.0));breakwater.keel(24,9.0,0,9,4.0);scaf(-5.0,3.8,8.0,2.4,4.4,0,2.4);men_(4,-6.6,2.6,-2);rack(8.0,-5.6,-.3,4,2.3,'sword');logs(8.4,4.4,.1)
            if n==4:scaf(-3.6,.8,15.6,7.6,8.0,0,3.6);crane(8.0,0,9.4,5.6,-.5,'beam',.35,4.8)
        if n==4:g(k=.95,drop=('gold','cloth','icicle','silver'),bare=('roof',),own={'roof':steps(None,-5.0,0)},keep=[[(1,0,0,4.6)],[(-1,0,0,-4.6),(0,0,1,6.6)]],minus=((-12,6,-5.6,-4.4,3.2,5.6,('ice','steel','iron','trim')),(-20,20,-9,9,9.3,40,('stone','trim','beam','cloth'))),lamps=.5)
        if n==5:g(k=.98,drop=('gold',),minus=((2.0,12,-2.8,-.7,6,30),(-12,5.0,-6.4,-5.15,3.2,5.4,('ice','steel','iron','cloth','timber','wood'))))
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
        if n==4:g(k=.95,keep=[[(1,0,0,3.2)],[(-1,0,0,-3.2),(0,0,1,3.4)]],drop=('gold','cloth','canvas','icicle'),minus=((-12,5,-7,7,9.0,14,('ice','silver','snowy')),))
        if n==5:g(k=.98,drop=('gold',),cut=((-3.2,8,-7,7,9.2,20,('cloth','canvas','ice')),))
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
        if n==5:g(k=1.0,keep=under(21.4),drop=('gold','leather'),minus=((2,9,-3,-.25,5.2,20),(-9,9,-9,9,20.2,60,('crystal',))),lamps=.3)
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
        if n==5:g(k=.99,drop=('gild','leather'),minus=((-20,-5.0,-20,20,8.8,20),(-5,5,6.0,20,8.8,20)),cut=((-20,-4.7,-20,20,9.6,20,('beam','bronze')),))
    def stables(n):
        g=G('barleydale','stables')
        with plot('barleydale','stables'):
            if n==1:yardof(1,'straw',8,(5.0,),(3.6,));shed(4.8,2.8,2.9,1.6,-.6,1.8);horse(-.4,.4,-1.3,1.35,'bay');pen(4.4,3.2);hay(3.0,1.4,.3,.9)
            if n==2:yardof(2,'straw',8,(5.0,6.2),(3.6,4.6));shed(7.8,3.6,3.4,2.2,0,2.0,'thatch','log','stone');[horse(u,.6,-1.5,1.35,c) for u,c in((-1.8,'mane'),(1.8,'cream'))];pen(5.6,4.2);hay(-4.4,.6,.3,1.0)
            if n==3:shed(8.6,5.0,5.0,2.6,6.0,1.8,'thatch','log','stone');[horse(u,-.6,-1.5,1.38,c) for u,c in((4.0,'bay'),(7.6,'roan'))]
            if n==4:crane(8.6,3.0,9.4,6.0,PI-.5,'beam',.35);logs(7.0,-4.8,.1);scaf(6.6,1.6,7.6,6.0,7.0,0,3.4)
        if n==3:g(k=.94,keep=[[(1,0,0,.7)]],turn={'roof':'thatch'})
        if n==4:g(k=.97,keep=[[(1,0,0,3.0)],[(-1,0,0,-3.0),(0,0,1,.5)]],own={'roof':steps(None,-4.0,0),'trim':steps(None,-4.0,0)})
        if n==5:g(k=.99,turn={'roof':'thatch'},own={'roof':steps(None,4.4,0),'trim':steps(None,4.4,0)})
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
        if n==5:g(k=.98,drop=('gild','fire','gold','lava'),turn={'bell':'iron'},minus=((-5,12,0,5,15.1,30,('trim',)),),lamps=.35)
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
        if n==5:g(k=.98,fn=lambda:S(range(7),(0,1,2,3,4)),drop=('gold',))
        if n>3:
            with plot('northgale','stables',.96):
                for k in range(3 if n<5 else 5,6 if n<5 else 7):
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
            g(k=.99,keep=under(28.0),minus=((-9,9,-9,9,26.9,60,('crystal','trim','stone')),),lamps=.4)
            with plot('northgale','magetower',.99,R):[box('beam',(q*2.6,p*2.4,26.8),(.5,.5,4.4)) for q in(-1,1) for p in(-1,1)];cone(0,0,4.2,31.0,4.0,10);lathe('plank',0,0,[(4.3,26.9),(.1,26.95)],14)
    def market(n):
        for x,y,a in((-37.0,-44.6,0),(-29.6,-47.6,-.05),(-22.4,-50.8,-.08))[:n]:stall(x,y,T+a,1.0 if n<5 else 1.05,'log' if n<3 else 'dark','earth' if n<3 else 'coal','stone' if n>2 else 'earth',goods=('orange','loaf','red'))

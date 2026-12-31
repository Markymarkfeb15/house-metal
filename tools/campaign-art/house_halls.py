# The buildings round the castles, each house in its own style (HOUSE_HALLS.md).
# python house_halls.py house role level out-prefix [snow 0|1] [ppu] [samples] ; role: barracks, armory, stables, magetower, market
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from hall_kit import *
class metal:
    # House Metal: blue-grey stone strapped with iron, steep square caps, spiked battlements, bears.
    def look():style((.70,.78,.92),(.50,.55,.64),(.72,.76,.84))
    def barracks(L):
        a,b=5.6,6.0;ground(a,b);yard(rect(4.7,3.0,0,-2.5),.12,'sand')
        big=L>=5;w,d,z,h=(8.4,4.4,4.0,3.0) if L<3 else (9.4,4.6,4.4,3.4) if L<5 else (9.4,4.8,5.5,3.6);y=2.9
        ironhall(0,y,w,d,0,z,h,rows=2 if big else 1,nwin=4,cross=(0,3.4));f=y-d/2-1.27;door(0,f,.1,1.5,2.5);shield(0,f,z+.35,.92 if L<3 else 1.12,cross=1)
        for i in(-1,1):
            for k in range(1 if L<3 else 2):shield(i*(2.6+k*1.35),y-d/2-.10,1.15,.42,'cloth' if k==0 else 'steel')
        if L>=2:banner(-w/2+.9,y-d/2,z-.3,.9,2.2,off=.35);banner(w/2-.9,y-d/2,z-.3,.9,2.2,off=.35)
        if L>=3:sqtower(-4.4,4.5,(2.0,2.0,2.0,2.0,2.3,2.6)[L-1],0,z+(2.4 if L<5 else 3.4 if L<6 else 4.4),3.2 if L<6 else 4.0,band='iron',spikes=True,fl=True)
        # the drill yard
        for x,yy in((-2.7,-2.6),(2.5,-2.3),(-.1,-3.4),(3.6,-3.7),(-3.9,-4.0))[:(2,2,3,3,3,3)[L-1]]:dummy(x,yy,.15*x,1.05)
        rack(-3.9 if L<4 else -3.7,-.55,.0,4+(L>2));L>=2 and rack(3.7,-.55,0,4,2.2,'sword')
        if L<4:
            for p,q in(((-a+.3,-.4),(-a+.3,-b+.3)),((a-.3,-.4),(a-.3,-b+.3)),((-a+.3,-b+.3),(-1.3,-b+.3)),((1.3,-b+.3),(a-.3,-b+.3))):fence(p,q,1.15)
            for i in(-1,1):box('beam',(i*1.3,-b+.3,0),(.34,.34,2.6));L>=2 and box('cloth',(i*1.3,-b+.3,2.6),(.5,.5,.12))
        else:
            for p,q in(((-a+.5,.4),(-a+.5,-b+.5)),((a-.5,-b+.5),(a-.5,.4)),((-a+.5,-b+.5),(-1.4,-b+.5)),((1.4,-b+.5),(a-.5,-b+.5))):lowwall(p,q,1.5)
            for i in(-1,1):sqtower(i*(a-.6),-b+.6,1.3,0,2.7,2.0 if L>=5 else 0,band='iron',win=False,spikes=True,flare=.3)
            if L>=5:arch(0,-b+.5,0,1.9,2.3,.9,2.9,3.2,ring='iron',glow=False);[lathe('iron',x,-b+.2,[(.10,3.2),(.02,4.0)],5,False) for x in(-1.1,-.37,.37,1.1)]
            else:[box('stone',(i*1.4,-b+.5,0),(.7,.9,2.5)) or lathe('iron',i*1.4,-b+.5,[(.14,2.5),(.02,3.4)],5,False) for i in(-1,1)]
        if L==6:[bear(i*2.35,-b+.1,0,.55) for i in(-1,1)];brazier(-1.6,-1.2,0,.55);brazier(1.6,-1.2,0,.55)
    def armory(L):
        a,b=6.2,4.8;ground(a,b);w,d,z,h=(7.4,4.6,4.2,3.2) if L<3 else (8.0,4.8,4.6,3.4) if L<5 else (8.0,5.0,5.6,3.8);x,y=-.9,1.7
        ironhall(x,y,w,d,0,z,h,nwin=4 if L<5 else 4,cross=(-1.9,3.6));f=y-d/2-1.27;forge(x-1.9,f,.1,2.4,3.1);shield(x-1.9,f,z+.55,.72,'steel')
        forge(x+1.9,y-d/2-.2,.1,1.7,2.3)
        chimney(x+w/2-.6,y+1.0,1.9,0,z+(5.4,5.6,6.4,6.4,6.8,7.2)[L-1])
        if L>=4:chimney(x-w/2+.7,y+1.2,1.7,0,z+(0,0,0,5.0,5.6,6.2)[L-1])
        anvil(-.6,-2.9,.3,1.25);barrel(-5.2,-1.6,1.1);barrel(-4.4,-2.0,1.0);rack(-3.9,-3.9,.10,4,2.1,'sword')
        if L>=2:grindstone(1.6,-3.6,.5,1.2)
        if L>=3:ingots(4.4,-3.7,.1,1.05,2);ingots(3.0,-1.6,0,.9,2,'copper')
        if L>=2:box('stone',(4.5,1.0,0),(2.8,3.4,3.0));gable(4.5,1.0,2.8,3.4,3.0,2.0,0,.35);forge(4.5,-.74,.1,1.2,1.7);box('iron',(4.5,1.0,1.5),(2.95,3.55,.22))
        if L>=5:
            # the great furnace
            u,v=4.45,1.0;box('stone',(u,v,0),(3.5,3.9,1.2),0,.1);box('stone',(u,v,0),(3.3,3.7,7.6),0,.62);box('stone',(u,v,7.6),(2.7,3.0,.9));box('trim',(u,v,8.4),(2.95,3.25,.22))
            for q in(1.9,3.7,5.5,7.0):k=.62*q/7.6;box('iron',(u,v,q),(3.42-2*k,3.82-2*k,.34))
            box('ember',(u,v,8.6),(2.1,2.4,.06));flames(u,v,8.6,.66)
            window(u,v-1.86,.2,1.35,2.0,-PI/2,'lava');window(u,v-1.62,4.2,.42,1.1,-PI/2,'lava',False);window(u+1.62,v,.3,1.2,1.7,0,'lava');[window(u+1.36,v+q,4.2,.34,1.0,0,'lava',False) for q in(-.7,.7)]
            lamp((u,v-3,1.4),60)
            box('iron',(u,-2.2,.05),(.75,2.7,.35));box('lava',(u,-2.2,.28),(.45,2.7,.14));ingots(2.4,-3.9,.1,.9,2) 
        if L==6:
            for i in(-1,1):sqtower(x+i*(w/2-.1) if i<0 else x+w/2,y-d/2-.1,1.5,0,z+1.4,2.8,band='iron',win=False,spikes=True,flare=.3)
            # a trip hammer as big as a cart
            box('beam',(1.4,-2.0,0),(.4,.5,3.2));rod('timber',(-.5,-2.0,2.4),(2.5,-2.0,3.5),.2,6);box('iron',(-.6,-2.0,1.35),(.75,.75,1.2))
            flag(x-1.9,y-1.6,z+h,2.4,1.6,.9)
    def stables(L):
        a,b=6.0,4.7;ground(a,b,'earth');w,d,z,h=(7.6,3.8,3.3,2.9) if L<3 else (9.8,3.9,3.5,3.1) if L<5 else (9.8,4.2,4.1,3.5);x,y=(-1.6,2.2) if L<3 else (-.7,2.2)
        ironhall(x,y,w,d,0,z,h,nwin=1,ww=.01,wh=.01);n=3 if L<3 else 4;f=y-d/2
        for k in range(n):
            u=x+((k+.5)/n-.5)*w;window(u,f-.18,0,1.45,2.5,-PI/2,'black');box('timber',(u,f-.28,0),(1.35,.12,.95));box('iron',(u,f-.36,.45),(1.36,.06,.12))
            if k!=n//2:
                with at(u,f+.35,-PI/2-.25+.2*(k%3),1.0,-.15):
                    c=('bay','cream','roan','mane')[k%4];ball(c,.25,0,1.95,.40,.24,.40,10);ball(c,.50,0,2.35,.28,.20,.30,10);ball(c,.80,0,2.20,.27,.15,.17,10);ball('mane',1.0,0,2.12,.12,.12,.12,8);[spike(.42,i*.12,2.55,.34,.07,c,5) for i in(-1,1)];ball('mane',.30,0,2.45,.16,.10,.30,7)
        for k in range(n+1):box('stone',(x+(k/n-.5)*w,f-.2,0),(.42,.55,2.9))
        box('beam',(x,f-.55,2.75),(w+.4,1.2,.16));add('roof',[(x-w/2-.3,f-1.35,2.6),(x+w/2+.3,f-1.35,2.6),(x+w/2+.3,f+.1,3.35),(x-w/2-.3,f+.1,3.35)],[(0,1,2,3)],[[(0,0),(w,0),(w,1.6),(0,1.6)]])
        [box('beam',(x+(k/n-.5)*w,f-1.25,0),(.2,.2,2.65)) for k in range(n+1)]
        # the paddock
        g=.3;e=f-1.7;P=[((-a+g,e),(-a+g,-b+g)),((-a+g,-b+g),(a-g,-b+g)),((a-g,-b+g),(a-g,e))]
        if L<4:[fence(p,q,1.25,'timber') for p,q in P]
        else:
            [fence(p,q,1.35,'iron') for p,q in P];[(box('stone',(u,v,0),(.75,.75,1.9)),pyramid(u,v,.75,.75,1.9,.8,.12,False,'iron')) for u,v in((-a+g,-b+g),(a-g,-b+g),(0,-b+g),(-a+g,e),(a-g,e))]
        yard(rect(a-.6,1.7,0,-2.7),.11,'grass')
        horse((-.6,-2.3,-2.5,-2.7,-2.9,-3.1)[L-1],-2.6,.12,1.12,'bay',L>=4,armor=L>=5)
        if L>=2:horse(2.7 if L<5 else 3.0,-2.8,PI-.25,1.06,'cream',L>=5,down=L<5,armor=L>=6)
        hay(4.9 if L<3 else 5.0,1.4 if L<3 else -.9,.2);hay(4.6,.3 if L<3 else -1.9,-.1) if L<3 or L>4 else 0;hay(4.8,.9,.35,.9,.85) if L<3 else 0
        box('timber',(-4.8,-1.2,0),(1.9,.75,.62));box('moat',(-4.8,-1.2,.52),(1.65,.5,.12))
        if L>=3:hay(-5.0,-2.6,1.2,.9);
        if L>=4:
            # a roof turret with a horse for a weather vane
            u=x;box('stone',(u,y,z+h-1.5),(1.9,1.9,3.0));[window(u+i*.42,y-.95,z+h+.2,.4,1.0,-PI/2) for i in(-1,1)];window(u+.95,y,z+h+.2,.5,1.0,0);pyramid(u,y,1.9,1.9,z+h+1.5,2.3,.35,False);rod('iron',(u,y,z+h+3.6),(u,y,z+h+4.2),.09);horse(u,y,0,.6,'gold',z=z+h+3.9,mane='gold')
        if L>=5:sqtower(-4.9,3.2,2.0,0,z+(1.8 if L<6 else 2.6),3.2,band='iron',spikes=True,fl=True,ban=1.3)
        if L==6:
            # an iron war horse on a plinth at the gate
            box('stone',(0,-b+.2,0),(2.9,1.5,1.0),0,.1);box('iron',(0,-b+.2,1.0),(2.6,1.2,.16));horse(-.1,-b+.2,0,.92,'steel',z=1.1,mane='iron')
    def magetower(L):
        a,b=3.7,2.95;ground(a,b);x,y,s=(-.5 if L>1 else 0),.3,(3.3,3.3,3.5,3.7,3.9,4.1)[L-1];z=(7.6,8.2,9.0,9.6,10.2,10.8)[L-1]
        box('stone',(x,y,0),(s+1.1,min(s+1.1,5.4),1.3),0,.2);box('stone',(x,y,0),(s,s,z))
        for i in(-1,1):
            for j in(-1,1):box('iron',(x+i*s/2,y+j*s/2,0),(.52,.52,z-.9),0,.02)
        for q in(.30,.56,.80):box('iron',(x,y,z*q),(s+.24,s+.24,.36))
        box('stone',(x,y,z-1.0),(s+1.0,s+1.0,1.0));box('trim',(x,y,z-1.15),(s+1.15,s+1.15,.2));box('floor',(x,y,z),(s+.5,s+.5,.05));n=4
        for k in range(n):
            t=((k+.5)/n-.5)*(s+1.0)
            for q in(-1,1):
                for c,e in(((x+t,y+q*(s/2+.36),z),((s+1)/n*.55,.28,.6)),((x+q*(s/2+.36),y+t,z),(.28,(s+1)/n*.55,.6))):box('stone',c,e);k%3==0 and lathe('iron',c[0],c[1],[(.13,z+.6),(.02,z+1.5)],5,False)
        for q in range(2 if L<4 else 3):[window(x+u,y-s/2,z-3.4-q*2.7,.62,1.6,-PI/2,'crystal') for u in((0,) if L<3 else (-.75,.75))];window(x+s/2,y,z-3.4-q*2.7,.62,1.6,0,'crystal')
        door(x,y-s/2-.25,.1,1.35,2.3);[box('trim',(x,y-s/2-.6-q*.38,0),(1.9,.4,.45-q*.15)) for q in range(3)]
        # the crystal in its iron claws
        g=(1.0,1.1,1.2,1.3,1.4,1.55)[L-1];zz=z+(.7 if L<6 else 1.2);r=s*.36;gem(x,y,zz,g);lamp((x,y-1.6,zz+1.4*g),130,(.25,.6,1));lamp((x+1.6,y,zz+1.4*g),60,(.25,.6,1))
        for k in range(4):
            t=PI/4+PI/2*k;c,e=math.cos(t),math.sin(t);P=[(r*1.15,0),(r*1.45,.8*g),(r*1.30,1.7*g),(r*.72,2.35*g)]
            for p,q in zip(P,P[1:]):rod('iron',(x+p[0]*c,y+p[0]*e,z+p[1]),(x+q[0]*c,y+q[0]*e,z+q[1]),.15,5)
        if L>=2:
            box('stone',(2.35,.7,0),(2.3,2.8,2.9));box('iron',(2.35,.7,1.5),(2.45,2.95,.22));gable(2.35,.7,2.8,2.3,2.9,2.0,PI/2,.32);window(2.35,-.72,.8,.7,1.5,-PI/2,'crystal');window(3.5,.7,.9,.5,1.3,0,'crystal')
        if L>=3:banner(x,y-s/2,z-1.2,1.3,3.0 if L<5 else 3.6,off=.35);box('iron',(-3.0,-2.0,0),(.12,.12,1.6));gem(-3.0,-2.0,1.5,.30);gem(3.0,-2.1,1.5,.30);box('iron',(3.0,-2.1,0),(.12,.12,1.6))
        if L>=4:[(box('stone',(x+i*(s/2+.36),y+j*(s/2+.36),z-1.0),(.9,.9,2.0)),pyramid(x+i*(s/2+.36),y+j*(s/2+.36),.9,.9,z+1.0,2.1,.18)) for i in(-1,1) for j in(-1,1)]
        if L>=5:hoop(x,y,zz+1.4*g,1.5*g,.9,.4);hoop(x,y,zz+1.4*g,1.42*g,-.7,1.3,t=.08)
        if L==6:
            hoop(x,y,zz+1.4*g,1.62*g,.15,0,t=.08);box('stone',(2.35,.7,2.9),(2.0,2.0,3.0));[box('iron',(2.35+i*1,.7+j*1,2.9),(.3,.3,3.0)) for i in(-1,1) for j in(-1,1)];pyramid(2.35,.7,2.0,2.0,5.9,3.2,.35);window(2.35,-.3,4.0,.6,1.4,-PI/2,'crystal');window(3.35,.7,4.0,.6,1.4,0,'crystal')
            for q in(-1,1):window(x+q*.95,y-s/2,z-5.0,.01,.01,-PI/2)
    def market(L):
        # three kinds: 1 fruit, 2 bread and cheese, 3 cloth and arms. An iron-bound stall with a steep canopy in the owner's color.
        ground(3.1,2.5)
        for i in(-1,1):
            for j in(-1,1):box('stone',(i*2.5,.35+j*1.6,0),(.62,.62,1.1),0,.05);box('beam',(i*2.5,.35+j*1.6,1.1),(.30,.30,3.1));[box('iron',(i*2.5,.35+j*1.6,q),(.38,.38,.18)) for q in(1.6,3.6)]
        awning(5.2,3.4,4.1,1.9,y=.35)
        box('plank',(0,-.9,0),(4.6,1.1,1.25));box('timber',(0,-1.0,1.25),(5.0,1.5,.14));box('iron',(0,-1.47,.55),(4.7,.08,.16));box('timber',(0,1.5,0),(4.4,.8,2.2));box('timber',(0,1.35,2.9),(4.4,.6,.12));rg=np.random.default_rng(L)
        if L==1:
            for k,(c,u) in enumerate((('red',-1.8),('orange',-.6),('green',.6),('straw',1.8))):
                box('timber',(u,-1.0,1.38),(1.05,1.1,.22));[ball(c,u-.33+.33*(q%3),-1.36+.34*(q//3),1.72+.10*rg.random(),.19,.19,.19,7) for q in range(9)]
        elif L==2:
            for u in(-1.9,-1.1):[ball('loaf',u,-1.35+q*.36,1.55,.36,.17,.17,8) for q in range(3)]
            [lathe('gold' if q%2 else 'straw',.1+q*.85,-1.0,[(.36,1.38),(.38,1.5),(.38,1.68),(.34,1.75)],14) for q in range(2)];ball('loaf',2.0,-1.0,1.62,.42,.30,.26,8);[barrel(-1.4+q*1.2,1.4,.8,2.2) for q in range(3)]
        else:
            for k,(c,u) in enumerate((('cloth',-1.9),('red',-1.35),('green',-.8))):[rod(c,(u,-1.5,1.54+.30*q),(u,-.5,1.54+.30*q),.17,8) for q in range(2)]
            shield(.4,-.9,2.0,.46);shield(1.4,-.9,2.0,.46,'steel');lathe('steel',2.1,-1.0,[(.30,1.38),(.29,1.6),(.16,1.86),(.02,2.0)],10,False)
        crate(-2.3,-2.0,.75,.2);barrel(2.45,-1.95,.72);L!=2 and barrel(1.75,-2.05,.6)
if __name__=='__main__':
    D,R,L,OUT=sys.argv[1:5];S=int(sys.argv[5]) if len(sys.argv)>5 else 0;PPU=float(sys.argv[6]) if len(sys.argv)>6 else 16;SPP=int(sys.argv[7]) if len(sys.argv)>7 else 32
    h=globals()[D];h.look();getattr(h,R)(int(L));P=np.array([v for q in K.M.values() for v in q[0]]);print('SIZE',P.min(0).round(2),P.max(0).round(2));picture(OUT,PPU,SPP,S,float(os.environ.get('TURN',-24)))

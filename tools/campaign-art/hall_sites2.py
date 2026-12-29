# More places like the four in hall_sites.py, one castle to a class: the same scene, units and rules. Run them through hall_sites.py.
# Spread out on their own ground; some buildings are tied to the castle by a road made of the house's own stuff.
from hall_sites import *
import hall_sites as HS
HS.SMOOTH+=['scale','belly','smoke']
H.PLAIN.update({'scale':(.34,.055,.045,.55),'scaleb':(.23,.03,.03,.6),'belly':(.72,.42,.24,.7),'bone':(.80,.70,.52,.6),'shingle':(.30,.14,.07,.85),'fur':(.15,.135,.135,.9),'furb':(.50,.45,.39,.9),'slate':(.10,.115,.14,.45),'marble':(.84,.83,.80,.35),'basalt':(.055,.052,.060,.7),'crust':(.085,.070,.070,.95),'smoke':(.50,.47,.47,1)})
def tooth(x,y,z,h,r=.3,mat='bone',dx=0,dy=0):horn(mat,x,y,z,dx,dy,h,r,.4)
def patch(a,b,mat='earth',seed=1,n=30):
    # trampled ground under something big, with a ragged edge: its shadow falls here
    g=np.random.default_rng(seed);P=[(a*q*math.cos(t),b*q*math.sin(t)) for t,q in zip(np.linspace(0,2*PI,n+1)[:-1],.86+.2*g.random(n))];yard(P,.05,mat)
    for x,y in P[::2]:q=.25+.4*g.random();ball('stone' if g.random()>.5 else mat,x*.97,y*.97,.05,q,q*.8,q*.6,6)
def drift(x,y,a,b,h=1.0,seed=1):
    # snow pushed up where the body goes under
    g=np.random.default_rng(seed)
    for k in range(9):t=2*PI*k/9+g.random()*.4;q=.75+.3*g.random();ball('snowy',x+a*q*math.cos(t),y+b*q*math.sin(t),-.1,a*.42*q,b*.42*q,h*(.7+.6*g.random()),12)
class gullwatch:
    # Gullwatch, House Dragon: a brick smithy with a dragon for a furnace, its head out through the gable and the fire in its mouth. Round it stand brick halls with horned towers and spines on the ridge, like the castle's own.
    def look():style((1.12,.78,.62),(.92,.58,.44),(.98,.74,.60))
    def body(P,r,ridge=1,n=22):
        # scales in rows over a round body, a pale belly, and spines along the back
        tube('scale',P,r,n,.95);P=[np.array(p,float) for p in P];m=len(P);g=0
        for k in range(1,m-1):
            d=P[k+1]-P[k-1];d/=np.linalg.norm(d);u=np.cross(d,(0,0,1));u/=np.linalg.norm(u);v=np.cross(u,d);R=r[k]
            for j in range(7):
                a=PI*(.10+.80*(j+.5*(k%2))/6.5);q=u*math.cos(a)+v*math.sin(a);c=P[k]+q*R*.97;s=.30*R;t=np.cross(d,q)
                add('scaleb' if (j+k)%3 else 'scale',[tuple(c-t*s*.8),tuple(c+t*s*.8),tuple(c+d*s*1.25+q*.10*R),tuple(c+q*.20*R)],[(0,1,3),(1,2,3),(2,0,3)])
            if ridge and k%2==0:
                c=P[k]+v*R*.90;h=.95*R**.8;add('cloth',[tuple(c-d*h*.45),tuple(c+d*h*.45),tuple(c+v*h*1.15-d*h*.35),tuple(c+np.cross(d,v)*.16),tuple(c-np.cross(d,v)*.16)],[(0,3,2),(3,1,2),(1,4,2),(4,0,2)])
    def crown(x,y,r,z,h=3.4,n=6,fire=0):
        # a round tower's battlements, and horns that lean out and curl up over them
        crenels(x,y,r,z,max(10,int(r*7)),.42,.3);[horn('bronze',x+r*.92*math.cos(a),y+r*.92*math.sin(a),z-.5,.55*r*math.cos(a),.55*r*math.sin(a),h,.17*r+.05,1.0,10) for a in [.4+2*PI*k/n for k in range(n)]]
        if fire:lathe('bronze',x,y,[(.45*r,z),(.35*r,z+.6),(.72*r,z+1.4),(.78*r,z+1.7)],16);flames(x,y,z+1.4,fire);lamp((x,y-r-.6,z+2.6),70)
    def tower(x,y,r,h,fire=0,horns=3.2):
        lathe('stone',x,y,[(r*1.28,-.1),(r*1.08,h*.18),(r*.94,h*.5),(r*.94,h-1.7),(r*1.22,h-.6),(r*1.22,h)],26);[window(x+r*math.cos(a),y+r*math.sin(a),z,.62,1.7,a) for z in np.arange(2.6,h-3,4.2) for a in(-2.1,-1.2,-.3)];gullwatch.crown(x,y,r*1.22,h,horns,6,fire)
    def spines(p,q,z,n,h=1.9):
        # the row of bronze spines along a ridge
        p=np.array(p,float);q=np.array(q,float);d=(q-p)/np.linalg.norm(q-p)
        for t in np.linspace(.05,.95,n):m=p+(q-p)*t;add('bronze',[(m[0]-.6*d[0],m[1]-.6*d[1],z-.2),(m[0]+.6*d[0],m[1]+.6*d[1],z-.2),(m[0]-.35*d[0],m[1]-.35*d[1],z+h),(m[0]-.14*d[1],m[1]+.14*d[0],z-.2),(m[0]+.14*d[1],m[1]-.14*d[0],z-.2)],[(0,1,2),(4,1,2),(0,4,2),(1,3,2),(3,0,2)])
    def toothgate(x,y,w,h):
        # a door with teeth, like the castle's gate
        window(x,y-.04,.1,w,h,-PI/2,'black');window(x,y-.12,.1,w*.74,h*.80,-PI/2,'glow',False);lamp((x,y-2,h*.6),50)
        for k in range(5):t=(k-2)/2*.40*w;tooth(x+t,y-.22,h*(.99-.16*abs(k-2)**1.4/1.4),-.9-.25*(2-abs(k-2)),.20)
    def armory():
        # a brick smithy under a steep roof, and the dragon is its furnace: the head comes out through the front gable with the fire in its mouth
        with at(28.0,-25.0,math.radians(-34),1.06):
            hall(0,10.0,15.0,10.4,0,7.4,6.6,rot=PI/2,ww=.8,wh=2.6);gullwatch.spines((0,3.0),(0,17.2),13.8,9,2.3);box('trim',(0,2.4,7.1),(10.8,.5,.5))
            box('stone',(0,2.2,0),(10.4,1.2,8.6));add('stone',[(q*5.2,y,8.4) for y in(1.6,2.8) for q in(-1,1)]+[(0,1.6,15.2),(0,2.8,15.2)],[(0,1,4),(3,2,5),(0,4,5,2),(1,3,5,4)]);[horn('bronze',q*5.0,2.0,8.6,q*1.5,-.3,3.6,.42,.9,10) for q in(-1,1)];horn('bronze',0,2.0,14.8,0,-1.0,3.2,.42,.6,10)
            hoop(0,1.45,5.4,3.9,PI/2,0,'bronze',.42,34);lathe_y('coal',0,1.7,5.4,3.8,.3,30)
            gullwatch.tower(-6.3,3.0,1.75,11.0,1.0,2.8);gullwatch.tower(6.3,3.0,1.75,9.0,.8,2.6)
            chimney(1.6,12.4,2.6,6,19.5);chimney(-2.2,15.0,2.0,6,16.0)
            # a low wing with two more hearths on the seen side
            box('stone',(7.4,12.4,0),(4.6,7.4,4.2));gable(7.4,12.4,4.6,7.4,4.2,2.4,0,.4);forge(9.75,10.6,.1,2.0,2.7,0);forge(9.75,14.0,.1,2.0,2.7,0);lamp((12.4,12,2.4),90)
            with at(0,.6,0,.86,.3):
                    m='scale';up=spl([(0,3.4,5.0),(0,.2,6.4),(0,-3.4,6.9),(0,-7.4,7.3),(0,-9.4,6.9)],5);n=len(up);tube(m,up,[3.1-.2*t if t<.35 else 3.0-2.0*(t-.35)/.65 for t in np.linspace(0,1,n)],22,.72)
                    lo=spl([(0,3.2,2.4),(0,-1,1.35),(0,-5.5,1.15),(0,-9.0,1.55)],6);tube(m,lo,[2.7-1.55*t for t in np.linspace(0,1,len(lo))],20,.55)
                    ball('coal',0,-1.6,3.6,2.35,3.4,1.9,20);ball('lava',0,-3.0,2.25,1.75,4.6,.62,20);ball('fire',0,-2.4,2.75,1.15,3.6,.42,16);ball('lava',0,.2,3.8,2.0,1.2,1.7,18);ball('fire',0,-.9,3.6,1.1,.6,1.0,14);lamp((0,-6.0,4.1),520);lamp((0,-10.5,3.2),220)
                    for s in(-1,1):
                        for k in range(6):t=k/5;y=-2.6-6.0*t;w=2.25-1.25*t;tooth(s*w,y,5.75+.22*t,-(1.25-.35*t if k!=4 else 1.9),.30);tooth(s*w*.92,y+.5,1.85,1.05-.25*t if k!=5 else 1.6,.27)
                        ball('coal',s*1.95,-1.6,8.3,.85,.75,.62,14);ball('fire',s*2.15,-1.95,8.35,.62,.55,.42,14);lamp((s*3.0,-3.8,8.8),40);tube('scaleb',spl([(s*.9,-3.0,8.6),(s*1.9,-2.2,9.35),(s*2.8,-.6,9.3),(s*3.0,.8,8.6)],4),.52,10)
                        horn('bone',s*1.7,-.2,8.8,s*2.6,-.4,6.4,.85,.8,12);horn('bone',s*2.6,-.2,7.2,s*3.2,-.6,2.6,.56,.7,10);horn('bone',s*2.5,.4,4.4,s*1.8,2.6,-.8,.45,.5,8)
                        ball('scaleb',s*.72,-8.9,8.0,.55,.6,.42,10);ball('ember',s*.74,-9.35,8.15,.26,.25,.2,8)
                        for k in range(3):ball('smoke',s*(.8+.35*k),-9.9-.2*k,9.0+1.0*k,.22+.10*k,.22+.10*k,.20+.09*k,10)
                    for k in range(1,5):c=(0,2.4-2.2*k,8.9-.25*abs(k-1));add('cloth',[(0,c[1]+.9,c[2]-.5),(0,c[1]-.7,c[2]-.5),(0,c[1]+1.0,c[2]+1.5-.18*k),(.18,c[1],c[2]-.4),(-.18,c[1],c[2]-.4)],[(0,3,2),(3,1,2),(1,4,2),(4,0,2)])
            yard(poly(22,9.4,5.6,0,-6.4),.10,'cobble');anvil(-4.0,-8.6,.3,1.6);anvil(3.4,-9.2,-.3,1.6);rack(-7.0,-5.4,.5,4,2.4,'sword');barrel(6.6,-6.0,1.2);barrel(7.8,-5.0,1.1);ingots(6.4,-8.0,.3,1.2,3)
    def barracks():
        # a brick drill hall between two horned towers, spines on its ridge, and a gate with teeth
        with at(-33.0,-11.0,T,1.0):
            hall(0,3.6,15.6,6.6,0,6.4,5.4,butt=True,ww=.62,wh=2.3);gullwatch.spines((-7.4,3.6),(7.4,3.6),11.6,9,2.1)
            box('stone',(0,.6,0),(5.4,2.6,6.6));gable(0,.6,2.6,5.4,6.6,3.6,PI/2,.4);gullwatch.toothgate(0,-.72,2.6,4.0);shield(0,-.9,6.4,.95,cross=1);[horn('bronze',q*2.6,-.6,6.4,q*1.3,-.1,3.4,.36,1.0,10) for q in(-1,1)]
            gullwatch.tower(-8.6,1.4,2.0,9.6,.9);gullwatch.tower(8.6,1.4,2.0,12.4,.9)
            with at(0,-6.0):
                ground(9.8,4.4,'sand');[dummy(u,v,.1*u,1.35) for u,v in((-6.4,-.4),(-2.2,-1.8),(2.2,-.4),(6.4,-1.7))];rack(-8.0,2.8,.3,5,2.4);rack(8.0,2.8,-.3,5,2.4,'sword')
                for u in(-9.4,9.4):box('beam',(u,-4.0,0),(.4,.4,3.0));flames(u,-4.0,3.0,.5);lamp((u,-4.6,3.6),40)
    def stables():
        # stalls behind brick arches, in two wings that meet at a round tower
        with at(-24.0,-53.0,T,1.0):
            ground(10.6,6.4,'straw')
            for x,y,w,rot,n in((-.6,5.6,17.6,0,6),(-8.6,-.2,10.6,PI/2,4)):
                with at(x,y,rot):
                    box('stone',(0,1.2,0),(w,2.4,4.4));box('black',(0,-.4,0),(w-.6,1.6,3.9));gable(0,.2,w,4.8,4.6,3.4,0,.4);gullwatch.spines((-w/2+.6,.2),(w/2-.6,.2),7.9,n+1,1.5);box('stone',(0,-1.8,3.5),(w,.7,1.2))
                    for k in range(n+1):lathe('stone',-w/2+.4+k*(w-.8)/n,-1.8,[(.5,0),(.36,.6),(.34,3.0),(.55,3.6)],12)
            gullwatch.tower(-9.2,5.6,2.3,9.4,0,2.8);cone(-9.2,5.6,2.3,9.4,5.4)
            [horse(u,v,a,1.45,c,cl) for u,v,a,c,cl in((-4.4,2.4,-1.5,'mane',1),(-.8,2.6,-1.6,'bay',0),(2.8,2.4,-1.4,'roan',1),(6.4,2.6,-1.7,'cream',0),(-1.8,-3.0,.2,'cream',1),(5.4,-3.4,PI-.3,'mane',0),(-6.4,-2.2,.2,'bay',0))];fence((-5.6,-6.2),(10.4,-6.2),1.3);fence((10.4,-6.2),(10.4,3.0),1.3);hay(8.6,-.6,.3,1.3);hay(.8,-5.0,.2,1.2)
    def magetower():
        # the castle's horned tower again, slimmer: its horns close round the crystal
        with at(37.0,25.0,T,1.14):
            lathe('stone',0,0,[(5.0,-.1),(4.7,1.2),(4.0,1.6)],28);lathe('stone',0,0,[(3.5,1.4),(2.7,6.0),(2.35,12),(2.2,17.4),(3.1,19.0),(3.1,19.8)],30)
            for q,(z,r) in enumerate(((4.4,3.05),(8.4,2.62),(12.4,2.36),(16.0,2.24))):hoop(0,0,z,r+.1,0,0,'bronze',.2,26);q and [window(r*math.cos(a),r*math.sin(a),z-2.7,.62,1.9,a,'crystal') for a in(-2.2,-1.4,-.5)]
            crenels(0,0,3.1,19.8,14,.5,.3)
            for k in range(6):a=.35+2*PI*k/6;c,d=math.cos(a),math.sin(a);tube('bronze',spl([(2.9*c,2.9*d,18.6),(4.3*c,4.3*d,21.4),(4.0*c,4.0*d,24.8),(2.0*c,2.0*d,27.6),(1.5*c,1.5*d,29.2)],4),[.52-.030*j for j in range(17)],9)
            lathe('bronze',0,0,[(1.2,19.8),(.8,20.6),(1.6,21.6)],16);gem(0,0,21.7,1.75);lamp((0,-4.6,24),360,(.25,.6,1));lamp((4,-1,22),100,(.25,.6,1))
            gullwatch.toothgate(0,-3.5,2.0,3.4);window(0,-3.7,.1,1.3,2.4,-PI/2,'crystal',False);gullwatch.tower(3.9,-1.6,1.25,8.6,0,2.0);cone(3.9,-1.6,1.3,8.6,3.6);rocks(-.4,-.6,6.4,4.4,9,1.0,4,'stone')
    def market():
        with at(8.0,-2.0,0,1):
            for k,(x,y,a) in enumerate(((-8.4,-47.0,-.12),(-.2,-49.6,-.16),(8.2,-52.8,-.2))):
                with at(x,y,a,1.05):
                    ground(3.0,2.4,'cobble');[rod('bone',(i*2.6,j*1.6,0),(i*2.3,j*1.3,4.6),.2,6) for i in(-1,1) for j in(-1,1)];awning(4.8,2.8,4.4,1.8,n=9);box('plank',(0,-1.2,0),(4.6,1.0,1.5));[ball(('red','orange','green')[(q+k)%3],-1.9+.55*q,-1.2,1.75,.28,.28,.28,8) for q in range(8)];barrel(2.5,.8,1.1)
    def brickway(P,n,w=4.2):
        # the castle's own brick, bronze studs along the curb, and here and there a scale somebody picked up and set in the paving
        street(P,w,('stone','stone','cobble'),edge=lambda x,y,a,j,q:(box('trim',(x,y,-.05),(.94,.5,.42),a),j%7==3 and lathe('bronze',x,y,[(.24,.3),(.20,.7),(.02,1.0)],8)),lamp_=lambda x,y,a:(lathe('bronze',x,y,[(.5,0),(.24,.5),(.2,3.0),(.6,3.6),(.65,3.9)],10),flames(x,y,3.6,.5),lamp((x,y-.6,4.4),36)),seed=n)
        def one(x,y,a,j):
            if j%4==2:c,d=x+.8*(j%3-1),y+.5*(j%2);V=[(c+r*math.cos(a+b),d+r*math.sin(a+b),z) for r,b,z in((1.0,0,.26),(.72,.9,.24),(.66,2.2,.2),(.66,-2.2,.2),(.72,-.9,.24))]+[(c,d,.38)];add('scale',V,[(k,(k+1)%5,5) for k in range(5)])
        lay(P,2.2,one)
    def road_armory():gullwatch.brickway([(0,-3),(-1.5,-12),(1.0,-20),(8,-25.6),(13,-28.6),(17.4,-30.4)],2)
    def road_barracks():gullwatch.brickway([(0,-3),(-1.5,-12),(-4.6,-18.6),(-11,-21),(-17,-20.6),(-24.4,-19.4)],3)
class southwatch:
    # Southwatch, House Wolf: the mage tower is a giant sitting wolf built of stone blocks, howling at the crystal. The rest are log halls with steep shingle roofs and crossed gable boards, like the king's hall.
    def look():style((1.0,.86,.70),(.70,.50,.34),(.86,.74,.60))
    def head(s=1,mouth=0,tilt=0):
        # faces +x; blocks of stone, cut to the shape
        m='wolf';A=[(-1.6,2.3,2.2),(1.0,2.35,2.35),(2.7,1.25,1.35),(5.7,.72,.82)]
        V=[];z0=(0,.2,.1,.0)
        for (x,w,h),z in zip(A,z0):V+=[(x,-w,z-h*.55),(x,w,z-h*.55),(x,w*1.02,z+h*.35),(x,w*.50,z+h),(x,-w*.50,z+h),(x,-w*1.02,z+h*.35)]
        add(m,V,[(q*6+k,q*6+(k+1)%6,q*6+6+(k+1)%6,q*6+6+k) for q in range(3) for k in range(6)]+[tuple(range(5,-1,-1)),tuple(range(18,24))])
        box('coal',(5.8,0,.30),(.8,1.05,.70),0,.1);box('wolfb',(4.2,0,-.62),(3.2,2.0,.5),0,.1)
        for q in(-1,1):ball('wolfb',.5,q*1.75,-.7,1.4,.75,1.1,8);box('wolfb',(3.0,q*.55,1.15),(1.7,.6,.35),-q*.1)
        d=1.5 if mouth else .55;J=[(1.0,1.5,-.9),(3.2,1.05,-1.0-d*.4),(6.0,.62,-.75-d)];V=[]
        for x,w,z in J:V+=[(x,-w,z-.55),(x,w,z-.55),(x,w,z+.15),(x,-w,z+.15)]
        add('wolfb',V,[(q*4+k,q*4+(k+1)%4,q*4+4+(k+1)%4,q*4+4+k) for q in range(2) for k in range(4)]+[(3,2,1,0),(8,9,10,11)])
        for q in(-1,1):
            add('wolf',[(-.2,q*1.0,2.2),(-1.5,q*2.4,1.9),(-1.2,q*2.1,6.1),(-1.7,q*1.1,2.0)],[(0,1,2),(1,3,2),(3,0,2),(2,1,0),(2,3,1),(2,0,3)]);add('red',[(-.35,q*1.25,2.35),(-1.15,q*2.15,2.15),(-1.08,q*2.05,5.1)],[(0,1,2),(2,1,0)])
            ball('coal',2.0,q*1.62,1.25,.55,.35,.42,10);ball('fire',2.12,q*1.74,1.28,.40,.25,.30,10);box('wolfb',(1.7,q*1.45,1.62),(1.9,.5,.34),-q*.25)
            for k in range(5):tooth(2.6+.75*k,q*(1.12-.10*k),-.35,-(.75 if k!=4 else 1.2),.17);mouth and tooth(2.9+.7*k,q*(.95-.09*k),-1.05-.28*k,.6 if k!=4 else 1.0,.15)
            for k in range(4):spike(-1.9-.3*k,q*(2.2+.12*k),-1.2+.8*k,2.6,.55,'wolfb',5)
        if mouth:ball('lava',2.6,0,-.95,2.4,1.0,.5,14);ball('fire',2.6,0,-.7,1.6,.7,.32,12);lamp((5.6,0,-1.0),210)
    def longhouse(w,d,h,rh,n=5,mat='roof',lift=1,x=0,y=0,front=1):
        # log walls with the ends crossing at the corners, a steep roof in two sweeps, and carved boards crossed over each gable
        with at(x,y):
            for k in range(int(h/.62)):
                z=.05+k*.62;[box('log',(0,q*d/2,z),(w+1.3,.60,.58)) for q in(-1,1)];[box('timber',(q*w/2,0,z+.28),(.60,d+1.3,.58)) for q in(-1,1)]
            box('timber',(0,0,0),(w-.5,d-.5,h))
            for k in range(n):u=-w/2+(k+.5)*w/n;front and window(u,-d/2-.34,1.5,.95,1.8,-PI/2,'glow')
            for q in(-1,1):window(q*(w/2+.34),0,h-.4,.9,1.8,0 if q>0 else PI,'glow')
            gable(0,0,w,d,h,rh,0,1.0,mat,'timber')
            if lift:box('timber',(0,0,h+rh*.62),(w*.62,d*.34,rh*.42));gable(0,0,w*.62,d*.40,h+rh*.92,rh*.50,0,.7,mat,'timber')
            top=h+rh*(1.42 if lift else 1.0);[spike(-w*(.27 if lift else .45)+k*w*(.54 if lift else .9)/6,0,top-.2,1.1,.22,'bone' if k in(0,6) else 'timber',5) for k in range(7)]
            for q in(-1,1):
                x0=q*(w/2+1.05)
                for e in(-1,1):rod('timber',(x0,e*(d/2+1.0),h-1.0),(x0,-e*1.5,h+rh+1.9),.27,6);horn('bone',x0,-e*1.5,h+rh+1.8,0,-e*.9,1.5,.28,.8,7)
    def stakes(P,gap=(),h=3.0):
        # sharpened logs in a row
        for k in range(len(P)-1):
            if k in gap:continue
            p,q=np.array(P[k],float),np.array(P[k+1],float);n=max(2,int(np.linalg.norm(q-p)/.82))
            for t in range(n):m=p+(q-p)*t/n;z=h*(.92+.16*((t*7)%5)/5);lathe('log',m[0],m[1],[(.40,-.1),(.38,z),(.03,z+.8)],8,False)
    def armory():
        # a smithy as big as a hall: a beehive furnace under an open roof on whole tree trunks
        with at(16.0,-47.0,T,1.0):
            ground(9.6,6.6,'cobble','log')
            for x in(-8.4,-2.8,2.8,8.4):
                for y in(-4.6,5.0):lathe('log',x,y,[(.62,0),(.50,1),(.48,6.4)],10)
                rod('log',(x,-5.4,6.4),(x,5.8,6.4),.36,8)
            gable(0,.2,17.4,9.8,6.5,6.0,0,.9,'roof','timber');[box('timber',(0,q*4.8+.2,6.1),(18.6,.5,.6)) for q in(-1,1)]
            for q in(-1,1):
                for e in(-1,1):rod('timber',(q*9.7,e*5.8+.2,5.6),(q*9.7,-e*1.4+.2,14.2),.28,6);horn('bone',q*9.7,-e*1.4+.2,14.1,0,-e*.9,1.5,.3,.8,7)
            lathe('stone',-3.6,2.0,[(4.0,-.1),(3.9,1.6),(3.2,4.4),(2.2,6.6),(1.6,8.6),(1.45,17.4),(1.8,17.8),(1.8,18.6)],22,False);flames(-3.6,2.0,18.0,1.1);lamp((-3.6,-.6,19.4),120);[hoop(-3.6,2.0,z,r,0,0,'iron',.16,24) for z,r in((1.7,3.95),(4.3,3.28),(15.6,1.52))]
            window(-3.6,-1.95,.3,2.8,3.4,-PI/2,'black');window(-3.6,-2.05,.35,2.2,2.6,-PI/2,'lava',False);window(-3.6,-2.15,.4,1.2,1.5,-PI/2,'fire',False);lamp((-3.6,-4.4,2.4),260)
            box('stone',(4.6,2.6,0),(6.6,2.6,3.0),0,.08);forge(3.0,1.25,.1,2.0,2.3);forge(6.2,1.25,.1,2.0,2.3);lamp((4.6,-1.4,2),90)
            anvil(-.4,-3.6,.2,1.7);anvil(3.8,-3.0,-.3,1.6);grindstone(7.2,-3.4,.4,1.5);rack(-8.0,-2.8,.9,4,2.4,'sword');barrel(1.6,-5.0,1.2);barrel(-6.6,-5.2,1.1);ingots(5.8,-5.4,.2,1.2,3)
        with at(6.2,-40.6,T):
            [box('log',(0,.55*k-1.0,.0+.5*(1 if k in(1,2) and 0 else 0)),(4.0,.5,.5)) for k in range(4)];[box('log',(0,.55*k-.72,.48),(4.0,.5,.5)) for k in range(3)]
    def barracks():
        # the war band's longhouse, and its drill yard behind sharpened logs
        with at(37.0,2.0,T,.96):
            southwatch.longhouse(15.4,6.4,3.8,5.0,6,'roof',1,0,4.6);box('timber',(0,.6,0),(4.0,2.2,4.4));gable(0,.6,2.4,4.0,4.4,3.0,PI/2,.5,'roof','timber');window(0,-.56,.1,2.2,3.4,-PI/2,'black');window(0,-.64,.1,1.6,2.7,-PI/2,'glow',False);lamp((0,-2.4,2),60)
            [horn('bone',q*1.5,-.7,6.6,q*1.5,-.2,2.0,.34,1.0,9) for q in(-1,1)];shield(0,-.75,4.9,.8,cross=1)
            with at(0,-5.6):
                ground(10.0,4.6,'earth','log');[dummy(u,v,.1*u,1.35) for u,v in((-6.4,-.2),(-2.2,-1.6),(2.2,-.2),(6.4,-1.5))];rack(-7.8,2.6,.3,5,2.5);rack(7.8,2.6,-.3,5,2.5,'sword')
                southwatch.stakes([(-10.4,4.4),(-10.4,-4.8),(-4.6,-5.0)],(),2.2);southwatch.stakes([(4.6,-5.0),(10.4,-4.8),(10.4,4.4)],(),2.2)
                for u in(-3.9,3.9):lathe('log',u,-5.0,[(.55,0),(.48,4.2)],10);flames(u,-5.0,4.2,.6);lamp((u,-5.8,4.8),40)
    def stables():
        # an open barn with its hay under the roof, and a paddock of split logs
        with at(47.0,38.0,T,.98):
            ground(9.6,6.6,'straw','log');southwatch.longhouse(15.0,2.6,4.6,.1,5,'roof',0,0,5.4,0)
            for x in np.linspace(-8.0,8.0,6):lathe('log',x,-.4,[(.42,0),(.36,4.6)],8);rod('log',(x,-1.0,4.7),(x,6.4,4.7),.26,6)
            gable(0,3.0,16.8,8.0,4.8,5.6,0,.9,'roof','timber');box('timber',(3.4,-.6,4.8),(3.6,2.4,3.0));gable(3.4,-.6,2.6,3.6,7.8,2.2,PI/2,.5,'roof','timber');window(3.4,-1.85,5.0,2.2,2.4,-PI/2,'black');hay(3.4,-1.2,.1,1.3,5.0);rod('timber',(3.4,-1.6,9.0),(3.4,-4.6,9.3),.2,6);rod('timber',(3.4,-4.4,9.2),(3.4,-4.4,5.6),.06,4)
            for q in(-1,1):
                for e in(-1,1):rod('timber',(q*9.3,3.0+e*4.9,4.0),(q*9.3,3.0-e*1.3,12.0),.27,6);horn('bone',q*9.3,3.0-e*1.3,11.9,0,-e*.9,1.4,.28,.8,7)
            [horse(u,v,a,1.45,c,cl) for u,v,a,c,cl in((-6.4,1.0,-1.5,'bay',1),(-3.2,1.2,-1.6,'cream',0),(0,1.0,-1.4,'mane',1),(6.6,1.2,-1.7,'roan',0),(-4.6,-4.0,.2,'mane',0),(4.8,-4.2,PI-.3,'bay',1))];fence((-9.4,-6.4),(9.4,-6.4),1.4,'log');fence((-9.4,-6.4),(-9.4,1.0),1.4,'log');fence((9.4,-6.4),(9.4,1.0),1.4,'log');hay(-8.0,-2.0,.3,1.3);hay(8.0,-2.4,.1,1.2)
    def magetower():
        with at(-13.0,12.9,0,1):
            # a wolf as high as a tower, built up out of grey stone blocks: it sits and howls, and the crystal hangs over its muzzle
            with own(),at(-17.6,12.6,-.5,1.30):
                lathe('wolfb',0,0,[(6.2,-.1),(6.0,.9),(5.6,1.0),(5.4,1.9),(5.0,2.0)],12)
                ball('wolf',-1.4,0,4.4,3.7,3.5,3.7,9);tube('wolf',spl([(-1.6,0,5.0),(.2,0,9.0),(1.3,0,12.6),(1.8,0,15.2)],5),[3.4,3.3,3.2,3.1,3.0,2.9,2.8,2.7,2.6,2.5,2.4,2.3,2.2,2.1,2.0,1.9],10)
                for q in(-1,1):tube('wolf',[(1.2,q*1.6,8.4),(2.6,q*1.7,4.6),(3.0,q*1.8,1.6)],[1.5,1.15,.95],8);ball('wolfb',3.7,q*1.8,1.8,1.3,.9,.6,9);ball('wolf',-1.0,q*3.0,3.4,2.6,1.4,2.3,9);ball('wolfb',1.0,q*3.2,1.8,1.7,.9,.6,9)
                for k in range(14):a=2*PI*k/14;spike(1.1+2.4*math.cos(a),2.4*math.sin(a),10.4,3.0,.75,'cloth',5)
                for k in range(12):a=2*PI*k/12;spike(1.4+2.1*math.cos(a),2.1*math.sin(a),12.6,2.6,.65,'wolfb',5)
                P=spl([(-4.6,0,2.4),(-7.6,1,3.0),(-9.4,.6,5.2),(-9.0,0,8.0)],5);tube('wolf',P,[.9+.9*math.sin(PI*k/15) for k in range(15)]+[.1],8)
                window(4.2,0,2.0,2.0,3.8,0,'black');window(4.28,0,2.0,1.4,3.0,0,'crystal',False);[box('wolfb',(5.6+.55*k,0,1.9-.5*k-.5),(.7,2.8,.6)) for k in range(4)];lamp((6.6,-1,3.4),60,(.25,.6,1))
                [window(x,y,z,1.0,2.2,a,'crystal') for x,y,z,a in((1.0,-3.35,8.6,-PI/2),(3.75,-1.0,8.8,-.3),(1.6,-3.0,12.4,-PI/2),(-2.4,-3.35,4.6,-PI/2))]
                for x,y,z,r in((-3.4,-2.6,6.6,.7),(-4.6,-1.2,5.0,.6),(1.4,-3.9,3.1,.5),(4.6,-3.2,1.9,.5),(-1.2,-5.2,1.9,.7),(.2,-2.9,11.6,.45)):[ball('leaf',x+.5*q,y+.12*q,z-.2*abs(q),r*(1-.3*abs(q)),r*.7,r*.35,7) for q in(-1,0,1)]
                s=len(K.LAMPS);n={m:len(q[0]) for m,q in K.M.items()}
                southwatch.head(1,0)
                c,i=math.cos(1.02),math.sin(1.02)
                for m,q in K.M.items():j=n.get(m,0);q[0][j:]=[(1.6+v[0]*c-v[2]*i,v[1],16.0+v[0]*i+v[2]*c) for v in q[0][j:]]
                gem(5.6,0,22.4,1.75);hoop(5.6,0,24.6,2.5,.5,0,'gold',.16,30);lamp((6,-3,25),340,(.25,.6,1));lamp((8.4,0,24),120,(.25,.6,1))
    def market():
        with at(-4.3,-10.3,0,0.8):
            with own():
                for k,(x,y,a) in enumerate(((13.6,-40.0,0),(20.8,-40.6,-.1),(6.4,-40.4,.05))):
                    with at(x,y,a,1.05):ground(2.9,2.3,'plank');[box('log',(i*2.4,j*1.5,0),(.4,.4,4.4)) for i in(-1,1) for j in(-1,1)];awning(4.8,2.8,4.3,1.8,n=9);box('plank',(0,-1.1,0),(4.6,1.0,1.5));[ball(('red','loaf','straw')[(q+k)%3],-1.9+.55*q,-1.1,1.75,.28,.28,.28,8) for q in range(8)];barrel(2.4,.8,1.1)
    def logway(P,n,w=4.4):
        # split logs laid side by side across the way, held down by a long log on both sides
        street(P,w,('plank','earth','plank'),edge=lambda x,y,a,j,q:box('log',(x,y,.0),(1.02,.46,.5),a) if j%6 else lathe('log',x,y,[(.34,0),(.30,1.5),(.03,1.9)],8,False),seed=n)
        lay(P,.86,lambda x,y,a,j:box('log' if j%3 else 'timber',(x,y,.02),(.78,w-.2+.5*((j*5)%4)/4,.34),a+.05*((j*3)%3-1)))
    def road_armory():southwatch.logway([(0,-3.0),(-3.2,-13.3),(-2.6,-25.0),(-0.6,-36.7),(3,-46.7),(7.6,-51.7)],2)
    def road_barracks():southwatch.logway([(0,-3.0),(-3.2,-13.3),(1.4,-19.0),(9,-18.0),(17,-15.3),(23,-10.8),(28,-8.6)],3)
class crowfield:
    # Crowfield, House Crown: the castle is the king, and the buildings are the pieces round it on a great board.
    def look():style((1.06,1.05,1.03),(.92,.90,.86),(.80,.80,.80))
    Q=6.4
    def squares(cells):
        # squares of the board, in the castle's own frame; cells are column and row, the castle stands over 0,0
        q=crowfield.Q
        for i,j in cells:box('marble' if (i+j)%2 else 'slate',(i*q,j*q,-.35),(q,q,.62));
        S=set(cells)
        for i,j in cells:
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                if (i+a,j+b) not in S:box('gold',(i*q+a*(q/2+.12),j*q+b*(q/2+.12),-.4),(.28 if a else q+.5,.28 if b else q+.5,.80))
    def foot(m,r=3.6,z=.27):lathe(m,0,0,[(r,z),(r,z+.8),(r*.93,z+1.1),(r*.93,z+1.5),(r*.80,z+1.9),(r*.84,z+2.4),(r*.66,z+3.0)],34);lathe('gold',0,0,[(r*1.02,z+.30),(r*1.02,z+.55)],34,False)
    def armory():
        with at(6.4,-6.4,0,0.88):
            # the rook: its walls hold the forge
            with own():
                crowfield.squares([(i,j) for i in(3,4,5) for j in(-1,0,1)])
                with at(4*crowfield.Q,.4,0,1.32):
                    m='marble';crowfield.foot(m,4.6);lathe(m,0,0,[(3.1,3.0),(2.75,5),(2.70,9.2),(3.1,10.2),(3.75,10.8),(3.75,13.2)],34);lathe('coal',0,0,[(3.0,13.22),(.1,13.24)],24,False)
                    for k in range(8):a=2*PI*(k+.5)/8;box(m,(3.3*math.cos(a),3.3*math.sin(a),13.0),(1.0,1.7,1.7),a)
                    hoop(0,0,10.4,3.55,0,0,'gold',.24,34);hoop(0,0,3.3,3.15,0,0,'gold',.22,34);flames(0,0,13.2,1.5);lamp((0,-2,16),180)
                    hall(6.0,3.0,8.4,5.0,.3,4.8,3.6,butt=True,ww=.7,wh=2.0);chimney(8.0,4.4,1.7,4,11.0)
                    for a in(-PI/2,-PI/2+.95,-PI/2-.95):
                        with at(0,0,a+PI/2):forge(0,-4.35,.35,2.3,2.7)
                    for a in(-PI/2-.5,-PI/2+.5):window(2.72*math.cos(a),2.72*math.sin(a),6.0,.9,2.2,a,'hearth')
                    anvil(-3.4,-6.3,.2,1.4);anvil(3.0,-6.5,-.2,1.4);rack(-6.2,-4.4,.5,4,2.4,'sword');barrel(5.8,-5.0,1.2);ingots(6.0,-2.6,.2,1.1,3)
    def stables():
        with at(42.7,-67.4,0,0.8):
            # the knight: a horse's head as high as a tower, stalls in its foot
            with own():
                crowfield.squares([(i,j) for i in(-5,-4,-3) for j in(-1,0,1)])
                with at(-4*crowfield.Q,3.6,0,1.0):
                    # a stable range with an arch to every stall, and a gate tower in its middle
                    box('stone',(0,1.4,0),(17.6,2.6,5.4));box('black',(0,-.6,0),(17.0,2.0,4.6));box('stone',(0,-1.8,4.0),(17.6,.9,1.4));gable(0,.4,17.6,5.6,5.4,3.8,0,.4);box('gold',(0,-2.3,5.2),(17.8,.16,.24))
                    for u in(-8.5,-5.6,-3.1,3.1,5.6,8.5):lathe('marble',u,-1.8,[(.62,0),(.44,.6),(.42,3.4),(.64,4.0)],14)
                    box('stone',(0,-.6,0),(6.0,6.0,9.4));box('trim',(0,-.6,9.2),(6.8,6.8,.9));box('gold',(0,-.6,10.0),(7.0,7.0,.24));crenels_=0;window(0,-3.66,.1,2.6,4.4,-PI/2,'black');[window(q*1.5,-3.66,6.0,.8,2.0,-PI/2,'glow') for q in(-1,1)];[window(3.06,-.6+q*1.4,6.0,.8,2.0,0,'glow') for q in(-1,1)]
                with at(-4*crowfield.Q-.2,3.0,0,.74,9.6):
                    m='marble';P=spl([(1.6,0,2.6),(1.9,0,6.0),(1.2,0,9.4),(-.5,0,12.4),(-2.6,0,13.2)],6);n=len(P)
                    # neck and head in one, thick at the chest, seen from its side
                    F=[(3.7,2.8),(4.2,5.6),(4.1,8.4),(3.3,11.0),(1.9,13.2),(.5,14.6),(-.3,16.4),(-.9,14.6),(-2.6,13.6),(-4.9,11.2),(-6.0,9.6),(-6.1,8.4),(-5.2,7.7),(-3.9,8.1),(-2.6,8.9),(-1.6,8.8),(-1.5,7.6),(-2.5,5.6),(-3.0,4.2),(-3.0,2.8)];k=len(F)
                    V=[(x,y,z) for y in(-1.25,1.25) for x,z in F]+[(x*.86+.05,y,8.4+(z-8.4)*.90) for y in(-2.0,2.0) for x,z in F]
                    add(m,V,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[(2*k+i,2*k+(i+1)%k,(i+1)%k,i) for i in range(k)]+[(k+i,k+(i+1)%k,3*k+(i+1)%k,3*k+i) for i in range(k)]);
                    # flat cheeks, cut in fans so the hollow outline fills right
                    import mathutils.geometry as mg
                    from mathutils import Vector
                    tri=mg.tessellate_polygon([[Vector((x,z,0)) for x,z in F]])
                    add(m,[V[2*k+i] for i in range(k)],[tuple(t) for t in tri]+[tuple(t[::-1]) for t in tri]);add(m,[V[3*k+i] for i in range(k)],[tuple(t) for t in tri]+[tuple(t[::-1]) for t in tri])
                    for j in range(10):t=j/9;x,z=4.3-3.6*t**1.7,3.8+11.0*t;add('slate',[(x-.9,q*w,z+h) for q in(-1,1) for w,h in((1.55,.2),)]+[(x+1.0,0,z-1.3),(x+1.1,0,z+.9),(x-1.0,0,z+1.4)],[(0,2,3),(3,2,1),(0,3,4),(4,3,1),(2,0,1)])
                    for s in(-1,1):ball(m,-2.3,s*1.2,11.3,1.9,1.35,1.9,16);ball(m,1.6,s*.9,5.4,2.4,1.7,3.2,16);ball(m,-5.0,s*.8,9.2,1.0,1.2,.9,12);rod('slate',(-6.0,s*1.5,8.6),(-3.9,s*1.95,8.9),.14,5)
                    for s in(-1,1):
                        ball('coal',-2.4,s*2.30,12.3,.58,.35,.46,12);ball('hearth',-2.5,s*2.52,12.3,.34,.2,.28,10);ball('coal',-5.5,s*1.75,9.6,.3,.35,.3,8);rod('gold',(-4.0,s*2.05,8.2),(-3.9,s*2.05,12.0),.22,6);rod('gold',(-3.9,s*2.05,11.9),(-.6,s*2.15,14.2),.22,6);add(m,[(-.2,s*1.0,14.0),(-1.3,s*1.5,13.9),(-.5,s*1.5,17.2)],[(0,1,2),(2,1,0)])
                    lathe('stone',0,0,[(4.3,-.2),(4.1,1.6),(3.4,2.8)],30);hoop(0,0,2.9,3.5,0,0,'gold',.22,34)
                q=crowfield.Q
                for u,v,a,c,cl in((-5.0*q,.10*q,-1.5,'cream',1),(-4.6*q,.10*q,-1.6,'mane',0),(-3.35*q,.10*q,-1.5,'bay',1),(-2.95*q,.08*q,-1.7,'cream',0),(-5.0*q,-.95*q,.3,'mane',1),(-3.4*q,-1.0*q,PI-.2,'roan',1)):horse(u,v,a,1.5,c,cl,z=.27)
                fence((-5.45*q,-1.45*q),(-2.6*q,-1.45*q),1.4,'gold');hay(-5.3*q,-.45*q,.3,1.3,.27);hay(-2.7*q,-.5*q,.1,1.2,.27)
    def barracks():
        with at(16.0,-50.9,0,0.8):
            # a row of pawns, each one a guard room
            with own():
                q=crowfield.Q;crowfield.squares([(i,j) for i in(-4,-3,-2,-1) for j in(-3,)]+[(i,-4) for i in(-4,-3,-2,-1)])
                # a long guard hall, and three of its towers are pawns
                hall(-2.6*q,-2.72*q,20.0,5.6,.27,6.0,4.6,butt=True,ww=.7,wh=2.2);box('gold',(-2.6*q,-2.72*q,5.8),(20.4,6.0,.24))
                for i,w in((-4.05,'marble'),(-2.6,'slate'),(-1.15,'marble')):
                    with at(i*q,-3.05*q,0,.92):
                        lathe(w,0,0,[(2.6,.2),(2.45,1.2),(2.05,1.6),(1.95,6.4),(2.5,7.2),(2.5,7.8)],28);hoop(0,0,7.4,2.55,0,0,'gold',.16,28);lathe(w,0,0,[(1.9,7.8),(1.3,9.2),(1.15,10.6),(1.95,11.0),(1.95,11.35),(1.1,11.6)],28);ball(w,0,0,13.0,1.85,1.85,1.85,22);hoop(0,0,11.2,1.98,0,0,'gold',.16,28);window(0,-2.45,.3,1.6,2.8,-PI/2,'hearth' if i!=-2.6 else 'black');[window(2.0*math.cos(a),2.0*math.sin(a),4.0,.7,1.7,a,'glow') for a in(-2.2,-1.57,-.6)];lamp((0,-4.2,1.8),30)
                shield(-2.6*q,-3.45*q,5.2,1.0,cross=1)
                for u,v in((-4.1,-4.1),(-3.2,-3.95),(-2.2,-4.15),(-1.3,-3.95)):
                    with at(u*q,v*q,.1,1.3,.27):dummy(0,0)
                rack(-3.3*q,-3.4*q,.0,5,2.4);rack(-1.85*q,-3.4*q,.0,5,2.4,'sword')
    def magetower():
        with at(17.3,20.4,0,0.95):
            # the queen, with the crystal in her crown
            with own():
                crowfield.squares([(i,j) for i in(2,3) for j in(2,3)])
                with at(2.55*crowfield.Q,2.35*crowfield.Q,0,1.36):
                    m='marble';crowfield.foot(m,4.0);lathe(m,0,0,[(2.5,3.0),(1.7,5.6),(1.35,9.2),(1.45,12.4),(2.5,13.4),(2.5,13.9),(1.7,14.3),(2.0,15.8),(2.9,18.0)],32,False);[hoop(0,0,z,r,0,0,'gold',.2,30) for z,r in((3.3,2.75),(13.6,2.55),(17.9,2.9))]
                    for k in range(9):a=2*PI*k/9;add('gold',[(2.9*math.cos(a-.33),2.9*math.sin(a-.33),17.9),(2.9*math.cos(a+.33),2.9*math.sin(a+.33),17.9),(3.35*math.cos(a),3.35*math.sin(a),20.4)],[(0,1,2),(2,1,0)]);ball('gold',3.35*math.cos(a),3.35*math.sin(a),20.5,.30)
                    lathe('crystal',0,0,[(2.3,17.0),(.1,17.2)],20,False);gem(0,0,17.0,2.15);lamp((0,-3,21),360,(.25,.6,1));lamp((3,0,20),130,(.25,.6,1))
                    [window(0,-r,z,w,h,-PI/2,'crystal') for r,z,w,h in((3.85,.35,1.6,2.4),(1.72,5.4,.9,1.9),(1.42,9.2,.8,1.8))];lamp((0,-5.4,2),40,(.25,.6,1))
    def market():
        with at(5.7,-21.6,0,0.85):
            with own():
                q=crowfield.Q;crowfield.squares([(i,-3) for i in(1,2,3)])
                for k in range(3):
                    with at((k+1.05)*q,-2.95*q,0,1.12,.27):[rod('gold',(i*2.2,j*1.4,0),(i*2.2,j*1.4,4.4),.14,6) for i in(-1,1) for j in(-1,1)];awning(4.4,2.7,4.3,1.8,n=9);box('marble',(0,-1.1,0),(4.4,1.0,1.5));[ball(('red','loaf','orange')[(j+k)%3],-1.8+.52*j,-1.1,1.75,.27,.27,.27,8) for j in range(8)]
    def path(cells,q=4.3):
        # squares of the board in a line, gold between them
        with own():
            for i,(x,y) in enumerate(cells):box('marble' if i%2 else 'slate',(x*q,y*q,-.3),(q*.95,q*.95,.62));box('gold',(x*q,y*q,-.3),(q*1.06,q*1.06,.50))
            for i,(x,y) in enumerate(cells):
                if LV>4 and i%3==1 and math.hypot(x*q,y*q)>17:
                    for s in(-1,1):
                        d=(cells[min(i+1,len(cells)-1)][0]-cells[i-1][0],cells[min(i+1,len(cells)-1)][1]-cells[i-1][1]);h=math.hypot(*d);u,v=x*q-s*d[1]/h*q*.68,y*q+s*d[0]/h*q*.68;lathe('marble' if s>0 else 'slate',u,v,[(.75,0),(.7,.4),(.38,.9),(.30,1.7),(.55,1.9),(.2,2.0)],14);ball('hearth',u,v,2.5,.55,.55,.55,12);lamp((u,v-.8,3),26)
    def road_barracks():crowfield.path([(0,-2),(0,-3),(0,-4),(0,-5),(0,-6),(1,-6),(1,-7),(2,-7),(2,-8),(2,-9),(3,-9),(3,-10)])
    def road_armory():crowfield.path([(3,-1),(4,-1),(5,-1),(6,-1)])
class charhold:
    # Charhold, House Char: a small volcano has come up beside the wall. The forge is in it, and its fire runs to every building.
    def look():style((.42,.38,.40),(.30,.26,.28),(.34,.30,.32))
    def basalt(x,y,r,h,seed=1,n=9,mat='basalt',sp=1.35):
        # six-sided columns, tallest in the middle
        g=np.random.default_rng(seed);R=int(r/sp)+1
        for i in range(-R,R+1):
            for j in range(-R,R+1):
                u=(i+.5*(j%2))*sp*1.0;v=j*sp*.87;d=math.hypot(u,v)/r
                if d>1:continue
                hh=h*(1-d**1.6)*(.72+.4*g.random())+.4;a=sp*.575;V=[(x+u+a*math.cos(PI/6+k*PI/3),y+v+a*math.sin(PI/6+k*PI/3),z) for z in(-.2,hh) for k in range(6)];add(mat,V,[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]+[tuple(range(6,12))])
    def flow(P,w,z=.16):
        # a stream of fire with a black crust on its banks
        P=spl(P,6);ribbon('crust',P,w*1.9,z-.08);ribbon('lava',P,w,z);ribbon('fire',side(P,w*.10),w*.36,z+.04);g=np.random.default_rng(3)
        for p,a in even([np.append(q[:2],0) for q in P],1.5):
            for s in(-1,1):rocks(p[0]-math.sin(a)*s*w*.78,p[1]+math.cos(a)*s*w*.78,.5,.5,2,.55,int(abs(p[0]*7+p[1]*3))+s+2,'crust')
        for p,a in even([np.append(q[:2],0) for q in P],3.4):lamp((p[0],p[1]-.5,1.8),60)
    def armory():
        with at(-12.8,-55.4,0,0.9):
            cx,cy=27.4,-1.6;R,HT,C=15.5,17.5,4.3;g=np.random.default_rng(5);n=54;m=16;V=[]
            rad=lambda t:C+(R-C)*(1-t)**1.55
            for j in range(m+1):
                t=j/m
                for k in range(n):a=2*PI*k/n;w=1+.07*math.sin(5*a+1.3+2*t)+.05*math.sin(11*a+5*t)+.04*(g.random()-.5);dip=1-.16*math.exp(-((a-4.55)/.30)**2)*t;V.append((cx+rad(t)*w*math.cos(a),cy+rad(t)*w*math.sin(a)*.92,HT*t*dip+(g.random()-.5)*.25))
            add('crust',V,[(j*n+k,j*n+(k+1)%n,j*n+n+(k+1)%n,j*n+n+k) for j in range(m) for k in range(n)])
            # the forge keep on its top: battlements round the fire, windows lit red, and the melt comes out through an arch
            lathe('stone',cx,cy,[(8.0,6.4),(7.0,8.6),(6.5,10.0),(6.2,16.4),(7.3,17.6),(7.3,19.0)],34);crenels(cx,cy,7.3,19.0,22,.62,.42);lathe('basalt',cx,cy,[(6.7,19.02),(6.0,19.04)],30,False);lathe('lava',cx,cy,[(6.0,18.7),(.1,18.8)],30,False);[hoop(cx,cy,z,r,0,0,'iron',.2,34) for z,r in((10.2,6.56),(16.2,6.34))]
            for a in(-2.55,-2.1,-1.0,-.55,-.1):window(cx+6.42*math.cos(a),cy+6.42*math.sin(a),11.6,1.1,3.0,a,'hearth')
            window(cx,cy-6.5,9.4,3.0,4.6,-PI/2,'black');window(cx,cy-6.62,9.4,2.3,3.8,-PI/2,'lava',False);lamp((cx,cy-9,12),200,(1,.42,.14))
            for a in(-2.75,-.35):
                x,y=cx+8.8*math.cos(a),cy+8.4*math.sin(a);lathe('stone',x,y,[(2.3,3.0),(1.8,6.0),(1.7,14.0),(2.1,14.8),(2.1,15.4)],20);[window(x+1.78*math.cos(b),y+1.78*math.sin(b),10.4,.7,2.0,b,'hearth') for b in(-2.1,-1.0)];cone(x,y,1.95,15.4,6.0,18)
            # the crater
            for r0,z0,r1,z1,mt in((C*1.0,HT*.97,C*.80,HT*.86,'basalt'),(C*.86,HT*.875,.1,HT*.89,'lava')):lathe(mt,cx,cy,[(r0,z0),(r1,z1)],30,False)
            flames(cx,cy,18.6,2.9);flames(cx-2.6,cy-.8,18.6,1.7);flames(cx+2.7,cy+.3,18.6,1.8);lamp((cx,cy-2,HT+3),900,(1,.42,.14));lamp((cx,cy-10,HT),500,(1,.42,.14))
            for k,(u,v,z,r) in enumerate(((.4,1.0,21.5,1.6),(-.8,1.6,24.0,2.1),(.8,2.4,27.0,2.6))):ball('smoke',cx+u,cy+v,z+4.4,r*1.15,r,r*.85,14)
            def on(a,t,o=.12):w=1.0;dip=1-.16*math.exp(-((a-4.55)/.30)**2)*t;return (cx+(rad(t)+o)*w*math.cos(a),cy+(rad(t)+o)*w*math.sin(a)*.92,HT*t*dip+.28)
            def stream(A,w):
                P=[on(a,t) for a,t in A];V=[]
                for q,mt,o in((1.8,'basalt',0),(1.0,'lava',.12),(.42,'fire',.22)):
                    V=[]
                    for k,p in enumerate(P):
                        d=np.array(P[min(len(P)-1,k+1)])-np.array(P[max(0,k-1)]);u=np.cross(d,(0,-.5,1));u/=np.linalg.norm(u);ww=w*q*(1+.35*(1-A[k][1]))/2;V+=[tuple(np.array(p)+u*ww+np.array((0,-o,o))),tuple(np.array(p)-u*ww+np.array((0,-o,o)))]
                    F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(len(P)-1)];add(mt,V,F+[f[::-1] for f in F])
                for p in P[1::4]:lamp((p[0],p[1]-1.6,p[2]+1.4),90,(1,.42,.14))
            stream([(4.55+.10*math.sin(9*t)-.10*(1-t),t) for t in np.linspace(.60,.03,18)],2.1);stream([(5.5+.12*math.sin(8*t),t) for t in np.linspace(.62,.10,14)],1.0);stream([(3.9+.10*math.sin(7*t+1),t) for t in np.linspace(.55,.06,14)],1.1)
            # the forge hall in its foot, and the smiths' floor
            with at(cx-7.6,cy-13.0,.12,1.15):box('stone',(-.6,2.6,0),(8.6,5.4,5.4),0,.05);gable(-.6,2.4,8.6,5.4,5.4,3.8,0,.5);box('trim',(-.6,2.6,5.0),(9.0,5.8,.34));window(-4.0,-.16,1.4,.8,2.0,-PI/2,'hearth');forge(-1.5,-.2,.1,2.4,3.4);forge(1.5,-.2,.1,2.4,3.4);chimney(-2.6,3.4,1.7,4,11.0);anvil(-2.4,-2.6,.2,1.6);anvil(1.0,-3.0,-.2,1.6);rack(3.8,-1.6,-.2,4,2.4,'sword');barrel(-4.4,-1.4,1.2);ingots(3.2,-3.4,.2,1.1,3)
            charhold.flow([(cx-2.4,cy-13.4),(cx-2.8,cy-17.0),(cx-5.0,cy-20.2)],1.9)
            rocks(cx,cy,R*1.05,R*.95,60,1.0,9,'crust',lo=.86)
    def barracks():
        with at(-13,-10,0,1):
            # a black hall on the crust, blades on its roof, fire in the cracks of its yard
            with own(),at(-10.6,-20.4,0,1.10):
                g=np.random.default_rng(12);P=[(9.6*math.cos(a)*(1+.10*math.sin(3*a)),6.6*math.sin(a)*(1+.08*math.sin(4*a+1))) for a in np.linspace(0,2*PI,30)[:-1]];slab(P,-.2,.7,'crust');yard(P,.72,'crust')
                for q in([(-9,-2),(-5,-3.2),(-2,-2.2),(1.5,-3.8),(5,-2.6),(8.8,-3.4)],[(-2,-2.2),(-1.2,.2),(-2.4,2.0)],[(5,-2.6),(6,.4),(8.6,1.4)],[(-5,-3.2),(-5.8,-5.6)]):ribbon('lava',q,.42,.78);ribbon('fire',q,.16,.80)
                lamp((-4,-4,2),60,(1,.42,.14));lamp((3,-4.4,2),60,(1,.42,.14))
                ironhall(-1.0,3.0,11.0,4.4,.6,5.4,3.6,band='basalt',nwin=4);[spike(-5.8+k*1.35,3.0,8.8,2.6 if k%2 else 1.7,.34,'steel',4) for k in range(8)];window(-1.0,.72,.7,2.2,3.4,-PI/2,'hearth');shield(-1.0,.60,5.4,1.2,cross=1)
                for u,v in((-6.6,-1.4),(-3.4,-4.4),(3.4,-1.2),(6.8,-1.0)):
                    with at(u,v,.1*u,1.25,.72):dummy(0,0)
                with at(0,0,0,1,.72):rack(7.6,1.8,-.4,5,2.4);rack(-8.2,1.6,.4,4,2.4,'sword')
    def stables():
        with at(-11.2,8.2,0,0.9):
            # stalls between walls of basalt columns, warm from below
            with own():
                for x,y,r,h,s in((-30.4,7.6,5.2,10.5,2),(-23.6,10.4,5.2,12.5,3),(-17.6,8.8,3.8,9.5,4)):charhold.basalt(x,y,r,h,s)
                with at(-24.2,1.0,0,1.18):
                    ground(8.2,5.8,'crust','basalt');[window(u,4.7,.1,2.6,3.6,-PI/2,'black') for u in(-5.4,-1.8,1.8,5.4)];[box('basalt',(u,3.6,0),(.7,3.2,4.6)) for u in(-7.2,-3.6,0,3.6,7.2)];gable(0,3.8,15.4,3.4,4.5,2.4,0,.4)
                    for u,v,a,c,cl in((-5.4,2.4,-1.5,'mane',1),(-1.8,2.6,-1.6,'mane',0),(1.8,2.4,-1.5,'bay',1),(5.4,2.5,-1.5,'mane',1),(-4.4,-2.6,.2,'mane',1),(3.8,-2.8,PI-.3,'roan',0)):horse(u,v,a,1.4,c,cl,mane='red' if c=='mane' and cl else 'mane')
                    fence((-8,-5.6),(8,-5.6),1.4,'iron');hay(-7,-1.0,.3,1.2);hay(7.0,-.6,.1,1.2);ribbon('lava',[(-8.0,-4.7),(8.0,-4.7)],.36,.14);lamp((-3,-6,1.4),36,(1,.42,.14));lamp((4,-6,1.4),36,(1,.42,.14))
    def magetower():
        with at(5.5,17,0,1):
            # a splinter of black glass split by the heat, with the crystal in the split
            with own(),at(10.6,15.0,0,1.25):
                charhold.basalt(0,0,5.4,4.6,7)
                lathe('stone',0,0,[(5.0,-.1),(4.4,1.4),(3.9,3.0),(3.7,9.6),(4.5,10.6),(4.5,11.4)],28);crenels(0,0,4.5,11.4,16,.5,.34);window(0,-4.5,.1,1.9,3.4,-PI/2,'crystal');[window(3.86*math.cos(a),3.86*math.sin(a),5.6,.8,2.2,a,'crystal') for a in(-2.4,-1.57,-.75,0)];lamp((0,-6,2.4),50,(.25,.6,1))
                def shard(dx,dy,h,r,lx,ly,rot):
                    V=[];c=5
                    for t,q in((0,1.0),(.45,.86),(.82,.46)):V+=[(dx+lx*t+q*r*math.cos(2*PI*k/c+rot),dy+ly*t+q*r*math.sin(2*PI*k/c+rot),h*t) for k in range(c)]
                    V.append((dx+lx,dy+ly,h));add('basalt',V,[(i*c+k,i*c+(k+1)%c,i*c+c+(k+1)%c,i*c+c+k) for i in range(2) for k in range(c)]+[(2*c+k,2*c+(k+1)%c,3*c) for k in range(c)])
                shard(-1.5,0,25.5,2.5,-1.6,0,.2);shard(1.6,.2,21.5,2.3,2.4,0,.7);shard(-3.4,.8,17.5,1.6,-2.4,0,.4);shard(3.6,.8,15.5,1.5,2.4,.2,.1)
                gem(.4,-.6,13.2,1.9);lamp((.4,-4,16),420,(.25,.6,1));lamp((.4,-2.4,12),160,(1,.42,.14));[box('lava',(.2,-.9,2.0+1.5*k),(.55-.03*k,.3,1.3),0,.1) for k in range(6,7)];[rod('iron',(-1.6,-.8,z),(2.0,-.8,z+.3),.16,5) for z in(19.0,)];window(-1.9,-2.0,13.6,.8,1.8,-PI/2,'crystal')
    def market():
        with at(-7.6,-12.7,0,1):
            with own():
                for k,(x,y,a) in enumerate(((-1.6,-42.0,0),(5.6,-43.0,.05),(12.8,-44.4,-.06))):
                    with at(x,y,a,1.05):ground(2.9,2.3,'crust','basalt');[box('iron',(i*2.4,j*1.5,0),(.28,.28,4.4)) for i in(-1,1) for j in(-1,1)];awning(4.8,2.8,4.3,1.8,n=9,alt='coal');box('plank',(0,-1.1,0),(4.6,1.0,1.5));[ball(('red','orange','loaf')[(q+k)%3],-1.9+.55*q,-1.1,1.75,.28,.28,.28,8) for q in range(8)]
    def hexes(P,n,w=4.4):
        # six-sided black columns stand level with the ground and make the road, and it glows between them
        street(P,w,('crust','crust','crust'),curb='basalt',seed=n);Q=spl(P,8);ribbon('lava',Q,w*.86,.13);[lamp((p[0],p[1]-.4,1.6),30,(1,.42,.14)) for p,a in even([np.append(q[:2],0) for q in Q],4.5)];g=np.random.default_rng(n);sp=1.38
        def row(x,y,a,j):
            for k in((-1.5,-.5,.5,1.5) if j%2 else (-1,0,1)):
                u=k*sp*.94;cx,cy=x-u*math.sin(a),y+u*math.cos(a);h=.26+.16*g.random();r=sp*.50;V=[(cx+r*math.cos(a+PI/6+i*PI/3),cy+r*math.sin(a+PI/6+i*PI/3),z) for z in(-.1,h) for i in range(6)];add('basalt',V,[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)]+[tuple(range(6,12))])
        lay(P,sp*.82,row)
        def spikes(x,y,a,j):
            q=1 if j%2 else -1;u,v=x-q*(w/2+1.0)*math.sin(a),y+q*(w/2+1.0)*math.cos(a);spike(u,v,0,3.4,.42,'basalt',5);ball('ember',u,v,3.4,.30,.30,.42,8);lamp((u,v-.7,3.6),26)
        LV>4 and lay(P[1:],7.0,spikes)
    def road_armory():charhold.hexes([(0,-3.0),(-3.2,-13.3),(-6.4,-25.0),(-7.4,-38.3),(-6.6,-51.7),(-3,-63.3)],2)
    def road_barracks():charhold.hexes([(0,-3),(-3.4,-12),(-7,-18),(-14,-22.5),(-21,-27)],3)
def dirt(P,mat,z=.10):yard(P,z,mat)
def stall(x,y,a=0,s=1.05,post='timber',floor='cobble',curb='stone',alt='canvas',goods=('red','orange','loaf'),table='plank'):
    with at(x,y,a,s):ground(2.9,2.3,floor,curb);[rod(post,(i*2.4,j*1.5,0),(i*2.4,j*1.5,4.4),.17,6) for i in(-1,1) for j in(-1,1)];awning(4.8,2.8,4.3,1.8,n=9,alt=alt);box(table,(0,-1.1,0),(4.6,1.0,1.5));[ball(goods[q%3],-1.9+.55*q,-1.1,1.75,.28,.28,.28,8) for q in range(8)];barrel(2.4,.8,1.1)
H.PLAIN.update({'hull':(.050,.040,.046,.7),'hullb':(.115,.080,.070,.8),'sail':(.16,.06,.09,.95),'ice':(.50,.76,.86,.16),'iced':(.22,.55,.70,.18),'snowy':(.86,.90,.94,.9),'stem':(.075,.135,.045,.75),'stemb':(.13,.21,.07,.8),'thorn':(.46,.25,.13,.6),'leaf':(.12,.33,.07,.8),'rose':(.50,.035,.055,.7),'roseb':(.30,.015,.035,.75),'sunny':(.90,.55,.12,.3),'bluefire':(.2,.7,1,1)})
H.METAL['sunny']=.8
HS.SMOOTH+=['stem','sunny','ice']
def frame_tube(P,k,R,a):
    # a point on the skin of a round body along P, a is the angle round it, 0 to the side and pi/2 on top; also the way out
    P=[np.array(p,float) for p in P];d=P[min(len(P)-1,k+1)]-P[max(0,k-1)];d/=np.linalg.norm(d);u=np.cross(d,(0,0,1));u/=np.linalg.norm(u)+1e-9;v=np.cross(u,d);o=u*math.cos(a)+v*math.sin(a);return P[k]+o*R,o
class thornwall:
    # Thornwall, House Raven: a black ship broke in two on this ground, and the castle was built into the wreck.
    def look():style((.62,.58,.66),(.46,.40,.46),(.52,.48,.54))
    def hull(S,rail=True,open_=(),n=9):
        # S: stations x, half width, height of the side, height of the keel; its planks run along
        N=len(S);V=[]
        for x,w,h,kz in S:
            for j in range(-n,n+1):t=abs(j)/n;V.append((x,math.copysign(w*t**.55,j) if j else 0,kz+(h-kz)*t**2.1))
        M=2*n+1
        for q in range(N-1):
            for j in range(M-1):
                m='hull' if (j//2+q//3)%2 else 'hullb';F=[(q*M+j,q*M+j+1,q*M+M+j+1,q*M+M+j)];add(m,[V[i] for i in F[0]],[(0,1,2,3),(3,2,1,0)])
        for s in(0,M-1):
            tube('gold' if rail else 'hullb',[tuple(np.array(V[q*M+s])+np.array((0,0,.15))) for q in range(N)],.24,6)
            tube('cloth',[tuple(np.array(V[q*M+(2 if s==0 else M-3)])+np.array((0,(-.18 if s==0 else .18),0))) for q in range(N)],.42,6)
    def armory():
        with at(15,-12,0,1):
            # the bow lies against the wall with its keel in the air: the forge burns under it
            with own(),at(18.0,-2.6,-.10,1.22):
                S=[(0,5.4,9.6,1.0),(3,5.5,9.8,1.1),(6,5.2,10.2,1.4),(9,4.4,10.9,2.2),(12,3.1,11.9,3.8),(14.6,1.5,13.0,6.2),(16.4,.25,14.0,9.0)];thornwall.hull(S)
                yard([(x,-w*.96) for x,w,h,k in S[:-1]]+[(x,w*.96) for x,w,h,k in S[:-1]][::-1],8.6,'plank')
                # broken planks at the open end, ribs showing
                g=np.random.default_rng(4)
                for t in np.linspace(-1,1,13):y=5.4*np.sign(t)*abs(t)**.55;z=1.0+8.6*abs(t)**2.1;rod('hullb',(.3,y,z),(-1.0-2.2*g.random(),y*.98,z+.3),.24,4)
                # its raven looks out over the land from the stem
                with at(16.6,0,0,1.2,13.2):
                    ball('hull',.2,0,1.2,1.7,1.1,1.3,14);ball('hull',1.8,0,2.6,1.0,.85,.9,12);horn('gold',2.5,0,2.6,2.0,0,-.5,.48,.3,8);[ball('fire',2.35,q*.62,2.9,.2,.16,.2,8) for q in(-1,1)]
                    for q in(-1,1):
                        for k in range(6):add('hull',[(.4-.35*k,q*.9,1.9),(-.2-.35*k,q*1.0,1.5),(-2.4-.75*k,q*(3.4+.28*k),4.6-.75*k)],[(0,1,2),(2,1,0)])
                tube('hullb',[(13.5,0,12.2),(20.5,0,16.8)],[.55,.28],8)
                # under it: props, the fire and the smiths
                for x in(3.0,8.6):
                    for q in(-1,1):rod('beam',(x,q*6.2,0),(x,q*4.7,7.0),.34,6)
                with at(4.6,-6.4,0,1.15):box('stone',(0,1.6,0),(8.4,2.8,4.0),0,.08);forge(-2.2,.15,.1,2.6,3.0);forge(1.6,.15,.1,2.6,3.0);chimney(5.0,2.4,1.9,0,11.6);anvil(-3.0,-2.4,.2,1.6);anvil(1.2,-2.8,-.2,1.6);rack(5.4,-1.2,-.2,4,2.4,'sword');barrel(-5.0,-1.4,1.2);ingots(3.4,-3.0,.2,1.1,3)
    def barracks():
        with at(8.0,-30.1,0,0.82):
            # her waist, open to the sky: the ribs stand round the drill deck
            with own(),at(-19.4,-14.6,.05,1.15):
                # the war band's hall: stone walls, and the ship's own hull turned over for a roof
                yard(rect(9.4,3.6,0,-2.6),.5,'plank');slab(rect(9.4,3.6,0,-2.6),-.2,.48,'hullb');box('stone',(0,3.4,0),(16.4,6.2,4.8),0,.05);[window(u,.25,1.6,.9,2.2,-PI/2,'glow') for u in(-6.4,-4.0,4.0,6.4)];window(0,.22,.5,2.4,3.6,-PI/2,'black');window(0,.14,.5,1.8,3.0,-PI/2,'glow',False);lamp((0,-1.6,2.6),60)
                n=8;V=[];X=np.linspace(-11.6,9.6,16);G=lambda x:(max(.06,1-abs((x+.6)/11.2)**3.2)) if x<0 else max(.35,1-abs(x/12.5)**3)
                for x in X:
                    for j in range(-n,n+1):t=abs(j)/n;V.append((x,3.4+math.copysign(4.3*G(x)*t**.75,j) if j else 3.4,4.6+.9*max(0,-x-7)*.6+5.6*G(x)**.4*(1-t**2.2)))
                M=2*n+1
                for q in range(15):
                    for j in range(M-1):add('hull' if (j//2+q//3)%2 else 'hullb',[V[q*M+j],V[q*M+j+1],V[q*M+M+j+1],V[q*M+M+j]],[(0,1,2,3),(3,2,1,0)])
                tube('gold',[tuple(np.array(V[q*M+n])+np.array((0,0,.2))) for q in range(16)],.34,8);tube('cloth',[tuple(np.array(V[q*M+1])+np.array((0,-.2,.2))) for q in range(16)],.42,6)
                add('hullb',[V[15*M+j] for j in range(M)],[tuple(range(M)),tuple(range(M-1,-1,-1))]);horn('gold',*V[n],-1.6,0,2.2,.4,.7,8);shield(-2.1,.05,5.0,.8);shield(2.1,.05,5.0,.8);shield(0,-.1,5.6,1.05,cross=1)
                for u,v in((-6.4,-.6),(-2.6,-2.0),(1.2,-.4),(5.0,-1.9)):
                    with at(u,v-1.6,.1*u,1.3,.5):dummy(0,0)
                with at(0,0,0,1,.5):rack(-8.0,-1.0,.5,5,2.4);rack(8.0,-1.0,-.5,5,2.4,'sword')
                for u in(-9.0,9.0):rod('beam',(u,-5.2,0),(u,-5.2,4.2),.2,6);flames(u,-5.2,4.2,.5);lamp((u,-6,4.6),36)
                ramp('plank',(4.2,-4.8,1.0),(4.2,-8.2,.05),3.4)
    def stables():
        with at(-11.7,1.6,0,1):
            # her stern stands on the keel, windows alight, and the horses go in where the hold was
            with own(),at(-19.0,8.6,PI+.08,1.2):
                S=[(0,5.0,8.2,.2),(4,5.2,8.8,.2),(8,5.0,10.0,.5),(12,4.4,11.6,1.6)];thornwall.hull(S);yard([(0,-4.8),(12,-4.2),(12,4.2),(0,4.8)],7.6,'plank')
                for z,h,w,x0,x1 in((8.6,3.6,8.4,5.2,12.6),(12.2,2.8,7.6,7.4,13.2)):
                    box('hullb',((x0+x1)/2,0,z),(x1-x0,w,h));box('gold',((x0+x1)/2,0,z+h-.1),(x1-x0+.5,w+.5,.3))
                    for u in np.linspace(x0+1.1,x1-1.1,3):[window(u,q*(w/2+.02),z+.7,1.0,1.8,q*PI/2,'glow') for q in(-1,1)]
                    for v in np.linspace(-w/2+1.2,w/2-1.2,4):window(x1+.02,v,z+.7,1.0,1.8,0,'glow')
                for q in(-1,1):lathe('gold',13.4,q*3.0,[(.3,15.0),(.7,15.6),(.7,16.8),(.1,17.4)],8);ball('hearth',13.4,q*3.0,16.2,.55,.55,.6,10)
                flag(12.6,0,15.0,4.0,3.4,1.8)
                box('stone',(4.4,5.0,0),(11.4,1.5,5.0));box('gold',(4.4,5.0,4.9),(11.6,1.7,.24));[window(u,5.8,.1,2.4,3.7,PI/2,'black') for u in(.9,4.3,7.7)];[box('stone',(x,5.2,0),(1.0,2.0,5.6),0,.1) for x in(-1.0,10.0)]
            with own(),at(-27.0,.4,.0,1.15):
                ground(8.0,3.6,'straw','hullb');[horse(u,v,a,1.4,c,cl) for u,v,a,c,cl in((-5.4,.4,-.3,'mane',1),(-1.4,-.8,PI+.2,'mane',0),(2.6,.5,.2,'mane',1),(6.0,-.6,PI-.4,'roan',0))];fence((-7.8,-3.4),(7.8,-3.4),1.3);fence((-7.8,-3.4),(-7.8,3.2),1.3);hay(-6.6,2.4,.2,1.2);hay(4.8,2.4,.1,1.2)
    def magetower():
        with at(12,10,0,1):
            # her mast still stands, with torn black sails, and the crystal in the crow's nest
            with own(),at(17.6,13.8,0,1.2):
                rocks(0,0,4.6,3.8,16,1.2,3,'stone');lathe('hullb',0,0,[(4.4,-.1),(4.2,1.0),(3.7,1.2)],20)
                tube('hullb',[(0,0,0),(.5,0,10),(1.3,0,20),(2.0,0,26.0)],[1.35,1.15,.9,.7],14);[hoop(.5*z/10 if z<10 else .5+.8*(z-10)/10,0,z,1.45-.02*z,0,0,'gold',.16,18) for z in(3,7.5,13,17.5)]
                for z,w,h in((21.0,5.6,5.4),):
                    c=.5+.8*(z-10)/10;rod('hullb',(c-w,0,z-.5),(c+w,0,z+.5),.36,8);n=10;V=[];g=np.random.default_rng(int(z))
                    for k in range(n+1):
                        t=k/n;x=c-w*.93+2*w*.93*t;zt=z-.55+1.0*t;L=h*(.55+.45*g.random())
                        for q in range(4):u=q/3;V.append((x,-1.5*math.sin(PI*u*.8),zt-L*u))
                    F=[(k*4+q,k*4+q+1,k*4+5+q,k*4+4+q) for k in range(n) for q in range(3)]
                    for k in range(n):
                        f=[F[k*3+q] for q in range(3)];add('cloth' if k%3 else 'sail',V,f+[x[::-1] for x in f])
                lathe('hull',1.85,0,[(1.3,21.8),(2.7,22.6),(2.9,24.4),(2.7,24.4),(2.5,22.9),(.2,22.8)],20,False);hoop(1.85,0,24.4,2.85,0,0,'gold',.2,26);gem(1.9,-.2,23.6,1.75);lamp((1.9,-3,26),340,(.25,.6,1));lamp((5,0,25),110,(.25,.6,1))
                for q in((-6.2,-2.6),(6.6,-1.8),(5.4,3.2),(-5.2,3.0)):rod('beam',(q[0],q[1],0),(1.6,0,21.4),.09,4)
                lathe('stone',.3,0,[(4.2,-.1),(3.8,1.4),(3.4,3.0),(3.2,10.4),(3.9,11.4),(3.9,12.2)],28);crenels(.3,0,3.9,12.2,14,.5,.34);lathe('roof',.4,0,[(3.3,12.3),(1.7,14.4),(1.2,15.4)],20,False);[hoop(.3,0,z,r,0,0,'gold',.16,28) for z,r in((3.2,3.5),(10.2,3.3))];[window(.3+3.36*math.cos(a),3.36*math.sin(a),6.0,.9,2.4,a,'crystal') for a in(-2.3,-1.57,-.8,0)];window(.3,-4.0,.1,1.9,3.2,-PI/2,'black');window(.3,-4.08,.1,1.4,2.6,-PI/2,'crystal',False);lamp((.3,-5.6,2),60,(.25,.6,1))
                for k,(x,z) in enumerate(((-3.6,18.9),(5.0,19.6))):ball('hull',x,0,z+.7,.7,.45,.55,8);ball('hull',x+.6,0,z+1.2,.35,.3,.35,8);horn('gold',x+.85,0,z+1.2,.6,0,-.1,.14,.3,5)
    def market():
        with at(7.6,-25.4,0,0.85):
            with own():
                for x,y,a in((6.8,-18.4,0),(13.6,-18.8,-.06),(20.4,-19.6,.05)):stall(x,y,a,1.05,'hullb','plank','hullb',goods=('straw','red','loaf'))
    def road_barracks():
        # her deck planks make the street, and her ribs still stand along it
        def rib(x,y,a,j,q):
            if q<0 or j%2:box('hullb',(x,y,-.1),(1.3,.5,.62),a);return
            u,v=-math.sin(a),math.cos(a);tube('hull',spl([(x+u*.2,y+v*.2,-.3),(x+u*1.3,y+v*1.3,2.4),(x+u*1.1,y+v*1.1,4.8+.5*(j%3)),(x-u*.3,y-v*.3,6.6+.5*(j%3))],4),[.46-.022*k for k in range(13)],8)
        P=[(0,-3.0),(-3.2,-11.7),(-4.6,-20.0),(-6.4,-25.0),(-8,-29.0)];street(P,4.6,('plank','hullb','plank'),edge=rib,seed=2)
        lay(P,1.05,lambda x,y,a,j:box('plank' if j%3 else 'hullb',(x,y,.1),(.92,4.5+.35*(j%2),.30),a+.03*(j%3-1)))
    def road_armory():
        # the anchor holds in front of the gate, and its chain runs to the bow
        P=[(8.6,-26.4),(14.0,-30.6),(20.0,-28.4),(25.0,-30.0),(30.0,-25.4),(31.5,-21.0)]
        def link(x,y,a,j):
            c,d=math.cos(a),math.sin(a);R=[]
            for t in np.linspace(0,2*PI,17):u,v=1.45*math.cos(t),.86*math.sin(t);R.append((x+u*c-(0 if j%2 else v)*d,y+u*d+(0 if j%2 else v)*c,.46+(v+.42 if j%2 else 0)))
            tube('iron',R,.33,8)
        lay(P,1.72,link)
        with at(6.4,-24.6,-.5,1.0):
            tube('iron',[(0,0,-.4),(0,.6,4),(0,1.4,9.2)],[.75,.65,.6],10);tube('iron',spl([(-4.6,0,4.6),(-3.6,-.2,1.6),(0,-.3,.1),(3.6,-.2,1.6),(4.6,0,4.6)],5),.62,10);rod('hullb',(-3.4,1.2,8.0),(3.4,1.2,8.0),.5,8);hoop(0,1.5,10.2,1.1,PI/2,0,'iron',.32,20)
            for q in(-1,1):horn('iron',q*4.6,0,3.7,-q*.5,0,2.4,1.0,.2,6)
class stormhaven:
    # Stormhaven, House Frost: a storm froze here in one night, with a giant's sword in it.
    def look():style((1.02,1.10,1.16),(.80,.94,1.02),(.92,1.0,1.06))
    def shards(x,y,r,h,n,seed,mat='ice',lean=.35):
        g=np.random.default_rng(seed)
        for k in range(n):
            a=2*PI*k/n+g.random()*.5;d=r*(.35+.65*g.random());hh=h*(1.15-.75*d/r)*(.7+.5*g.random());w=.16*hh*(.8+.5*g.random());x0,y0=x+d*math.cos(a),y+d*math.sin(a);lx,ly=lean*hh*math.cos(a)*d/r,lean*hh*math.sin(a)*d/r;V=[]
            for t,q in((0,1),(.7,.72)):V+=[(x0+lx*t+w*q*math.cos(j*PI/3+a),y0+ly*t+w*q*math.sin(j*PI/3+a),-.3+hh*t) for j in range(6)]
            V.append((x0+lx,y0+ly,hh));add(mat if k%3 else 'iced',V,[(j,(j+1)%6,(j+1)%6+6,j+6) for j in range(6)]+[(6+j,6+(j+1)%6,12) for j in range(6)])
    def icicles(p,q,n,h,seed=1):
        p=np.array(p,float);q=np.array(q,float);g=np.random.default_rng(seed)
        for k in range(n):m=p+(q-p)*(k+.5)/n;spike(m[0],m[1],m[2],-h*(.5+.7*g.random()),.16,'ice',5)
    def armory():
        with at(12,-6,0,1):
            with own(),at(24.8,-3.6,0,1.2):
                ground(8.4,7.4,'cobble');g=np.random.default_rng(9);n=9
                # the block of ice, with the sword through it
                prof=((0,1.0),(.35,.98),(.8,.86),(1.0,.62));V=[]
                for t,q in prof:V+=[(3.7*q*(1+.10*math.sin(3*a+1))*math.cos(a),.6+3.2*q*(1+.08*math.sin(4*a))*math.sin(a),6.4+7.4*t+(.7*math.sin(2*a) if t>.5 else 0)) for a in [2*PI*k/n for k in range(n)]]
                add('ice',V,[(i*n+k,i*n+(k+1)%n,i*n+n+(k+1)%n,i*n+n+k) for i in range(3) for k in range(n)]+[tuple(range(3*n,4*n))])
                hall(0,.4,14.0,8.0,0,6.4,5.8,butt=True,ww=.8,wh=2.4);stormhaven.icicles((-7.4,-4.1,6.4),(7.4,-4.1,6.4),20,1.5,4);[stormhaven.shards(q*7.0,-2.2,1.8,5.0,5,3+q) for q in(-1,1)];stormhaven.shards(0,.6,3.4,3.0,9,3) if 0 else None;[spike(4.4*math.cos(a),.6+3.8*math.sin(a),7.0,5.0+1.6*math.sin(3*a),.8,'ice',5) for a in np.linspace(0,2*PI,10)[:-1]]
                with at(0,1.0,0,1.0):
                    b=[(1.75,2.0),(1.75,20.0),(1.9,21.0)];z=13.0
                    V=[]
                    for w,zz in((1.7,8.0),(1.85,20.6)):V+=[(-w,0,zz),(0,-.6,zz),(w,0,zz),(0,.6,zz)]
                    add('steel',V,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]);box('cloth',(0,-.52,9),(.4,.25,11.4))
                    0
                    tube('gold',spl([(-6.0,0,22.6),(-3.4,0,21.4),(0,0,21.2),(3.4,0,21.4),(6.0,0,22.6)],5),.80,10);[gem(q*6.2,0,21.4,.95) for q in(-1,1)];lathe('leather',0,0,[(.95,21.4),(.80,24.2),(.90,27.0)],14);[hoop(0,0,z,.95,0,0,'gold',.14,16) for z in(22.8,24.2,25.6)];ball('gold',0,0,28.2,1.5,1.3,1.5,18);ball('crystal',0,-1.1,28.2,.8,.45,.8,12);lamp((0,-3,28),120,(.25,.6,1))
                # blue fire in the ice at its foot
                for u in(-2.9,2.9):window(u,-3.7,.1,2.7,3.4,-PI/2,'black');window(u,-3.8,.12,2.1,2.5,-PI/2,'bluefire',False);window(u,-3.9,.14,1.1,1.5,-PI/2,'white',False);lamp((u,-5.6,2.0),200,(.25,.65,1))
                anvil(-2.6,-5.8,.2,1.5);anvil(1.8,-6.0,-.2,1.5);rack(6.4,-4.4,-.3,4,2.4,'sword');barrel(-6.4,-4.8,1.2);ingots(4.4,-6.0,.2,1.1,3);chimney(6.6,2.6,1.8,0,9.5)
    def barracks():
        with at(-10,-14,0,1):
            # a frozen wall of shields, one row over the other
            with own(),at(-19.6,-13.4,.05,1.15):
                ground(9.2,6.2,'snowy');hall(0,3.6,14.0,4.2,0,5.0,4.0);stormhaven.icicles((-7.4,1.2,5.2),(7.4,1.2,5.2),22,1.6,4)
                for r in range(2):
                    for k in range(8-r):u=(-3.5+k+.5*r)*1.95;(abs(u)>1.3 or r) and shield(u,1.35,1.5+1.75*r,.98,'cloth' if (k+r)%2 else 'ice')
                window(0,1.35,.1,2.0,3.2,-PI/2,'glow');stormhaven.shards(-8.0,4.8,2.8,7.0,7,5);stormhaven.shards(8.0,4.8,2.8,6.4,7,6)
                [dummy(u,v,.1*u,1.3) for u,v in((-6.2,-2.8),(-2.4,-4.0),(1.6,-2.6),(5.6,-3.9))];rack(-7.8,-.6,.4,5,2.4);rack(7.8,-.6,-.4,5,2.4,'sword')
    def stables():
        with at(-12,4,0,1):
            # a wave that froze as it broke, and the horses stand under its curl
            with own(),at(-23.6,7.4,.0,1.2):
                ground(9.6,5.8,'snowy');[(box('stone',(q*9.4,3.4,0),(1.2,6.6,7.0),0,.05),window(q*10.05,3.2,2.6,1.0,2.6,0 if q>0 else PI,'glow')) for q in(-1,1)];box('stone',(0,6.6,0),(18.0,1.0,6.0));[(lathe('stone',u,-1.6,[(.85,0),(.60,.8),(.56,6.6),(.95,7.6)],16),spike(u,-1.6,7.4,1.0,.5,'ice',5)) for u in(-9.2,-4.6,0,4.6,9.2)];n=26;V=[];C=[(-1.0,6.4,0),(-1.0,7.6,2.6),(-1.0,7.4,6.0),(-1.0,5.6,9.0),(-1.0,2.6,10.6),(-1.0,-.6,10.2),(-1.0,-2.8,8.4),(-1.0,-3.4,6.6)];P=spl(C,3);m=len(P)
                for k in range(n+1):
                    u=-9.8+19.6*k/n;s=.80+.30*math.sin(PI*k/n)+.06*math.sin(k*1.1)
                    for j,p in enumerate(P):V.append((u,6.4+(p[1]-6.4)*s+.35*math.sin(k*.9+j*.4),max(-.2,p[2]*s+.25*math.sin(k*1.3))))
                F=[(k*m+j,k*m+j+1,k*m+m+j+1,k*m+m+j) for k in range(n) for j in range(m-1)];add('ice',V,F);add('iced',[(a,b-.35,c-.35) for a,b,c in V],[f[::-1] for f in F])
                g=np.random.default_rng(2)
                for k in range(0,n+1):
                    p=V[k*m+m-1]
                    for q in range(3):rod('snowy',(p[0]+.25*q,p[1],p[2]),(p[0]+.25*q+(g.random()-.5)*.7,p[1]-1.0-.9*g.random(),p[2]-1.4*g.random()+.3),.24,5)
                for u,v,a,c,cl in((-6.6,1.6,-1.5,'white',1),(-2.6,1.9,-1.7,'cream',0),(1.6,1.6,-1.4,'white',1),(5.8,1.9,-1.6,'roan',0),(-4.2,-3.2,.2,'white',0),(3.6,-3.4,PI+.2,'cream',1)):horse(u,v,a,1.42,c,cl,mane='snowy' if c=='white' else 'mane')
                fence((-9.0,-5.6),(9.0,-5.6),1.3,'timber');hay(-8.0,.6,.3,1.2);hay(8.2,-1.0,.1,1.2)
    def magetower():
        with at(2.5,17,0,1):
            # a snowflake as wide as a house on a pillar of ice
            with own(),at(13.8,14.6,0,1.25):
                lathe('stone',0,0,[(4.0,-.1),(3.5,1.4),(3.0,3.0),(2.8,9.4),(3.5,10.4),(3.5,11.2)],28);crenels(0,0,3.5,11.2,14,.46,.3);lathe('roof',0,0,[(3.0,11.3),(1.9,13.6),(1.3,15.6)],24,False);[window(2.95*math.cos(a),2.95*math.sin(a),5.4,.8,2.2,a,'crystal') for a in(-2.3,-1.57,-.8,0)];window(0,-3.6,.1,1.7,3.0,-PI/2,'black');window(0,-3.7,.1,1.2,2.4,-PI/2,'crystal',False);[stormhaven.shards(3.6*math.cos(a),2.8*math.sin(a),1.4,4.6,5,int(9+a)) for a in(-2.6,-.5,1.2)]
                c=np.array((0,-.6,21.4));R=6.4
                for k in range(6):
                    a=PI/2+k*PI/3;d=np.array((math.cos(a),0,math.sin(a)));e=np.array((-math.sin(a),0,math.cos(a)));rod('ice',tuple(c+d*1.5),tuple(c+d*R),.42,6);p=c+d*R;gem(p[0],p[1],p[2]-.7,.52)
                    for t,l in((.45,1.9),(.70,1.5)):
                        for q in(-1,1):rod('ice',tuple(c+d*R*t),tuple(c+d*(R*t+l*.72)+e*q*l*.85),.27,5)
                n=6;add('iced',[tuple(c+np.array((1.9*math.cos(PI/6+k*PI/3),y,1.9*math.sin(PI/6+k*PI/3)))) for y in(-.4,.4) for k in range(6)],[tuple(range(6)),tuple(range(11,5,-1))]+[(k,k+6,(k+1)%6+6,(k+1)%6) for k in range(6)]);gem(c[0],c[1]-1.2,c[2]-1.9,1.5);lamp((0,-5,22),460,(.25,.6,1));lamp((4,-3,19),120,(.25,.6,1))
    def market():
        with at(3,-26,0,1):
            with own():
                for x,y,a in((6.6,-16.6,0),(13.4,-17.0,-.06),(6.8,-23.6,.05)):stall(x,y,a,1.05,'white','snowy','ice')
    def road_barracks():
        # great slabs of ice in the snow, with frost standing up along the edges
        street([(0,-3),(-3.0,-11),(-7,-18),(-14,-22.4),(-21,-23.4)],4.6,('ice','iced','ice'),curb='snowy',edge=lambda x,y,a,j,q:[spike(x+.35*k,y,-.1,1.0+.5*((j+k)%3),.26,'ice',5) for k in(-1,1)] if j%2==0 else None,seed=2)
    def road_armory():
        # where the sword came down the ground split, all the way to the gate, and blue fire burns in the crack
        P=[(1.0,-16.4),(4.4,-20.6),(8.4,-20.0),(12.4,-25.0),(17.6,-23.4),(21.6,-27.6),(27.0,-25.6)];Q=[np.array((*np.array(P[i])*(1-t)+np.array(P[i+1])*t,0)) for i in range(len(P)-1) for t in(0,.34,.67)]+[np.array((*P[-1],0))];n=len(Q)
        ribbon('iced',Q,4.4,.05);ribbon('bluefire',Q,1.9,.12);ribbon('white',Q,.7,.16);g=np.random.default_rng(6)
        for k,p in enumerate(Q[:-1]):
            d=Q[k+1]-p;d=d/np.linalg.norm(d);lamp((p[0],p[1]-.5,1.5),60,(.25,.65,1))
            for q in(-1,1):
                for f in(.0,.5):m=p+(Q[k+1]-p)*f;stormhaven.shards(m[0]-q*d[1]*(1.9+.5*g.random()),m[1]+q*d[0]*(1.9+.5*g.random()),.7,1.5+1.3*g.random(),3,int(g.integers(99)),'ice',.5)
class kingsrest:
    # Kingsrest, House Thorn: a briar as thick as a tower grows out of the castle, and there is a building in every curl.
    def look():style((.95,.90,.74),(.62,.52,.36),(.78,.72,.56))
    def briar(P,r,seed=1,step=3,big=1.0,lv=True,n=14):
        P=[np.array(p,float) for p in P];tube('stem',P,r,n);g=np.random.default_rng(seed)
        for k in range(1,len(P)-1):
            for j in range(2):
                if (k+j)%step:continue
                a=g.random()*PI*1.2-.2;p,o=frame_tube(P,k,r[k]*.92,a);h=big*(1.3+.9*g.random())*r[k]**.5;horn('thorn',*p,o[0]*h+.3*(g.random()-.5),o[1]*h,o[2]*h+.45*h,.42*r[k]**.6*big,.25,7)
            if lv and k%2==0:
                for q in range(2):
                    a=g.random()*PI;p,o=frame_tube(P,k,r[k]*1.0,a);s=1.5+1.0*g.random();u=np.cross(o,(g.random()-.5,g.random()-.5,1.));u/=np.linalg.norm(u);w=np.cross(o,u);t=p+o*s*.9;add('leaf',[tuple(p),tuple(t+u*s*.62),tuple(t+o*s*1.0),tuple(t-u*s*.62),tuple(t+w*s*.18)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(4,1,0),(4,2,1),(4,3,2),(4,0,3)])
    def rose(x,y,z,s=1,tilt=.5):
        # petals wound round the heart
        for r,(rad,h,n,op) in enumerate(((4.6,2.2,7,.95),(3.6,3.0,6,.62),(2.6,3.5,5,.36),(1.7,3.8,4,.16))):
            for k in range(n):
                a=2*PI*k/n+r*.7;V=[];m=5
                for i in range(m+1):
                    for j in range(m+1):
                        u=(i/m-.5)*2;v=j/m;ang=a+u*(PI/n)*1.30;q=rad*(.30+.70*v**(.7 if op>.5 else 1.0))*(1-.10*u*u)+op*1.0*max(0,v-.75)*4*.5;zz=h*v*(1-.22*u*u*v)-op*1.8*max(0,v-.7)**1*2.0;p=np.array((q*math.cos(ang),q*math.sin(ang),zz))*s;V.append((x+p[0],y+p[1]*math.cos(tilt)-p[2]*math.sin(tilt),z+p[1]*math.sin(tilt)+p[2]*math.cos(tilt)))
                F=[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(m) for j in range(m)];add('rose' if (k+r)%2 else 'roseb',V,F+[f[::-1] for f in F])
    def coil(x,y,r,z,h,turns,rr,r1,seed,ph=0,n=30,end=None,big=1):
        P=[(x+r*(1-.35*t)*math.cos(ph+turns*2*PI*t),y+r*(1-.35*t)*math.sin(ph+turns*2*PI*t),z+h*t) for t in np.linspace(0,1,n)];R=[rr+(r1-rr)*t for t in np.linspace(0,1,n)];kingsrest.briar(P,R,seed,3,big);return P
    def armory():
        with at(10,-13,0,1):
            # the briar has wound itself into a ball, and the fire is inside
            with own(),at(24.6,-2.8,0,1.22):
                ground(8.2,7.0,'cobble');
                # a timber smithy under a green roof, and the briar has thrown three arms over it
                box('stone',(0,1.0,0),(13.0,7.4,1.6));box('timber',(0,1.0,1.4),(12.6,7.0,4.6));[box('log',(u,-2.6,1.4),(.5,.4,4.6)) for u in np.linspace(-6.2,6.2,7)];gable(0,1.0,13.0,7.4,6.0,6.0,0,.8,'roof','timber');[window(6.4,1.0+q*1.9,2.8,.9,2.2,0,'glow') for q in(-1,1)];box('stone',(0,-2.6,0),(7.0,1.6,5.4),0,.06);gable(0,-2.2,2.6,7.0,5.4,3.4,PI/2,.4,'roof','timber')
                clear()
                for k,(u,r0) in enumerate(((-5.0,.95),(4.9,.85))):
                    P=spl([(u-1.4,-5.6,-2.0),(u-1.0,-5.2,1.6),(u-.2,-4.0,6.0),(u+.4,-1.4,10.6),(u+.8,1.2,13.0),(u+1.2,4.4,10.4),(u+1.6,6.4,5.0),(u+1.8,7.2,-1.0)],6);kingsrest.briar(P,[r0-.35*r0*abs(2*j/(len(P)-1)-1)**2 for j in range(len(P))],3+k,3,.9)
                with at(-4.6,-1.0,0,.34,11.4):kingsrest.rose(0,0,0,1,.7)
                forge(-1.7,-3.45,.1,2.4,3.4);forge(1.7,-3.45,.1,2.4,3.4);lamp((0,-6.6,2),200);anvil(-3.4,-5.4,.2,1.6);anvil(3.0,-5.6,-.2,1.6);rack(6.2,-4.0,-.4,4,2.4,'sword');barrel(-6.2,-4.4,1.2);ingots(5.2,-6.0,.2,1.1,3);chimney(1.6,3.2,2.2,6,17.0);lamp((0,-6,3),60)
    def barracks():
        with at(33.0,-36.0,0,0.84):
            # a hoop of briar over the butts, and the archers' loft on its back
            with own():
                clear();P=spl([(-9.4,-7.4,-4.0),(-10.6,-8.2,2.0),(-13.0,-10.0,8.6),(-18.0,-11.6,12.6),(-24.0,-12.2,12.8),(-29.0,-13.6,8.8),(-31.2,-14.8,2.4),(-31.6,-15.2,-1.0)],7);kingsrest.briar(P,[1.35-.5*k/(len(P)-1) for k in range(len(P))],7)
            with own(),at(-20.6,-14.6,.03,1.14):
                ground(8.6,5.4,'grass','timber');box('timber',(0,3.2,0),(15.0,5.4,5.0));[box('log',(u,.4,0),(.5,.4,5.0)) for u in np.linspace(-7.4,7.4,9)];box('stone',(0,3.2,0),(15.4,5.8,1.2));[window(u,.42,1.6,.9,2.2,-PI/2,'glow') for u in(-6.4,-4.6,-2.8,2.8,4.6,6.4)];gable(0,3.2,15.0,5.4,5.0,4.8,0,.7,'roof','timber');[rod('timber',(q*8.1,3.2+e*3.6,4.4),(q*8.1,3.2-e*1.0,11.0),.22,6) for q in(-1,1) for e in(-1,1)];shield(0,.1,4.6,1.0,cross=1);window(0,.3,.1,2.0,3.2,-PI/2,'glow')
                [dummy(u,v,.1*u,1.3) for u,v in((-5.8,-2.0),(-2.0,-3.4),(1.8,-2.0))];rack(-6.8,1.0,.3,5,2.4);rack(6.6,1.4,-.3,5,2.4)
                for u,v in((5.0,-2.2),(7.4,-1.2)):
                    [rod('timber',(u+q*.8,v+.2,0),(u,v,3.0),.12,5) for q in(-1,1)]
                    for rr,mt,o in((1.25,'straw',0),(.95,'red',.12),(.62,'white',.2),(.3,'red',.28)):lathe_y(mt,u,v-.1-o,2.2,rr,.16,18)
    def stables():
        with at(41.4,20.1,0,0.85):
            # the briar runs on toward the beach and makes the roof of the stalls
            with own():
                clear();P=spl([(-10.0,6.0,-4.0),(-11.6,7.6,3.0),(-15.0,9.2,9.4),(-20.5,9.8,13.2),(-27.0,9.4,13.6),(-33.0,7.8,10.6),(-37.0,5.4,5.0),(-37.8,3.4,-1.0)],7);kingsrest.briar(P,[1.5-.6*k/(len(P)-1) for k in range(len(P))],11)
            with own(),at(-25.4,5.0,-.06,1.18):
                ground(9.0,5.0,'straw','timber');[lathe('log',u,y,[(.42,0),(.34,5.0)],8) for u in(-8,-4,0,4,8) for y in(-.4,5.4)];box('timber',(0,5.6,0),(17.0,.5,5.0));gable(0,2.4,17.4,6.6,5.0,4.8,0,.8,'roof','timber');[rod('timber',(q*9.4,2.4+e*4.2,4.4),(q*9.4,2.4-e*1.0,11.2),.22,6) for q in(-1,1) for e in(-1,1)];[horse(u,v,a,1.42,c,cl) for u,v,a,c,cl in((-6.0,1.0,-1.4,'bay',0),(-2.2,1.4,-1.7,'cream',1),(1.8,1.0,-1.5,'mane',0),(5.6,1.3,-1.6,'bay',1),(-3.8,-2.6,.2,'roan',0),(4.4,-2.8,PI-.3,'cream',0))];fence((-8.8,-4.8),(8.8,-4.8),1.3);hay(-8.0,2.4,.3,1.2);hay(7.8,-1.0,.1,1.2)
    def magetower():
        with at(-40.6,-11.5,0,0.95):
            # it climbs round a tower and opens one rose, with the crystal in it
            with own(),at(14.6,13.8,0,1.22):
                lathe('stone',0,0,[(4.4,-.1),(4.0,1.2),(3.5,1.8),(3.2,8),(3.0,13.0),(3.8,14.0),(3.8,14.8)],26);crenels(0,0,3.8,14.8,14,.5,.32);lathe('roof',0,0,[(3.4,14.9),(2.0,17.0),(1.1,18.6)],24,False);window(0,-3.9,.1,1.9,3.4,-PI/2,'crystal');[window(r*math.cos(a),r*math.sin(a),z,.85,2.2,a,'crystal') for r,z in((3.34,5.0),(3.14,9.6)) for a in(-2.2,-1.35,-.5)]
                P=kingsrest.coil(0,0,5.0,.2,18.2,1.35,1.05,.6,13,1.6,36,big=.8);Q=spl([P[-1],(0,-1.2,18.0),(0,-.4,19.4)],4);tube('stem',Q,.9,10)
                for k in range(6):a=2*PI*k/6;add('leaf',[(1.0*math.cos(a-.4),1.0*math.sin(a-.4),19),(1.0*math.cos(a+.4),1.0*math.sin(a+.4),19),(4.8*math.cos(a),4.8*math.sin(a),18.0)],[(0,1,2),(2,1,0)])
                kingsrest.rose(0,.6,18.6,1.22,.62);gem(0,-2.6,20.6,1.9);lamp((0,-5,24),380,(.25,.6,1));lamp((0,-3,21.5),120,(.25,.6,1))
    def market():
        with at(-13.1,-20.3,0,0.9):
            with own():
                for x,y,a in((6.6,-15.8,0),(13.2,-16.4,-.06),(6.8,-22.8,.05)):stall(x,y,a,1.05,'timber','plank','timber',goods=('red','green','orange'))
    def road_barracks():
        # a mown path between low hedges, strewn with petals
        def hedge(x,y,a,j,q):
            ball('leaf',x-q*math.sin(a)*.3,y+q*math.cos(a)*.3,.5,.95,.8,.85,9);j%3==0 and ball('rose' if j%2 else 'roseb',x,y,1.35,.42,.42,.34,8)
        P=[(0,-3.0),(-3.4,-13.3),(-3,-21.7),(1.6,-30.7),(4.6,-40.0)];street(P,4.6,('cobble','stone','sand'),edge=hedge,seed=3);g=np.random.default_rng(3)
        for p,a in even([np.append(q[:2],0) for q in spl(P,8)],.8):u=(g.random()-.5)*3.6;disc('rose' if g.random()>.5 else 'roseb',p[0]-u*math.sin(a),p[1]+u*math.cos(a),.36,.26,.04,6)
    def road_armory():
        # the briar goes in and out of the ground like a stitch, from the castle wall to the ball it wound
        clear();P=spl([(9.0,-7.0,-3.0),(12.6,-10.6,2.0),(15.6,-14.6,3.8),(18.2,-18.4,1.0),(19.6,-20.6,-3.0),(21.4,-22.6,-1.0),(23.6,-23.8,2.2),(27.6,-24.4,3.4)],7);kingsrest.briar(P,[1.9-.5*k/(len(P)-1) for k in range(len(P))],3)
class windmere:
    # Windmere, House Sun: the castle stands in the middle of a sundial. Every building is on its ring.
    def look():style((1.24,1.02,.70),(1.10,.80,.44),(1.12,.92,.64))
    R0,R1=24.6,33.4
    def arc(a0,a1,marks=1):
        # a piece of the ring, with the hours on it; angles are on the map, 0 to the right and -90 to the viewer
        n=max(6,int((a1-a0)/4));A=[math.radians(a0+(a1-a0)*k/n) for k in range(n+1)];g=lambda r,z:[(r*math.cos(a),r*math.sin(a),z) for a in A]
        for r0,r1,z,mt in((windmere.R0,windmere.R1,.8,'stone'),(windmere.R0+.7,windmere.R0+1.3,.86,'sunny'),(windmere.R1-1.5,windmere.R1-.8,.86,'sunny'),(windmere.R0+2.0,windmere.R1-2.2,.84,'sand')):V=g(r0,z)+g(r1,z);add(mt,V,[(k,n+1+k,n+2+k,k+1) for k in range(n)])
        for r,f in((windmere.R1,0),(windmere.R0,1)):V=g(r,-.2)+g(r,.8);add('stone',V,[((k,k+1,n+2+k,n+1+k) if not f else (k+1,k,n+1+k,n+2+k)) for k in range(n)])
        for a in(A[0],A[-1]):add('stone',[(r*math.cos(a),r*math.sin(a),z) for r,z in((windmere.R0,-.2),(windmere.R1,-.2),(windmere.R1,.8),(windmere.R0,.8))],[(0,1,2,3),(3,2,1,0)])
        if marks:
            for h in range(int(math.ceil(a0/15)),int(a1/15)+1):
                a=math.radians(h*15);w=.42 if h%2==0 else .2
                if not(a0+2<h*15<a1-2):continue
                r0,r1=(windmere.R1-4.2,windmere.R1-1.7) if h%2==0 else (windmere.R1-3.2,windmere.R1-1.7);add('sunny',[(r*math.cos(a)-s*w*math.sin(a),r*math.sin(a)+s*w*math.cos(a),.90) for r,s in((r0,-1),(r1,-1),(r1,1),(r0,1))],[(0,1,2,3)])
    def on(a,r=23.4):r+=6.4;a=math.radians(a);return r*math.cos(a),r*math.sin(a)
    def armory():
        # the sun's own face, and the fire is in its mouth
        windmere.arc(-44,-4);x,y=windmere.on(-24,24.0)
        with at(x,y,math.radians(-6),1.14,.8):
            z=8.2;lathe('stone',0,7.6,[(7.0,-.8),(6.8,1.0),(6.6,8.6),(7.1,9.2),(7.1,10.0)],36);ball('sunny',0,7.6,9.8,6.4,6.4,6.0,30);lathe('gold',0,7.6,[(.6,15.4),(.9,16.2),(.2,17.4),(.02,18.6)],12);[window(6.72*math.cos(a),7.6+6.72*math.sin(a),2.6,1.0,3.2,a,'glow') for a in(-.75,-.35,.05,PI+.35,PI+.75)];[(lathe('stone',q*7.4,2.6,[(1.5,-.8),(1.3,1),(1.25,10.4),(1.7,11.2),(1.7,11.8)],20),ball('sunny',q*7.4,2.6,11.8,1.5,1.5,1.6,16),lathe('gold',q*7.4,2.6,[(.3,13.2),(.02,14.6)],8)) for q in(-1,1)];lathe_y('stone',0,2.6,z,6.5,2.6,30);box('stone',(0,1.4,0),(8.6,2.8,4.6),0,.1)
            for k in range(24):a=2*PI*k/24;L=4.6 if k%2==0 else 2.8;w=.17;c=(math.cos(a),math.sin(a));add('sunny',[(6.0*math.cos(a-w),0-.0,z+6.0*math.sin(a-w)),(6.0*math.cos(a+w),0,z+6.0*math.sin(a+w)),((6.0+L)*c[0],.5,z+(6.0+L)*c[1]),(6.2*c[0],-.7,z+6.2*c[1]),(6.2*c[0],1.2,z+6.2*c[1])],[(0,3,2),(3,1,2),(1,4,2),(4,0,2)])
            ball('sunny',0,.4,z,6.0,1.9,6.0,40);hoop(0,-.3,z,5.9,PI/2,0,'gold',.42,40)
            for s in(-1,1):ball('coal',s*2.2,-1.2,z+1.5,1.25,.45,.62,16);ball('fire',s*2.2,-1.45,z+1.5,.85,.35,.36,14);tube('sunny',spl([(s*.8,-1.75,z+2.6),(s*2.1,-1.6,z+3.4),(s*3.7,-1.1,z+2.7)],5),.36,8);ball('sunny',s*3.1,-1.0,z-.9,1.25,.8,1.1,14)
            tube('sunny',spl([(0,-1.6,z+2.2),(0,-2.3,z+.6),(0,-2.6,z-.5)],5),[.45,.48,.52,.56,.60,.65,.70,.75,.8,.85,.8],10)
            ball('coal',0,-1.0,z-2.9,2.6,.9,1.35,20);ball('lava',0,-1.25,z-2.95,2.2,.8,1.05,18);ball('fire',0,-1.5,z-3.0,1.3,.7,.62,14);lamp((0,-5,z-2.6),420);tube('sunny',[(2.75*math.cos(a),-1.35,z-2.9+1.5*math.sin(a)) for a in np.linspace(0,2*PI,26)],.34,8)
            forge(-2.4,-.05,.1,2.2,2.6);forge(2.4,-.05,.1,2.2,2.6);chimney(5.8,2.6,1.7,0,9.0);chimney(-5.8,2.6,1.7,0,9.0);anvil(-2.6,-3.6,.2,1.6);anvil(1.6,-3.8,-.2,1.6);rack(5.8,-2.0,-.3,4,2.4,'sword');barrel(-5.4,-2.4,1.2);ingots(4.0,-3.8,.2,1.1,3)
    def barracks():
        # a colonnade along the ring, the shadow of noon on its drill sand
        windmere.arc(-156,-117)
        n=9;A=[math.radians(-154.5+36*k/(n-1)) for k in range(n)]
        for q in range(n):
            a=A[q];x,y=26.8*math.cos(a),26.8*math.sin(a);lathe('stone',x,y,[(.75,.8),(.55,1.4),(.50,5.0),(.8,5.5)],12)
        V=[];
        for a in np.linspace(A[0],A[-1],24):
            c,s=math.cos(a),math.sin(a);V+=[(25.4*c,25.4*s,5.5),(28.3*c,28.3*s,5.5),(28.3*c,28.3*s,6.2),(26.8*c,26.8*s,8.0),(25.4*c,25.4*s,6.2)]
        F=[(5*k+j,5*k+(j+1)%5,5*k+5+(j+1)%5,5*k+5+j) for k in range(23) for j in range(5)];add('stone',V,[f for k in range(23) for f in(F[5*k],F[5*k+1],F[5*k+4])]+[(0,1,2,3,4),(119,118,117,116,115)]);add('roof',[(v[0],v[1],v[2]+.05) for v in V],[f for k in range(23) for f in(F[5*k+2],F[5*k+3])]+[f[::-1] for k in range(23) for f in(F[5*k+2],F[5*k+3])])
        for k,d in enumerate((-149,-140,-131,-122)):
            x,y=windmere.on(d,25.4)
            with at(x,y,.1*k,1.4,.85):dummy(0,0)
        for d,kd in((-146,'spear'),(-121,'sword')):
            x,y=windmere.on(d,22.8)
            with at(x,y,math.radians(d+90),1.1,.85):rack(0,0,0,5,2.4,kd)
        x,y=windmere.on(-134,22.2)
        with at(x,y,math.radians(-134+90),1.15,.8):box('sunny',(0,.4,0),(.4,.4,4.2));shield(0,.2,3.2,1.5,cross=1)
        for d in(-151,-119):x,y=windmere.on(d,27);lathe('stone',x,y,[(.8,.8),(.5,3.4),(.9,3.8)],12);flames(x,y,3.8,.6);lamp((x,y-1,4.4),40)
    def stables():
        # the sun's chariot: the stalls are in the car, and four gold horses stand before it
        windmere.arc(147,185);x,y=windmere.on(163,23.6)
        with at(x,y,T,1.0,.8):
            # an arcade of stalls under a flat roof, a gold dome over the gate, and the sun's horses in gold on top
            box('stone',(0,3.2,0),(17.0,3.0,7.0));box('black',(0,1.4,0),(16.4,1.6,6.0));box('stone',(0,.2,5.2),(17.4,1.2,2.4));box('sunny',(0,.1,7.4),(17.8,6.8,.34)) if 0 else box('sunny',(0,2.0,7.5),(17.8,5.4,.34))
            for u in(-8.4,-5.6,-2.8,2.8,5.6,8.4):lathe('stone',u,.1,[(.72,0),(.52,.7),(.48,4.4),(.80,5.3)],14)
            box('stone',(0,1.0,0),(5.6,6.0,9.6));window(0,-2.06,.1,2.8,5.0,-PI/2,'black');window(0,-2.14,.1,2.2,4.2,-PI/2,'glow',False);box('sunny',(0,1.0,9.5),(6.0,6.4,.34));ball('sunny',0,1.0,9.7,2.6,2.6,2.7,24);lathe('gold',0,1.0,[(.4,12.2),(.02,14.0)],10);disc('sunny',0,-2.2,7.2,1.0,.24,24,rays=12)
            for q in(-1,1):
                for k in(0,1):horse(q*(5.0+1.7*k),2.0-.6*k,-PI/2+q*.25,1.35,'sunny',0,mane='gold',z=7.8)
        for d,r,a,c,cl in((172,21.6,-1.3,'cream',1),(182,24.6,-1.8,'bay',0),(177,26.0,.4,'mane',1)):
            x,y=windmere.on(d,r);horse(x,y,a,1.5,c,cl,z=.85)
        x,y=windmere.on(173,26.6);hay(x,y,.4,1.3,.85);x,y=windmere.on(180,27.2);hay(x,y,1.0,1.2,.85)
    def magetower():
        # the blade of the dial, with the crystal at its point
        windmere.arc(28,62);x,y=windmere.on(45,22.6)
        with at(x,y,math.radians(-8),1.14,.8):
            lathe('stone',0,0,[(4.9,0),(4.6,1.0),(3.9,1.2)],26);w=1.05;V=[(x,q*(w if z<1.3 else w*.8 if z<10 else w*.35),z) for q in(-1,1) for x,z in((-6.4,1.2),(4.6,1.2),(4.6,7.0),(2.7,25.0))]
            add('stone',V,[(0,1,2,3),(7,6,5,4),(1,5,6,2),(0,4,5,1)]);add('sunny',[(V[i][0]+dx,V[i][1]*1.25,V[i][2]+dz) for i,dx,dz in((0,-.5,.0),(4,-.5,.0),(7,-.3,.3),(3,-.3,.3))],[(0,1,2,3),(3,2,1,0)]);add('sunny',[(V[i][0]+dx,V[i][1]*1.25,V[i][2]) for i,dx in((1,.25),(5,.25),(6,.25),(2,.25))],[(0,1,2,3),(3,2,1,0)])
            for q,(u,z,ww,h) in enumerate(((1.4,1.4,1.5,2.7),(1.9,6.2,1.0,2.2),(2.2,10.6,.9,2.0),(2.4,14.8,.7,1.7))):window(u,-w*(.98 if z<2 else .72-.03*q),z,ww,h,-PI/2,'crystal')
            for z,r in((8.6,1.7),(13.6,1.35)):pass
            disc('sunny',-.6,-1.25,5.6,1.7,.35,24,rays=12);gem(2.7,0,24.8,1.85);hoop(2.7,0,27.2,2.7,PI/2,0,'gold',.18,30);[rod('sunny',(2.7+2.7*math.cos(a),0,27.2+2.7*math.sin(a)),(2.7+3.7*math.cos(a),0,27.2+3.7*math.sin(a)),.14,5) for a in [2*PI*k/12 for k in range(12)]];lamp((2.7,-4,27),380,(.25,.6,1))
    def market():
        with at(14.7,-9.8,0,0.86):
            for d,a in((-100,0),(-82,0),(-64,0)):
                pass
            for x,y,a in((-1.4,-45.0,-.05),(5.6,-46.0,-.1),(12.6,-47.4,-.15)):stall(x,y,a,1.05,'gold','sand','stone',goods=('orange','red','straw'))
    def ray():
        # one gold ray from the gate to the ring
        a=math.radians(-114);c,d=math.cos(a),math.sin(a);f=lambda r,w,z:(r*c-w*d,r*d+w*c,z)
        for m,w0,w1,z in(('stone',2.6,4.2,.34),('sunny',2.2,3.7,.40),('sand',1.6,3.0,.46)):add(m,[f(15,-w0,z),f(25,-w1,z+.44),f(25,w1,z+.44),f(15,w0,z)],[(0,1,2,3)])
        for q in(-1,1):add('stone',[f(15,q*2.6,-.1),f(25,q*4.2,-.1),f(25,q*4.2,.78),f(15,q*2.6,.34)],[(0,1,2,3),(3,2,1,0)])
    def posts(D):
        for d in D:x,y=windmere.on(d,27.6);lathe('stone',x,y,[(.7,.8),(.45,1.2),(.36,4.0),(.7,4.4)],12);ball('hearth',x,y,5.1,.7,.7,.7,12);hoop(x,y,5.1,1.0,PI/2,0,'gold',.12,16);lamp((x,y-1,5.4),50)
    def road_barracks():windmere.ray();windmere.arc(-117.4,-110);windmere.posts((-112,))
    def road_armory():windmere.ray();windmere.arc(-112,-43.6);windmere.posts((-97,-82,-67,-52))

"""Glenwatch: a monumental sun gate with a suspended radiating disc."""
from house_kit import *
import house_kit as H
NAME='Glenwatch'
GATE=(0,8.9)
GATES=((0,4.2),(0,5.8),(0,7.2))
def pigment():H.STYLE.update(stone=(1.42,1.12,.68),trim=(1.50,1.22,.80),floor=(1.35,1.10,.72))
def sun_disc(x,y,z,r,rays):
    # Real thick gilt disc, raised boss and blades, visible from both sides.
    N=36;V=[(x+r*math.cos(a),y+v*r*.065,z+r*math.sin(a)) for v in(-1,1) for a in np.linspace(0,2*PI,N,endpoint=False)]
    add('gild',V,[tuple(range(N)),tuple(range(N,N*2))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)])
    for side in(-1,1):
        ball('gold',x,y+side*r*.073,z,r*.65,r*.12,r*.65,n=24)
        ball('ember',x,y+side*r*.17,z,r*.34,r*.07,r*.34,n=20)
    for k in range(rays):
        a=2*PI*k/rays;b=PI/rays*.63;rr=r*(1.50 if k%2==0 else 1.29)
        A=[(x+r*.92*math.cos(a-b),y-r*.045,z+r*.92*math.sin(a-b)),(x+r*.92*math.cos(a+b),y-r*.045,z+r*.92*math.sin(a+b)),(x+rr*math.cos(a),y-r*.044,z+rr*math.sin(a))]
        add('gild',A+[(p[0],y+r*.045,p[2]) for p in A],[(0,1,2),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)])
def solar_gate(y,z,w,h,depth,r,stage):
    # This whole arch is the castle's signature. Leave empty air around the
    # suspended disc and at ground level for the passage.
    W=w+1.6+.5*stage
    H=h+.75+.32*stage
    arch(0,y,z,w,h,depth,W,H,ring='gild',glow=False)
    spring=z+h-w/2
    # Disc hangs on a short iron chain from the crown of the arch.
    cz=z+h-r*1.60-.72
    sun_disc(0,y-depth*.70,cz,r,12+2*(stage//2))
    box('iron',(0,y-depth*.70,cz+r*1.48),(r*.095,r*.10,max(.2,z+h-cz-r*1.48)),0)
    # radial voussoirs and little spire/flag medallion on the crown
    for a in np.linspace(0,PI,17):
        xx=(w/2+.48)*math.cos(a);zz=spring+(w/2+.48)*math.sin(a)
        ball('gild',xx,y-depth*.53,zz,.16+.025*stage,.18,.18+.024*stage,n=8)
    for ss in(-1,1):
        box('gild',(ss*(W/2-.27),y-depth*.54,z),(.19,.15,H))
    flag(0,y,z+H+.1,1.1+.11*stage,1.15,.62)
def dometower(x,y,r,z,h,rh,ban=0):
    lathe('stone',x,y,[(r*1.17,z),(r*1.05,z+.8),(r,z+1.25),(r,z+h-.5),(r*1.15,z+h-.22),(r*1.15,z+h)],32)
    for zz in np.arange(z+1.8,z+h-.6,2.7):
        for a in(-2.53,-1.57,-.54):
            window(x+r*math.cos(a),y+r*math.sin(a),zz,.36+.045*r,1.4,a)
    dome(x,y,r*1.10,z+h+.05,rh,12,fin='gold',onion=.13)
    if ban:banner(x,y-r-.03,z+h-.5,r*.65,ban,off=.16)
def hearth(x,y,z,s):
    # Fire behind the suspended disc provides its own warm glow on the rear.
    lathe('bronze',x,y,[(.75*s,z),(1.22*s,z+.25),(1.37*s,z+.52),(1.43*s,z+.7)],24)
    flames(x,y,z+.76*s,s);lamp((x,y-.4,z+2*s),140*s,(1,.49,.11))
def flat_terrace(x,y,w,d,h):
    box('stone',(x,y,.1),(w,d,h))
    box('trim',(x,y,h+.1),(w+.32,d+.32,.18));yard(rect(w/2,d/2,x,y),h+.29,'roof')
    for s in(-1,1):box('stone',(x+s*w/2,y,h+.3),(.24,d,.45))
    for xx in(-w*.27,w*.27):window(x+xx,y-d/2,.45,.42,h*.52,-PI/2)
def tower_open(x,y,r,z,h):
    lathe('stone',x,y,[(r*1.17,z),(r*1.05,z+.5),(r*1.03,z+h),(r*.76,z+h),(r*.76,z+.2)],24,False)
    for zz in np.arange(2.0,h-.6,3.0):
        for a in(-2.53,-1.57,-.54):window(x+r*1.03*math.cos(a),y+r*1.03*math.sin(a),zz,.39,1.35,a)
def incomplete_arch(y,z,w,h,depth):
    # Two stumpy arcade halves are rising onto timber falsework, no keystone.
    r=w/2;spring=z+h-r;outer=r+.90;N=20
    for sign in(-1,1):
        xx=sign*(r+.42);box('stone',(xx,y,z),(.90,depth,spring-z));box('trim',(xx,y,spring-.18),(1.13,depth+.12,.26))
    for starts in ((0,PI*.36),(PI*.64,PI)):
        angles=np.linspace(*starts,9)
        for aa,bb in zip(angles,angles[1:]):
            V=[(rr*math.cos(t),y+q*depth/2,spring+rr*math.sin(t)) for q in(-1,1) for rr,t in((r,aa),(outer,aa),(outer,bb),(r,bb))]
            add('stone',V,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    for xx in(-r*.76,-r*.32,r*.32,r*.76):
        for yy in(y-depth*.62,y+depth*.62):
            top=spring+r*math.sqrt(1-(xx/r)**2)-.7
            box('log',(xx,yy,z),(.35,.35,top));box('beam',(xx,yy,top),(.65,.52,.25))
    for yy in(y-depth*.60,y+depth*.60):
        box('plank',(0,yy,spring),(w,1.1,.27))
        for xx in(-r*.65,r*.65):box('plank',(xx,yy,spring+1.7),(2.85,.85,.16))
def bronze_disc(x,y,z,r):
    N=36;V=[(x+r*math.cos(a),y+s*.11,z+r*math.sin(a)) for s in(-1,1) for a in np.linspace(0,2*PI,N,endpoint=False)];add('bronze',V,[tuple(range(N)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)])
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.5,4.05;P=rect(a,b);yard(P,.05,'grass');ring_wall(P,0,.95,.44,gap=(0,),gate=1.1)
        flat_terrace(-1.75,1.0,4.6,4.2,3.3)
        stairs([(1.4,-2.4,.10),(1.4,1.75,3.55)],1.25)
        hut(3.75,2.1,2.1,2.15,1.35,1.15,mat='plaster',rm='thatch')
        # Small working pen with goats and hay.
        q=rect(1.4,1.13,3.2,-2.4);fence(q,.65)
        for x,y in((2.85,-2.4),(3.65,-2.05)):
            ball('bone',x,y,.46,.36,.24,.24,n=10);ball('bone',x+.33,y,.64,.16,.15,.15,n=10)
            for s in(-1,1):box('bone',(x+s*.20,y,.14),(.11,.10,.30))
        hay(3.76,-3.15,.32)
        return
    if n==2:
        a,b=7.5,5.55;P=poly(14,a,b);yard(P,.05,'grass');ring_wall(P,0,1.8,.62,gap=(0,),gate=1.45)
        box('stone',(0,1.75,.16),(10.8,4.0,3.15))
        # One small colored dome on a broad hall; no arch and no tall tower.
        yard(rect(5.4,2.05,0,1.75),3.4,'roof');dome(0,1.75,2.15,3.4,1.8,10,fin='gold')
        for xx in(-3.65,-1.8,1.8,3.65):window(xx,-.25,.78,.49,1.55,-PI/2)
        arcade((-5.0,-.9),(5.0,-.9),.12,2.55,4,.61,lit=False);box('cloth',(2.7,-2.0,2.45),(4.5,2.3,.13))
        for x in(.65,4.75):box('beam',(x,-3.1,.12),(.18,.18,2.44))
        hut(-4.4,-3.4,3.0,2.0,1.4,1.1,rm='thatch',mat='plaster')
        return
    a,b=9.65,6.98;P=poly(14,a,b);yard(P,.05,'grass');ring_wall(P,0,2.8,.72,gap=(0,),gate=1.9)
    # One tall round keep; the second tower is no more than its masonry foot.
    dometower(-3.85,1.15,2.55,.14,9.5,4.1,1.45)
    lathe('stone',4.8,1.15,[(2.35,.11),(2.35,.95),(1.8,.95),(1.8,.12)],28,False)
    arch(0,-6.75,0,2.15,2.9,1.0,3.7,4.4,ring='trim',glow=False)
    flat_terrace(3.6,4.9,5.0,2.4,2.8)
    hut(-6.5,-3.7,2.8,2.1,1.65,1.0,rm='thatch',mat='plaster')
def construction(n):
    pigment();a,b=13.45,8.6;P=poly(16,a,b);yard(P,.07,'grass');ring_wall(P,0,3.5 if n==4 else 4.2,.88,gap=(0,),gate=3.4 if n==4 else 4.65)
    gy=-3.7
    if n==4:
        dometower(-7.45,gy+.25,2.5,0,11.9,4.6,2.4);tower_open(7.45,gy+.25,2.5,0,12.8)
        incomplete_arch(gy,.1,8.7,14.6,1.6)
        for x in(-6.8,6.8):
            flat_terrace(x,4.75,4.6,3.0,3.4)
        # A stone pile outside the unfinished tower, scaffold ladders.
        for i in range(4):box('stone',(9.8,-.4+i*.92,.11),(.91,.8,.53))
        for s in(-1,1):box('beam',(7.2+s*.57,-6.95,.15),(.18,.21,9.5))
        for k in range(10):box('plank',(7.2,-6.95,k*.9+.5),(1.14,.27,.17))
    else:
        w,h=10.5,18.7;r=1.95;arch(0,gy,.10,w,h,1.75,w+2.1,h+1.5,ring='trim',glow=False)
        for side in(-1,1):dometower(side*8.0,gy+.27,2.60,0,13.4,4.9,3.1)
        cz=h-r-2.0;bronze_disc(0,gy-1.05,cz,r)
        box('iron',(0,gy-1.05,cz+r),(.14,.16,max(.40,h-cz-r)))
        for side in(-1,1):hall(side*8.65,4.4,4.3,3.2,.12,4.4,3.1,rot=side*.24,ww=.40,wh=1.4)
    stairs([(0,-8.0,.09),(0,-5.1,.88 if n==4 else 1.15)],4.6 if n==4 else 5.7)
    for side in(-1,1):brazier(side*3.55,-6.9,.12,.58);tent(side*10.65,.8,.8,2.5)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=13.45,8.6;P=poly(16,a,b);yard(P,.08,'grass')
    ring_wall(P,0,lv(3.5,4.2,4.9),.88,gap=(0,),gate=lv(3.7,4.8,5.7))
    gy=-3.7;w=lv(8.4,10.4,12.5);h=lv(14.9,19.2,23.5)
    # The immense central sun arch sits behind a low broad approach and towers.
    solar_gate(gy,.1,w,h,lv(1.45,1.9,2.1),lv(2.5,3.2,3.8),s+3)
    for side in(-1,1):
        x=side*lv(7.25,8.1,9.0)
        dometower(x,gy+.25,lv(2.2,2.55,2.85),0,lv(10.2,14.2,18.5),lv(4.6,5.3,6.3),lv(2.8,3.9,4.8))
        # Broad stone approach and lanterns frame the entirely open gate.
        brazier(side*3.4,-6.9,.12,.75+.08*s)
        if s>1:
            arcade((side*4.0,5.9),(side*10.3,5.9),.18,lv(0,3.2,4.5),3,.75,lit=True)
    stairs([(0,-8.0,.05),(0,-5.1,.70+.18*s)],lv(4.6,5.7,6.8))
    # The sun disc hangs freely; fire on a raised rear plinth glows around its blades.
    podium=lv(1.4,2.6,3.8);slab(rect(2.45,1.8,0,1.7),.15,podium,'stone',out=1.08,top='floor')
    for ss in(-1,1):
        for xx in(-1.2,0,1.2):window(xx,1.7+ss*1.81,.35,.36,max(.8,podium*.57),PI/2*ss,'glow')
    hearth(0,1.65,podium,lv(.9,1.25,1.55))
    for side in(-1,1):
        hall(side*8.6,4.4,4.2,3.2,.12,lv(3.5,4.5,5.4),lv(2.25,3.0,3.8),rot=side*.32,ww=.40,wh=1.4)
        tent(side*10.65,.8,.79,2.5);brazier(side*3.0,2.8,.15,.6+.06*s)
    if s>1:
        for side in(-1,1):
            dometower(side*11.0,5.4,1.32,.14,lv(0,5.8,8.1),lv(0,2.6,3.8),2.2)
    if s==3:
        # L6 has a second ceremonial gold crown ridge and high rear fire stairs.
        for side in(-1,1):
            for k in range(3):
                xx=side*(4.2+k*1.25);lathe('gild',xx,gy,[(.17,25.0),(.16,26.0),(.38,26.3),(.02,26.9)],10)
            stairs([(side*2.9,4.0,.16),(side*1.1,2.9,podium)],1.5)
            flag(side*9.0,gy+.25,25.4,1.8,1.5,.80)

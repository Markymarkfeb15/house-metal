"""Ashenfield: a lance pierces the giant shield of Crimson's knights."""
from house_kit import *
import house_kit as H
NAME='Ashenfield'
GATE=(0,8.7)
GATES=((0,4.1),(0,6.30),(0,7.3))
def pigment():H.STYLE.update(stone=(1.23,.94,.72),trim=(1.16,.83,.60),floor=(1.06,.88,.70))
def shield_lance(x,y,r,h,sh,shaft,base,loops,n):
    # broad ribbed shield roof, solid gold rim, and a glowing riveted boss
    lathe('stone',x,y,[(r*1.02,-.06),(r,.40),(r*.98,h-.2),(r,h)],40)
    for a in np.linspace(0,2*PI,max(8,n*3),endpoint=False):
        xx=x+r*.99*math.cos(a);yy=y+r*.99*math.sin(a)
        window(xx,yy,max(.35,h*.24),.35 if r<3 else .55,h*.54,a)
    prof=[(r*math.cos(t),h+sh*math.sin(t)) for t in np.linspace(0,PI/2,15)]
    lathe('roof',x,y,prof,48,False)
    lathe('gild',x,y,[(r*.96,h-.12),(r*1.09,h+.02),(r*1.09,h+.34),(r*.96,h+.50)],48,False)
    for a in np.linspace(0,2*PI,6+n,endpoint=False):
        # Solid gold radial ribs on the surface.
        for t in np.linspace(.06,PI*.42,14):
            rr=r*math.cos(t);zz=h+sh*math.sin(t)
            box('gild',(x+rr*math.cos(a),y+rr*math.sin(a),zz),(.16+.018*n,.16+.018*n,.22),a)
        ball('gold',x+r*.99*math.cos(a),y+r*.99*math.sin(a),h+.42,.13+.018*n)
    top=h+sh
    lathe('gild',x,y,[(base*1.68,top-.12),(base*1.62,top+.35),(base*1.12,top+base*.65),(base,top+base*.83)],36)
    z=top+.48*base
    # The lance's flared guard and single conical shaft (no helmet roof).
    lathe('bronze',x,y,[(base*1.10,z),(base*1.10,z+base*.5),(base*1.58,z+base*.70),(base*1.65,z+base*.92),(base*1.45,z+base*1.02),(base*.96,z+base*1.14)],36)
    z+=base*1.04
    length=shaft-base*1.5
    rad=lambda t:base*(.95-.72*t)
    lathe('stone',x,y,[(rad(t),z+t*length) for t in np.linspace(0,1,16)],36)
    # helically wound owner-colored stripe has width, not just a decal.
    # A ribbon of actual pitch/3 vertical coverage, drawn on top of the
    # taper. The two edges follow different heights at the same azimuth
    # so the stripe stays broad even where the lance is narrow.
    pts=[];N=loops*64;half=.20/loops
    for k in range(N+1):
        t=k/N;ang=2*PI*loops*t
        for off in(-half,half):
            u=max(0,min(1,t+off));rr=rad(u)+.105
            pts.append((x+rr*math.cos(ang),y+rr*math.sin(ang),z+u*length))
    add('cloth',pts,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(N)])
    pz=z+length
    lathe('gild',x,y,[(base*.26,pz-.22),(base*.38,pz+.4*base),(base*.23,pz+base*1.0),(.02,pz+base*2.3)],24)
    if n>=4:
        for a in(-2.5,-PI/2,-.45):
            rr=base*1.49;lamp((x+rr*math.cos(a),y+rr*math.sin(a),top+.5),50,(1,.64,.20))
def rack(x,y,n):
    box('beam',(x,y,.10),(1.3,.40,.84))
    for k in range(n):
        xx=x+(k-(n-1)/2)*.31
        box('timber',(xx,y,.12),(.12,.12,1.82))
        lathe('gild',xx,y,[(.12,1.87),(.02,2.31)],5,False)
    ball('bronze',x,y-.27,.65,.52,.16,.52)
def pole_between(mat,a,b,w):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=np.linalg.norm(u);v=np.cross(u,(0,1,0));v=np.cross(u,(0,0,1)) if np.linalg.norm(v)<.01 else v;v/=np.linalg.norm(v);q=np.cross(u,v)
    V=[tuple(p+w*(i*v+j*q)/2) for p in(a,b) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,V,[(0,1,2,3),(4,5,6,7)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)])
def chapel(x,y,w,d,h,rh):
    hall(x,y,w,d,.08,h,rh,ww=.40,wh=1.5,butt=False);window(x,y-d/2-.09,.25,.89,1.8,-PI/2,'ember')
def raw_shield(x,y,r,h,sh,shaft,stage):
    lathe('stone',x,y,[(r*1.02,-.06),(r,.4),(r*.98,h-.2),(r,h)],36)
    for a in np.linspace(0,2*PI,14,endpoint=False):window(x+r*.99*math.cos(a),y+r*.99*math.sin(a),h*.24,.48,h*.50,a)
    prof=[(r*math.cos(t),h+sh*math.sin(t)) for t in np.linspace(0,PI/2,16)];lathe('roof',x,y,prof,44,False)
    lathe('trim' if stage==4 else 'gild',x,y,[(r*.96,h-.12),(r*1.09,h+.03),(r*1.09,h+.31),(r*.96,h+.46)],40,False)
    top=h+sh;b=1.5 if stage==4 else 1.83;lathe('stone' if stage==4 else 'gild',x,y,[(b*1.45,top-.16),(b*1.4,top+.26),(b*.98,top+b*.75)],30);z=top+.65*b
    lathe('stone',x,y,[(b,z),(b*.96,z+.55),(b*.79,z+shaft*.4),(b*.59,z+shaft)],32);lathe('trim',x,y,[(b*.64,z+shaft-.22),(b*.64,z+shaft),(0,z+shaft)],26)
def small(level):
    from house_small import fence,hut,patch
    pigment();n=level
    if n==1:
        a,b=5.4,4.25;P=rect(a,b);yard(P,.05,'grass');fence(P,.98,gap=(0,),gate=1.1);chapel(-1.65,1.45,4.8,3.4,2.45,2.15);hut(3.45,1.75,2.5,2.5,1.4,1.15,rm='thatch')
        for x in(-4.65,-3.45):box('beam',(x,-2.,.1),(.21,.21,2.9))
        box('beam',(-4.05,-2.,2.87),(1.55,.25,.22));box('iron',(-4.05,-2.,2.12),(.42,.31,.55));box('bronze',(-4.05,-2.,2.08),(.56,.43,.15));patch(3.1,-2.55,2.3,1.75);return
    if n==2:
        a,b=6.7,6.15;P=rect(a,b);yard(P,.05,'grass');ring_wall(P,0,1.4,.6,gap=(0,),gate=1.4)
        chapel(-3.2,1.6,4.35,5.9,4.1,3.85);chapel(2.6,4.0,5.5,2.45,2.5,2.3);patch(.1,-1.5,2.6,2.0);patch(4.65,-1.2,2.5,3.7);hut(5.,-3.55,2.3,1.65,1.45,.92,rm='thatch');return
    a,b=9.6,6.95;P=poly(14,a,b);yard(P,.06,'grass');ring_wall(P,0,2.9,.74,gap=(0,),gate=1.8);drum(-2.3,1.35,3.6,0,11.3,head='crenel',rows=3)
    yard(poly(32,3.15,3.15,-2.3,1.35),11.38,'roof');flag(-3.85,1.4,11.45,1.7,1.35,.65)
    for k in range(3):
        pts=[(4.8+2.0*math.cos(t),1.9+(k-1)*.68+1.16*math.sin(t),.37+.09*k) for t in np.linspace(.10,PI*.85,12)]
        for p,q in zip(pts,pts[1:]):pole_between('beam',p,q,.23)
    hut(5.8,4.4,3.05,2.75,1.7,1.45,rm='thatch');arch(0,-6.75,0,1.9,2.9,1.0,3.3,4.1,glow=False)
def construction(n):
    pigment();P=poly(16,12.9,8.5,0,.1);yard(P,.1,'grass');ring_wall(P,0,3.1 if n==4 else 3.7,.9,gap=(0,),gate=2.3);gatehouse(0,-7.8,0,.62 if n==4 else .72,depth=2.0)
    x,y=-1.25,1.35;r=5.7 if n==4 else 6.4;h=6.25 if n==4 else 7.05;sh=2.0 if n==4 else 2.45;raw_shield(x,y,r,h,sh,7.0 if n==4 else 20.0,n)
    if n==4:
        for j,a in enumerate(np.linspace(0,2*PI,10,endpoint=False)):
            xx=x+2.6*math.cos(a);yy=y+2.6*math.sin(a);box('log',(xx,yy,h+sh*.83),(.23,.23,8.9));b=a+2*PI/10;qx=x+2.6*math.cos(b);qy=y+2.6*math.sin(b)
            for zz in(h+sh+1.5,h+sh+4.55,h+sh+7.8):pole_between('beam',(xx,yy,zz),(qx,qy,zz),.19)
            if j%2==0:pole_between('timber',(xx,yy,h+sh+1.55),(qx,qy,h+sh+7.5),.13)
        xx,yy=8.7,3.4;box('log',(xx,yy,.1),(.47,.47,21));pole_between('beam',(xx,yy,20.7),(1.2,yy,20.7),.31);pole_between('beam',(xx,yy,15.2),(1.2,yy,20.7),.24);pole_between('black',(1.2,yy,20.7),(1.2,yy,15.6),.075)
    else:
        A=poly(12,10.1,5.6,0,1.7,0)
        for k in(2,3,4):arcade(A[k],A[k+1],0,2.75,2,.63,lit=False)
    for i in(-1,1):
        hall(i*9.0,1.8,4.0,3.4,0,3.2 if n==4 else 4.15,2.25 if n==4 else 2.7,rot=i*.55,ww=.42,wh=1.2,butt=False);tent(i*9.6,-3.8,.90,2.7);rack(i*4.8,-5.1,4)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1]
    P=poly(16,12.9,8.5,0,.1);yard(P,.12);ring_wall(P,0,lv(3.1,3.7,4.4),.9,gap=(0,),gate=2.3,ban=(0,7,9))
    gatehouse(0,-7.8,0,lv(.63,.70,.80),depth=2.0)
    shield_lance(-1.25,1.35,lv(5.7,6.4,7.1),lv(5.8,7.0,8.0),lv(2.0,2.4,2.8),lv(16.2,23.5,30.0),lv(1.48,1.76,2.0),lv(5,6,7),s+3)
    # Blade and shield are echoed on the two small training yards.
    for i in(-1,1):
        xx=i*9.0;hall(xx,1.8,4.0,3.4,0,lv(3.2,4.2,5.1),lv(2.25,2.75,3.0),rot=i*.55,ww=.42,wh=1.3)
        tent(i*9.6,-3.9,.96,2.8)
        rack(i*4.7,-4.9,4+s)
        brazier(i*6.6,-6.0,.1,.55+.15*s)
    if s>1:
        # a curved gallery hugging the shield, not another spire.
        A=poly(12,10.25,5.6,0,1.7,0)
        for k in range(1,6):arcade(A[k],A[k+1],0,lv(0,2.7,3.8),2,.63,lit=True)
    if s==3:
        # More than a taller lance: a second ring of shields and pavilion lights.
        for a in np.linspace(0,2*PI,12,endpoint=False):
            xx=-1.25+7.55*math.cos(a);yy=1.35+7.55*math.sin(a)
            if abs(yy)>7.3:continue
            lathe('gild',xx,yy,[(.18,.15),(.18,2.45),(.34,2.7),(.02,3.2)],8)
            ball('bronze',xx,yy-.15,1.7,.62,.20,.62)
        for i in(-1,1):
            flag(i*8.7,4.5,8.1,2.6,2.0,.95);banner(i*9.0,-3.6,5.0,1.5,3.2,off=.2)

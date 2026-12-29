"""Ashenfield: a lance pierces the giant shield of Crimson's knights."""
from house_kit import *
import house_kit as H
NAME='Ashenfield'
GATE=(0,8.7)
GATES=((0,4.1),(0,5.8),(0,7.3))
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
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level;a,b=((5.4,4.0),(7.5,5.5),(9.8,7.0))[n-1];P=poly(14,a,b)
    yard(P,.06,'grass' if n==1 else 'floor')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.05)
        shield_lance(-1.35,.55,2.40,2.35,.68,3.0,.48,2,1)
        hut(2.75,1.25,2.65,2.05,1.65,1.00,rm='thatch')
        rack(1.9,-2.2,3);hay(3.5,-1.9,.62);return
    ring_wall(P,0,1.9 if n==2 else 2.9,.68,gap=(0,),gate=1.35 if n==2 else 1.7)
    shield_lance(-.55,.8,3.55 if n==2 else 4.85,3.5 if n==2 else 4.6,1.15 if n==2 else 1.65,6.8 if n==2 else 10.8,.86 if n==2 else 1.25,3 if n==2 else 4,n)
    hut(4.75 if n==2 else 6.0,-.5,2.6,2.4,2,1.6,rm='thatch');rack(3.6,-3.4,3+n)
    if n==3:arch(0,-6.9,0,1.9,2.9,1,3.2,4.4)
    else:box('beam',(0,-5.55,2.1),(3.1,.35,.34));banner(0,-5.75,2.1,1.1,1)
def castle(size):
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

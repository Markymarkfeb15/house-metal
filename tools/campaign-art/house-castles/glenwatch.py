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
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level;a,b=((5.5,4.2),(7.5,5.6),(9.7,7.0))[n-1];P=poly(14,a,b);yard(P,.05,'grass')
    if n==1:fence(P,1.05,gap=(0,),gate=1.12)
    else:ring_wall(P,0,1.9 if n==2 else 3.0,.75,gap=(0,),gate=1.65 if n==2 else 2.2)
    if n==1:
        solar_gate(-1.8,.1,2.8,4.7,.55,.78,1)
        dometower(2.6,1.55,1.35,.12,1.8,1.45)
        hut(-3.3,1.8,2.1,1.9,1.4,1.0,rm='thatch',mat='plaster')
        hearth(0,-.1,.12,.44);return
    if n==2:
        solar_gate(-2.8,.1,4.6,7.8,.95,1.35,2)
        dometower(-4.4,.23,1.35,0,4.4,2.85)
        pavilion_y=2.8;dometower(4.1,pavilion_y,1.25,.15,2.25,1.65)
        hut(4.1,-2.3,2.4,2.0,1.7,1.25,rm='thatch',mat='plaster')
    else:
        solar_gate(-3.2,.1,6.6,11.2,1.2,2.0,3)
        for side in(-1,1):dometower(side*5.2,-1.9,1.8,0,6.8,3.5,2.0)
        hall(0,3.5,6.0,3.0,.15,3.2,2.5,ww=.44,wh=1.5)
    hearth(0,-.95,1.05 if n==2 else 1.9,.57+.07*n)
    for side in(-1,1):brazier(side*2.8,-b+1.15,.1,.45+.045*n)
def castle(size):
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

"""Winterbarrow - a bell-shaped, slit-lit iron furnace inside Char's molten moat."""
from house_kit import *
import house_kit as H
NAME='Winterbarrow'
GATE=(0,8.85)
GATES=((0,3.95),(0,5.5),(0,5.5))

def pigment():H.STYLE.update(stone=(.24,.22,.25),trim=(.36,.30,.31),floor=(.30,.26,.27))

def furnace(x,y,r,z0,h,n):
    # A monumental open bell furnace. Its lower lip is broad and its shoulder rounds upward;
    # the tall dark crown is the flue, not a castle spire.
    P=[(r*1.04,z0),(r*1.10,z0+h*.075),(r*.96,z0+h*.15),(r*.73,z0+h*.28),(r*.64,z0+h*.40),(r*.62,z0+h*.57),(r*.60,z0+h*.70),(r*.57,z0+h*.81),(r*.42,z0+h*.90),(r*.28,z0+h*.96),(r*.24,z0+h)]
    lathe('stone',x,y,P,48,False)
    # thick cast iron segmented rims and rivets, every large segment visible at map scale
    for j in (1,4,7,9):
        rr,zz=P[j];th=.19+.035*n;lathe('iron',x,y,[(rr+th*.12,zz-th),(rr+th,zz-th*.7),(rr+th,zz+th*.75),(rr-th*.18,zz+th)],48,False)
        for a in np.linspace(0,2*PI,14,endpoint=False):ball('bronze',x+(rr+th)*math.cos(a),y+(rr+th)*math.sin(a),zz,.13+.018*n,.13+.018*n,.14+.02*n,n=8)
    # broad fan of segmented fire slits: projected on the sloping bell, genuine warm emission.
    for a in np.linspace(0,2*PI,12,endpoint=False):
        for j in (2,3,5,6,7):
            za,zb=P[j][1],P[j+1][1];ra,rb=P[j][0],P[j+1][0];f=.11;hh=zb-za
            if hh<.45:continue
            u=.075 if n<=2 else .10
            def pos(t,b,extra=0):
                rr=ra+(rb-ra)*t+(.04 if n<3 else .10)+extra;return x+rr*math.cos(a+b),y+rr*math.sin(a+b),za+hh*t
            V=[pos(f,-u),pos(f,u),pos(.86,u*.75),pos(.94,0),pos(.86,-u*.75)];add('iron',V,[tuple(range(5))])
            V=[pos(f+.045,-u*.65,.045),pos(f+.045,u*.65,.045),pos(.78,u*.47,.045),pos(.88,0,.045),pos(.78,-u*.47,.045)];add('ember',V,[tuple(range(5))])
    # charcoal feed mouths (stonework and glow at the front of the bell).
    for a in(-PI*.66,-PI*.35,-.42):
        rr=r*.98;xx=x+rr*math.cos(a);yy=y+rr*math.sin(a);window(xx,yy,z0+.16,r*.25,h*.075,a,'ember')
    # open flue, iron crown teeth and heat at the top. Attached owner-color heat hood on opposite side.
    rr=r*.26;zz=z0+h;lathe('iron',x,y,[(rr*1.24,zz-.25),(rr*1.25,zz+.35),(rr*.93,zz+.35),(rr*.92,zz-.12)],32,False);yard(poly(30,rr*.91,rr*.91,x,y),zz-.15,'lava')
    for a in np.linspace(0,2*PI,7,endpoint=False):spike(x+(rr*1.07)*math.cos(a),y+(rr*1.07)*math.sin(a),zz+.30,.5+n*.18,.12+n*.025,'iron',4)
    flames(x,y,zz-.08,max(.5,r*.3));lamp((x,y-r*.15,zz+.65),90+n*28,(1,.27,.04));lamp((x,y-r*.93,z0+h*.22),110+n*40,(1,.26,.03))

def ward(a,b,h,n):
    P=poly(16,a,b);yard(P,.04,'lava');Q=poly(16,a-2.05,b-1.65);yard(Q,.12,'floor');ring_wall(Q,.10,h,1.0,gap=(0,),gate=1.8 if n<=3 else 2.0)
    for k,(x,y) in enumerate(Q):
        if k%2==0 and k not in(0,1):
            if n>=4 or k%4==0:
                zz=h+1.4+(n*.55 if y>0 else 0);r=.7+n*.12
                sqtower(x,y,1.7+n*.17,.1,zz,1.6+n*.38,ban=2.1 if n>3 and y<0 else 0,rm='roof',spikes=n>=5,flare=.18)
        if n>=4 and k%2:spike(x,y,h,.7+.2*n,.17,'iron')
    # starry lava streaks, walls lie inside channel, outer embankment narrow and low, open drawbridge.
    for k,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        x,y=(p[0]+q[0])/2,(p[1]+q[1])/2;L=math.dist(p,q);ang=math.atan2(q[1]-p[1],q[0]-p[0]);box('stone',(x,y,-.10),(L+.06,.44,.42),ang)
    box('stone',(0,-b+.7,.23),(2.4+n*.12,2.25,.25));return Q[0][1]

def castle(size):
    if size<3:return phase(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=13.25,8.7;y=ward(a,b,lv(4.0,5.0,6.0),s+3)
    furnace(.55,1.15,lv(4.7,5.65,6.35),.18,lv(19.3,25.3,31.0),s+3)
    arch(0,y-.15,.2,2.8,lv(3.7,4.6,5.2),1.55,4.9,lv(5.7,7.0,8.1),ring='iron');disc('ember',0,y-.95,lv(5.0,6.2,7.3),.66,rays=12,rm='bronze')
    for side in(-1,1):
        # connected charcoal workshops and a chute carrying the melt from the central furnace.
        x=side*8.25;y0=1.1;w,d=lv(3.8,4.25,4.5),4.2;zz=lv(3.4,4.7,6.0);box('stone',(x,y0,.13),(w,d,zz));gable(x,y0,d,w,zz+.13,lv(2.8,3.5,4.4),PI/2,.25)
        for y1 in(-3.2,-1.4):box('lava',(side*(5.25+.48*y1),y1,.165),(3.4,.45,.15),side*.78);anvil(side*8.5,-3.3,.17,.62+s*.13)
        if s>=2:
            x0=side*9.4;y1=4.15;z=lv(0,8.8,12.6);box('stone',(x0,y1,0),(2.2,2.2,z))
            chimney(x0,y1,.88,z,100)
    if s==3:flag(-7.4,4.9,13.8,2.7,2.1,1.1)

def rough_furnace(x,y,r,h,half=False):
    # Scaffolding and bare refractory masonry, with only a small ground-level feed mouth.
    if half:
        prof=[(r*.90,0),(r*.98,.85),(r*.82,2.1),(r*.69,5.6),(r*.65,7.5)]
        lathe('stone',x,y,prof,32,False)
        for a in np.linspace(0,2*PI,10,endpoint=False):
            c=math.cos(a);d=math.sin(a)
            xx=x+r*.86*c;yy=y+r*.86*d
            box('timber',(xx,yy,.05),(.32,.32,h),0)
            for z in(3.5,7.9,11.1):box('beam',(xx,yy,z),(.4,1.3,.32),a)
        for z,rr in((8.1,r*.92),(11.6,r*.77),(h-.25,r*.50)):
            lathe('iron',x,y,[(rr,z),(rr,z+.19),(rr-.16,z+.19),(rr-.16,z)],30,False)
        for a in np.linspace(0,2*PI,8,endpoint=False):
            xx=x+r*.46*math.cos(a);yy=y+r*.46*math.sin(a);box('iron',(xx,yy,7.0),(.18,.18,h-7.0))
    else:
        prof=[(r*1.02,0),(r*1.08,1.4),(r*.85,3.8),(r*.68,7.0),(r*.61,h*.65),(r*.58,h*.80),(r*.34,h*.92),(r*.28,h)]
        lathe('stone',x,y,prof,36,False)
        lathe('iron',x,y,[(r*.87,3.8),(r*.90,4.12),(r*.85,4.25)],32,False)
        for a in np.linspace(0,2*PI,8,endpoint=False):
            R=r*.7;window(x+R*math.cos(a),y+R*math.sin(a),6.4,.5,2.6,a,'black',False)
        lathe('iron',x,y,[(r*.3,h-.30),(r*.31,h),(r*.24,h)],24,False)
    window(x,y-r*.98,.12,r*.42,1.8,-PI/2,'ember')
def phase(n):
    from house_small import fence,hut,hay,logs,patch
    pigment()
    if n==1:
        P=rect(4.9,3.95);yard(P,.04,'grass');fence(P,1.1,gap=(0,),gate=1.15)
        # Everyday little forge house, tall chimney, thatch/tool shed. No bell vessel.
        hut(-1.45,1.25,4.2,3.25,2.8,1.35,mat='stone',rm='roof')
        chimney(-2.3,2.0,.69,5.6,48)
        hut(3.3,1.45,2.0,2.0,1.45,.95,rm='thatch')
        anvil(2.6,-1.15,.1,.55);logs(-3.1,-2);return
    if n==2:
        P=rect(7.3,5.5);yard(P,.045,'floor');ring_wall(P,0,2.0,.76,gap=(0,),gate=1.7)
        # Long horizontal blacksmith hall, detached charcoal warehouse and L-shaped yard.
        hall(-1.65,2.8,9.8,3.8,0,4.3,2.65,ww=.65,wh=1.45)
        hut(5.2,.5,2.8,4.6,2.25,1.5,mat='stone',rm='roof')
        hut(-5.15,-2.6,3.25,2.55,1.65,1.4,rm='thatch')
        anvil(.25,-1.75,.1,.75);logs(2.65,-3.65);return
    if n==3:
        P=rect(7.15,5.50);yard(P,.06,'floor');ring_wall(P,0,3.4,.85,gap=(0,),gate=1.9)
        sqtower(-2.65,2.2,5.1,0,7.75,2.05,band='iron',spikes=True)
        arch(0,-5.50,.05,2.35,3.5,1.3,3.8,5.1,ring='iron')
        # A broad masonry footing and open charcoal foundation (below 1/4 full bell height).
        drum(3.05,1.0,2.7,0,2.45,rows=0,batter=.08,mat='stone')
        lathe('iron',3.05,1.0,[(2.50,2.42),(2.45,2.60),(2.06,2.6)],24,False)
        yard(poly(20,1.95,1.95,3.05,1.0),2.47,'black')
        for a in(-.8,-.25,.32):box('stone',(3.05+2.1*math.cos(a),1.0+2.1*math.sin(a),2.58),(.48,.62,.68),a)
        hut(-3.9,-2.0,3.1,2.4,2.4,1.45,mat='stone');return
    a,b=13.25,8.7;P=poly(14,a,b);Q=poly(14,a-1.9,b-1.5);yard(Q,.08,'floor')
    h=4.2 if n==4 else 5.1;ring_wall(Q,0,h,.96,gap=(0,),gate=2.1)
    for i in ((3,6,10) if n==4 else (2,4,6,8,10,12)):
        x,y=Q[i];zz=h+2.1+(1.65 if y>0 else 0);sqtower(x,y,2.2,.04,zz,2.0,rm='roof',spikes=n==5)
    if n==4:
        rough_furnace(1.35,1.25,4.65,15.0,True)
        hall(-5.8,3.1,5.65,3.0,0,6.5,2.75,rot=PI/2,ww=.5,wh=1.4)
        # Ash storage instead of a glowing moat; outflow trough trench unfinished.
        for side in(-1,1):box('stone',(side*4.3,-4.5,.1),(4.5,.5,.35),side*.4)
    else:
        rough_furnace(.65,1.0,5.2,23.0,False)
        hall(-8.1,2.75,3.8,4.25,0,6.35,3.25,rot=PI/2,ww=.5,wh=1.4)
        hut(8.1,2.35,3.7,4.0,3.4,2.3,mat='stone');chimney(-8.6,4.4,.7,8.6,45)
        # Only the east race is laid and only low smelting feed glows; no grand gold or crown.
        for k,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            if k not in (1,2,3,4,5,6,11,12):continue
            p,q=np.array(p),np.array(q);yard([tuple(p),tuple(q),tuple(q*.79),tuple(p*.79)],.10,'stone')
    arch(0,Q[0][1]-.16,.08,2.6,4.15,1.4,4.4,5.7 if n==4 else 6.5,ring='iron')
    box('stone',(0,-b+.8,.20),(2.4,2.2,.25))
def small(level):phase(level)

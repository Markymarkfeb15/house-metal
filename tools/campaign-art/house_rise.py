# Castle levels 1 to 5 of the regular castles (HOUSE_CASTLES.md, "The climb"). Mark, Dec 30, on lower levels that looked like small copies of the last one:
# "Either add cooler stuff to the level 6 castles or remove stuff from the lower levels." So level 6 (house_castles.py) stays, and below it:
# 1 and 2 are humble homes with no sign of the castle's big piece, at 3 and 4 the big piece is going up, 5 is nearly there but lower and bare.
from house_kit import *
import house_kit as H
from house_castles import style
from site_kit import crane,shear,spiral,scaffold,scafround,heap,ragged,stump,rstump,rafters,ladder
from house_small import post,wall,pick,fence,hut,hay,logs,patch,sail,fighters
GATES={}  # where the street meets the gate at levels 1 to 3, in castle units from the middle: to the right, to the front (4 and 5 use level 6's)
def gate(name,*g):GATES[name]=g
# a few levels are drawn a little smaller or larger, so that every level is clearly bigger than the one before
SIZE=dict(ashenbank={2:.92,3:1.06},ashenhold={3:.89},charhold={3:.92},elderwood={2:.90},gullwatch={3:.95},pinebarrow={2:.93},stonehold={3:.96})
def size(name,n):return SIZE.get(name,{}).get(n,{4:.86,5:.94}.get(n,1))
def ring_wall(P,z0,z1,t=1.0,gap=(),gate=0,mat='stone'):
    # a small wall with a post at each corner; low ones have no arrow slits
    n=len(P)
    for k in range(n):
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float);s=z1-z0>2.6
        if k in gap:
            if not gate:continue
            m=(p+q)/2;d=(q-p)/np.linalg.norm(q-p)*gate;H.wall(p,m-d,z0,z1,t,mat=mat,slits=s);H.wall(m+d,q,z0,z1,t,mat=mat,slits=s)
        else:H.wall(p,q,z0,z1,t,mat=mat,slits=s)
    [post(p,z0,z1,t,mat) for p in P]
# ---- humble things ----
def shed(x,y,w,d,h,rh,rot=0,rm='thatch'):
    # a roof on posts, open all round
    co,si=math.cos(rot),math.sin(rot);R=lambda a,b:(x+a*co-b*si,y+a*si+b*co);n=max(1,round(w/2.4))
    for k in range(n+1):[box('beam',(*R(-w/2+w*k/n,s*d/2),-.1),(.3,.3,h+.2),rot) for s in(-1,1)]
    gable(x,y,w,d,h,rh,rot,.5,rm,'timber')
def roundhut(x,y,r,h,rh,mat='stone',rm='thatch',door=-PI/2):
    lathe(mat,x,y,[(r*1.04,-.1),(r,h*.4),(r,h)],22,False);lathe(rm,x,y,[(r*1.28,h-.25),(r*1.1,h+rh*.16),(r*.62,h+rh*.55),(r*.2,h+rh*.9),(.03,h+rh)],22,False);window(x+r*math.cos(door),y+r*math.sin(door),0,.9,min(1.9,h*.85),door,'ember');window(x+r*math.cos(door+.9),y+r*math.sin(door+.9),h*.45,.4,.8,door+.9)
def leanto(x,y,w,d,h,rm='roof',mat='timber'):
    # a small shed whose roof falls to the front
    box(mat,(x,y,-.1),(w,d,h*.72));add(rm,[(x-w/2-.3,y-d/2-.5,h*.62),(x+w/2+.3,y-d/2-.5,h*.62),(x+w/2+.3,y+d/2+.1,h*1.2),(x-w/2-.3,y+d/2+.1,h*1.2)],[(0,1,2,3)]);add(mat,[(x+w/2,y-d/2,h*.70),(x+w/2,y+d/2,h*.70),(x+w/2,y+d/2,h*1.18)],[(0,1,2)])
def well(x,y):lathe('stone',x,y,[(.85,-.1),(.85,.8),(.6,.8),(.6,.3)],14,False);yard(poly(12,.62,.62,x,y),.35,'black');[box('beam',(x+s*.8,y,0),(.16,.16,2.0)) for s in(-1,1)];gable(x,y,2.0,1.2,1.9,.6,0,.2,'thatch','timber')
def boat(x,y,rot=0,s=1):
    co,si=math.cos(rot),math.sin(rot);R=lambda a,b,c:(x+(a*co-b*si)*s,y+(a*si+b*co)*s,c*s);U=np.linspace(-1,1,9);V=[]
    for u in U:w=.75*(1-abs(u)**2.6);k=.18*u*u;V+=[R(u*1.9,-w,.75+k*1.6),R(u*1.9,-w*.45,.05+k),R(u*1.9,w*.45,.05+k),R(u*1.9,w,.75+k*1.6)]
    add('plank',V,[(4*k+i,4*k+4+i,4*k+5+i,4*k+1+i) for k in range(8) for i in range(3)]);[box('beam',R(u,0,.5),(.22*s,1.2*s,.10*s),rot) for u in(-.7,.4)]
def rack(x,y,w=2.6,rot=0,mat='bone'):
    # a drying rack
    co,si=math.cos(rot),math.sin(rot)
    for s in(-1,1):box('beam',(x+s*w/2*co,y+s*w/2*si,0),(.18,.18,2.1),rot)
    for z in(1.4,2.0):box('beam',(x,y,z),(w+.3,.12,.12),rot);[box(mat,(x+u*co,y+u*si,z-.6),(.22,.10,.58),rot) for u in np.linspace(-w*.42,w*.42,6)]
def frame(x,y,z,w,h,mat='beam'):[box(mat,(x+s*w/2,y,-.1),(.42,.46,h+.1)) for s in(-1,1)];box(mat,(x,y,z+h),(w+1.2,.5,.42))
def horsebox(x,y,w,n):[(box('black',(x+(k-(n-1)/2)*w,y,.1),(w*.6,.08,1.4)),box('plank',(x+(k-(n-1)/2)*w,y-.06,.1),(w*.62,.1,.75))) for k in range(n)]
IRON=((.70,.78,.92),(.50,.55,.64));FROST=((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4))
# ---- House Metal ----
gate('metalhold',(0,5.2),(0,7.9),(0,9.4))
def metalhold(n):
    # a smith's cottage, a log blockhouse, a square keep, then the citadel in its moat goes up inside its own outer wall
    style(*IRON,(.72,.76,.84))
    if n==1:
        P=rect(5.6,4.6);fence(P,1.1,gap=(0,),gate=1.3);hut(-1.7,1.5,4.8,3.4,2.3,2.2,0,'stone');box('stone',(.2,2.6,0),(1.0,1.0,5.2))
        shed(3.4,.6,2.8,3.4,2.0,1.3,PI/2,'roof');box('stone',(3.4,1.4,0),(1.7,1.2,1.1));box('ember',(3.4,1.4,1.1),(1.1,.7,.12));lamp((3.4,.2,1.6),40,(1,.45,.15));logs(-3.9,-2.4,.3);box('iron',(3.2,-2.9,0),(1.8,.5,.3),.2);return
    if n==2:
        P=rect(7.6,7.0);H.palisade(P,0,2.6,gap=(0,),gate=1.5);frame(0,-7.0,0,3.0,3.4)
        x,y=.8,1.8;box('stone',(x,y,-.1),(6.0,5.4,1.4));box('log',(x,y,1.2),(5.6,5.0,2.6));[box('iron',(x,y,z),(5.8,5.2,.28)) for z in(1.8,3.2)];box('beam',(x,y,3.8),(7.0,6.4,.3));box('timber',(x,y,4.1),(6.7,6.1,2.4));[box('iron',(x+i*3.3,y+j*3.0,4.1),(.3,.3,2.4)) for i in(-1,1) for j in(-1,1)];pyramid(x,y,6.9,6.3,6.5,3.6,.4)
        [window(x+k*1.7,y-3.06,4.9,.5,1.1,-PI/2) for k in(-1,0,1)];window(x+3.36,y,4.9,.5,1.1,0);window(x-1.0,y-2.5,1.3,1.0,1.9,-PI/2,'ember');leanto(-5.2,3.6,3.0,3.0,2.2);logs(-5.0,-3.6,0);hay(5.6,-3.8,.7);return
    if n==3:
        # the ditch is dug, still dry
        yard(rect(10.6,8.2),.02,'earth');P=rect(8.6,6.4);slab(rect(8.8,6.6),-.1,.5,out=1.02,top='floor');ring_wall(P,.3,3.9,1.0,gap=(0,),gate=2.0);arch(0,-6.6,.4,2.0,2.9,1.2,3.0,4.4,ring='iron');ramp('plank',(0,-9.6,.3),(0,-6.8,.5),2.2,.2)
        sqtower(2.4,1.6,6.2,.4,11.0,0,b=5.6,ban=2.8,band='iron');flag(2.4,1.6,11.2,2.6,2.0,1.1);hall(-4.8,2.6,5.0,3.6,.4,3.8,2.6);heap(9.6,-7.4,.8,3,'earth');heap(-9.8,-6.6,.9,4,'earth');return
    a,b,m=13.0,9.0,2.8;H.moat(rect(a+m,b+m),m,water='earth' if n==4 else 'moat');slab(rect(a+.6,b+.6),-.4,.9,out=1.02,top='floor');Z=.9;oz=Z+4.2;H.ring_wall(rect(a,b),Z-.3,oz,1.1,gap=(0,),gate=3.0);arch(0,-b-.3,Z,2.3,3.4,1.5,3.4,5.6,ring='iron');ramp('plank',(0,-b-m-1.0,.5),(0,-b-.8,Z+.05),2.3,.25);c,d,y0=8.8,6.0,.9
    if n==4:
        for j,z in((-1,oz+1.4),(1,oz-1.2)):[sqtower(i*a,j*b,3.0,Z-1.2,z,0,win=False) if j<0 else stump(i*a,j*b,3.0,3.0,z,i+4,wins=False) for i in(-1,1)]
        [sqtower(s*3.0,-b,2.8,Z-1.2,oz+1.6,0,win=False) for s in(-1,1)]
        for i,j,z in((-1,-1,6.6),(1,-1,5.4),(1,1,7.2),(-1,1,8.8)):stump(i*c,y0+j*d,3.9,3.9,z,i+2*j+5,band='iron' if z>8 else None)
        H.wall((-c+1.9,y0-d),(c-1.9,y0-d),Z,6.2,1.2);H.wall((c,y0-d+1.9),(c,y0+d-1.9),Z,6.8,1.2);box('stone',(0,y0+1.0,Z),(12.2,6.0,4.8));rafters(0,y0+1.0,12.4,6.2,Z+4.8,3.6);stump(0,y0+4.2,5.0,5.0,8.2,9,band='iron')
        scaffold((-c-1.9,y0-d-2.9),(-c+2.4,y0-d-2.9),Z,8.4);scaffold((c+2.9,y0+d-2.4),(c+2.9,y0+d+1.9),Z,8.8);crane(-c,y0+d,8.8,4.6,5.6,.15);crane(5.2,-4.6,Z,8.6,5.0,PI*.86);heap(-4.6,-6.6,1.0,5);heap(7.6,-13.6,1.0,6,'earth');logs(3.6,-7.2,0);return
    for i in(-1,1):
        for j in(-1,1):sqtower(i*a,j*b,3.0,Z-1.2,oz+1.8,0,win=False,ban=2.0 if j<0 else 0)
    [sqtower(s*3.0,-b,2.8,Z-1.2,oz+2.6,0,ban=2.2) for s in(-1,1)];iz=Z+7.2;H.ring_wall(rect(c,d,0,y0),Z,iz,1.2)
    for i in(-1,1):
        for j in(-1,1):sqtower(i*c,y0+j*d,3.9,Z,iz+(1.4 if j<0 else 3.2),0,band='iron',ban=2.8 if j<0 else 0)
    hall(0,y0+.6,12.2,6.0,Z,iz+1.2,4.4,ww=.6,wh=1.9);sqtower(0,y0+3.4,5.0,Z,iz+9.6,0,True,3.6,band='iron')
gate('oakford',(0,5.0),(0,8.0),(0,8.6))
def oakford(n):
    # a saw pit, a carter's yard, a walled hall beside new foundations, then the great square tower climbs behind its scaffold
    style(*IRON,(.62,.60,.60));a,b=10.8,9.6
    if n==1:
        shed(-1.6,1.6,6.6,3.6,2.4,2.0,0,'thatch');logs(-2.4,1.4,0);logs(-.2,2.2,.1);box('earth',(-1.4,-1.8,-.05),(4.6,1.5,.12));box('log',(-1.4,-1.8,.9),(5.2,.55,.55));[box('beam',(-1.4+s*1.8,-1.8,0),(.3,1.9,.9)) for s in(-1,1)]
        hut(4.0,1.4,2.8,3.0,2.0,1.8,PI/2,'timber');logs(3.8,-2.6,.15);logs(-5.2,-3.2,1.3);fence([(-6.4,-4.4),(6.2,-4.4),(6.2,4.4),(-6.4,4.4)],1.0,gap=(0,),gate=1.6);return
    if n==2:
        P=rect(8.4,7.2);yard(P,.06,'earth');ring_wall(P,0,1.7,.7,gap=(0,),gate=1.7);box('stone',(-4.2,2.0,-.1),(5.0,8.0,1.4));hut(-4.2,2.0,8.0,5.0,2.6,2.6,PI/2,'timber',door=False);box('black',(-4.2,-2.06,.1),(2.4,.1,2.4));[box('beam',(-4.2+s*1.35,-2.1,0),(.3,.3,2.7)) for s in(-1,1)]
        hut(3.6,4.4,6.6,3.4,2.6,2.2,0,'stone');box('stone',(6.2,5.4,0),(.9,.9,5.8));shed(5.8,-.6,2.6,3.4,2.0,1.1,PI/2,'thatch');logs(1.0,-3.8,0);logs(4.8,-5.2,.1);box('iron',(1.2,.4,.0),(2.2,1.0,.5));box('iron',(1.2,.4,.5),(2.2,.6,.4));return
    if n==3:
        P=rect(9.4,7.8);yard(P,.12);ring_wall(P,0,3.6,1.0,gap=(0,),gate=2.0);[sqtower(s*2.6,-7.8,2.2,-.1,5.4,0,win=False) for s in(-1,1)];arch(0,-8.0,0,2.0,3.0,1.2,3.0,4.6,ring='iron')
        hall(4.4,4.4,8.6,4.2,0,5.8,3.6,ww=.6,wh=1.8);box('stone',(8.2,5.4,0),(1.2,1.2,10.6));stump(-4.4,2.4,7.0,7.0,2.4,3,wins=False);crane(-7.2,-1.6,0,7.2,5.2,.75);heap(-3.0,-4.8,.9,4);logs(3.8,-3.6,0);logs(6.4,-4.4,.1);return
    yard(rect(a,b),.12);wz=4.6 if n==4 else 5.2;H.ring_wall(rect(a,b),0,wz,1.2,gap=(0,),gate=2.4);arch(0,-b-.2,0,2.2,3.4,1.5,3.4,wz+1,ring='iron');[sqtower(i*2.9,-b,2.3,-.1,wz+1.6,0,win=False) for i in(-1,1)]
    if n==4:
        [sqtower(i*a,-b,3.0,-.1,wz+1.6,0,win=False) for i in(-1,1)];[stump(i*a,b,3.0,3.0,3.8,i+3,wins=False) for i in(-1,1)]
        x,y=-4.4,3.6;stump(x,y,7.2,7.2,9.2,7,band='iron');scaffold((x-4.2,y-4.7),(x+4.4,y-4.7),0,11.0);scaffold((x+4.7,y-3.8),(x+4.7,y+3.8),0,11.0);crane(x-1.4,y+1.0,9.2,6.4,7.4,.25);ladder(x+2.0,y-5.2,.1,2.5,.8)
        hall(5.2,5.4,8.6,4.6,0,5.0,3.6,ww=.6,wh=1.8);stump(5.4,8.6,2.2,2.2,8.8,2,wins=False);heap(5.4,-2.0,1.1,8);heap(-7.8,-6.0,.9,9);logs(7.4,-5.8,0);logs(3.8,-6.2,.1);return
    for i in(-1,1):
        for j in(-1,1):sqtower(i*a,j*b,3.0,-.1,wz+2.2,0,ban=2.0 if j<0 else 0,win=False)
    x,y=-4.4,3.6;sqtower(x,y,7.2,0,16.4,0,True,3.8,band='iron');hall(5.2,5.4,8.6,4.6,0,6,3.8,ww=.6,wh=2.0);[lathe('stone',u,v,[(1.25,0),(1.05,3),(.9,z-.8),(1.1,z-.4),(1.1,z)],16) for u,v,z in((3.6,8.2,11.0),(7.4,8.2,12.4))]
    shed(5.2,-2.2,5.6,3.2,2.6,1.8,0,'roof');box('stone',(5.0,-1.8,0),(1.6,1.2,1.1));box('ember',(5.0,-1.8,1.1),(1.1,.7,.12));logs(-7.4,-5.8,0)
gate('ashenbank',(0,4.8),(0,5.9),(0,6.8))
def ashenbank(n):
    # a toll house on the road, a roadside inn, one stone gate, then a second and a third gate behind it
    style(*IRON,(.66,.70,.78))
    if n==1:
        hut(-3.4,.8,3.6,4.4,2.2,2.0,PI/2,'stone');box('stone',(-4.8,1.8,0),(.8,.8,5.0));leanto(3.6,1.4,3.0,2.6,2.0,'thatch');box('floor',(0,-.6,-.05),(2.6,8.2,.12))
        lathe('stone',1.7,-3.2,[(.4,0),(.34,1.5)],10);box('timber',(-.2,-3.2,1.2),(4.4,.22,.24),0);box('stone',(2.5,-3.2,.8),(.9,.6,.8));lathe('stone',-1.9,-3.2,[(.3,0),(.26,1.2)],10);fence([(-6.2,-3.2),(-2.1,-3.2)],1.0,gap=(1,),gate=99);fence([(3.2,-3.2),(6.0,-3.2)],1.0,gap=(1,),gate=99);logs(4.4,-1.6,.1);return
    if n==2:
        P=rect(8.6,6.2);fence(P,1.3,gap=(0,),gate=1.8);frame(0,-6.2,0,3.4,3.6);box('plank',(0,-6.4,2.7),(1.8,.12,.9))
        box('stone',(-2.6,2.2,-.1),(7.4,4.2,2.7));box('timber',(-2.6,2.0,2.6),(7.8,4.8,2.3));gable(-2.6,2.0,7.8,4.8,4.9,2.9);[window(-2.6+k*2.3,-.4,3.2,.6,1.2,-PI/2) for k in(-1,0,1)];window(-2.6,.1,0,1.1,2.0,-PI/2,'ember');[window(-2.6+k*2.3,.1,.9,.6,1.0,-PI/2) for k in(-1,1)];box('stone',(.6,3.6,0),(1.0,1.0,8.6))
        shed(5.6,1.4,6.2,3.0,2.1,1.5,PI/2,'thatch');well(1.8,-2.2);hay(5.8,-3.8,.8);logs(-6.0,-3.2,0);return
    if n==3:
        for s in(-1,1):sqtower(s*3.2,-5.0,2.9,-.1,8.2,0,2.4,band='iron',ban=2.2);wall((s*4.6,-5.0),(s*9.8,-5.0),0,4.4,1.1) if s>0 else wall((-9.8,-5.0),(-4.6,-5.0),0,4.4,1.1);H.palisade([(s*9.8,-4.6),(s*8.0,5.4)],0,2.4,gap=(1,))
        arch(0,-5.3,0,2.4,3.6,1.6,3.8,6.4,ring='iron');H.palisade([(-8,5.4),(8,5.4)],0,2.4,gap=(1,));hut(-3.8,2.4,5.6,3.4,2.6,2.2,0,'stone');box('stone',(-1.4,3.4,0),(.9,.9,5.6));hut(4.2,2.0,3.4,3.2,2.0,1.6,PI/2,'timber','thatch');heap(.6,-1.4,.7,3);logs(6.6,-2.2,0);return
    R=((-7.9,13.6,4.8,2.9),(-1.2,10.6,7.4,3.4),(5.6,7.6,10.6,4.2));P=[(-13.6,-7.9),(13.6,-7.9),(9.2,8.4),(-9.2,8.4)];yard(P,.12)
    H.wall((13.6,-7.9),(10.6,-1.2),0,4.6,1.1);H.wall((-10.6,-1.2),(-13.6,-7.9),0,4.6,1.1)
    y,w,z,t=R[0]
    for s in(-1,1):
        H.wall(*((((-w,y),(-t*.9-1.2,y))) if s<0 else ((t*.9+1.2,y),(w,y))),0,4.6,1.2);sqtower(s*w,y,t*.86,-.1,5.8,0,win=False,ban=0 if n==4 else 2);sqtower(s*(t*.62+1.3),y,t,-.1,6.6 if n==4 else 7.4,0,ban=2.2,band='iron')
    arch(0,y-.4,0,2.4,3.6,1.6,3.8,5.8,ring='iron')
    if n==4:
        y,w,z,t=R[1]
        for s in(-1,1):H.wall(*((((-w,y),(-t*.9-1.2,y))) if s<0 else ((t*.9+1.2,y),(w,y))),0,(4.4 if s<0 else 2.6),1.2);stump(s*(t*.62+1.3),y,t,t,8.6 if s<0 else 5.6,s+4,band='iron');stump(s*w,y,3.0,3.0,3.6 if s<0 else 1.6,s+7,wins=False)
        scaffold((-5.4,y-2.6),(-1.2,y-2.6),0,10.4);crane(-3.4,y+.4,8.6,5.0,6.8,.05)
        y,w,z,t=R[2];[stump(s*(t*.62+1.3),y,t,t,1.6,s+11,wins=False) for s in(-1,1)];heap(0,3.6,1.0,5);hall(6.2,6.6,5.2,3.4,0,4.2,2.8);heap(-7.0,3.6,1.3,6);crane(-7.6,6.6,0,7.4,5.2,-.2);logs(6.0,-5.0,0);logs(-6.6,-5.2,.05);return
    H.wall((10.6,-1.2),(7.6,5.6),0,6.2,1.1);H.wall((-7.6,5.6),(-10.6,-1.2),0,6.2,1.1)
    for k,T in((1,10.0),(2,13.6)):
        y,w,z,t=R[k];z-=.6
        for s in(-1,1):H.wall(*((((-w,y),(-t*.9-1.2,y))) if s<0 else ((t*.9+1.2,y),(w,y))),0,z,1.2);sqtower(s*w,y,t*.86,-.1,T-2.0,0);sqtower(s*(t*.62+1.3),y,t,-.1,T,0,k==2,2.6+k*.4,band='iron')
        arch(0,y-.4,0,2.4+k*.2,3.6+k*.9,1.6,3.8,z+1.2+k*.6,ring='iron')
    hall(0,8.0,9.0,3.6,0,10.6,3.8,ww=.55,wh=2.2)
# ---- House Crimson ----
gate('highmere',(6.4,.6),(8.8,.0),(10.6,.0))
def highmere(n):
    # a horse farm, a squire's manor, a hall with a round wall started beside it, then the round keep and its towers
    style((1.28,.98,.74),(1.12,.80,.58),(1.05,.88,.68));x,y=0,2.6
    if n==1:
        box('stone',(-1.0,2.8,-.1),(8.4,2.8,2.0));gable(-1.0,2.8,8.4,2.8,1.9,2.0,0,.6,'thatch');horsebox(-2.2,1.36,1.7,3);hut(4.4,2.4,2.6,3.4,2.4,1.9,PI/2,'stone')
        fence([(-6.2,-4.2),(2.2,-4.2),(2.2,.2),(-6.2,.2)],1.2);box('timber',(-2.6,-.6,0),(1.8,.6,.5));hay(4.2,-2.6,.9);hay(5.6,-1.4,.7);fence([(-6.2,.2),(-6.2,4.8)],1.2,gap=(1,),gate=99);return
    if n==2:
        P=rect(8.0,6.0);hedge(P,1.4,.8,gap=(1,),gate=1.6);box('stone',(-2.4,2.6,-.1),(7.2,4.0,4.4));gable(-2.4,2.6,7.2,4.0,4.3,2.8);box('stone',(-4.4,1.4,-.1),(3.0,4.6,4.8));gable(-4.4,1.4,4.6,3.0,4.7,2.6,PI/2)
        [window(-4.4,-.9,q,.9,1.5,-PI/2) for q in(.7,2.9)];[window(-1.6+k*1.6,.6,q,.6,1.2,-PI/2) for k in(0,1) for q in(.7,2.7)];box('stone',(1.4,3.6,0),(1,1,8.2));box('timber',(4.8,3.4,-.1),(5.0,2.6,2.1));gable(4.8,3.4,5.0,2.6,2.0,1.6,0,.5,'thatch','timber');horsebox(4.8,2.06,1.6,3)
        fence([(-6.6,-4.6),(3.4,-4.6),(3.4,-1.8),(-6.6,-1.8)],1.1);[box('cloth',(u,-3.2,.7),(.12,.9,.5)) for u in(-3.4,.2)];[box('beam',(u,-3.2,0),(.14,.14,.8)) for u in(-3.4,.2)];return
    if n==3:
        P=poly(8,10.0,7.0,0,.6);yard(P,.12);ring_wall(P,0,3.6,.9,gap=(2,),gate=1.8);hall(-3.4,2.8,8.2,4.0,0,5.4,3.4,ww=.55);box('stone',(-7.2,3.8,0),(1.1,1.1,9.0));porch(9.9,.6,0);rstump(3.4,1.6,3.5,3.6,4);scafround(3.4,1.6,4.5,0,5.6,-2.7,-.3);crane(-.6,-1.6,0,7.4,5.4,.35);heap(-3.4,-2.6,1.0,2);tent(-6.4,-1.4,1.0,2.8);logs(3.0,-4.4,0);return
    P=poly(10,11.8,8.6,0,1.4);yard(P,.12);H.ring_wall(P,0,5.0,1.0,gap=(0,),gate=2.4);gatehouse(0,P[0][1]+.1,.1,.80 if n==4 else .92);porch(11.7,.4,0)
    S=((-2.75,3.9,1.5,20.5),(-.15,4.3,1.4,17.5),(1.1,4.6,1.9,27.5),(2.35,4.4,1.6,23.5));at=lambda a,r:(x+r*1.1*math.cos(a),y+r*math.sin(a))
    if n==4:
        [drum(*P[k],1.3,-.1,6.4,rows=0,batter=.15) for k in(2,9)];[rstump(*P[k],1.3,3.6,k,wins=False) for k in(4,7)];rstump(x,y,4.5,9.6,6);scafround(x,y,5.5,0,11.6,-2.95,.35);crane(x-1.6,y+1.4,9.6,6.6,7.2,.3)
        [rstump(*at(a,r),q,z,k+3,wins=z>6) for k,((a,r,q,_),z) in enumerate(zip(S,(5.6,3.4,13.4,8.4)))]
        hall(-7.3,1.2,5.6,3.4,0,5.0,3.2,rot=1.2);box('stone',(7.4,.4,0),(5.0,3.2,4.2),-1.2);rafters(7.4,.4,5.0,3.2,4.2,2.6,-1.2);heap(4.2,-4.0,1.0,3);heap(-4.6,-4.4,.9,4);logs(-7.6,-3.4,.7);tent(-7.4,-9.2,1.1,3.0);return
    [drum(*P[k],1.3,-.1,7.2,rows=1,batter=.15) for k in range(2,10)];drum(x,y,4.5,0,13.2,rows=2,batter=.14);banner(x,y-4.55,11.6,2.4,4.6,off=.35);flag(x,y,13.4,3.4,2.4,1.3)
    for (a,r,q,_),z in zip(S,(11.4,9.6,17.6,14.6)):u,v=at(a,r);rtower(u,v,q,-.1,z,roof='',ban=2.0 if a<0 else 0)
    hall(-7.3,1.2,5.6,3.4,0,5.6,3.4,rot=1.2);hall(7.4,.4,5.0,3.2,0,5.0,3.2,rot=-1.2);fence([(4.0,-12.6),(13.4,-12.6),(13.4,-8.6),(4.0,-8.6)],1.1);tent(12.4,-10.4,1.1,3.2)
# ---- House Raven ----
gate('thornwall',(0,4.8),(0,6.6),(0,7.4))
def thornwall(n):
    # a crooked black cottage, a long barn, a wall with one plain keep, then narrow keeps rise in a row
    style((.34,.33,.42),(.46,.42,.50),(.42,.40,.46));a,b=14.0,5.6
    if n==1:
        box('stone',(-1.8,1.4,-.1),(3.2,3.6,3.6));gable(-1.8,1.4,3.6,3.2,3.5,3.0,PI/2,.5);window(-2.2,-.4,0,.9,1.8,-PI/2,'ember');window(-1.8,-.4,2.6,.5,1.1,-PI/2);window(-.2,1.4,1.4,.5,1.0,0);leanto(1.4,2.0,3.2,2.4,2.4);box('stone',(-3.0,2.6,0),(.8,.8,7.4))
        for i in(-1,1):
            for j in(-1,1):lathe('stone',4.6+i*.8,-.6+j*.7,[(.2,0),(.14,1.0)],8)
        box('timber',(4.6,-.6,1.0),(2.2,2.0,1.4));gable(4.6,-.6,2.2,2.0,2.4,1.0,0,.4,'thatch','timber');P=[(-5,-4.4),(6.4,-4.4),(6.4,4.2),(-5,4.2)];ring_wall(P,-.1,.9,.6,gap=(0,),gate=1.5);patch(-2.6,-2.6,2.8,1.8);return
    if n==2:
        P=[(-8.6,-6.0),(8.6,-6.0),(7.6,5.2),(-7.6,5.2)];ring_wall(P,0,2.2,.8,gap=(0,),gate=1.7);box('stone',(-1.2,2.4,-.1),(11.0,4.4,2.6));box('trim',(-1.2,2.4,2.4),(11.4,4.8,.2));pyramid(-1.2,2.4,11.2,4.6,2.6,3.4,.15,False,prof=((1,0),(.86,.4),(.72,.82),(.62,1)));[window(-1.2+k*2.0,.2,.8,.55,1.2,-PI/2) for k in(-2,-1,1,2)];window(-1.2,.2,0,1.3,2.1,-PI/2,'ember')
        hut(5.8,-1.8,3.0,3.4,1.9,1.6,PI/2,'timber');rack(-5.2,-2.4,3.2,.1,'dark');logs(-1.8,-3.6,0);box('stone',(-5.4,3.4,0),(1,1,6.6));return
    if n==3:
        P=[(-10.4,-5.4),(-3,-7.0),(3,-7.0),(10.4,-5.4),(9.4,4.6),(-9.4,4.6)];yard(P,.12);ring_wall(P,0,4.0,.9,gap=(1,),gate=1.7);arch(0,-7.2,0,2.0,3.4,1.2,3.4,5.0);hall(2.6,2.2,7.6,3.8,0,4.6,3.6,ww=.42,wh=1.7);sqtower(-4.4,1.6,4.0,0,9.6,0,b=5.0,ban=2.6);flag(-4.4,1.6,9.9,2.4,2,1.1);stump(7.8,.6,3.4,5.0,2.2,3,wins=False);heap(5.0,-3.4,.8,3);logs(-7.4,-3.0,0);return
    P=[(-a,-b+1),(-4,-b-2.2),(4,-b-2.2),(a,-b+1),(a-1.5,b),(-a+1.5,b)];yard(P,.12);H.ring_wall(P,0,5.6,1.0,gap=(1,),gate=1.9);arch(0,-b-2.4,0,2.4,4.6,1.4,4.6,6.8)
    def narrow(x,y,w,d,z,h,st=0):
        # st: 0 finished, 1 bare rafters, 2 walls still going up
        if st==2:stump(x,y,w,d,z,int(z));return
        box('stone',(x,y,0),(w,d,z));[window(x+i*w*.23,y-d/2,q,.36,1.7,-PI/2) for i in(-1,1) for q in np.arange(2.0,z-2,3.1)];[window(x+w/2,y,q,.36,1.7,0) for q in np.arange(2.0,z-2,3.1)];(rafters if st else gable)(x,y,d,w,z,h,PI/2)
    if n==4:
        narrow(-9.6,.4,3.6,6.4,4.4,0,2);narrow(-4.3,1.8,4.2,6.0,10.4,5.4,1);narrow(8.8,.8,3.8,6.6,7.0,0,2);hall(2.2,2.6,9.2,4.2,0,5.4,4.4,ww=.42,wh=1.8);stump(4.2,3.4,3.6,3.6,11.6,5);scaffold((-6.8,-2.4),(-1.8,-2.4),0,10.6);scaffold((6.6,-3.6),(11.0,-3.6),0,8.8);crane(4.0,3.6,11.6,5.4,6.0,.1)
        [sqtower(*P[k],2.2,-.1,6.8,0,win=False) for k in(0,3)];[stump(*P[k],2.2,2.2,4.2,k,wins=False) for k in(4,5)];heap(-9.4,-4.0,.9,7);heap(1.6,-4.6,.8,8);logs(-5.4,-5.6,.1);return
    narrow(-9.6,.4,3.6,6.4,8.6,4.6);narrow(-4.3,1.8,4.2,6.0,12.6,5.4);narrow(8.8,.8,3.8,6.6,9.6,4.8);hall(2.2,2.6,9.2,4.2,0,6.4,5,ww=.42,wh=2.0);sqtower(4.2,2.8,3.6,0,15.6,0,True,3.0);[sqtower(*P[k],2.2,-.1,7.6,0,win=False) for k in(0,3,4,5)]
    [banner(u,v,q,1.0,3.0,off=.3) for u,v,q in((-9.6,-2.8,8.0),(-4.3,-1.2,11.8),(8.8,-2.5,9.0))]
# ---- House Frost ----
gate('redwater',(0,5.4),(0,7.6),(0,8.4))
def redwater(n):
    # a turf house by a frozen pond, a boat yard, one tall hall, then five halls side by side behind the ice
    style(*FROST);a,b,m=13.0,7.2,2.0
    if n==1:
        box('stone',(-1.6,2.2,-.1),(7.2,3.2,1.7));gable(-1.6,2.2,7.2,3.4,1.5,2.0,0,.7,'grass');window(-2.8,.6,0,.9,1.4,-PI/2,'ember');window(.6,.6,.5,.6,.8,-PI/2);window(2.0,2.2,.6,.5,.8,0);box('stone',(.4,3.0,2.4),(.7,.7,2.2))
        H.pool(3.4,-1.8,2.9,1.9,.04,'stone','ice',20);boat(-2.8,-2.2,.35);rack(5.2,2.0,2.4,.1);logs(-5.4,.2,1.4);fence([(-6.6,-4.6),(6.8,-4.6)],.9,gap=(0,),gate=1.4);return
    if n==2:
        P=[(-9,-6.8),(9,-6.8),(9,6),(-9,6)];H.palisade(P,0,2.4,gap=(0,),gate=1.6);frame(0,-6.8,0,3.0,3.4);box('stone',(-3.4,2.6,-.1),(7.6,4.4,3.6));gable(-3.4,2.6,7.6,4.4,3.5,3.2,0,.5);[window(-3.4+k*2.2,.4,1.1,.6,1.6,-PI/2) for k in(-1,1)];window(-3.4,.4,0,1.0,2.0,-PI/2,'ember');box('stone',(-.6,3.8,0),(.9,.9,7.8))
        H.pool(4.4,-2.0,3.6,2.4,.05,'stone','ice',22);shed(5.2,2.8,4.6,3.2,2.2,1.8,0,'thatch');boat(5.2,2.6,0,1.1);boat(3.6,-2.2,.4);box('plank',(6.6,-.6,.3),(1.0,3.0,.16));rack(-5.6,-3.0,3.0);logs(-2.4,-4.6,0);return
    if n==3:
        P=rect(9.4,6.6);yard(P,.12);ring_wall(P,0,3.8,.9,gap=(0,),gate=2.0);arch(0,-6.8,0,2.2,3.0,1.3,3.4,4.6);yard([(-11,-9),(11,-9),(11,-7.2),(-11,-7.2)],.03,'ice');box('plank',(0,-8.2,.1),(2.2,2.4,.2))
        x,y=-.4,1.6;box('stone',(x,y,0),(4.8,8.0,7.6));gable(x,y,8.0,4.8,7.6,4.4,PI/2,.1);[window(x+k*1.3,y-4,q,.5,1.9,-PI/2) for k in(-1,0,1) for q in(1.4,4.6)];[window(x+2.4,y+k*2.2,4.4,.46,1.8,0) for k in(-1,0,1)]
        box('stone',(4.6,1.6,0),(4.4,7.0,3.4));ragged(4.6,1.6,4.4,7.0,3.4,0,4);hut(-6.2,2.6,3.6,4.2,2.2,1.9,PI/2,'timber');crane(7.6,-2.6,0,7.0,4.6,PI*.7);heap(3.4,-4.4,.8,4);logs(-5.8,-3.6,0);return
    H.moat(rect(a+m,b+m),m,water='earth' if n==4 else 'ice');slab(rect(a+.4,b+.4),-.3,.8,out=1.02,top='floor');H.ring_wall(rect(a,b),.6,4.8,1.0,gap=(0,),gate=2.0);arch(0,-b-.3,.8,2.3,3.6,1.5,4.4,5.6);ramp('plank',(0,-b-m-1.0,.5),(0,-b-.8,.85),2.3,.2)
    D=((-9.2,4.4,1.6,8.6),(-4.7,4.6,1.4,9.8),(0,5.0,1.0,10.6),(4.7,4.6,1.4,9.8),(9.2,4.4,1.6,8.6))
    def one(k,z,h,st=0):
        x,w,y,d=D[k];f=y-d/2
        if st==2:stump(x,y,w,d,z,k+3);return
        box('stone',(x,y,.8),(w,d,z));(rafters if st else gable)(x,y,d,w,z+.8,h,PI/2,*(() if st else (.12,)))
        for q in np.arange(2.0,z-1.2,3.0):[window(x+i*w*.24,f,q,.50,2.0,-PI/2,'black' if st else 'glow') for i in(-1,0,1)]
        if x>0:[window(x+w/2,y+i*2.4,z-2.2,.46,1.9,0) for i in(-1,0,1)]
    if n==4:
        one(0,5.4,3.2);one(1,6.4,3.4,1);one(2,7.0,0,2);one(3,4.4,0,2);one(4,2.6,0,2);scaffold((-2.6,-5.4),(2.6,-5.4),.8,9.4);scaffold((3.0,-4.7),(7.2,-4.7),.8,6.6);crane(-.4,2.4,7.0,6.0,7.2,.1);[drum(s*12.6,-6.8,1.6,.4,6.6,rows=0) for s in(-1,1)];rstump(-12,6.2,1.8,5.2,2,wins=False);rstump(11.8,6.2,1.8,3.0,3,wins=False);heap(9.4,-4.6,1.0,5);heap(-7.6,-4.8,.8,6);logs(-10.6,-4.4,.2);return
    for k,(z,h) in enumerate(((6.4,3.4),(8.8,3.9),(11.8,4.8),(8.8,3.9),(6.4,3.4))):one(k,z,h)
    for x,y,r,z in((-12.6,-6.8,1.6,7.4),(12.6,-6.8,1.6,7.4),(-12.0,6.2,1.9,9.6),(11.8,6.2,1.9,9.6)):rtower(x,y,r,.4,z,roof='',ban=2.2 if y<0 else 0)
    [banner(D[k][0],D[k][2]-D[k][3]/2,z,1.3,3.4,off=.2) for k,z in((1,8.6),(2,11.4),(3,8.6))];flag(0,5.6,16.6,2.6,2.2,1.2)
gate('stormhaven',(0,4.6),(0,6.4),(0,7.4))
def stormhaven(n):
    # a hut on stilts over the ice, a fishing quay, one gate tower on the shore, then the bow of towers grows out to both sides
    style(*FROST);N=7;X=[-13.2+k*4.4 for k in range(N)];Y=[-7.6+(x/13.2)**2*6.4 for x in X]
    if n==1:
        yard(poly(14,6.6,3.2,.4,2.0),.02,'ice');[box('log',(x,y,-.1),(.3,.3,1.8)) for x in(-3.0,-.6,1.8) for y in(.2,3.4)];box('plank',(-.6,1.8,1.6),(6.2,4.6,.22));hut(-1.0,2.2,4.0,2.8,2.0,1.8,0,'timber',z=1.8);[box('plank',(-.2,-.9-k*.6,1.4-k*.3),(1.4,.55,.16)) for k in range(5)]
        boat(4.6,1.4,1.1);rack(-4.6,-2.2,2.6);fence([(-6,-4.0),(6.2,-4.0)],.9,gap=(0,),gate=1.4);[lathe('timber',u,-1.8,[(.42,0),(.5,.4),(.42,.85)],10) for u in(3.0,4.0)];return
    if n==2:
        P=[(-9.4,-1.6),(-5.2,-5.0),(5.2,-5.0),(9.4,-1.6)];[ring_wall([p,q],0,1.8,.8,gap=((1,0) if k==1 else (1,)),gate=1.6) if k!=1 else ring_wall([p,q],0,1.8,.8,gap=(0,1),gate=1.6) for k,(p,q) in enumerate(zip(P,P[1:]))]
        yard([(-9.6,2.0),(9.6,2.0),(8.4,6.4),(-8.4,6.4)],.03,'ice');box('plank',(0,1.8,.3),(17.6,1.6,.2));[box('log',(x,2.5,-.1),(.3,.3,1.2)) for x in np.linspace(-8.4,8.4,8)];hut(-4.6,-.6,5.0,3.0,2.8,2.2,0,'stone');box('stone',(-2.6,.4,0),(.8,.8,5.8));hut(3.8,-.8,3.0,3.6,2.4,2.0,PI/2,'timber')
        hut(7.2,-.2,2.2,2.4,1.6,1.2,PI/2,'timber','thatch',door=False);boat(-6.4,4.4,.2,1.1);boat(2.2,4.4,-.15,1.1);crane(.4,1.8,.4,4.8,4.0,1.0,'timber');rack(-1.0,-3.4,2.4);return
    if n==3:
        I=(2,3,4)
        for p,q,z in(((X[1],-5.0),(-2.0,-6.4),3.8),((2.0,-6.4),(X[5],-5.0),3.8)):wall(p,q,0,z,1.1)
        sqtower(0,-5.6,4.6,-.1,8.6,0,b=3.8,ban=0);arch(0,-7.4,0,2.2,3.4,1.0,3.8,4.6);flag(0,-5.6,8.9,2.4,2,1.1);rstump(X[1],-5.0,1.6,5.4,3,wins=False);rstump(X[5],-5.0,1.6,2.6,4,wins=False);crane(6.0,-2.2,0,6.6,4.4,-.5);hall(-3.6,1.6,6.4,3.4,0,3.8,2.4);hut(4.4,2.4,4.2,3.0,2.0,1.7,0,'timber','thatch');H.palisade([(X[5],-4.0),(8.2,5.0),(-8.2,5.0),(X[1],-4.0)],0,2.2,gap=(3,));heap(2.2,-2.6,.7,2);logs(-7.0,-1.6,.6);return
    yard(list(zip(X,Y))+[(13.2,7.6),(-13.2,7.6)],.12)
    if n==4:
        for k,z in enumerate((5.4,4.2,5.0,5.0,3.0,1.6)):H.wall((X[k],Y[k]),(X[k+1],Y[k+1]),0,z,1.3,slits=False)
        rtower(X[0],Y[0],1.55,-.1,7.0,roof='');rtower(X[1],Y[1],1.75,-.1,7.6,roof='',ban=2.0);rstump(X[2],Y[2],1.75,8.0,3);rstump(X[4],Y[4],1.75,5.6,4,wins=False);rstump(X[5],Y[5],1.75,2.4,5,wins=False);rstump(X[6],Y[6],1.55,1.4,6,wins=False)
        y=Y[3]+1.6;stump(0,y,5.0,4.6,8.4,8);arch(0,Y[3]-.8,0,2.4,3.8,1.6,5.2,6.0);scaffold((-3.0,y-3.8),(3.0,y-3.8),5.8,10.4);scaffold((3.4,y-2.4),(3.4,y+2.4),0,10.4);crane(-.8,y+.6,8.4,5.8,7.0,.35)
        hall(-6.6,3.6,8.4,4.0,0,4.0,2.6,ww=.5,wh=1.7);box('stone',(6.6,3.6,0),(8.4,4.0,2.8));rafters(6.6,3.6,8.4,4.0,2.8,2.4);heap(9.4,-1.4,1.1,5);heap(4.0,-2.0,.8,7);logs(-3.8,-1.8,.1);return
    for k in range(N-1):H.wall((X[k],Y[k]),(X[k+1],Y[k+1]),0,6.0,1.3)
    for k,z in enumerate((7.0,9.2,12.2,0,12.2,9.2,7.0)):
        if z:rtower(X[k],Y[k],1.55 if k in(0,6) else 1.75,-.1,z,roof='',ban=2.4)
    y=Y[3]+1.6;sqtower(0,y,5.0,0,16.4,0,True,3.6,b=4.6);arch(0,Y[3]-.8,0,2.4,3.8,1.6,5.2,6.2);[(hall(s*6.6,3.6,8.4,4.0,0,5.0,3.2,ww=.5,wh=1.9)) for s in(-1,1)]

def shell(P,z,s=1.0,seed=0):
    # the stone hull of the great ship, z high
    n=len(P);V=[(x*.86-.6*s,y*.74,-.2) for x,y in P]+[(x,y,z+(.9 if k in(0,n-1) else 1.6 if k==4 else 0)*s) for k,(x,y) in enumerate(P)];add('stone',V,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],[[(0,0),(6,0),(6,z),(0,z)]]*n);yard([(x*.97,y*.97) for x,y in P],z-.15);top=V[n:];g=np.random.default_rng(seed)
    for k in range(n):
        p,q=np.array(top[k]),np.array(top[(k+1)%n]);d=q-p;L=np.linalg.norm(d);m=max(3,int(L));r=math.atan2(d[1],d[0]);h=.7
        for i in range(m):
            c=p+d*(i+.5)/m;h=float(np.clip(h+g.uniform(-.6,.6),0,1.4)) if seed else .75;box('stone',(c[0],c[1],c[2]-.3),(L/m*1.02,.55,.3+h),r)
            if not seed and i%2==0:box('stone',(c[0],c[1],c[2]+.4),(L/m*.7,.5,.6),r)
        for f in(.45,.75):
            if z*f>1.4:c=(p+q)/2;u=.86+.14*f;box('trim',(c[0]*u,c[1]*(.74+.26*f),z*f),(L*u,.3,.28),r)
HULL=[(-12.4,-4.6),(-6,-6.4),(5,-6.4),(10.6,-4.0),(14.4,0),(10.6,4.0),(5,6.4),(-6,6.4),(-12.4,4.6)]
def beehive(x,y,r,h,door=-PI/2):lathe('stone',x,y,[(r*math.cos(t)**.7,h*math.sin(t)-.05) for t in np.linspace(0,PI/2*.97,9)],20,False);box('stone',(x+(r-.1)*math.cos(door),y+(r-.1)*math.sin(door),0),(1.5,1.3,1.5));window(x+(r+.56)*math.cos(door),y+(r+.56)*math.sin(door),0,.8,1.3,door,'ember')
gate('breakwater',(0,5.0),(0,6.6),(0,8.0))
def breakwater(n):
    # stone beehive huts on the ice, a hall with smoke houses, then a keel and a hull of stone, and last its towers for masts
    style(*FROST)
    if n==1:
        beehive(-2.2,1.6,2.5,3.2);beehive(2.4,2.4,1.8,2.4,-1.2);yard(poly(14,2.6,1.6,3.4,-1.8),.03,'ice');yard(poly(10,.6,.45,3.2,-1.8),.05,'black');rack(5.4,.6,2.2,.3);[box('plank',(-3.4,-2.2+s*.4,.2),(2.6,.14,.2),.1) for s in(-1,1)];box('timber',(-3.4,-2.2,.35),(1.9,.9,.4),.1);lathe('cloth',.2,3.8,[(.02,0)],6,False);flag(-.2,3.6,0,4.4,1.8,1.0)
        ring_wall([(-5.6,-4.2),(5.8,-4.2)],-.1,.9,.6,gap=(0,1),gate=1.5);return
    if n==2:
        P=poly(9,8.8,6.4,0,0,-PI/2+PI/9);P=P[-1:]+P[:-1];ring_wall(P,0,2.0,.9,gap=(0,),gate=1.6);box('stone',(-1.6,2.6,-.1),(8.4,4.0,2.8));gable(-1.6,2.6,8.4,4.0,2.7,2.6,0,.6);[window(-1.6+k*2.4,.6,.8,.6,1.4,-PI/2) for k in(-1,1)];window(-1.6,.6,0,1.0,1.9,-PI/2,'ember')
        for k,(x,y) in enumerate(((5.4,1.8),(6.2,-.6))):box('timber',(x,y,0),(1.5,1.5,3.6),0,.12);pyramid(x,y,1.7,1.7,3.6,1.6,.4,False,eave='beam');window(x,y-.76,.3,.5,1.2,-PI/2,'hearth')
        beehive(-5.6,-1.6,1.6,2.2);rack(2.6,-2.6,3.0,.15);logs(-1.6,-3.8,0);return
    if n==3:
        s=.68;P=[(x*s,y*s) for x,y in HULL];yard(poly(24,12.0,7.2,.4,0),.02,'ice');[box('beam',(x,y,-.1),(.4,3.2,.5)) for x in(-6,-2,2.4,6) for y in(-4.6,4.6)];shell(P,2.8,s,3)
        hall(-5.6,.2,4.4,4.6,2.6,6.0,2.8,ww=.5,wh=1.5);ramp('plank',(0,-7.8,.2),(0,-4.0,2.7),2.0,.2);[box('beam',(x,y*s*.98,2.4),(.3,.3,3.0),0) for x in(-.6,1.4,3.4,5.2) for y in(-6.2,6.2)];crane(1.6,.4,2.7,6.0,4.6,-.4,'timber');heap(-4.6,-7.2,.7,2);logs(5.0,-7.4,.1);return
    H.moat([(x*1.12,y*1.34) for x,y in HULL],2,water='earth' if n==4 else 'ice');z=4.2 if n==4 else 5.4;shell(HULL,z,1.0,5 if n==4 else 0);ramp('plank',(0,-9.6,.4),(0,-6.0,1.4),2.4,.2);arch(0,-6.1,1.3,2.2,3.0,1.2,3.2,4.2);[window(x,-6.4*(.74+.26*.62)-.08,z*.5,.6,1.2,-PI/2) for x in np.linspace(-9,8,9) if abs(x)>1.7]
    if n==4:
        # ribs still stand above the side
        for k in(1,2,3,4,5,6):
            p,q=np.array(HULL[k]),np.array(HULL[(k+1)%9])
            for t in np.linspace(.1,.9,4):c=p+(q-p)*t;[box('beam',(c[0]*(1-.02*i*i*.35),c[1]*(1-.02*i*i*.5),z+i*.8-.2),(.34,.34,.95)) for i in range(4 if c[0]>-3 else 0)]
        x=-9.0;box('stone',(x,.2,z-.3),(6.0,7.0,3.6));rafters(x,.2,6.0,7.0,z+3.3,3.4);lathe('stone',1.4,.6,[(2.2,z-.3),(2.1,11.4)],26);rstump(1.4,.6,2.1,11.4,3,wins=False);scafround(1.4,.6,3.0,z,13.2,-3.1,.4);crane(1.0,.9,11.4,5.6,6.4,.2);scaffold((-6,-7.6),(-1.6,-7.6),0,7.0);scaffold((1.8,-7.6),(5.4,-7.6),0,7.0);lathe('stone',7.6,0,[(1.7,z-.3),(1.6,7.0)],20);rstump(7.6,0,1.6,7.0,6,wins=False);logs(-3.4,-1.6+0,0) if 0 else None;return
    x=-9.0;hall(x,.2,6.0,7.0,z-.3,z+5.0,3.4,ww=.5,wh=1.7);rtower(1.4,.6,2.1,z-.3,17.0,roof='',fl=True,ban=3.4);rtower(7.6,0,1.6,z-.3,12.4,roof='',ban=2.6);rtower(-4.2,.6,1.7,z-.3,14.0,roof='',ban=2.8);[rtower(-11.8,s*3.8,1.15,1,z+5.0,roof='') for s in(-1,1)]
# ---- House Thorn ----
def loft(x,y,z,w=3.2,rh=5.6,f=False,box_=True):
    for i in(-1,1):
        for j in(-1,1):lathe('log',x+i*w*.42,y+j*w*.42,[(.30,0),(.26,z)],7)
    for q in np.arange(2.5,z-1,3.2):[box('beam',(x+i*w*.42,y,q),(.22,w*.95,.25)) for i in(-1,1)];[box('beam',(x,y+j*w*.42,q),(w*.95,.22,.25)) for j in(-1,1)]
    box('beam',(x,y,z-.2),(w*1.5,w*1.5,.35))
    if not rh:return
    box('timber',(x,y,z+.1),(w*1.35,w*1.35,1.3));box('beam',(x,y,z+1.3),(w*1.42,w*1.42,.2))
    if rh>0:
        [box('beam',(x+i*w*.6,y+j*w*.6,z+1.4),(.26,.26,1.9)) for i in(-1,1) for j in(-1,1)];window(x,y-w*.36,z+1.3,.9,1.4,-PI/2);box('timber',(x,y,z+1.4),(w*.7,w*.7,1.9));pyramid(x,y,w*1.35,w*1.35,z+3.3,rh,.45,eave='beam')
    if f:flag(x,y,z+1.4 if rh<0 else z+3.6+rh)
def butt(x,y):
    # an archery target
    [box('beam',(x+s*.6,y+.3,0),(.14,.14,1.8)) for s in(-1,1)];disc('thatch',x,y,1.3,.95,.4);disc('cloth',x,y-.3,1.3,.6,.1);disc('gold',x,y-.42,1.3,.25,.1)
gate('kingsrest',(0,5.0),(0,7.4),(0,8.4))
def kingsrest(n):
    # a forester's steep little cabin, a hunting lodge in a hedge, a hall on a mound, then lofts on long legs
    style((.98,.94,.78),(.80,.74,.56),(.80,.74,.56))
    if n==1:
        gable(-1.4,1.4,5.2,5.4,.5,4.6,PI/2,.5,'roof','timber');box('stone',(-1.4,1.4,-.1),(5.4,5.0,.7));window(-1.4,-1.24,.6,1.0,1.8,-PI/2,'ember');window(-1.4,-1.24,3.0,.6,1.1,-PI/2);[hay(3.4+k*1.3,2.4-.2*k,.42) for k in range(3)];box('plank',(4.7,2.2,-.05),(4.0,1.3,.2));butt(3.6,-1.6);logs(-4.9,-2.0,.2);fence([(-6.2,-4.4),(6.6,-4.4),(6.6,4.4),(-6.2,4.4)],1.0,gap=(0,),gate=1.4);return
    if n==2:
        P=poly(8,9.0,6.8,0,0);hedge(P,1.7,.9,gap=(0,),gate=1.7);x,y=-.6,2.2;box('stone',(x,y,-.1),(8.8,4.6,1.2));box('log',(x,y,1.0),(8.4,4.2,2.4));gable(x,y,8.6,4.4,3.4,3.4,0,1.0,'roof','log');box('log',(x,y-2.6,-.1),(3.2,2.4,3.0));gable(x,y-2.6,2.6,3.2,2.9,2.0,PI/2,.4,'roof','log');window(x,y-3.84,0,1.0,1.9,-PI/2,'ember');[window(x+k*2.9,y-2.12,1.5,.7,1.2,-PI/2) for k in(-1,1)];box('stone',(x+2.6,y+.8,0),(1.0,1.0,7.6))
        butt(5.8,-1.6);rack(-6.2,-1.2,2.6,.3,'timber');logs(3.6,-3.8,.2);horn('bone',x-.1,y-3.9,5.0,-1.2,0,1.2,.13,.7);horn('bone',x+.1,y-3.9,5.0,1.2,0,1.2,.13,.7);return
    if n==3:
        P=poly(10,10.4,7.4,0,0);H.palisade(P,0,2.6,gap=(0,),gate=1.7);frame(0,P[0][1],0,3.4,3.8);S=poly(10,6.6,4.4,-1.2,1.4);slab(S,-.1,1.6,out=1.1,top='grass');longhouse(-1.2,1.6,8.0,4.6,1.6,4.8,3.8,horns=False,wins=4);stairs([(-1.2,-4.6,0),(-1.2,-2.4,1.6)],2.0);loft(6.6,.6,5.2,2.8,0);crane(3.6,4.8,0,8.0,4.6,-.5,'timber');logs(5.2,-3.8,.1);logs(-6.4,-3.0,.4);return
    P=poly(14,13.8,9.8,0,0);S=poly(12,9.6,6.6,0,1.0);slab(S,-.1,2.8 if n==4 else 3.4,out=1.06,top='grass');stairs([(0,-8.6,0),(0,-5.2,2.7 if n==4 else 3.3)],2.4);frame(0,-9.6,0,4.2,4.4)
    if n==4:
        H.palisade(P,0,2.4,gap=(0,),gate=1.9);box('timber',(0,1.6,2.8),(9.6,6.2,4.0));[window(k*1.9,-1.5,4.0,.5,1.8,-PI/2,'black') for k in(-2,-1,0,1,2)];rafters(0,1.6,9.8,6.6,6.8,4.4)
        loft(-9.2,-3.4,6.0,rh=-1);loft(9.4,-2.6,4.4,rh=0);loft(-7.2,6.0,10.4,3.4,0);loft(7.6,6.2,6.4,rh=0);crane(-7.6,6.0,10.4,4.8,5.4,.1,'timber');crane(4.4,-4.6,2.8,7.6,5.0,-.1,'timber');logs(-4.4,-6.8,.2);logs(5.6,-7.4,-.2);ladder(9.4,-4.4,.1,4.6,1.0);return
    hedge(P,1.6,.9,gap=(0,),gate=2.0);longhouse(0,1.6,10.4,6.2,3.4,8.0,4.4,horns=False,wins=5);loft(-9.2,-3.4,6.8,rh=2.6);loft(9.4,-2.6,7.6,rh=2.6);loft(-7.2,6.0,12.0,3.4,2.8,True);loft(7.6,6.2,10.4,rh=2.6);loft(1.4,5.6,13.6,3.6,-1,True)
# ---- House Sun ----
gate('windmere',(0,5.0),(0,7.2),(0,9.4))
def windmere(n):
    # a vineyard farm, a villa round its court, a hall on a first terrace, then terraces and the frame of a dome
    style((1.42,1.12,.68),(1.5,1.22,.80),(1.35,1.1,.72))
    if n==1:
        box('stone',(-2.4,2.0,-.1),(4.2,3.4,3.0));gable(-2.4,2.0,4.2,3.4,2.9,1.2,0,.4);box('stone',(1.4,2.2,-.1),(3.4,2.8,2.4));box('floor',(1.4,2.2,2.3),(3.6,3.0,.12));[box('trim',(1.4,2.2+s*1.4,2.3),(3.6,.2,.4)) for s in(-1,1)];window(-2.9,.3,0,.9,1.8,-PI/2,'ember');window(-1.4,.3,1.2,.5,.9,-PI/2);window(1.4,.8,.8,.5,.9,-PI/2)
        for k in range(4):
            y=-3.4+k*.95 if k<4 else 0;[(box('beam',(u,y,0),(.12,.12,1.1)),ball('ivy',u,y,.75,.48,.30,.42,7)) for u in np.arange(1.6,6.0,.8)]
        lathe('stone',-4.8,-1.6,[(.4,0),(.62,.5),(.5,1.0),(.3,1.15)],12);lathe('stone',-3.7,-1.9,[(.4,0),(.62,.5),(.5,1.0),(.3,1.15)],12);ring_wall([(-6,-4.4),(6.6,-4.4),(6.6,4.4),(-6,4.4)],-.1,.8,.5,gap=(0,),gate=1.5);return
    if n==2:
        for x,y,w,d,h,r in((0,4.2,13.0,3.0,3.0,0),(-5.2,.4,8.6,2.8,2.5,PI/2),(5.2,.4,8.6,2.8,2.5,PI/2)):box('stone',(x,y,-.1),(w,d,h+.1),r);gable(x,y,w,d,h,1.0,r,.45)
        [window(-5.2+k*.0+s*0,-3.9,.9,.6,1.2,-PI/2) or window(5.2,-3.9,.9,.6,1.2,-PI/2) for k in(0,) for s in(0,)];[window(k*2.0,2.7,.7,.7,1.4,-PI/2) for k in(-1,1)];window(0,2.7,0,1.1,2.1,-PI/2,'ember');[window(6.62,k*2.2,.8,.5,1.3,0) for k in(-1,0,1)];ring_wall([(-6.8,-6.0),(6.8,-6.0)],0,2.0,.8,gap=(0,1),gate=1.7);[ring_wall([(s*6.8,-6.0),(s*6.8,-4.0)],0,2.0,.8,gap=(1,)) for s in(-1,1)];yard([(-3.8,-6),(3.8,-6),(3.8,2.6),(-3.8,2.6)],.08);H.pool(0,-.6,1.5,1.1,.1,'trim','moat',16);[ball('ivy',s*2.6,1.4,.8,.7,.7,.9) for s in(-1,1)];return
    if n==3:
        slab(rect(10.4,7.0),-.2,2.2,out=1.03,top='floor');stairs([(0,-9.2,0),(0,-6.4,2.2)],3.6);box('stone',(-2.6,1.6,2.0),(9.0,5.4,4.6));pyramid(-2.6,1.6,9.0,5.4,6.6,2.6,.2,False);[window(-2.6+k*1.9,-1.12,3.0,.6,2.2,-PI/2) for k in(-2,-1,1,2)];window(-2.6,-1.12,2.1,1.2,2.6,-PI/2,'ember');[window(1.92,1.6+k*1.7,3.0,.6,2.2,0) for k in(-1,0,1)]
        arcade((2.6,-6.6),(10.0,-6.6),2.2,2.6,4);[box('stone',(x,-6.6,2.1),(.7,.8,1.6)) for x in(-9.6,-7.6,-5.6,-3.6)];rstump(6.4,2.4,3.0,3.8,3,wins=False);crane(3.4,4.8,2.2,7.0,4.8,-.3);heap(6.4,-3.4,.8,4);[box('stone',(-8.6+k*1.4,-4.2,2.1),(1.0,.8,.7)) for k in range(3)];return
    slab(rect(13.6,9.2),-.2,2.6,out=1.03,top='floor');slab(rect(10.4,6.6,0,1.4),2.4,6.4,out=1.03,top='floor');stairs([(0,-11.6,0),(0,-8.4,2.6)],4.6);stairs([(0,-7.6,2.6),(0,-4.4,6.4)],3.8);T=((13.0,-8.6,0,6.6,1.7),(12.8,8.4,0,8.4,1.8),(9.8,-4.6,2,10.2,1.35),(9.9,7.2,2,13.0,1.6))
    if n==4:
        arcade((-13.5,-8.7),(-3.0,-8.7),2.6,3.0,5);arcade((3.0,-8.7),(8.4,-8.7),2.6,3.0,3);[box('stone',(x,-8.7,2.5),(.8,.8,1.2+.8*(k%2))) for k,x in enumerate((10,11.8,13.2))];[lathe('stone',s*T[0][0],T[0][1],[(1.9,-.1),(1.7,1.2),(1.65,5.6),(1.9,6.2)],26) for s in(-1,)];[rstump(s*x,y,1.7,z,int(x+s),wins=False) for s,x,y,z in((1,13.0,-8.6,3.0),(1,12.8,8.4,2.6),(-1,12.8,8.4,2.6))]
        x,y=0,2.4;lathe('stone',x,y,[(4.7,6.2),(4.7,10.2),(5.0,10.5),(5.0,10.9)],34);[window(x+4.7*math.cos(a),y+4.7*math.sin(a),7.2,.6,2.3,a,'black') for a in np.linspace(-PI,.3,13)]
        # the dome's timber frame, a few courses laid
        for a in np.linspace(0,2*PI,15)[:-1]:
            for t in np.linspace(0,PI/2*.96,12):box('beam',(x+4.6*math.cos(t)*math.cos(a),y+4.6*math.cos(t)*math.sin(a),10.8+5.0*math.sin(t)),(.34,.24,.86 if t<1 else .4),a)
        for t in(.45,.95):
            r=4.6*math.cos(t);[box('beam',(x+r*math.cos(a),y+r*math.sin(a),10.8+5.0*math.sin(t)),(.2,2*PI*r/24,.22),a) for a in np.linspace(0,2*PI,25)[:-1]]
        lathe('stone',x,y,[(4.75,10.8),(4.62,11.7),(4.3,12.7)],34,False);scaffold((-3.2,-3.4),(3.2,-3.4),6.4,12.0);crane(8.0,-1.6,6.4,8.4,6.4,PI*.85);heap(-7.6,-2.6,.0+.9,3) if 0 else None;[box('stone',(-8.6+k*1.3,-2.6,6.3),(1.0,.8,.7)) for k in range(4)];logs(6.4,-10.6,0);heap(-8.4,-11.0,1.0,4);shed(-8.0,3.0,4.6,2.8,8.2,1.0,0,'roof');[box('stone',(-9.4+k*1.2,3.0,6.3),(.9,.7,.6)) for k in range(3)];return
    slab(rect(7.0,4.8,0,2.2),6.2,9.6,out=1.03,top='floor');stairs([(0,-4.2,6.4),(0,-1.8,9.6)],3.2)
    for a,b,y,z in((13.5,9.1,0,2.6),(10.3,6.5,1.4,6.4)):arcade((a-.3,y-b+.4),(a-.3,y+b),z,3.03,int(b));[arcade((q[0],y-b+.4),(q[1],y-b+.4),z,3.0,max(2,int((q[1]-q[0])/1.9))) for q in((-a,-3.0),(3.0,a))]
    for s in(-1,1):
        for x,y,z0,z,r in T:lathe('stone',s*x,y,[(r*1.12,z0-.1),(r,z0+1.2),(r*.96,z-1),(r*1.15,z-.4),(r*1.15,z)],26);[window(s*x+r*.98*math.cos(a),y+r*.98*math.sin(a),z-2.8,.42,1.5,a) for a in LIT];crenels(s*x,y,r*1.15,z,8,.5,.25)
    lathe('stone',0,2.6,[(4.9,9.4),(4.9,12.8),(5.2,13.1),(5.2,13.5)],36);[window(4.9*math.cos(a),2.6+4.9*math.sin(a),10.2,.62,2.2,a) for a in np.linspace(-PI,.3,15)];dome(0,2.6,4.8,13.6,3.4,0,mat='stone',fin='trim');box('stone',(0,-2.2,9.4),(4.4,1.0,4.6));window(0,-2.72,9.7,1.6,3.2,-PI/2,'ember');[banner(s*13.0,-10.35,6.0,1.5,3.0,off=.25) for s in(-1,1)];[banner(s*9.8,-6.0,9.6,1.2,2.2,off=.2) for s in(-1,1)];flag(0,2.6,16.8,2.6,2.2,1.2)
# ---- House Dragon ----
gate('gullwatch',(0,5.0),(0,7.2),(-.7,7.3))
def gullwatch(n):
    # goatherds' round huts, a kiln and a walled farm, one round tower with a hall, then the long back of halls winds round the court
    style((1.05,.66,.60),(.80,.46,.42),(.80,.60,.54))
    if n==1:
        roundhut(-2.0,1.4,2.3,2.2,3.0);roundhut(2.8,2.6,1.5,1.7,2.0,rm='roof');P=poly(8,2.8,1.9,3.4,-1.8);fence(P,1.0);[(ball('bone',x,y,.65,.5,.3,.32,8),ball('bone',x+.5,y-.1,.95,.2,.17,.2,6)) for x,y in((2.6,-1.6),(4.2,-2.2),(3.6,-1.0))];ring_wall([(-5.8,-4.4),(6.8,-4.4)],-.1,.9,.6,gap=(0,1),gate=1.5);hay(-5.0,-.8,.7);return
    if n==2:
        P=poly(7,9.0,6.8,0,0);ring_wall(P,0,2.4,.9,gap=(0,),gate=1.7);box('stone',(-2.4,3.0,-.1),(8.0,3.8,3.0));gable(-2.4,3.0,8.0,3.8,2.9,2.8);[window(-2.4+k*2.4,1.1,.9,.6,1.4,-PI/2) for k in(-1,1)];window(-2.4,1.1,0,1.0,2.0,-PI/2,'ember');lathe('stone',4.4,.6,[(2.0,-.1),(1.9,1.4),(1.3,3.2),(.8,4.6),(.8,5.0)],20,False);lathe('ember',4.4,.6,[(.7,4.9),(.02,5.1)],10,False);window(4.4,-1.36,0,.9,1.2,-PI/2,'hearth');shed(-5.4,-1.4,2.6,2.8,1.9,1.0,PI/2,'thatch');logs(2.0,-3.4,.1);return
    if n==3:
        P=[(-10.0,-6.4),(8.6,-6.4),(10.4,-.6),(8.6,6.2),(-8.6,6.2)];yard(P,.12);ring_wall(P,0,2.8,.9,gap=(0,),gate=2.0);arch(-.7,P[0][1]-.1,0,2.2,2.8,1.3,3.4,4.2);x,y=4.6,.6;lathe('stone',x,y,[(3.4,-.1),(2.9,2.4),(2.6,5),(2.6,7.0),(3.1,7.9),(3.1,8.5)],32);crenels(x,y,3.1,8.5,14,.7,.34);[window(x+2.7*math.cos(a),y+2.7*math.sin(a),4.6,.5,1.6,a) for a in LIT];flag(x,y,8.6,2.6,2.2,1.2);hall(-3.6,2.6,7.4,4.0,0,4.4,3.4,ww=.46);box('stone',(-7.4,-1.6,0),(3.2,3.4,1.8),.5);ragged(-7.4,-1.6,3.2,3.4,1.8,.5,3);heap(-3.6,-3.6,.8,5);logs(2.2,-4.6,.1);return
    P=poly(11,13.0,9.2,0,.4);yard(P,.12);H.ring_wall(P,0,4.6,1.0,gap=(0,),gate=2.2);[lathe('stone',x,y,[(1.4,-.1),(1.15,2),(1.1,5.4),(1.3,5.9)],18) for k,(x,y) in enumerate(P) if k>1];yy=P[0][1];arch(0,yy,0,3.2,4.6,2.0,5.0,6.2,ring='bronze');A=[(-3.2,-4.6),(-6.4,-3.6),(-9.2,.4),(-6.6,5.2),(-.6,6.8),(5.4,5.2),(8.2,1.0)]
    for k,(p,q) in enumerate(zip(A,A[1:])):
        p=np.array(p);q=np.array(q);c=(p+q)/2;L=np.linalg.norm(q-p)+1.0;r=math.atan2(*(q-p)[::-1]);z=3.8+k*(1.2 if n==4 else 1.6);d=4.2
        if n==5 or k<2:hall(*c,L,d,0,z,3.6,rot=r,butt=False,ww=.44,wh=1.6);k in(2,3,4) and hall(*c,L,d,0,z,3.6,rot=r+PI,butt=False,ww=.44,wh=1.6)
        elif k<4:box('stone',(*c,0),(L,d,z),r);rafters(*c,L,d,z,3.4,r)
        else:zz=(4.4,3.0)[k-4];box('stone',(*c,0),(L,d,zz),r);ragged(*c,L,d,zz,r,k)
    x,y=8.0,-1.2
    if n==4:rstump(x,y,2.9,8.0,4);ladder(x-.6,y-2.9,.1,8.2,1.5);[box('timber',(x+3.4*math.cos(a),y+3.4*math.sin(a),z),(1.2,1.9,.18),a) for z in(3.8,6.4) for a in(-.95,-.45,.05,.5)];shear(x,y,8.0,6.0);heap(-1.4,1.6,1.1,5);logs(-3.6,-7.0,0) if 0 else None;heap(3.0,-5.2,.8,6);return
    lathe('stone',x,y,[(3.5,-.1),(3.0,3),(2.6,8),(2.6,15.0),(3.3,16.4),(3.3,17.2)],32);crenels(x,y,3.3,17.2,16,.7,.34);[window(x+2.75*math.cos(a),y+2.75*math.sin(a),z,.5,1.7,a) for a in LIT for z in(4.6,8.0,11.4)];flag(x,y,17.3,3.0,2.4,1.3);banner(x,y-2.65,13.6,1.8,3.6,off=.4);rtower(-9.4,5.4,1.5,-.1,13.8,roof='')
# ---- House Moon ----
gate('elderwood',(0,4.8),(0,6.3),(0,8.2))
def elderwood(n):
    # a white cottage with an herb garden, a small priory, a cloister with a dug pool, then the crescent of arches
    style((1.40,1.48,1.78),(1.25,1.36,1.70),(1.1,1.18,1.42))
    if n==1:
        hut(-1.6,1.8,4.6,3.2,2.3,2.4,0,'stone','thatch');box('stone',(.2,2.8,0),(.8,.8,5.2));leanto(1.9,2.0,2.2,2.4,1.9);well(4.6,1.2);[ball('ivy',2.8+1.9*math.cos(a),-1.9+1.2*math.sin(a),.25,.42,.36,.4,7) for a in np.linspace(0,2*PI,11)];yard(poly(14,1.6,1.0,2.8,-1.9),.04,'earth');[ball('ivy',2.8+k*.7,-1.9,.2,.26,.24,.3,6) for k in(-1,0,1)];hedge([(-5.8,-4.2),(6.2,-4.2)],1.0,.6,gap=(0,1),gate=1.5);return
    if n==2:
        P=rect(8.4,6.4);ring_wall(P,0,1.9,.7,gap=(0,),gate=1.7);box('stone',(-2.0,3.0,-.1),(9.0,3.4,3.6));gable(-2.0,3.0,9.0,3.4,3.5,2.6);[window(-2.0+k*1.9,1.3,1.0,.55,1.8,-PI/2) for k in(-2,-1,1,2)];window(-2.0,1.3,0,1.0,2.1,-PI/2,'ember');box('stone',(4.6,1.4,-.1),(3.6,6.4,4.4));gable(4.6,1.4,6.4,3.6,4.3,3.2,PI/2);window(4.6,-1.82,1.2,.9,2.6,-PI/2);window(4.6,-1.82,4.6,.5,1.2,-PI/2);[window(6.42,1.4+k*1.8,1.2,.5,2.0,0) for k in(-1,0,1)]
        [box('trim',(4.6+s*.35,1.0,7.4),(.2,.8,1.3)) for s in(-1,1)];[(patch(x,y,2.6,1.7)) for x,y in((-5.6,-1.2),(-2.4,-1.2),(-5.6,-3.8),(-2.4,-3.8))];return
    if n==3:
        P=poly(10,10.0,7.2,0,.2);yard(P,.1);ring_wall(P,0,3.2,.8,gap=(0,),gate=2.0);[lathe('stone',s*2.2,P[0][1],[(.9,-.1),(.75,1),(.75,4.2),(.95,4.5)],16) for s in(-1,1)];hall(-5.2,1.0,6.4,3.4,0,5.0,2.8,rot=PI/2-.25,butt=False);arcade((-3.0,3.2),(3.0,3.2),0,3.6,4);box('stone',(0,4.4,0),(6.2,2.2,4.0));gable(0,4.4,6.2,2.6,4.0,1.8);yard(poly(20,3.4,2.2,.6,-1.6),.13,'earth');[box('stone',(.6+3.5*math.cos(a),-1.6+2.3*math.sin(a),.1),(.9,.6,.4),a+PI/2) for a in np.linspace(2.4,5.6,9)];rstump(6.0,2.4,2.3,3.4,3,wins=False);crane(3.2,1.6,0,6.6,4.4,.2);heap(5.2,-2.4,.8,4);return
    N=11;cx,cy=0,.2;R=[(cx+12.2*math.cos(a),cy+8.6*math.sin(a)) for a in np.linspace(-.62,PI+.62,N)];yard(poly(28,13.4,9.8),.05)
    if n==4:yard(poly(28,6.4,4.3,0,-1.4),.08,'earth');[box('stone',(6.5*math.cos(a),-1.4+4.4*math.sin(a),.05),(1.3,.7,.5),a+PI/2) for a in np.linspace(1.6,5.6,16)]
    else:pool(0,-1.4,6.4,4.3)
    for k,(p,q) in enumerate(zip(R,R[1:])):
        c=((p[0]+q[0])/2,(p[1]+q[1])/2);L_=math.dist(p,q);r=math.atan2(q[1]-p[1],q[0]-p[0]);m=(c[0]*.90,(c[1]-cy)*.88+cy);st=0 if n==5 or k>6 else 1 if k>4 else 2;h=6.4 if n==5 else 4.8
        if st<2:arcade((q[0]*.78,(q[1]-cy)*.74+cy),(p[0]*.78,(p[1]-cy)*.74+cy),0,4.4,2);box('stone',(*m,0),(L_*.98,2.6,h),r);[window(m[0]+math.sin(r)*s*1.32+math.cos(r)*u,m[1]-math.cos(r)*s*1.32+math.sin(r)*u,h-2.4,.5,1.6,r-s*PI/2) for s in(-1,1) for u in(-1.1,1.1)];gable(*m,L_*1.06,2.8,h,1.7,r,.35) if st==0 else rafters(*m,L_,2.7,h,1.8,r)
        else:zz=(.8,1.0,1.6,2.4,3.4)[k];box('stone',(*m,0),(L_*.98,2.6,zz),r);ragged(*m,L_*.98,2.6,zz,r,k)
    x,y=0,7.6
    if n==4:
        rstump(x,y,4.6,4.6,5,n=0);[(box('stone',(x+4.2*math.cos(a),y+4.2*math.sin(a),4.5),(.9,.8,4.4 if 2<k<15 else 2.0+k%3*.7),a),window(x+4.62*math.cos(a+.196),y+4.62*math.sin(a+.196),1.4,.6,2.3,a+.196,'black')) for k,a in enumerate(np.linspace(-PI-.3,PI-.3,17)[:-1])];[box('trim',(x+4.2*math.cos(a),y+4.2*math.sin(a),8.9),(1.0,1.75,.6),a) for a in np.linspace(-PI-.3,PI-.3,17)[3:13]+.196];shear(x-.4,y-.6,4.6,8.4);ladder(x+2.2,y-4.4,.1,4.8,1.2)
        (u,v)=R[-1];rstump(u,v,1.4,5.6,3);(u,v)=R[0];rstump(u,v,1.4,3.6,4,wins=False);heap(8.0,-1.6,1.0,6);logs(3.6,-7.6,.1);heap(7.6,-6.4,.8,7);return
    for k in(0,N-1):u,v=R[k];lathe('stone',u,v,[(1.7,-.1),(1.3,2.2),(1.1,11.0),(1.6,11.8),(1.6,12.6)],24);crenels(u,v,1.6,12.6,10,.4,.2);[window(u+1.2*math.cos(a),v+1.2*math.sin(a),z,.36,1.4,a) for z in(5,8.4) for a in(-1.57,-.3)];banner(u,v-1.25,10.6,1.1,3.0,off=.2)
    lathe('stone',x,y,[(5.0,-.1),(4.6,1.2),(4.6,10.4),(4.9,10.8),(4.9,11.2)],36);[window(x+4.6*math.cos(a),y+4.6*math.sin(a),7.4,.6,2.2,a) for a in np.linspace(-PI,.2,13)];lathe('roof',x,y,[(5.2,11.1),(4.2,12.2),(2.4,13.4),(.05,14.6)],34,False);flag(x,y,14.4,2.6,2.2,1.2)
# ---- House Wolf ----
gate('southwatch',(6.6,.4),(9.4,0),(11.0,0))
def southwatch(n):
    # a turf dugout, a winter camp of tents, a first timber hall on a bank, then the giant hall's frame
    style((.98,.88,.72),(.8,.7,.55),(.72,.62,.46))
    def watch(x,y,z,roof=0,f=0):
        for i in(-1,1):
            for j in(-1,1):lathe('log',x+i*1.25,y+j*1.25,[(.34,0),(.28,z+(3.2 if roof else 1.2))],8)
        for q in np.arange(2,z-1,2.6):[box('beam',(x,y+j*1.25,q),(2.9,.22,.26)) for j in(-1,1)];[box('beam',(x+i*1.25,y,q),(.22,2.9,.26)) for i in(-1,1)]
        box('beam',(x,y,z),(3.8,3.8,.35));H.palisade(rect(1.75,1.75,x,y),z+.2,1.1);f and flag(x,y,z+.3)
        if roof:pyramid(x,y,3.4,3.4,z+3.3,2.8,.5,eave='beam',fin=False)
    if n==1:
        ball('grass',-1.6,2.0,-.2,4.0,3.2,3.1,18);box('timber',(-1.6,-.5,-.1),(3.2,1.6,2.3));add('timber',[(-3.2,-1.3,2.2),(0,-1.3,2.2),(-1.6,-1.3,3.3)],[(0,1,2)]);gable(-1.6,-.5,1.6,3.4,2.2,1.1,PI/2,.4,'roof','timber');window(-1.6,-1.32,0,1.0,1.8,-PI/2,'ember');box('stone',(-.6,2.8,2.2),(.7,.7,1.8));rack(4.0,1.6,2.8,.1,'timber');rack(4.2,-1.8,2.4,-.1,'dark');logs(-5.2,-2.8,.3);fence([(-6.2,-4.2),(6.2,-4.2),(6.2,4.4),(-6.2,4.4)],1.1,gap=(1,),gate=1.4);return
    if n==2:
        P=poly(12,9.4,6.8);H.palisade(P,0,2.2,gap=(3,),gate=1.5);[tent(x,y,1.7,3.6) for x,y in((-5.0,1.6),(-3.6,-3.2))];box('log',(1.6,3.0,-.1),(8.0,3.4,2.1));gable(1.6,3.0,8.0,3.4,2.0,2.4,0,.8,'thatch','log');window(1.0,1.26,0,1.0,1.7,-PI/2,'ember');window(3.6,1.26,.8,.5,.8,-PI/2)
        [box('timber',(3.0,-2.6,.9),(3.0,1.5,.7),.25)];[wheel(3.0+u*1.1+.1,-2.6+u*.3-.85,.6,.62,'timber',.25,6,.16) for u in(-1,1)];[horn('log',-.4+.8*math.cos(a),-1.0+.8*math.sin(a),0,-.6*math.cos(a),-.6*math.sin(a),1.1,.14,.4) for a in np.linspace(0,5.4,6)];rack(-6.4,-1.0,2.0,1.2,'timber');return
    if n==3:
        P=poly(12,11.0,7.8);H.palisade(P,0,3.0,gap=(3,),gate=1.7);slab(rect(7.0,3.6,-.6,2.4),-.1,1.2,'earth',1.1,'earth');longhouse(-.6,2.4,12.0,5.4,1.2,4.6,4.6,horns=False,wins=5);[box('plank',(-.6,-2.2+k*.5,.25*k),(2.4,.5,.25)) for k in range(5)];hut(-6.6,-2.6,2.8,3.4,1.9,1.6,PI/2,'log','thatch');x,y=6.6,-3.0;[lathe('log',x+i*1.25,y+j*1.25,[(.34,0),(.28,3.2+i+j)],8) for i in(-1,1) for j in(-1,1)];logs(2.6,-4.6,.1);logs(-1.6,-5.4,0);return
    P=poly(12,14.0,9.8);slab(poly(12,13.4,9.2),-.1,.7,'earth',1.09,'earth');H.palisade(P,0,3.4,gap=(0,),gate=2.0);frame(0,-9.6,0,4.6,4.4);slab(rect(9.6,4.6,.2,3.4),.4,3.4,out=1.05,top='floor');stairs([(0,-3.6,.7),(0,-1.2,3.4)],3.0);porch(13.6,0,0,'timber');x,y=.2,3.4
    if n==4:
        # the giant hall stands as a skeleton
        for k in range(9):u=x-8+k*2;[box('beam',(u,y+s*3.6,3.4),(.46,.46,4.2)) for s in(-1,1)]
        [box('beam',(x,y+s*3.6,7.4),(16.6,.4,.4)) for s in(-1,1)];box('timber',(x-4.2,y-3.5,3.4),(8.0,.3,2.6));box('timber',(x-8,y,3.4),(.3,7,4));rafters(x,y,16.4,7.4,7.6,6.0,0,1.35);scaffold((x+.8,y-4.8),(x+8.4,y-4.8),3.4,9.2);crane(10.4,-1.4,.7,10.4,6.6,PI*.78,'timber')
        longhouse(-9.0,-3.4,5.0,3.0,.7,3.2,2.8,rot=PI/2,horns=False);hut(8.6,-5.0,3.6,2.8,2.0,1.6,.4,'log','thatch',z=.7);watch(-12.0,4.6,6.4);[lathe('log',11.6+i*1.2,4.6+j*1.2,[(.34,0),(.28,4.4+i-j)],8) for i in(-1,1) for j in(-1,1)];logs(-3.6,-6.6,0);logs(3.6,-6.4,.1);return
    longhouse(x,y,15.4,7.0,3.4,7.6,5.8,horns=False,wins=6);longhouse(-9.0,-3.4,5.0,3.0,.7,3.2,2.8,rot=PI/2,horns=False);longhouse(9.2,-3.6,5.0,3.0,.7,3.2,2.8,rot=PI/2,horns=False);watch(-12.0,4.6,9.0,1);watch(12.2,4.4,7.4,1);sqtower(6.4,6.6,4.0,0,13.4,0,True,0);[horn('log',.2+.9*math.cos(a),-5.8+.9*math.sin(a),.7,-.7*math.cos(a),-.7*math.sin(a),1.3,.16,.5) for a in np.linspace(0,5.4,7)]
# ---- House Stone ----
gate('stonehold',(0,5.0),(0,7.4),(0,8.7))
def stonehold(n):
    # a quarryman's cottage, a strong farmhouse, one fat round tower, then ring inside ring
    style((1.34,1.30,1.24),(1.18,1.14,1.05),(1.15,1.1,1.0))
    if n==1:
        hut(-3.0,1.8,4.0,3.4,2.2,2.0,0,'stone');box('stone',(-4.4,3.0,0),(.9,.9,5.0));yard(poly(10,3.2,2.6,3.2,.4),.03,'earth');[box('stone',(3.2+a,.4+b,0),(w,d,h),r,.05) for a,b,w,d,h,r in((-1.0,1.9,2.6,1.3,1.6,0),(1.4,1.7,1.8,1.5,2.4,.1),(2.4,.2,1.4,1.6,1.3,.1),(-.6,-.2,1.2,.9,.7,.3),(.8,-1.0,1.2,.9,.7,-.2))];crane(.6,.8,0,5.0,3.6,.15);heap(-4.0,-2.6,.6,3);fence([(-6.4,-4.4),(6.8,-4.4)],1.0,gap=(0,1),gate=1.5);return
    if n==2:
        P=poly(6,9.4,7.0,0,0);ring_wall(P,0,2.0,1.3,gap=(0,),gate=1.8);x,y=-1.8,2.0;box('stone',(x,y,-.1),(6.4,5.0,5.4),0,.12);gable(x,y,6.2,4.8,5.3,2.6);[window(x+k*1.8,y-2.44,3.2,.5,1.0,-PI/2) for k in(-1,1)];window(x+1.4,y-2.44,2.6,.9,1.7,-PI/2,'ember');stairs([(x-3.6,y-3.1,0),(x+1.2,y-3.1,2.6)],1.2);box('stone',(x+1.4,y-3.1,0),(1.6,1.2,2.6));box('stone',(x-2.6,y+.6,5),(1.1,1.1,3.6));hut(4.8,1.6,3.8,3.2,2.0,1.6,PI/2,'stone','thatch');box('stone',(3.2,-2.8,0),(1.4,1.0,.8));box('stone',(5.0,-2.6,0),(1.2,1.0,.8),.2);return
    if n==3:
        P=poly(8,10.6,7.8,0,.3);slab(poly(8,11.0,8.2,0,.3),-.2,.8,out=1.05,top='floor');ring_wall(P,.6,4.0,1.4,gap=(0,),gate=2.1);y=P[0][1];arch(0,y-.2,.7,2.4,3.2,1.6,4.0,5.2);ramp('floor',(0,y-2.4,0),(0,y-.8,.8),2.8);[drum(*P[k],1.8,.4,5.2,rows=0) for k in(0,1)];drum(-1.0,1.8,3.9,.8,9.4,rows=2,batter=.18,ban=3.4);flag(-1.0,1.8,9.6,2.6,2.2,1.2);hall(6.2,1.6,4.4,3.0,.8,3.8,2.2,rot=-1.3);[rstump(*P[k],1.9,2.4,k,wins=False) for k in(3,6)];heap(4.4,-3.2,.8,3);heap(-5.6,-2.6,.8,4);return
    P=poly(8,12.0,8.8,0,.3);slab(poly(8,12.9,9.6,0,.3),-.2,1.4,out=1.07,top='floor');H.ring_wall(P,1.2,5.4,1.8,gap=(0,),gate=2.3);y=P[0][1];arch(0,y-.4,1.3,2.8,3.8,2.2,5.0,6.2);ramp('floor',(0,y-4.4,0),(0,y-1.4,1.4),3.4);Q=poly(6,6.9,5.0,0,1.4)
    if n==4:
        for k,(x,yy) in enumerate(P):
            if k in(0,1,2,7):drum(x,yy,2.35 if k>1 else 2.0,1.0,6.8,rows=1)
            else:lathe('stone',x,yy,[(2.6,1),(2.35,2.0),(2.3,3.0)],30);rstump(x,yy,2.3,3.0,k,wins=False)
        slab(poly(6,7.4,5.5,0,1.4),1.2,3.8,out=1.06,top='floor');[rstump(*Q[k],1.9,z,k+3,wins=False) for k,z in enumerate((5.0,4.4,5.4,6.6,6.0,5.6))];H.wall(Q[5],Q[0],3.6,6.4,1.3);H.wall(Q[4],Q[5],3.6,7.0,1.3);rstump(0,1.6,4.1,8.6,4);spiral(0,1.6,4.9,3.8,8.2,-3.4,2.2);crane(-.6,1.8,8.6,6.2,7.0,.2);[box('stone',(s*3.4,y-3.4,-.1),(1.9,2.6,1.7+.5*s),.1) for s in(-1,1)];crane(9.0,-1.4,1.4,7.4,4.8,PI*.8);heap(-7.8,-11.0,.9,6);return
    for k,(x,yy) in enumerate(P):drum(x,yy,2.35 if k>1 else 2.0,1.0,7.0,rows=1,ban=2.2 if k in(0,1,2,7) else 0)
    slab(poly(6,7.4,5.5,0,1.4),1.2,4.4,out=1.06,top='floor');H.ring_wall(Q,4.2,8.4,1.5);[drum(x,yy,1.9,4.0,10.0,rows=1,batter=.16) for x,yy in Q];drum(0,1.6,4.1,4.4,15.6,rows=2,batter=.12,ban=4.0);flag(0,1.6,15.8,3.0,2.4,1.3);[box('stone',(s*3.2,y-3.2,-.1),(1.8,2.6,.9)) for s in(-1,1)]

# ---- House Char ----
gate('charhold',(0,5.0),(0,7.0),(0,7.2))
def charhold(n):
    # charcoal burners by their smoking mounds, a casting shed, a small black forge hall, then the great one without its blades
    style((.24,.22,.25),(.36,.30,.31),(.30,.26,.27))
    if n==1:
        hut(-3.2,2.0,3.8,3.0,1.8,2.0,0,'stone');[(lathe('earth',x,y,[(r,-.1),(r*.86,r*.5),(r*.5,r*.95),(r*.16,r*1.12)],16,False),lathe('ember',x,y,[(r*.16,r*1.10),(.02,r*1.16)],8,False),window(x-.2,y-r*.90,0,.5,.7,-PI/2,'hearth',False)) for x,y,r in((2.2,1.6,2.1),(5.0,-.4,1.5))];logs(-1.6,-2.2,.1);logs(-4.6,-1.6,1.2);yard(poly(9,1.6,1.0,1.4,-2.6),.03,'black');fence([(-6.2,-4.4),(7.0,-4.4)],1.0,gap=(0,1),gate=1.5);return
    if n==2:
        P=poly(7,9.0,6.6,0,0);H.palisade(P,0,2.6,gap=(0,),gate=1.7);x,y=-1.6,2.2;box('stone',(x,y,-.1),(9.0,4.4,3.4));gable(x,y,9.0,4.4,3.3,2.2);box('stone',(x,y,4.4),(5.0,1.5,1.7));gable(x,y,5.0,1.5,6.1,1.0);[window(x+k*1.4,y-.76,5.0,.7,.8,-PI/2,'ember',False) for k in(-1,0,1)];window(x-1.6,y-2.22,0,2.0,2.4,-PI/2,'ember');[window(x+k,y-2.22,1.0,.6,1.3,-PI/2) for k in(1.2,3.0)]
        lathe('rubble',5.6,.4,[(2.0,-.1),(1.2,1.0),(.3,1.7),(.02,1.8)],9,False);[box('iron',(2.4+k*.7,-3.0,0),(.45,2.0,.4)) for k in range(4)];shed(-5.8,-1.6,2.4,2.6,1.8,1.0,PI/2,'thatch');return
    if n==3:
        P=rect(9.4,6.8);yard(P,.12);ring_wall(P,0,3.2,1.0,gap=(0,),gate=2.0);y=P[0][1];arch(0,y-.1,0,2.4,3.0,1.4,3.8,4.6,ring='iron');x,y=-1.0,2.0;box('stone',(x,y,0),(6.4,5.6,6.4));gable(x,y,5.6,6.4,6.4,4.0,PI/2,.4);[window(x+k*1.7,y-2.8,1.4,.8,3.2,-PI/2,'ember') for k in(-1,0,1)];[window(x+3.2,y+k*1.5,1.6,.7,2.6,0,'ember') for k in(-1,1)]
        lathe('stone',5.4,3.4,[(1.5,0),(1.15,3),(1.0,4.4)],16);rstump(5.4,3.4,1.0,4.4,2,wins=False);ladder(5.4,2.3,.1,4.6,1.0);[box('earth',(u,v,.02),(4.2,.7,.14),q) for u,v,q in((-3.0,-3.6,.5),(3.4,-3.4,-.5))];heap(6.4,-1.6,.8,3);hut(-6.8,.6,2.6,3.0,1.9,1.5,PI/2,'timber');return
    P=poly(9,13.0,9.2,0,.2);yard(P,.12);H.ring_wall(P,0,5.6,1.1,gap=(0,),gate=2.2);yy=P[0][1];arch(0,yy,0,2.8,4.8,1.8,5.0,6.6,ring='iron');x,y=0,3.2;lamp((0,-3,3),90,(1,.4,.12))
    def forge(W,h,st):
        box('stone',(x,y,0),(8.6,6.6,W));(rafters if st else gable)(x,y,6.6,8.6,W,h,PI/2);[window(x+k*2.0,y-3.3,q,.85,3.6,-PI/2,'black' if st else 'ember') for k in(-1,0,1) for q in((2.0,) if W<11 else (2.0,7.0))];[window(x+4.3,y+k*1.9,2.0,.7,3.4,0,'black' if st else 'ember') for k in(-1,1)]
    def trenches(m):
        for p,q in(((-1.4,-1.0),(-4.8,-4.4)),((-4.8,-4.4),(-10.6,-4.2)),((1.6,-1.0),(5.0,-4.6)),((5.0,-4.6),(10.6,-3.8))):p=np.array(p);q=np.array(q);c=(p+q)/2;L=np.linalg.norm(q-p);t=math.atan2(*(q-p)[::-1]);box(m,(*c,.1),(L+.5,.62,.10),t);[box('stone',(c[0]-math.sin(t)*s*.5,c[1]+math.cos(t)*s*.5,.1),(L,.28,.42),t) for s in(-1,1)]
    if n==4:
        [sqtower(*P[k],2.5,-.1,6.8,0,win=False) for k in(2,8)];[stump(*P[k],2.5,2.5,z,k,wins=False) for k,z in((3,4.2),(5,6.4),(7,3.0))];forge(6.4,5.0,1);[stump(x+i*4.6,y+j*3.6,2.0,2.0,z,int(z*3),wins=False) for i,j,z in((-1,-1,7.4),(1,-1,5.0),(1,1,7.8),(-1,1,9.0))];trenches('earth')
        for u,v,z in((-7.4,2.8,6.6),(8.0,3.6,3.4)):lathe('stone',u,v,[(1.6,0),(1.15,4),(1.05,z)],16);rstump(u,v,1.05,z,3,wins=False)
        shear(-7.4,2.8,6.6,4.4);crane(5.6,-1.2,0,9.4,5.6,PI*.8);scaffold((-6.0,-1.6),(-3.2,-1.6),0,9.0);[box('iron',(4.4+k*.7,-6.0,0),(.45,2.0,.4)) for k in range(4)];heap(-3.6,-6.4,.8,5);return
    [sqtower(*P[k],2.5,-.1,7.6,0,win=False,ban=2 if k in(2,8) else 0) for k in range(2,9)];forge(12.8,5.4,0);[box('stone',(x+i*4.5,y+j*3.5,0),(1.9,1.9,13.6),0,.12) for i in(-1,1) for j in(-1,1)];trenches('earth');[lathe('stone',u,v,[(1.6,0),(1.15,4),(.95,z-1),(1.15,z-.5),(1.15,z)],16) for u,v,z in((-7.4,3.8,11.0),(7.6,4.6,12.6))];hall(8.2,-.8,5.4,3.6,0,5.0,3.6,rot=-1.2);banner(x,y-3.35,12.6,1.8,3.0,off=.3);flag(x,y+2.6,18.4,2.6,2.2,1.2)
# ---- House Ashborne ----
gate('ashenhold',(0,4.8),(0,6.8),(0,6.8))
def slim(x,y,r,z,seed=0,cap=0):
    # one of the thin eight-sided towers: seed for one still going up
    if seed:lathe('stone',x,y,[(r*1.35,-.1),(r*1.05,3),(r*.98,z)],8);rstump(x,y,r*.98,z,seed,wins=False)
    else:
        lathe('stone',x,y,[(r*1.35,-.1),(r*1.05,3),(r*.95,z-1.2),(r*1.25,z-.5),(r*1.25,z)],8);crenels(x,y,r*1.25,z,8,.5,.22)
        if cap:cone(x,y,r*1.1,z,cap,8)
    [window(x+r*.98*math.cos(a),y+r*.98*math.sin(a),q,.30,1.7,a,'black' if seed else 'glow') for a in(-1.57,-.4) for q in((z-3.4,) if z<9 else (z-3.4,z-7.4))]
def blank(P,z,t=1.2,gate_=1.6,gap=(0,),skip=()):
    # walls without a single window
    n=len(P)
    for k in range(n):
        if k in skip:continue
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float);h=z[k] if isinstance(z,(list,tuple)) else z
        if k in gap:m=(p+q)/2;d=(q-p)/np.linalg.norm(q-p)*gate_;H.wall(p,m-d,0,h,t,slits=False);H.wall(m+d,q,0,h,t,slits=False)
        else:H.wall(p,q,0,h,t,slits=False)
        post(p,0,h,t)
def darkgate(x,y,w,h,W,HH):arch(x,y,0,w,h,1.6,W,HH,glow=False);add('black',[(x-w/2,y+.7,0),(x+w/2,y+.7,0),(x+w/2,y+.7,h),(x-w/2,y+.7,h)],[(0,1,2,3)])
def ashenhold(n):
    # a hermit's cell under a blank wall, a house that shows nothing to the road, a dark chapel, then thin towers climb beside it
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34))
    if n==1:
        H.wall((5.0,4.0),(-5.6,4.0),0,4.4,.8,slits=False);H.wall((-5.6,4.0),(-5.6,-1.0),0,3.4,.8,slits=False);[post(p,0,z,.8) for p,z in(((5.0,4.0),4.4),((-5.6,4.0),4.4),((-5.6,-1.0),3.4))]
        box('stone',(-2.0,1.6,-.1),(2.8,3.6,3.4));gable(-2.0,1.6,3.6,2.8,3.3,2.4,PI/2,.35);window(-2.0,-.2,0,.9,1.8,-PI/2,'ember');window(-2.0,-.2,3.2,.4,1.0,-PI/2);window(-.6,1.8,1.2,.34,1.4,0);[box('beam',(2.4+s*.7,1.0,0),(.22,.22,3.4)) for s in(-1,1)];gable(2.4,1.0,2.2,1.2,3.3,.8,0,.25,'roof','timber');lathe('bronze',2.4,1.0,[(.42,2.0),(.36,2.4),(.2,2.8),(.04,3.0)],10,False);patch(3.2,-2.0,3.0,1.8);[box('stone',(-4.0+k*1.3,-2.2-.3*(k%2),0),(.5,.2,.9),.1*k) for k in range(3)];fence([(-5.6,-4.4),(6.0,-4.4)],1.0,gap=(0,1),gate=1.4);return
    if n==2:
        P=rect(7.6,6.0);blank(P,3.8,1.0,1.4);[gable(x,y,w,d,3.4,h,q,.2) for x,y,w,d,h,q in((0,4.4,14.6,3.0,2.0,0),(-6.0,-.4,8.6,2.8,1.8,PI/2),(6.0,-.4,8.6,2.8,1.8,PI/2))];[box('stone',(x,y,0),(w,d,3.4)) for x,y,w,d in((0,4.4,14.6,2.6),(-6.0,-.4,2.4,8.6),(6.0,-.4,2.4,8.6))];[window(k*2.0,3.08,1.0,.6,1.6,-PI/2) for k in(-1,1)];window(0,3.08,0,1.0,2.1,-PI/2,'ember');darkgate(0,-6.2,1.5,2.8,3.0,4.4);box('stone',(-4.4,4.8,3),(1,1,5.2));well(1.6,-1.6);return
    if n==3:
        P=[(-9.2,-6.6),(9.2,-6.6),(8.0,6.4),(-8.0,6.4)];yard(P,.12);blank(P,3.4,1.0,1.5);y=P[0][1];darkgate(0,y-.2,1.6,3.0,3.4,4.6);x,y=-3.2,1.6;box('stone',(x,y,0),(4.4,7.4,7.0));gable(x,y,7.4,4.4,7.0,5.0,PI/2,.4);window(x,y-3.7,3.4,1.1,4.2,-PI/2);[window(x+2.2,y+k*2.0,3.0,.5,3.0,0) for k in(-1,0,1)];slim(4.4,2.6,1.3,5.0,3);[box('timber',(4.4,1.0,z),(2.4,1.0,.16)) for z in(2.4,4.4)];[box('beam',(4.4+s*1.1,.6,0),(.2,.2,5.8)) for s in(-1,1)];heap(4.8,-2.6,.8,4);logs(1.0,3.8,.1);return
    P=poly(7,11.6,9.4,0,.6);yard(P,.12);yy=P[0][1];x,y=-.6,2.4
    if n==4:
        blank(P,[5.8,5.4,4.2,5.0,5.0,5.8,5.8],1.3,1.6);darkgate(0,yy-.2,1.6,5.2,4.0,7.2);box('stone',(x,y,0),(5.4,10.0,9.4));gable(x,y+2.4,5.2,5.4,9.4,5.6,PI/2,.4);rafters(x,y-2.5,5.0,5.4,9.4,5.6,PI/2);window(x,y-5,4.0,1.3,4.8,-PI/2,'black');[window(x+2.7,y+k*2.2,4.6,.5,3.8,0,'black') for k in(-1.5,-.5,.5,1.5)]
        # the flying arches on their wooden centring
        for k in(-1,0,1):
            u=x+5.6;box('stone',(u,y+k*3.2,0),(1.2,.9,5.4 if k<1 else 3.0),0,.1)
            if k<1:[box('beam',(x+2.9+(u-x-2.9)*t,y+k*3.2,5.0+2.6*math.cos(t*PI/2)-.3),(.55,.5,.34)) for t in np.linspace(.05,1,8)];[box('beam',(q,y+k*3.2,0),(.2,.2,6.4)) for q in(x+3.7,x+4.6)]
        slim(-4.6,-3.0,1.15,13.6,3);slim(3.6,7.0,1.6,9.6,4);slim(3.0,-3.0,.95,5.4,5);slim(-5.2,6.8,1.25,8.0,6);[box('timber',(-4.6,-4.6,z),(2.2,1.0,.16)) for z in np.arange(2.6,13,2.8)];[box('beam',(-4.6+s,-5.0,0),(.2,.2,13.4)) for s in(-1,1)];crane(7.6,1.4,0,8.4,5.0,PI*.7);heap(5.0,-4.2,.9,7);return
    blank(P,7.2,1.3,1.6);darkgate(0,yy-.2,1.6,5.2,4.0,8.4);[lathe('stone',*P[k],[(1.5,-.1),(1.2,2),(1.15,8.2),(1.35,8.6)],8) for k in range(1,7)];box('stone',(x,y,0),(5.4,10.0,12.0));gable(x,y,10.0,5.4,12.0,5.6,PI/2,.4);[window(x+k*1.3,y-5,3.0,.62,5.0,-PI/2) for k in(-1,1)];[window(x+2.7,y+k*2.2,6.4,.5,4.0,0) for k in(-1.5,.5)];[fly((x+s*6.0,y+k*3.2),(x+s*2.7,y+k*3.2),6.0,9.6) for s in(-1,1) for k in(-1,1)]
    slim(-4.4,-3.2,1.15,14.6);slim(3.4,6.6,1.6,17.6);slim(2.9,-3.0,.95,11.8);slim(-4.8,6.8,1.25,15.0);flag(3.4,6.6,17.8,2.8,2.4,1.2)
gate('northgale',(0,4.8),(0,6.8),(0,7.6))
def northgale(n):
    # a sheepfold, a wool farm in the wind, a blank wall with one plain tower, then three towers and the bent frame of a hood
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));P6=[(-13.2,-4.6),(-5,-8.4),(5,-8.4),(13.2,-4.6),(11.4,7.6),(-11.4,7.6)]
    if n==1:
        for k in range(26):
            a=2*PI*k/26
            if not 4.4<a<5.0:box('stone',(3.0+2.9*math.cos(a),.6+2.4*math.sin(a),-.1),(.55,.66,1.0+.16*(k%3)),a)
        [(ball('bone',x,y,.65,.52,.34,.34,8),ball('stone',x-.55,y-.08,.75,.2,.16,.2,6)) for x,y in((2.2,.6),(3.8,1.4),(3.4,-.4),(4.4,.2),(-.6,-2.4))];box('stone',(-3.2,2.0,-.1),(4.8,2.6,1.5));[lathe('stone',-3.2+s*2.4,2.0,[(1.3,-.1),(1.3,1.4)],16) for s in(-1,1)];gable(-3.2,2.0,4.8,2.8,1.4,1.7,0,.4,'roof');[lathe('roof',-3.2+s*2.5,2.0,[(1.55,1.2),(.9,2.1),(.02,3.0)],14,False) for s in(-1,1)];window(-3.6,.68,0,.9,1.4,-PI/2,'ember');window(-2.0,.68,.5,.4,.7,-PI/2);hay(-5.2,-1.6,.7);fence([(-6.4,-4.2),(6.6,-4.2)],1.0,gap=(0,1),gate=1.4);return
    if n==2:
        P=[(-9.2,-4.0),(-3.2,-6.4),(3.2,-6.4),(9.2,-4.0),(8.0,5.6),(-8.0,5.6)];ring_wall(P,0,1.8,1.0,gap=(1,),gate=1.6);box('stone',(-3.0,3.0,-.1),(7.8,4.0,2.9));pyramid(-3.0,3.0,8.2,4.4,2.8,3.2,.15,False,prof=((1,0),(.62,.62),(.40,1)));[window(-3.0+k*2.3,.98,.9,.55,1.2,-PI/2) for k in(-1,1)];window(-3.0,.98,0,1.0,1.9,-PI/2,'ember');box('stone',(-.6,4.0,0),(1.0,1.0,7.2));box('timber',(5.0,1.6,-.1),(3.0,6.4,2.0));gable(5.0,1.6,6.4,3.2,1.9,1.6,PI/2,.5,'thatch','timber')
        rack(-5.6,-2.2,3.4,.12);rack(-4.8,-3.4,3.0,.12);[ball('bone',x,y,.65,.52,.34,.34,8) for x,y in((1.4,-2.0),(2.4,-3.0),(.4,-3.2))];return
    if n==3:
        s=.76;P=[(x*s,y*s) for x,y in P6];yard(P,.12);blank(P,4.8,1.1,1.5,(1,));darkgate(0,P[1][1]-.2,1.6,3.8,3.4,6.0);x,y=-2.4,1.8;lathe('stone',x,y,[(3.4,-.1),(2.8,2.4),(2.5,6),(2.4,8.2),(2.9,9.2),(2.9,9.8)],10);crenels(x,y,2.9,9.8,12,.6,.3);[window(x+2.5*math.cos(a),y+2.5*math.sin(a),6.0,.34,1.8,a) for a in(-1.57,-.6)];hall(4.2,2.2,6.4,3.4,0,4.4,3.0,ww=.34,wh=1.7);lathe('stone',-7.0,.4,[(1.9,-.1),(1.6,1.6)],10);rstump(-7.0,.4,1.6,1.6,4,wins=False);heap(2.6,-2.8,.8,3);logs(6.4,-1.4,-.4);return
    yard(P6,.12);wz=5.4 if n==4 else 6.4;blank(P6,[wz,wz,wz,wz-(n==4),wz-(n==4)*1.8,wz-(n==4)*1.8],1.3,1.6,(1,));darkgate(0,-8.6,1.7,4.8,4.0,wz+1.0)
    def body(x,y,r,z,seed=0):
        lathe('stone',x,y,[(r*1.5,-.1),(r*1.2,z*.18),(r*.96,z*.55),(r*.92,z)] if seed else [(r*1.5,-.1),(r*1.2,z*.18),(r*.96,z*.55),(r*.92,z-1.6),(r*1.18,z-.6),(r*1.18,z)],10);[window(x+r*.95*math.cos(-1.1),y+r*.95*math.sin(-1.1),q,.26,1.9,-1.1,'black' if seed else 'glow') for q in np.arange(z*.3,z-3,4.2)]
        rstump(x,y,r*.92,z,seed,wins=False) if seed else crenels(x,y,r*1.18,z,int(r*5),.6,.3)
    if n==4:
        body(0,2.4,3.0,12.6,4);body(-7.0,1.4,2.3,6.4,5);x,y,r,z=7.0,1.8,2.2,9.6;body(x,y,r,z)
        # the first hood, still a frame
        for a in np.linspace(0,2*PI,9)[:-1]:
            Q=[(x+3.2*b+r*1.1*q*math.cos(a),y+.2*b+r*1.1*q*math.sin(a),z+6.4*t) for q,t,b in((1.02,.02,0),(.80,.34,.04),(.56,.60,.16),(.32,.82,.42),(.10,.95,.8))]
            for p,q in zip(Q,Q[1:]):
                for t in np.linspace(0,1,5)[:-1]:box('beam',tuple(p[i]+(q[i]-p[i])*t for i in range(3)),(.26,.26,.62))
        for q,t,b in((.80,.34,.04),(.56,.60,.16)):[box('beam',(x+3.2*b+r*1.1*q*math.cos(a),y+.2*b+r*1.1*q*math.sin(a),z+6.4*t),(.2,2*PI*r*q/14,.2),a) for a in np.linspace(0,2*PI,15)[:-1]]
        scafround(0,2.4,3.7,8.0,14.4,-2.9,.4);[box('beam',(3.0*math.cos(a),2.4+3.0*math.sin(a),7.4),(1.8,.24,.24),a) for a in np.linspace(-2.9,.4,6)];crane(-.8,2.6,12.6,5.2,6.4,PI*.96);hall(0,5.4,13,3.2,0,5.0,3.6,butt=False,ww=.3,wh=1.8);heap(-7.4,-3.4,1.0,6);logs(5.6,-4.6,.3);ladder(-7.0,-1.0,.1,6.6,1.2);return
    [lathe('stone',*p,[(1.5,-.1),(1.2,2),(1.15,wz+1),(1.35,wz+1.4)],8) for p in P6];body(0,2.4,3.0,16.2);body(-7.0,1.4,2.3,11.6);body(7.0,1.8,2.2,10.4);hall(0,4.8,14,3.6,0,6.6,4.4,ww=.30,wh=2.0);banner(0,-.6,12.0,2.0,4.0,off=.3);flag(0,2.4,16.4,2.8,2.4,1.2)
gate('gloamwatch',(-3.0,5.0),(-5.0,6.8),(-6.6,7.6))
def gloamwatch(n):
    # a peat cutter's long black house, a farm that turns its back, one half of a castle by the crack, then the second half and an arch between
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));A=[(-14.2,-6.6),(-9.0,-8.8),(-4.0,-7.6),(-4.6,8.4),(-13.4,7.4)];B=[(4.2,-7.6),(9.0,-9.0),(14.2,-5.6),(13.0,7.8),(2.8,8.4)]
    if n==1:
        box('stone',(.4,2.0,-.1),(9.4,2.8,1.7));gable(.4,2.0,9.4,3.0,1.6,2.1,0,.7,'thatch');window(-2.6,.6,0,.9,1.5,-PI/2,'ember');window(3.4,.6,.6,.45,.7,-PI/2);gable(-2.4,.2,1.4,2.0,1.7,.9,PI/2,.2,'roof','timber');[box('beam',(-2.4+k*.9,-.4,0),(.2,.2,1.8)) for k in(-1,1)];box('stone',(2.2,2.0,3.0),(.7,.7,1.7));[(box('earth',(x,y,-.05),(1.9,1.1,.8),q,.12),box('earth',(x,y,.7),(1.3,.7,.6),q,.12)) for x,y,q in((2.6,-1.8,.1),(5.0,-1.4,.3),(4.2,-3.0,0))];yard(poly(9,1.5,.8,.2,-2.8),.03,'black');ring_wall([(-6,-4.4),(6.4,-4.4)],-.1,.8,.6,gap=(0,1),gate=0);[box('stone',(x,-4.4,-.1),(1.1,.6,.9+.1*(int(x*7)%3))) for x in(*np.arange(-6.2,-4.2,1.1),*np.arange(-1.0,6.6,1.1))];return
    if n==2:
        P=[(-8.4,-6.2),(7.8,-6.2),(8.4,5.4),(-7.8,5.4)];[ring_wall([p,q],0,2.4,.9,gap=(1,)) for p,q in(((-8.4,-6.2),(-6.8,-6.2)),((-3.2,-6.2),(7.8,-6.2)),(P[1],P[2]),(P[2],P[3]),(P[3],P[0]))];box('stone',(-1.0,3.4,-.1),(12.0,3.4,3.0));gable(-1.0,3.4,12.0,3.4,2.9,2.6);box('stone',(5.0,.2,-.1),(3.4,7.0,3.6));gable(5.0,.2,7.0,3.4,3.5,2.8,PI/2);window(5.0,-3.32,1.0,.5,1.5,-PI/2);window(-2.0,1.68,0,1.0,2.0,-PI/2,'ember');window(1.4,1.68,1.0,.4,1.2,-PI/2);window(6.72,.6,1.2,.4,1.4,0);box('stone',(-5.6,4.0,0),(1,1,6.6));hay(-5.8,-1.4,.8);shed(-1.0,-2.6,3.0,2.2,1.8,.9,0,'thatch');return
    def crack(s=1):yard([(-3.2*s,-8.6*s),(3.4*s,-8.6*s),(1.8*s,8.6*s),(-4.2*s,8.6*s)],.03,'black');[box('rubble',(u*s,v*s,-.2),(.9,.8,.7+.3*math.sin(u*9)),u) for u,v in((-3.4,-7),(3.2,-6),(-3.6,-2),(2.6,-1),(-4,3),(2.2,4),(-4.0,7),(1.9,7.4))]
    if n==3:
        s=.76;crack(s);P=[(x*s,y*s) for x,y in A];yard(P,.12);blank(P,3.4,1.1,1.4);darkgate((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2-.1,1.6,3.0,3.2,4.6);box('stone',(-6.8,1.4,0),(4.0,6.0,5.2));gable(-6.8,1.4,6.0,4.0,5.2,3.6,PI/2,.4);window(-6.8,-1.6,2.4,.9,2.8,-PI/2);[window(-4.8,1.4+k*1.7,2.2,.4,2.0,0) for k in(-1,0,1)]
        Q=[(x*s,y*s) for x,y in B];yard(Q,.10,'earth');fence(Q,1.1,gap=(4,),gate=99);hut(6.6,2.4,4.2,3.2,2.0,1.8,0,'timber');[box('plank',(-3.2+k*.62,-1.4+.02*k,.9-.5*math.sin(k/9*PI)),(.5,1.2,.14)) for k in range(11)];[box('beam',(-3.2+k*.62,-1.4+s*.6,1.7-.5*math.sin(k/9*PI)),(.62,.09,.09)) for k in range(11) for s in(-1,1)];heap(8.2,-2.6,.9,4);logs(5.6,-3.6,.1);crane(3.8,1.2,0,6.4,4.6,.3);return
    crack();yard(A,.12);yard(B,.12);mx,my=-11.6,-7.7
    g=((A[0][0]+A[1][0])/2,(A[0][1]+A[1][1])/2)
    def keep(x,y,w,d,z,h,q,st=0):box('stone',(x,y,0),(w,d,z)) if not st else stump(x,y,w,d,z,4);st or gable(x,y,d if q else w,w if q else d,z,h,PI/2 if q else 0,.4)
    if n==4:
        blank(A,5.6,1.2,1.5,());[lathe('stone',*p,[(1.4,-.1),(1.1,2),(1.05,6.6),(1.25,7)],8) for p in A];blank(B,[4.6,3.0,1.8,2.4,4.2],1.2,1.5,());darkgate(-9.0,-9.0,1.7,4.0,3.6,6.6);keep(-9.0,1.4,5.0,8.0,9.0,5.0,1);window(-9.0,-2.6,4.6,1.2,4.0,-PI/2);[window(-6.5,1.4+k*2.2,4.0,.4,2.8,0) for k in(-1,0,1)];slim(-5.8,-1.6,1.2,13.6);slim(-12.0,5.0,1.3,8.0,3);keep(8.6,2.0,6.0,6.0,5.4,0,0,1);slim(5.2,-.8,1.25,9.4,4);slim(11.2,4.8,1.75,7.0,5)
        # the arch over the crack on its wooden centring
        for t in np.linspace(0,PI,17):
            c=(-.3+4.4*math.cos(t),-1.2+.35*math.cos(t),6.4+3.4*math.sin(t));box('beam',c,(.95,1.7,.4),0);t in np.linspace(0,PI,17)[[0,1,2,3,13,14,15,16]] and box('stone',(c[0],c[1],c[2]+.4),(1.0,2.0,.9))
        [box('beam',(u,-1.2+v,0),(.26,.26,8.6+(.9 if abs(u+.3)<2 else -1))) for u in(-3.6,-1.4,.8,3.0) for v in(-.6,.6)];[box('beam',(-.3,-1.2+v,z),(7.4,.2,.24)) for v in(-.7,.7) for z in(3.0,6.2)];crane(9.2,-4.4,0,10.0,6.0,PI*.75);shear(5.2,-.8,9.4,4.4);heap(8.4,-6.6,.8,6);return
    for Q in(A,B):blank(Q,6.6,1.2,1.5,());[lathe('stone',*p,[(1.4,-.1),(1.1,2),(1.05,7.8),(1.25,8.2)],8) for p in Q]
    darkgate(-9.0,-9.0,1.7,4.4,3.8,7.6);keep(-9.0,1.4,5.0,8.0,10.6,5.0,1);window(-9.0,-2.6,6.0,1.2,4.6,-PI/2);[window(-6.5,1.4+k*2.2,5.0,.4,3.0,0) for k in(-1,0,1)];keep(8.6,2.0,6.0,6.0,8.0,4.6,0);[window(8.6+k*1.6,-1.0,3.0,.5,3.4,-PI/2) for k in(-1,0,1)];slim(-5.8,-1.6,1.2,14.6);slim(-12.0,5.0,1.3,12.6);slim(5.2,-.8,1.25,13.4);slim(11.2,4.8,1.75,17.0);flag(11.2,4.8,17.2,2.8,2.4,1.2)
    [box('plank',(-4.8+k*.62,-1.5+.03*k,9.4),(.56,2.0,.2)) for k in range(16)];[box('beam',(-.2,-1.2+s*.9,z),(9.4,.16,.18),.05) for s in(-1,1) for z in(8.9,10.4)];[box('beam',(-4.4+k*2.1,-1.2+s*.9,9.4),(.18,.18,1.1)) for k in range(5) for s in(-1,1)]
    for s in(-1,1):[box('beam',(-.2+s*(4.4-3.4*t),-1.2+v,5.6+3.4*t),(.5,.26,.6)) for t in np.linspace(0,1,9) for v in(-.7,.7)]
# ---- House Shade ----
SHADE=((.88,.90,.60),(.70,.70,.44),(.82,.80,.56))
gate('vesperhold',(0,5.0),(0,7.2),(0,9.6))
def vesperhold(n):
    # a barn where the neighbours wrestle, bunkhouses and a drill yard, a walled sand pit, then the arena rises ring on ring
    style(*SHADE)
    if n==1:
        x,y=-1.6,2.2;box('timber',(x,y,-.1),(6.4,3.6,2.5));gable(x,y,6.4,3.6,2.4,2.8,0,.6);box('timber',(x,y-1.9,-.1),(2.8,1.4,2.9));gable(x,y-1.9,1.4,2.8,2.8,1.6,PI/2,.3,'roof','timber');box('black',(x,y-2.62,0),(2.0,.08,2.3));window(x+2.4,y-1.82,1.0,.5,.9,-PI/2);[hay(4.0+1.6*math.cos(a),-.6+1.5*math.sin(a),.5) for a in(-.6,.4,1.4,2.3)];fighters(3.6,-1.2,0);logs(-5.2,-2.2,.2);fence([(-6.4,-4.4),(6.6,-4.4),(6.6,4.4),(-6.4,4.4)],1.0,gap=(0,),gate=1.5);return
    if n==2:
        P=rect(9.0,6.4);H.palisade(P,0,2.4,gap=(0,),gate=1.7);frame(0,-6.4,0,3.4,3.4);[(hut(x,2.4,6.6,3.4,2.4,2.2,PI/2,'stone')) for x in(-6.0,)];hut(4.4,3.8,7.0,3.2,2.6,2.2,0,'stone');box('stone',(7.4,4.6,0),(.9,.9,5.6));yard(rect(3.6,2.6,.6,-1.4),.06,'sand');[dummy(-1.8+k*2.2,-.4) for k in range(3)];[ball('stone',4.0+k*1.1,-2.8,.42,.42) for k in range(3)];[box('beam',(u,-.6,0),(.24,.24,3.2)) for u in(5.6,8.0)];box('beam',(6.8,-.6,3.1),(2.9,.24,.24));box('log',(6.8,-.6,1.0),(.55,.55,1.6));rack(-3.0,-4.6,2.4,0,'iron');return
    def ring_(x,y,Z,flat=1):
        # the arena in slices, each as high as Z says; its rows of seats step down to the sand
        m=len(Z);yard(poly(36,3.75,3.75,x,y),.78,'sand')
        for k in range(m):
            t=2*PI*(k+.5)/m;z=Z[k]
            for r0,r1,zz in((6.0,6.9,z),(5.2,6.0,z*.72),(4.5,5.2,z*.48),(3.75,4.5,z*.26)):
                r=(r0+r1)/2;box('stone',(x+r*math.cos(t),y+r*math.sin(t),.1),(r1-r0,2*PI*r1/m*1.01,max(.4,zz)),t)
            if z>4 and math.sin(t)<.45:window(x+6.92*math.cos(t),y+6.92*math.sin(t),1.2,.75,2.4,t,'black' if n==4 else 'hearth')
    if n==3:
        a,b=9.6,7.0;yard(rect(a,b),.1);ring_wall(rect(a,b),0,2.8,1.1,gap=(0,),gate=2.0);arch(0,-b-.2,0,2.4,2.8,1.4,4.0,4.2,ring='bronze');sqtower(-a+.4,-b+.6,3.6,-.1,5.2,0,ban=1.8,band='bronze',win=False);stump(a-.4,-b+.6,3.6,3.6,3.0,4,wins=False);x,y=1.0,.4;lathe('timber',x,y,[(4.0,.0),(4.0,1.1),(3.7,1.1),(3.7,.2)],28,False);yard(poly(28,3.8,3.8,x,y),.16,'sand')
        for k in range(3):[box('timber',(x+(4.5+k*.8)*math.cos(t),y+(4.5+k*.8)*math.sin(t),.1),(.8,1.35+.2*k,.9+k*.7),t) for t in np.linspace(.35,PI-.35,8)]
        fighters(x,y,.2);hall(-6.6,2.4,5.6,3.2,0,3.8,2.4,rot=PI/2);logs(-3.4,-4.8,0);heap(6.6,-4.4,.7,3);return
    a,b=11.6,7.8;slab(rect(a+.6,b+.6),-.2,.5,out=1.02,top='floor');H.ring_wall(rect(a,b),.3,5.0,1.5,gap=(0,),gate=2.6);arch(0,-b-.3,.5,3.0,4.2,2.0,6.4,6.2,ring='bronze',glow=False);add('bronze',[(-1.5,-b+.4,.5),(1.5,-b+.4,.5),(1.5,-b+.4,4.7),(-1.5,-b+.4,4.7)],[(0,1,2,3)]);stairs([(0,-b-3.4,0),(0,-b-1.4,.5)],3.2)
    if n==4:
        [sqtower(i*a*.96,-b*.92,4.6,-.1,6.6,0,b=4.2,band='bronze',win=False) for i in(-1,1)];[stump(i*a*.96,b*.92,4.6,4.2,z,k+3,wins=False) for i,z,k in((-1,7.6,1),(1,3.4,2))];r=np.random.default_rng(5);ring_(0,.8,[float(np.clip(6.0*(.5+.5*math.sin(2*PI*k/24-.9))+r.uniform(-.4,.4)+.6,.8,6.4)) for k in range(24)])
        scafround(0,.8,7.7,.5,8.6,1.2,3.2);[box('beam',(5.6*math.cos(q),.8+5.6*math.sin(q),4.2),(.22,.22,4.6)) for q in(2.1,2.6,3.1)];crane(8.4,-1.4,.5,9.4,6.0,PI*.86);shear(-7.8,-2.6,.5,5.6);heap(4.8,-6.4,.7,6);heap(-8.6,3.0,.9,7);logs(8.2,4.4,.4);return
    [sqtower(i*a*.96,j*b*.92,5.0,-.1,7.4 if j<0 else 8.6,0,b=4.4,band='bronze',ban=2.4,win=False) for i in(-1,1) for j in(-1,1)];ring_(0,.8,[5.6]*24);[box('trim',(6.45*math.cos(2*PI*k/24),.8+6.45*math.sin(2*PI*k/24),5.6),(.9,.7,.7),2*PI*k/24) for k in range(24)];hall(-3.4,b-.2,9.0,4.0,.4,7.0,3.0);sqtower(5.4,b+.2,3.4,0,13.0,0,True,3.0,band='bronze')
gate('pinebarrow',(0,5.0),(0,7.2),(0,8.2))
def pinebarrow(n):
    # a log cabin in its clearing, a log fort, a walled drill ground, then the tower and the stair that winds up round it
    style(*SHADE)
    if n==1:
        x,y=-1.8,1.8;box('log',(x,y,-.1),(5.0,3.6,2.3));[box('log',(x+i*2.5,y+j*1.8,z),(.9,.36,.3) if (int(z*2)+j)%2 else (.36,.9,.3)) for i in(-1,1) for j in(-1,1) for z in np.arange(.1,2.0,.5)];gable(x,y,5.0,3.6,2.2,1.9,0,.8,'roof','log');window(x-.8,y-1.82,0,.9,1.6,-PI/2,'ember');window(x+1.2,y-1.82,.8,.5,.8,-PI/2);box('stone',(x+2.9,y+.4,0),(1.0,1.1,5.0));[lathe('log',u,v,[(.55,-.1),(.42,.5)],9) for u,v in((3.2,-1.0),(4.6,-2.4),(5.4,.2),(2.4,-2.8),(4.4,1.8),(-4.8,-2.0))];logs(3.4,3.4,0);logs(5.8,3.0,.1);dummy(-2.6,-2.4);fence([(-6.2,-4.4),(6.8,-4.4)],1.0,gap=(0,1),gate=1.5);return
    if n==2:
        P=rect(8.0,7.0);H.palisade(P,0,2.8,gap=(0,),gate=1.7);frame(0,-7.0,0,3.4,3.6)
        for x,y in((-7.6,-6.6),(7.6,6.4)):box('log',(x,y,-.1),(3.0,3.0,3.4));box('log',(x,y,3.3),(3.8,3.8,1.7));pyramid(x,y,4.2,4.2,5.0,2.2,.3,False);[window(x+k*.9,y-1.92,3.8,.35,.7,-PI/2,'black',False) for k in(-1,1)]
        box('log',(-2.4,3.6,-.1),(7.0,3.4,2.5));gable(-2.4,3.6,7.0,3.4,2.4,2.0,0,.7,'thatch','log');window(-2.4,1.88,0,1.0,1.8,-PI/2,'ember');[window(-2.4+k*2.2,1.88,.9,.5,.8,-PI/2) for k in(-1,1)];hut(4.6,1.6,3.0,3.2,2.0,1.6,PI/2,'log');yard(rect(3.0,2.0,1.4,-3.4),.05,'sand');[dummy(-.4+k*1.8,-2.8) for k in range(3)];logs(-5.4,-1.8,1.3);return
    def grounds(q=1):
        for i in(-1,1):
            for j in(-1,1):yard(rect(3.4*q,2.8*q,i*6.6*q,j*5.6*q+.2),.2,'sand');[dummy(i*6.6*q+(k-1)*2.0*q,j*5.6*q+1.0,.2) for k in range(3) if (i,j) in((-1,-1),(1,1))];[ball('stone',i*6.6*q+(k-1)*2.0*q,j*5.6*q+.6,.55,.5) for k in range(3) if (i,j)==(1,-1)]
    if n==3:
        a,b=9.6,7.0;yard(rect(a,b),.12);ring_wall(rect(a,b),0,2.2,1.0,gap=(0,),gate=2.0);arch(0,-b-.2,0,2.4,2.8,1.4,3.8,4.0,ring='bronze');grounds(.8);stump(0,.2,5.4,5.4,3.0,4,wins=False);window(0,-2.5,.1,1.0,2.0,-PI/2,'black');shear(.2,1.0,3.0,5.0);hall(5.2,4.9,6.6,3.0,0,3.6,2.2);heap(-3.6,2.0,.7,3);logs(3.8,-1.8,.1);return
    a,b=11.2,10.2;yard(rect(a,b),.12);wz=3.4 if n==4 else 4.2;H.ring_wall(rect(a,b),0,wz,1.3,gap=(0,),gate=2.2);grounds();arch(0,-b-.3,0,2.6,3.8,1.8,5.4,wz+1.4,ring='bronze',glow=False);add('bronze',[(-1.3,-b+.3,0),(1.3,-b+.3,0),(1.3,-b+.3,3.8),(-1.3,-b+.3,3.8)],[(0,1,2,3)])
    def climb(turns,T,mat='floor'):
        r=4.05;C=[(-r,-r),(r,-r),(r,r),(-r,r)];z=.2;st=T/turns
        for k in range(turns):
            p,q=C[k%4],C[(k+1)%4];ramp(mat,(*p,z),(*q,z+st),1.5,z-1.2)
            if mat=='floor':
                for t in np.linspace(.08,.92,6):c=(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);o=np.array((q[1]-p[1],-(q[0]-p[0])))/(2*r);box('stone',(c[0]+o[0]*.65,c[1]+o[1]*.65,z+st*t-.3),(.5,.5,1.2));box('stone',(c[0]+o[0]*.2,c[1]+o[1]*.2,z+st*t-1.9),(.45,.45,1.1))
            z+=st
    if n==4:
        stump(0,0,6.0,6.0,9.0,6,band='bronze');climb(2,4.6)
        # above the first turn the stair is only beams in the wall
        for k,(p,q) in enumerate((((3.9,3.4),(-3.4,3.9)),((-3.9,3.4),(-3.9,-3.4)),((-3.4,-3.9),(3.4,-3.9)),((3.9,-3.4),(3.9,3.4)))):
            for t in np.linspace(.05,.95,7):c=(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);box('beam',(c[0]*.95,c[1]*.95,4.6+(k+t)*1.05),(1.6,.26,.26) if k%2 else (.26,1.6,.26))
        crane(-.8,.6,9.0,6.0,6.8,.2);[sqtower(i*a,-b,3.2,-.1,4.8,0,win=False) for i in(-1,1)];[stump(i*a,b,3.2,3.2,z,k+4,wins=False) for i,z,k in((-1,3.0,1),(1,1.6,2))];heap(8.4,-1.0,.9,5);heap(-8.0,.2,.8,6);logs(3.0,-7.0,.1);return
    [sqtower(i*a,j*b,3.6,-.1,wz+2.4,0,band='bronze',ban=2.0 if j<0 else 0,win=False) for i in(-1,1) for j in(-1,1)];sqtower(0,0,6.0,0,16.2,0,True,3.8,band='bronze');climb(4,8.6);[box('beam',(u,-6.6,.2),(.3,.3,5.2)) for u in(4.4,8.8)];box('beam',(6.6,-6.6,5.2),(5,.3,.3))
gate('barleydale',(0,5.0),(0,7.0),(0,8.4))
def barleydale(n):
    # a farm in the barley, a windmill, a plain gate block, then its four round knuckles
    style(*SHADE)
    if n==1:
        hut(-3.4,2.2,4.4,3.2,2.2,2.2,0,'timber');box('stone',(-1.6,3.2,0),(.8,.8,5.0));box('earth',(3.2,.4,-.1),(6.4,7.0,.16))
        for i in range(8):
            for k in range(9):u,v=.5+k*.68,-2.6+i*.86;(i<5 or k<4) and lathe('thatch',u,v,[(.16,0),(.34,.7+.1*((i*k)%3)),(.10,1.0)],5,False)
        [lathe('thatch',4.2+k*1.0,3.0-.5*(k%2),[(.42,0),(.18,.6),(.46,1.2)],8) for k in range(3)];hay(-5.4,-1.2,.8);box('timber',(-2.4,-2.2,.6),(2.0,1.1,.5));[wheel(-2.4+s*.6,-2.8,.5,.5,'timber',0,6,.14) for s in(-1,1)];fence([(-6.6,-4.4),(6.8,-4.4)],1.0,gap=(0,1),gate=1.5);return
    if n==2:
        x,y=3.6,1.8;lathe('stone',x,y,[(2.5,-.1),(2.2,2.4),(1.8,6.0)],20);lathe('roof',x,y,[(2.3,5.8),(1.7,6.8),(.9,7.7),(.03,8.2)],20,False);window(x-.2,y-2.36,0,1.0,1.9,-PI/2,'ember');window(x,y-1.98,3.6,.5,1.0,-PI/2);h=(x,y-2.5,6.4);box('beam',(x,y-1.9,6.2),(.4,1.6,.4))
        for q in range(4):
            a=PI/4+q*PI/2+.25;c,s=math.cos(a),math.sin(a)
            for t in np.linspace(.2,4.4,15):box('beam',(h[0]+c*t,h[1],h[2]+s*t-.15),(.34,.2,.34))
            A=[(h[0]+c*t-s*u,h[1]-.05,h[2]+s*t+c*u) for t,u in((1.0,.1),(4.4,.1),(4.4,1.15),(1.0,1.15))];add('cloth',A,[(0,1,2,3)]);add('cloth',A,[(3,2,1,0)])
        P=[(-8.8,-6.2),(8.0,-6.2),(8.0,5.4),(-8.8,5.4)];ring_wall(P,0,1.6,.8,gap=(0,),gate=1.7);box('timber',(-4.4,2.8,-.1),(6.8,3.8,2.7));gable(-4.4,2.8,6.8,3.8,2.6,3.0,0,.5,'thatch','timber');box('black',(-4.8,.86,0),(2.2,.1,2.3));hut(-6.6,-2.4,2.6,2.8,1.9,1.6,PI/2,'timber');[lathe('bone',-1.0+k*.7,-2.8-.3*(k%2),[(.32,0),(.40,.4),(.2,.8)],8) for k in range(4)];logs(4.4,-4.2,.1);return
    if n==3:
        z=4.6;box('stone',(0,.4,-.1),(14.0,7.6,z+.1));yard(rect(6.8,3.6,0,.4),z+.03);[H.wall(p,q,z-.6,z+.3,.6,slits=False) for p,q in(((-7,-3.4),(7,-3.4)),((7,-3.4),(7,4.2)),((-7,4.2),(-7,-3.4)))];arch(0,-3.7,0,2.6,3.6,1.6,4.4,5.2,ring='bronze');[window(k*2.1,-3.42,1.6,.55,1.6,-PI/2) for k in(-2.2,2.2)];[window(7.0,k*2.0,1.6,.5,1.5,0) for k in(-1,0,1)];hall(-1.8,1.8,8.0,3.4,z,z+3.0,2.6,butt=False)
        [rstump(x,-6.2,2.3,h,k,wins=False) for k,(x,h) in enumerate(((-7.6,1.4),(-3.6,3.6),(3.6,2.2),(7.6,.8)))];crane(5.2,1.8,z,5.4,5.0,-.9);heap(8.6,.6,.8,3);logs(-9.2,-1.4,1.3);ladder(-3.6,-8.4,0,3.8,.8);return
    z=5.6 if n==4 else 7.4;slab([(-10.6,-5.6),(10.6,-5.6),(10.6,6.4),(-10.6,6.4)],-.2,z,out=1.04,top='floor');arch(0,-8.2,0,2.6,4.0,2.4,4.2,5.4,ring='bronze',glow=False);add('bronze',[(-1.3,-7.2,0),(1.3,-7.2,0),(1.3,-7.2,4),(-1.3,-7.2,4)],[(0,1,2,3)]);X=[(k-1.5)*5.2 for k in range(4)]
    if n==4:
        [rstump(x,-5.4,2.6,h,k+4,wins=False) for k,(x,h) in enumerate(zip(X,(7.0,5.8,4.2,2.0)))];[window(X[0]+k,-7.95,2.6,.5,1.4,-PI/2,'black') for k in(0,)];scaffold((X[2]-2.4,-8.8),(X[3]+2.4,-8.8),0,7.6);crane(1.6,-1.6,z,7.0,7.0,-.4);x=12.0;box('stone',(x,1.0,-.1),(3.4,6.4,2.6));ragged(x,1.0,3.4,6.4,2.6,0,5);hall(-3.4,3.2,10.4,3.4,z,z+3.2,2.6,ww=.42,wh=1.4,butt=False);stump(8.0,4.2,3.8,3.8,z+3.0,6,wins=False);heap(4.8,.8,.0+.7,3) if 0 else None;[box('stone',(4.0+k*1.3,.6,z),(1.0,.8,.7)) for k in range(3)];[box('stone',(-9.0+k*2.4,5.9,z-.1),(1.5,.6,.9)) for k in range(4)];logs(-9.4,-9.4,.1);return
    for k,x in enumerate(X):lathe('stone',x,-5.4,[(3.0,-.1),(2.7,1.6),(2.6,z-1),(2.8,z-.3),(2.8,z+.3)],28);crenels(x,-5.4,2.8,z+.3,12,.6,.3);k in(0,3) and banner(x,-8.1,z-.8,1.6,2.8,off=.15);window(x,-8.05,2.0,.5,1.4,-PI/2)
    x=12.0;box('stone',(x,-.6,0),(3.4,9.6,z*.6));[window(x+1.7,v,1.6,.45,1.3,0) for v in(-3.4,-.8,1.8)];[box('stone',(u+(w>1)*(k-(m-1)/2)*1.5,v+(d>1)*(k-(m-1)/2)*1.5,z-.1),(.9 if w>1 else .6,.9 if d>1 else .6,1.2)) for u,v,w,d in((0,6.2,21,.6),(-10.3,1.6,.6,9),(10.3,1.6,.6,9)) for m in(int(max(w,d)/1.5),) for k in range(m)]
    sqtower(-9.0,6.0,4.2,-.1,12.6,0,band='bronze',ban=3.0,fl=True);sqtower(9.4,6.4,3.8,-.1,10.8,0,band='bronze',ban=2.6);box('sand',(0,1.6,z),(7.6,6.4,.12))
# ---- House Vein ----
gate('coldwater',(0,4.8),(0,6.4),(0,7.8))
def shaft(X,Y,r=2.5):lathe('stone',X,Y,[(r,0),(r,.9),(r-.4,.9),(r-.5,.3)],20,False);yard(poly(20,r-.45,r-.45,X,Y),.34,'black')
def cart0(x,y,r=0):box('iron',(x,y,.3),(1.2,.9,.7),r);box('stone',(x,y,.95),(.8,.6,.4),r+.3)
def coldwater(n):
    # a slate cottage, two houses in a palisade, a plain keep beside the first shaft, then the great wheel comes in pieces (the bar Mark set: "SO COOL")
    style((.60,.78,1.08),(.52,.66,.90),(.62,.72,.88))
    if n==1:
        P=rect(5.4,4.4);fence(P,1.1,gap=(0,),gate=1.3);hut(-1.6,1.2,5.2,3.2,2.2,2.3,0,'stone');box('stone',(.3,2.2,0),(.9,.9,5.4))
        hut(3.4,1.8,2.4,2.2,1.4,1.2,PI/2,'timber','thatch',door=False);patch(2.6,-2.3,3.0,2.2);logs(-3.8,-2.2,.2);hay(4.0,-.6,.7);return
    if n==2:
        P=poly(9,7.4,6.0,0,0,-PI/2+PI/9);H.palisade(P,0,2.3,gap=(8,),gate=1.5);[box('beam',(s*1.5,-5.75,-.1),(.45,.5,3.6)) for s in(-1,1)];box('beam',(0,-5.75,3.4),(3.7,.5,.36))
        hut(-2.6,2.4,6.4,3.2,2.9,2.4,0,'stone');box('stone',(-4.6,3.2,0),(1,1,6.4));hut(3.9,.4,3.0,5.2,2.3,2.0,PI/2*0,'stone');hut(-4.2,-1.8,2.6,2.2,1.5,1.3,PI/2,'timber','thatch',door=False)
        heap(.4,-1.4,.7,3);logs(1.6,-3.4,0);flag(3.9,.4,4.9,1.9,1.6,.9);return
    if n==3:
        a,b=9.2,6.8;P=[(-a,-b),(a,-b),(a,b*.57),(a*.67,b),(-a,b)];yard(P,.12);ring_wall(P,0,3.3,.9,gap=(0,),gate=2.0);arch(0,-b-.2,0,2.0,2.9,1.2,3.0,4.2)
        sqtower(4.2,1.8,5.6,0,9.6,0,ban=2.6,b=5.0);flag(4.2,1.8,10.0,2.6,2,1.1)
        shaft(-4.4,.2,2.0);[box('beam',(-4.4+s*2.2,.2,0),(.4,.4,3.0)) for s in(-1,1)];box('log',(-4.4,.2,2.7),(5.0,.46,.46));box('iron',(-4.4,.2,.4),(.12,.12,2.4))
        heap(-7.2,3.6,1.2,5);hut(-3.2,4.6,4.0,2.2,1.9,1.5,0,'timber','thatch',door=False);cart0(-1.8,-2.6,.5);logs(-7.0,-4.0,0);return
    P=[(-12.6,-8.8),(12.6,-8.8),(12.6,5.0),(8.4,8.8),(-12.6,8.8)];yard(P,.12);H.ring_wall(P,0,5.4,1.1,gap=(0,),gate=2.4,ban=(1,));X,Y=-6.6,1.6;x,y=4.6,3.0
    gatehouse(0,-8.7,.1,.92);shaft(X,Y-1.8)
    def legs(top):
        for s in(-1,1):
            for q in(-1,1):
                a=np.array([X+s*2.5,Y-1.8+q*1.6,0]);b=np.array([X+s*.7,Y-1.8+q*.6,13.2])
                for t in np.linspace(0,1,24):
                    m=a+(b-a)*t
                    if m[2]<=top:box('beam',tuple(m),(.46,.46,.62))
        for z in(3.8,7.6,11.0):
            if z<top:w=2*(2.5-1.8*z/13.2);[box('beam',(X,Y-1.8+q*(1.6-z*.075),z),(w+.5,.32,.36)) for q in(-1,1)]
    if n==4:
        [drum(*p,1.75,-.1,h,rows=1,batter=.2) for p,h in((P[0],7.4),(P[1],7.4))];[drum(*p,1.75,-.1,3.4,rows=0,batter=.2) for p in(P[2],P[4])]
        box('stone',(x,y,0),(8.4,6.6,8.4));[window(x+k*1.8,y-3.3,z,.62,2.2,-PI/2) for k in(-1.5,-.5,.5,1.5) for z in(1.6,5.2)]
        for k in range(5):box('stone',(x-3.4+k*1.7,y-3.0,8.4),(.9,.7,.5+.9*(k%3)))
        box('stone',(x+3.6,y+.6,8.4),(1.0,4.6,2.6));scaffold((x-4.6,y-4.0),(x+4.6,y-4.0),0,10.4);crane(x-2.2,y+1.2,8.4,6.2,6.4,PI*.93)
        legs(8.4);wheel(-7.0,-10.4,2.95,2.75,'copper',.0);crane(X+3.4,Y+1.4,0,9.4,4.6,PI*.95)
        # the hoist house has walls and bare rafters
        box('stone',(X-.2,Y+4.6,0),(8.0,3.8,4.6))
        for k in range(8):
            u=X-3.9+k*1.06
            for s in(-1,1):
                for t in np.linspace(0,1,8):box('beam',(u,Y+4.6+s*2.1*(1-t),4.6+3.4*t),(.2,.42,.5))
        box('beam',(X-.2,Y+4.6,8.0),(8.2,.24,.26));heap(-10.6,-3.6,1.1,7);logs(8.6,-5.4,0);logs(5.6,-6.0,0);return
    for p in(P[0],P[1],P[2],P[4]):drum(*p,1.75,-.1,8.0,rows=1,batter=.2,ban=2.2 if p[1]<0 else 0)
    box('stone',(x,y,0),(8.4,6.6,10.2));box('copper',(x,y,4.6),(8.7,6.9,.4));sqtower(x,y,7.4,6,14.2,0,ban=0,b=6.0);[window(x+k*1.8,y-3.3,z,.62,2.2,-PI/2) for k in(-1.5,-.5,.5,1.5) for z in(1.8,6.0)]
    [box('copper',(x+s*3.72,y-3.02,6),(.4,.3,8.2)) for s in(-1,1)];flag(x,y,14.6,3.0,2.4,1.3)
    legs(14);wheel(X,Y-1.8,14.0,2.9,'timber',0);box('iron',(X,Y-1.8,.5),(.10,.10,13));hall(X-.2,Y+4.6,8.0,4.0,0,7.4,4.2);heap(-10.2,-4.2,.9,7)
    A_=np.array([X+2.2,Y-3.0]);B_=np.array([.2,-6.6]);r=math.atan2(*(B_-A_)[::-1]);[box('beam',(*(A_+(B_-A_)*(k+.5)/14),.12),(.2,1.3,.12),r) for k in range(14)];cart0(*(A_+(B_-A_)*.45),r)

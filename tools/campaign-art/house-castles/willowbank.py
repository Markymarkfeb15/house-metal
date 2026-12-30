"""Willowbank: Raven's inward-facing ring of dark gables around a rookery."""
from house_kit import *
import house_kit as H
NAME='Willowbank'
GATE=(0,8.6)
GATES=((0,4.2),(0,5.8),(0,7.1))
def pigment():H.STYLE.update(stone=(.34,.33,.42),trim=(.46,.42,.50),floor=(.42,.40,.46))
def twig(mat,a,b,r):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=np.linalg.norm(u)
    v=np.cross(u,(0,0,1));v=np.cross(u,(1,0,0)) if np.linalg.norm(v)<.01 else v
    v/=np.linalg.norm(v);w=np.cross(u,v);N=6
    V=[tuple(q+r*(v*math.cos(t)+w*math.sin(t))) for q in(a,b) for t in np.linspace(0,2*PI,N,endpoint=False)]
    add(mat,V,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)]+[tuple(range(N)),tuple(range(N,N*2))])
def nest(x,y,z,r,h,n):
    # The nest is a genuinely open ragged timber bowl. A warm light spills out between its interleaved beams.
    lathe('beam',x,y,[(r*.42,z),(r*.64,z+h*.36),(r*.89,z+h*.65),(r*.96,z+h*.82),(r*.83,z+h*.80),(r*.72,z+h*.54),(r*.50,z+h*.32),(r*.35,z+h*.18)],40,False)
    yard(poly(32,r*.48,r*.48,x,y),z+h*.24,'ember')
    C=22+3*n
    for k in range(4+n):
        t=k/(3+n);rr=r*(.47+.52*t)
        for j in range(C):
            a=2*PI*(j+.5*(k%2))/C;bb=a+2*PI*1.38/C
            z0=z+h*(.13+.76*t)+h*.065*math.sin(j*2.6+k)
            A=(x+rr*math.cos(a),y+rr*math.sin(a),z0)
            B=(x+(rr+.10*r)*math.cos(bb),y+(rr+.10*r)*math.sin(bb),z0+h*.20*math.sin(j*2.3+k))
            twig('timber' if (k+j)%3 else 'log',A,B,max(.09,r*.037))
    for j in range(C):
        a=2*PI*j/C;b=a+(.22 if j%2 else -.3)
        A=(x+r*.58*math.cos(a),y+r*.58*math.sin(a),z+h*.30)
        B=(x+r*math.cos(b),y+r*math.sin(b),z+h*(.85+.15*math.sin(j*3.3)))
        twig('beam' if j%4 else 'log',A,B,r*.038)
    lamp((x,y,z+h*.78),90*n,(1,.55,.16))
    for j in range(max(2,n)):
        a=2*PI*j/max(2,n)+.21;rook(x+r*.91*math.cos(a),y+r*.91*math.sin(a),z+h*(.94+.06*math.sin(j*2)),max(.32,r*.19),a+PI/2)
def rookery(x,y,z,w,rh,n=4,post=False,flared=False):
    if post:
        box('beam',(x,y,.08),(.37,.37,z));box('timber',(x,y,z-.3),(w*.55,w*.55,.28))
    else:
        box('stone',(x,y,0),(w*.67,w*.67,z))
        for a,b in((0,-1),(1,0),(-1,0)):window(x+a*w*.335,y+b*w*.335,max(.9,z-2.7),.45,1.6,math.atan2(b,a))
        box('trim',(x,y,z),(w*.78,w*.78,.36));banner(x,y-w*.35,max(.6,z-.9),w*.28,min(4,z*.3),off=.15)
    if flared:
        # Slots of lit masonry and four flared corbels that fan out to the
        # nest's underside. Short wooden balconies bring ravens down the tower.
        for k in(.27,.45,.63,.80):
            for a,b in((0,-1),(1,0),(-1,0)):
                window(x+a*w*.337,y+b*w*.337,z*k,.54,1.9,math.atan2(b,a))
        for i in(-1,1):
            for j in(-1,1):
                sections=[(.27,.26,.42),(.49,.29,.46),(.70,.34,.58),(.88,.40,.82),(.99,.45,1.05)]
                V=[(x+i*w*o+a*r,y+j*w*o+b*r,z*t) for t,o,r in sections for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
                add('stone',V,[(m*4+k,m*4+(k+1)%4,(m+1)*4+(k+1)%4,(m+1)*4+k) for m in range(len(sections)-1) for k in range(4)]+[(0,1,2,3),(16,17,18,19)])
                box('trim',(x+i*w*.42,y+j*w*.42,z*.92),(1.45,1.45,.28))
        for k,side in((.39,-1),(.62,1),(.82,-1)):
            xx=x+side*w*.372;yy=y-w*.18;zz=z*k
            box('beam',(xx,yy,zz-.23),(1.35,1.7,.23))
            twig('timber',(x+side*w*.33,yy,zz-1.1),(xx+side*.55,yy,zz-.12),.15)
            rook(xx+side*.44,yy,zz,.69,PI/2)
        box('beam',(x,y-w*.421,z*.54),(2.9,1.0,.26))
        for i in(-1,1):rook(x+i*.89,y-w*.47,z*.54+.26,.56,PI/2)
    nest(x,y,z+.2,w*.52,rh,n)
def raven_gate(y,s):
    gatehouse(0,y,0,s,depth=1.9);gable(0,y,3.3*s,1.7,7.6*s,2.7*s,0,.24,mat='roof',end='black')
def perch(x,y,n):
    box('beam',(x,y,.1),(.22,.22,2.0));box('timber',(x,y,1.8),(1.7,.22,.17));rook(x,y,2.0,.34+.05*n,PI/2)
def inward(x,y,w,d,z,rh):
    # Gable ridge points at the central rookery rather than parallel to the wall.
    a=math.atan2(-y,-x);hall(x,y,w,d,0,z,rh,rot=a,ww=.38,wh=1.4,butt=False)
    u=np.array([math.cos(a),math.sin(a)]);c=np.array([x,y])+u*w/2
    window(c[0],c[1],z+rh*.20,.55,rh*.48,a)
    # dark gable edge beneath the colored roof
    u=np.array([math.cos(a),math.sin(a)]);v=np.array([-u[1],u[0]])
    for ss in(-1,1):twig('black',(*tuple(c+v*ss*d/2),z),(*tuple(c),z+rh),.15+.03*rh)
def regular_cottage(x,y,w,d,h,rh,rot=0,rm='roof'):
    from house_small import hut
    hut(x,y,w,d,h,rh,rot,mat='stone',rm=rm,over=.3)
def raw_beam_rings(x,y,z,r,n=2):
    for k in range(n):
        rr=r*(.82+k*.10);zz=z+k*.32;C=22
        for j in range(C):
            a=2*PI*j/C;b=a+2*PI/C;twig('timber',(x+rr*math.cos(a),y+rr*math.sin(a),zz),(x+rr*math.cos(b),y+rr*math.sin(b),zz+.07),.19)
    for a in np.linspace(0,2*PI,12,endpoint=False):twig('beam',(x,y,z-.1),(x+r*.94*math.cos(a),y+r*.94*math.sin(a),z+.25),.16)
def raw_nest(x,y,z,r,h):
    lathe('beam',x,y,[(r*.40,z),(r*.58,z+h*.32),(r*.82,z+h*.63),(r*.93,z+h*.84),(r*.76,z+h*.86),(r*.67,z+h*.54),(r*.42,z+h*.18)],36,False)
    yard(poly(24,r*.45,r*.45,x,y),z+h*.16,'black')
    for k in range(4):
        rr=r*(.49+k*.13);zz=z+h*(.21+k*.18)
        for j in range(26):
            a=2*PI*(j+.5*(k%2))/26;b=a+.33;twig('log' if j%4==0 else 'timber',(x+rr*math.cos(a),y+rr*math.sin(a),zz),(x+(rr+.10*r)*math.cos(b),y+(rr+.10*r)*math.sin(b),zz+h*.14*math.sin(j*1.9+k)),.16)
    for j in range(23):
        a=2*PI*j/23;twig('beam',(x+r*.55*math.cos(a),y+r*.55*math.sin(a),z),(x+r*.94*math.cos(a+.18),y+r*.94*math.sin(a+.18),z+h*(.84+.15*math.cos(j*2.2))),.18)
def square_plain_tower(x,y,w,z,rh=0):
    box('stone',(x,y,.04),(w,w,z))
    for zz in np.arange(1.7,z-1.6,2.8):window(x,y-w/2-.023,zz,.43,1.55,-PI/2);window(x+w/2,y,zz,.37,1.35,0)
    box('trim',(x,y,z-.23),(w+.21,w+.21,.24))
    if rh:gable(x,y,w,w,z,rh,0,.28,mat='roof',end='black')
def branches(x,y,n=9):
    for i in range(n):
        a=(i*.7)%PI;u=(i%3-1)*.55;v=(i//3-1)*.50;twig('log',(x+u-1.15*math.cos(a),y+v-1.15*math.sin(a),.20+i*.07),(x+u+1.15*math.cos(a),y+v+1.15*math.sin(a),.22+i*.07),.12)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        a,b=5.6,4.1;P=rect(a,b);yard(P,.05,'grass');fence(P,.98,gap=(0,),gate=1.1);regular_cottage(-1.9,1.4,4.65,3.3,2.7,3.1);hut(3.4,1.75,2.55,2.3,1.4,1.15,rm='thatch')
        box('log',(2.4,-2.35,.1),(.18,.18,1.85));box('beam',(2.4,-2.35,1.45),(1.26,.16,.16));box('cloth',(2.4,-2.35,.8),(.52,.26,.68));ball('thatch',2.4,-2.35,1.9,.22,.22,.24,n=10);rook(2.99,-2.35,1.63,.36,PI/2);branches(-3.2,-2.2,4);return
    if n==2:
        a,b=7.45,5.6;P=rect(a,b);yard(P,.05,'grass');palisade(P,0,1.8,gap=(0,),gate=1.45)
        regular_cottage(-4.05,.85,6.15,3.9,3.15,4.15,PI/2);regular_cottage(3.85,1.7,5.5,3.1,2.5,3.25,PI/2);branches(-2.6,-3.7,4);hay(4.9,-3.5,.62);return
    a,b=9.5,6.9;P=poly(14,a,b);yard(P,.05,'grass');ring_wall(P,0,2.9,.72,gap=(0,),gate=1.7);square_plain_tower(0,2.4,4.75,10.1,4.2)
    for x in(-1.75,1.55):rook(x,2.4,14.45,.45,PI/2)
    for side in(-1,1):regular_cottage(side*5.8,1.65,4.5,2.9,3.0,3.15,PI/2)
    branches(4.4,-3.1,8);arch(0,-6.7,0,1.95,2.85,1.0,3.3,4.2,glow=False)
def construction(n):
    pigment();P=poly(14,12.9,8.5,0,.15);yard(P,.06,'grass');ring_wall(P,0,3.7 if n==4 else 5.0,.9,gap=(0,),gate=2);raven_gate(-7.6,.64 if n==4 else .72)
    if n==4:
        z=15.2;w=5.7;square_plain_tower(0,.65,w,z);raw_beam_rings(0,.65,z+.12,3.38,2)
        box('log',(-2.,.65,z),(.34,.34,4.));twig('beam',(-2.,.65,z+3.8),(-5.75,.65,z+3.8),.18);twig('beam',(-2.,.65,z+1.25),(-5.75,.65,z+3.8),.14);twig('black',(-5.75,.65,z+3.8),(-5.75,.65,z-.8),.055)
        for x,y in[(-8.4,1.9),(8.4,2.1),(-4.3,5.3),(4.5,5.3)]:inward(x,y,4.6,2.8,4.4,3.8)
        branches(4.2,-3.3,10);tent(-7.1,-4.4,.77,2.6)
    else:
        z=18.9;w=6.3;square_plain_tower(0,.65,w,z);raw_nest(0,.65,z+.20,4.7,2.9)
        for i,a in enumerate([.14,1.04,2.02,3.06,3.76,5.70]):inward(8.85*math.cos(a),6.*math.sin(a),5.0,3.1,6.2+(i%3)*.3,4.8+(i%2)*.3)
        branches(4.25,-3.65,5)
        for x in(-5,5):perch(x,-4.3,2)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1]
    P=poly(14,12.9,8.5,0,.15);yard(P,.1);ring_wall(P,0,lv(3.7,5.0,6.2),.9,gap=(0,),gate=2.0,ban=(0,7,12))
    raven_gate(-7.6,lv(.64,.72,.80));perch(-5.0,-4.2,3);perch(5.0,-4.2,3)
    # A dark ring rather than a line of towers. Its roofs all converge on the court.
    # Leave the southern wedge open at every level for the main street.
    angles=np.linspace(.1,2*PI-.1,10,endpoint=False);angles=[a for a in angles if not 4.24<a<5.17]
    if s==1:angles=angles[::2]+[2.55,5.85]
    for k,a in enumerate(angles):
        x=9.0*math.cos(a);y=6.1*math.sin(a)
        # stagger the height very slightly so the wing roofs are legible.
        inward(x,y,lv(4.4,5.0,5.4),lv(2.8,3.1,3.3),lv(5.2,7.4,9.8)+(k%3)*.45,lv(4.3,5.3,6.2)+(k%2)*.45)
    z=lv(10.8,16.0,24.0);rookery(0,.65,z,lv(7.4,9.2,11.4),lv(3.7,4.6,5.8),lv(5,7,9),flared=s==3)
    if s>1:
        # High covered walks lead inward to the tower without hiding the ring.
        for side in(-1,1):
            A=(side*7.5,1.0);B=(side*2.0,1.0);zz=lv(0,8.6,12.8)
            bridge(A,B,zz,n=1,t=1.2,thick=.6,foot=lambda x,y,z=zz:z-.5,rise=1.9)
    if s==3:
        for a in(.64,2.48,3.45,5.8):
            x=11.4*math.cos(a);y=7.5*math.sin(a);sqtower(x,y,1.8,0,10.5,5.4,head=False,win=False,flare=.27)
        for i in(-1,1):
            rook(i*4.0,-3.9,29.6,.8,i);perch(i*6.1,-3.45,4);brazier(i*4.2,-4.9,.1,.65)

"""Briar Glen: a hollow cut-timber log keep with a rising spiral of galleries."""
from house_kit import *
import house_kit as H
NAME='Briar Glen'
GATE=(0,8.9)
GATES=((0,4.3),(0,5.8),(0,7.2))
def pigment():H.STYLE.update(stone=(.98,.94,.78),trim=(.80,.74,.56),floor=(.80,.74,.56))
def beam_between(mat,a,b,r):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=np.linalg.norm(u);v=np.cross(u,(0,0,1))
    if np.linalg.norm(v)<.01:v=np.cross(u,(1,0,0))
    v/=np.linalg.norm(v);w=np.cross(u,v);N=6
    V=[tuple(q+r*(v*math.cos(t)+w*math.sin(t))) for q in(a,b) for t in np.linspace(0,2*PI,N,endpoint=False)]
    add(mat,V,[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]+[tuple(range(N)),tuple(range(N,2*N))])
def hollow_log(x,y,r,z,turns,walk,stage):
    # A hewn, saw-cut hollow log. Its irregular exposed end-grain is retained;
    # no regular metal hoops or barrel shape.
    lathe('log',x,y,[(r*1.03,.1),(r,.4),(r,z-.27),(r,z),(r*.76,z),(r*.74,z-.28),(r*.74,z*.26)],40,False)
    # Uneven cut timber edge with a pale cross-grain top and staggered seams.
    N=44;angles=np.linspace(0,2*PI,N,endpoint=False)
    rmod=lambda a:r*(1+.027*math.sin(a*7)+.013*math.cos(a*13))
    zm=lambda a:z+.10+.17*math.sin(a*5)+.10*math.cos(a*11)
    V=[(x+rr*rmod(a)*math.cos(a),y+rr*rmod(a)*math.sin(a),zm(a)+dz) for rr,dz in ((1.0,0),(.76,0),(1.0,-.32),(.76,-.25)) for a in angles]
    add('bone',V,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)])
    add('log',V,[(k,(k+1)%N,(k+1)%N+2*N,k+2*N) for k in range(N)]+[(k+N,(k+1)%N+N,(k+1)%N+3*N,k+3*N) for k in range(N)])
    for q in(.80,.855,.91,.95):
        V=[(x+(q+off)*rmod(a)*math.cos(a),y+(q+off)*rmod(a)*math.sin(a),zm(a)+.035) for off in(-.008,.008) for a in angles]
        add('timber',V,[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)])
    for k,a in enumerate(angles[::5]):
        rr=rmod(a);beam_between('beam',(x+.78*rr*math.cos(a),y+.78*rr*math.sin(a),zm(a)+.043),(x+.98*rr*math.cos(a+.021),y+.98*rr*math.sin(a+.021),zm(a)+.043),.025+.004*stage)
    yard(poly(40,r*.74,r*.74,x,y),z-r*.95,'black')
    brazier(x,y,z-r*.92,max(.36,r*.16));lamp((x,y,z-.15),60*stage,(1,.56,.20))
    # Individually hewn vertical grain ridges, uneven ends and timber
    # joinery. The spiral's locational supports serve as the structural ties.
    for k,a in enumerate(np.linspace(0,2*PI,22+stage*2,endpoint=False)):
        rr=r*(.987+.018*math.sin(k*4.1));xx=x+rr*math.cos(a);yy=y+rr*math.sin(a)
        h=z*(.88+.09*math.sin(k*3.3));off=.12+.12*math.sin(k*1.7)
        box('timber' if k%3 else 'beam',(xx,yy,.15+off),(.12+.025*stage,r*.11,h),a+PI/2)
        for zz in(z*.24,z*.62):
            if (k+int(zz))%4==0:box('iron',(xx+.06*math.cos(a),yy+.06*math.sin(a),zz),(.16,.16,.16),a)
    # Large glowing round knot holes in bands; irregularly staggered hem.
    for k in range(max(3,stage+1)):
        zz=z*(.16+.68*k/max(1,stage))
        if zz>z-.9:continue
        for a in(-2.45,-1.35,-.25):
            a+=.13*math.sin(k*2.4);xx=x+r*math.cos(a);yy=y+r*math.sin(a)
            # Recessed oval knot lights. Their ring lies directly on the
            # timber face; the glowing lens is smaller and inset in the dark well.
            R=.30+.045*stage;T=.46+.045*stage;N0=20
            def rim(scale,off):
                return [(xx+off*math.cos(a)-math.sin(a)*R*scale*math.cos(t),
                         yy+off*math.sin(a)+math.cos(a)*R*scale*math.cos(t),
                         zz+T*scale*math.sin(t)) for t in np.linspace(0,2*PI,N0,endpoint=False)]
            add('beam',rim(1.18,.074),[tuple(range(N0))])
            V=rim(1.12,.086)+rim(.91,.105)
            add('timber',V,[(m,(m+1)%N0,(m+1)%N0+N0,m+N0) for m in range(N0)])
            add('black',rim(.94,.111),[tuple(range(N0))])
            add('ember',rim(.59,.115),[tuple(range(N0))])
    # A continuous angled gallery, planked with an outside rail and regularly
    # spaced supports. It begins at the ground gate and spirals to the open log top.
    N=max(22,int(turns*38));theta0=-PI*.50;inner=r*.99;outer=r+walk
    end=z-.32;start=.24
    def at(t,rr,h=0):
        a=theta0+turns*2*PI*t;return (x+rr*math.cos(a),y+rr*math.sin(a),start+(end-start)*t+h)
    for k in range(N):
        t=k/N;v=(k+1)/N
        V=[at(t,inner),at(t,outer),at(v,outer),at(v,inner)]
        V+= [(u,w,h-.16-.024*stage) for u,w,h in V]
        add('plank',V,[(0,1,2,3),(1,5,6,2),(0,4,7,3),(4,5,6,7)])
        beam_between('beam',at(t,outer,1.02),at(v,outer,1.02),.12+.01*stage)
        beam_between('timber',at(t,outer,-.06),at(v,outer,-.06),.12+.01*stage)
        if k%3==0:
            beam_between('beam',at(t,outer,.08),at(t,outer,1.12),.13+.01*stage)
            beam_between('beam',at(t,inner,-.8),at(t,outer,-.1),.14+.02*stage)
        if k%9==0 and stage>1:
            xx,yy,zz=at(t,outer-.19,.2);brazier(xx,yy,zz,.24+.035*stage)
        # Open timber awnings on sections of the spiral with clear rails visible.
        if stage>=2 and k%16 in (4,5,6,7):
            u=at(t,inner,1.54);v0=at(v,inner,1.54);w=at(v,outer,1.2);q=at(t,outer,1.2)
            add('roof',[u,v0,w,q],[(0,1,2,3)])
            if k%16 in(4,7):
                beam_between('beam',at(t,outer,.1),q,.11+.011*stage)
    # Colored roof on a small top guard shelter; hollow remains visibly open.
    xx=x+r*.74;yy=y+.38*r;box('timber',(xx,yy,z),(r*.65,r*.58,.9+.11*stage));gable(xx,yy,r*.70,r*.66,z+.9+.11*stage,1.0+.15*stage,0,.12)
    flag(xx,yy,z+2.1+.26*stage,1.3+.09*stage,1.25,.55)
def cutlogs(x,y,z=.12,n=3):
    for k in range(n):
        xx=x+(k-(n-1)*.5)*.55
        beam_between('log',(xx,y-.55,z+.35),(xx,y+.50,z+.35),.30)
        ball('bone',xx,y-.57,z+.35,.26,.08,.26,n=12)
def round_cottage(x,y,r,z,h,rh):
    lathe('log',x,y,[(r,z),(r,z+h)],26);cone(x,y,r*1.21,z+h,rh,20,mat='roof',finial=False)
    window(x,y-r-.06,z,.75,h*.74,-PI/2,'ember')
    for a in(-.35,2.3):window(x+r*math.cos(a),y+r*math.sin(a),z+.57,.40,.95,a)
def raw_staves(x,y,r,z,stage):
    N=36;angles=np.linspace(0,2*PI,N,endpoint=False);floor=0
    # Individual uneven standing stave edges, pale cut end grain, open top.
    for i,a in enumerate(angles):
        aa=a-PI/N;bb=a+PI/N;h=z*(.945+.045*math.sin(i*2.7))+.12*math.cos(i*5.3)
        V=[(x+rr*math.cos(t),y+rr*math.sin(t),zz) for zz in(floor,h) for rr,t in((r,aa),(r,bb),(r*.77,bb),(r*.77,aa))]
        add('log',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
        add('bone',V[4:],[(0,1,2,3)])
        if i%3==0:
            xx=x+r*math.cos(a);yy=y+r*math.sin(a)
            box('beam',(xx,yy,.15),(.15,.21,h*.93),a)
    yard(poly(32,r*.77,r*.77,x,y),.09,'earth')
def one_ramp(x,y,r,z):
    N=36;outer=r+1.6;phase=-PI*.5
    def at(t,rr,h=0):
        a=phase+2*PI*t;return (x+rr*math.cos(a),y+rr*math.sin(a),.35+(z-.9)*t+h)
    for k in range(N):
        a=k/N;b=(k+1)/N;V=[at(a,r*.99),at(a,outer),at(b,outer),at(b,r*.99)];V += [(u,v,w-.21) for u,v,w in V]
        add('plank',V,[(0,1,2,3),(1,5,6,2),(0,4,7,3),(4,5,6,7)])
        beam_between('beam',at(a,outer,.92),at(b,outer,.92),.15)
        if k%3==0:
            beam_between('beam',at(a,outer,.0),at(a,outer,.95),.13)
            beam_between('timber',at(a,r,-1.0),at(a,outer,-.12),.18)
        if k in(1,5,9):xx,yy,zz=at(a,outer-.21,.20);brazier(xx,yy,zz,.28)
def small(level):
    from house_small import fence,hut,hay,logs
    pigment();n=level
    if n==1:
        a,b=5.4,4.15;P=poly(14,a,b);yard(P,.05,'grass');fence(P,1.0,gap=(0,),gate=1.15)
        round_cottage(-1.8,1.1,2.35,.05,1.85,2.8)
        hut(3.45,1.4,2.5,2.0,1.35,1.05,rm='thatch')
        cutlogs(2.5,-2.2,n=3)
        box('timber',(-2.6,-2.8,.3),(2.1,.48,.42));box('iron',(-2.6,-2.8,.78),(1.6,.08,.18));hay(-4.0,-.76,.4)
        return
    if n==2:
        a,b=7.6,5.6;P=rect(a,b);yard(P,.05,'grass');palisade(P,0,1.9,gap=(0,),gate=1.5)
        round_cottage(-4.0,.9,2.4,.05,2.2,2.4)
        longhouse(2.4,2.5,7.4,3.6,.15,3.2,3.5,PI/2,mat='timber',horns=False,wins=4)
        # A felled log lies in a sled, not upright in the yard.
        for y in(-3.2,-2.1):box('beam',(1.5,y,.08),(5.2,.25,.3))
        beam_between('log',(-.6,-2.64,.77),(3.7,-2.64,.77),.65)
        ball('bone',3.72,-2.64,.77,.10,.53,.53,n=12)
        cutlogs(-4.3,-3.2,n=4)
        return
    a,b=9.6,7.0;P=poly(14,a,b);yard(P,.05,'grass');ring_wall(P,0,2.9,.75,gap=(0,),gate=1.85)
    # High, unmistakably square blockhouse; the future trunk is only a low ring.
    box('stone',(-3.65,1.15,.06),(6.6,6.25,1.45));sqtower(-3.65,1.15,5.8,1.5,9.75,3.55,False,1.4,mat='timber',band='beam',win=True,head=False)
    raw_staves(5.1,1.0,2.4,1.6,3);cutlogs(5.1,-3.25,n=4)
    arch(0,-6.7,0,1.9,2.9,1.05,3.1,4.2,glow=False);hut(-6.2,4.55,3.2,2.0,1.6,1.45,rm='thatch')
def construction(n):
    from house_small import hut
    pigment();P=poly(14,13.3,8.6);yard(P,.06,'grass');ring_wall(P,0,3.3 if n==4 else 3.8,.9,gap=(0,),gate=2.1)
    if n==4:
        x,y,r,z=(-2.25,.75,4.0,15.5);raw_staves(x,y,r,z,4)
        # Props and rope bracing hold the truncated structure during construction.
        for a in(-2.7,-1.8,-.85,.15,1.8):
            p=(x+(r+2.1)*math.cos(a),y+(r+2.1)*math.sin(a),.2);q=(x+r*math.cos(a),y+r*math.sin(a),z*.77)
            beam_between('beam',p,q,.26)
            beam_between('timber',(p[0],p[1],2.4),(q[0],q[1],z*.47),.16)
        for a in(-2.45,-1.55):
            xx=x+(r+.3)*math.cos(a);yy=y+(r+.3)*math.sin(a)
            for k in range(8):box('beam',(xx,yy,k*1.4+.5),(.75,.24,.16),a+PI/2)
        box('log',(7.3,3.4,0),(.50,.5,17));beam_between('beam',(7.3,3.4,16.8),(2.15,3.4,16.8),.27)
        beam_between('beam',(7.3,3.4,11.5),(2.15,3.4,16.8),.19);beam_between('black',(2.15,3.4,16.8),(2.15,3.4,12.8),.05)
        box('stone',(8.35,1.05,.05),(4.8,5.2,1.45));sqtower(8.35,1.05,4.35,1.5,8.7,3.3,mat='timber',band='beam',win=True,head=False)
        cutlogs(7.35,-3.3,n=7)
    else:
        x,y,r,z=(-1.35,.75,4.65,24.0);raw_staves(x,y,r,z,5);one_ramp(x,y,r,z)
        # Only one completed side lodging, without the upper side tower or crown.
        longhouse(9.2,2.7,4.5,5.3,.17,4.1,4.8,rot=PI/2,mat='timber',horns=False,wins=3)
        hut(-9.1,3.65,3.5,2.15,2.2,1.6,rm='thatch')
        cutlogs(-7.35,-3.8,n=5)
    gatehouse(0,-7.85,0,.64 if n==4 else .73,depth=1.8)
    tent(9.15,-3.4,.85,2.5)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];P=poly(14,13.3,8.6);yard(P,.06,'grass');ring_wall(P,0,lv(3.1,3.7,4.5),.92,gap=(0,),gate=2.15)
    # The spiral rises well clear of the wall and the surrounding timber buildings.
    hollow_log(-1.35,.75,lv(3.85,4.55,5.05),lv(17.2,24.0,32.0),lv(1.55,1.9,2.22),lv(1.42,1.7,1.92),s+3)
    for side in(-1,1):
        # timber base, broad roof, and yard with woodworking supplies
        longhouse(side*9.25,2.5,lv(4.4,5.1,5.6),3.3,.17,lv(2.9,4.0,5.2),lv(3.3,4.0,4.5),rot=PI/2,mat='timber',horns=False,wins=3)
        cutlogs(side*7.3,-4.0,n=4+s);tent(side*9.3,-3.3,.85,2.6)
        brazier(side*5.1,-5.6,.12,.6+.06*s)
    gatehouse(0,-7.85,0,lv(.63,.74,.81),depth=1.8)
    # House Thorn antler gate echoes the timber carving (no living modelled tree).
    for side in(-1,1):horn('bone',side*2.15,-7.8,6.1+1.2*s,side*.9,0,1.8,.24,.7)
    if s>1:
        for side in(-1,1):
            box('log',(side*10.6,5.2,.1),(2.45,2.45,lv(0,4.7,6.6)))
            gable(side*10.6,5.2,2.7,2.7,lv(0,4.8,6.7),lv(0,3.4,4.3),PI/2,.35)
    if s==3:
        # A second upper covered landing bridges to the right-hand timber loft.
        zz=12.2;box('log',(9.2,4.6,.1),(3.4,3.6,zz));pyramid(9.2,4.6,3.6,3.8,zz,4.1,.55)
        bridge((4.8,3.6),(8.0,4.5),zz-1.4,n=1,t=1.5,thick=.55,foot=lambda x,y:zz-2.1,rise=1.6)
        flag(9.2,4.6,zz+4.4)

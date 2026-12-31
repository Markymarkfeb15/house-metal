"""Northpass: the Wolf shield-hall, a broad timber roundhouse over its mound."""
from house_kit import *
import house_kit as H
NAME='Northpass'
GATE=(0,9.15)
GATES=((0,3.8),(0,5.3),(0,5.0))
def style_():H.STYLE.update(stone=(.88,.82,.72),trim=(.70,.66,.57),floor=(.85,.78,.65))
def ellipse(x,y,rx,ry,z,n=56):
    return [(x+rx*math.cos(2*PI*k/n),y+ry*math.sin(2*PI*k/n),z) for k in range(n)]
def course(mat,x,y,sections,n=56,close=False):
    V=[v for rx,ry,z in sections for v in ellipse(x,y,rx,ry,z,n)]
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(sections)-1) for i in range(n)]
    if close:f.append(tuple(range((len(sections)-1)*n,len(sections)*n)))
    add(mat,V,f)
def shield(x,y,rx,ry,z,rise,hole):
    # Offset plank courses rising to the shield's open boss: real continuous roof skin and iron rim.
    pts=[(1,0),(.82,.35),(.58,.72),(.32,.96),(hole,1)]
    for k in range(28):
        angles=(2*PI*k/28,2*PI*(k+1)/28)
        V=[(x+rx*f*math.cos(a),y+ry*f*math.sin(a),z+rise*t) for f,t in pts for a in angles]
        add('roof',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(len(pts)-1)])
        # Radial board seams follow the dome, contrasting broad solid timber sections.
        a=angles[0]
        for (f,t),(g,u) in zip(pts,pts[1:]):
            p=(x+rx*f*math.cos(a),y+ry*f*math.sin(a),z+rise*t+.08)
            q=(x+rx*g*math.cos(a),y+ry*g*math.sin(a),z+rise*u+.08)
            d=np.array(q)-p;w=.035*rx
            vv=np.array([-d[1],d[0],0.]);vv*=w/(np.linalg.norm(vv)+1e-8)
            add('beam',[tuple(np.array(p)-vv),tuple(np.array(p)+vv),tuple(np.array(q)+vv),tuple(np.array(q)-vv)],[(0,1,2,3)])
    course('iron',x,y,[(rx*1.025,ry*1.025,z-.36),(rx*1.03,ry*1.03,z+.02),(rx*.985,ry*.985,z+.23),(rx*.965,ry*.965,z+.09)],64)
    for a in np.linspace(0,2*PI,32,endpoint=False):
        ball('iron',x+rx*1.03*math.cos(a),y+ry*1.03*math.sin(a),z+.11,.15 if rx>6 else .09)
    # Iron boss collar, flared solid band with open central smoke hole (not a tower).
    rr=rx*hole;ss=ry*hole;zz=z+rise
    course('iron',x,y,[(rr*1.5,ss*1.5,zz-.34),(rr*1.38,ss*1.38,zz+.18),(rr*1.10,ss*1.10,zz+rise*.33),(rr*.95,ss*.95,zz+rise*.37),(rr*.80,ss*.80,zz+rise*.27)],40)
    course('black',x,y,[(rr*.81,ss*.81,zz+rise*.28),(rr*.70,ss*.70,zz-.8)],40,True)
    flames(x,y,zz-.4,max(.42,rr*.44))
    for a in np.linspace(0,2*PI,8,endpoint=False):
        ball('gold',x+rr*1.4*math.cos(a),y+ss*1.4*math.sin(a),zz+.1,max(.07,rr*.08))
def hall_disk(rx,ry,y,z,h,rise):
    course('stone',0,y,[(rx*.92,ry*.92,z),(rx*.87,ry*.87,z+.55)],48)
    course('timber',0,y,[(rx*.84,ry*.84,z+.5),(rx*.84,ry*.84,z+h)],56)
    for k,a in enumerate(np.linspace(0,2*PI,24,endpoint=False)):
        x=rx*.84*math.cos(a);dy=ry*.84*math.sin(a)
        box('beam',(x,y+dy,z+.35),(.35,.35,h-.2),a)
        if k%2==0:window(rx*.85*math.cos(a+.105),y+ry*.85*math.sin(a+.105),z+h*.34,max(.32,rx*.11),h*.32,a+.105)
    shield(0,y,rx,ry,z+h,rise,.23)
def small_original(level):
    from house_small import hut,fence,logs,hay
    style_();n=level;a,b=((5.2,3.7),(7.5,5.2),(9.8,6.6))[n-1];P=rect(a,b)
    yard(P,.04,'grass')
    if n==1:fence(P,1,gap=(0,),gate=1.25)
    else:palisade(P,0,1.65 if n==2 else 2.6,gap=(0,),gate=1.4 if n==2 else 1.8)
    rx,ry,z,h,rise=((3.3,2.35,.55,2.85,1.65),(5.2,3.1,1,2.9,1.8),(6.65,3.8,1.6,4.3,2.5))[n-1];y=.9
    course('earth',0,y,[(rx*1.17,ry*1.16,0),(rx*.91,ry*.91,z)],48,True)
    hall_disk(rx,ry,y,z,h,rise)
    ramp('plank',(0,-b,.08),(0,y-ry*.84,z+.4),1.25+n*.3,0)
    hut(a-1.4,-b+1.1,2.6,1.7,1.35,1.,rm='thatch')
    logs(-a+.8,-b+1.6,PI/2)
    if n==3:arch(0,-b,0,2.25,2.9,.7,3.4,3.6,mat='timber',ring='iron',glow=False)
def castle_original(size):
    style_();s=size;v=lambda *a:a[s-1];a,b=14.,8.85;P=rect(a,b);yard(P,.04,'grass')
    palisade(P,0,v(2.8,3.6,4.2),gap=(0,),gate=2.2)
    rx,ry=v(9.7,11.2,12.4),v(5.7,6.5,7.1);z=v(2.1,4.3,5.5);yy=1.0
    course('earth',0,yy,[(rx*1.12,ry*1.09,0),(rx*.99,ry*.99,z*.65),(rx*.93,ry*.93,z)],64,True)
    course('stone',0,yy,[(rx*1.04,ry*1.04,z*.3),(rx*1.01,ry*1.01,z*.42)],56)
    hall_disk(rx,ry,yy,z,v(6.0,7.5,8.9),v(3.1,4.3,5.6))
    # Gatehouse is timber beneath the great shield, not a competing tower.
    arch(0,-b,0,3,3.7,1.1,5.2,v(4.4,5.0,5.5),mat='timber',ring='iron',glow=False)
    gable(0,-b,5.3,2.0,v(4.4,5.0,5.5),2.5,0,.36)
    ramp('plank',(0,-b+.5,.05),(0,yy-ry*.82,z+.4),2.6,0)
    for side in(-1,1):
        for k in range(3+s):
            # Iron-studded shields on the approach, smoke and logs in the court.
            x=side*(3.8+k*1.5);y=-6.2;box('beam',(x,y,0),(.16,.2,2.6))
            disc('iron',x,y-.2,1.5,.82);disc('cloth',x,y-.24,1.5,.68);disc('gold',x,y-.30,1.5,.19)
        brazier(side*3.5,-7.05,.15,.8)
    if s>1:
        for side in(-1,1):longhouse(side*10.7,-5.2,4.1,2.8,.15,v(0,3.0,4.0),v(0,2.6,3.5),rot=PI/2,horns=False,rm='thatch')
    if s==3:
        for side in(-1,1):flag(side*8.4,-4.8,z+5.8,2.6,1.8,.95)

# Earlier construction: a shield-covered hearth is initially a free-standing small
# timber shelter. Only the later rounds grow into the recognizable shield hall.
def hearth_shelter(x,y,r,z,h):
    for k in range(8):
        a=2*PI*k/8
        box('log',(x+r*.77*math.cos(a),y+r*.55*math.sin(a),z),(.20,.20,h))
    shield(x,y,r,r*.70,z+h,r*.33,.23)
    flames(x,y,z+.08,max(.22,r*.23))
def phase_disk(rx,ry,y,z,h,rise,completed):
    # Distinct construction phases: big ring hall deliberately retains a timber
    # scaffold and an unfinished portion of its shield roof; final L6 is unchanged.
    course('stone',0,y,[(rx*.92,ry*.92,z),(rx*.87,ry*.87,z+.55)],48)
    course('timber',0,y,[(rx*.84,ry*.84,z+.50),(rx*.84,ry*.84,z+h)],56)
    for k,a in enumerate(np.linspace(0,2*PI,24,endpoint=False)):
        x=rx*.84*math.cos(a);dy=ry*.84*math.sin(a)
        box('beam',(x,y+dy,z+.35),(.35,.35,h-.2),a)
        if k%2==0:window(rx*.85*math.cos(a+.105),y+ry*.85*math.sin(a+.105),z+h*.34,max(.32,rx*.10),h*.32,a+.105)
    Z=z+h;pts=[(1,0),(.82,.35),(.58,.72),(.32,.96),(.23,1)]
    for k in range(28):
        # Open scaffold quadrants face the camera, exposing broad real rafters.
        a,b=2*PI*k/28,2*PI*(k+1)/28
        V=[(rx*f*math.cos(t),y+ry*f*math.sin(t),Z+rise*u) for f,u in pts for t in (a,b)]
        start=18 if completed<22 else 21
        if completed and not (start<=k<start+(28-completed)):
            add('roof',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(len(pts)-1)])
        for (f,t),(g,u) in zip(pts,pts[1:]):
            p=(rx*f*math.cos(a),y+ry*f*math.sin(a),Z+rise*t+.08)
            q=(rx*g*math.cos(a),y+ry*g*math.sin(a),Z+rise*u+.08)
            dd=np.array(q)-p;v=np.array([-dd[1],dd[0],0.]);v*=rx*.05/(np.linalg.norm(v)+1e-8)
            add('beam',[tuple(np.array(p)-v),tuple(np.array(p)+v),tuple(np.array(q)+v),tuple(np.array(q)-v)],[(0,1,2,3)])
    course('beam' if not completed else 'iron',0,y,[(rx*1.025,ry*1.025,Z-.34),(rx*1.03,ry*1.03,Z+.04),(rx*.98,ry*.98,Z+.20)],56)
    rr,ss=rx*.23,ry*.23;zz=Z+rise
    course('beam' if not completed else 'iron',0,y,[(rr*1.36,ss*1.36,zz-.34),(rr*1.25,ss*1.25,zz+.22),(rr*1.1,ss*1.1,zz+rise*.20),(rr*.85,ss*.85,zz+rise*.23)],36)
    if completed:course('black',0,y,[(rr*.86,ss*.86,zz+rise*.18),(rr*.70,ss*.70,zz-.8)],36,True)
def small(level):
    from house_small import hut,fence,logs,hay
    style_();n=level;a,b=((5.2,3.7),(8.2,5.2),(10.8,4.8))[n-1];P=rect(a,b);yard(P,.04,'grass')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.25)
        course('timber',-2.25,1.25,[(2.0,1.75,.08),(2.0,1.75,3.3)],16)
        course('thatch',-2.25,1.25,[(2.35,2.05,3.3),(1.35,1.18,4.15),(.08,.08,5.0)],16,True)
        window(-2.25,-.50,.5,.75,1.6,-PI/2)
        hut(3.6,-.8,2.35,2.25,1.6,1.15,PI/2,rm='thatch');logs(-3.9,-2.4);hay(2.7,2.7,.65)
        return
    if n==2:
        palisade(P,0,1.8,gap=(0,),gate=1.5)
        longhouse(-1.0,2.1,12.7,3.6,.15,3.15,2.3,horns=False)
        hut(4.65,-1.25,5.5,2.75,2.2,1.2,PI/2,rm='thatch')
        hut(-4.65,-1.85,4.8,2.6,1.95,1.05,rm='roof')
        logs(.7,-2.1);return
    ring_wall(P,0,2.55,.68,gap=(0,),gate=1.8)
    sqtower(-7.3,1.9,4.25,0,8.9,0,head=True,win=True,b=4.7,rm='roof')
    # Only the stone footing of the future circular hall: two courses on low earth.
    course('earth',4.25,.6,[(4.2,2.6,.04),(3.85,2.35,.82)],40,True)
    course('stone',4.25,.6,[(3.9,2.37,.82),(3.7,2.18,1.65),(3.15,1.65,1.66),(3.15,1.65,.86)],40)
    for q in range(5):box('log',(3.1+q*.65,-3.35,.08),(2.8,.42,.40),PI/2)
    arch(0,-b,0,2.2,2.8,.75,3.4,3.6,mat='timber',ring='iron',glow=False)
def castle(size):
    if size==3:return castle_original(size)
    style_();s=size;a,b=13.9,8.65;P=rect(a,b);yard(P,.04,'grass')
    # Stage 4: one shield ring rising on a low mound, unroofed rafters; the
    # temporary fence and visible scaffold surrounding it tell construction progress.
    if s==1:
        palisade(P,0,2.45,gap=(0,),gate=2.2)
        rx,ry,y,z,h,rise=8.75,5.65,1.2,2.5,5.9,3.7
        course('earth',0,y,[(rx*1.12,ry*1.1,0),(rx*.96,ry*.94,z)],48,True)
        phase_disk(rx,ry,y,z,h,rise,0)
        for x in(-7.8,8.1):longhouse(x,-4.7,4.3,2.65,.1,3.0,2.4,rot=PI/2,horns=False,rm='thatch')
        # Workshop pole racks beneath the unfinished roof section.
        for x in(-5.4,-3.8,-2.2):box('beam',(x,5.2,.1),(.23,.23,7.6))
        box('beam',(-3.8,5.2,6.5),(4.2,.22,.22))
        arch(0,-8.6,0,2.6,3.4,1,4.4,4.3,mat='timber',ring='iron',glow=False)
        ramp('plank',(0,-7.8,.12),(0,y-ry*.82,z+.45),2.25,0)
    else:
        # Stage 5: complete large stone mound, almost finished ring shield; only
        # the main enclosure and scaffold are raised. Grand side cottages/yard of
        # shields/roof-edge iron studs are reserved for L6.
        palisade(P,0,3.3,gap=(0,),gate=2.2)
        rx,ry,y,z,h,rise=10.9,6.45,1.05,4.5,7.65,4.95
        course('earth',0,y,[(rx*1.12,ry*1.1,0),(rx*.99,ry*.99,z*.65),(rx*.93,ry*.93,z)],56,True)
        course('stone',0,y,[(rx*1.04,ry*1.04,z*.3),(rx*1.01,ry*1.01,z*.42)],48)
        phase_disk(rx,ry,y,z,h,rise,24)
        arch(0,-8.65,0,2.9,3.7,1.2,5,4.9,mat='timber',ring='iron',glow=False)
        ramp('plank',(0,-8,.12),(0,y-ry*.82,z+.4),2.6,0)
        for side in(-1,1):
            brazier(side*3.2,-6.8,.12,.58)
        longhouse(-10.2,-5.0,4.25,2.9,.12,3.4,2.9,rot=PI/2,horns=False,rm='thatch')
        for j in range(4):box('log',(9.0+j*.65,-5.4,.15),(2.4,.42,.4),PI/2)

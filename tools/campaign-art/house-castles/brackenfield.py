"""Brackenfield: the two sun courts of an enormous golden sundial."""
from house_kit import *
import house_kit as H
NAME='Brackenfield'
GATE=(0,8.9)
GATES=((0,3.5),(0,6.35),(0,7.1))
def pigment():H.STYLE.update(stone=(1.42,1.12,.68),trim=(1.50,1.22,.80),floor=(1.35,1.10,.72))
def sundial(x,y,a,b,z,n):
    # Shallow oval face, permanent gold rim and hour-stones with radial inlays.
    P=poly(40,a,b,x,y)
    slab(P,.02,z,'stone',out=1.015,top='floor')
    for j in range(40):
        p=P[j];q=P[(j+1)%40];xx,yy=(p[0]+q[0])/2,(p[1]+q[1])/2
        box('gild',(xx,yy,z-.05),(math.dist(p,q)*1.04,.19+.028*n,.16),math.atan2(q[1]-p[1],q[0]-p[0]))
    for k in range(12):
        t=2*PI*k/12;rr=1.0
        xx=x+a*.87*math.cos(t);yy=y+b*.87*math.sin(t);ang=math.atan2(b*math.sin(t),a*math.cos(t))
        box('gild',(xx,yy,z+.02),(.52+.11*n,1.02+.12*n,.37+.095*n),ang)
        # each hour stone has a light-faced top; central hours have more height.
        if k%3==0:lathe('gild',xx,yy,[(.24+.04*n,z+.06),(.31+.06*n,z+.52+.10*n),(.14,z+.97+.10*n)],8)
        q=(x+a*.55*math.cos(t),y+b*.55*math.sin(t));p=(x+a*.80*math.cos(t),y+b*.80*math.sin(t))
        xx,yy=(q[0]+p[0])/2,(q[1]+p[1])/2
        box('bronze',(xx,yy,z+.018),(math.dist(p,q),(.16+.035*n if n>=4 else .085+.028*n),.050),ang)
    # engraved spokes and distinct bright sun motifs in the two court halves.
    for side in(-1,1):
        yy=y+side*b*.50
        yard(poly(20,.62+.15*n,.42+.09*n,x,yy),z+.035,'gild')
        if n>=4:
            # High-contrast brass/bronze inlay circles set into the two broad dial courts.
            R=1.50+.055*n;lathe('bronze',x,yy,[(R,z+.039),(R+.12,z+.039),(R+.12,z+.074),(R,z+.074)],40,False)
            lathe('gild',x,yy,[(R*.76,z+.04),(R*.87,z+.04),(R*.87,z+.068),(R*.76,z+.068)],40,False)
        for k in range(8):
            t=PI*k/4;xx=x+(1.0+.10*n)*math.cos(t);v=yy+(.62+.075*n)*math.sin(t)
            box('bronze' if n>=4 else 'gild',(xx,v,z+.04),(.42+.10*n,.14+.011*n,.055),t)
def blade(x,y,w,d,z,h,peak,stage):
    # Honey-stone hall is an actual usable building below the long gilded blade.
    box('stone',(x,y,z),(w,d,h))
    for xx in np.linspace(x-w*.40,x+w*.40,max(3,stage+1)):
        window(xx,y-d/2,z+h*.22,.30+.055*stage,h*.48,-PI/2)
        window(xx,y+d/2,z+h*.22,.30+.055*stage,h*.48,PI/2)
    # Roof blade rises from its low left tip toward a sharp high gilded right tip;
    # visible broad triangular gold side face (not just a narrow gilded ridge).
    X0=x-w*.53;X1=x+w*.54;lo=z+h+.15;hi=z+h+peak
    V=[(X0,y-d*.55,lo),(X1,y-d*.38,lo),(X1,y-.19,hi),
       (X0,y+d*.55,lo),(X1,y+d*.38,lo),(X1,y+.19,hi)]
    add('gild',V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)])
    # Bold owner-colored roof panels at the lower edges; permanent gold spine above.
    for side in(-1,1):
        for k in range(max(3,stage+2)):
            t0=k/(stage+2);t1=min(1,(k+1)/(stage+2));u=X0+(X1-X0)*t0;v=X0+(X1-X0)*t1
            a=(u,y+side*d*.57,lo+.08);b=(v,y+side*d*.42,lo+.08)
            c=(v,y+side*d*.28,lo+peak*t1*.22+.12);q=(u,y+side*d*.35,lo+peak*t0*.22+.12)
            add('roof',[a,b,c,q],[(0,1,2,3)])
    # Broad blade is clad in distinct gilded panels, with structural seams
    # following its slanted plane; a line of dark inlaid rivets near each seam.
    for k in range(1,stage+2):
        t=k/(stage+2);xx=X0+(X1-X0)*t;basey=y-d*(.55-.17*t);topy=y+(-d*.55*(1-t)-.19*t)
        for j in range(8 if stage>=4 else 9):
            u=j/8;yy=basey+(topy-basey)*u-.035;zz=lo+peak*t*u
            box('bronze',(xx,yy,zz),(.10+.018*stage,.10,max(.11,peak*t/8+.025)))
        if stage>2:
            for u in(.24,.60):
                yy=basey+(topy-basey)*u-.09;zz=lo+peak*t*u
                ball('gold',xx-.19,yy,zz,.125,.08,.13,n=8)
    window(x+w*.49,y,z+h*.21,.8+.04*stage,h*.58,0,'ember')
def pavilion(x,y,r,z,h,n=10):
    lathe('stone',x,y,[(r*1.07,z),(r,z+.4),(r,z+h-.22),(r*1.1,z+h)],24)
    for a in(-2.55,-1.57,-.55,.6,2.7):
        window(x+r*math.cos(a),y+r*math.sin(a),z+.42,.38,h*.56,a)
    dome(x,y,r*1.03,z+h,r*.80,n,fin='gold',onion=.06)
def flat_house(x,y,w,d,h,porch_w=0,z=.08):
    box('stone',(x,y,z),(w,d,h))
    box('trim',(x,y,z+h),(w+.22,d+.22,.16))
    yard(rect(w/2+.1,d/2+.1,x,y),z+h+.18,'roof')
    for xx in np.linspace(x-w*.32,x+w*.32,max(2,int(w/2))):window(xx,y-d/2,z+.45,.39,h*.56,-PI/2)
    if porch_w:
        yy=y-d/2-.65;box('roof',(x,yy,z+h*.64),(porch_w,1.5,.24))
        for xx in np.linspace(x-porch_w*.43,x+porch_w*.43,3):box('stone',(xx,yy-.54,z),(.26,.26,h*.65))
def unfinished_circle(x,y,a,b,z,stage):
    # Stage 3 lays half the pavement and only three non-gilded hour stones.
    # At 4 and 5 all the markers are plain stone; the final metal work is absent.
    N=32;angles=np.linspace(0,PI,N) if stage==3 else np.linspace(0,2*PI,N,endpoint=False)
    P=[(x,y)]+[(x+a*math.cos(t),y+b*math.sin(t)) for t in angles] if stage==3 else poly(40,a,b,x,y)
    slab(P,.06,z,'stone',out=1.007,top='floor')
    for k in ([1,3,5] if stage==3 else range(12)):
        t=2*PI*k/12;xx=x+a*.87*math.cos(t);yy=y+b*.87*math.sin(t);a0=math.atan2(b*math.sin(t),a*math.cos(t))
        box('stone',(xx,yy,z+.04),(.95,1.3,.60),a0)
        box('trim',(xx,yy,z+.64),(.97,1.34,.10),a0)
def blade_frame(x,y,w,d,z,h,peak):
    # Flat hall; a skeleton of rough timber ribs, no cladding.
    flat_house(x,y,w,d,h,z=z)
    X0=x-w*.53;X1=x+w*.54;lo=z+h+.2
    for j in range(7):
        t=j/6;xx=X0+(X1-X0)*t
        box('beam',(xx,y,lo),(.22,d*.80,.25))
        for s in(-1,1):
            a=(xx,y+s*d*.40,lo);q=(xx,y,lo+peak*t+.16)
            beam_struct(a,q,.26)
        if j:beam_struct((xx,y,lo+peak*t),(xx,y,lo),.25)
    for s in(-1,1):beam_struct((X0,y+s*d*.41,lo),(X1,y+s*d*.39,lo),.26)
    beam_struct((X0,y,lo),(X1,y,lo+peak),.30)
def beam_struct(a,b,w):
    a=np.array(a,float);b=np.array(b,float);u=b-a;u/=max(np.linalg.norm(u),1e-10);v=np.cross(u,(0,1,0))
    if np.linalg.norm(v)<.01:v=np.cross(u,(0,0,1))
    v/=max(np.linalg.norm(v),1e-10);q=np.cross(u,v)
    V=[tuple(p+w*(s*v+t*q)/2) for p in (a,b) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
    add('beam',V,[(0,1,2,3),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)])
def plain_blade(x,y,w,d,z,h,peak):
    # Bare stone blade, gilding just the narrow raised edge rather than the face.
    flat_house(x,y,w,d,h,z=z);X0=x-w*.53;X1=x+w*.54;lo=z+h+.2;hi=lo+peak
    V=[(X0,y-d*.55,lo),(X1,y-d*.38,lo),(X1,y-.19,hi),(X0,y+d*.55,lo),(X1,y+d*.38,lo),(X1,y+.19,hi)]
    add('stone',V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)])
    for sign in(-1,1):
        a=(X0,y+sign*.07,lo+.14);b=(X1,y+sign*.07,hi+.05);u=np.array(a);v=np.array(b);V=[tuple(u+[0,-.12,0]),tuple(v+[0,-.12,0]),tuple(v+[0,.12,.08]),tuple(u+[0,.12,.08])];add('gild',V,[(0,1,2,3)])
        for j in range(5):
            t=j/5;xx=X0+(X1-X0)*t;yy=y+sign*d*(.47-.08*t);box('trim',(xx,yy,lo-.04),(.15,.15,.23))
def small(level):
    from house_small import hut,patch,fence
    pigment();n=level
    if n==1:
        a,b=5.65,3.35;P=rect(a,b);yard(P,.05,'grass');ring_wall(P,0,1.05,.42,gap=(0,),gate=1.10)
        flat_house(-2.1,2.12,4.5,2.05,2.58,3.7)
        hut(3.45,1.2,2.25,2.5,1.25,.95,PI/2,mat='plaster',rm='thatch')
        for k in range(3):lathe('thatch',-2.95+k*1.65,-2.1,[(.65,.08),(.66,.3),(.58,1.1),(.39,1.39),(.06,1.5)],10)
        return
    if n==2:
        a,b=6.65,6.15;P=rect(a,b);yard(P,.05,'grass');ring_wall(P,0,1.6,.63,gap=(0,),gate=1.45)
        # An open villa court, offset L-shaped building wings and a central well.
        flat_house(-3.3,1.7,4.2,7.3,3.9)
        flat_house(2.7,4.0,6.7,2.55,2.3)
        arcade((-5.55,-2.1),(4.25,-2.1),.10,3.0,5,.6,col='trim',lit=False)
        lathe('stone',2.55,0.25,[(1.05,.05),(1.05,.90),(.76,1.04),(.76,.2)],22,False);yard(poly(18,.71,.71,2.55,.25),.26,'moat')
        patch(4.6,-3.5,2.1,1.6)
        return
    a,b=9.7,6.85;P=poly(18,a,b);yard(P,.05,'grass');ring_wall(P,0,2.8,.7,gap=(0,),gate=1.8)
    # A compact round keep with a high single owner-colored dome. First paving arc only.
    pavilion(-2.5,.75,3.2,.2,6.0,10)
    unfinished_circle(3.3,-1.1,5.25,3.1,.55,3)
    arch(0,-6.5,0,1.85,2.7,.95,3.1,4.0,glow=False)
    hut(6.6,3.7,3.5,2.6,1.6,1.6,mat='plaster',rm='thatch')
def construction(n):
    pigment();a,b=13.3,8.6;P=poly(18,a,b);yard(P,.04,'grass');ring_wall(P,0,2.3 if n==4 else 2.65,.85,gap=(0,),gate=2.2)
    zz=1.0 if n==4 else 1.55;unfinished_circle(0,.15,11.6,7.15,zz,n)
    if n==4:
        blade_frame(-.35,1.35,14.2,3.25,zz+.06,4.5,8.0)
        pavilion(-9.9,3.25,1.8,.2,3.3,10)
        # No gold roof or blade cladding; timber working platform.
        box('beam',(8.9,1.55,zz),(.40,.40,9.8));box('beam',(8.9,3.0,zz),(.40,.40,9.8))
        box('plank',(8.9,2.23,zz+7.0),(1.35,2.2,.25))
    else:
        plain_blade(-.35,1.38,16.3,3.7,zz+.05,5.4,16.1)
        pavilion(-10.1,3.0,2.0,.15,4.0,12)
        # The other dome still has only low retaining masonry.
        lathe('stone',10.05,3.35,[(1.6,.16),(1.62,1.55),(1.15,1.55),(1.12,.18)],22,False)
        arcade((-8.4,5.95),(-3.0,5.95),zz,2.75,3,.70,lit=False)
    arch(0,-7.82,0,2.5,3.1,1.65,4.4,4.7,ring='trim',glow=False)
    stairs([(0,-7.0,.1),(0,-5.1,zz)],2.6)
    for side in(-1,1):
        tent(side*9.1,-3.75,.78,2.5);brazier(side*5.6,-5.3,zz,.48)

def castle(size):
    if size<3:return construction(size+3)
    pigment();s=size;lv=lambda *v:v[s-1];a,b=13.3,8.6;P=poly(18,a,b);yard(P,.04,'grass')
    # Walls deliberately low: two daylight courts and every hour marker remain visible.
    ring_wall(P,0,lv(2.1,2.6,3.2),.9,gap=(0,),gate=2.25)
    zz=lv(1.25,1.65,2.1);sundial(0,.15,11.6,7.15,zz,s+3)
    blade(-.35,1.38,lv(13.6,15.9,17.5),lv(3.2,3.5,3.9),zz+.04,lv(4.0,5.0,6.0),lv(11.0,17.3,24.0),s+3)
    arch(0,-7.82,0,2.55,3.25,1.65,4.4,lv(4.2,4.7,5.2),ring='gild',glow=False)
    for side in(-1,1):pavilion(side*2.45,-7.5,.86,.08,lv(3.2,3.7,4.25),10)
    stairs([(0,-7.0,.1),(0,-5.1,zz)],2.7)
    # Side domed open pavilions are subordinate to the giant blade.
    for side in(-1,1):
        pavilion(side*10.25,2.9,lv(1.25,1.5,1.8),.15,lv(2.3,3.1,4.1),10+s*2)
        brazier(side*5.8,-5.3,zz,.42+.08*s)
        tent(side*9.1,-3.7,.80,2.5)
    if s>1:
        for a0 in(2.2,.68):
            xx=11.1*math.cos(a0);yy=6.2*math.sin(a0);pavilion(xx,yy,1.35,.2,lv(0,3.0,4.4),10)
        # Gate-to-court stair is flanked by short columned terraces.
        for side in(-1,1):arcade((side*3.0,5.95),(side*8.4,5.95),zz,lv(0,2.2,3.2),3,.7,lit=False)
    if s==3:
        # L6's new west and east terraces echo the gold hour ring, not another keep.
        for side in(-1,1):
            for k in range(4):
                xx=side*(5.0+k*1.6);yy=-6.6+(k%2)*.25
                lathe('gild',xx,yy,[(.17,zz),(.16,zz+1.5),(.28,zz+1.72),(.04,zz+2.2)],10)
            flag(side*10.15,3.2,7.0,2.4,1.7,.75)

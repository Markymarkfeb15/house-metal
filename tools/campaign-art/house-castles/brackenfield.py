"""Brackenfield: the two sun courts of an enormous golden sundial."""
from house_kit import *
import house_kit as H
NAME='Brackenfield'
GATE=(0,8.9)
GATES=((0,4.4),(0,5.8),(0,7.1))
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
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level;a,b=((5.45,4.15),(7.5,5.6),(9.7,6.85))[n-1];P=poly(18,a,b);yard(P,.04,'grass')
    if n==1:fence(P,1.0,gap=(0,),gate=1.10)
    else:ring_wall(P,0,1.8 if n==2 else 3.0,.68,gap=(0,),gate=1.45 if n==2 else 1.7)
    sundial(0,.2,a*.81,b*.82,(.32,.52,.78)[n-1],n)
    blade(-.4,.25,(4.6,6.6,9.5)[n-1],(1.6,2.2,2.75)[n-1],(.38,.58,.83)[n-1],(1.6,2.25,3.0)[n-1],(4.65,5.0,8.6)[n-1],n)
    hut(a-1.25,1.9,2.35,1.95,1.55,1.05,rm='thatch',mat='plaster')
    if n>1:
        pavilion(-a*.67,2.5,1.05 if n==2 else 1.4,.18,2.2 if n==2 else 3.2)
        for i in(-1,1):brazier(i*2.4,-b+1.25,.12,.38+.07*n)
    if n==3:arch(0,-b-.02,0,1.9,2.9,1.0,3.3,4.3)
def castle(size):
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

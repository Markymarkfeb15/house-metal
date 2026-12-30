# House Diamond's working capital. Six independent construction phases.
# The distinctive architecture is the Luminous Diamond: a faceted white lens
# held in a jade frame above the keep; pale ashlar, green roofs and cut-metal
# mouldings. The gate is a low, crenellated crocodile-jaw water lock.
# Runtime ownership is applied only to roof/cloth by the normal house kit.
NAME='Diamondhold'
GATE=(0,13.2)
GATES=((0,4.85),(0,6.20),(0,8.65))
from house_kit import *
import house_kit as H
import house_small as S
import math

# New recipe-local materials, existing kit API and stock material/colour pipeline.
H.PLAIN.update(reed=(.32,.39,.13,.90),jade=(.070,.185,.105,.56), jade_dark=(.042,.105,.067,.68), whitegem=(.82,.90,.94,.28), gemlight=(.63,.78,.86,.27))
H.METAL.update(jade=.30,jade_dark=.22,whitegem=.34,gemlight=.20)
# Small metalness values prevent stock snow from whitening this unfrozen water and drawbridge.
H.PLAIN.update(moatdeep=(.025,.125,.19,.31),moatedge=(.055,.23,.29,.46),ripples=(.16,.38,.42,.52),drawdeck=(.32,.175,.065,.74),drawedge=(.165,.085,.040,.76))
H.METAL.update(moatdeep=.04,moatedge=.04,ripples=.04,drawdeck=.02,drawedge=.02)

def palette():
    H.STYLE.update(stone=(1.16,1.21,1.22),trim=(1.06,1.14,1.17),floor=(.99,1.07,1.06))

def prism(mat,P,z0,z1):
    slab(P,z0,z1,mat,top=mat)

def beam_between(mat,a,b,width,depth=None):
    # properly oriented rectangular shaft in arbitrary 3-D direction, without taper.
    import numpy as np
    a=np.asarray(a,float); b=np.asarray(b,float); u=b-a; L=np.linalg.norm(u);u/=L
    ref=np.array([0.,1.,0.]) if abs(u[1])<.9 else np.array([1.,0.,0.]); n=np.cross(u,ref);n/=np.linalg.norm(n);v=np.cross(u,n);d=(depth or width)/2;w=width/2
    V=[tuple(p+s*w*n+t*d*v) for p in (a,b) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])

def diamond_lens(x,y,z,rx,hh,depth=.8,framed=True):
    # White faceted architectural glazing in a thick dark green metal setting;
    # a cut gemstone silhouette, NOT a narrowing tower. Face points toward street.
    P=[(x,y,z+hh),(x+rx,y,z+hh*.5),(x,y,z),(x-rx,y,z+hh*.5)]
    # Perimeter thickness and diamond's four large planar white facets.
    A=[(a,b-depth/2,c) for a,b,c in P];B=[(a,b+depth/2,c) for a,b,c in P]
    F=(x,y-depth*.85,z+hh*.53);R=(x,y+depth*.85,z+hh*.47)
    for k in range(4):
        m='whitegem' if k in(0,3) else 'gemlight';j=(k+1)%4
        add(m,[A[k],A[j],F],[(0,1,2)]);add(m,[B[j],B[k],R],[(0,1,2)])
        add('silver',[A[k],B[k],B[j],A[j]],[(0,1,2,3)])
    if framed:
        D=[(x,y,z+hh+.32),(x+rx+.35,y,z+hh*.5),(x,y,z-.32),(x-rx-.35,y,z+hh*.5)]
        for p,q in zip(D,D[1:]+D[:1]):beam_between('jade',p,q,.32+rx*.065,depth*1.20);beam_between('silver',(p[0],p[1]-depth*.64,p[2]),(q[0],q[1]-depth*.64,q[2]),.11+rx*.02,.12)
        # face lit from the front and from the tower interior; no giant emissive bloom.
    lamp((x,y-1.0,z+hh*.5),18+7*rx,(.83,.94,1))

def lens_crown(x,y,z,r,h):
    # The jade setting is carried by the corners of a lantern house. This
    # leaves two windows of clear sky around the large diamond in silhouette.
    pz=z+.25;w=r*2.1;d=r*1.45
    box('jade',(x,y,z),(w,d,.45));box('silver',(x,y,z+.43),(w+.18,d+.18,.13))
    # support piers terminate at the flanking vertices, not the tip; structural.
    for a in(-1,1):
        for b in(-1,1):
            box('stone',(x+a*r*.9,y+b*d*.32,pz),(.48+r*.07,.48+r*.07,h*.49));box('jade',(x+a*r*.9,y+b*d*.32,pz+h*.47),(.76,.76,.32))
            beam_between('silver',(x+a*r*.9,y+b*d*.32,pz+h*.47),(x+a*r*.57,y+b*d*.32,pz+h*.69),.13,.2)
    diamond_lens(x,y-.08,pz+.05,r,h,depth=r*.38,framed=True)
    for a in(-1,1):box('silver',(x+a*r*.95,y,pz+h*.46),(.42,d*.82,.23))

def facet_tower(x,y,w,d,z0,h,roofh,flags=False,lantern=False):
    # vertical cut-corner prism: no tapered masonry. Alternating white and jade
    # bands, restrained arrow slits, diamond frieze and a low owner-colour cap.
    rx,ry=w/2,d/2;ch=min(rx,ry)*.28
    P=[(x-rx+ch,y-ry),(x+rx-ch,y-ry),(x+rx,y-ry+ch),(x+rx,y+ry-ch),(x+rx-ch,y+ry),(x-rx+ch,y+ry),(x-rx,y+ry-ch),(x-rx,y-ry+ch)]
    def expand(k):return [(x+(u-x)*k,y+(v-y)*k) for u,v in P]
    slab(expand(1.08),z0,z0+.5,'stone');slab(P,z0+.5,z0+h,'stone')
    for t in(.18,.52,.82):slab(expand(1.025),z0+h*t,z0+h*t+.18,'jade',top='silver')
    for p in(P[1],P[2],P[5],P[6]):box('trim',(p[0],p[1],z0+.6),(.25,.25,h-.9))
    for zz in range(2,int(h-1),3):
        if zz+1.2<h:
            window(x-.22*w,y-ry,z0+zz,.42,1.55,-PI/2);window(x+.22*w,y-ry,z0+zz,.42,1.55,-PI/2);window(x+rx,y+.10*d,z0+zz,.44,1.5,0)
    slab(expand(1.075),z0+h-.42,z0+h,'jade',top='silver')
    for k,(u,v) in enumerate(P):
        q=P[(k+1)%len(P)];L=math.dist((u,v),q);a=math.atan2(q[1]-v,q[0]-u);N=max(1,round(L/.95))
        for j in range(N):p=(u+(q[0]-u)*(j+.5)/N,v+(q[1]-v)*(j+.5)/N);box('stone',(*p,z0+h),(L/N*.56,.33,.62),a)
    if roofh:
        pyramid(x,y,w*.80,d*.8,z0+h+.5,roofh,.12,False,prof=((1,0),(.72,.27),(.06,1)),eave='silver');
    if flags:flag(x,y,z0+h+roofh+.55,2.2,1.9,1.05)
    if lantern:lens_crown(x,y,z0+h+.68,w*.52,h*.4)

def diamond_window(x,y,z,w,h):
    # diamond-cut heraldic relief or lit window in the outward face.
    P=[(x,y,z+h/2),(x+w/2,y,z),(x,y,z-h/2),(x-w/2,y,z)]
    add('jade',P,[tuple(range(4))]);P2=[(x+(p[0]-x)*.72,p[1]-.035,z+(p[2]-z)*.72) for p in P];add('silver',P2,[tuple(range(4))]);P3=[(x+(p[0]-x)*.52,p[1]-.065,z+(p[2]-z)*.52) for p in P];add('glow',P3,[tuple(range(4))])

def jaw_gate(y,z,w,h,depth=2.2,level=3):
    # Two buttressed cheeks and an upper lintel with white stone wedges. The
    # shape is a working fortress entrance, not a sculpture or cartoon animal.
    # Path passes beneath the row of raised teeth like a portcullis.
    a=w/2;d=depth;th=max(.55,w*.23);base=z-.04;out=y-d*.52
    for s in(-1,1):
        P=[(s*a,out-.25),(s*(a+th),out-.15),(s*(a+th+.65),out+.75),(s*(a+th+.3),y+d*.7),(s*a,y+d*.7)]
        if s<0:P=P[::-1]
        slab(P,base,z+h+.25,'stone',top='jade');box('jade',(s*(a+th*.5),y-.05,z+h-.18),(th+.15,d+.16,.32));box('trim',(s*(a+th*.50),y-.35,z+h*.37),(th+.24,d+.22,.16))
    P=[(-a-th-.30,out+.02),(a+th+.30,out+.02),(a+th+.65,y-.04),(a+th+.28,y+d*.82),(-a-th-.28,y+d*.82),(-a-th-.65,y-.04)]
    slab(P,z+h-.40,z+h+.52,'jade',top='roof');slab(P,z+h+.54,z+h+.69,'silver',top='silver')
    # Broad angular lintel below the eye diamonds, distinct white teeth, solid negative space.
    N=max(3,int(w/.6))
    for j in range(N):
        cx=(j+.5)/N*w-a;ww=w/N*.77;tz=z+h-.4
        add('whitegem',[(cx-ww/2,out-.07,tz),(cx+ww/2,out-.07,tz),(cx,out-.12,tz-.65),(cx,out+.27,tz-.35)],[(0,2,1),(0,1,3),(0,3,2),(1,2,3)])
    # gates read as dark mouth with warm occupancy behind; keep ground open under it.
    add('black',[(-a,y+d*.83,z),(a,y+d*.83,z),(a,y+d*.83,z+h-.35),(-a,y+d*.83,z+h-.35)],[(0,1,2,3)])
    for j in range(max(3,N-1)):box('jade_dark',((j+.5)/max(3,N-1)*w-a,y+d*.39,z),(.10,.14,h-.42))
    for f in(.37,.69):box('jade_dark',(0,y+d*.4,z+h*f),(w,.16,.12))
    for s in(-1,1):diamond_window(s*(a+th*.5),out-.27,z+h*.7,th*.97,h*.25);box('silver',(s*(a+th*.42),out+.07,z-.1),(.5,.55,.48))
    lamp((0,y-.1,z+h*.48),38,(1,.72,.40))
    if level>=5:
        # low ridged jade scutes flank the gate, a fortification with three distinct crenel plates.
        for s in(-1,1):
            for j in range(3):box('jade',(s*(a+th+.2-j*.5),y+d*.38,z+h+.68),(.44,.48,.58-j*.05));

def water_lock(y0,w=1.2,length=3.0,level=1):
    # restrained pair of diamond ponds at gate bridge. No surrounding moat;
    # they are a water lock / cistern integrated into the approach.
    for s in(-1,1):
        cx=s*(w+1.65);P=[(cx-.85,y0),(cx,y0-length*.5),(cx+.85,y0),(cx,y0+length*.5)]
        yard(P,.08,'moat');
        for p,q in zip(P,P[1:]+P[:1]):box('trim',((p[0]+q[0])/2,(p[1]+q[1])/2,.04),(math.dist(p,q)+.10,.21,.38),math.atan2(q[1]-p[1],q[0]-p[0]))
    box('floor',(0,y0,-.05),(w*1.9,length+.7,.30));
    for s in(-1,1):box('jade',(s*w*.94,y0,.18),(.18,length+.45,.23))

def marsh_edges(a,b,level):
    # A narrow irregular shallow channel beside the raised island stronghold.
    # Remains in the sprite's own reserved footprint and needs no real map edit.
    w=(.82 if level==1 else 1.05 if level<4 else 1.36);yz=b*.78
    for t in(-1,1):
        P=[(t*(a-.22),-yz),(t*(a+w*.50),-yz-.45),(t*(a+w),-yz*.25),(t*(a+w*.65),yz*.44),(t*(a+w*.90),yz*.76),(t*(a-.22),yz)]
        if t<0:P=P[::-1]
        yard(P,-.14,'moat')
        # Short stone piles on the channel-facing building base; low reeds in
        # small groups, not modelled trees, or inside the street clearance.
        for i in range(3 if level<3 else 5):
            yy=-yz*.80+i*(yz*1.60/(2 if level<3 else 4));xx=t*(a-.24)
            box('beam' if level==1 else 'stone',(xx,yy,-.20),(.36,.53,.48 if level<4 else .76));
        for cy in(-yz*.65,yz*.68):
            for k in range(3):
                x=t*(a+w*.68+.09*math.sin(k*2.2));y=cy+(k-1)*.19;h=.55+.20*(k%3)
                beam_between('reed',(x,y,-.12),(x+t*.12,y+.13,h),.055,.045)
                if k==1:ball('thatch',x+t*.12,y+.13,h,.063,.063,.14,6)
    # Crooked front channels read as an actual wetland moat on either side
    # of the raised causeway (never cover entrance street). At low stages they
    # are modest ditches; high levels build stone embankments in the marsh.
    span=(4.8,6.1,7.25,9.8,10.2,10.4)[level-1];inner=(1.2,1.5,1.65,2.0,2.0,2.0)[level-1];yedge=(-3.72,-4.88,-6.30,-7.81,-7.81,-7.81)[level-1];out=yedge-(.55 if level<3 else .75 if level==3 else 1.50)
    for t in(-1,1):
        P=[(t*inner,yedge+.10),(t*span,yedge+.10),(t*(span-.48),out+.10),(t*(inner+.28),out),(t*inner,out+.30)]
        if t>0:P=P[::-1]
        yard(P,-.10,'moat')
        for k in range(3):
            xx=t*(span-.9-k*.25);yy=out+.3+k*.10;hh=.54+k*.08
            beam_between('reed',(xx,yy,-.10),(xx+t*.09,yy+.08,hh),.062,.045)
        if level>=3:
            for i in range(4):
                xx=t*(inner+(span-inner)*(i+.35)/4);box('stone',(xx,yedge-.07,-.12),(.55,.28,.28))
    # Raised bridge/causeway over the approach channel at every stage.
    yw=(-4.10,-5.42,-6.98,-8.64,-8.76,-8.95)[level-1];bw=(1.5,2.0,2.35,3.1,3.15,3.3)[level-1];hl=(.18,.28,.36,.48,.56,.62)[level-1]
    mat='plank' if level<=2 else 'floor';box(mat,(0,yw,-.12),(bw,.63,hl+.12))
    for t in(-1,1):box('beam' if level<3 else 'jade',(t*bw*.48,yw,hl-.02),(.16,.62,.19))

def chain_link(a,b,rad,mat='iron'):
    # A solid linked chain segment, alternating vertical and horizontal
    # oval links; large enough to read in the 16/8PPU campaign sprite.
    A=np.array(a,float);B=np.array(b,float);d=B-A;n=np.linalg.norm(d);u=d/n
    v=np.cross(u,np.array([1.,0.,0.]));v/=np.linalg.norm(v);w=np.cross(u,v)
    count=max(3,int(n/(rad*2.35)));long=n/count*.68;short=rad*.86;tube=rad*.30
    for k in range(count):
        c=A+(k+.5)/count*d;V=[];F=[];p=v if k%2==0 else w;q=w if k%2==0 else v
        for j in range(10):
            t=j*2*PI/10;center=c+u*long*math.cos(t)+p*short*math.sin(t);r=u*math.cos(t)+p*math.sin(t)
            for h in range(5):
                a0=h*2*PI/5;V.append(tuple(center+tube*(r*math.cos(a0)+q*math.sin(a0))))
        for j in range(10):
            for h in range(5):
                F.append((j*5+h,((j+1)%10)*5+h,((j+1)%10)*5+(h+1)%5,j*5+(h+1)%5))
        add(mat,V,F)

def drawbridge(yinner,youter,base,w,h,stage):
    # Timber leaf raised flat/down across the water, hinged to the gate
    # sill and supported by a bank abutment; no stone causeway below it.
    length=yinner-youter;ym=(yinner+youter)/2;top=base+.09;thick=.17 if stage<3 else .30
    # Stone landing on the far bank, and shallow steps into the bridge.
    landing=.57 if stage<3 else .66
    box('stone',(0,youter-.12,-.27),(w+(.38 if stage<3 else .64),landing,top+.27))
    box('trim',(0,youter-.12,top-.06),(w+.60,landing+.12,.15))
    # Tightly laid individual deck planks with black hinge hardware.
    N=max(5,round(length/.38))
    box('drawedge',(0,ym,top-thick),(w*.91,length,thick*.80))
    for j in range(N):
        y=youter+(j+.5)*length/N
        box('drawdeck',(0,y,top-thick*.30),(w-.08,length/N*.89,thick*.42))
    for s in(-1,1):
        box('drawedge',(s*w*.44,ym,top-thick*.1),(.22 if stage>=3 else .14,length,.22 if stage>=3 else .13))
        for j in range(3 if stage>=3 else 2):
            y=yinner-(j+1)*length/(4 if stage>=3 else 3)
            box('iron',(s*w*.39,y,top-.02),(.20,.13,.10))
        # Metal hinge axle, stone seat and chain attachment at leaf corners.
        if stage>=2:
            box('iron',(s*w*.36,yinner-.08,top+.03),(.35,.27,.16))
            ball('iron',s*w*.36,yinner-.08,top+.16,.16,.16,.16,8)
        if stage>=3:
            xx=s*w*.46
            # Dark forged chain running from the lowered leaf to the winch
            # opening beside the crocodile gate; real open water between.
            a=(xx,youter+.34,top+.17);b=(s*w*.60,yinner+.07,base+h*.54)
            chain_link(a,b,.17 if stage<5 else .205,'iron')
            ball('silver',xx,youter+.34,top+.15,.16,.11,.15,8)
            box('jade_dark',(s*w*.60,yinner+.09,base+h*.53-.14),(.42,.22,.44))
            ball('iron',*b,.22,.17,.22,10)
        elif stage==2:
            beam_between('beam',(s*w*.44,youter+.14,top+.04),(s*w*.58,yinner+.05,base+h*.62),.10,.10)
    # Hinge axle across the timber sill.
    beam_between('iron',(-w*.50,yinner-.04,top-.025),(w*.50,yinner-.04,top-.025),.16 if stage>=3 else .11,.16)

def moat_ring(P,outerfront,padding,stage):
    # Continuous deep water ring, no opaque ground plate. Exterior stone
    # revetment traces the moat's clipped geometry and deliberately leaves
    # the visual landward landing clear; shallow blue edge and reed tufts.
    miny=min(y for x,y in P);maxy=max(y for x,y in P);maxx=max(abs(x) for x,y in P)
    side=padding;rear=padding*.72
    O=[] 
    for x,y in P:
        a=x+(side if x>0 else -side)
        b=y+(rear if y>=0 else -(outerfront+miny)*(1 if y==miny else .76))
        O.append((a,b))
    for k,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        op,oq=O[k],O[(k+1)%len(O)]
        # ring section from fortress footing to outside retaining bank
        yard([p,q,oq,op],-.29,'moatdeep')
        ip=(op[0]*.82+p[0]*.18,op[1]*.82+p[1]*.18);iq=(oq[0]*.82+q[0]*.18,oq[1]*.82+q[1]*.18)
        yard([ip,iq,oq,op],-.275,'moatedge')
        dx,dy=oq[0]-op[0],oq[1]-op[1];L=math.hypot(dx,dy);a=math.atan2(dy,dx)
        # perimeter coping. Gate slot leaves bridge landing open.
        segs=[(0,1)]
        if k==0 and len(P)==4 or k==1 and len(P)==8:
            cut=(1.1 if stage<3 else 1.9)/L;segs=[(0,.5-cut),(.5+cut,1)]
        for lo,hi in segs:
            if hi<=lo:continue
            t=(lo+hi)/2;q0=(op[0]+dx*t,op[1]+dy*t)
            if stage>=3:
                box('stone',(*q0,-.37),(L*(hi-lo)+.12,.36,.43),a)
                box('trim',(*q0,.055),(L*(hi-lo)+.12,.48,.17),a)
            else:
                box('beam',(*q0,-.13),(L*(hi-lo)+.12,.16,.14),a)
        if stage>=3:
            # Low front piers and banks; preserved views of dark open water.
            for t in [.18,.78] if k in (0,1,2,3,6,7) else [.40]:
                xx=op[0]+dx*t;yy=op[1]+dy*t
                for j in range(3):
                    x0=xx+(p[0]+(q[0]-p[0])*t-xx)*.14+j*.09
                    y0=yy+(p[1]+(q[1]-p[1])*t-yy)*.14+j*.12
                    h=.60+.14*((j+k)%3);beam_between('reed',(x0,y0,-.24),(x0+.07,y0+.08,h),.065,.055)
                    if j==1:ball('thatch',x0+.07,y0+.08,h,.085,.085,.14,6)
            for v in [.22,.65]:
                t=v;xx=(p[0]+(q[0]-p[0])*t)*.62+(op[0]+dx*t)*.38;yy=(p[1]+(q[1]-p[1])*t)*.62+(op[1]+dy*t)*.38
                box('ripples',(xx,yy,-.258),(.67 if stage>=4 else .40,.046,.012),a)

def small(level):
    palette();n=level
    if n==1:
        # Homestead: the first diamond lantern in a little timber watch lodge,
        # a straw-roof shed, and a fenced yard. No stone fortification yet.
        P=rect(5.4,3.8);moat_ring(P,4.85,.66,1);drawbridge(-3.75,-4.75,.04,1.48,1.25,1);yard(P,.04);S.fence(P,1.0,(0,),1.25,mat='beam')
        S.hut(-1.3,1.5,4.7,3.5,2.25,1.55,mat='timber',rm='roof',over=.22)
        # simple small lookout raised from the timber homestead gable.
        box('beam',(-1.3,.68,3.8),(1.5,.68,.17));lens_crown(-1.3,.60,3.96,1.05,2.5)
        S.hut(3.55,1.15,2.3,2.6,1.45,1.15,PI/2,rm='thatch',over=.18)
        S.patch(-3.95,-1.65,1.8,1.18);S.logs(3.5,-2.0,.3)
        for s in(-1,1):box('beam',(s*1.25,-3.83,-.1),(.27,.27,1.65));box('silver',(s*1.25,-3.83,1.48),(.36,.36,.14))
        box('beam',(0,-3.8,1.50),(2.76,.35,.20));diamond_lens(0,-4.01,1.54,.42,.90,.20,False)
        flag(-4.5,2.55,1.45,1.4,1.2,.7)
        return
    if n==2:
        # Stronghouse enclosed in low pale stone with one real jade gateway.
        P=rect(7.2,4.9);moat_ring(P,6.20,1.0,2);drawbridge(-5.42,-6.09,.05,1.90,2.4,2);yard(P,.04);S.ring_wall(P,0,1.72,.60,gap=(0,),gate=1.6)
        jaw_gate(-4.9,0,2.55,2.4,1.05,2)
        # low masonry hall, not a tower. Lantern has grown into the roof ridge.
        S.hut(-2.2,1.15,6.8,4.65,3.35,2.45,mat='stone',rm='roof',over=.28)
        box('jade',(-2.2,.2,5.58),(3.0,1.2,.22));lens_crown(-2.2,.22,5.78,1.55,3.4)
        S.hut(4.5,1.8,2.65,3.15,2.05,1.25,PI/2,mat='timber',rm='thatch',over=.2);S.patch(4.3,-2.2,2.2,1.75)
        flag(-6.6,3.6,1.82,1.6,1.4,.75)
        return
    # Small Keep: clipped octagon wall and single tower plus workshop. The
    # diamond becomes a large window/lantern and the water lock is installed.
    P=[(-8.9,-4.6),(-6.8,-6.4),(6.8,-6.4),(8.9,-4.6),(8.9,4.6),(6.8,6.0),(-6.8,6.0),(-8.9,4.6)]
    moat_ring(P,8.65,2.0,3);drawbridge(-6.90,-8.52,.16,2.35,3.3,3);slab(P,-.12,.16,'stone',top='floor');S.ring_wall(P,.15,3.0,.78,gap=(1,),gate=1.65)
    jaw_gate(-6.25,.15,2.65,3.3,1.45,3)
    facet_tower(2.65,1.8,5.8,4.7,.15,10.25,0,False,False);lens_crown(2.65,1.8,11.08,2.20,4.8)
    hall(-4.7,.9,5.05,5.0,.15,4.5,2.8,rot=PI/2,ww=.5,wh=1.1,butt=False)
    S.hut(-3.7,4.6,2.1,1.75,1.55,1.0,mat='timber',rm='thatch',over=.10,z=.15,door=False)
    banner(2.65,-.55,8.3,1.5,3.25,off=.2)
    flag(-8.4,3.85,3.3,1.8,1.65,.83)

def castle(size):
    palette();L=size
    def lv(a,b,c):return (a,b,c)[L-1]
    # Faceted defensive perimeter, two staggered terraces, gate toward the lock.
    P=[(-12.7,-5.1),(-9.5,-7.9),(9.5,-7.9),(12.7,-5.1),(12.7,4.8),(9.3,7.45),(-9.8,7.45),(-12.7,4.8)]
    base=lv(.80,1.23,1.60);wz=base+lv(3.7,4.8,5.65);moat_ring(P,13.2,lv(2.35,2.60,2.85),L+3);slab(P,-.25,base,'stone',top='floor')
    H.ring_wall(P,base,wz,1.08,gap=(1,),gate=2.55,mat='stone')
    # The later castle acquires a real marsh basin and broad stone crossing;
    # irregular reed shores are kept inside the reserved seat artwork.
    outer=13.2;shore=lv(3.1,3.8,4.6)
    for sign in(-1,1):
        x=sign;poly=[(x*1.8,-8.0),(x*8.5,-7.95),(x*11.4,-8.4),(x*12.3,-9.4),(x*11.2,-10.15),(x*8.1,-10.4),(x*5.6,-10.0),(x*3.8,-outer+.15),(x*1.75,-outer+.35)]
        if sign>0:poly=poly[::-1]
        # The moat continues under the approved quay, no additional water plate.
        # White quay masonry raised on visible posts, not a dry grass slab.
        for i in range(6):
            px=x*(2.2+i*1.45);py=-8.33+(.12 if i%2 else 0)
            box('stone',(px,py,-.30),(.52,.63,base+.45));box('silver',(px,py,base+.07),(.69,.73,.10))
        for i in range(8):
            px=x*(4.1+i*.88);py=-10.15+.19*math.sin(i*1.8);height=.85+.14*(i%3)
            for j in range(3):
                beam_between('reed',(px+j*.11,py+j*.06,-.14),(px+j*.12+x*.22,py+j*.12,height+.12*j),.072,.047)
            ball('thatch',px+x*.22,py,height,.09,.09,.19,6)
        # Low flanking breakwaters added at L5 and grand terraced walks at L6.
        if L>=2:
            y0=-9.35 if L==2 else -10.35;wid=lv(0,3.25,4.9);cx=x*8.55
            box('stone',(cx,y0,-.13),(wid,.55,.55));box('trim',(cx,y0,.40),(wid+.24,.75,.23))
            for j in range(3 if L==2 else 5):
                xx=cx+(j-(1 if L==2 else 2))*wid/(3 if L==2 else 5)
                box('stone',(xx,y0,-.28),(.39,.42,.68));box('jade',(xx,y0,.63),(.23,.31,.55))
            if L==3:
                # Marsh-walk on a second raised terrace, open colonnades and contrasting jade canopy.
                py=-8.95;cx=x*8.75
                box('stone',(cx,py,.06),(5.5,1.18,.61));box('jade',(cx,py,.63),(5.6,1.30,.23))
                for j in range(4):
                    xx=cx+(j-1.5)*1.55
                    box('stone',(xx,py,.72),(.22,.22,1.68));box('silver',(xx,py,2.36),(.38,.38,.15))
                gable(cx,py,5.7,1.57,2.46,1.35,0,.15,'roof','stone')
    # Lowered timber leaf at the original gate. The existing stone piers,
    # flanking waterside walks and silhouette stay unchanged.
    drawbridge(-7.75-lv(1.9,2.2,2.45)*.52,-13.02,base,lv(2.8,3.05,3.30),lv(4.2,5.0,6.0),L+3)
    # Trim the top of the ramparts with dark stone, not roof pigment.
    for k,p in enumerate(P):
        q=P[(k+1)%len(P)];d=math.dist(p,q);a=math.atan2(q[1]-p[1],q[0]-p[0])
        if k!=1:box('jade',((p[0]+q[0])/2,(p[1]+q[1])/2,wz-.24),(d,.90,.25),a)
    jaw_gate(-7.75,base,lv(3.30,3.6,3.9),lv(4.2,5.0,6.0),lv(1.9,2.2,2.45),L+3)
    # Inner keep occupies rear-right on a low angled terrace, not a symmetric forest.
    T=[(-1.7,-1.5),(6.5,-1.5),(10.0,1.8),(8.7,6.7),(-1.7,6.7),(-3.0,3.6)]
    zt=base+lv(.45,.8,1.15);slab(T,base-.06,zt,'stone',top='floor');
    cx,cy=3.65,2.45;Z=lv(16.8,21.2,25.8);facet_tower(cx,cy,lv(7.1,7.9,8.8),lv(5.8,6.2,6.8),zt,Z,0,False,False)
    # Crowning diamond in plain sight over the tower, grows into glass lantern.
    lens_crown(cx,cy,zt+Z+.75,lv(2.45,2.95,3.65),lv(6.4,8.0,10.0))
    for k in range(lv(1,2,3)):
        q=zt+Z-2.2-k*3.5;diamond_window(cx,cy-lv(5.8,6.2,6.8)/2-.23,q,lv(1.65,1.85,2.0),lv(2.25,2.5,2.75))
    banner(cx,cy-lv(5.8,6.2,6.8)/2-.12,zt+Z*.55,2.0,lv(3.6,4.3,4.8),off=.12)
    # The main court is stepped and open, the left wing is a long roofed hall.
    hall(-6.5,2.2,lv(8.6,10.2,10.9),5.0,base,base+lv(5.2,7.2,9.3),lv(3.8,4.7,5.3),rot=PI/2,rows=1 if L==1 else 2,ww=.46,wh=1.55,ban=False)
    for k in range(3):diamond_window(-6.45,-.35+k*.10,base+lv(3.8,5.5,7.1)-k*.0,1.0,1.4) if k==0 else None
    # Asymmetrical two secondary towers; L4 has a single watch tower, L5
    # twins of unequal height & roofed bridge, L6 a new left gallery turret.
    if L==1:
        facet_tower(-10.5,5.8,3.6,3.4,base,8.0,4.3,True,False)
        facet_tower(10.8,-4.25,2.7,2.6,base,5.5,1.95,False,False)
    else:
        facet_tower(-10.5,5.7,4.25,3.9,base,lv(0,12.7,17.0),lv(0,5.0,5.6),True,False)
        facet_tower(10.8,-4.0,3.5,3.4,base,lv(0,9.25,12.4),lv(0,3.6,4.6),False,False)
        facet_tower(10.2,5.45,3.3,3.0,base,lv(0,12.6,16.7),lv(0,4.4,5.0),True,False)
        # Distinct ceremonial bridge from west wing into the tall keep.
        bw=lv(0,8.6,11.45);bridge((-8.5,3.1),(-.05,3.1),base+bw,2,1.85,.62,foot=lambda x,y:base,rise=1.45)
        box('stone',(-4.25,3.1,base+bw),(8.5,1.75,.38));gable(-4.25,3.1,8.4,1.75,base+bw+2.05,1.4,0,.12,'roof','stone')
        for q in np.linspace(-8,0,8):box('jade',(q,2.40,base+bw+.21),(.28,.28,1.75))
        if L==3:
            facet_tower(-10.6,-3.65,4.05,3.6,base,12.8,4.5,False,False)
            # A supporting roofed grand gallery creates a distinctly wider L-shaped L6 silhouette.
            hall(-10.5,.5,6.2,3.2,base+2.2,base+8.7,2.8,rot=PI/2,ww=.50,wh=1.40,butt=False)
            bridge((-10.5,-2.2),(-5.3,-2.2),base+6.4,2,1.4,.55,foot=lambda x,y:base,rise=1.15)
            for q in(-1,1):box('stone',(q*2.45,-7.1,base),(.75,1.2,7.25));pyramid(q*2.45,-7.1,1.51,1.51,base+7.25,2.0,.12,False,eave='silver')
            hall(5.0,-2.6,4.0,2.25,zt,zt+4.0,2.7,ww=.42,wh=1.05,rot=0,butt=False)
    # Distinct yard details: sorting table, a paved diamond court, and shaded brazier.
    qz=base+.04;Q=[(-3.9,-3.7),(-2.0,-5.05),(-.14,-3.7),(-2.0,-2.45)];yard(Q,qz,'jade');yard([(-3.3,-3.7),(-2.0,-4.62),(-.7,-3.7),(-2.0,-2.78)],qz+.025,'silver')
    if L>=2:
        box('stone',(-6.9,-5.2,base),(2.5,.8,.64));box('silver',(-6.9,-5.2,base+.64),(2.5,.84,.13));box('timber',(-5.4,-5.1,base),(1.1,.78,.65))
        brazier(6.6,-5.05,base,.55 if L==2 else .68,40)
    else:S.logs(-7.4,-4.8,0)

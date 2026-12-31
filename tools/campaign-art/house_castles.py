# Great castles for the campaign map, each house in a building style of its own (the plan is HOUSE_CASTLES.md).
# Level 1 is castle level 1, level 2 is castle levels 2 and 3 (and every house's seat from the start), level 3 is castle level 4 and up.
# python house_castles.py castle out-prefix [level 1..6] [snow 0|1] [ppu] [samples]  -> out.png and out-roof.png (the parts in the owner's color)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from house_kit import *
import house_kit as H
L=3
def lv(a,b,c):return (a,b,c)[L-1]
def style(stone,trim=None,floor=None):H.STYLE.update(stone=stone,trim=trim or stone,floor=floor or stone)
def metalhold():
    # House Metal: an iron citadel in a moat. Square towers strapped with iron, spiked battlements, and two stone bears at the bridge.
    style((.70,.78,.92),(.50,.55,.64),(.72,.76,.84));a,b,m=13.0,9.0,2.8;moat(rect(a+m,b+m),m)
    slab(rect(a+.6,b+.6),-.4,.9,out=1.02,top='floor');Z=.9;oz=Z+4.2;iz=Z+9.2
    ring_wall(rect(a,b),Z-.3,oz,1.1,gap=(0,),gate=3.0)
    for i in(-1,1):
        for j in(-1,1):sqtower(i*a,j*b,3.0,Z-1.2,oz+2.6,0,band='iron',win=False,spikes=True,ban=2.2 if j<0 else 0)
        sqtower(i*a,0,2.4,Z-1.2,oz+1.8,0,band='iron',win=False,spikes=True)
    for s in(-1,1):sqtower(s*3.0,-b,2.8,Z-1.2,oz+4.8,3.8,band='iron',ban=2.6,spikes=True);bear(s*3.5,-b-m-1.2,-.1,1.15)
    arch(0,-b-.3,Z,2.3,3.4,1.5,3.4,5.8,ring='iron');ramp('plank',(0,-b-m-1.0,.5),(0,-b-.8,Z+.05),2.3,.25)
    for s in(-1,1):
        for k in range(12):t=k/11;box('iron',(s*1.1,-b-1.0-m*t,Z+4.6-4.1*t),(.13,.32,.17))
    if L==1:
        hall(0,1.2,13.4,6.4,Z,Z+6.2,5.0,ww=.6,wh=1.9);sqtower(-7.6,3.6,4.2,Z,Z+11.5,5.4,ban=3,band='iron');sqtower(4.6,4.6,4.8,Z,Z+14.5,6.6,True,3.8,band='iron');return
    c,d,y0=8.8,6.0,.9;ring_wall(rect(c,d,0,y0),Z,iz,1.2,ban=(0,1))
    for i in(-1,1):
        for j in(-1,1):sqtower(i*c,y0+j*d,3.9,Z,iz+(lv(0,2.6,4.6) if j<0 else lv(0,4.4,7.6)),lv(0,4.6,5.4),fl=j>0,ban=3.6,band='iron',spikes=True)
    hall(0,y0+.6,12.2,6.0,Z,iz+1.8,5.4,ww=.6,wh=1.9);sqtower(0,y0+3.4,5.0,Z,iz+lv(0,8.0,13.5),lv(0,6.6,8.0),True,4.4,band='iron',spikes=True)
    for s in(-1,1) if L>2 else ():sqtower(s*4.5,y0-d,2.5,Z,iz+3.2,4.2,ban=2.6,band='iron')
def highmere():
    # House Crimson: a knights' castle. A huge round keep crowded by slim towers, and a jousting field with tents at the gate.
    style((1.28,.98,.74),(1.12,.80,.58),(1.05,.88,.68));P=poly(10,11.8,8.6,0,1.4);yard(P,.12);ring_wall(P,0,5.4,1.0,gap=(0,),gate=2.4,ban=(1,9))
    for k,(x,y) in enumerate(P):
        if k not in(0,1):rtower(x,y,1.35,-.1,lv(6.6,7.4,8.0)+(k%3)*lv(0,.6,1.1),rh=lv(4.2,5,5.6)+(k%2)*1.2,ban=2 if k in(2,9) else 0,fl=k in(3,8)) if L>1 or k%2==0 else None
    gatehouse(0,P[0][1]+.1,.1,.98);x,y=0,2.6
    z0=lv(9.5,12.5,15.5);drum(x,y,4.5,0,z0,rows=lv(1,2,3),batter=.14,ban=0);cone(x,y,4.3,z0+.5,lv(7,8.2,9.5));lathe('stone',x,y,[(3.9,z0),(3.9,z0+.9)],30);flag(x,y,z0+.5+lv(7,8.2,9.5)+.8,3,2.4,1.3);banner(x,y-4.55,z0-1.5,2.6,lv(4.2,5.6,6.8),off=.35)
    for a,r,q,z,rh in((-2.75,3.9,1.5,20.5,9),(-.15,4.3,1.4,17.5,8),(1.1,4.6,1.9,27.5,11.5),(2.35,4.4,1.6,23.5,10),(-1.0,5.2,1.1,11.5,6))[:lv(0,3,5)]+((( 1.9,4.4,1.7,16.5,8),) if L==1 else ()):rtower(x+r*1.1*math.cos(a),y+r*1.0*math.sin(a),q,-.1,z*lv(1,.84,1),rh=rh*lv(1,.9,1),fl=z>22,ban=2.4)
    hall(-7.3,1.2,5.6,3.4,0,5.6,3.4,rot=1.2);hall(7.4,.4,5.0,3.2,0,5.0,3.2,rot=-1.2)
    porch(11.7,.4,0)
    if L==1:tent(8.2,-8.6,1.3,3.6);tent(-7.0,-9.4,1.2,3.4);return
    # the jousting field
    F=[(3.6,-13.2),(13.6,-11.4),(12.8,-8.0),(3.6,-9.8)];F=[(4.0,-12.6),(13.4,-12.6),(13.4,-8.6),(4.0,-8.6)];yard(F,.05,'sand')
    for k in range(9):box('timber',(4.7+k*1.0,-10.6,0),(.16,.16,1.1))
    box('cloth',(8.7,-10.6,.55),(8.6,.14,.6));[tent(q,-8.0+abs(q-9)*.05,1.15,3.4) for q in(12.6,)];tent(-6.4,-10.6,1.3,3.8);tent(-9.4,-9.2,1.1,3.2)
def thornwall():
    # House Raven: narrow black keeps on a long wall, roofs like folded wings, and a rookery where the ravens nest.
    style((.34,.33,.42),(.46,.42,.50),(.42,.40,.46));a,b=14.0,5.6;P=[(-a,-b+1),(-4,-b-2.2),(4,-b-2.2),(a,-b+1),(a-1.5,b),(-a+1.5,b)];yard(P,.12);ring_wall(P,0,6.2,1.0,gap=(1,),gate=1.9,ban=(0,2))
    arch(0,-b-2.4,0,2.4,4.6,1.4,4.6,7.4);[spike(s*2.5,-b-2.4,7.2,4.2,.5) for s in(-1,1)];gable(0,-b-2.2,2.2,4.4,7.4,5.0,PI/2,.4)
    def keep_(x,y,w,d,z,h):
        box('stone',(x,y,0),(w,d,z));gable(x,y,d,w,z,h,PI/2,.45)
        for q in range(int((z-3)//3.1)):[window(x+i*w*.23,y-d/2,z-2.4-q*3.1,.36,1.7,-PI/2) for i in(-1,1)];window(x+w/2,y,z-2.4-q*3.1,.36,1.7,0)
        window(x,y-d/2,z+h*.12,.6,2.4,-PI/2)
        for i in(-1,1):
            for j in(-1,1):box('stone',(x+i*w/2,y+j*d/2,0),(.7,.7,z*.9),0,.06)
        banner(x,y-d/2,z-.8,1.0,3.4,off=.35)
    if L>1:keep_(-9.6,.4,3.6,6.4,lv(0,11,12.5),8.2)
    keep_(-4.3,1.8,4.2,6.0,lv(11.5,14.8,18.0),lv(8,9.4,10.5));keep_(8.8,.8,3.8,6.6,lv(8.6,11.5,14.0),lv(7,8,9.0));hall(2.2,2.6,9.2,4.2,0,lv(5.4,7,8.2),lv(5,5.8,6.4),ww=.42,wh=lv(1.8,2.1,2.4))
    if L==1:
        for x_,y_ in(P[0],P[3]):sqtower(x_,y_,2.2,-.1,7.6,5.6,flare=.3)
        [rook(u,v,z,.95,a) for u,v,z,a in((-4.3,-1.6,20.0,.4),(8.8,-2.9,16.2,2),(3.2,2,13.4,1),(-1.5,-3,24,3))];return
    # the rookery: an open lantern on the tallest tower
    x,y,dz=4.2,2.8,lv(0,-5.5,0);sqtower(x,y,3.6,0,24.0+dz,0,ban=3.4)
    for i in(-1,1):
        for j in(-1,1):box('stone',(x+i*1.45,y+j*1.45,24.4+dz),(.55,.55,3.4))
    box('trim',(x,y,24.2+dz),(3.6,3.6,.3));pyramid(x,y,3.4,3.4,27.8+dz,9.6+dz*.4,.55)
    for q,(u,v,z) in enumerate(((-1.2,-1.7,24.9),(.9,-1.8,24.9),(1.9,-.4,28.0),(-2.6,-2.4,31),(3.0,1.2,33),(-9.6-x,-2.9,20.9),(-4.3-x,-1.0-1.8,28.7),(8.8-x,-4.8,23.2),(5.2,-2.0,29),(-6.5,-3,33),(.6,-3.6,36))):rook(x+u,y+v,z+dz*(1 if q!=7 else .55),.95,q*1.1)
    bridge((-2.4,2.4),(2.6,2.7),lv(0,11.4,14.2),1,1.4,.7,foot=lambda x,y:12,rise=2.0) if L>2 else None
    for x_,y_ in(P[0],P[3],P[4],P[5]):sqtower(x_,y_,2.2,-.1,8.6 if y_<0 else 10.2,7.0,flare=.3)
def redwater():
    # House Frost: ranks of long pale halls, like a wall of shields, under steep slate roofs, behind a frozen moat.
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));a,b,m=13.0,7.2,2.0;moat(rect(a+m,b+m),m,water='ice');slab(rect(a+.4,b+.4),-.3,.8,out=1.02,top='floor');ring_wall(rect(a,b),.6,5.4,1.0,gap=(0,),gate=2.0)
    for k in range(17):
        x=-12+k*1.5
        if abs(x)>2.6:lathe('cloth' if k%2 else 'trim',x,-b-.62,[(.02,0)],8,False);[add(mt,[(x+r*math.cos(2*PI*i/16),-b-.62-o,3.2+r*math.sin(2*PI*i/16)) for i in range(16)],[tuple(range(16))]) for mt,r,o in(('trim',.86,.0),('cloth',.70,.05),('gold',.20,.10))]
    arch(0,-b-.3,.8,2.3,3.6,1.5,4.4,6.2);stepgable(0,-b-.2,1.4,4.2,7.0,3.4,PI/2,4);gable(0,-b-.2,1.4,4.0,7.0,3.2,PI/2,.1);ramp('plank',(0,-b-m-1.0,.5),(0,-b-.8,.85),2.3,.2)
    # five halls shoulder to shoulder, their stepped gables to the front, the middle one tallest
    for x,w,y,d,z,h in((-9.2,4.4,1.6,8.6,8.2,3.8),(9.2,4.4,1.6,8.6,8.2,3.8),(-4.7,4.6,1.4,9.8,11.8,4.4),(4.7,4.6,1.4,9.8,11.8,4.4),(0,5.0,1.0,10.6,16.0,5.4))[0 if L>1 else 2:]:
        z=round(z*lv(.62,.82,1)/3)*3+.4 if L<3 else z
        box('stone',(x,y,.8),(w,d,z));gable(x,y,d,w,z+.8,h,PI/2,.1);stepgable(x,y,d+.3,w,z+.8,h,PI/2,5);f=y-d/2
        for q in np.arange(2.6,z-1.4,3.0):[window(x+k*w*.24,f,q,.50,2.0,-PI/2) for k in(-1,0,1)]
        window(x,f-.28,z+1.0,.8,h*.62,-PI/2)
        if x>0:[window(x+w/2,y+k*2.4,z-2.2,.46,1.9,0) for k in(-1,0,1)]
    for x,y,r,z in((-12.6,-6.8,1.6,8.4),(12.6,-6.8,1.6,8.4),(-12.0,6.2,1.9,lv(9,12,17)),(11.8,6.2,1.9,lv(9,12,14.5))):rtower(x,y,r,.4,z,rh=r*4.2,ban=2.4 if y<0 else 3,fl=y>0)
    if L>1:rtower(2.6,6.4,2.1,.8,lv(0,21.5,27.5),rh=9.5,fl=True,ban=3.4)
    for k in range(26):x=-12.4+k*1.0;add('ice',[(x-.16,-b-.72,5.0),(x+.16,-b-.72,5.0),(x,-b-.70,5.0-.6-.5*abs(math.sin(k*2.3)))],[(0,2,1)])
def kingsrest():
    # House Thorn: a timber hold for archers, on an old stone foot inside a living wall of briars. High galleries joined by bridges.
    style((.98,.94,.78),(.80,.74,.56),(.80,.74,.56));P=poly(14,13.8,9.8,0,0);hedge(P,2.1,1.05,gap=(0,),gate=2.0);S=poly(12,9.6,6.6,0,1.0);slab(S,-.1,3.6,out=1.06,top='grass')
    for k in(1,2,4,9,11):x,y=S[k];ivy(x*1.02,(y-1)*1.03+1,0,3.2,3.0,math.atan2(y-1,x),k,14)
    # the antler gate
    for s in(-1,1):
        x=s*2.1;lathe('log',x,-9.6,[(.42,0),(.36,4.6)],9)
        for (u,h,r) in((1.5,3.6,.26),):horn('bone',x,-9.6,4.5,s*u,0,h,r,.75)
        for z,u,h in((5.2,1.6,1.4),(6.2,2.1,1.3),(7.2,1.4,1.3)):horn('bone',x+s*.6*(z-4.5)/1.6,-9.6,z,s*u*.6,-.2,h,.15,.6)
    box('beam',(0,-9.6,4.1),(4.8,.5,.5));banner(0,-9.7,4.1,1.3,1.6);stairs([(0,-8.6,0),(0,-5.2,3.6)],2.4)
    longhouse(0,1.6,lv(8.6,10,11.0),6.2,3.6,lv(7.6,8.6,9.4),4.8,tier=L>1,horns=False,wins=5)
    def loft(x,y,z,w=3.2,rh=5.6,f=False):
        for i in(-1,1):
            for j in(-1,1):lathe('log',x+i*w*.42,y+j*w*.42,[(.30,0),(.26,z)],7)
        for q in np.arange(2.5,z-1,3.2):box('beam',(x,y,q),(w*1.0,w*1.0,.25))
        box('timber',(x,y,0),(w*.72,w*.72,z));box('beam',(x,y,z-.2),(w*1.5,w*1.5,.35));box('timber',(x,y,z+.1),(w*1.35,w*1.35,1.3));box('beam',(x,y,z+1.3),(w*1.42,w*1.42,.2))
        for i in(-1,1):
            for j in(-1,1):box('beam',(x+i*w*.6,y+j*w*.6,z+1.4),(.26,.26,1.9))
        window(x,y-w*.36,z+1.3,.9,1.4,-PI/2);box('timber',(x,y,z+1.4),(w*.7,w*.7,1.9));pyramid(x,y,w*1.35,w*1.35,z+3.3,rh,.45,eave='beam')
        window(x,y-w*.36-.02,z-3,.5,1.4,-PI/2);window(x+w*.36,y,z-3,.5,1.4,0)
        if f:flag(x,y,z+3.3+rh+.3)
    loft(-9.2,-3.4,lv(6.2,7.6,8.5));loft(9.4,-2.6,lv(6.8,8.6,10.0))
    if L==1:loft(0,5.8,12.5,3.4,6.2,True);return
    loft(-7.2,6.0,lv(0,12.5,16.5),3.4,6.6,True);loft(7.6,6.2,lv(0,11.5,14.0))
    if L>2:loft(1.4,4.6,20.5,3.8,8.0,True)
    def rope(p,q,z0,z1):
        p=np.array(p,float);q=np.array(q,float);LL=np.linalg.norm(q-p);a=math.atan2(*(q-p)[::-1]);n=int(LL/.5)
        for k in range(n):t=(k+.5)/n;m=p+(q-p)*t;z=z0+(z1-z0)*t-1.1*math.sin(t*PI);box('plank',(m[0],m[1],z),(.40,1.1,.14),a);[box('beam',(m[0]-math.sin(a)*s*.55,m[1]+math.cos(a)*s*.55,z+.75),(.52,.10,.10),a) for s in(-1,1)]
    rope((-8.6,-1.6),(-7.4,4.0),lv(0,8.4,9.4),lv(0,12.8,16.4));rope((8.0,4.0),(9.2,-.8),lv(0,12,14.4),lv(0,9.4,10.8))
    if L>2:rope((-5.0,6.0),(-1.0,5.0),16.8,20.4);rope((3.6,4.8),(5.6,5.8),20.2,15)
    tent(-4.6,-6.6,.9,2.6)
def windmere():
    # House Sun: golden domes on rising terraces, honey stone, and a great sun over the stair.
    style((1.42,1.12,.68),(1.5,1.22,.80),(1.35,1.1,.72));slab(rect(13.6,9.2),-.2,2.6,out=1.03,top='floor');slab(rect(10.4,6.6,0,1.4),2.4,6.4,out=1.03,top='floor');slab(rect(7.0,4.8,0,2.2),6.2,10.4,out=1.03,top='floor') if L>1 else None
    for a,b,y,z in((13.5,9.1,0,2.6),(10.3,6.5,1.4,6.4),(6.9,4.7,2.2,10.4))[:lv(2,3,3)]:
        for s in(-1,1):arcade((a-.3,y-b+.4),(a-.3,y+b),z,3.03,int(b*1.0)) if s>0 else None
        for q in((-a,-3.0),(3.0,a)):arcade((q[0],y-b+.4),(q[1],y-b+.4),z,3.0 if z<10 else 2.8,max(2,int((q[1]-q[0])/1.9)))
    stairs([(0,-11.6,0),(0,-8.4,2.6)],4.6);stairs([(0,-7.6,2.6),(0,-4.4,6.4)],3.8);stairs([(0,-4.2,6.4),(0,-1.8,10.4)],3.2) if L>1 else None
    for s in(-1,1):
        for y,z in((-11.0,.4),(-7.6,3.0),(-4.2,6.8)):brazier(s*(3.1 if y<-10 else 2.6),y,z,.6)
        for x,y,z0,z,r in((13.0,-8.6,0,lv(6.4,7.6,8.6),1.7),(12.8,8.4,0,lv(8,10,12.0),1.8),(9.8,-4.6,2,11.8,1.35),(9.9,7.2,2,17.0,1.6))[:L+1]:
            lathe('stone',s*x,y,[(r*1.12,z0-.1),(r,z0+1.2),(r*.96,z-1),(r*1.15,z-.4),(r*1.15,z)],26);[window(s*x+r*.98*math.cos(a),y+r*.98*math.sin(a),z-2.8,.42,1.5,a) for a in LIT];dome(s*x,y,r*1.05,z+.2,r*1.35,8,onion=.12)
        banner(s*4.4,-2.75,12.6,1.2,3.6,off=.3) if L>1 else None
    if L==1:
        lathe('stone',0,2.4,[(3.9,6.2),(3.9,9.6),(4.15,9.8),(4.15,10.1)],34);[window(3.9*math.cos(a),2.4+3.9*math.sin(a),6.9,.55,2.1,a) for a in np.linspace(-PI,.3,13)];dome(0,2.4,3.8,10.2,4.4,14);window(0,-1.55,6.5,1.4,2.8,-PI/2,'ember');disc('gild',0,-1.75,11.4,.9,rays=14,rm='gild');return
    lathe('stone',0,2.6,[(4.9,10.2),(4.9,14.6),(5.2,14.9),(5.2,15.3)],36);[window(4.9*math.cos(a),2.6+4.9*math.sin(a),11.2,.62,2.6,a) for a in np.linspace(-PI,.3,15)];dome(0,2.6,4.8,15.4,lv(0,5.0,5.6),16,lantern=lv(0,0,1.0))
    for a in(-2.5,-.6,.7,2.4)[:lv(0,2,4)]:x,y=5.9*math.cos(a),2.6+4.6*math.sin(a);lathe('stone',x,y,[(1.0,10),(1.0,14.6)],18);dome(x,y,1.1,14.6,1.4,8,onion=.12)
    box('stone',(0,-2.2,10.2),(4.6,1.0,5.6));window(0,-2.72,10.5,1.7,3.6,-PI/2,'ember');disc('gild',0,-2.85,16.6,1.25,rays=16,rm='gild');disc('gold',0,-2.9,16.6,.8)
def gullwatch():
    # House Dragon: one long back of ridged roofs curling up to a horned tower with a fire on top, and a gate with teeth.
    style((1.05,.66,.60),(.80,.46,.42),(.80,.60,.54));P=poly(11,13.0,9.2,0,.4);yard(P,.12);ring_wall(P,0,5.0,1.0,gap=(0,),gate=2.2)
    for k,(x,y) in enumerate(P):
        if k>1:lathe('stone',x,y,[(1.5,-.1),(1.2,2),(1.15,6.6),(1.4,7.2)],18);[horn('bronze',x+1.1*math.cos(a),y+1.1*math.sin(a),7.1,.7*math.cos(a),.7*math.sin(a),1.9,.22,.8) for a in np.linspace(0,2*PI,7)[:-1]]
    y=P[0][1];arch(0,y,0,3.2,4.6,2.2,5.6,7.2,ring='bronze',tooth=9);[ball('ember',s*1.6,y-1.15,6.1,.34,.14,.30) for s in(-1,1)];[horn('bronze',s*2.4,y,7.0,s*1.6,.6,4.6,.5,.9) for s in(-1,1)]
    for k in range(7):t=(k-3)*.7;horn('bronze',t,y-.4,7.1,0,-.3,1.2+.5*(3-abs(k-3))*.5,.2,.5)
    # the back: halls along a curve, each a little higher, spines on every ridge
    A=[(-6.4,-3.6),(-9.2,.4),(-6.6,5.2),(-.6,6.8),(5.4,5.2)];Zs=(5.0,7.4,10.0,12.8,15.6)
    A2=[(-3.2,-4.6)]+A+[(8.2,1.0)]
    for k,(p,q) in enumerate(list(zip(A2,A2[1:]))[:lv(3,5,6)]):
        p=np.array(p);q=np.array(q);c=(p+q)/2;LL=np.linalg.norm(q-p)+1.0;r=math.atan2(*(q-p)[::-1]);z=4.4+k*2.3;d=4.2;hall(c[0],c[1],LL,d,0,z,4.2,rot=r,butt=False,ww=.44,wh=1.7);hall(c[0],c[1],LL,d,0,z,4.2,rot=r+PI,butt=False,ww=.44,wh=1.7) if k in(2,3,4) else None
        for t in np.linspace(.1,.9,5):m=p+(q-p)*t;add('bronze',[(m[0]-.55*math.cos(r),m[1]-.55*math.sin(r),z+4.0),(m[0]+.55*math.cos(r),m[1]+.55*math.sin(r),z+4.0),(m[0]-.35*math.cos(r),m[1]-.35*math.sin(r),z+5.9),(m[0]+.10*math.sin(r),m[1]-.10*math.cos(r),z+4.0)],[(0,1,2),(1,3,2),(3,0,2)])
    # the head: a horned tower
    x,y,T=8.0,-1.2,lv(11.6,16.6,21.6);lathe('stone',x,y,[(3.5,-.1),(3.0,3),(2.6,T*.55),(2.6,T-2.6),(3.4,T-1),(3.4,T)],32);crenels(x,y,3.4,T,16,.7,.34)
    for z in(5,8.4,11.8,15.2)[:lv(1,3,4)]:[window(x+2.75*math.cos(a),y+2.75*math.sin(a),z,.5,1.7,a) for a in LIT]
    [horn('bronze',x+3.1*math.cos(a),y+3.1*math.sin(a),T-.6,1.7*math.cos(a),1.7*math.sin(a),lv(4.6,6,7.2),.55,1.0) for a in np.linspace(.4,2*PI+.4,7)[:-1]];lathe('bronze',x,y,[(1.0,T),(.8,T+1.2),(2.2,T+2.6),(2.4,T+3.1)],20);flames(x,y,T+2.8,lv(1.2,1.6,2.0));lamp((x-1.5,y-3.2,T+5),lv(400,650,900),(1,.5,.18));banner(x,y-2.65,T-3,2.0,lv(3.4,4.4,5.2),off=.4)
    x,y=-9.4,5.4;L>1 and rtower(x,y,1.5,-.1,lv(0,13.5,17),rh=8,fl=True,ban=2.4)
def elderwood():
    # House Moon: a white crescent of arches round a still pool, silver domes, and slim towers at its two tips.
    style((1.40,1.48,1.78),(1.25,1.36,1.70),(1.1,1.18,1.42));n=11;cx,cy=0,.2;R=[(cx+12.2*math.cos(a),cy+8.6*math.sin(a)) for a in np.linspace(-.62,PI+.62,n)];yard(poly(28,13.4,9.8),.05);pool(0,-1.4,6.4,4.3)
    for p,q in zip(R,R[1:]):
        c=((p[0]+q[0])/2,(p[1]+q[1])/2);k=1-3.0/12;arcade((q[0]*.78,(q[1]-cy)*.74+cy),(p[0]*.78,(p[1]-cy)*.74+cy),0,4.6,2)
        L_=math.dist(p,q);r=math.atan2(q[1]-p[1],q[0]-p[0]);m=(c[0]*.90,(c[1]-cy)*.88+cy);box('stone',(m[0],m[1],0),(L_*.98,2.6,7.8),r);[window(m[0]+math.sin(r)*s*1.32+math.cos(r)*u,m[1]-math.cos(r)*s*1.32+math.sin(r)*u,5.3,.5,1.7,r-s*PI/2) for s in(-1,1) for u in(-1.1,1.1)];gable(m[0],m[1],L_*1.06,2.8,7.8,1.9,r,.35)
    for k in range(1,n-1,2) if L>1 else ():x,y=R[k];x*=.92;y=(y-cy)*.92+cy;lathe('stone',x,y,[(1.75,-.1),(1.6,1),(1.6,10.2),(1.9,10.6),(1.9,11)],24);[window(x+1.6*math.cos(a),y+1.6*math.sin(a),7.6,.42,1.7,a) for a in LIT];dome(x,y,1.75,11.1,2.0,10,fin='silver',onion=.05)
    for s,k in((1,0),(-1,n-1)):
        (x,y),d=R[k],lv(-7.5,-3.5,0);lathe('stone',x,y,[(1.7,-.1),(1.3,2.2),(1.1,17+d),(1.6,17.8+d),(1.6,18.6+d)],24);crenels(x,y,1.6,18.6+d,10,.4,.2);lathe('stone',x,y,[(.95,18.6+d),(.9,22.4+d)],18);[window(x+.92*math.cos(a),y+.92*math.sin(a),19.4+d,.4,1.8,a) for a in LIT];lathe('roof',x,y,[(1.35,22.2+d),(1.0,23.2+d),(.45,25.2+d),(.03,28+d)],20,False);crescent(x,y,28.7+d,.8,'silver');[window(x+1.2*math.cos(a),y+1.2*math.sin(a),z,.36,1.4,a) for z in(6,10,14)[:L] for a in(-1.57,-.3)];banner(x,y-1.25,16.4+d,1.2,4.2,off=.2)
    x,y,d=0,7.6,lv(-4.6,-2.4,0);lathe('stone',x,y,[(5.0,-.1),(4.6,1.2),(4.6,13.4+d),(4.9,13.8+d),(4.9,14.2+d)],36);[window(x+4.6*math.cos(a),y+4.6*math.sin(a),z,.6,h,a) for z,h in((3.0,3.0),(9.6+d,2.4))[:lv(1,2,2)] for a in np.linspace(-PI,.2,13)];dome(x,y,4.7,14.3+d,5.2,16,fin='silver',lantern=lv(0,.95,.95));crescent(x,y,lv(16.9,23.0,25.4),1.5,'silver')
    for a in(-2.6,-.55) if L>2 else ():rtower(x+5.6*math.cos(a),y+3.6*math.sin(a),1.2,-.1,18,rh=6.4,ban=0)
def southwatch():
    # House Wolf: longhouses behind a stockade of sharpened logs, carved gables, and the king's hall over them all.
    style((.98,.88,.72),(.8,.7,.55),(.72,.62,.46));P=poly(12,14.0,9.8);slab(poly(12,13.4,9.2),-.1,.7,'earth',1.09,'earth');palisade(P,0,3.8,gap=(0,),gate=2.0)
    for s in(-1,1):
        lathe('log',s*2.3,-9.6,[(.55,0),(.48,6.8)],10);horn('bone',s*2.3,-9.6,6.6,s*1.0,-.6,2.2,.34,.9);ball('timber',s*2.3,-9.9,6.6,.62,.9,.7);[horn('timber',s*2.3+i*.35,-9.5,7.1,0,.1,.9,.2,.4) for i in(-1,1)]
    box('beam',(0,-9.6,4.6),(5.2,.7,.7));banner(0,-9.9,4.6,1.7,2.0);[lathe('cloth',s*3.8,-10.0,[(.02,1)],6,False) for s in(-1,1)]
    slab(rect(9.6,4.6,.2,3.4),.4,3.4,out=1.05,top='floor');stairs([(0,-3.6,.7),(0,-1.2,3.4)],3.0);longhouse(.2,3.4,lv(13,16,17.6),lv(6.4,7.2,7.4),3.4,lv(7.2,8.2,8.8),lv(5.6,6.4,6.6),tier=L>1,wins=lv(5,6,7))
    longhouse(-9.0,-3.4,5.0,3.0,.7,3.2,3.2,rot=PI/2);longhouse(9.2,-3.6,5.0,3.0,.7,3.2,3.2,rot=PI/2);L>1 and [longhouse(-4.8,-5.6,3.6,2.4,.7,2.5,2.4),longhouse(5.0,-5.8,3.6,2.4,.7,2.5,2.4)]
    def watch(x,y,z,f=0):
        for i in(-1,1):
            for j in(-1,1):lathe('log',x+i*1.25,y+j*1.25,[(.34,0),(.28,z+3.2)],8)
        for q in np.arange(2,z-1,2.6):[box('beam',(x,y+j*1.25,q),(2.9,.22,.26)) for j in(-1,1)];[box('beam',(x+i*1.25,y,q),(.22,2.9,.26)) for i in(-1,1)]
        box('beam',(x,y,z),(3.8,3.8,.35));palisade(rect(1.75,1.75,x,y),z+.2,1.1);pyramid(x,y,3.4,3.4,z+3.3,3.8,.5,eave='beam',fin=False);horn('bone',x,y,z+6.6,.5,-.3,1.5,.2,.8)
        if f:flag(x,y,z+7)
    watch(-12.0,4.6,lv(7.5,10.5,12.5),1);L>1 and watch(12.2,4.4,lv(0,8.5,10.0));L>2 and sqtower(6.4,6.6,4.0,0,19.5,6.4,True,3.8);porch(13.6,0,0,'timber')
    # the bonfire
    for k in range(7):a=k*.9;horn('log',.2+1.0*math.cos(a),-5.6+1.0*math.sin(a),.7,-.9*math.cos(a),-.9*math.sin(a),1.9,.18,.5)
    flames(.2,-5.6,.9,.8);lamp((.2,-6.4,3.2),260)
def crowfield():
    # House Crown: a royal palace, the same on both sides, round a court with a fountain, and a golden crown on its great tower.
    style((1.36,1.32,1.34),(1.45,1.42,1.45),(1.3,1.22,1.12));a,b=13.0,8.8;slab(rect(a+.4,b+.4),-.2,.6,out=1.02,top='floor');M=((1,0),(.86,.55),(.80,.78),(.30,1),(.02,1.02))
    def wing(x,y,w,d,z,h):
        box('stone',(x,y,.4),(w,d,z));box('trim',(x,y,z+.2),(w+.5,d+.5,.35));pyramid(x,y,w,d,z+.7,h,.25,False,prof=M);n=max(2,int(w/1.55));m=max(2,int(d/1.55))
        for q in np.arange(1.6,z-1.6,3.1):
            for k in range(n):window(x+((k+.5)/n-.5)*w*.95,y-d/2,q,.58,1.9,-PI/2)
            for k in range(m):window(x+w/2,y+((k+.5)/m-.5)*d*.95,q,.58,1.9,0)
        for k in range(n):
            if k%2==0:u=x+((k+.5)/n-.5)*w*.86;box('trim',(u,y-d/2-.05,z+.9),(.9,.5,1.5));window(u,y-d/2-.32,z+1.1,.44,1.1,-PI/2)
    wing(0,5.8,21,5.2,lv(5.3,8.4,8.4),3.6);[wing(s*10.4,-.6,4.6,11.0,lv(0,7.2,7.2),3.2) for s in(-1,1) if L>1];L==1 and ring_wall(rect(12.6,8.6),.4,4.2,.9,gap=(0,),gate=3);porch(12.9,0,.4)
    for s in(-1,1):
        for y,z in((-7.4,lv(6.2,9.2,10.6)),(6.6,lv(9.4,11.4,13.2))):sqtower(s*11.6,y,3.6,.2,z,lv(5,6.2,7.4),True,3.2,head=False,flare=.35)
        rtower(s*4.2,-b,1.3,.2,8.8,rh=5.4,ban=2.4,fl=True);box('stone',(s*6.6,-b,.4),(4.6,.8,3.2))
        for k in range(5):lathe('gold',s*(4.9+k*.85),-b,[(.10,3.5),(.10,4.4),(.02,5.0)],5,False)
        for u,v in((3.6,-.8),(3.6,-4.8)):slab(rect(1.5,1.3,s*u,v),.5,.85,'grass');ball('ivy',s*u,v,1.25,.5)
        L>1 and lion(s*2.3,-b-1.6,-.1,.75,'gold')
    arch(0,-b-.1,.6,2.8,4.4,1.6,6.0,7.2);box('trim',(0,-b-.1,7.6),(6.6,2.0,.4));disc('gold',0,-b-1.0,6.7,.62)
    pool(0,-2.8,1.9,1.5,.5);lathe('trim',0,-2.8,[(.5,.6),(.2,1.0),(.2,1.9),(.9,2.2),(.95,2.4)],14);lathe('foam',0,-2.8,[(.25,2.3),(.18,3.4),(.45,3.7),(.02,3.9)],8,False)
    if L<3:sqtower(0,5.0,6.0,.2,lv(11.5,16,0),lv(7.5,9.5,0),True,lv(3.6,4.6,0),head=False);return
    sqtower(0,5.0,6.4,.2,17.8,0,ban=5.0);lathe('stone',0,5.0,[(2.9,17.8),(2.7,23.2),(3.1,23.7),(3.1,24.2)],28);[window(2.75*math.cos(q),5+2.75*math.sin(q),19.2,.6,2.7,q) for q in np.linspace(-PI,.2,9)];crowntop(0,5.0,24.2,2.9)
    [rtower(i*3.2,5+j*3.2,.9,17,21.6,rh=4.0,levels=[]) for i in(-1,1) for j in(-1,1)]
def stonehold():
    # House Stone: ring inside ring of low, thick, round towers. Nothing here falls over. Two lions guard the way in.
    style((1.34,1.30,1.24),(1.18,1.14,1.05),(1.15,1.1,1.0));P=poly(8,12.0,8.8,0,.3);slab(poly(8,12.9,9.6,0,.3),-.2,1.4,out=1.07,top='floor');H8=lv(6.8,7.8,8.6);ring_wall(P,1.2,lv(5,6,6.6),1.8,gap=(0,),gate=2.3)
    for k,(x,y) in enumerate(P):drum(x,y,2.35 if k>1 else 2.0,1.0,H8,rows=1,ban=2.4 if k in(0,1,2,7) else 0);[lathe('roof',x,y,[(1.7,H8),(1.6,H8+.7),(1.0,H8+1.6),(.03,H8+2.2)],24,False)] if k%2 else None
    y=P[0][1];arch(0,y-.4,1.3,2.8,3.8,2.2,5.0,7.0);ramp('floor',(0,y-4.4,0),(0,y-1.4,1.4),3.4);[lion(s*3.2,y-3.2,-.1,1.25) for s in(-1,1)]
    if L==1:drum(0,1.4,4.6,1.2,11.5,rows=2,batter=.16,ban=4.2);dome(0,1.4,4.2,11.6,3.4,14);flag(0,1.4,16.2,2.6,2.2,1.2);return
    Q=poly(6,6.9,5.0,0,1.4);slab(poly(6,7.4,5.5,0,1.4),1.2,4.4,out=1.06,top='floor');ring_wall(Q,4.2,lv(0,9.4,11.2),1.5,ban=(0,1,5))
    for k,(x,y) in enumerate(Q):zz=lv(0,11.6,14.0+(k in(3,4))*2.2);drum(x,y,1.9,4.0,zz,rows=lv(0,1,2),batter=.16);dome(x,y,1.75,zz+.2,1.7,8)
    d=lv(0,-4.2,0)
    drum(0,1.6,4.1,4.4,20.0+d,rows=3,batter=.12,ban=5.0);lathe('stone',0,1.6,[(3.4,20+d),(3.4,22.4+d),(3.7,22.6+d)],30);[window(3.4*math.cos(a),1.6+3.4*math.sin(a),20.7+d,.5,1.3,a) for a in np.linspace(-PI,.3,11)];dome(0,1.6,3.6,22.8+d,3.0,14,lantern=.8);flag(0,1.6,28.0+d,2.8,2.4,1.3)
def charhold():
    # House Char: black walls round a burning forge. Melted iron runs through the court, and every tower ends in a blade.
    style((.24,.22,.25),(.36,.30,.31),(.30,.26,.27));P=poly(9,13.0,9.2,0,.2);yard(P,.12);ring_wall(P,0,6.4,1.1,gap=(0,),gate=2.2,ban=(1,8))
    for k,(x,y) in enumerate(P):
        if k>1:sqtower(x,y,2.5,-.1,lv(7,8.4,9.2)+(k%2)*lv(0,1,1.6),lv(5.6,7.2,8.6),flare=.25,spikes=L>1,ban=2.2 if k in(2,8) else 0) if L>1 or k%2==0 else None
    for p,q in zip(P,P[1:]+P[:1]):[spike(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,6.6,1.9,.22,'iron') for t in np.linspace(.16,.84,5)]
    y=P[0][1];arch(0,y,0,2.8,4.8,1.8,5.0,8.0,ring='iron');[spike(s*2.7,y,0,lv(11,13.5,16),1.0) for s in(-1,1)];disc('ember',0,y-.95,6.7,.78,rays=14,rm='bronze')
    for p,q in(((-1.4,-1.0),(-4.8,-4.4)),((-4.8,-4.4),(-10.6,-4.2)),((1.6,-1.0),(5.0,-4.6)),((5.0,-4.6),(10.6,-3.8)),((-.0,-1.0),(-.0,-7.6))):
        p=np.array(p);q=np.array(q);c=(p+q)/2;LL=np.linalg.norm(q-p);r=math.atan2(*(q-p)[::-1]);box('lava',(c[0],c[1],.1),(LL+.5,.62,.12),r);[box('stone',(c[0]-math.sin(r)*s*.5,c[1]+math.cos(r)*s*.5,.1),(LL,.28,.42),r) for s in(-1,1)]
    lamp((0,-4,1.5),200,(1,.35,.1));x,y=0,3.2;W=lv(10,13,15);box('stone',(x,y,0),(8.6,6.6,W));gable(x,y,6.6,8.6,W,7.4,PI/2,.4)
    for i in(-1,1):
        for j in(-1,1):spike(x+i*4.5,y+j*3.5,0,W+(12 if j>0 else 8),1.35)
    for q in(2.0,8.2)[:lv(1,2,2)]:[window(x+k*2.0,y-3.3,q,.85,min(4.2,W-q-.8),-PI/2,'ember') for k in(-1,0,1)];[window(x+4.3,y+k*1.9,q,.7,min(3.6,W-q-.8),0,'ember') for k in(-1,1)]
    disc('ember',x,y-3.5,W+2.2,1.35,rays=18,rm='bronze')
    if L>1:sqtower(x,y+1.2,4.2,W,lv(0,20,26),lv(0,10,12.5),True,4.4,flare=.25,spikes=True)
    for u,v,z in((-7.4,3.8,lv(9.5,12,13.5)),(7.2,4.6,lv(0,13.5,15.5)),(-8.0,-.4,10.5))[:L]:lathe('stone',u,v,[(1.6,0),(1.15,4),(.95,z-1),(1.15,z-.5),(1.15,z)],16);lathe('ember',u,v,[(.9,z+.02),(.02,z+.25)],12,False);lathe('iron',u,v,[(1.0,z*.6),(1.12,z*.6),(1.12,z*.6+.5),(1.0,z*.6+.5)],16,False);lamp((u,v-.8,z+1.2),80,(1,.4,.12))
    hall(8.2,-.8,5.4,3.6,0,5.4,4.6,rot=-1.2)
def ashenhold():
    # House Ashborne: a shadow keep. Blank outer walls that show nothing, and behind them thin towers, flying arches and few lights.
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));P=poly(7,11.6,9.4,0,.6);yard(P,.12);n=7
    for k in range(n):
        p,q=P[k],P[(k+1)%n]
        if k==0:continue
        wall(p,q,0,8.2,1.3,slits=False);m=((p[0]+q[0])/2,(p[1]+q[1])/2);r=math.atan2(q[1]-p[1],q[0]-p[0]);[box('stone',(p[0]+(q[0]-p[0])*t+math.sin(r)*.9,p[1]+(q[1]-p[1])*t-math.cos(r)*.9,-.1),(.7,1.1,7.4),r,.12) for t in(.25,.5,.75)]
    for k in range(1,n):x,y=P[k];lathe('stone',x,y,[(1.5,-.1),(1.2,2),(1.15,10.4),(1.35,10.8)],8);cone(x,y,1.25,10.8,5.6,8)
    p,q=P[0],P[1];wall(p,(-1.6,p[1]),0,8.2,1.3,slits=False);wall((1.6,p[1]),q,0,8.2,1.3,slits=False);arch(0,p[1]-.2,0,1.6,5.2,1.8,4.0,9.4,glow=False);add('black',[(-.8,p[1]+.6,0),(.8,p[1]+.6,0),(.8,p[1]+.6,5.2),(-.8,p[1]+.6,5.2)],[(0,1,2,3)]);gable(0,p[1]-.2,1.8,4.0,9.4,4.6,PI/2,.3)
    # the nave with its flying arches
    x,y,W=-.6,2.4,lv(11,14,16.5);box('stone',(x,y,0),(5.4,10.0,W));gable(x,y,10.0,5.4,W,lv(7,8,8.6),PI/2,.4)
    for k in(-1,1):window(x+k*1.3,y-5,3.0,.62,lv(5,6.5,7.5),-PI/2)
    window(x,y-5,W-4.1,1.3,5.6,-PI/2);lathe('gold',x,y-5.05,[(.02,20)],6,False)
    for s in(-1,1):
        for k in(-1,0,1):fly((x+s*6.0,y+k*3.2),(x+s*2.7,y+k*3.2),lv(5.5,7.2,8.5),W-3) if L>1 or k else None
        for k in(-1.5,-.5,.5,1.5):window(x+s*2.7,y+k*2.2,8.6,.5,4.4,0 if s>0 else PI) if k in(-1.5,.5) else None
    for u,v,r,z,hh in((-3.7,-3.0,1.15,23.5,10.5),(3.0,6.4,1.6,29.5,13.0),(2.5,-2.6,.95,19.0,9.0),(-4.4,6.8,1.25,25,10.5),(6.6,3.2,1.1,16,8),(-8.0,2.0,1.0,14,7.5))[:lv(2,4,6)]:
        z*=lv(.66,.82,1)
        lathe('stone',u,v,[(r*1.35,-.1),(r*1.05,3),(r*.95,z-1.2),(r*1.25,z-.5),(r*1.25,z)],8);cone(u,v,r*1.1,z,hh*lv(.8,.9,1),8);[window(u+r*.95*math.cos(a),v+r*.95*math.sin(a),z-3.4,.30,1.9,a) for a in(-1.57,-.4)]
    flag(3.0,6.4,29.5*lv(.66,.82,1)+13*lv(.8,.9,1)+.7,2.8,2.4,1.2);banner(-3.7,-4.1,lv(12.5,16,20),1.2,lv(3.6,4.6,5.4),off=.25)
def coldwater():
    # House Vein: a mining castle. Blue slate walls under copper roofs, a great wheel over the shaft, and blue crystal from below.
    style((.60,.78,1.08),(.52,.66,.90),(.62,.72,.88));P=rect(12.6,8.8);P=[(-12.6,-8.8),(12.6,-8.8),(12.6,5.0),(8.4,8.8),(-12.6,8.8)];yard(P,.12);ring_wall(P,0,5.4,1.1,gap=(0,),gate=2.4,ban=(1,))
    for x,y in(P[0],P[1],P[2],P[4]):drum(x,y,1.75,-.1,8.0,rows=1,batter=.2,ban=2.2 if y<0 else 0);dome(x,y,1.7,8.1,1.9,8,fin='copper')
    gatehouse(0,-8.7,.1,.92)
    # the donjon with a copper dome
    x,y,d=4.6,3.0,lv(0,-4.6,0)
    if L==1:sqtower(x,y,7.0,0,10.4,0,ban=3.4,b=5.8);[box('copper',(x,y,z),(7.4,6.2,.4)) for z in(3.6,)];dome(x,y,2.7,10.5,2.6,10,fin='copper')
    else:
     box('stone',(x,y,0),(8.4,6.6,lv(0,12,14)));[box('copper',(x,y,z),(8.7,6.9,.4)) for z in(4.6,9.4)];sqtower(x,y,7.4,6,18.2+d,0,ban=0);[window(x+k*1.8,y-3.3,z,.62,2.2,-PI/2) for k in(-1.5,-.5,.5,1.5) for z in(1.8,6.2,10.6)[:L]];[window(x+4.2,y+k*1.8,z,.62,2.2,0) for k in(-1,0,1) for z in(1.8,6.2)]
     lathe('stone',x,y,[(3.5,18+d),(3.3,21.2+d),(3.7,21.6+d)],28);[window(x+3.35*math.cos(a),y+3.35*math.sin(a),18.9+d,.5,1.7,a) for a in np.linspace(-PI,.3,10)];dome(x,y,3.6,21.7+d,4.4,14,fin='copper',lantern=lv(0,0,.9));L>2 and (crystal(x,y,29.2,1.9,6),lamp((x,y-1.5,30),200,(.3,.6,1)));banner(x,y-3.75,17.0+d,2.0,5.2,off=.3)
     for i in(-1,1):rtower(x+i*4.3,y-3.4,1.2,-.1,16.4+d,rh=5.6,ban=0)
    # the shaft, its wheel and the hoist house
    X,Y=-6.6,1.6;lathe('stone',X,Y-1.8,[(2.5,0),(2.5,.9),(2.1,.9),(2.0,.3)],20,False);yard(poly(20,2.05,2.05,X,Y-1.8),.32,'black');L>1 and crystal(X+.9,Y-3.9,.1,1.3);crystal(X-2.9,Y-2.2,.1,1.6);lamp((X,Y-3,1.6),90,(.3,.6,1))
    for s in(-1,1):
        for q in(-1,1):
            a=np.array([X+s*2.5,Y-1.8+q*1.6,0]);b=np.array([X+s*.7,Y-1.8+q*.6,13.2])
            for t in np.linspace(0,1,24):m=a+(b-a)*t;box('beam',tuple(m),(.46,.46,.62))
    for z in(3.8,7.6,11.0):w=2*(2.5-1.8*z/13.2);[box('beam',(X,Y-1.8+q*(1.6-z*.075),z),(w+.5,.32,.36)) for q in(-1,1)]
    wheel(X,Y-2.7,14.0,2.9,'copper',0);wheel(X,Y-.9,14.0,2.9,'copper',0);[box('iron',(X+k,Y-1.8,.5),(.10,.10,13)) for k in(-.4,.4)]
    hall(X-.2,Y+4.6,8.0,4.0,0,7.4,4.2);lathe('stone',X-4.6,Y+3.6,[(1.2,0),(.9,4),(.8,13),(1.0,13.4),(1.0,14)],14);lathe('ember',X-4.6,Y+3.6,[(.75,14),(.02,14.2)],10,False)
    # rails and carts to the gate
    A=np.array([X+2.2,Y-3.0]);B=np.array([.2,-6.6]);r=math.atan2(*(B-A)[::-1])
    for k in range(14):m=A+(B-A)*(k+.5)/14;box('beam',(m[0],m[1],.12),(.2,1.3,.12),r)
    for s in(-1,1):m=(A+B)/2;box('iron',(m[0]-math.sin(r)*s*.45,m[1]+math.cos(r)*s*.45,.24),(np.linalg.norm(B-A),.10,.12),r)
    for t in(.25,.6):m=A+(B-A)*t;box('iron',(m[0],m[1],.35),(1.3,.95,.75),r);crystal(m[0],m[1],.9,.55,5)
def vesperhold():
    # House Shade: fighters' ground. Four bastions like clenched fists round an arena, and one lone watchtower behind.
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));a,b=11.6,7.8;slab(rect(a+.6,b+.6),-.2,.5,out=1.02,top='floor');ring_wall(rect(a,b),.3,5.6,1.5,gap=(0,),gate=2.6,ban=(1,))
    for i in(-1,1):
        for j in(-1,1):
            x,y,zz=i*a*.96,j*b*.92,lv(6.6,8.0,9.2) if j<0 else lv(0,9.8,11.6)
            if L==1 and j>0:drum(x,y,1.9,-.1,7.0,rows=1,batter=.12);continue
            sqtower(x,y,5.0,-.1,zz,0,b=4.4,band='bronze',ban=lv(2.2,2.6,3.0))
            for k in range(4):ball('stone',x+(k-1.5)*1.28,y-2.7,zz-.4,.62,.62,.62)
    # the arena
    x,y=0,.8;z=5.6;lathe('stone',x,y,[(7.0,.3),(6.8,1.2),(6.8,z),(7.1,z+.2),(7.1,z+.6),(6.4,z+.6),(6.4,z-.6),(5.7,z-.6),(5.7,z-1.7),(5.0,z-1.7),(5.0,z-2.8),(4.3,z-2.8),(4.3,z-3.9),(3.7,z-3.9),(3.7,.75)],44,False);yard(poly(36,3.75,3.75,x,y),.78,'sand')
    for k in range(22):
        t=2*PI*k/22;box('bronze' if k%2 else 'stone',(x+6.75*math.cos(t),y+6.75*math.sin(t),z+.6),(.5,.5,1.0),t);
        if math.sin(t)<.45:window(x+6.85*math.cos(t),y+6.85*math.sin(t),1.4,.75,2.6,t,'hearth')
        if k%4==0:lathe('beam',x+6.75*math.cos(t),y+6.75*math.sin(t),[(.09,z+1.5),(.07,z+4.4)],6);banner(x+6.75*math.cos(t),y+6.75*math.sin(t),z+4.3,.9,1.8,-PI/2,off=.12)
    for s in(-1,1):lathe('cloth',x+s*1.2,y+.2*s,[(.34,.8),(.26,1.7),(.02,1.75)],8,False);ball('timber',x+s*1.2,y+.2*s,2.0,.24)
    g=-b;arch(0,g-.3,.5,3.0,4.2,2.0,6.4,7.0,ring='bronze',glow=False);add('bronze',[(-1.5,g+.4,.5),(1.5,g+.4,.5),(1.5,g+.4,4.7),(-1.5,g+.4,4.7)],[(0,1,2,3)]);[box('iron',(k,g+.3,.5),(.14,.14,4.0)) for k in(-1,-.0,1)];[ball('iron',k*.5+.0,g+.25,q,.12) for k in(-2,-1,1,2) for q in(1.4,2.5,3.6)]
    L>2 and fist(0,g-.3,7.4,1.25);stairs([(0,g-3.4,0),(0,g-1.4,.5)],3.2);[brazier(s*3.7,g-1.7,0,.8) for s in(-1,1)]
    if L>1:T=lv(0,16.5,22.5);sqtower(5.4,b+.2,3.4,0,T,0,band='bronze',ban=4.2);box('stone',(5.4,b+.2,T),(2.6,2.6,3.0));pyramid(5.4,b+.2,2.8,2.8,T+3,4.6,.6);flag(5.4,b+.2,T+7.9)
    hall(-3.4 if L>1 else 0,b-.2,lv(11,9.0,9.0),4.0,.4,lv(6.8,7.8,8.6),3.0)
def oakford():
    # House Metal: a foundry fort. One huge square tower over a court of forges and hammers, a giant anvil before the gate. No moat here.
    style((.70,.78,.92),(.50,.55,.64),(.62,.60,.60));a,b=10.8,9.6;yard(rect(a,b),.12);wz=lv(4.4,5.0,5.8);ring_wall(rect(a,b),0,wz,1.2,gap=(0,),gate=2.4,ban=(1,))
    for i in(-1,1):
        for j in(-1,1):sqtower(i*a,j*b,3.0,-.1,wz+lv(2,3,3.6),lv(0,3.6,4.2) if j>0 else 0,band='iron',spikes=L>1,ban=2.2 if j<0 else 0,win=False)
        sqtower(i*2.9,-b,2.3,-.1,wz+lv(1.6,2.4,3),lv(0,3,3.6),band='iron',spikes=L>1,win=False)
    arch(0,-b-.2,0,2.2,3.4,1.5,3.4,wz+1,ring='iron');anvil(4.6,-b-2.0,-.1,.95)
    T=lv(12,17,22);sqtower(-4.4,3.6,7.2,0,T,lv(6,0,0),L==1,lv(3.6,4.6,5.2),band='iron',spikes=True)
    if L>1:box('stone',(-4.4,3.6,T),(5.0,5.0,lv(0,3,4.2)));[window(-4.4+k*1.4,1.1,T+.5,.7,lv(0,2,2.8),-PI/2,'ember') for k in(-1,0,1)];[window(-1.9,3.6+k*1.4,T+.5,.7,lv(0,2,2.8),0,'ember') for k in(-1,0,1)];pyramid(-4.4,3.6,5.0,5.0,T+lv(0,3,4.2),lv(0,7,8.4),.8);flag(-4.4,3.6,T+lv(0,10,12.6)+.4);lamp((-4.4,-.4,T+2),200)
    hall(5.2,5.4,8.6,4.6,0,lv(5,6,7),3.8,ww=.6,wh=2.0);[chimney(x,y,1.05,z) for x,y,z in((2.4,8.2,lv(9,12,14)),(5.4,8.4,lv(0,13.5,16.5)),(8.4,8.0,lv(0,0,14)))[:L]]
    # the hammers: iron gallows over glowing blocks
    for x,y in((4.2,-1.2),(7.6,-3.6),(-7.4,-4.8))[:lv(1,2,3)]:
        for s in(-1,1):box('iron',(x+s*1.2,y,0),(.45,.45,4.6))
        box('iron',(x,y,4.4),(3.2,.6,.6));box('iron',(x,y,1.9),(1.2,1.0,1.5));box('beam',(x,y,3.3),(.35,.35,1.2));box('stone',(x,y,0),(1.6,1.4,.9));box('lava',(x,y,.9),(1.2,1.0,.25));lamp((x,y-1.2,2),70,(1,.4,.12))
    p,q=np.array((5.2,3.0)),np.array((4.2,-.4));box('lava',(4.7,1.4,.12),(.6,3.4,.12))
def ashenbank():
    # House Metal: three iron gates, one behind the other, each taller than the last. Whoever wants in has to win three times.
    style((.70,.78,.92),(.50,.55,.64),(.66,.70,.78));R=((-7.9,13.6,4.8,2.9,lv(6,7,7.6)),(-1.2,10.6,8.4,3.4,lv(9,11,12.6)),(5.6,7.6,12.4,4.2,lv(12.5,16,19.5)));P=[(-13.6,-7.9),(13.6,-7.9),(9.2,8.4),(-9.2,8.4)];yard(P,.12);n=lv(2,3,3)
    wall((10.6,-1.2) if L>1 else (13.6,-7.9),(7.6,5.6),0,7 if L>1 else 5,1.1);wall((-7.6,5.6),(-10.6,-1.2) if L>1 else (-13.6,-7.9),0,7 if L>1 else 5,1.1)
    if L>1:wall((13.6,-7.9),(10.6,-1.2),0,4.8,1.1,ban=1);wall((-10.6,-1.2),(-13.6,-7.9),0,4.8,1.1)
    for k,(y,w,z,t,T) in enumerate(R):
        if k==1 and L==1:continue
        for s in(-1,1):
            wall((-w,y),(-t*.9-1.2,y),0,z,1.2,ban=1) if s<0 else wall((t*.9+1.2,y),(w,y),0,z,1.2,ban=1)
            sqtower(s*w,y,t*.86,-.1,T-1.6,lv(3.4,3.8,4.2) if k else 0,band='iron',spikes=True,ban=2.4);sqtower(s*(t*.62+1.3),y,t,-.1,T,lv(3.4,4.4,5.2)+k*.8,k==2,2.6+k*.5,band='iron',spikes=L>1)
        arch(0,y-.4,0,2.4+k*.2,3.6+k*.9,1.6,3.8,z+1.4+k,ring='iron')
        for u in range(7):spike(-1.5+u*.5,y-.4,z+1.4+k,1.3,.12,'iron')
    if L>1:hall(0,8.0,9.0,3.6,0,lv(0,13,16),4.6,ww=.55,wh=2.2)
    if L>2:sqtower(0,8.2,4.6,14,25.5,7.4,True,4.2,band='iron',spikes=True)
    for s in(-1,1):bear(s*3.4,-9.9,-.1,.9) if L>2 else None
def stormhaven():
    # House Frost: a sea wall of pale towers in one long bow, the tallest in the middle, with a sheet of ice hanging down its face.
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));n=7;X=[-13.2+k*4.4 for k in range(n)];Y=[-7.6+(x/13.2)**2*6.4 for x in X];back=[(13.2,7.6),(-13.2,7.6)];yard(list(zip(X,Y))+back,.12)
    Z=[lv(6.5,8,9),lv(8,10.5,12.5),lv(9.5,13.5,17),lv(12,17.5,22.5),lv(9.5,13.5,17),lv(8,10.5,12.5),lv(6.5,8,9)];wz=lv(5,7,8.6)
    for k in range(n-1):
        p,q=(X[k],Y[k]),(X[k+1],Y[k+1]);wall(p,q,0,wz+(1.4 if k in(2,3) else 0),1.3,slits=False);r=math.atan2(q[1]-p[1],q[0]-p[0])
        for t in np.linspace(.26,.74,3):
            c=(p[0]+(q[0]-p[0])*t+math.sin(r)*1.0,p[1]+(q[1]-p[1])*t-math.cos(r)*1.0)
            [add(mt,[(c[0]+math.cos(r)*rr*math.cos(2*PI*i/16)+math.sin(r)*o,c[1]+math.sin(r)*rr*math.cos(2*PI*i/16)-math.cos(r)*o,wz*.55+rr*math.sin(2*PI*i/16)) for i in range(16)],[tuple(range(16))]) for mt,rr,o in(('trim',.80,0),('cloth',.64,.05),('gold',.2,.1))]
        for t in np.linspace(.12,.88,8):c=(p[0]+(q[0]-p[0])*t+math.sin(r)*.70,p[1]+(q[1]-p[1])*t-math.cos(r)*.70);add('ice',[(c[0]-.2,c[1],wz-.4),(c[0]+.2,c[1],wz-.4),(c[0],c[1],wz-1.2-.9*abs(math.sin(t*37+k)))],[(0,2,1)])
    for k in range(n):
        if k==3:continue
        rtower(X[k],Y[k],1.55 if k in(0,6) else 1.75,-.1,Z[k],rh=lv(4.4,5.6,6.6)+(k in(2,4))*1.2,ban=2.6,fl=k in(0,6) and L>1)
    x,y=0,Y[3]+1.6;box('stone',(x,y,0),(5.0,4.6,Z[3]));gable(x,y,4.6,5.0,Z[3],lv(4,5.4,6.4),PI/2,.2);stepgable(x,y,4.9,5.0,Z[3],lv(4,5.4,6.4),PI/2,6);[window(x+k*1.2,y-2.3,z,.56,2.0,-PI/2) for k in(-1,0,1) for z in np.arange(6.8,Z[3]-2,3.2)];window(x,y-2.62,Z[3]+.8,.9,2.6,-PI/2)
    arch(0,Y[3]-.8,0,2.4,3.8,1.6,5.2,6.2);[window(x+2.5,y+k*1.2,z,.5,1.9,0) for k in(-1,1) for z in np.arange(6.8,Z[3]-2,3.2)]
    for s in(-1,1):hall(s*6.6,3.6,8.4,4.0,0,lv(4.2,5.4,6.6),lv(3,3.6,4),ww=.5,wh=1.9);stepgable(s*6.6,3.6,8.6,4.0,lv(4.2,5.4,6.6),lv(3,3.6,4),0,4)
    if L>2:rtower(3.4,3.0,1.5,-.1,25,rh=8.4,fl=True,ban=2.8)
def breakwater():
    # House Frost: a great ship of white stone caught in the ice, its towers for masts and its banners for sails.
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));hull=[(-12.4,-4.6),(-6,-6.4),(5,-6.4),(10.6,-4.0),(14.4,0),(10.6,4.0),(5,6.4),(-6,6.4),(-12.4,4.6)];moat([(x*1.12,y*1.34) for x,y in hull],2,water='ice')
    z=lv(4.4,5.2,6.0);n=len(hull);V=[(x*.86-.6,y*.74,-.2) for x,y in hull]+[(x+(1.2 if x>14 else 0),y,z+(lv(1.4,2,2.6) if x>14 else (.9 if x<-12 else 0))) for x,y in hull];add('stone',V,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],[[(0,0),(6,0),(6,z),(0,z)]]*n);yard([(x*.97,y*.97) for x,y in hull],z-.15)
    top=[v for v in V[n:]]
    for k in range(n):
        p,q=np.array(top[k]),np.array(top[(k+1)%n]);d=q-p;m=max(3,int(np.linalg.norm(d)/1.0));r=math.atan2(d[1],d[0])
        for i in range(m):c=p+d*(i+.5)/m;box('stone',(c[0],c[1],c[2]-.3),(np.linalg.norm(d)/m*1.02,.55,.75),r);i%2==0 and box('stone',(c[0],c[1],c[2]+.4),(np.linalg.norm(d)/m*.7,.5,.6),r)
        for f in(.45,.75):c=(p+q)/2;s=.86+.14*f;box('trim',(c[0]*s,c[1]*(.74+.26*f),z*f),(np.linalg.norm(d)*s,.3,.28),r)
    for k,x in enumerate(np.linspace(-9,8,9)):window(x,-6.4*(.74+.26*.62)-.08,z*.5,.6,1.3,-PI/2)
    horn('gold',15.4,0,z+lv(1.2,1.8,2.4),1.6,0,2.6,.5,.8);ramp('plank',(0,-9.6,.4),(0,-6.0,lv(1.0,1.4,1.8)),2.4,.2);arch(0,-6.1,lv(.9,1.3,1.7),2.2,3.0,1.2,3.2,4.4)
    def mast(x,y,r,zz,rh,w,yards):
        rtower(x,y,r,z-.3,zz,rh=rh,fl=True)
        for q in yards:
            lathe('beam',x,y,[(.02,0)],4,False);box('beam',(x,y-r*1.25,q),(w,.32,.32));m=8;V=[];hh=min(4.6,w*.62)
            for j in range(6):
                for i in range(m+1):u=i/m-.5;V.append((x+u*w*.94,y-r*1.3-.9*math.sin(j/5*PI)*math.cos(u*PI),q-hh*j/5))
            add('cloth',V,[(j*(m+1)+i,(j+1)*(m+1)+i,(j+1)*(m+1)+i+1,j*(m+1)+i+1) for j in range(5) for i in range(m)]);add('gold',[(x-.6,y-r*1.3-1.0,q-hh*.5),(x,y-r*1.3-1.0,q-hh*.5-.8),(x+.6,y-r*1.3-1.0,q-hh*.5),(x,y-r*1.3-1.0,q-hh*.5+.8)],[(0,1,2,3)])
    if L==1:mast(1,0,1.9,15,6.4,7,(12.6,))
    else:
        mast(1.4,.6,2.1,lv(0,20,25.5),lv(0,7,8.4),8.4,lv(0,(17.5,),(23,16.6)));mast(7.6,0,1.6,lv(0,14.5,18.5),lv(0,5.6,6.8),5.6,(lv(0,12.4,16.2),))
        if L>2:mast(-4.2,.6,1.7,20.5,7.4,6.0,(18.2,))
    x=-9.0;hall(x,.2,6.0,7.0,z-.3,z+lv(4,5.6,7),3.8,rot=0,ww=.5,wh=1.7);stepgable(x,.2,6.2,7.0,z+lv(4,5.6,7),3.8,0,5);[rtower(-11.8,s*3.8,1.15,1,z+lv(5,7.4,9.4),rh=4.6) for s in(-1,1)]
    L>1 and hall(4.6,2.6,5.0,2.6,z-.3,z+2.6,2,butt=False,ww=.36,wh=1.1)
def northgale():
    # House Ashborne: three hooded towers standing together like men who don't want to be known, over a wall without a window.
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));P=[(-13.2,-4.6),(-5,-8.4),(5,-8.4),(13.2,-4.6),(11.4,7.6),(-11.4,7.6)];yard(P,.12);wz=lv(5.4,6.4,7.4)
    for k in range(6):
        p,q=P[k],P[(k+1)%6];r=math.atan2(q[1]-p[1],q[0]-p[0])
        if k==1:wall(p,(-1.6,-8.4),0,wz,1.3,slits=False);wall((1.6,-8.4),q,0,wz,1.3,slits=False)
        else:wall(p,q,0,wz,1.3,slits=False)
        [box('stone',(p[0]+(q[0]-p[0])*t+math.sin(r)*.9,p[1]+(q[1]-p[1])*t-math.cos(r)*.9,-.1),(.7,1.1,wz-.8),r,.12) for t in((.2,.5,.8) if k!=1 else (.14,.86))]
        lathe('stone',p[0],p[1],[(1.5,-.1),(1.2,2),(1.15,wz+1.4),(1.35,wz+1.8)],8);bentcone(p[0],p[1],1.3,wz+1.8,lv(3,3.8,4.4),1.1 if p[0]>0 else -1.1,.1)
    arch(0,-8.6,0,1.7,4.8,1.8,4.0,wz+1.2,glow=False);add('black',[(-.85,-7.8,0),(.85,-7.8,0),(.85,-7.8,4.8),(-.85,-7.8,4.8)],[(0,1,2,3)]);gable(0,-8.6,1.8,4.0,wz+1.2,3.6,PI/2,.3)
    def hood(x,y,r,z,hh,dx,dy,arms=1):
        lathe('stone',x,y,[(r*1.5,-.1),(r*1.2,z*.18),(r*.96,z*.55),(r*.92,z-1.6),(r*1.18,z-.6),(r*1.18,z)],10);bentcone(x,y,r*1.14,z,hh,dx,dy)
        # one lit slit under the hood, like eyes
        for s in(-1,1):window(x+s*r*.34,y-r*1.16,z-2.0,.34,1.0,-PI/2-s*.0)
        for q in np.arange(z*.35,z-5,5.2):window(x+r*.93*math.cos(-1.1),y+r*.93*math.sin(-1.1),q,.26,1.9,-1.1)
        banner(x,y-r*1.12,z-3.4,r*.8,r*2.0,off=.25)
    hood(0,2.4,3.0,lv(14,19,24),lv(8,10,12),4.2,.2);L>1 and hood(-7.0,1.4,2.3,lv(0,14,17.5),lv(0,8,9.4),-3.4,-.4);hood(7.0,1.8,2.2,lv(9.5,12,14.5),lv(6.4,7.4,8.6),3.2,.2)
    hall(3.6 if L==1 else 0,4.8,lv(8,14,15),3.6,0,lv(5.6,7.4,8.8),lv(4.4,5.2,6),butt=True,ww=.30,wh=2.0)
    if L>2:fly((-3.6,-2.4),(-1.8,.4),7,13);fly((3.8,-2.2),(1.9,.6),7,13);bridge((-5.2,1.8),(-2.4,2.2),12.6,1,1.3,.7,foot=lambda x,y:11,rise=1.6)
def gloamwatch():
    # House Ashborne: a castle in two halves with a gap between them. One high arch is the only way across, and it can be shut.
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34))
    yard([(-3.2,-8.6),(3.4,-8.6),(1.8,8.6),(-4.2,8.6)],.03,'black');[box('rubble',(u,v,-.2),(.9,.8,.7+.3*math.sin(u*9)),u) for u,v in((-3.4,-7),(3.2,-6),(-3.6,-2),(2.6,-1),(-4,3),(2.2,4),(-4.0,7),(1.9,7.4))]
    A=[(-14.2,-6.6),(-9.0,-8.8),(-4.0,-7.6),(-4.6,8.4),(-13.4,7.4)];B=[(4.2,-7.6),(9.0,-9.0),(14.2,-5.6),(13.0,7.8),(2.8,8.4)];wz=lv(5.6,6.8,8.0)
    for Q in(A,B):
        yard(Q,.12);m=len(Q)
        for k in range(m):p,q=Q[k],Q[(k+1)%m];wall(p,q,0,wz,1.2,slits=False);lathe('stone',p[0],p[1],[(1.4,-.1),(1.1,2),(1.05,wz+1.6),(1.25,wz+2)],8);cone(p[0],p[1],1.15,wz+2,lv(3.6,4.6,5.4),8)
    def cluster(x,y,T):
        for u,v,r,z,hh in T:lathe('stone',x+u,y+v,[(r*1.35,-.1),(r*1.05,3),(r*.95,z-1.2),(r*1.25,z-.5),(r*1.25,z)],8);cone(x+u,y+v,r*1.1,z,hh,8);[window(x+u+r*.95*math.cos(a),y+v+r*.95*math.sin(a),z-3.4,.32,1.9,a) for a in(-1.57,-.4)]
    f=lv(.62,.82,1);box('stone',(-9.0,1.4,0),(5.0,8.0,15*f));gable(-9.0,1.4,8.0,5.0,15*f,8*f,PI/2,.4);window(-9.0,-2.6,15*f-4.6,1.2,5.4,-PI/2);[window(-9.0+k*1.3,-2.6,2.4,.5,5.6*f,-PI/2) for k in(-1,1)]
    cluster(-9.0,1.4,((3.2,-3.0,1.2,25*f,11*f),(-3.0,3.6,1.3,21*f,9.6*f),(-3.2,-3.4,.95,15.5*f,7.6*f))[:lv(2,3,3)])
    box('stone',(8.6,2.0,0),(6.0,6.0,11*f));gable(8.6,2.0,6.0,6.0,11*f,8.6*f,0,.4);[window(8.6+k*1.6,-1.0,3.0,.5,4.8*f,-PI/2) for k in(-1,0,1)]
    cluster(8.6,2.0,((-3.4,-2.8,1.25,23*f,10.4*f),(2.6,2.8,1.75,30*f,13*f),(3.6,-3.4,1.0,14.5*f,7*f))[:lv(2,3,3)]);flag(11.2,4.8,43*f+.7,2.8,2.4,1.2)
    zb=12.4*f;bridge((-5.0,-1.6),(4.6,-.8),zb,1,2.2,1.2,foot=lambda x,y:0,rise=lv(3,4,5));gable(-.2,-1.2,9.0,2.2,zb+2.4,1.9,.083,.3);[box('stone',(-.2+u,-1.2+u*.083-.95,zb+.2),(.4,.3,2.4),.083) for u in np.linspace(-4.3,4.3,6)]
    arch(-9.0,-8.9,0,1.7,4.4,1.7,3.8,wz+1.0,glow=False);add('black',[(-9.85,-8.1,0),(-8.15,-8.1,0),(-8.15,-8.1,4.4),(-9.85,-8.1,4.4)],[(0,1,2,3)]);banner(-5.8,-2.9,20*f,1.2,5*f,off=.2)
    if L>1:lathe('iron',-4.9,-1.6,[(.1,zb),(.1,zb+3)],6,False)
def pinebarrow():
    # House Shade: four training yards round one square tower. The stair goes round the outside, and everyone runs it.
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));a,b=11.2,10.2;yard(rect(a,b),.12);wz=lv(3.4,4.0,4.6);ring_wall(rect(a,b),0,wz,1.3,gap=(0,),gate=2.2)
    for i in(-1,1):
        for j in(-1,1):
            sqtower(i*a,j*b,3.6 if L>1 or j<0 else 2.8,-.1,wz+lv(2.4,3.4,4.4)+(j>0)*lv(-.9,1.4,1.4),0,band='bronze',ban=2.4 if j<0 else 0,win=L>1)
            yard(rect(3.6,3.0,i*6.6,j*5.6+.2),.2,'sand')
            for k in range(3):(dummy(i*6.6+(k-1)*2.0,j*5.6+1.2,.2) if (i,j) in((-1,-1),(1,1)) else ball('stone',i*6.6+(k-1)*2.0,j*5.6+.8,.6,.55))
        wall((i*3.6,0) if i>0 else (-a,0),(a,0) if i>0 else (-3.6,0),0,2.4,.7,slits=False)
    # two men wrestling in the front yard, a rope to climb in the other
    [box('beam',(u,-6.6,.2),(.3,.3,5.2)) for u in(4.4,8.8)];box('beam',(6.6,-6.6,5.2),(5,.3,.3));[box('timber',(u,-6.6,.4),(.09,.09,4.9)) for u in(5.6,6.6,7.6)]
    arch(0,-b-.3,0,2.6,3.8,1.8,5.4,wz+1.8,ring='bronze',glow=False);add('bronze',[(-1.3,-b+.3,0),(1.3,-b+.3,0),(1.3,-b+.3,3.8),(-1.3,-b+.3,3.8)],[(0,1,2,3)]);[fist(s*2.0,-b-.3,wz+1.8,.62) for s in(-1,1) if L>1]
    T=lv(12,17.5,23);w=6.0;sqtower(0,0,w,0,T,0,band='bronze',ban=lv(3.4,4.4,5.2))
    # the outside stair, once round and up
    r=w/2+1.05;C=[(-r,-r),(r,-r),(r,r),(-r,r)];z=.2;st=(T-5.5)/lv(3,5,7)
    for k in range(lv(3,5,7)):
        p,q=C[k%4],C[(k+1)%4];ramp('floor',(*p,z),(*q,z+st),1.5,z-1.2)
        for t in np.linspace(.08,.92,6):c=(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);o=(q[1]-p[1],-(q[0]-p[0]));m=math.hypot(*o);box('stone',(c[0]+o[0]/m*.65,c[1]+o[1]/m*.65,z+st*t-.3),(.5,.5,1.3),0);box('stone',(c[0]+o[0]/m*.2,c[1]+o[1]/m*.2,z+st*t-1.9),(.45,.45,1.1))
        z+=st
    box('stone',(0,0,T),(3.6,3.6,3.2));[window(k*1.0,-1.8,T+.6,.6,1.9,-PI/2,'ember') for k in(-1,1)];window(1.8,0,T+.6,.7,1.9,0,'ember');pyramid(0,0,3.8,3.8,T+3.2,lv(3.4,4,4.8),.7);flag(0,0,T+3.4+lv(3.4,4,4.8))
    if L>2:[brazier(i*2.9,-2.9,T,.8) for i in(-1,1)]
def barleydale():
    # House Shade: a wide gate like a clenched fist, four knuckles in front, and a wrestling ring on its roof.
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));z=lv(6.4,7.8,9.0);slab([(-10.6,-5.6),(10.6,-5.6),(10.6,6.4),(-10.6,6.4)],-.2,z,out=1.04,top='floor')
    for k in range(4):
        x=(k-1.5)*5.2;lathe('stone',x,-5.4,[(3.0,-.1),(2.7,1.6),(2.6,z-1.4),(2.8,z-.4),(2.5,z+.9),(1.8,z+1.7),(.05,z+2.1)],28);lathe('bronze',x,-5.4,[(2.62,z*.42),(2.80,z*.42),(2.80,z*.42+.7),(2.62,z*.42+.7)],28,False)
        if k in(0,3):banner(x,-8.1,z-.6,1.6,lv(2.6,3.2,3.8),off=.15);window(x+2.6*math.cos(-.9),-5.4+2.6*math.sin(-.9),z-2.6,.5,1.4,-.9)
        else:window(x,-8.05,z-2.4,.55,1.5,-PI/2)
    arch(0,-8.2,0,2.6,4.0,2.4,4.2,5.6,ring='bronze',glow=False);add('bronze',[(-1.3,-7.2,0),(1.3,-7.2,0),(1.3,-7.2,4),(-1.3,-7.2,4)],[(0,1,2,3)])
    # the thumb: a slanting tower across the right side
    x=12.0;box('stone',(x,-.6,0),(3.4,9.6,z*.62));[ball('stone',x,-5.6,z*.40,1.9,1.4,z*.40)];box('bronze',(x,-.6,z*.3),(3.6,9.8,.5));[window(x+1.7,v,z*.3+.9,.45,1.3,0) for v in(-3.4,-.8,1.8)]
    for q in(-1,1):box('trim',(0,6.4*q if q>0 else -2.6,z),(21,.3,.3)) if q>0 else None
    # the ring on the roof
    for u,v,w,d in((0,6.2,21,.6),(-10.3,1.6,.6,9),(10.3,1.6,.6,9)):
        m=int(max(w,d)/1.5);[box('stone',(u+(w>1)*(k-(m-1)/2)*1.5,v+(d>1)*(k-(m-1)/2)*1.5,z-.1),(.9 if w>1 else .6,.9 if d>1 else .6,1.2)) for k in range(m)]
    rx,ry=0,1.6;box('timber',(rx,ry,z),(7.6,6.4,.9));box('sand',(rx,ry,z+.9),(7.2,6.0,.08))
    for i in(-1,1):
        for j in(-1,1):lathe('bronze',rx+i*3.6,ry+j*3.0,[(.22,z+.9),(.2,z+3.0),(.3,z+3.1),(.02,z+3.5)],8)
    for q in(1.5,2.1,2.7):
        [box('cloth',(rx,ry+j*3.0,z+q),(7.2,.10,.12)) for j in(-1,1)];[box('cloth',(rx+i*3.6,ry,z+q),(.10,6.0,.12)) for i in(-1,1)]
    for s in(-1,1):lathe('cloth' if s>0 else 'timber',rx+s*.7,ry,[(.42,z+1),(.34,z+2.2),(.02,z+2.3)],8,False);ball('timber',rx+s*.45,ry,z+2.5,.27)
    if L>1:
        for k in range(3):box('stone',(0,5.0+k*.0,z),(16-k*.2,1.2,1.0+k*0)) if k==0 else box('stone',(0,5.4+k*.7,z),(16,.8,1.0+k*.9))
        T=lv(0,15,19);sqtower(-9.0,6.0,4.2,-.1,T,0,band='bronze',ban=3.6);L==2 and flag(-9,6,T+.3,4,2.6,1.4);L>2 and (box('stone',(-9,6,T),(3,3,2.8)),pyramid(-9,6,3.2,3.2,T+2.8,4.4,.6),flag(-9,6,T+7.4))
        sqtower(9.4,6.4,3.8,-.1,lv(0,12,14.5),lv(0,0,4.4),band='bronze',ban=3.0,fl=L==2)
    if L>2:fist(-9.0+18.4,-1.0,z*.0+z,.9);[brazier(s*7.4,-1.6,z,.9) for s in(-1,)]
    L==1 and (hall(-2.6,5.2,10.4,2.4,z-.2,z+2.6,2.2,ww=.42,wh=1.3),sqtower(9.2,5.4,3.4,-.1,z+4.4,3.4,True,2.4,band='bronze'),flag(-9.8,5.6,z,3,2.4,1.3))
if __name__=='__main__':
    # six levels in the game: 1 to 5 are in house_rise.py (Crowfield's 1 to 3 in house_small.py; other castles: small(level) in the castle's own file), and
    # level 6 is the castle above. 4 and 5 are a little smaller on the ground too. Castles that have no level of their own there use the functions above in their three sizes.
    A=sys.argv[1:]+[None]*6;D,OUT=A[:2];G=int(A[2] or 6);L=max(1,G-3);f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'house-castles',D+'.py');q={'__name__':'castle'}
    if D not in globals():exec(compile(open(f).read(),f,'exec'),q)
    import house_rise
    if G<6 and hasattr(house_rise,D):getattr(house_rise,D)(G);H.grow({4:.86,5:.94}.get(G,1))
    elif G<4:import house_small;(q.get('small') or getattr(house_small,D))(G)
    else:globals()[D]() if D in globals() else q['castle'](L);H.grow({4:.86,5:.94,6:1}[G])
    picture(OUT,float(A[4] or 16),int(A[5] or 32),int(A[3] or 0))

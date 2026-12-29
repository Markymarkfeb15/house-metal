# One great castle for each house, each in a building style of its own.
# python house_castles.py house out-prefix [snow 0|1] [ppu] [samples]  -> out.png and out-roof.png (the parts in the owner's color)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from house_kit import *
import house_kit as H
def style(stone,trim=None,floor=None):H.STYLE.update(stone=stone,trim=trim or stone,floor=floor or stone)
def metal():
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
    c,d,y0=8.8,6.0,.9;ring_wall(rect(c,d,0,y0),Z,iz,1.2,ban=(0,1))
    for i in(-1,1):
        for j in(-1,1):sqtower(i*c,y0+j*d,3.9,Z,iz+(4.6 if j<0 else 7.6),5.4,fl=j>0,ban=3.6,band='iron',spikes=True)
    hall(0,y0+.6,12.2,6.0,Z,iz+1.8,5.4,ww=.6,wh=1.9);sqtower(0,y0+3.4,5.0,Z,iz+13.5,8.0,True,4.4,band='iron',spikes=True)
    for s in(-1,1):sqtower(s*4.5,y0-d,2.5,Z,iz+3.2,4.2,ban=2.6,band='iron')
def crimson():
    # House Crimson: a knights' castle. A huge round keep crowded by slim towers, and a jousting field with tents at the gate.
    style((1.28,.98,.74),(1.12,.80,.58),(1.05,.88,.68));P=poly(10,11.8,8.6,0,1.4);yard(P,.12);ring_wall(P,0,5.4,1.0,gap=(0,),gate=2.4,ban=(1,9))
    for k,(x,y) in enumerate(P):
        if k not in(0,1):rtower(x,y,1.35,-.1,8.0+(k%3)*1.1,rh=5.6+(k%2)*1.2,ban=2 if k in(2,9) else 0,fl=k in(3,8))
    gatehouse(0,P[0][1]+.1,.1,.98);x,y=0,2.6
    drum(x,y,4.5,0,15.5,rows=3,batter=.14,ban=0);cone(x,y,4.3,16.0,9.5);lathe('stone',x,y,[(3.9,15.5),(3.9,16.4)],30);flag(x,y,26.3,3,2.4,1.3);banner(x,y-4.55,14.0,2.6,6.8,off=.35)
    for a,r,q,z,rh in((-2.75,3.9,1.5,20.5,9),(-.15,4.3,1.4,17.5,8),(1.1,4.6,1.9,27.5,11.5),(2.35,4.4,1.6,23.5,10),(-1.0,5.2,1.1,11.5,6)):rtower(x+r*1.1*math.cos(a),y+r*1.0*math.sin(a),q,-.1,z,rh=rh,fl=z>22,ban=2.4)
    hall(-7.3,1.2,5.6,3.4,0,5.6,3.4,rot=1.2);hall(7.4,.4,5.0,3.2,0,5.0,3.2,rot=-1.2)
    # the jousting field
    F=[(3.6,-13.2),(13.6,-11.4),(12.8,-8.0),(3.6,-9.8)];F=[(4.0,-12.6),(13.4,-12.6),(13.4,-8.6),(4.0,-8.6)];yard(F,.05,'sand')
    for k in range(9):box('timber',(4.7+k*1.0,-10.6,0),(.16,.16,1.1))
    box('cloth',(8.7,-10.6,.55),(8.6,.14,.6));[tent(q,-8.0+abs(q-9)*.05,1.15,3.4) for q in(12.6,)];tent(-6.4,-10.6,1.3,3.8);tent(-9.4,-9.2,1.1,3.2)
def raven():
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
    keep_(-9.6,.4,3.6,6.4,12.5,8.2);keep_(-4.3,1.8,4.2,6.0,18.0,10.5);keep_(8.8,.8,3.8,6.6,14.0,9.0);hall(2.2,2.6,9.2,4.2,0,8.2,6.4,ww=.42,wh=2.4)
    # the rookery: an open lantern on the tallest tower
    x,y=4.2,2.8;sqtower(x,y,3.6,0,24.0,0,ban=3.4)
    for i in(-1,1):
        for j in(-1,1):box('stone',(x+i*1.45,y+j*1.45,24.4),(.55,.55,3.4))
    box('trim',(x,y,24.2),(3.6,3.6,.3));pyramid(x,y,3.4,3.4,27.8,9.6,.55)
    for q,(u,v,z) in enumerate(((-1.2,-1.7,24.9),(.9,-1.8,24.9),(1.9,-.4,28.0),(-2.6,-2.4,31),(3.0,1.2,33),(-9.6-x,-2.9,20.9),(-4.3-x,-1.0-1.8,28.7),(8.8-x,-4.8,23.2),(5.2,-2.0,29),(-6.5,-3,33),(.6,-3.6,36))):rook(x+u,y+v,z,.95,q*1.1)
    bridge((-2.4,2.4),(2.6,2.7),14.2,1,1.4,.7,foot=lambda x,y:12,rise=2.0)
    for x_,y_ in(P[0],P[3],P[4],P[5]):sqtower(x_,y_,2.2,-.1,8.6 if y_<0 else 10.2,7.0,flare=.3)
def frost():
    # House Frost: ranks of long pale halls, like a wall of shields, under steep slate roofs, behind a frozen moat.
    style((1.24,1.36,1.62),(1.05,1.22,1.52),(1.1,1.2,1.4));a,b,m=13.0,7.8,2.6;moat(rect(a+m,b+m),m,water='ice');slab(rect(a+.4,b+.4),-.3,.8,out=1.02,top='floor');ring_wall(rect(a,b),.6,5.4,1.0,gap=(0,),gate=2.0)
    for k in range(17):
        x=-12+k*1.5
        if abs(x)>2.6:lathe('cloth' if k%2 else 'trim',x,-b-.62,[(.02,0)],8,False);[add(mt,[(x+r*math.cos(2*PI*i/16),-b-.62-o,3.2+r*math.sin(2*PI*i/16)) for i in range(16)],[tuple(range(16))]) for mt,r,o in(('trim',.86,.0),('cloth',.70,.05),('gold',.20,.10))]
    arch(0,-b-.3,.8,2.3,3.6,1.5,4.4,6.2);stepgable(0,-b-.2,1.4,4.2,7.0,3.4,PI/2,4);gable(0,-b-.2,1.4,4.0,7.0,3.2,PI/2,.1);ramp('plank',(0,-b-m-1.0,.5),(0,-b-.8,.85),2.3,.2)
    # five halls shoulder to shoulder, their stepped gables to the front, the middle one tallest
    for x,w,y,d,z,h in((-9.2,4.4,1.6,9.0,8.2,3.8),(9.2,4.4,1.6,9.0,8.2,3.8),(-4.7,4.6,1.2,10.4,11.8,4.4),(4.7,4.6,1.2,10.4,11.8,4.4),(0,5.0,.8,11.4,16.0,5.4)):
        box('stone',(x,y,.8),(w,d,z));gable(x,y,d,w,z+.8,h,PI/2,.1);stepgable(x,y,d+.3,w,z+.8,h,PI/2,5);f=y-d/2
        for q in np.arange(2.6,z-1.4,3.0):[window(x+k*w*.24,f,q,.50,2.0,-PI/2) for k in(-1,0,1)]
        window(x,f-.28,z+1.0,.8,h*.62,-PI/2)
        if x>0:[window(x+w/2,y+k*2.4,z-2.2,.46,1.9,0) for k in(-1,0,1)]
    for x,y,r,z in((-12.6,-7.4,1.6,8.4),(12.6,-7.4,1.6,8.4),(-12.0,6.6,1.9,17),(11.8,6.6,1.9,14.5)):rtower(x,y,r,.4,z,rh=r*4.2,ban=2.4 if y<0 else 3,fl=y>0)
    rtower(2.6,6.6,2.1,.8,27.5,rh=9.5,fl=True,ban=3.4)
    for k in range(26):x=-12.4+k*1.0;add('ice',[(x-.16,-b-.72,5.0),(x+.16,-b-.72,5.0),(x,-b-.70,5.0-.6-.5*abs(math.sin(k*2.3)))],[(0,2,1)])
def thorn():
    # House Thorn: a timber hold for archers, on an old stone foot inside a living wall of briars. High galleries joined by bridges.
    style((.98,.94,.78),(.80,.74,.56),(.80,.74,.56));P=poly(14,13.8,9.8,0,0);hedge(P,2.1,1.05,gap=(0,),gate=2.0);S=poly(12,9.6,6.6,0,1.0);slab(S,-.1,3.6,out=1.06,top='grass')
    for k in(1,2,4,9,11):x,y=S[k];ivy(x*1.02,(y-1)*1.03+1,0,3.2,3.0,math.atan2(y-1,x),k,14)
    # the antler gate
    for s in(-1,1):
        x=s*2.1;lathe('log',x,-9.6,[(.42,0),(.36,4.6)],9)
        for (u,h,r) in((1.5,3.6,.26),):horn('bone',x,-9.6,4.5,s*u,0,h,r,.75)
        for z,u,h in((5.2,1.6,1.4),(6.2,2.1,1.3),(7.2,1.4,1.3)):horn('bone',x+s*.6*(z-4.5)/1.6,-9.6,z,s*u*.6,-.2,h,.15,.6)
    box('beam',(0,-9.6,4.1),(4.8,.5,.5));banner(0,-9.7,4.1,1.3,1.6);stairs([(0,-8.6,0),(0,-5.2,3.6)],2.4)
    longhouse(0,1.6,11.0,6.2,3.6,9.4,4.8,tier=1,horns=False,wins=5)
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
    loft(-9.2,-3.4,8.5);loft(9.4,-2.6,10.0);loft(-7.2,6.0,16.5,3.4,6.6,True);loft(7.6,6.2,14.0);loft(1.4,4.6,20.5,3.8,8.0,True)
    def rope(p,q,z0,z1):
        p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);a=math.atan2(*(q-p)[::-1]);n=int(L/.5)
        for k in range(n):t=(k+.5)/n;m=p+(q-p)*t;z=z0+(z1-z0)*t-1.1*math.sin(t*PI);box('plank',(m[0],m[1],z),(.40,1.1,.14),a);[box('beam',(m[0]-math.sin(a)*s*.55,m[1]+math.cos(a)*s*.55,z+.75),(.52,.10,.10),a) for s in(-1,1)]
    rope((-8.6,-1.6),(-7.4,4.0),9.4,16.4);rope((-5.0,6.0),(-1.0,5.0),16.8,20.4);rope((3.6,4.8),(5.6,5.8),20.2,15);rope((8.0,4.0),(9.2,-.8),14.4,10.8)
    tent(-4.6,-6.6,.9,2.6)
def sun():
    # House Sun: golden domes on rising terraces, honey stone, and a great sun over the stair.
    style((1.42,1.12,.68),(1.5,1.22,.80),(1.35,1.1,.72));slab(rect(13.6,9.2),-.2,2.6,out=1.03,top='floor');slab(rect(10.4,6.6,0,1.4),2.4,6.4,out=1.03,top='floor');slab(rect(7.0,4.8,0,2.2),6.2,10.4,out=1.03,top='floor')
    for a,b,y,z in((13.5,9.1,0,2.6),(10.3,6.5,1.4,6.4),(6.9,4.7,2.2,10.4)):
        for s in(-1,1):arcade((a-.3,y-b+.4),(a-.3,y+b),z,3.0,int(b*1.0)) if s>0 else None
        for q in((-a,-3.0),(3.0,a)):arcade((q[0],y-b+.4),(q[1],y-b+.4),z,3.0 if z<10 else 2.8,max(2,int((q[1]-q[0])/1.9)))
    stairs([(0,-11.6,0),(0,-8.4,2.6)],4.6);stairs([(0,-7.6,2.6),(0,-4.4,6.4)],3.8);stairs([(0,-4.2,6.4),(0,-1.8,10.4)],3.2)
    for s in(-1,1):
        for y,z in((-11.0,.4),(-7.6,3.0),(-4.2,6.8)):brazier(s*(3.1 if y<-10 else 2.6),y,z,.6)
        for x,y,z0,z,r in((13.0,-8.6,0,8.6,1.7),(12.8,8.4,0,12.0,1.8),(9.9,7.2,2,17.0,1.6),(9.8,-4.6,2,11.8,1.35)):
            lathe('stone',s*x,y,[(r*1.12,z0-.1),(r,z0+1.2),(r*.96,z-1),(r*1.15,z-.4),(r*1.15,z)],26);[window(s*x+r*.98*math.cos(a),y+r*.98*math.sin(a),z-2.8,.42,1.5,a) for a in LIT];dome(s*x,y,r*1.05,z+.2,r*1.35,8,onion=.12)
        banner(s*4.4,-2.75,12.6,1.2,3.6,off=.3)
    lathe('stone',0,2.6,[(4.9,10.2),(4.9,14.6),(5.2,14.9),(5.2,15.3)],36);[window(4.9*math.cos(a),2.6+4.9*math.sin(a),11.2,.62,2.6,a) for a in np.linspace(-PI,.3,15)];dome(0,2.6,4.8,15.4,5.6,16,lantern=1.0)
    for a in(-2.5,-.6,.7,2.4):x,y=5.9*math.cos(a),2.6+4.6*math.sin(a);lathe('stone',x,y,[(1.0,10),(1.0,14.6)],18);dome(x,y,1.1,14.6,1.4,8,onion=.12)
    box('stone',(0,-2.2,10.2),(4.6,1.0,5.6));window(0,-2.72,10.5,1.7,3.6,-PI/2,'ember');disc('gild',0,-2.85,16.6,1.25,rays=16,rm='gild');disc('gold',0,-2.9,16.6,.8)
def dragon():
    # House Dragon: one long back of ridged roofs curling up to a horned tower with a fire on top, and a gate with teeth.
    style((1.05,.66,.60),(.80,.46,.42),(.80,.60,.54));P=poly(11,13.0,9.2,0,.4);yard(P,.12);ring_wall(P,0,5.0,1.0,gap=(0,),gate=2.2)
    for k,(x,y) in enumerate(P):
        if k>1:lathe('stone',x,y,[(1.5,-.1),(1.2,2),(1.15,6.6),(1.4,7.2)],18);[horn('bronze',x+1.1*math.cos(a),y+1.1*math.sin(a),7.1,.7*math.cos(a),.7*math.sin(a),1.9,.22,.8) for a in np.linspace(0,2*PI,7)[:-1]]
    y=P[0][1];arch(0,y,0,3.2,4.6,2.2,5.6,7.2,ring='bronze',tooth=9);[ball('ember',s*1.6,y-1.15,6.1,.34,.14,.30) for s in(-1,1)];[horn('bronze',s*2.4,y,7.0,s*1.6,.6,4.6,.5,.9) for s in(-1,1)]
    for k in range(7):t=(k-3)*.7;horn('bronze',t,y-.4,7.1,0,-.3,1.2+.5*(3-abs(k-3))*.5,.2,.5)
    # the back: halls along a curve, each a little higher, spines on every ridge
    A=[(-6.4,-3.6),(-9.2,.4),(-6.6,5.2),(-.6,6.8),(5.4,5.2)];Zs=(5.0,7.4,10.0,12.8,15.6)
    A2=[(-3.2,-4.6)]+A+[(8.2,1.0)]
    for k,(p,q) in enumerate(zip(A2,A2[1:])):
        p=np.array(p);q=np.array(q);c=(p+q)/2;L=np.linalg.norm(q-p)+1.0;r=math.atan2(*(q-p)[::-1]);z=4.4+k*2.3;d=4.2;hall(c[0],c[1],L,d,0,z,4.2,rot=r,butt=False,ww=.44,wh=1.7);hall(c[0],c[1],L,d,0,z,4.2,rot=r+PI,butt=False,ww=.44,wh=1.7) if k in(2,3,4) else None
        for t in np.linspace(.1,.9,5):m=p+(q-p)*t;add('bronze',[(m[0]-.55*math.cos(r),m[1]-.55*math.sin(r),z+4.0),(m[0]+.55*math.cos(r),m[1]+.55*math.sin(r),z+4.0),(m[0]-.35*math.cos(r),m[1]-.35*math.sin(r),z+5.9),(m[0]+.10*math.sin(r),m[1]-.10*math.cos(r),z+4.0)],[(0,1,2),(1,3,2),(3,0,2)])
    # the head: a horned tower
    x,y=8.0,-1.2;lathe('stone',x,y,[(3.5,-.1),(3.0,3),(2.6,12),(2.6,19),(3.4,20.6),(3.4,21.6)],32);crenels(x,y,3.4,21.6,16,.7,.34)
    for z in(5,8.4,11.8,15.2):[window(x+2.75*math.cos(a),y+2.75*math.sin(a),z,.5,1.7,a) for a in LIT]
    [horn('bronze',x+3.1*math.cos(a),y+3.1*math.sin(a),21,1.7*math.cos(a),1.7*math.sin(a),7.2,.55,1.0) for a in np.linspace(.4,2*PI+.4,7)[:-1]];lathe('bronze',x,y,[(1.0,21.6),(.8,22.8),(2.2,24.2),(2.4,24.7)],20);flames(x,y,24.4,2.0);lamp((x-1.5,y-3.2,26.5),900,(1,.5,.18));banner(x,y-2.65,18.6,2.0,5.2,off=.4)
    x,y=-9.4,5.4;rtower(x,y,1.5,-.1,17,rh=8,fl=True,ban=2.4)
def moon():
    # House Moon: a white crescent of arches round a still pool, silver domes, and slim towers at its two tips.
    style((1.40,1.48,1.78),(1.25,1.36,1.70),(1.1,1.18,1.42));n=11;cx,cy=0,.2;R=[(cx+12.2*math.cos(a),cy+8.6*math.sin(a)) for a in np.linspace(-.62,PI+.62,n)];yard(poly(28,13.4,9.8),.05);pool(0,-1.4,6.4,4.3)
    for p,q in zip(R,R[1:]):
        c=((p[0]+q[0])/2,(p[1]+q[1])/2);k=1-3.0/12;arcade((q[0]*.78,(q[1]-cy)*.74+cy),(p[0]*.78,(p[1]-cy)*.74+cy),0,4.6,2)
        L=math.dist(p,q);r=math.atan2(q[1]-p[1],q[0]-p[0]);m=(c[0]*.90,(c[1]-cy)*.88+cy);box('stone',(m[0],m[1],0),(L*.98,2.6,7.8),r);[window(m[0]+math.sin(r)*s*1.32+math.cos(r)*u,m[1]-math.cos(r)*s*1.32+math.sin(r)*u,5.3,.5,1.7,r-s*PI/2) for s in(-1,1) for u in(-1.1,1.1)];gable(m[0],m[1],L*1.06,2.8,7.8,1.9,r,.35)
    for k in range(1,n-1,2):x,y=R[k];x*=.92;y=(y-cy)*.92+cy;lathe('stone',x,y,[(1.75,-.1),(1.6,1),(1.6,10.2),(1.9,10.6),(1.9,11)],24);[window(x+1.6*math.cos(a),y+1.6*math.sin(a),7.6,.42,1.7,a) for a in LIT];dome(x,y,1.75,11.1,2.0,10,fin='silver',onion=.05)
    for s,k in((1,0),(-1,n-1)):
        x,y=R[k];lathe('stone',x,y,[(1.7,-.1),(1.3,2.2),(1.1,17),(1.6,17.8),(1.6,18.6)],24);crenels(x,y,1.6,18.6,10,.4,.2);lathe('stone',x,y,[(.95,18.6),(.9,22.4)],18);[window(x+.92*math.cos(a),y+.92*math.sin(a),19.4,.4,1.8,a) for a in LIT];lathe('roof',x,y,[(1.35,22.2),(1.0,23.2),(.45,25.2),(.03,28)],20,False);crescent(x,y,28.7,.8,'silver');[window(x+1.2*math.cos(a),y+1.2*math.sin(a),z,.36,1.4,a) for z in(6,10,14) for a in(-1.57,-.3)];banner(x,y-1.25,16.4,1.2,4.2,off=.2)
    x,y=0,7.6;lathe('stone',x,y,[(5.0,-.1),(4.6,1.2),(4.6,13.4),(4.9,13.8),(4.9,14.2)],36);[window(x+4.6*math.cos(a),y+4.6*math.sin(a),z,.6,h,a) for z,h in((3.0,3.0),(9.6,2.4)) for a in np.linspace(-PI,.2,13)];dome(x,y,4.7,14.3,5.2,16,fin='silver',lantern=.95);crescent(x,y,25.4,1.5,'silver')
    for a in(-2.6,-.55):rtower(x+5.6*math.cos(a),y+3.6*math.sin(a),1.2,-.1,18,rh=6.4,ban=0)
def wolf():
    # House Wolf: longhouses behind a stockade of sharpened logs, carved gables, and the king's hall over them all.
    style((.98,.88,.72),(.8,.7,.55),(.72,.62,.46));P=poly(12,14.0,9.8);slab(poly(12,13.4,9.2),-.1,.7,'earth',1.09,'earth');palisade(P,0,3.8,gap=(0,),gate=2.0)
    for s in(-1,1):
        lathe('log',s*2.3,-9.6,[(.55,0),(.48,6.8)],10);horn('bone',s*2.3,-9.6,6.6,s*1.0,-.6,2.2,.34,.9);ball('timber',s*2.3,-9.9,6.6,.62,.9,.7);[horn('timber',s*2.3+i*.35,-9.5,7.1,0,.1,.9,.2,.4) for i in(-1,1)]
    box('beam',(0,-9.6,4.6),(5.2,.7,.7));banner(0,-9.9,4.6,1.7,2.0);[lathe('cloth',s*3.8,-10.0,[(.02,1)],6,False) for s in(-1,1)]
    slab(rect(9.6,4.6,.2,3.4),.4,3.4,out=1.05,top='floor');stairs([(0,-3.6,.7),(0,-1.2,3.4)],3.0);longhouse(.2,3.4,17.6,7.4,3.4,8.8,6.6,tier=1,wins=7)
    longhouse(-9.0,-3.4,5.0,3.0,.7,3.2,3.2,rot=PI/2);longhouse(9.2,-3.6,5.0,3.0,.7,3.2,3.2,rot=PI/2);longhouse(-4.8,-5.6,3.6,2.4,.7,2.5,2.4);longhouse(5.0,-5.8,3.6,2.4,.7,2.5,2.4)
    def watch(x,y,z,f=0):
        for i in(-1,1):
            for j in(-1,1):lathe('log',x+i*1.25,y+j*1.25,[(.34,0),(.28,z+3.2)],8)
        for q in np.arange(2,z-1,2.6):[box('beam',(x,y+j*1.25,q),(2.9,.22,.26)) for j in(-1,1)];[box('beam',(x+i*1.25,y,q),(.22,2.9,.26)) for i in(-1,1)]
        box('beam',(x,y,z),(3.8,3.8,.35));palisade(rect(1.75,1.75,x,y),z+.2,1.1);pyramid(x,y,3.4,3.4,z+3.3,3.8,.5,eave='beam',fin=False);horn('bone',x,y,z+6.6,.5,-.3,1.5,.2,.8)
        if f:flag(x,y,z+7)
    watch(-12.0,4.6,12.5,1);watch(12.2,4.4,10.0);sqtower(6.4,6.6,4.0,0,19.5,6.4,True,3.8)
    # the bonfire
    for k in range(7):a=k*.9;horn('log',.2+1.0*math.cos(a),-5.6+1.0*math.sin(a),.7,-.9*math.cos(a),-.9*math.sin(a),1.9,.18,.5)
    flames(.2,-5.6,.9,.8);lamp((.2,-6.4,3.2),260)
def crown():
    # House Crown: a royal palace, the same on both sides, round a court with a fountain, and a golden crown on its great tower.
    style((1.36,1.32,1.34),(1.45,1.42,1.45),(1.3,1.22,1.12));a,b=13.0,8.8;slab(rect(a+.4,b+.4),-.2,.6,out=1.02,top='floor');M=((1,0),(.86,.55),(.80,.78),(.30,1),(.02,1.02))
    def wing(x,y,w,d,z,h):
        box('stone',(x,y,.4),(w,d,z));box('trim',(x,y,z+.2),(w+.5,d+.5,.35));pyramid(x,y,w,d,z+.7,h,.25,False,prof=M);n=max(2,int(w/1.55));m=max(2,int(d/1.55))
        for q in np.arange(1.6,z-1.6,3.1):
            for k in range(n):window(x+((k+.5)/n-.5)*w*.95,y-d/2,q,.58,1.9,-PI/2)
            for k in range(m):window(x+w/2,y+((k+.5)/m-.5)*d*.95,q,.58,1.9,0)
        for k in range(n):
            if k%2==0:u=x+((k+.5)/n-.5)*w*.86;box('trim',(u,y-d/2-.05,z+.9),(.9,.5,1.5));window(u,y-d/2-.32,z+1.1,.44,1.1,-PI/2)
    wing(0,5.8,21,5.2,8.4,3.6);[wing(s*10.4,-.6,4.6,11.0,7.2,3.2) for s in(-1,1)]
    for s in(-1,1):
        for y,z in((-7.4,10.6),(6.6,13.2)):sqtower(s*11.6,y,3.6,.2,z,7.4,True,3.2,head=False,flare=.35)
        rtower(s*4.2,-b,1.3,.2,8.8,rh=5.4,ban=2.4,fl=True);box('stone',(s*6.6,-b,.4),(4.6,.8,3.2))
        for k in range(5):lathe('gold',s*(4.9+k*.85),-b,[(.10,3.5),(.10,4.4),(.02,5.0)],5,False)
        for u,v in((3.6,-.8),(3.6,-4.8)):slab(rect(1.5,1.3,s*u,v),.5,.85,'grass');ball('ivy',s*u,v,1.25,.5)
        lion(s*2.3,-b-1.6,-.1,.75,'gold')
    arch(0,-b-.1,.6,2.8,4.4,1.6,6.0,7.2);box('trim',(0,-b-.1,7.6),(6.6,2.0,.4));disc('gold',0,-b-1.0,6.7,.62)
    pool(0,-2.8,1.9,1.5,.5);lathe('trim',0,-2.8,[(.5,.6),(.2,1.0),(.2,1.9),(.9,2.2),(.95,2.4)],14);lathe('foam',0,-2.8,[(.25,2.3),(.18,3.4),(.45,3.7),(.02,3.9)],8,False)
    sqtower(0,5.0,6.4,.2,17.8,0,ban=5.0);lathe('stone',0,5.0,[(2.9,17.8),(2.7,23.2),(3.1,23.7),(3.1,24.2)],28);[window(2.75*math.cos(q),5+2.75*math.sin(q),19.2,.6,2.7,q) for q in np.linspace(-PI,.2,9)];crowntop(0,5.0,24.2,2.9)
    [rtower(i*3.2,5+j*3.2,.9,17,21.6,rh=4.0,levels=[]) for i in(-1,1) for j in(-1,1)]
def stone():
    # House Stone: ring inside ring of low, thick, round towers. Nothing here falls over. Two lions guard the way in.
    style((1.34,1.30,1.24),(1.18,1.14,1.05),(1.15,1.1,1.0));P=poly(8,12.0,8.8,0,.3);slab(poly(8,12.9,9.6,0,.3),-.2,1.4,out=1.07,top='floor');ring_wall(P,1.2,6.6,1.8,gap=(0,),gate=2.3)
    for k,(x,y) in enumerate(P):drum(x,y,2.35 if k>1 else 2.0,1.0,8.6,rows=1,ban=2.4 if k in(0,1,2,7) else 0);[lathe('roof',x,y,[(1.7,8.6),(1.6,9.3),(1.0,10.2),(.03,10.8)],24,False)] if k%2 else None
    y=P[0][1];arch(0,y-.4,1.3,2.8,3.8,2.2,5.0,7.0);ramp('floor',(0,y-4.4,0),(0,y-1.4,1.4),3.4);[lion(s*3.2,y-3.2,-.1,1.25) for s in(-1,1)]
    Q=poly(6,6.9,5.0,0,1.4);slab(poly(6,7.4,5.5,0,1.4),1.2,4.4,out=1.06,top='floor');ring_wall(Q,4.2,11.2,1.5,ban=(0,1,5))
    for k,(x,y) in enumerate(Q):drum(x,y,1.9,4.0,14.0+(k in(3,4))*2.2,rows=2,batter=.16);dome(x,y,1.75,14.2+(k in(3,4))*2.2,1.7,8)
    drum(0,1.6,4.1,4.4,20.0,rows=3,batter=.12,ban=5.0);lathe('stone',0,1.6,[(3.4,20),(3.4,22.4),(3.7,22.6)],30);[window(3.4*math.cos(a),1.6+3.4*math.sin(a),20.7,.5,1.3,a) for a in np.linspace(-PI,.3,11)];dome(0,1.6,3.6,22.8,3.0,14,lantern=.8);flag(0,1.6,28.0,2.8,2.4,1.3)
def char():
    # House Char: black walls round a burning forge. Melted iron runs through the court, and every tower ends in a blade.
    style((.24,.22,.25),(.36,.30,.31),(.30,.26,.27));P=poly(9,13.0,9.2,0,.2);yard(P,.12);ring_wall(P,0,6.4,1.1,gap=(0,),gate=2.2,ban=(1,8))
    for k,(x,y) in enumerate(P):
        if k>1:sqtower(x,y,2.5,-.1,9.2+(k%2)*1.6,8.6,flare=.25,spikes=True,ban=2.2 if k in(2,8) else 0)
    for p,q in zip(P,P[1:]+P[:1]):[spike(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,6.6,1.9,.22,'iron') for t in np.linspace(.16,.84,5)]
    y=P[0][1];arch(0,y,0,2.8,4.8,1.8,5.0,8.0,ring='iron');[spike(s*2.7,y,0,16,1.0) for s in(-1,1)];disc('ember',0,y-.95,6.7,.78,rays=14,rm='bronze')
    for p,q in(((-1.4,-1.0),(-4.8,-4.4)),((-4.8,-4.4),(-10.6,-4.2)),((1.6,-1.0),(5.0,-4.6)),((5.0,-4.6),(10.6,-3.8)),((-.0,-1.0),(-.0,-7.6))):
        p=np.array(p);q=np.array(q);c=(p+q)/2;L=np.linalg.norm(q-p);r=math.atan2(*(q-p)[::-1]);box('lava',(c[0],c[1],.1),(L+.5,.62,.12),r);[box('stone',(c[0]-math.sin(r)*s*.5,c[1]+math.cos(r)*s*.5,.1),(L,.28,.42),r) for s in(-1,1)]
    lamp((0,-4,1.5),200,(1,.35,.1));x,y=0,3.2;box('stone',(x,y,0),(8.6,6.6,15));gable(x,y,6.6,8.6,15,7.4,PI/2,.4)
    for i in(-1,1):
        for j in(-1,1):spike(x+i*4.5,y+j*3.5,0,27 if j>0 else 23,1.35)
    for q in(2.0,8.2):[window(x+k*2.0,y-3.3,q,.85,4.2,-PI/2,'ember') for k in(-1,0,1)];[window(x+4.3,y+k*1.9,q,.7,3.6,0,'ember') for k in(-1,1)]
    disc('ember',x,y-3.5,17.2,1.35,rays=18,rm='bronze');sqtower(x,y+1.2,4.2,15,26,12.5,True,4.4,flare=.25,spikes=True)
    for u,v,z in((-7.4,3.8,13.5),(7.2,4.6,15.5),(-8.0,-.4,10.5)):lathe('stone',u,v,[(1.6,0),(1.15,4),(.95,z-1),(1.15,z-.5),(1.15,z)],16);lathe('ember',u,v,[(.9,z+.02),(.02,z+.25)],12,False);lathe('iron',u,v,[(1.0,z*.6),(1.12,z*.6),(1.12,z*.6+.5),(1.0,z*.6+.5)],16,False);lamp((u,v-.8,z+1.2),80,(1,.4,.12))
    hall(8.2,-.8,5.4,3.6,0,5.4,4.6,rot=-1.2)
def ashborne():
    # House Ashborne: a shadow keep. Blank outer walls that show nothing, and behind them thin towers, flying arches and few lights.
    style((.44,.42,.44),(.34,.32,.34),(.38,.35,.34));P=poly(7,11.6,9.4,0,.6);yard(P,.12);n=7
    for k in range(n):
        p,q=P[k],P[(k+1)%n]
        if k==0:continue
        wall(p,q,0,8.2,1.3,slits=False);m=((p[0]+q[0])/2,(p[1]+q[1])/2);r=math.atan2(q[1]-p[1],q[0]-p[0]);[box('stone',(p[0]+(q[0]-p[0])*t+math.sin(r)*.9,p[1]+(q[1]-p[1])*t-math.cos(r)*.9,-.1),(.7,1.1,7.4),r,.12) for t in(.25,.5,.75)]
    for k in range(1,n):x,y=P[k];lathe('stone',x,y,[(1.5,-.1),(1.2,2),(1.15,10.4),(1.35,10.8)],8);cone(x,y,1.25,10.8,5.6,8)
    p,q=P[0],P[1];wall(p,(-1.6,p[1]),0,8.2,1.3,slits=False);wall((1.6,p[1]),q,0,8.2,1.3,slits=False);arch(0,p[1]-.2,0,1.6,5.2,1.8,4.0,9.4,glow=False);add('black',[(-.8,p[1]+.6,0),(.8,p[1]+.6,0),(.8,p[1]+.6,5.2),(-.8,p[1]+.6,5.2)],[(0,1,2,3)]);gable(0,p[1]-.2,1.8,4.0,9.4,4.6,PI/2,.3)
    # the nave with its flying arches
    x,y=-.6,2.4;box('stone',(x,y,0),(5.4,10.0,16.5));gable(x,y,10.0,5.4,16.5,8.6,PI/2,.4)
    for k in(-1,1):window(x+k*1.3,y-5,3.0,.62,7.5,-PI/2)
    window(x,y-5,12.4,1.3,5.6,-PI/2);lathe('gold',x,y-5.05,[(.02,20)],6,False)
    for s in(-1,1):
        for k in(-1,0,1):fly((x+s*6.0,y+k*3.2),(x+s*2.7,y+k*3.2),8.5,13.5)
        for k in(-1.5,-.5,.5,1.5):window(x+s*2.7,y+k*2.2,8.6,.5,4.4,0 if s>0 else PI) if k in(-1.5,.5) else None
    for u,v,r,z,h in((-3.7,-3.0,1.15,23.5,10.5),(2.5,-2.6,.95,19.0,9.0),(3.0,6.4,1.6,29.5,13.0),(-4.4,6.8,1.25,25,10.5),(6.6,3.2,1.1,16,8),(-8.0,2.0,1.0,14,7.5)):
        lathe('stone',u,v,[(r*1.35,-.1),(r*1.05,3),(r*.95,z-1.2),(r*1.25,z-.5),(r*1.25,z)],8);cone(u,v,r*1.1,z,h,8);[window(u+r*.95*math.cos(a),v+r*.95*math.sin(a),z-3.4,.30,1.9,a) for a in(-1.57,-.4)]
    flag(3.0,6.4,43.2,2.8,2.4,1.2);banner(-3.7,-4.1,20,1.2,5.4,off=.25);banner(x+2.72,y-3,11,0.01,.01) if 0 else None
def vein():
    # House Vein: a mining castle. Blue slate walls under copper roofs, a great wheel over the shaft, and blue crystal from below.
    style((.60,.78,1.08),(.52,.66,.90),(.62,.72,.88));P=rect(12.6,8.8);P=[(-12.6,-8.8),(12.6,-8.8),(12.6,5.0),(8.4,8.8),(-12.6,8.8)];yard(P,.12);ring_wall(P,0,5.4,1.1,gap=(0,),gate=2.4,ban=(1,))
    for x,y in(P[0],P[1],P[2],P[4]):drum(x,y,1.75,-.1,8.0,rows=1,batter=.2,ban=2.2 if y<0 else 0);dome(x,y,1.7,8.1,1.9,8,fin='copper')
    gatehouse(0,-8.7,.1,.92)
    # the donjon with a copper dome
    x,y=4.6,3.0;box('stone',(x,y,0),(8.4,6.6,14));[box('copper',(x,y,z),(8.7,6.9,.4)) for z in(4.6,9.4)];sqtower(x,y,7.4,8,18.2,0,ban=0);[window(x+k*1.8,y-3.3,z,.62,2.2,-PI/2) for k in(-1.5,-.5,.5,1.5) for z in(1.8,6.2,10.6)];[window(x+4.2,y+k*1.8,z,.62,2.2,0) for k in(-1,0,1) for z in(1.8,6.2)]
    lathe('stone',x,y,[(3.5,18),(3.3,21.2),(3.7,21.6)],28);[window(x+3.35*math.cos(a),y+3.35*math.sin(a),18.9,.5,1.7,a) for a in np.linspace(-PI,.3,10)];dome(x,y,3.6,21.7,4.4,14,fin='copper',lantern=.9);crystal(x,y,29.2,1.9,6);lamp((x,y-1.5,30),200,(.3,.6,1));banner(x,y-3.75,17.0,2.0,5.2,off=.3)
    for i in(-1,1):rtower(x+i*4.3,y-3.4,1.2,-.1,16.4,rh=5.6,ban=0)
    # the shaft, its wheel and the hoist house
    X,Y=-6.6,1.6;lathe('stone',X,Y-1.8,[(2.5,0),(2.5,.9),(2.1,.9),(2.0,.3)],20,False);yard(poly(20,2.05,2.05,X,Y-1.8),.32,'black');crystal(X+.9,Y-3.9,.1,1.3);crystal(X-2.9,Y-2.2,.1,1.6);lamp((X,Y-3,1.6),90,(.3,.6,1))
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
def shade():
    # House Shade: fighters' ground. Four bastions like clenched fists round an arena, and one lone watchtower behind.
    style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56));a,b=11.6,7.8;slab(rect(a+.6,b+.6),-.2,.5,out=1.02,top='floor');ring_wall(rect(a,b),.3,5.6,1.5,gap=(0,),gate=2.6,ban=(1,))
    for i in(-1,1):
        for j in(-1,1):
            x,y=i*a*.96,j*b*.92;sqtower(x,y,5.0,-.1,9.2 if j<0 else 11.6,0,b=4.4,band='bronze',ban=3.0)
            for k in range(4):ball('stone',x+(k-1.5)*1.28,y-2.7,(9.2 if j<0 else 11.6)-.4,.62,.62,.62)
    # the arena
    x,y=0,.8;z=5.6;lathe('stone',x,y,[(7.0,.3),(6.8,1.2),(6.8,z),(7.1,z+.2),(7.1,z+.6),(6.4,z+.6),(6.4,z-.6),(5.7,z-.6),(5.7,z-1.7),(5.0,z-1.7),(5.0,z-2.8),(4.3,z-2.8),(4.3,z-3.9),(3.7,z-3.9),(3.7,.75)],44,False);yard(poly(36,3.75,3.75,x,y),.78,'sand')
    for k in range(22):
        t=2*PI*k/22;box('bronze' if k%2 else 'stone',(x+6.75*math.cos(t),y+6.75*math.sin(t),z+.6),(.5,.5,1.0),t);
        if math.sin(t)<.45:window(x+6.85*math.cos(t),y+6.85*math.sin(t),1.4,.75,2.6,t,'hearth')
        if k%4==0:lathe('beam',x+6.75*math.cos(t),y+6.75*math.sin(t),[(.09,z+1.5),(.07,z+4.4)],6);banner(x+6.75*math.cos(t),y+6.75*math.sin(t),z+4.3,.9,1.8,-PI/2,off=.12)
    for s in(-1,1):lathe('cloth',x+s*1.2,y+.2*s,[(.34,.8),(.26,1.7),(.02,1.75)],8,False);ball('timber',x+s*1.2,y+.2*s,2.0,.24)
    g=-b;arch(0,g-.3,.5,3.0,4.2,2.0,6.4,7.0,ring='bronze',glow=False);add('bronze',[(-1.5,g+.4,.5),(1.5,g+.4,.5),(1.5,g+.4,4.7),(-1.5,g+.4,4.7)],[(0,1,2,3)]);[box('iron',(k,g+.3,.5),(.14,.14,4.0)) for k in(-1,-.0,1)];[ball('iron',k*.5+.0,g+.25,q,.12) for k in(-2,-1,1,2) for q in(1.4,2.5,3.6)]
    fist(0,g-.3,7.4,1.25);stairs([(0,g-3.4,0),(0,g-1.4,.5)],3.2);[brazier(s*3.7,g-1.7,0,.8) for s in(-1,1)]
    sqtower(5.4,b+.2,3.4,0,22.5,0,band='bronze',ban=4.2);box('stone',(5.4,b+.2,22.5),(2.6,2.6,3.0));pyramid(5.4,b+.2,2.8,2.8,25.5,4.6,.6);flag(5.4,b+.2,30.4)
    hall(-3.4,b-.2,9.0,4.0,.4,8.6,3.0)
D,OUT=sys.argv[1:3];SNOW=int(sys.argv[3]) if len(sys.argv)>3 else 0;PPU=float(sys.argv[4]) if len(sys.argv)>4 else 16;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 32
globals()[D]();picture(OUT,PPU,SPP,SNOW)

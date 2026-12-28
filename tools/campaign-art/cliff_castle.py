# python cliff_castle.py design(A|B|C) out-prefix [stage 1..3] [snow 0|1] [ppu] [samples]  -> out.png and out-roof.png
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import math,numpy as np
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cliff_kit import *
import cliff_kit as K
D,OUT=sys.argv[1:3];STAGE=int(sys.argv[3]) if len(sys.argv)>3 else 3;SNOW=int(sys.argv[4]) if len(sys.argv)>4 else 0;PPU=float(sys.argv[5]) if len(sys.argv)>5 else 14;SPP=int(sys.argv[6]) if len(sys.argv)>6 else 32
def inside(t,x,y):
    (cx,cy),(rx,ry)=t[0],t[1];return (abs((x-cx)/rx)**2.8+abs((y-cy)/ry)**2.8)**(1/2.8)
def terraces(h,x,y,T,edge=.16,rough=.10):
    for t in T:
        q=inside(t,x,y)+(fbm(x*.45+t[2],y*.45,3)-.5)*rough*2;f=1-smooth(1.0,1.0+edge,q);h=h+(t[2]-h)*f
    return h
def crag(x,y,peaks,amp=5):
    # peaks: x,y,height,reach,sharp ; the highest wins, cut by vertical ribs
    wx=x+(fbm(x*.16+3,y*.16,4)-.5)*7;wy=y+(fbm(x*.16+50,y*.16+9,4)-.5)*7;h=0
    for px,py,z,r,p in peaks:d=np.hypot(wx-px,(wy-py)*1.0)/r;h=np.maximum(h,z*np.clip(1-d,0,None)**p)
    n=ridged(x*.13+11,y*.10+4,5)-.42;n2=ridged(x*.42+20,y*.30+8,4)-.4
    return np.maximum(-1.5,h+n*np.minimum(amp,h*.45)+n2*np.minimum(1.6,h*.16)-1.2)
def forest(f,n,box_,T,lo=.6,hi=11,s=(1.5,2.7)):
    k=0
    for _ in range(n*40):
        if k>=n:break
        x=K.rng.uniform(box_[0],box_[1]);y=K.rng.uniform(box_[2],box_[3]);z=float(f(np.array(x),np.array(y)));g=max(abs(float(f(np.array(x+.6),np.array(y)))-z),abs(float(f(np.array(x),np.array(y+.6)))-z))
        if lo<z<hi and g<.75 and all(inside(t,x,y)>1.12 for t in T) and not(abs(x)<3.6 and y<3):tree(x,y,z-.2,K.rng.uniform(*s));k+=1
def ward(pts,z0,z1,r=1.35,up=2.6,roofs='cone',**k):
    # a curtain wall through the points with a tower at each, unless the point says None
    for a,b in zip(pts,pts[1:]):wall(a[:2],b[:2],z0-3,z1,ban=k.get('ban',0))
    for n,p in enumerate(pts):
        if len(p)>2:tower(p[0],p[1],p[2],z0-3.5,z1+p[3],p[4] if len(p)>4 else roofs,fl=len(p)>5 and p[5])
def keep(x,y,z,w,d,h,s=1,rows=3,spire=0):
    hall(x,y,w,d,z-1,z+h,3.6*s,rows=rows,nwin=max(3,int(w/1.7)),ww=.55*s,wh=1.7*s)
    for a in(-1,1):
        for b in(-1,1):tower(x+a*w/2,y+b*d/2,1.25*s,z-2,z+h+(2.4 if b<0 else 4.2)*s,rh=5*s)
    banner(x,y-d/2,z+h-.6,1.7*s,5.2*s,off=.3)
    if spire:tower(x+w*.10,y+d*.1,2.1*s,z+h-1,z+h+spire,rh=8.5*s,lit=(-2.3,-1.75,-1.2,-.7),fl=True,ban=3.2*s)
if D=='A':
    T=[((0,5.2),(13.5,6.6),1.5),((-7,15.5),(8.6,4.9),10.5),((7.4,22.5),(8.2,4.8),19.5),((-2.5,32),(9.4,6.0),30)][:{1:2,2:3,3:4}[STAGE]]+[((17.6,14.6),(2.5,2.3),15.5)]
    P=[(-2,36,48,30,1.25),(-13,26,30,19,1.2),(12,29,36,21,1.15),(18,14,21,9.5,.8),(-20,17,15,13,1.2),(21,24,20,13,1.2),(0,14,14,20,1.0)]
    f=lambda x,y:terraces(crag(x,y,P)*smooth(-3.5,7,y+abs(x)*.10),x,y,T)
    gatehouse(0,-1.4,1.3)
    for s in(-1,1):ward([(s*4.1,-1.3),(s*9.0,.6,1.35,1.6),(s*13.0,5.6,1.5,3.4)],1.5,6.4)
    hall(-7.2,5.0,5,3,1.5,5.0,2.2);hall(7.6,5.4,4.2,3,1.5,4.6,2.0,rot=.12);hall(2.2,8.4,3.2,2.6,1.5,5,1.9)
    ward([(-15.0,16.4,1.45,4.5),(-12.0,11.4,1.35,2.4),(-6.2,10.3),(-.6,11.6,1.6,6.2,'cone',True)],10.5,14.6,ban=1)
    hall(-8.0,16.6,8.4,4.2,10.5,16.8,3.4,rows=1,ww=.6,wh=2.8)
    stairs([(10.6,8.4,1.6),(11.6,11.6,5.2),(5.0,12.6,8.4),(.8,14.2,10.5)])
    if STAGE>1:
        ward([(-.8,22.6,1.3,2.6),(2.6,18.2),(8.2,17.4,1.5,3.2),(13.2,19.0),(15.4,23.2,1.55,5.6,'cone',True)],19.5,23.4,ban=1)
        hall(7.6,23.6,7.2,4.0,19.5,25.4,3.8,rows=1,ww=.6,wh=2.8);tower(11.9,24.6,1.6,18,31.5,rh=7.5,fl=True)
        bridge((13.6,18.6),(17.4,15.2),19.0,1,1.7,.7,foot=lambda x,y:10);tower(17.7,14.6,1.9,12,24.5,rh=6.6,fl=True,ban=2.6)
        stairs([(-2.6,17.6,10.6),(-3.6,20.8,15),(-.2,21.6,19.5)])
    if STAGE>2:
        ward([(-11.6,33,1.5,4.6),(-8.6,27.4,1.4,2.6),(-2.4,26.0),(3.4,27.0,1.4,3.0),(6.8,32.4,1.5,5.4)],30,33.8,ban=1)
        keep(-2.4,33,30,8.6,5.6,12.5,1.08,3,spire=9.5)
        stairs([(3.6,25.8,19.6),(6.6,28.6,25),(4.2,30,30)])
    else:tower(-7,24.5,1.8,14,27.5,rh=6.5,fl=True) if STAGE>1 else None
    forest(f,70,(-26,24,-4,26),T)
    view=(-27,27,-5,78);X=(-30,30,-7,60)
if D=='B':
    T=[((-11,4.6),(9.0,5.8),1.5),((-12.5,20),(7.6,6.4),21),((12.2,21.5),(8.6,6.8),25),((12.5,8.5),(5.6,3.6),9)]
    P=[(-13,21,34,15.5,.72),(13,23,40,17,.72),(0,46,44,24,1.1),(-24,14,14,11,1.1),(25,16,16,12,1.1),(13,8,13,9,.8),(-11,4,3,12,.6)]
    gorge=lambda x,y:1-.95*np.exp(-np.abs((x-.4)/4.6)**3)*smooth(29.5,28.2,y)
    f=lambda x,y:terraces(np.where((np.abs(x-.4)<5)&(y>28),np.minimum(crag(x,y,P,4),27+(y-29)*2.6+np.abs(x-.4)*1.2),crag(x,y,P,4))*smooth(-4,5,y+abs(x)*.05)*gorge(x,y),x,y,T,.13)
    # the falls: over the lip, down the gorge, into a pool among the rocks
    path=[(31,28.3),(29.2,27.6),(28.3,26.0),(27.7,20),(27.2,12),(26.6,5),(25.4,2.2),(19,1.7),(12,1.2),(6,.9),(2.2,.6)];V=[];F=[]
    for (ya,za),(yb,zb) in zip(path,path[1:]):
        for k in range(8):
            q=k/8;y=ya+(yb-ya)*q;z=za+(zb-za)*q;w=1.7+.10*max(0,28-z)*.5+(0 if y>20 else (20-y)*.05);V+=[(.4+u*w,y-.35*(1-u*u),z+.12*math.sin(k*2+u*5)) for u in(-1,-.5,0,.5,1)]
    m=len(V)//5
    for k in range(m-1):F+=[(5*k+j,5*k+5+j,5*k+6+j,5*k+1+j) for j in range(4)]
    add('water',V,F);lathe('water',.4,3.4,[(.1,.75),(3.9,.72)],24,False)
    for a in np.linspace(math.pi*.95,math.pi*2.05,12):box('floor',(.4+4.1*math.cos(a),3.4+3.6*math.sin(a),-.6),(1.3,1.0,1.5+.5*math.sin(a*7)),a*3,.2)
    gatehouse(-11,-1.6,1.3);ward([(-15.1,-1.4),(-19.6,3.4,1.4,3)],1.5,6);ward([(-6.9,-1.4),(-3.2,2.6,1.4,3.6)],1.5,6);hall(-15,5.6,4.4,3,1.5,5,2.1);hall(-7.6,5.6,4,2.8,1.5,4.8,2)
    ward([(7.2,9.4,1.4,3.2),(9.2,5.4),(15.6,5.2,1.5,2.4,'cone',True),(18.2,9.4)],9,12.8,ban=1);hall(12.6,9.4,5,3,9,13,2.4)
    ward([(-20,21,1.5,4.4),(-17.6,14.6,1.35,2.6),(-11.6,13.4),(-6.0,15.6,1.7,7.5,'cone',True)],21,25.2,ban=1)
    hall(-13,21.6,8,4.4,21,28,3.8,ww=.6,wh=3);tower(-16.4,24.6,2.0,19,38,rh=8.5,fl=True,ban=3)
    ward([(4.6,17,1.75,8.5,'cone',True),(10.4,14.6),(16.4,15.2,1.4,2.8),(20.6,21.4,1.5,5)],25,29.2,ban=1)
    keep(12.6,23,25,8.8,5.8,12.5,1.08,3,spire=10)
    bridge((-5.2,17.6),(4.2,18.4),24.2,1,2.8,1.2,foot=lambda x,y:14,rise=4.6)
    bridge((-3.0,4.4),(7.0,8.6),7.4,2,1.9,.8,foot=lambda x,y:0,z2=9.2)
    ff=f;forest(lambda x,y:np.where(np.abs(x-.4)<5.4,-5,ff(x,y)),60,(-28,28,-4,20),T)
    view=(-29,29,-5,78);X=(-33,33,-8,62)
if D=='C':
    T=[((0,2.4),(14.5,5.4),2.6),((0,20.5),(16.5,5.6),30),((0,30),(9.6,6.2),37)]
    P=[(0,34,50,33,1.0),(-20,20,30,16,.9),(20,21,33,17,.9),(-27,12,14,10,1),(27,12,15,10,1)]
    def f(x,y):
        h=crag(x,y,P,5)*smooth(3.5,12,y+abs(x)*.03+(fbm(x*.3,y*.1,3)-.5)*3);h=np.maximum(h,crag(x,y,[(0,2,3.5,24,.7)],1));h=terraces(h,x,y,T)
        # the carved bay for the great gate
        b=smooth(6.4,5.6,abs(x))*smooth(16.2,15.6,y);return h+(np.minimum(h,2.6)-h)*b
    # facade
    fy=11.4;W=5.8;H=24
    P2=[(-W,0),(-3.6,0),(-3.6,10)]+[(3.6*math.cos(t),10+5.6*math.sin(t)) for t in np.linspace(math.pi,0,17)[1:-1]]+[(3.6,10),(3.6,0),(W,0),(W,H),(0,H+4.6),(-W,H)]
    add('stone',[(a,fy,2.4+b) for a,b in P2],[tuple(range(len(P2)))]);add('black',[(-3.7,fy+3.4,2.4),(3.7,fy+3.4,2.4),(3.7,fy+3.4,19),(-3.7,fy+3.4,19)],[(0,1,2,3)]);lamp((0,fy+1.6,8.5),900);
    for q in(-1,1):box('dark',(q*3.0,fy+2.6,2.4),(.2,2.6,8.5),-q*.35)
    for k in range(4):lathe('trim',(-1.35 if k%2 else 1.35)*(1+(k//2)*.7),fy+3.1,[(.3,2.4),(.22,3),(.22,9),(.34,9.6)],10)
    add('ember',[(-1.0,fy+3.35,2.4),(1.0,fy+3.35,2.4),(1.0,fy+3.35,5.6),(0,fy+3.35,6.8),(-1.0,fy+3.35,5.6)],[(0,1,2,3,4)])
    add('floor',[(-3.7,fy,2.45),(3.7,fy,2.45),(3.7,fy+3.4,2.45),(-3.7,fy+3.4,2.45)],[(0,1,2,3)])
    for q in(-1,1):
        for s in(0,1,2):window(q*3.55,fy+.7+s*1.0,6.5,.6,2.4,math.pi/2+q*math.pi/2,'ember',False);box('stone',(q*3.65,fy+1.7,2.4),(.5,3.4,14),0)
    for k,(r,d) in enumerate(((3.6,.0),(4.15,-.28),(4.7,-.56))):
        for a,b in zip(np.linspace(0,math.pi,20),np.linspace(0,math.pi,20)[1:]):
            m=(a+b)/2;box('trim',(r*1.03*math.cos(m),fy+d,12.3+(r*1.03+2.0)*math.sin(m)-.2),(.62,.7,.62))
        for s in(-1,1):lathe('trim',s*(r+.1),fy+d,[(.42,2.4),(.42,3),(.28,3.2),(.28,11.8),(.42,12.1),(.42,12.6)],12)
    for q in(-1,1):
        box('stone',(q*5.9,fy-.4,2.4),(1.5,1.8,H+.4),0);cone(q*5.9,fy-.4,.9,2.8+H,5)
        # a stone guardian, leaning on a sword
        x,y=q*9.6,7.6;box('stone',(x,y,1.6),(4.4,4.0,2.4),0,.2)
        lathe('statue',x,y,[(1.75,4),(1.55,6.5),(1.25,10),(1.15,12),(1.65,14.2),(1.75,15.2),(1.3,16.0),(.55,16.3),(.62,16.6),(.80,17.4),(.72,18.4),(.40,19.1),(.05,19.4)],22)
        for s in(-1,1):lathe('statue',x+s*1.55,y-.05,[(.75,14.0),(.85,14.7),(.6,15.4),(.05,15.6)],12);box('statue',(x+s*1.05,y-1.0,11.4),(.75,1.7,3.0),s*.35)
        box('statue',(x,y-1.75,4.1),(.62,.24,7.9));box('statue',(x,y-1.75,11.9),(2.3,.34,.42));lathe('statue',x,y-1.75,[(.2,12.2),(.2,13.3),(.36,13.5),(.05,14)],8);box('gold',(x,y-.86,17.35),(.95,.12,.2))
        banner(q*5.9,fy-1.3,24.5,1.3,8.5,off=.12)
    for k in range(5):window(-3.2+k*1.6,fy,20.2,.62,2.4,-math.pi/2)
    banner(0,fy,26.6,1.6,3.4,off=.2)
    for k in range(9):box('floor',(0,10.6-k*.62,2.62-k*.02),(8.2+k*.25,.66,.9-k*.09))
    rngp=np.linspace(4.6,-4.2,11)
    for a,b in zip(rngp,rngp[1:]):
        for q in range(5):box('floor',((q-2)*1.15+.2*math.sin(a*9+q),(a+b)/2,2.35-(.0 if a>-2 else (-2-a)*.5)),(1.08,.84,.42),.03*math.sin(q*5+a*3))
    # galleries cut into the cliff
    for q in(-1,1):
        for r,(z,n) in enumerate(((13,4),(18.5,5),(24,4))):
            for k in range(n):
                x=q*(8.2+k*1.75);yy=8.
                while float(f(np.array(x),np.array(yy)))<z+1.2 and yy<30:yy+=.15
                window(x,yy-.35,z,.72,1.9,-math.pi/2);box('trim',(x,yy-.2,z-.35),(1.5,1.0,.3))
    ward([(-16,21.6,1.6,5.5,'cone',True),(-13.0,15.8,1.5,3.4),(-6.6,14.9),(0,14.6),(6.6,14.9),(13.0,15.8,1.5,3.4),(16,21.6,1.6,5.5,'cone',True)],30,34,ban=1)
    tower(-6.2,15.0,1.7,25,40.5,rh=6.5);tower(6.2,15.0,1.7,25,40.5,rh=6.5)
    hall(-10.4,21.4,6.6,3.8,30,35.6,3.2,ww=.55,wh=2.4);hall(10.4,21.4,6.6,3.8,30,35.6,3.2,ww=.55,wh=2.4)
    keep(0,30.6,37,9.4,6,11,1.1,3,spire=10)
    for s in(-1,1):ward([(s*15.0,2.2,1.6,3.4,'cone',True),(s*11.6,-2.0),(s*6.4,-2.8,1.4,2.0)],2.2,6)
    ff=f;f2=lambda x,y:np.where((np.abs(x)<8),-5,ff(x,y));forest(f2,55,(-31,31,-5,16),T,.6,9)
    view=(-31,31,-6,84);X=(-34,34,-8,58)
base_f=f
heightfield('rock',f,*X,n=560,cut=lambda x,y,z:z>-.9)
build(SNOW);scene(view,PPU,SPP);render(OUT+'.png',OUT+'-roof.png')
print('VIEW',view)

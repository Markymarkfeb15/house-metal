# Grander regular castles, modelled with the mountain castles' own kit so they share stone, roofs, windows and light.
# python grand_castle.py design(A|B|C) out-prefix [stage 1..3] [snow 0|1] [ppu] [samples] [stone]  -> out.png and out-roof.png
# Units are the castle painter's native units: x right, y away, the ground at 0. The whole plan is turned 24 degrees like every castle on the map.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import math,numpy as np
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cliff_kit import *
import cliff_kit as K
D,OUT=sys.argv[1:3];STAGE=int(sys.argv[3]) if len(sys.argv)>3 else 2;SNOW=int(sys.argv[4]) if len(sys.argv)>4 else 0;PPU=float(sys.argv[5]) if len(sys.argv)>5 else 16;SPP=int(sys.argv[6]) if len(sys.argv)>6 else 32;STONE=sys.argv[7] if len(sys.argv)>7 else 'warm'
LIT=(-2.35,-1.57,-.75,-.05)
def ramp(mat,p,q,w,base=-.2):
    # a sloping block from p to q (x,y,z), its foot at base
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=math.hypot(d[0],d[1]);nx,ny=-d[1]/L*w/2,d[0]/L*w/2;V=[]
    for m in(p,q):V+=[(m[0]-nx,m[1]-ny,m[2]),(m[0]+nx,m[1]+ny,m[2]),(m[0]-nx,m[1]-ny,base),(m[0]+nx,m[1]+ny,base)]
    add(mat,V,[(0,4,5,1),(2,6,4,0),(1,5,7,3),(0,1,3,2),(4,6,7,5)])
def pyramid(x,y,a,b,z,h,flare=.5,fin=True):
    # a square roof with flared eaves
    P=[(1,0),(.80,.12),(.50,.45),(.22,.80),(.02,1)];V=[]
    for s,t in P:
        for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):V.append((x+i*(a/2+flare)*s,y+j*(b/2+flare)*s,z+h*t))
    F=[];U=[]
    for k in range(4):
        for i in range(4):
            j=(i+1)%4;F.append((k*4+i,k*4+j,k*4+4+j,k*4+4+i));w=a if i%2==0 else b;s,t=P[k];s2,t2=P[k+1];U.append([(-w/2*s,h*t),(w/2*s,h*t),(w/2*s2,h*t2),(-w/2*s2,h*t2)])
    add('roof',V,F,U);box('trim',(x,y,z-.22),(a+2*flare,b+2*flare,.2))
    if fin:lathe('gold',x,y,[(.06,z+h-.3),(.18,z+h+.05),(.05,z+h+.3),(.02,z+h+.9)],8,False)
def sqtower(x,y,a,z0,z1,roof=6,fl=False,ban=0,b=None,top=.0):
    # a square tower: a battered foot, corner buttresses, a corbelled head with battlements, then a set-back roof
    b=b or a;H=z1-z0;box('stone',(x,y,z0),(a+.9,b+.9,min(2.6,H*.22)),0,.22);box('stone',(x,y,z0),(a,b,H))
    for i in(-1,1):
        for j in(-1,1):box('stone',(x+i*a/2,y+j*b/2,z0),(.62,.62,H-1.5),0,.03)
    for z in(z0+H*.36,z0+H*.68):box('trim',(x,y,z),(a+.24,b+.24,.18))
    hd=.55;box('stone',(x,y,z1-1.35),(a+2*hd,b+2*hd,1.35))
    for s,L,dx,dy in((-1,a,1,0),(1,b,0,1)):
        n=max(3,int(L/.75))
        for k in range(n+1):
            t=(k/n-.5)*(L+hd)
            for q in(-1,1):box('trim',(x+(t if dx else q*(a/2+hd*.5)),y+(t if dy else q*(b/2+hd*.5)),z1-1.95),((.24,hd,.62) if dx else (hd,.24,.62)))
        n=max(3,int((L+2*hd)/1.0))
        for k in range(n):
            t=((k+.5)/n-.5)*(L+2*hd)
            for q in(-1,1):box('stone',(x+(t if dx else q*(a/2+hd-.14)),y+(t if dy else q*(b/2+hd-.14)),z1),(((L+2*hd)/n*.56,.28,.62) if dx else (.28,(L+2*hd)/n*.56,.62)))
    if roof:
        h=.9+top;box('stone',(x,y,z1),(a*.82,b*.82,h));pyramid(x,y,a*.82,b*.82,z1+h,roof,.42)
        if fl:flag(x,y,z1+h+roof+.3)
    elif fl:flag(x,y,z1)
    n=max(1,int(a/1.7));m=max(1,int(b/1.7));z=z1-3.9;q=0
    while z>z0+2.6:
        for k in range(n):window(x+((k+.5)/n-.5)*a*.8,y-b/2,z,.42,1.35,-math.pi/2)
        for k in range(m):window(x+a/2,y+((k+.5)/m-.5)*b*.8,z,.42,1.35,0)
        z-=3.4;q+=1
    if ban:banner(x,y-b/2,z1-1.9,a*.42,ban,off=.2)
def rtower(x,y,r,z0,z1,**k):k.setdefault('lit',LIT);tower(x,y,r,z0,z1,**k)
def ring_wall(P,z0,z1,t=1.0,gap=None,ban=0):
    n=len(P)
    for k in range(n):
        if gap is not None and k in gap:continue
        # corners run the other way round, so the battlements stand on the outside
        wall(P[k],P[(k+1)%n],z0,z1,t,ban=ban if k in(0,1,n-1) else 0)
def yard(P,z,mat='floor'):add(mat,[(x,y,z) for x,y in P],[tuple(range(len(P)))])
def rect(a,b,x=0,y=0):return [(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b)]
def house(x,y,w,d,h,rot=0,z=0):hall(x,y,w,d,z,z+h,h*.95,rot=rot,butt=False,ww=.34,wh=.95)
def greatkeep(x,y,z,w,d,h,r=1.5,rows=3,spire=0,rh=5.4,up=2.6,s=1.):
    # the palace block: tall lit windows on both seen faces, round towers at its corners, and a spire over the roof
    hall(x,y,w,d,z-.5,z+h,4.0*s,rows=rows,nwin=max(3,int(w/1.7)),ww=.56*s,wh=1.75*s)
    for q in range(rows):
        for k in(-1,1):window(x+w/2,y+k*d*.24,z+h-(q+1)*(1.75*s+.75)+.25,.56*s,1.75*s,0)
    for i in(-1,1):
        for j in(-1,1):rtower(x+i*w/2,y+j*d/2,r,z-.5,z+h+(up if j<0 else up+2.2),rh=rh)
    banner(x,y-d/2,z+h-.6,1.7*s,5.0*s,off=.3)
    if spire:rtower(x+w*.06,y+d*.12,r*1.55,z+h-1,z+h+spire,rh=spire*.95,fl=True,ban=3.0*s)
if D=='A':
    # The royal keep: a square curtain with a tower at every corner, and a palace tower rising out of the middle of it.
    a,b=12.6,8.7;yard(rect(a,b),.12);box('trim',(0,0,-.1),(2*a+1.8,2*b+1.8,.35))
    wz=5.6 if STAGE>1 else 4.6
    ring_wall(rect(a,b),0,wz,1.1,gap=(0,),ban=1);wall((-a,-b),(-4.2,-b),0,wz,1.1,ban=1);wall((4.2,-b),(a,-b),0,wz,1.1,ban=1)
    gatehouse(0,-b+.2,.1,1.08 if STAGE>1 else .9)
    for i in(-1,1):
        for j in(-1,1):rtower(i*a,j*b,1.75,-.1,wz+(3.2 if j<0 else 4.6)+(1.6 if STAGE>2 else 0),rh=6.2,fl=j<0 and STAGE>2,ban=2.6)
    if STAGE==1:greatkeep(0,2.9,.1,8.6,5.4,8.2,1.25,2,0,4.6,1.8);house(-8.6,2.5,3.2,5.2,2.8,math.pi/2);house(8.8,-2.4,3.2,4.4,2.6,math.pi/2)
    else:
        greatkeep(.4,2.7,.1,10.2,6.4,13.2 if STAGE==2 else 15.6,1.55,3 if STAGE==2 else 4,9.5 if STAGE==2 else 13.5,6.2,2.8)
        house(-9.2,1.2,3.4,7.4,4.0,math.pi/2);house(9.6,-1.6,3.2,6.0,3.6,math.pi/2);house(-5.6,-5.2,3.6,2.6,2.6)
        if STAGE>2:
            for x in(-6.3,6.3):rtower(x,-b,1.45,-.1,wz+3.0,rh=5.2);rtower(x,b,1.45,-.1,wz+5.2,rh=5.6)
            rtower(-9.0,5.6,1.9,-.1,18.5,rh=7.6,fl=True,ban=2.6);rtower(9.4,5.2,1.7,-.1,15.5,rh=6.8,fl=True,ban=2.6)
    view=(-19,19,-12,{1:28,2:44,3:54}[STAGE])
if D=='B':
    # The water fortress: a wide moat, a drawbridge, a low outer ring and a high inner ring of great square towers round a long roofed palace.
    a,b=13.2,9.2;m=3.0;P=rect(a+m,b+m)
    yard(P,.02,'moat')
    for p,q in zip(P,P[1:]+P[:1]):
        p=np.array(p);q=np.array(q);d=q-p;L=np.hypot(*d);r=math.atan2(d[1],d[0]);n=int(L/1.5)
        for k in range(n):c=p+d*((k+.5)/n);box('stone',(c[0],c[1],-.3),(L/n*.985,.8,.72+.10*math.sin(k*5.1)),r)
        box('stone',(p[0],p[1],-.3),(1.15,1.15,1.25))
    box('stone',(0,0,-.4),(2*a+1.2,2*b+1.2,1.3),0,.5);yard(rect(a,b),1.0);Z=.9
    oz=Z+3.6;iz=Z+(8.4 if STAGE>1 else 5.6)
    ring_wall(rect(a,b),Z-.3,oz,1.0,gap=(0,),ban=0);wall((-a,-b),(-3.2,-b),Z-.3,oz,1.0);wall((3.2,-b),(a,-b),Z-.3,oz,1.0)
    for i in(-1,1):
        for j in(-1,1):rtower(i*a,j*b,1.8,Z-1.2,oz+1.7,roof=None,ban=0,fl=STAGE>1)
        if STAGE>1:rtower(i*a,0,1.45,Z-1.2,oz+1.4,roof=None)
    for s in(-1,1):sqtower(s*3.0,-b,2.7,Z-1.2,oz+4.2,3.6,ban=2.4)
    A=[(-1.7,0),(-1.2,0),(-1.2,2.3)]+[(1.2*math.cos(t),2.3+1.2*math.sin(t)) for t in np.linspace(math.pi,0,9)[1:-1]]+[(1.2,2.3),(1.2,0),(1.7,0),(1.7,5.2),(-1.7,5.2)];n=len(A)
    add('stone',[(x,-b-.6,Z+z) for x,z in A]+[(x,-b+.8,Z+z) for x,z in A],[tuple(range(n))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]);add('ember',[(-1.1,-b+.5,Z),(1.1,-b+.5,Z),(1.1,-b+.5,Z+2.4),(-1.1,-b+.5,Z+2.4)],[(0,1,2,3)]);banner(0,-b-.6,Z+5,1.2,1.5)
    # the drawbridge with its chains
    ramp('plank',(0,-b-m-1.0,.5),(0,-b-.5,Z+.05),2.4,.25)
    for s in(-1,1):
        for k in range(12):t=k/11;box('dark',(s*1.15,-b-.7-(m+.2)*t,Z+4.4-3.9*t),(.13,.32,.17))
    c,d=9.0,6.3;y0=.9
    ring_wall(rect(c,d,0,y0),Z,iz,1.2,ban=1)
    T=5.0 if STAGE<3 else 7.4;S=3.7 if STAGE>1 else 3.0
    for i in(-1,1):
        for j in(-1,1):sqtower(i*c,y0+j*d,S,Z,iz+T*(.62 if j<0 else 1),4.4 if STAGE<3 else 5.6,fl=j>0,ban=3.4)
    hall(0,y0+.6,12.4,6.2,Z,iz+1.6,5.6 if STAGE>1 else 4.0,rows=1,ww=.6,wh=1.9)
    if STAGE>1:sqtower(0,y0+3.6,4.6,Z,iz+(9.5 if STAGE==2 else 14),6.6 if STAGE==2 else 8.4,True,4.2)
    if STAGE>2:
        for s in(-1,1):sqtower(s*4.6,y0-d,2.5,Z,iz+3.4,4.4,ban=2.6)
    view=(-22,22,-16,{1:26,2:35,3:43}[STAGE])
if D=='C':
    # The hill citadel: stone terraces climbing out of the plain, houses behind the first wall, the palace at the very top.
    def terrace(a,b,x,y,z0,z1,cut=2.4):
        P=[(x-a+cut,y-b),(x+a-cut,y-b),(x+a,y-b+cut),(x+a,y+b-cut),(x+a-cut,y+b),(x-a+cut,y+b),(x-a,y+b-cut),(x-a,y-b+cut)];n=8;Q=[(x+(p-x)*1.045,y+(q-y)*1.055) for p,q in P]
        add('stone',[(p,q,z0) for p,q in Q]+[(p,q,z1) for p,q in P],[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],[[(0,z0),(math.dist(P[k],P[(k+1)%n]),z0),(math.dist(P[k],P[(k+1)%n]),z1),(0,z1)] for k in range(n)]);yard(P,z1);return P
    P1=terrace(14.0,9.6,0,0,-.2,1.6,3.0);z1,z2,z3=1.6,7.4,13.6
    ring_wall(P1,z1-.4,z1+2.5,.9,gap=(0,));wall(P1[0],(-3.4,-9.6),z1-.4,z1+2.5,.9);wall((3.4,-9.6),P1[1],z1-.4,z1+2.5,.9)
    gatehouse(0,-9.4,1.2,.86);ramp('floor',(0,-12.6,0),(0,-10.2,1.4),2.8)
    for k in(2,3,4,5,6,7) if STAGE>1 else (3,6):rtower(*P1[k],1.25,0,z1+4.0,rh=4.2)
    # the town behind the first wall
    for x,y,w,h,r in((-11.4,-4.6,3.0,2.7,1.57),(-11.6,-.6,3.2,3.2,1.57),(-11.6,3.6,3.0,2.5,1.57),(-8.4,-7.0,3.2,3.0,0),(-5.0,-7.2,2.6,2.4,0),(5.2,-7.2,2.8,2.6,0),(8.8,-7.0,3.4,3.1,0),(11.6,-3.9,3.2,3.0,1.57),(11.8,.2,3.0,2.6,1.57),(11.6,4.2,3.2,3.2,1.57))[::1 if STAGE>1 else 2]:hall(x,y,w,2.6,z1,z1+h*.8,h*.95,rot=r,butt=False,ww=.36,wh=.95)
    P2=terrace(8.2,5.6,0,2.4,z1-.2,z2,2.0)
    ring_wall(P2,z2-.4,z2+2.0,.9)
    for k in range(8):
        if STAGE>1 or k in(0,1,3,6):rtower(*P2[k],1.15,z1,z2+(3.0 if k<2 or k in(2,7) else 4.4),rh=4.6,ban=2.0 if k in(0,1) else 0)
    # the way up: along the front of the second terrace, then a stair to the palace
    ramp('floor',(9.4,-4.6,z1+.1),(-2.4,-4.3,z2-.1),1.9,z1);stairs([(-2.6,-4.0,z2),(-2.6,-2.0,z2)],1.8)
    for k in range(9):t=(k+.5)/9;box('stone',(9.4-11.8*t,-5.45,z1),(1.0,.3,(z2-z1)*t+.75))
    if STAGE==1:greatkeep(0,3.2,z2,7.6,4.6,7.0,1.2,2,0,4.6,1.6)
    else:
        P3=terrace(5.6,3.9,0,3.4,z2-.2,z3,1.4);stairs([(0,-2.6,z2),(0,-.4,z3)],2.0)
        greatkeep(0,3.6,z3,7.6,4.8,8.2 if STAGE==2 else 10.6,1.35,2 if STAGE==2 else 3,7.6 if STAGE==2 else 12,5.6,2.4)
        if STAGE>2:rtower(-6.6,5.6,1.7,z1,z3+8.5,rh=7,fl=True,ban=2.6);rtower(6.8,5.0,1.6,z1,z3+5.5,rh=6.4,fl=True,ban=2.6)
    view=(-19,19,-13,{1:33,2:48,3:57}[STAGE])
# the whole plan turned like the rest of the map's castles
t=math.radians(-24);co,si=math.cos(t),math.sin(t);R=lambda v:(v[0]*co-v[1]*si,v[0]*si+v[1]*co,v[2])
for q in K.M.values():q[0][:]=[R(v) for v in q[0]]
K.LAMPS[:]=[(R(p),w,c) for p,w,c in K.LAMPS]
TINT={'warm':None,'steel':(.80,.86,1.0),'white':(1.22,1.25,1.30),'dark':(.42,.40,.42)}[STONE];_mat=K.material
def material(name,snow):
    if name=='plank':m=_mat('dark',snow);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.20,.12,.06,1);[m.node_tree.links.remove(l) for l in list(m.node_tree.links) if l.to_socket.name=='Base Color'];return m
    if name=='moat':
        m=bpy.data.materials.new('moat');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.70,.78,.84,1) if snow else (.045,.16,.20,1);b.inputs['Roughness'].default_value=.5 if snow else .12;return m
    m=_mat(name,snow)
    if TINT and name in('stone','trim','floor'):
        N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];l=b.inputs['Base Color'].links[0];src=l.from_socket;h=N.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs['Factor'].default_value=1;L.new(src,h.inputs[6]);h.inputs[7].default_value=(*TINT,1);L.new(h.outputs[2],b.inputs['Base Color'])
    return m
K.material=material
K.build(SNOW);K.scene(view,PPU,SPP,elev=math.degrees(math.asin(.6)));K.render(OUT+'.png',OUT+'-roof.png',SNOW)
print('VIEW',view,'triangles',sum(len(q[1]) for q in K.M.values()))

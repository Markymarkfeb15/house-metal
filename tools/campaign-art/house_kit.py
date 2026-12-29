# More pieces and materials for the regular castles, one building style for each house. It builds on cliff_kit.py (the mountain castles' kit),
# so stone, windows, light and scale are the same on the whole map. Units: x right, y away, z up, the ground at 0.
import bpy,math,numpy as np
from cliff_kit import *
import cliff_kit as K
LIT=(-2.35,-1.57,-.75,-.05);PI=math.pi
def poly(n,rx,ry,cx=0,cy=0,ph=None):
    ph=-PI/2-PI/n if ph is None else ph;return [(cx+rx*math.cos(ph+2*PI*k/n),cy+ry*math.sin(ph+2*PI*k/n)) for k in range(n)]
def rect(a,b,x=0,y=0):return [(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b)]
def yard(P,z,mat='floor'):add(mat,[(x,y,z) for x,y in P],[tuple(range(len(P)))])
def slab(P,z0,z1,mat='stone',out=1.0,top=None):
    # a solid block over the outline P; `out` widens its foot
    n=len(P);cx=sum(p[0] for p in P)/n;cy=sum(p[1] for p in P)/n;V=[(cx+(x-cx)*out,cy+(y-cy)*out,z0) for x,y in P]+[(x,y,z1) for x,y in P];F=[];U=[];s=0
    for k in range(n):
        j=(k+1)%n;L=math.dist(P[k],P[j]);F.append((k,j,n+j,n+k));U.append([(s,z0),(s+L,z0),(s+L,z1),(s,z1)]);s+=L
    add(mat,V,F,U);yard(P,z1,top or mat)
def ramp(mat,p,q,w,base=-.2):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=math.hypot(d[0],d[1]);nx,ny=-d[1]/L*w/2,d[0]/L*w/2;V=[]
    for m in(p,q):V+=[(m[0]-nx,m[1]-ny,m[2]),(m[0]+nx,m[1]+ny,m[2]),(m[0]-nx,m[1]-ny,base),(m[0]+nx,m[1]+ny,base)]
    add(mat,V,[(0,4,5,1),(2,6,4,0),(1,5,7,3),(0,1,3,2),(4,6,7,5)])
def ball(mat,x,y,z,a,b=None,c=None,n=14,rot=0):
    b=b or a;c=c or a;V=[];F=[];m=n//2;co,si=math.cos(rot),math.sin(rot)
    for i in range(m+1):
        t=-PI/2+PI*i/m
        for k in range(n):p=2*PI*k/n;u=a*math.cos(t)*math.cos(p);v=b*math.cos(t)*math.sin(p);V.append((x+u*co-v*si,y+u*si+v*co,z+c*math.sin(t)))
    for i in range(m):
        for k in range(n):j=(k+1)%n;F.append((i*n+k,i*n+j,i*n+n+j,i*n+n+k))
    add(mat,V,F)
def horn(mat,x,y,z,dx,dy,h,r=.3,bend=.5,n=7):
    # a horn or a claw: starts out toward (dx,dy) and curls up
    P=[(x+dx*math.sin(t*PI*bend),y+dy*math.sin(t*PI*bend),z+h*t) for t in np.linspace(0,1,8)];V=[];F=[]
    for k,p in enumerate(P):
        q=r*(1-k/7)+.02;V+=[(p[0]+q*math.cos(2*PI*i/n),p[1]+q*math.sin(2*PI*i/n),p[2]) for i in range(n)]
    for k in range(7):F+=[(k*n+i,k*n+(i+1)%n,k*n+n+(i+1)%n,k*n+n+i) for i in range(n)]
    add(mat,V,F)
def pyramid(x,y,a,b,z,h,flare=.5,fin=True,mat='roof',prof=((1,0),(.80,.12),(.50,.45),(.22,.80),(.02,1)),eave='trim'):
    V=[]
    for s,t in prof:
        for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):V.append((x+i*(a/2+flare)*s,y+j*(b/2+flare)*s,z+h*t))
    F=[];U=[]
    for k in range(len(prof)-1):
        for i in range(4):
            j=(i+1)%4;F.append((k*4+i,k*4+j,k*4+4+j,k*4+4+i));w=a if i%2==0 else b;s,t=prof[k];s2,t2=prof[k+1];U.append([(-w/2*s,h*t),(w/2*s,h*t),(w/2*s2,h*t2),(-w/2*s2,h*t2)])
    k=len(prof)-1;F.append((k*4,k*4+1,k*4+2,k*4+3));U.append([(0,0)]*4);add(mat,V,F,U);box(eave,(x,y,z-.22),(a+2*flare,b+2*flare,.2))
    if fin:lathe('gold',x,y,[(.06,z+h-.3),(.18,z+h+.05),(.05,z+h+.3),(.02,z+h+.9)],8,False)
def sqtower(x,y,a,z0,z1,roof=6,fl=False,ban=0,b=None,top=.0,mat='stone',band=None,win=True,head=True,flare=.42,rm='roof',spikes=False):
    b=b or a;H=z1-z0;box(mat,(x,y,z0),(a+.9,b+.9,min(2.6,H*.22)),0,.22);box(mat,(x,y,z0),(a,b,H))
    for i in(-1,1):
        for j in(-1,1):box(mat if not band else band,(x+i*a/2,y+j*b/2,z0),(.62,.62,H-1.5),0,.03)
    for q in((.36,.68) if not band else (.22,.48,.74)):box(band or 'trim',(x,y,z0+H*q),(a+.24,b+.24,.18 if not band else .42))
    hd=.55 if head else 0
    if head:
        box(mat,(x,y,z1-1.35),(a+2*hd,b+2*hd,1.35))
        for L,dx in((a,1),(b,0)):
            n=max(3,int(L/.75))
            for k in range(n+1):
                t=(k/n-.5)*(L+hd)
                for q in(-1,1):box('trim',(x+(t if dx else q*(a/2+hd*.5)),y+(q*(b/2+hd*.5) if dx else t),z1-1.95),((.24,hd,.62) if dx else (hd,.24,.62)))
            n=max(3,int(L+2*hd))
            for k in range(n):
                t=((k+.5)/n-.5)*(L+2*hd)
                for q in(-1,1):
                    c=(x+(t if dx else q*(a/2+hd-.14)),y+(q*(b/2+hd-.14) if dx else t),z1);box(mat,c,(((L+2*hd)/n*.56,.28,.62) if dx else (.28,(L+2*hd)/n*.56,.62)))
                    if spikes and k%2==0:lathe('iron',c[0],c[1],[(.13,z1+.6),(.02,z1+1.5)],5,False)
    if roof:
        h=.9+top;s=.82 if head else 1;box(mat,(x,y,z1),(a*s,b*s,h));pyramid(x,y,a*s,b*s,z1+h,roof,flare,mat=rm)
        if fl:flag(x,y,z1+h+roof+.3)
    else:
        box('floor',(x,y,z1),(a+2*hd-.7,b+2*hd-.7,.06))
        if fl:flag(x,y,z1)
    n=max(1,int(a/1.7));m=max(1,int(b/1.7));z=z1-3.9
    while win and z>z0+2.6:
        for k in range(n):window(x+((k+.5)/n-.5)*a*.8,y-b/2,z,.42,1.35,-PI/2)
        for k in range(m):window(x+a/2,y+((k+.5)/m-.5)*b*.8,z,.42,1.35,0)
        z-=3.4
    if ban:banner(x,y-b/2,z1-1.9,a*.42,ban,off=.2)
def rtower(x,y,r,z0,z1,**k):k.setdefault('lit',LIT);tower(x,y,r,z0,z1,**k)
def ring_wall(P,z0,z1,t=1.0,gap=(),ban=(),mat='stone',gate=0):
    # a curtain wall round P (counterclockwise); the side in `gap` leaves `gate` open in its middle
    n=len(P)
    for k in range(n):
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float)
        if k in gap:
            if not gate:continue
            m=(p+q)/2;d=(q-p)/np.linalg.norm(q-p)*gate;wall(p,m-d,z0,z1,t,mat=mat);wall(m+d,q,z0,z1,t,mat=mat)
        else:wall(p,q,z0,z1,t,ban=1 if k in ban else 0,mat=mat)
def moat(P,m,bank='stone',water='moat',z=.02):
    # P is the outer edge of the water
    yard(P,z,water)
    for p,q in zip(P,P[1:]+P[:1]):
        p=np.array(p);q=np.array(q);d=q-p;L=np.hypot(*d);r=math.atan2(d[1],d[0]);n=max(1,int(L/1.5))
        for k in range(n):c=p+d*((k+.5)/n);box(bank,(c[0],c[1],-.3),(L/n*.985,.8,.72+.10*math.sin(k*5.1)),r)
        box(bank,(p[0],p[1],-.3),(1.05,1.05,1.1),r)
def dome(x,y,r,z,h=None,ribs=10,mat='roof',fin='gold',onion=0,lantern=0):
    h=h or r*1.02;P=[(r*math.cos(t)*(1+onion*math.sin(2*t)),z+h*math.sin(t)) for t in np.linspace(0,PI/2*.985,12)];lathe(mat,x,y,P,30,False);lathe('trim',x,y,[(r*1.0,z-.35),(r*1.12,z-.2),(r*1.12,z+.1),(r*1.0,z+.2)],30,False)
    for k in range(ribs):
        a=2*PI*k/ribs
        for p,q in zip(P,P[1:]):
            m=(p[0]+q[0])/2+.03;box('gold' if fin=='gold' else 'trim',(x+m*math.cos(a),y+m*math.sin(a),p[1]-.02),(.14,.16,max(.12,q[1]-p[1]+.05)),a)
    t=z+h
    if lantern:lathe('trim',x,y,[(lantern*1.2,t-.4),(lantern,t),(lantern,t+lantern*1.8),(lantern*1.25,t+lantern*1.9)],14);[window(x+lantern*math.cos(a),y+lantern*math.sin(a),t+.15,lantern*.5,lantern*1.4,a) for a in LIT];t+=lantern*1.9;lathe(mat,x,y,[(lantern*1.2,t),(lantern*.8,t+lantern*.8),(.05,t+lantern*1.5)],14,False);t+=lantern*1.4
    lathe(fin,x,y,[(.10,t-.2),(.26,t+.15),(.10,t+.5),(.05,t+.8),(.02,t+1.6)],8,False);return t+1.6
def drum(x,y,r,z0,z1,head='crenel',lit=LIT,rows=2,batter=.28,mat='stone',ban=0):
    # a low thick round tower with a sloping foot
    H=z1-z0;lathe(mat,x,y,[(r*(1+batter),z0),(r*(1+batter*.45),z0+H*.22),(r*1.02,z0+H*.45),(r,z1-1.2),(r*1.12,z1-.7),(r*1.12,z1)],34);lathe('trim',x,y,[(r*1.02,z0+H*.45),(r*1.08,z0+H*.45+.15),(r*1.02,z0+H*.45+.35)],34,False)
    if head:crenels(x,y,r*1.12,z1,max(9,int(r*6)),.75,.36)
    for q in range(rows):
        for a in lit:window(x+r*math.cos(a),y+r*math.sin(a),z1-3.0-q*2.9,.45,1.35,a)
    if ban:banner(x,y-r*1.03,z1-1.4,r*.7,ban,off=.2)
def stepgable(x,y,w,d,z,h,rot=0,n=5,t=.55,mat='stone'):
    # stepped gable walls at both ends of a hall whose ridge runs along the local x axis
    co,si=math.cos(rot),math.sin(rot)
    for s in(-1,1):
        for k in range(n):
            b=d*(1-k/n)+.5;c=(x+s*(w/2)*co,y+s*(w/2)*si,z+(h+.9)*k/n-.1);box(mat,c,(t,b,(h+.9)/n+.12),rot);box('trim',(c[0],c[1],c[2]+(h+.9)/n),(t+.16,b+.1,.14),rot)
def longhouse(x,y,w,d,z0,z1,h,rot=0,mat='timber',horns=True,rm='roof',tier=0,wins=None):
    # a timber hall with a deep roof and crossed, carved gable ends; `tier` adds a smaller roof on top
    box(mat,(x,y,z0),(w,d,z1-z0),rot);co,si=math.cos(rot),math.sin(rot);out=rot-PI/2;n=wins or max(2,int(w/2.2))
    for k in range(n+1):a=k/n*w-w/2;box('beam',(x+a*co+d/2*si,y+a*si-d/2*co,z0),(.34,.30,z1-z0+.1),rot)
    for k in range(n):a=(k+.5)/n*w-w/2;window(x+a*co+d/2*si,y+a*si-d/2*co,z0+(z1-z0)*.35,.5,(z1-z0)*.45,out)
    gable(x,y,w,d,z1,h,rot,.95,rm,mat)
    for s in(-1,1):
        a=rot+(0 if s>0 else PI);gx,gy=x+s*w/2*co,y+s*w/2*si;window(gx,gy,z1+h*.15,.55,1.5,a)
        if horns:
            for q in(-1,1):
                p0=(gx+s*.5*co,gy+s*.5*si);k0=np.array([p0[0]-q*(d/2+1.1)*si,p0[1]+q*(d/2+1.1)*co,z1-1.0]);k1=np.array([p0[0]+q*1.0*si,p0[1]-q*1.0*co,z1+h+1.5])
                for u in np.linspace(0,1,14):m=k0+(k1-k0)*u;box('beam',(m[0],m[1],m[2]),(.30,.42,(k1-k0)[2]/13+.12),rot)
                ball('gold',*k1,.28)
    if tier:box(mat,(x,y,z1+h*.55),(w*.55,d*.42,h*.45+1.2),rot);gable(x,y,w*.55,d*.42,z1+h+1.2,h*.72,rot,.7,rm,mat)
def palisade(P,z0,h,gap=(),gate=0,mat='log'):
    n=len(P)
    for k in range(n):
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float);L=np.linalg.norm(q-p);m=int(L/.52)
        for i in range(m):
            t=(i+.5)/m
            if k in gap and abs(t-.5)*L<gate:continue
            c=p+(q-p)*t;hh=h+.35*math.sin(i*7.3+k);lathe(mat,c[0],c[1],[(.29,z0),(.27,z0+hh),(.03,z0+hh+.75)],7,False)
        a=math.atan2(*(q-p)[::-1])
        if k not in gap:c=(p+q)/2;[box('beam',(c[0],c[1],z0+h*f),(L,.72,.2),a) for f in(.35,.78)]
def arcade(p,q,z,h,n,d=.8,mat='stone',col='trim',lit=True):
    # a wall on arches from p to q, its open side to the right of the way from p to q
    p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);w=L/n;u=(q-p)/L;a=math.atan2(u[1],u[0]);o=np.array([u[1],-u[0]]);r=w*.36;sp=z+h*.52
    for k in range(n):
        c=p+u*(k+.5)*w;A=[(-w/2,0),(-r,0),(-r,sp-z)]+[(r*math.cos(t),sp-z+r*math.sin(t)) for t in np.linspace(PI,0,9)[1:-1]]+[(r,sp-z),(r,0),(w/2,0),(w/2,h),(-w/2,h)];m=len(A)
        F=[tuple(c+u*x+o*d/2)+(z+y,) for x,y in A];B=[tuple(c+u*x-o*d/2)+(z+y,) for x,y in A];add(mat,F+B,[tuple(range(m))]+[(i,i+m,(i+1)%m+m,(i+1)%m) for i in range(m)])
        if lit:window(*(c-o*(d/2+.5)),z+.1,r*1.5,h*.62,a-PI/2,'hearth',False)
    for k in range(n+1):c=p+u*k*w+o*(d/2+.08);lathe(col,c[0],c[1],[(.24,z),(.17,z+.3),(.16,sp-.3),(.27,sp)],8)
    c=(p+q)/2;box('trim',(c[0]+o[0]*.05,c[1]+o[1]*.05,z+h-.2),(L+.2,d+.4,.3),a)
def spike(x,y,z,h,r=.35,mat='stone',n=4):lathe(mat,x,y,[(r*1.3,z),(r,z+h*.12),(.02,z+h)],n,False)
def brazier(x,y,z,s=1,w=60):
    lathe('iron',x,y,[(.42*s,z),(.18*s,z+.3*s),(.14*s,z+1.3*s),(.5*s,z+1.7*s),(.55*s,z+2.0*s)],10);lathe('fire',x,y,[(.42*s,z+1.95*s),(.46*s,z+2.3*s),(.22*s,z+2.9*s),(.03,z+3.5*s)],9,False);lamp((x,y-.5,z+2.8*s),w*s)
def arch(x,y,z,w,h,depth=1.4,W=None,H=None,mat='stone',ring='trim',glow=True,tooth=0):
    # a gate front with an open arch, warm light behind it
    W=W or w+2.4;H=H or h+1.8;r=w/2;s=h-r;A=[(-W/2,0),(-r,0),(-r,s)]+[(r*math.cos(t),s+r*math.sin(t)) for t in np.linspace(PI,0,13)[1:-1]]+[(r,s),(r,0),(W/2,0),(W/2,H),(-W/2,H)];n=len(A);f=y-depth/2
    add(mat,[(x+a,f,z+b) for a,b in A]+[(x+a,f+depth,z+b) for a,b in A],[tuple(range(n))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)])
    if glow:add('black',[(x-r,f+depth*.95,z),(x+r,f+depth*.95,z),(x+r,f+depth*.95,z+h),(x-r,f+depth*.95,z+h)],[(0,1,2,3)]);add('ember',[(x-r*.9,f+depth*.9,z),(x+r*.9,f+depth*.9,z),(x+r*.6,f+depth*.9,z+h*.5),(x-r*.6,f+depth*.9,z+h*.5)],[(0,1,2,3)]);lamp((x,f-.6,z+h*.4),70)
    for a,b in zip(np.linspace(0,PI,13),np.linspace(0,PI,13)[1:]):m=(a+b)/2;box(ring,(x+(r+.2)*math.cos(m),f-.05,z+s+(r+.2)*math.sin(m)-.2),(.46,.4,.46))
    for i in(-1,1):box(ring,(x+i*(r+.2),f-.05,z),(.42,.4,s))
    for k in range(tooth):
        t=PI*(k+.5)/tooth;tx,tz=x+r*.92*math.cos(t),z+s+r*.92*math.sin(t);add('bone',[(tx-.2,f-.12,tz+.1),(tx+.2,f-.12,tz+.1),(tx,f-.1,tz-1.0),(tx,f+.15,tz+.1)],[(0,2,1),(0,3,2),(1,2,3)])
def disc(mat,x,y,z,r,t=.3,n=28,rays=0,rm='gold'):
    # an upright disc facing the front, with rays round it
    add(mat,[(x+r*math.cos(2*PI*k/n),y,z+r*math.sin(2*PI*k/n)) for k in range(n)],[tuple(range(n))])
    for k in range(rays):
        a=2*PI*k/rays;q=r*(1.75 if k%2==0 else 1.4);w=PI/rays*.7;add(rm,[(x+r*1.04*math.cos(a-w),y,z+r*1.04*math.sin(a-w)),(x+r*1.04*math.cos(a+w),y,z+r*1.04*math.sin(a+w)),(x+q*math.cos(a),y-.05,z+q*math.sin(a))],[(0,1,2)])
def crescent(x,y,z,r,mat='gold',t=.25):
    A=[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(.75,2*PI-.75,20)]+[(r*.42+r*.78*math.cos(a),r*.78*math.sin(a)) for a in np.linspace(2*PI-1.25,1.25,16)];n=len(A);c,s=math.cos(PI/2),1
    A=[(-b,a) for a,b in A];V=[(x+a,y-t/2,z-b) for a,b in A];V=[(x+a,y-t/2,z+(-b)) for a,b in A]
    I=20;F=[]
    for k in range(15):o=k*19/15;F.append((int(round(o)),int(round((k+1)*19/15)),n-1-(k+1),n-1-k))
    add(mat,V,F);add(mat,[(p[0],p[1]+t,p[2]) for p in V],F)
def pool(x,y,rx,ry,z=.1,rim='trim',water='moat',n=28):
    P=poly(n,rx,ry,x,y);yard(P,z+.12,water)
    for k in range(n):p=P[k];q=P[(k+1)%n];box(rim,((p[0]+q[0])/2,(p[1]+q[1])/2,z-.1),(math.dist(p,q)*1.03,.42,.5),math.atan2(q[1]-p[1],q[0]-p[0]))
def bear(x,y,z,s=1,mat='statue'):
    box('stone',(x,y,z),(2.6*s,2.6*s,1.1*s));b=z+1.1*s;ball(mat,x,y+.1*s,b+1.25*s,1.05*s,.95*s,1.45*s);ball(mat,x,y-.25*s,b+3.0*s,.78*s,.75*s,.70*s);ball(mat,x,y-.95*s,b+2.85*s,.36*s,.45*s,.30*s)
    for i in(-1,1):ball(mat,x+i*.55*s,y-.1*s,b+3.62*s,.24*s,.16*s,.26*s);ball(mat,x+i*.72*s,y-.75*s,b+1.5*s,.32*s,.40*s,.95*s);ball(mat,x+i*.70*s,y-.75*s,b+.35*s,.45*s,.65*s,.36*s)
def lion(x,y,z,s=1,mat='statue'):
    # sitting upright, a thick mane, front legs straight
    box('stone',(x,y,z),(2.2*s,2.8*s,1.0*s));b=z+1.0*s;ball(mat,x,y+.55*s,b+.85*s,.80*s,.95*s,.90*s);ball(mat,x,y-.05*s,b+1.5*s,.62*s,.60*s,1.25*s);ball(mat,x,y-.25*s,b+2.85*s,.86*s,.55*s,.95*s,16);ball(mat,x,y-.72*s,b+2.95*s,.46*s,.45*s,.50*s);ball(mat,x,y-1.10*s,b+2.78*s,.26*s,.28*s,.22*s)
    for i in(-1,1):lathe(mat,x+i*.38*s,y-.55*s,[(.24*s,b),(.20*s,b+1.7*s)],8);ball(mat,x+i*.38*s,y-.78*s,b+.16*s,.26*s,.36*s,.18*s);ball(mat,x+i*.45*s,y-.45*s,b+3.62*s,.18*s,.12*s,.20*s)
def flames(x,y,z,s=1):
    # a real fire: a bed of embers and tongues of different heights
    lathe('ember',x,y,[(1.0*s,z),(.9*s,z+.35*s),(.02,z+.5*s)],16,False)
    for k,(a,r,h) in enumerate(((0,0,3.6),(.3,.5,2.3),(1.5,.55,2.8),(2.8,.5,2.0),(4.1,.55,2.7),(5.3,.5,2.2))):
        u,v=x+r*s*math.cos(a),y+r*s*math.sin(a);lathe('fire' if k%2 else 'ember',u,v,[(.30*s,z+.1),(.42*s,z+h*.28*s),(.24*s,z+h*.62*s),(.02,z+h*s)],9,False)
def rook(x,y,z,s=.5,rot=0):
    ball('black',x,y,z+.3*s,.32*s,.62*s,.30*s,8,rot);co,si=math.cos(rot),math.sin(rot)
    for i in(-1,1):add('black',[(x,y,z+.35*s),(x+i*1.7*s*co-.5*s*si,y+i*1.7*s*si+.5*s*co,z+.95*s),(x+i*.4*s*co+.7*s*si,y+i*.4*s*si-.7*s*co,z+.3*s)],[(0,1,2)])
def crowntop(x,y,z,r):
    # a great gold crown standing on a tower
    lathe('gold',x,y,[(r,z),(r*1.08,z+.25),(r*1.02,z+.5),(r*1.02,z+1.1),(r*1.10,z+1.3)],28,False)
    for k in range(8):
        a=2*PI*(k+.5)/8;c,s=math.cos(a),math.sin(a)
        for t in np.linspace(0,1,12):w=r*1.08*math.cos(t*PI/2*.96)+.0;box('gold',(x+w*c,y+w*s,z+1.2+r*1.25*math.sin(t*PI/2)),(.26,.34,r*.24),a)
        lathe('gold',x+r*1.1*c,y+r*1.1*s,[(.10,z+1.3),(.34,z+1.7),(.10,z+2.1),(.02,z+2.6)],6,False)
    lathe('cloth',x,y,[(r*.95,z+.9),(r*.92,z+1.6),(r*.6,z+1.2+r*.95),(.1,z+1.2+r*1.15)],22,False);ball('gold',x,y,z+1.5+r*1.35,.5);box('gold',(x,y,z+1.9+r*1.35),(.2,.2,1.5));box('gold',(x,y,z+2.5+r*1.35),(.9,.2,.22))
def crystal(x,y,z,s=1,n=5):
    rg=np.random.default_rng(int(abs(x*31+y*17+z*7)*10)%9999)
    for k in range(n):
        a=2*PI*k/n+rg.random();t=.35*s*(k>0);h=s*(1.5 if k==0 else .7+.5*rg.random());bx,by=x+t*math.cos(a),y+t*math.sin(a);dx,dy=.35*s*math.cos(a)*(k>0),.35*s*math.sin(a)*(k>0);r=.22*s;V=[]
        for hh,rr in((0,r),(h*.7,r*1.1)):V+=[(bx+dx*hh/h+rr*math.cos(2*PI*i/6),by+dy*hh/h+rr*math.sin(2*PI*i/6),z+hh) for i in range(6)]
        V.append((bx+dx,by+dy,z+h));add('crystal',V,[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)]+[(6+i,6+(i+1)%6,12) for i in range(6)])
def wheel(x,y,z,r,mat='timber',rot=0,spokes=8,t=.5):
    co,si=math.cos(rot),math.sin(rot);n=28
    for k in range(n):
        a=2*PI*(k+.5)/n;c=(x+r*math.cos(a)*co,y+r*math.cos(a)*si,z+r*math.sin(a)-.2);box(mat,c,(2*PI*r/n*.9*abs(math.sin(a))+.34,t,2*PI*r/n*.9*abs(math.cos(a))+.34),rot)
    for k in range(spokes):
        a=PI*2*k/spokes
        for u in np.linspace(.08,.95,9):box(mat,(x+r*u*math.cos(a)*co,y+r*u*math.cos(a)*si,z+r*u*math.sin(a)-.1),(.24,.24,.3),rot)
    ball('iron',x,y,z,.45)
def hedge(P,h=1.6,w=.9,gap=(),gate=0,seed=1,z=0):
    # a wall of briars: a tangle of leaves with thorns standing out of it
    rg=np.random.default_rng(seed);n=len(P)
    for k in range(n):
        p=np.array(P[k],float);q=np.array(P[(k+1)%n],float);L=np.linalg.norm(q-p);m=int(L/.62)
        for i in range(m):
            t=(i+.5)/m
            if k in gap and abs(t-.5)*L<gate:continue
            c=p+(q-p)*t+rg.normal(0,.10,2);hh=h*(.85+.35*rg.random());ball('ivy',c[0],c[1],z+hh*.45,w*(.62+.2*rg.random()),w*(.62+.2*rg.random()),hh*.62,8,rg.random()*3)
            if i%3==0:a=rg.random()*6.3;horn('beam',c[0],c[1],z+hh*.6,.8*math.cos(a),.8*math.sin(a),1.1,.09)
def ivy(x,y,z,w,h,ang=-PI/2,seed=1,n=16):
    rg=np.random.default_rng(seed);ox,oy=math.cos(ang),math.sin(ang)
    for k in range(n):
        u=(rg.random()-.5)*w;v=rg.random()**1.6*h;s=(.55-.25*v/h)*(.7+.5*rg.random());ball('ivy',x-oy*u+ox*.05,y+ox*u+oy*.05,z+v,s if abs(oy)>.5 else .22,.22 if abs(oy)>.5 else s,s*.9,7)
def fly(p,q,z0,z1,w=.45):
    # a flying buttress: a pier at p, half an arch up to q
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.linalg.norm(d);a=math.atan2(d[1],d[0]);box('stone',(p[0],p[1],-.2),(1.0,w*1.9,z0+.8),a,.12);spike(p[0],p[1],z0+.5,3.0,.42)
    for k in range(10):t=(k+.5)/10;m=p+d*t;zz=z0-1.2+(z1-z0+1.2)*math.sin(t*PI/2);box('stone',(m[0],m[1],zz-.5),(L/10*1.1,w,1.1),a)
def tent(x,y,r,h):lathe('cloth',x,y,[(r,0),(r,h*.42),(r*1.12,h*.42),(r*.45,h*.72),(.04,h)],12,False);lathe('gold',x,y,[(.05,h-.1),(.16,h+.1),(.02,h+.6)],6,False)
def fist(x,y,z,s=1,mat='bronze'):
    lathe('stone',x,y,[(1.5*s,z),(1.3*s,z+.6*s),(1.1*s,z+.8*s)],12);z+=.8*s;lathe(mat,x,y,[(.95*s,z),(.72*s,z+.5*s),(.78*s,z+1.6*s),(1.0*s,z+2.1*s)],14);box(mat,(x,y,z+1.9*s),(2.3*s,1.7*s,1.9*s),0,.12)
    for k in range(4):ball(mat,x+(k-1.5)*.56*s,y-.85*s,z+3.3*s,.31*s,.42*s,.42*s);box(mat,(x+(k-1.5)*.56*s,y-.95*s,z+2.15*s),(.5*s,.5*s,1.1*s),0,.05)
    ball(mat,x+1.0*s,y-.95*s,z+2.6*s,.42*s,.45*s,.75*s)
def porch(x,y,z,mat='stone',w=3.2,hh=5.0):
    # a side door toward the right, where the street to the barracks begins at some places
    box(mat,(x,y,z-.1),(2.2,w,hh));window(x+1.1,y,z+.1,1.7,3.2,0,'ember');box('trim',(x,y,z+hh-.15),(2.6,w+.4,.3))
    for k in range(4):box(mat,(x+.95,y+(k-1.5)*w/4,z+hh+.1),(.3,w/4*.56,.6))
def bentcone(x,y,r,z,hh,dx,dy,n=10,mat='roof'):
    # a hooded roof whose tip droops over to one side
    V=[];F=[];U=[];P=((1.02,-.05,0),(1.30,-.18,0),(1.02,.10,0),(.80,.34,.04),(.56,.60,.16),(.32,.82,.42),(.14,.95,.78),(.03,.93,1.12))
    for q,t,b in P:V+=[(x+dx*b+r*q*math.cos(2*PI*i/n),y+dy*b+r*q*math.sin(2*PI*i/n),z+(hh*t if t>0 else t)) for i in range(n)]
    for k in range(len(P)-1):
        for i in range(n):j=(i+1)%n;F.append((k*n+i,k*n+j,k*n+n+j,k*n+n+i));w=2*PI*r*P[k][0]/n;U.append([(i*w,hh*P[k][1]),((i+1)*w,hh*P[k][1]),((i+1)*w,hh*P[k+1][1]),(i*w,hh*P[k+1][1])])
    add(mat,V,F,U);ball('gold',x+dx*1.12,y+dy*1.12,z+hh*.92,.16)
def anvil(x,y,z,s=1):
    box('stone',(x,y,z),(3.0*s,2.4*s,.9*s));z+=.9*s;box('iron',(x,y,z),(2.0*s,1.5*s,.5*s),0,.12*s);box('iron',(x,y,z+.5*s),(1.1*s,.9*s,.7*s));box('iron',(x+.15*s,y,z+1.2*s),(2.7*s,1.3*s,.8*s));horn('iron',x-1.1*s,y,z+1.6*s,-1.6*s,0,.5*s,.5*s,.5)
def chimney(x,y,r,z,glow=80):
    lathe('stone',x,y,[(r*1.5,0),(r*1.1,z*.3),(r*.9,z-1),(r*1.1,z-.5),(r*1.1,z)],16);lathe('ember',x,y,[(r*.88,z+.02),(.02,z+.25)],12,False);lathe('iron',x,y,[(r*1.02,z*.6),(r*1.12,z*.6),(r*1.12,z*.6+.5),(r*1.02,z*.6+.5)],16,False);lamp((x,y-.8,z+1.2),glow,(1,.4,.12))
def dummy(x,y,z=0):box('log',(x,y,z),(.18,.18,1.7));box('log',(x,y,z+1.1),(1.1,.16,.16));ball('timber',x,y,z+1.85,.26);box('cloth',(x,y,z+.7),(.55,.35,.8))
# ---- materials ----
PLAIN={'timber':(.30,.185,.10,.8),'beam':(.13,.075,.04,.8),'log':(.36,.245,.15,.85),'plank':(.20,.12,.06,.8),'plaster':(.74,.68,.56,.9),'iron':(.10,.11,.13,.45),'bronze':(.42,.25,.09,.4),'gild':(.90,.62,.17,.38),'copper':(.62,.27,.12,.42),'bone':(.80,.76,.66,.7),'earth':(.22,.17,.10,1),'sand':(.62,.50,.32,1),'grass':(.13,.20,.06,1),'thatch':(.47,.36,.17,.95),'silver':(.74,.78,.86,.3),'slate':(.20,.25,.33,.6)}
METAL={'iron':.6,'bronze':.65,'gild':.6,'copper':.55,'silver':.5};STYLE=dict(stone=None,trim=None,floor=None);_mat=K.material
def roofsnow(N,L):
    # snow on a roof: more where it is flatter, slid down in long tongues where it is steep
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);t=N.new('ShaderNodeTexCoord');p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1.15,1.15,.22);L.new(t.outputs['Object'],p.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.62;n.inputs['Detail'].default_value=2.5;L.new(p.outputs[0],n.inputs['Vector'])
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';L.new(n.outputs['Fac'],a.inputs[0]);a.inputs[1].default_value=1.7;x=N.new('ShaderNodeMath');x.operation='MAXIMUM';x.inputs[1].default_value=.42;L.new(s.outputs['Z'],x.inputs[0]);L.new(x.outputs[0],a.inputs[2]);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=1.19;r.inputs['From Max'].default_value=1.41;L.new(a.outputs[0],r.inputs['Value']);return r.outputs[0]
def material(name,snow):
    def plain(c,rough,metal=0,em=None):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=5;t=N.new('ShaderNodeTexCoord');L.new(t.outputs['Object'],n.inputs['Vector'])
        if name in('timber','log','plank'):p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(3.4,3.4,.35);L.new(t.outputs['Object'],p.inputs['Vector']);L.new(p.outputs[0],n.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[0].color=(*[v*.68 for v in c],1);e[1].position=.7;e[1].color=(*[min(1,v*1.25) for v in c],1);L.new(n.outputs['Fac'],r.inputs[0]);out=r.outputs[0]
        if snow and not metal and name not in('ice','moat','lava','crystal'):x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(drift(N,L,.35,.70),x.inputs['Factor']);L.new(out,x.inputs[6]);x.inputs[7].default_value=(.86,.90,.95,1);out=x.outputs[2]
        L.new(out,b.inputs['Base Color'])
        if em:b.inputs['Emission Color'].default_value=(*em[0],1);b.inputs['Emission Strength'].default_value=em[1]
        return m
    if name in PLAIN:c=PLAIN[name];return plain(c[:3],c[3],METAL.get(name,0))
    if name=='ivy':return plain((.075,.155,.045),.9)
    if name=='moat':return plain((.70,.78,.84) if snow else (.045,.16,.20),.5 if snow else .12)
    if name=='ice':return plain((.52,.74,.84),.18,0,((.45,.72,.85),.10))
    if name=='lava':return plain((.5,.10,.02),.6,0,((1,.22,.02),1.7))
    if name=='crystal':return plain((.10,.34,.62),.15,0,((.12,.50,1),.75))
    m=_mat(name,snow and name not in LATE);t=STYLE.get(name)
    if name in('ember','fire','hearth'):b=m.node_tree.nodes['Principled BSDF'];c,e={'ember':((1,.30,.04),.95),'fire':((1,.55,.10),1.05),'hearth':((1,.46,.12),.95)}[name];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    if t:
        N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;h=N.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.clamp_result=False;h.inputs['Factor'].default_value=1
        L.new(src,h.inputs[6]);h.inputs[7].default_value=(*t,1);L.new(h.outputs[2],b.inputs['Base Color'])
    if snow and name in LATE:N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(roofsnow(N,L) if name=='roof' else drift(N,L,*LATE[name]),x.inputs['Factor']);L.new(b.inputs['Base Color'].links[0].from_socket,x.inputs[6]);x.inputs[7].default_value=(.86,.90,.95,1);L.new(x.outputs[2],b.inputs['Base Color'])
    return m
LATE={'stone':(.6,.9),'floor':(.35,.75),'trim':(.35,.8),'roof':()}
K.material=material
def grow(k):
    # the whole castle a little smaller, on the same spot
    for q in K.M.values():q[0][:]=[(v[0]*k,v[1]*k,v[2]*k) for v in q[0]]
    K.LAMPS[:]=[((p[0]*k,p[1]*k,p[2]*k),w*k*k,c) for p,w,c in K.LAMPS]
def turn(deg):
    t=math.radians(deg);co,si=math.cos(t),math.sin(t);R=lambda v:(v[0]*co-v[1]*si,v[0]*si+v[1]*co,v[2])
    for q in K.M.values():q[0][:]=[R(v) for v in q[0]]
    K.LAMPS[:]=[(R(p),w,c) for p,w,c in K.LAMPS]
def picture(out,ppu,spp,snow=0,deg=-24,pad=1.2):
    # the castle turned like all others on the map, its picture cut to its own size, and the parts that take the owner's color
    turn(deg);e=math.asin(.6);P=np.array([v for q in K.M.values() for v in q[0]]);X=P[:,0];Y=P[:,1]*.6+P[:,2]*.8;view=(math.floor(X.min()-pad),math.ceil(X.max()+pad),math.floor(Y.min()-pad),math.ceil(Y.max()+pad))
    build(snow);scene(view,ppu,spp,elev=math.degrees(e));s=bpy.context.scene;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=out+'.png';bpy.ops.render.render(write_still=True)
    def flat(n,c):m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;N.clear();q=N.new('ShaderNodeEmission');q.inputs[0].default_value=c;o=N.new('ShaderNodeOutputMaterial');m.node_tree.links.new(q.outputs[0],o.inputs[0]);return m
    on=flat('on',(1,1,1,1));off=flat('off',(0,0,0,1))
    for ob in bpy.data.objects:
        if ob.type=='MESH':ob.data.materials[0]=on if ob.name in OWNED else off
    if snow and 'roof' in bpy.data.objects:N=on.copy();n=N.node_tree;q=next(q for q in n.nodes if q.type=='EMISSION');v=n.nodes.new('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;n.links.new(roofsnow(n.nodes,n.links),v.inputs[1]);n.links.new(v.outputs[0],q.inputs[0]);bpy.data.objects['roof'].data.materials[0]=N
    s.cycles.samples=16;s.cycles.use_denoising=False;s.render.filepath=out+'-roof.png';bpy.ops.render.render(write_still=True);print('VIEW',view,'triangles',sum(len(q[1]) for q in K.M.values()))

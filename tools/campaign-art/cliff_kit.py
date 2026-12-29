# A kit for castles built into cliffs, modelled and lit in Blender (python -m pip install bpy; run with that python).
# Every piece adds triangles to one mesh for each material. Units are about one campaign map unit; x right, y away, z up.
import bpy, math, numpy as np
from collections import defaultdict
rng=np.random.default_rng(7)
M=defaultdict(lambda:[[],[],[]])  # material -> verts, faces, uvs (one for each corner)
def add(mat,verts,faces,uv=None):
    V,F,U=M[mat];o=len(V);V.extend([tuple(map(float,v)) for v in verts])
    for k,f in enumerate(faces):
        F.append(tuple(o+i for i in f))
        if uv is not None:U.extend(uv[k])
        else:
            a,b,c=[np.array(verts[i],float) for i in f[:3]];n=np.cross(b-a,c-a);ax=int(np.argmax(abs(n)))
            for i in f:
                v=verts[i];U.append((v[1],v[2]) if ax==0 else (v[0],v[2]) if ax==1 else (v[0],v[1]))
# ---- noise ----
_T=rng.random((256,256))
def vn(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
    g=lambda a,b:_T[b&255,a&255];return (g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v
def fbm(x,y,o=5):
    s=0;a=.5;t=0
    for k in range(o):s=s+a*vn(x,y);t+=a;x=x*2.03+7.1;y=y*2.03+3.7;a*=.5
    return s/t
def ridged(x,y,o=5):
    s=0;a=.5;t=0;w=1
    for k in range(o):n=1-abs(2*vn(x,y)-1);n=n*n*w;w=np.minimum(1,n*1.9);s=s+a*n;t+=a;x=x*2.07+5.3;y=y*2.07+9.1;a*=.5
    return s/t
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# ---- pieces ----
def ring(x,y,r,z,n,ph=0):return [(x+r*math.cos(ph+2*math.pi*k/n),y+r*math.sin(ph+2*math.pi*k/n),z) for k in range(n)]
def lathe(mat,x,y,prof,n=28,cap=True):
    V=[];F=[];U=[];
    for r,z in prof:V+=ring(x,y,r,z,n)
    for k in range(len(prof)-1):
        for i in range(n):
            j=(i+1)%n;F.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i));R=max(prof[k][0],prof[k+1][0],.2);a=2*math.pi*R/n
            U.append([(i*a,prof[k][1]),((i+1)*a,prof[k][1]),((i+1)*a,prof[k+1][1]),(i*a,prof[k+1][1])])
    if cap:F.append(tuple(range((len(prof)-1)*n,len(prof)*n)));U.append([(v[0],v[1]) for v in V[-n:]])
    add(mat,V,F,U)
def box(mat,c,s,rot=0,taper=0):
    x,y,z=c;a,b,h=s[0]/2,s[1]/2,s[2];co,si=math.cos(rot),math.sin(rot);V=[]
    for zz,t in((0,0),(h,taper)):
        for px,py in((-a+t,-b+t),(a-t,-b+t),(a-t,b-t),(-a+t,b-t)):V.append((x+px*co-py*si,y+px*si+py*co,z+zz))
    F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)];U=[]
    for f,w in zip(F,(s[0],s[1],s[0],s[1],0,0)):U.append([(0,z),(w,z),(w,z+h),(0,z+h)] if w else [(V[i][0],V[i][1]) for i in f])
    add(mat,V,F,U)
def window(x,y,z,w,h,ang,mat='glow',frame=True):
    # an arched light on a face whose outward direction is ang
    ox,oy=math.cos(ang),math.sin(ang);tx,ty=-oy,ox
    def poly(m,w,h,d):
        P=[(-w/2,0),(w/2,0),(w/2,h-w/2)]+[(w/2*math.cos(t),h-w/2+w/2*math.sin(t)) for t in np.linspace(0,math.pi,7)[1:-1]]+[(-w/2,h-w/2)]
        add(m,[(x+tx*a+ox*d,y+ty*a+oy*d,z+b) for a,b in P],[tuple(range(len(P)))])
    if frame:poly('trim',w*1.5,h+w*.28,.03)
    poly(mat,w,h,.06)
def crenels(x,y,r,z,n,h=.55,t=.32,mat='stone'):
    for k in range(n):
        a=2*math.pi*(k+.5)/n;box(mat,(x+(r-t/2)*math.cos(a),y+(r-t/2)*math.sin(a),z),(t,2*math.pi*r/n*.56,h),a)
def flag(x,y,z,h=2.2,l=1.7,w=.95):
    lathe('dark',x,y,[(.06,z),(.05,z+h)],6);n=8;V=[]
    for k in range(n+1):
        t=k/n;dx=t*l;dy=.16*math.sin(t*7);V+=[(x+dx,y+dy,z+h-.05-w*(1-.25*t)-.10*t),(x+dx,y+dy,z+h-.05-.18*t)]
    add('cloth',V,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(n)])
def banner(x,y,z,w,h,ang=-math.pi/2,off=.10):
    ox,oy=math.cos(ang),math.sin(ang);tx,ty=-oy,ox;n=8;V=[]
    for k in range(n+1):
        t=k/n;d=off+.06*math.sin(t*5);V+=[(x+tx*-w/2+ox*d,y+ty*-w/2+oy*d,z-h*t),(x+tx*w/2+ox*d,y+ty*w/2+oy*d,z-h*t)]
    m=len(V);V.append((x+ox*off,y+oy*off,z-h-w*.45));add('cloth',V,[(2*k+2,2*k+3,2*k+1,2*k) for k in range(n)]+[(m-2,m,m-1)])
    add('gold',[(x+tx*a+ox*(off+.07),y+ty*a+oy*(off+.07),z-h*.42+b) for a,b in((0,-w*.42),(w*.30,0),(0,w*.42),(-w*.30,0))],[(0,1,2,3)])
    box('gold',(x+ox*off,y+oy*off,z-.02),(w*1.25,.12,.10),ang+math.pi/2)
def cone(x,y,r,z,h,n=28,mat='roof',finial=True):
    # a flared witch-hat roof
    lathe(mat,x,y,[(r*1.02,z-.05),(r*1.26,z-.18),(r*1.0,z+h*.10),(r*.72,z+h*.32),(r*.42,z+h*.62),(r*.16,z+h*.88),(.02,z+h)],n,False)
    if finial:lathe('gold',x,y,[(.05,z+h-.25),(.16,z+h+.05),(.05,z+h+.25),(.02,z+h+.75)],8,False)
def tower(x,y,r,z0,z1,roof='cone',rh=None,lit=(-2.2,-1.57,-.95),fl=False,ban=0,levels=None,drum=True):
    H=z1-z0;lathe('stone',x,y,[(r*1.22,z0),(r*1.10,z0+min(2.4,H*.2)),(r,z0+min(4.4,H*.36)),(r*.97,z1-r*1.15),(r*1.0,z1-r*1.05),(r*1.24,z1-r*.42),(r*1.24,z1)],30)
    lathe('trim',x,y,[(r*1.0,z1-r*1.22),(r*1.07,z1-r*1.16),(r*1.07,z1-r*1.04),(r*1.0,z1-r*.98)],30,False)
    n=max(8,int(r*8));
    for k in range(n*2):
        a=math.pi*k/n;box('trim',(x+r*1.10*math.cos(a),y+r*1.10*math.sin(a),z1-r*.86),(r*.22,.14,r*.40),a) # corbels
    crenels(x,y,r*1.24,z1,n,.42+.12*r,.26)
    if roof=='cone':
        if drum:lathe('stone',x,y,[(r*.84,z1),(r*.84,z1+r*.85)],24);z=z1+r*.85
        else:z=z1+.2
        for a in lit:window(x+r*.84*math.cos(a),y+r*.84*math.sin(a),z1+r*.2,r*.22,r*.5,a)
        cone(x,y,r*.95,z,rh or r*3.3)
        if fl:flag(x,y,z+(rh or r*3.3)+.2)
    elif fl:flag(x,y,z1)
    zs=levels if levels is not None else [z1-r*2.4-k*3.1 for k in range(int(max(0,H-r*2.4-3.5)//3.1)+1)]
    for q,z in enumerate(zs):
        for a in lit[q%2::2] if len(lit)>2 else lit:window(x+r*1.0*math.cos(a),y+r*1.0*math.sin(a),z,.30+.06*r,.95,a)
    if ban:banner(x,y-r*1.02,z1-r*1.3,r*.95,ban)
def wall(p,q,z0,z1,t=.9,slits=True,ban=0,mat='stone'):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=math.hypot(*d);a=math.atan2(d[1],d[0]);c=(p+q)/2;box(mat,(c[0],c[1],z0),(L,t,z1-z0),a)
    out=a-math.pi/2;ox,oy=math.cos(out),math.sin(out);n=max(2,int(L/1.0))
    box('trim',(c[0]+ox*t*.5,c[1]+oy*t*.5,z1-.55),(L,.22,.22),a)
    for k in range(n):
        m=p+d*((k+.5)/n);box(mat,(m[0]+ox*(t/2-.14),m[1]+oy*(t/2-.14),z1),(L/n*.56,.28,.62),a)
        if slits and k%3==1:window(m[0]+ox*t/2,m[1]+oy*t/2,z1-1.9,.16,.85,out,'black',False)
    for b in range(ban):
        m=p+d*((b+1)/(ban+1));banner(m[0]+ox*t/2,m[1]+oy*t/2,z1-.7,1.0,2.6,out)
def gable(x,y,w,d,z,h,rot=0,over=.35,mat='roof',end='stone'):
    # ridge along the local x axis
    co,si=math.cos(rot),math.sin(rot);R=lambda a,b,c:(x+a*co-b*si,y+a*si+b*co,c);a,b=w/2+over*.4,d/2+over;s=h/(d/2)
    e=z-over*s;V=[R(-a,-b,e),R(a,-b,e),R(a,0,z+h),R(-a,0,z+h),R(-a,b,e),R(a,b,e)];T=.16;V+=[(p[0],p[1],p[2]-T) for p in V];L=math.hypot(b,h)
    add(mat,V,[(0,1,2,3),(3,2,5,4)],[[(0,0),(w,0),(w,L),(0,L)],[(0,L),(w,L),(w,0),(0,0)]]);add('trim',V,[(6,7,1,0),(1,7,8,2),(2,8,11,5),(9,6,0,3),(10,9,3,4)])
    for s2 in(-1,1):add(end,[R(s2*w/2,-d/2,z),R(s2*w/2,d/2,z),R(s2*w/2,0,z+h)],[(0,1,2)])
    lathe('gold',*R(-a,0,0)[:2],[(.10,z+h),(.03,z+h+.8)],6,False);lathe('gold',*R(a,0,0)[:2],[(.10,z+h),(.03,z+h+.8)],6,False)
def hall(x,y,w,d,z0,z1,h,rot=0,rows=1,nwin=None,ww=.42,wh=1.5,butt=True,ban=False):
    box('stone',(x,y,z0),(w,d,z1-z0),rot);co,si=math.cos(rot),math.sin(rot);out=rot-math.pi/2;n=nwin or max(2,int(w/1.5))
    for r in range(rows):
        for k in range(n):
            a=(k+.5)/n*w-w/2;px,py=x+a*co+d/2*si,y+a*si-d/2*co;window(px,py,z1-(r+1)*(wh+.75)+.25,ww,wh,out)
    if butt:
        for k in range(n+1):
            a=k/n*w-w/2;box('stone',(x+a*co+(d/2+.16)*si,y+a*si-(d/2+.16)*co,z0),(.34,.5,(z1-z0)*.88),rot,.05)
    box('trim',(x,y,z1-.16),(w+.3,d+.3,.2),rot);gable(x,y,w,d,z1,h,rot)
    # the gable ends show their own lights
    for s in(-1,1):
        a=rot+(0 if s>0 else math.pi);window(x+s*w/2*co,y+s*w/2*si,z1-1.0,.5,1.9,a)
def gatehouse(x,y,z,s=1,ban=True,depth=3.2):
    w=2.6*s;H=7.6*s
    for q in(-1,1):tower(x+q*2.45*s,y,1.55*s,z-2,z+H+1.0*s,'cone',5.2*s,lit=(-1.9,-1.25),ban=0,levels=[z+3.2*s,z+5.6*s])
    a=w/2;top=z+H;P=[(-a-1,0),(-a,0),(-a,2.6*s)]+[(a*math.cos(t),2.6*s+a*1.15*math.sin(t)) for t in np.linspace(math.pi,0,11)[1:-1]]+[(a,2.6*s),(a,0),(a+1,0),(a+1,H),(-a-1,H)]
    f=y-.9*s
    n=len(P);add('stone',[(x+p[0],f,z+p[1]) for p in P]+[(x+p[0],y+depth/2,z+p[1]) for p in P],[tuple(range(n))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)])
    # portcullis, warm light behind
    add('black',[(x-a,y+.9,z),(x+a,y+.9,z),(x+a,y+.9,z+4.4*s),(x-a,y+.9,z+4.4*s)],[(0,1,2,3)]);add('ember',[(x-a*.9,y+.8,z),(x+a*.9,y+.8,z),(x+a*.6,y+.8,z+2.2*s),(x-a*.6,y+.8,z+2.2*s)],[(0,1,2,3)])
    for k in range(5):box('dark',(x-a+(k+.5)*w/5,f+.35,z+1.3*s),(.10,.10,3*s))
    for k in range(3):box('dark',(x,f+.35,z+(1.6+k*.8)*s),(w,.10,.10))
    for k in range(5):box('stone',(x-a-.6+(k+.5)*(w+1.2)/5,f+.1,top),((w+1.2)/5*.56,.3,.6))
    box('trim',(x,f-.02,z+H*.80),(w+1.6,.3,.25))
    for q in(-.5,.5):window(x+q*1.1*s,f,z+H*.60,.34*s,1.05*s,-math.pi/2)
    if ban:
        for q in(-1,1):banner(x+q*2.45*s,y-1.58*s,z+H-.7*s,1.25*s,3.4*s)
    for q in(-1,1):box('ember',(x+q*(a+.35),f-.18,z+2.6*s),(.18,.18,.34))
def bridge(p,q,z,n=3,t=2.0,thick=1.0,foot=lambda x,y:0,z2=None,rise=None):
    p=np.array(p,float);q=np.array(q,float);z2=z if z2 is None else z2;d=q-p;L=math.hypot(*d);a=math.atan2(d[1],d[0]);nx,ny=-math.sin(a),math.cos(a);span=L/n;pw=min(.9,span*.18);K=14
    for s in range(n):
        prof=[];w=span-pw
        for k in range(K+1):
            u=s*span+pw/2+w*k/K;hh=(rise or w*.55);prof.append((u,-thick-hh*(1-math.sqrt(max(0,1-(2*k/K-1)**2)))))
        V=[];F=[]
        for sd in(-t/2,t/2):
            for u,b in prof:
                zz=z+(z2-z)*u/L;m=p+d*(u/L);V+=[(m[0]+nx*sd,m[1]+ny*sd,zz),(m[0]+nx*sd,m[1]+ny*sd,zz+b)]
        N=2*(K+1)
        for k in range(K):F+=[(2*k,2*k+1,2*k+3,2*k+2),(N+2*k+2,N+2*k+3,N+2*k+1,N+2*k),(2*k+1,N+2*k+1,N+2*k+3,2*k+3)]
        add('stone',V,F)
    for s in range(n+1):
        u=s*span;m=p+d*(u/L);zz=z+(z2-z)*u/L;b=foot(m[0],m[1])-2
        if zz>b:box('stone',(m[0],m[1],b),(pw*1.25 if 0<s<n else pw*1.6,t*1.12,zz-b),a)
    N=max(2,int(L/.8))
    for k in range(N):
        m=p+d*((k+.5)/N);zz=z+(z2-z)*(k+.5)/N;box('floor',(m[0],m[1],zz-.1),(L/N*1.02,t,.16),a)
        for sd in(-1,1):box('stone',(m[0]+nx*sd*(t/2-.1),m[1]+ny*sd*(t/2-.1),zz),(L/N*1.02,.24,.38),a);box('stone',(m[0]+nx*sd*(t/2-.1),m[1]+ny*sd*(t/2-.1),zz+.38),(L/N*.55,.26,.34),a)
def brazier(x,y,z,s=1):
    lathe('dark',x,y,[(.42*s,z),(.18*s,z+.3*s),(.14*s,z+1.3*s),(.5*s,z+1.7*s),(.55*s,z+2.0*s)],10);lathe('fire',x,y,[(.42*s,z+1.95*s),(.46*s,z+2.3*s),(.22*s,z+2.9*s),(.03,z+3.5*s)],9,False);lamp((x,y-.5,z+2.8*s),60*s)
# ---- the humble pieces of the low levels: timber, thatch and one plain wall ----
def post(x,y,z,h,r=.2,tip=0,mat='wood'):lathe(mat,x,y,[(r,z),(r,z+h)]+([(.02,z+h+tip)] if tip else [(.02,z+h+.02)]),7)
def palisade(pts,h=2.7,z=0,step=.52):
    # sharpened stakes along the points, with a rail
    for a,b in zip(pts,pts[1:]):
        a=np.array(a,float);b=np.array(b,float);d=b-a;L=math.hypot(*d);n=max(1,int(L/step));t=math.atan2(d[1],d[0]);c=(a+b)/2
        for k in range(n):m=a+d*((k+.5)/n);post(m[0],m[1],z-2,h+2+.22*math.sin(k*2.3+a[0]),.25,.55)
        box('wood',(c[0]+math.sin(t)*.28,c[1]-math.cos(t)*.28,z+h*.62),(L,.16,.22),t)
def timbergate(x,y,z,w=3.2,h=4.0):
    for q in(-1,1):post(x+q*w/2,y,z-2,h+2.5,.34,.5)
    box('wood',(x,y,z+h-.3),(w+1.4,.5,.5));box('thatch',(x,y,z+h+.2),(w+2.0,1.5,.32),0,.2)
    for q in(-1,1):box('wood',(x+q*(w/2+.1),y-.95,z),(.2,1.9,h-1.1),q*.25)
    banner(x,y-.3,z+h-.25,.95,1.7,off=.12)
def hut(x,y,z,w=5.2,d=3.4,h=2.9,rh=2.5,rot=0,mat='thatch'):
    # daub walls between posts under a deep thatch
    co,si=math.cos(rot),math.sin(rot);box('daub',(x,y,z-1.5),(w,d,h+1.5),rot)
    for a in(-w/2,-w/6,w/6,w/2):box('wood',(x+a*co+d/2*si,y+a*si-d/2*co,z-1.5),(.2,.2,h+1.5),rot)
    box('wood',(x+d/2*si,y-d/2*co,z+h-.2),(w,.22,.2),rot);gable(x,y,w,d,z+h,rh,rot,.38,mat,'daub');out=rot-math.pi/2
    window(x-w*.33*co+(d/2+.04)*si,y-w*.33*si-(d/2+.04)*co,z+.75,.62,1.25,out,'glow',False);window(x+w*.33*co+(d/2+.04)*si,y+w*.33*si-(d/2+.04)*co,z+.75,.62,1.25,out,'glow',False);box('dark',(x+(d/2+.02)*si,y-(d/2+.02)*co,z),(1.0,.1,1.95),rot)
def lookout(x,y,z,h=6.5,w=1.9,fire=0,mat='roof'):
    # four legs, a railed platform and a small roof, or an open fire
    for a in(-1,1):
        for b in(-1,1):post(x+a*w/2,y+b*w/2,z-2.5,h+2.5+(0 if fire else 2.3),.19)
    for k in(.32,.68):
        for q in(-1,1):box('wood',(x,y+q*w/2,z+h*k),(w,.14,.18));box('wood',(x+q*w/2,y,z+h*k),(.14,w,.18))
    box('wood',(x,y,z+h),(w+.9,w+.9,.28))
    for q in(-1,1):box('wood',(x,y+q*(w/2+.4),z+h+.28),(w+.9,.12,.75));box('wood',(x+q*(w/2+.4),y,z+h+.28),(.12,w+.9,.75))
    if fire:brazier(x,y,z+h+.2,fire)
    else:lathe(mat,x,y,[(w*1.0,z+h+2.2),(w*.5,z+h+3.4),(.03,z+h+4.7)],4,False);flag(x,y,z+h+4.5,1.7,1.5,.85)
def wheel(x,y,z,r=2.0,w=.8,n=16):
    # a mill wheel, seen from the front
    for a,b in zip(np.linspace(0,2*math.pi,n+1),np.linspace(0,2*math.pi,n+1)[1:]):
        for yy in(y-w/2,y+w/2):add('wood',[(x+q*math.cos(t),yy,z+q*math.sin(t)) for t in(a,b) for q in(r*.82,r)],[(0,1,3,2)])
        c,s=math.cos(a),math.sin(a);add('wood',[(x+q*c,yy,z+q*s) for q in(r*.8,r*1.1) for yy in(y-w/2,y+w/2)],[(0,1,3,2)])
    for a in np.linspace(0,math.pi,5)[:-1]:c,s=math.cos(a),math.sin(a);add('wood',[(x-r*.85*c-.09*s,y-w/2-.03,z-r*.85*s+.09*c),(x+r*.85*c-.09*s,y-w/2-.03,z+r*.85*s+.09*c),(x+r*.85*c+.09*s,y-w/2-.03,z+r*.85*s-.09*c),(x-r*.85*c+.09*s,y-w/2-.03,z-r*.85*s-.09*c)],[(0,1,2,3)])
def stairs(pts,w=1.3,step=.42):
    # points are (x,y,z); flat treads with a low kerb
    for (a,b) in zip(pts,pts[1:]):
        a=np.array(a,float);b=np.array(b,float);d=b-a;L=math.hypot(d[0],d[1]);n=max(1,int(max(L/step,abs(d[2])/.24)));r=math.atan2(d[1],d[0])
        for k in range(n):m=a+d*((k+.5)/n);box('floor',(m[0],m[1],m[2]-1.4),(L/n*1.05,w,1.4),r)
        for s in(-1,1):
            nx,ny=-math.sin(r)*s*w/2,math.cos(r)*s*w/2
            for k in range(n):m=a+d*((k+.5)/n);box('stone',(m[0]+nx,m[1]+ny,m[2]-1.5),(L/n*1.05,.2,1.85),r)
def heightfield(mat,f,x0,x1,y0,y1,n=420,cut=None):
    m=int(n*(y1-y0)/(x1-x0));X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,m));Z=f(X,Y);V=list(zip(X.ravel(),Y.ravel(),Z.ravel()));F=[]
    keep=cut(X,Y,Z) if cut else np.ones_like(X,bool)
    for j in range(m-1):
        for i in range(n-1):
            if keep[j,i] or keep[j,i+1] or keep[j+1,i] or keep[j+1,i+1]:a=j*n+i;F.append((a,a+1,a+n+1,a+n))
    add(mat,V,F,[[(0,0)]*4]*len(F))
# ---- materials ----
def drift(N,L,lo,hi,scale=.9,spread=.5):
    # 0 to 1: how much snow lies at a point, by how flat it is and by a slow noise
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector'])
    k=N.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';L.new(n.outputs['Fac'],k.inputs[0]);k.inputs[1].default_value=spread;k.inputs[2].default_value=-spread/2;a=N.new('ShaderNodeMath');a.operation='ADD';L.new(s.outputs['Z'],a.inputs[0]);L.new(k.outputs[0],a.inputs[1])
    r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=lo;r.inputs['From Max'].default_value=hi;L.new(a.outputs[0],r.inputs['Value']);return r.outputs[0]
ROOF_SNOW=(.10,.52,.7,1.5)
def material(name,snow):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.85
    def node(t,**k):
        q=N.new(t)
        for a,v in k.items():
            if a in q.inputs:q.inputs[a].default_value=v
            else:setattr(q,a,v)
        return q
    def snowed(col,amount=1.,lo=.45,hi=.75):
        if not snow:return col
        g=node('ShaderNodeNewGeometry');s=node('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);n=node('ShaderNodeTexNoise',Scale=.9);tc=node('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector'])
        a=node('ShaderNodeMath',operation='ADD');L.new(s.outputs['Z'],a.inputs[0]);k=node('ShaderNodeMath',operation='MULTIPLY_ADD');L.new(n.outputs['Fac'],k.inputs[0]);k.inputs[1].default_value=.5;k.inputs[2].default_value=-.25;L.new(k.outputs[0],a.inputs[1])
        r=node('ShaderNodeMapRange');r.inputs['From Min'].default_value=lo;r.inputs['From Max'].default_value=hi;r.inputs['To Max'].default_value=amount;L.new(a.outputs[0],r.inputs['Value']);x=node('ShaderNodeMix',data_type='RGBA');L.new(r.outputs[0],x.inputs['Factor']);L.new(col,x.inputs[6]);x.inputs[7].default_value=(.86,.90,.95,1);return x.outputs[2]
    tc=node('ShaderNodeTexCoord')
    if name=='stone':
        br=node('ShaderNodeTexBrick',Scale=1.0);br.inputs['Brick Width'].default_value=.62;br.inputs['Row Height'].default_value=.27;br.inputs['Mortar Size'].default_value=.018;br.inputs['Color1'].default_value=(.70,.64,.53,1);br.inputs['Color2'].default_value=(.56,.51,.43,1);br.inputs['Mortar'].default_value=(.34,.31,.27,1);L.new(tc.outputs['UV'],br.inputs['Vector'])
        n=node('ShaderNodeTexNoise',Scale=.35,Detail=6);L.new(tc.outputs['Object'],n.inputs['Vector']);r=node('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.70,.70,.72,1);r.color_ramp.elements[1].position=.68;r.color_ramp.elements[1].color=(1.12,1.08,1.0,1);L.new(n.outputs['Fac'],r.inputs[0]);x=node('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');x.inputs['Factor'].default_value=1;L.new(br.outputs['Color'],x.inputs[6]);L.new(r.outputs[0],x.inputs[7]);L.new(snowed(x.outputs[2],.95,.6,.9),b.inputs['Base Color'])
        bu=node('ShaderNodeBump',Strength=.35,Distance=.05);L.new(br.outputs['Fac'],bu.inputs['Height']);bu.invert=True;L.new(bu.outputs[0],b.inputs['Normal'])
    elif name=='roof':
        br=node('ShaderNodeTexBrick',Scale=1.0);br.inputs['Brick Width'].default_value=.34;br.inputs['Row Height'].default_value=.26;br.inputs['Mortar Size'].default_value=.02;br.inputs['Color1'].default_value=(.62,.62,.62,1);br.inputs['Color2'].default_value=(.46,.46,.46,1);br.inputs['Mortar'].default_value=(.22,.22,.22,1);L.new(tc.outputs['UV'],br.inputs['Vector']);col=br.outputs['Color']
        if snow:x=node('ShaderNodeMix',data_type='RGBA');L.new(drift(N,L,*ROOF_SNOW),x.inputs['Factor']);L.new(col,x.inputs[6]);x.inputs[7].default_value=(.86,.90,.95,1);col=x.outputs[2]
        L.new(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5
        bu=node('ShaderNodeBump',Strength=.4,Distance=.05);L.new(br.outputs['Fac'],bu.inputs['Height']);bu.invert=True;L.new(bu.outputs[0],b.inputs['Normal'])
    elif name=='thatch':
        w=node('ShaderNodeTexNoise',Scale=1.0,Detail=5);mp=node('ShaderNodeMapping');mp.inputs['Scale'].default_value=(5.5,.9,1);L.new(tc.outputs['UV'],mp.inputs['Vector']);L.new(mp.outputs[0],w.inputs['Vector']);q=node('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.34;q.color_ramp.elements[0].color=(.14,.095,.045,1);q.color_ramp.elements[1].position=.66;q.color_ramp.elements[1].color=(.47,.35,.17,1);L.new(w.outputs['Fac'],q.inputs[0]);L.new(snowed(q.outputs[0],.95,.35,.7),b.inputs['Base Color']);bu=node('ShaderNodeBump',Strength=.6,Distance=.10);L.new(w.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal'])
    elif name=='rock':
        g=node('ShaderNodeNewGeometry');s=node('ShaderNodeSeparateXYZ');L.new(g.outputs['True Normal'],s.inputs[0]);n=node('ShaderNodeTexNoise',Scale=.55,Detail=9,Roughness=.62);mp=node('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.42);L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],n.inputs['Vector'])
        r=node('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[0].color=(.085,.085,.092,1);e[1].position=.72;e[1].color=(.335,.32,.305,1);L.new(n.outputs['Fac'],r.inputs[0])
        gr=node('ShaderNodeMapRange');gr.inputs['From Min'].default_value=.72;gr.inputs['From Max'].default_value=.90;L.new(s.outputs['Z'],gr.inputs['Value']);p=node('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],p.inputs[0]);lo=node('ShaderNodeMapRange');lo.inputs['From Min'].default_value=17;lo.inputs['From Max'].default_value=3;L.new(p.outputs['Z'],lo.inputs['Value']);mu=node('ShaderNodeMath',operation='MULTIPLY');L.new(gr.outputs[0],mu.inputs[0]);L.new(lo.outputs[0],mu.inputs[1])
        n2=node('ShaderNodeTexNoise',Scale=1.7,Detail=5);L.new(tc.outputs['Object'],n2.inputs['Vector']);gc=node('ShaderNodeValToRGB');gc.color_ramp.elements[0].position=.3;gc.color_ramp.elements[0].color=(.075,.12,.05,1);gc.color_ramp.elements[1].position=.7;gc.color_ramp.elements[1].color=(.20,.25,.11,1);L.new(n2.outputs['Fac'],gc.inputs[0])
        x=node('ShaderNodeMix',data_type='RGBA');L.new(mu.outputs[0],x.inputs['Factor']);L.new(r.outputs[0],x.inputs[6]);L.new(gc.outputs[0],x.inputs[7]);L.new(snowed(x.outputs[2],1,.42,.70),b.inputs['Base Color']);bu=node('ShaderNodeBump',Strength=.75,Distance=.35);L.new(n.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal'])
    elif name in('glow','ember','hearth','fire','beacon'):
        b.inputs['Base Color'].default_value=(.02,.02,.02,1);c,e={'glow':((1,.47,.11,1),1.55),'ember':((1,.42,.10,1),2.4),'hearth':((1,.40,.08,1),1.5),'fire':((1,.36,.05,1),2.6),'beacon':((1,.74,.34,1),1.9)}[name];b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=e
    elif name=='water':
        n=node('ShaderNodeTexNoise',Scale=1.2,Detail=6);mp=node('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.4,1,.16);L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],n.inputs['Vector']);r=node('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(.20,.42,.52,1);r.color_ramp.elements[1].position=.60;r.color_ramp.elements[1].color=(.92,.97,1,1);L.new(n.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35;L.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.30
    else:
        col={'trim':(.74,.69,.58),'floor':(.50,.44,.34),'cloth':(.62,.62,.62),'gold':(.86,.60,.20),'dark':(.10,.08,.065),'black':(.012,.012,.016),'statue':(.34,.335,.33),'rubble':(.23,.225,.22),'foam':(.93,.96,1),'wood':(.27,.165,.09),'daub':(.60,.53,.42)}[name];c=node('ShaderNodeRGB');c.outputs[0].default_value=(*col,1);L.new(snowed(c.outputs[0],.9,.35,.8) if name in('floor','trim','statue','rubble','wood','daub') else c.outputs[0],b.inputs['Base Color'])
        if name=='foam':b.inputs['Emission Color'].default_value=(.8,.92,1,1);b.inputs['Emission Strength'].default_value=.30
        if name=='gold':b.inputs['Metallic'].default_value=.7;b.inputs['Roughness'].default_value=.35
    return m
OWNED=('roof','cloth')
LAMPS=[]
def lamp(p,w,c=(1,.55,.2)):LAMPS.append((p,w,c))
def build(snow=0):
    for name,(V,F,U) in M.items():
        me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);uv=me.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',np.array(U,float).ravel());me.materials.append(material(name,snow));me.update()
        ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob)
        if name in('rock','water','foam'):me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
def scene(view,ppu,samples,elev=38,sun=4.2):
    # view: x0,x1 across; bottom and top in picture units, measured from the ground point (0,0,0)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.max_bounces=5;s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.cycles.use_denoising=False
    x0,x1,b,t=view;s.render.resolution_x=round((x1-x0)*ppu);s.render.resolution_y=round((t-b)*ppu);s.render.resolution_percentage=100
    e=math.radians(elev);cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.sensor_fit='HORIZONTAL';cam.ortho_scale=x1-x0;cam.clip_end=600;o=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(o);s.camera=o
    up=np.array([0,math.sin(e),math.cos(e)]);back=np.array([0,-math.cos(e),math.sin(e)]);c=np.array([(x0+x1)/2,0,0])+up*(b+t)/2+back*200;o.location=c;o.rotation_euler=(math.pi/2-e,0,0)
    l=bpy.data.lights.new('sun','SUN');l.energy=sun;l.angle=.03;l.color=(1,.93,.80);lo=bpy.data.objects.new('sun',l);bpy.context.collection.objects.link(lo);d=np.array([-.80,-.42,.74]);from mathutils import Vector;lo.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
    for p,pw,c in LAMPS:q=bpy.data.lights.new('lamp','POINT');q.energy=pw;q.color=c;q.shadow_soft_size=.6;qo=bpy.data.objects.new('lamp',q);qo.location=p;bpy.context.collection.objects.link(qo)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.56,.66,.86,1);w.node_tree.nodes['Background'].inputs[1].default_value=.85
def render(path,mask=None,snow=0):
    # The rock itself is not in the picture: the game's own mountain is raised in the same shape (see land() below), so castle and mountain are one piece.
    # Here it only hides what stands behind it, throws its shadow and takes the castle's.
    s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';rock=bpy.data.objects['rock'];rock.is_holdout=True;s.render.filepath=path;bpy.ops.render.render(write_still=True)
    def plain(name,c):
        m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;n.clear();q=n.new('ShaderNodeEmission');q.inputs[0].default_value=c;out=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(q.outputs[0],out.inputs[0]);return m
    works=[ob for ob in bpy.data.objects if ob.type=='MESH' and ob is not rock]
    # the castle's shadow on the rock: the rock in white clay with the castle unseen, over the same without it
    rock.is_holdout=False;clay=bpy.data.materials.new('clay');clay.use_nodes=True;clay.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.8,.8,.8,1);clay.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;rock.data.materials[0]=clay
    for ob in works:ob.visible_camera=False
    for ob in bpy.data.objects:
        if ob.type=='LIGHT' and ob.data.type=='POINT':ob.hide_render=True
    full=s.cycles.samples;s.cycles.samples=40;s.render.resolution_percentage=50
    for k in(1,0):
        for ob in works:ob.hide_render=not k
        s.render.filepath=path.replace('.png','-lit%d.png'%k);bpy.ops.render.render(write_still=True)
    s.render.resolution_percentage=100;rock.is_holdout=True
    for ob in works:ob.visible_camera=True;ob.hide_render=False
    if mask:
        on=plain('on',(1,1,1,1));off=plain('off',(0,0,0,1))
        for ob in works:ob.data.materials[0]=on if ob.name in OWNED else off
        if snow and 'roof' in bpy.data.objects:
            rm=on.copy();N=rm.node_tree.nodes;L=rm.node_tree.links;e=next(q for q in N if q.type=='EMISSION');v=N.new('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;L.new(drift(N,L,*ROOF_SNOW),v.inputs[1]);L.new(v.outputs[0],e.inputs[0]);bpy.data.objects['roof'].data.materials[0]=rm
        s.cycles.samples=24;s.render.filepath=mask;bpy.ops.render.render(write_still=True)
def land(f,X,step=.75):
    # the rock's heights on a grid, for the game: rows from the front to the back, 32 steps to a unit, as base64 of 16-bit numbers
    import base64;x0,x1,y0,y1=X;W=int((x1-x0)/step)+1;H=int((y1-y0)/step)+1;x,y=np.meshgrid(x0+np.arange(W)*step,y0+np.arange(H)*step);z=np.clip(f(x,y),0,None)
    return dict(x=x0,y=y0,step=step,w=W,h=H,z=base64.b64encode((z*32).round().astype('<u2').tobytes()).decode())

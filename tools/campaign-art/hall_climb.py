# Levels 1 to 5 of every building in hall_sites.py and hall_sites2.py, by Mark's rule for the lower levels (HOUSE_CASTLES.md, "The climb"; Dec 31: "Yes,
# buildings too"): 1 and 2 are humble and show nothing of the showpiece, at 3 the first of it is laid, at 4 it is half up and plainly unfinished, at 5 it
# stands but bare, and only level 6, which is drawn in those two files and stays as it is, has it all. No two showpieces go up the same way.
# What is not named here is drawn in hall_levels.py. Inside plot() x and y run along the building's own walls, 0,0 is the middle of its ground.
import numpy as np,hall_sites as HS,hall_sites2 as Z,hall_sites3 as Z3,hall_levels as L
globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
def mod(D):return getattr(Z3,D,None) or getattr(Z,D,None) or getattr(HS,D)
def mid(D,R):return Z3.SPOT.get(D,{}).get(R) or L.mid(D,R)  # where the building's own 0,0 is
class plot(at):
    def __init__(s,D,R,k=1,rot=T,dx=0,dy=0):x,y=mid(D,R);c,i=math.cos(rot),math.sin(rot);super().__init__(x+dx*c-dy*i,y+dx*i+dy*c,rot,k)
# ---- the finished building with pieces of it left out ----
def _marks():return {m:(len(q[0]),len(q[1]),len(q[2])) for m,q in K.M.items()},len(K.LAMPS)
def _take(b):
    # what was drawn since b, as polygons of x,y,z,u,v ; and it is gone from the scene
    n,l=b;P={}
    for m,q in K.M.items():
        a,f,u=n.get(m,(0,0,0));V=q[0];o=[];k=u
        for F in q[1][f:]:o.append(np.array([(*V[i],*q[2][k+j]) for j,i in enumerate(F)],float));k+=len(F)
        P[m]=o;del q[0][a:],q[1][f:],q[2][u:]
    A=K.LAMPS[l:];del K.LAMPS[l:];return P,A
def _give(m,p,f,seen):
    q=K.M[m];F=[]
    for v in p:
        w=tuple(float(c) for c in f(v[:3]));k=(m,round(w[0],3),round(w[1],3),round(w[2],3))
        if k not in seen:seen[k]=len(q[0]);q[0].append(w)
        F.append((seen[k],(v[3],v[4])))
    F=[a for i,a in enumerate(F) if a[0]!=F[i-1][0]]  # a face that meets a pole there twice
    if len({a[0] for a in F})==len(F)>2:q[1].append(tuple(a[0] for a in F));q[2].extend(a[1] for a in F)
def _clip(p,h):
    a,b,c,d=h;s=p[:,0]*a+p[:,1]*b+p[:,2]*c-d
    if (s<=1e-6).all():return p
    if (s>=-1e-6).all():return None
    o=[]
    for i in range(len(p)):
        j=(i+1)%len(p)
        if s[i]<=0:o.append(p[i])
        if (s[i]<0)!=(s[j]<0) and s[i]!=s[j]:t=s[i]/(s[i]-s[j]);0<t<1 and o.append(p[i]+(p[j]-p[i])*t)
    return np.array(o) if len(o)>2 else None
def _hole(p,b):
    # what is left of a polygon outside the box b
    o=[]
    for h in((-1,0,0,-b[0]),(1,0,0,b[1]),(0,-1,0,-b[2]),(0,1,0,b[3]),(0,0,-1,-b[4]),(0,0,1,b[5])):
        a,c,d,e=h;q=_clip(p,(-a,-c,-d,-e))
        if q is not None:o.append(q)
        p=_clip(p,h)
        if p is None:return o
    return o
def under(z):return [[(0,0,1,z)]]
def steps(*q):
    # steps(z0,x1,z1,x2,z2...): from the left it stands up to z0 as far as x1, then up to z1 as far as x2, and so on. None: all of it
    o=[];lo=-99
    for k in range(0,len(q),2):hi=q[k+1] if k+1<len(q) else 99;o.append([(-1,0,0,-lo),(1,0,0,hi)]+([(0,0,1,q[k])] if q[k] is not None else []));lo=hi
    return o
FAR=[[(0,0,0,1)]]
def great(D,R,lv=6,k=1.0,keep=FAR,own={},drop=(),turn={},minus=(),bare=(),cut=(),paint=(),caps=(),bone='beam',basket=None,dx=0,dy=0,z=0,rot=T,lamps=1,only=None,fn=None):
    # keep: what is left standing, as cells that do not overlap (each a list of half spaces). own: the same for one material. drop: materials left out. turn: one
    # material for another. minus: boxes x0,x1,y0,y1,z0,z1[,materials]: what has its middle in one is left out. cut: the same, but cut clean along the box. paint: x0,x1,y0,y1,z0,z1,material,other: the other material there. caps: material,z,x0,x1,y0,y1: the top of what is cut at z is closed. bare: materials (roofs) that show their rafters where keep cuts them.
    # basket: (materials, step, rod's material, radius) what keep cuts of these stands as a frame of hoops.
    x0,y0=mid(D,R);c,i=math.cos(rot),math.sin(rot);was=HS.LV;HS.LV=Z.LV=Z3.LV=lv;b=_marks()
    try:(fn or getattr(mod(D),R))()
    finally:HS.LV=Z.LV=Z3.LV=was
    P,A=_take(b);seen={};inn=lambda v:((v[0]-x0)*c+(v[1]-y0)*i,-(v[0]-x0)*i+(v[1]-y0)*c,v[2]);f=lambda v:(x0+(v[0]*k+dx)*c-(v[1]*k+dy)*i,y0+(v[0]*k+dx)*i+(v[1]*k+dy)*c,v[2]*k+z);bar=[]
    for m,ps in P.items():
        if m=='clear':[_give(m,np.array([(*inn(v),v[3],v[4]) for v in p]),f,seen) for p in ps];continue
        if only and m not in only:continue
        n=turn.get(m,m)
        for p in ps:
            p=np.array([(*inn(v),v[3],v[4]) for v in p]);q=p[:,:3].mean(0)
            if any(a[0]<q[0]<a[1] and a[2]<q[1]<a[3] and a[4]<q[2]<a[5] and(len(a)<7 or m in a[6]) for a in minus):continue
            for a in paint:
                if a[0]<q[0]<a[1] and a[2]<q[1]<a[3] and a[4]<q[2]<a[5] and m==a[6]:n=a[7]
            if m not in drop:
                for cell in own.get(m,keep):
                    r=p
                    for h in cell:
                        r=_clip(r,h)
                        if r is None:break
                    if r is None:continue
                    O=[r]
                    for a in cut:
                        if len(a)<7 or m in a[6]:O=[q for v in O for q in _hole(v,a)]
                    for v in O:_give(n,v,f,seen)
            if m in bare or basket and m in basket[0]:bar.append((m,p))
    for a in caps:
        # the hull of the corners that lie in the cut
        W=[(float(v[0]),float(v[1])) for p in P.get(a[0],()) for v0 in [np.array([(*inn(v),v[3],v[4]) for v in p])] for v in [w for w in (_clip(v0,(0,0,1,a[1])) if (v0[:,2]>a[1]).any() and (v0[:,2]<a[1]).any() else ()) if abs(w[2]-a[1])<1e-3] if a[2]<v[0]<a[3] and a[4]<v[1]<a[5]];W=sorted(set(W));H=[]
        if len(W)<3:continue
        for Q in(W,W[::-1]):
            h=[]
            for q in Q:
                while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])<=0:h.pop()
                h.append(q)
            H+=h[:-1]
        add(turn.get(a[0],a[0]),[f((u,v,a[1])) for u,v in H],[tuple(range(len(H)))])
    gone=lambda q,m:not any(all(a*q[0]+b*q[1]+c*q[2]<=d+.05 for a,b,c,d in cell) for cell in own.get(m,keep))
    for m,p in bar:
        if m in bare and len(p)==4:
            # rafters from eave to ridge, and two purlins across
            e=[np.linalg.norm(p[(j+1)%4,:3]-p[j,:3]) for j in range(4)];g=p[:,:3]
            if min(e)<.9:continue
            if abs(g[1,2]-g[0,2])>abs(g[2,2]-g[1,2]):g=np.roll(g,-1,0)
            w=np.linalg.norm(g[1]-g[0]);N=max(1,int(w/1.5))
            for j in range(N+1):
                t=j/N;a,d=g[0]+(g[1]-g[0])*t,g[3]+(g[2]-g[3])*t
                if gone((a+d)/2,m):rod(bone,f(a),f(d),.15,4)
            for t in(.06,.5,.94):
                a,d=g[0]+(g[3]-g[0])*t,g[1]+(g[2]-g[1])*t;S=[a+(d-a)*u for u in np.linspace(0,1,N+1)]
                for u,v in zip(S,S[1:]):gone((u+v)/2,m) and rod(bone,f(u),f(v),.13,4)
        elif basket and m in basket[0]:
            for ax,st in((2,basket[1]),(0,basket[1]*1.15)):
                s=p[:,ax]
                for h in np.arange(math.ceil(s.min()/st)*st,s.max(),st):
                    o=[]
                    for a in range(len(p)):
                        d=(a+1)%len(p)
                        if (s[a]-h)*(s[d]-h)<0:o.append(p[a,:3]+(p[d,:3]-p[a,:3])*(h-s[a])/(s[d]-s[a]))
                    if len(o)==2 and np.linalg.norm(o[1]-o[0])>.05 and gone((o[0]+o[1])/2,m):rod(basket[2],f(o[0]),f(o[1]),basket[3],4)
    for p,w,o in A if lamps else():
        q=inn(p)
        if not gone(q,None) and not any(a[0]<q[0]<a[1] and a[2]<q[1]<a[3] and a[4]<q[2]<a[5] and len(a)<7 for a in minus):K.LAMPS.append((f(p),w*k*k*lamps,o))
# ---- what a building site has ----
def scaf(x,y,w,d,h,rot=0,lift=3.4,top=1,mat='log'):
    # poles, rails and plank floors round something w by d
    with at(x,y,rot):
        a,b=w/2,d/2;nx,ny=max(1,round(w/3.4)),max(1,round(d/3.4));P=[(-a+w*j/nx,q*b) for j in range(nx+1) for q in(-1,1)]+[(q*a,-b+d*j/ny) for j in range(1,ny) for q in(-1,1)]
        for u,v in P:rod(mat,(u,v,0),(u,v,h+.9),.13,5)
        n=max(1,round(h/lift))
        for j in range(1,n+1):
            e=h*j/n;[rod(mat,(-a-.4,q*b,e),(a+.4,q*b,e),.10,4) for q in(-1,1)];[rod(mat,(q*a,-b-.4,e),(q*a,b+.4,e),.10,4) for q in(-1,1)]
            [rod(mat,(q*a if s else -a*q,-b,e-h/n),(q*a if s else -a*q,b,e),.08,4) for q in(-1,1) for s in(j%2,)];rod(mat,(-a,-b,e-h/n) if j%2 else (a,-b,e-h/n),(-a+w/nx,-b,e) if j%2 else (a-w/nx,-b,e),.08,4)
        if top:[box('plank',(0,q*(b-.1),h+.02),(w+.8,1.2,.14)) for q in(-1,1)];[box('plank',(q*(a-.1),0,h+.02),(1.2,d-.6,.14)) for q in(-1,1)]
def deck(x,y,w,d,z,rot=0,mat='plank'):box(mat,(x,y,z-.2),(w,d,.2),rot)
def crane(x,y,h,reach,ang=0,load='block',drop=.45,z=0):
    # a mast on four feet, a jib and its strut, a drum to wind, and what hangs from it
    with at(x,y,ang,1,z):
        rod('beam',(0,0,0),(0,0,h),.26,6);[rod('beam',(1.7*c,1.7*s,0),(0,0,2.6),.16,5) for c,s in((1,1),(1,-1),(-1,1),(-1,-1))];rod('beam',(-reach*.32,0,h-.5),(reach,0,h+.5),.2,6);rod('beam',(0,0,h*.58),(reach*.62,0,h+.1),.15,5);rod('leather',(-reach*.3,0,h-.5),(0,0,h+1.2),.06,4);rod('leather',(0,0,h+1.2),(reach*.95,0,h+.5),.06,4);rod('beam',(0,0,h-.2),(0,0,h+1.3),.18,5)
        lathe_y('timber',0,.6,1.9,.95,1.2,14);e=(h+.4)*(1-drop);rod('leather',(reach*.95,0,h+.4),(reach*.95,0,e),.07,4)
        if load=='block':box('stone',(reach*.95,0,e-1.5),(1.7,1.2,1.1),.3);[rod('leather',(reach*.95,0,e),(reach*.95+q*.7,0,e-.4),.05,4) for q in(-1,1)]
        elif load=='beam':rod('beam',(reach*.95-2.2,0,e-.7),(reach*.95+2.2,.3,e-.5),.24,6);[rod('leather',(reach*.95,0,e),(reach*.95+q*1.2,0,e-.55),.05,4) for q in(-1,1)]
def blocks(x,y,rows=2,rot=0,mat='stone',s=1):[box(mat,(x+((j-(rows-r)/2)*1.35*math.cos(rot)+.1*r)*s,y+(j-(rows-r)/2)*1.35*math.sin(rot)*s,r*.8*s),(1.2*s,.95*s,.76*s),rot+.05*(j-r)) for r in range(rows) for j in range(rows-r+1)]
def logs(x,y,rot=0,w=4.2,mat='log'):[rod(mat,(x-w/2*math.cos(rot)-o*math.sin(rot),y-w/2*math.sin(rot)+o*math.cos(rot),z),(x+w/2*math.cos(rot)-o*math.sin(rot),y+w/2*math.sin(rot)+o*math.cos(rot),z),.27,7) for o,z in((-.56,.27),(0,.27),(.56,.27),(-.28,.75),(.28,.75))]
def ladder(p,q,w=.55,mat='timber'):
    p,q=np.array(p,float),np.array(q,float);n=int(np.linalg.norm(q-p)/.8);[rod(mat,p+(s*w,0,0),q+(s*w,0,0),.08,4) for s in(-1,1)];[rod(mat,p+(q-p)*j/n+(-w,0,0),p+(q-p)*j/n+(w,0,0),.06,4) for j in range(1,n)]
def heap(x,y,r=1.8,mat='spoil',seed=1):lathe(mat,x,y,[(r,-.05),(r*.72,.55*r*.7),(r*.3,.95*r*.7),(.05,1.05*r*.7)],11,False);rocks(x,y,r*1.05,r*.9,7,.42,seed,mat)
def glowhut(x,y,r,h,rh,cap='cone',mat='stone',rm='roof'):
    # a mage's first house: round, small, blue light in the door
    lathe(mat,x,y,[(r+.3,-.1),(r+.05,.7),(r,h)],20);cone(x,y,r+.45,h,rh,18,rm) if cap=='cone' else dome(x,y,r+.05,h,rh,6,rm,fin='trim');window(x,y-r-.03,.1,1.1,2.0,-PI/2,'crystal');[window(x+(r+.02)*math.cos(a),y+(r+.02)*math.sin(a),h*.42,.5,1.1,a,'crystal') for a in(-2.5,-.65)];lamp((x,y-r-1.8,1.6),46,(.25,.6,1))
def glowtent(x,y,r=1.6,h=3.6):
    # a tent with a blue light inside, a table of books and jars
    tent(x,y,r,h);window(x,y-r*1.0,.05,.8,1.5,-PI/2,'crystal',False);lamp((x,y-r-1.4,1.4),40,(.25,.6,1));box('plank',(x+r+1.3,y-.6,.85),(1.7,.9,.14));[rod('log',(x+r+1.3+q*.7,y-.6,0),(x+r+1.3+q*.7,y-.6,.85),.07,4) for q in(-1,1)];ball('crystal',x+r+1.0,y-.6,1.2,.2,.2,.28,7);box('red',(x+r+1.7,y-.6,.99),(.5,.4,.2),.3)
def men_(n,y=-2.6,w=2.4,x=0):[dummy(x-w*(n-1)/2+w*k,y-.5*(k%2),.1,1.25) for k in range(n)]
def yardof(n,mat,seed,a=(4.8,5.8,7.2),b=(3.6,4.4,5.2)):patch(a[n-1],b[n-1],mat,seed)
def old(D,R,n,**q):great(D,R,n,fn=lambda:getattr(getattr(L,D),R)(n),**q)
# ==== the first four ====
def ironhut(x,y,w,d,h,rh,rot=0,n=2):ironhall(x,y,w,d,0,h,rh,rot,nwin=n)
class metalhold:
    # the iron bear: his paws first, then a body without a head, then the whole bear, cold
    def armory(n):
        g=lambda lv=6,**q:great('metalhold','armory',lv,**q)
        if n<4:
            with plot('metalhold','armory'):
                yardof(n,'coal',4,(5.4,6.4,11.0),(4.2,5.0,8.6))
                if n==1:shed(5.6,3.6,3.2,1.9,-.6,2.0,'roof');box('stone',(-.8,2.6,0),(2.8,1.7,2.2),0,.1);forge(-.8,1.7,.1,1.6,1.6);tools(1);logs(4.0,1.6,.3,2.6)
                if n==2:ironhut(-.6,2.6,7.0,4.4,3.6,2.8);forge(-2.4,.35,.1,1.7,2.3);lamp((-2.4,-1.6,1.6),70);chimney(2.4,4.2,1.5,0,8.6);tools(2);shed(3.4,2.6,2.6,1.2,5.0,-.6,'roof','beam',None);blocks(5.0,-.8,1)
                if n==3:ironhut(-4.6,5.4,8.6,5.2,4.4,3.4,0,3);forge(-6.4,2.75,.1,1.9,2.6);forge(-2.8,2.75,.1,1.9,2.6);lamp((-4.6,.4,2),110);chimney(-8.0,6.6,1.8,0,11.0);ingots(6.0,-6.6,.3,1.3,3);blocks(8.4,2.6,2,.4,'iron');anvil(-6.6,-1.4,.2,1.6);rack(-9.0,.2,.3,4,2.3,'sword');crane(8.0,5.6,9.0,5.6,PI+.5,'beam',.35)
            if n==3:g(keep=under(5.4),k=.66,dx=2.0,dy=-2.4,drop=('lava','ember','fire','gold'),cut=((4.6,14,-1,14,-1,30),),minus=((-14,-2,-14,-6.4,-1,2.2),),lamps=0)
            if n==3:
                with plot('metalhold','armory'):deck(1.8,-1.6,5.2,4.4,3.4)
        if n==4:
            g(keep=under(12.4),k=.92,drop=('lava','gold','fire','ember'),lamps=0,minus=((-14,-2,-14,-6.4,-1,2.2),))
            with plot('metalhold','armory',.92):
                scaf(-.6,.8,13.0,12.4,11.6);deck(-.4,1.8,9.4,8.0,11.7);deck(-.4,.6,5,10.6,11.7);crane(-.4,2.6,8.4,6.6,-.5,'beam',.35,11.9);ingots(6.4,-8.6,.3,1.5,3);logs(-6.6,-9.6,.2)
                # the head waits below
                with at(5.4,-8.4,.5,1.05):[ball('bear',*q) for q in((0,0,1.7,1.9,1.8,1.7),(0,-1.5,1.2,1.0,1.0,.85),(-1.45,.3,3.2,.6,.4,.6),(1.45,.3,3.2,.6,.4,.6))];[ball('coal',s*.75,-1.55,2.2,.25,.2,.2,8) for s in(-1,1)]
        if n==5:g(drop=('lava','gold','fire','ember'),turn={},k=.97,lamps=0,minus=((-14,-2,-14,-6.4,-1,2.2),(5.2,14,3,16,2.4,30)))
    def barracks(n):
        g=lambda lv=6,**q:great('metalhold','barracks',lv,**q)
        if n<4:
            with plot('metalhold','barracks'):
                yardof(n,'sand',6,(5.2,6.4,7.4),(4.0,4.8,5.8))
                if n==1:tent(-2.0,1.8,1.7,4.0);tent(1.6,2.4,1.4,3.4);men_(2,-1.8);torch(4.0,-.6)
                if n==2:hut(-1.4,2.4,6.4,3.8,3.0,2.6,0,'stone','roof');hut(3.9,.6,3.0,3.0,2.6,2.2,PI/2,'timber','roof');men_(3,-2.8,2.2,-1.2);torch(-5.0,-1.2)
                if n==3:ironhut(0,2.6,9.4,4.8,4.4,3.4,0,4);door(0,.1,.1,1.6,2.6);shield(0,.0,3.4,.7);men_(4,-2.6);[fence(a,b,1.3) for a,b in(((-6.6,1),(-6.6,-5)),((-6.6,-5),(-1.4,-5)),((1.4,-5),(6.6,-5)),((6.6,-5),(6.6,1)))];rack(-5.4,-.4,.2,4,2.3)
        if n==4:
            g(5,k=.92,keep=steps(8.2,-2.6,None),bare=('roof',),own={'roof':steps(None,1.0,0)},drop=('gold',),minus=((-8,-2.8,2,8,7.6,30),),cut=((-9,9,-9,-4.4,.32,30),))
            with plot('metalhold','barracks',.92):[fence(a,b,1.3) for a,b in(((-6.2,-5.6),(-1.2,-5.6)),((1.2,-5.6),(6.2,-5.6)))];scaf(-4.6,4.2,3.6,3.6,9.4);blocks(4.4,-5.6,2,.2);crane(-5.6,-.4,8.8,3.6,PI/2-.3,'block',.3)
        if n==5:g(5,k=.98,minus=((-8,-1.8,1.4,8,10.6,30),),cut=((-9,9,-9,-4.4,1.9,30),),drop=('gold',))
    def stables(n):
        g=lambda lv=6,**q:great('metalhold','stables',lv,**q)
        if n<4:
            with plot('metalhold','stables'):
                yardof(n,'straw',8,(5.0,6.4,7.4),(3.8,4.8,5.4))
                if n==1:shed(4.4,2.8,2.8,1.4,-1.0,2.0);horse(-.8,.6,-1.3,1.35,'bay');pen(4.6,3.4);hay(3.0,1.8,.3,.9)
                if n==2:shed(7.4,3.4,3.2,2.0,-.6,2.2,'roof','beam','stone');shed(3.0,3.2,2.6,1.2,4.6,-.6,'roof','beam',None);hay(4.6,-.6,.2,1.1);[horse(u,.8,-1.5,1.35,c) for u,c in((-2.4,'bay'),(1.0,'cream'))];pen(6.0,4.4,'beam')
                if n==3:ironhut(0,2.8,10.8,4.2,3.4,2.8,0,1);[(window(u,.62,0,1.6,2.6,-PI/2,'black'),horse(u,.6,-1.5,1.2,c)) for u,c in((-3.6,'bay'),(0,'cream'),(3.6,'mane'))];pen(6.8,4.6,'beam');hay(-5.6,-2.0,.3,1.1)
        if n==4:
            g(5,k=.92,bare=('roof',),own={'roof':steps(None,-1.6,0)},minus=((-8,-2.0,1.6,8,6.4,30),),cut=((-4,4,-9,9,10.0,30),(-3.6,1.8,-3,2.0,7.0,30,('stone','roof','glow','trim','iron','dark'))),drop=('gold',))
            with plot('metalhold','stables',.92):scaf(3.6,1.4,6.6,6.4,4.4);logs(4.2,-6.4,.2,4.6)
        if n==5:g(5,k=.98,cut=((-3.4,2.0,-1,4.4,9.6,30),(-8,-3.4,1.0,8,7.0,30)),drop=('gold',))
    def magetower(n):
        g=lambda lv=6,**q:great('metalhold','magetower',lv,**q)
        if n<4:
            with plot('metalhold','magetower'):
                yardof(n,'earth',9,(4.2,4.8,5.6),(3.2,3.6,4.6))
                if n==1:glowtent(-1.4,.8)
                if n==2:box('stone',(-.8,.6,0),(4.4,4.0,3.6),0,.03);box('iron',(-.8,.6,1.8),(4.55,4.15,.26));pyramid(-.8,.6,4.4,4.0,3.6,2.8,.4,False);window(-.8,-1.43,.1,1.1,2.1,-PI/2,'crystal');window(-2.2,-1.43,2.3,.5,1.0,-PI/2,'crystal');lamp((-.8,-3,1.6),46,(.25,.6,1));shed(2.0,2.6,2.2,.9,3.0,.4,'roof','beam')
                if n==3:sqtower(-.4,.6,4.6,0,6.4,3.6,band='iron');window(-.4,-1.75,.1,1.3,2.4,-PI/2,'crystal');lamp((-.4,-3.6,2),70,(.25,.6,1));blocks(3.6,-2.4,2,.3);[rod('iron',(2.6+.8*k,2.6,.2),(3.4+.8*k,.2,.3),.17,5) for k in range(3)]
        if n==4:
            g(k=.92,keep=under(10.6),lamps=0)
            with plot('metalhold','magetower',.92):scaf(-.4,.2,7.0,6.6,10.4);crane(-.4,.4,5.2,4.6,-.6,'block',.4,10.4);deck(-.4,.2,4.4,4.4,10.6);blocks(4.0,-4.6,2,.3)
        if n==5:g(k=.97,minus=((-9,9,-9,9,15.2,30,('gold','crystal')),(-6,-1.6,-9,9,15.6,30,('roof','stone','gold','trim','dark')),(1.4,6,-9,9,15.6,30,('roof','stone','gold','trim','dark')),(-9,9,-9,9,16,30,('gold',))),drop=('cloth',))
class coldwater:
    # the ore wheel is hung on its axle half a rim at a time; the hill is dug open door by door; the pit goes down until the crystal shows
    def armory(n):
        g=lambda lv=6,**q:great('coldwater','armory',lv,**q)
        if n<4:
            with plot('coldwater','armory'):
                yardof(n,'earth',4,(5.2,6.4,10.0),(4.0,4.8,6.6))
                if n==1:shed(5.4,3.4,3.1,1.8,-.4,1.8,'thatch');box('stone',(-.6,2.4,0),(2.6,1.6,2.1),0,.1);forge(-.6,1.55,.1,1.5,1.5);tools(1);cart(3.6,1.4,.1,.4,'spoil',1.0,2)
                if n==2:hut(-1.4,2.4,6.4,4.4,3.2,3.0,0,'stone','roof');forge(-3.0,.1,.1,1.6,2.0);lamp((-3,-2,1.6),80);chimney(2.6,3.6,1.5,0,7.8,None);tools(2);shed(3.2,2.6,2.6,1.1,4.6,-.4,'roof','log',None);cart(4.4,-.6,.1,1.4,'spoil',1.0,2)
                if n==3:
                    ironhall(1.0,3.4,9.6,5.4,0,4.4,3.4,band='copper',nwin=3);forge(-1.4,.6,.1,2.0,2.7);forge(1.8,.6,.1,2.0,2.7);lamp((0,-1.6,2),110);chimney(6.6,4.4,1.9,0,10.4,'copper')
                    # the axle on its trestle, rim timbers stacked beside it
                    [rod('beam',(-7.6+a*2.8,b,0),(-7.6,b,5.6),.32,6) for a in(-1,1) for b in(-3.0,.4)];lathe_y('copper',-7.6,-3.4,5.6,.8,4.4,14);[rod('rust',(-7.6,-2.6,5.6),(-7.6+3.4*math.cos(a),-2.6,5.6+3.4*math.sin(a)),.16,5) for a in(.3,1.35,2.4)];logs(-3.0,-5.0,.1,4.4);cart(5.8,-3.6,.1,.3,'spoil',1.2,3);tools(1)
        if n==4:
            g(4,k=1.02,own={m_:[[(1,0,0,1.0),(0,0,1,8.2)],[(-1,0,0,-1.0)]] for m_ in('rust','timber','copper')},minus=((1.4,9,-9,2.4,.2,12,('copper','gold','fire','iron','ember')),(6.6,12,-9,9,.6,30,('stone','trim','coal','ember','fire','copper'))))
            with plot('coldwater','armory'):scaf(-12.6,1.6,3.4,6.0,9.4);scaf(-6.6,3.0,8.0,1.6,12.0);logs(4.0,-6.6,.1,4.6);crane(-3.0,2.6,14.4,5.2,PI+.2,'beam',.3)
        if n==5:
            g(5,k=1.0,minus=((1.4,9,-9,2.4,.2,12,('copper','gold','fire','iron','ember')),(6.8,12,-9,9,.6,30,('stone','trim','coal','ember','fire','copper'))),drop=('gold','fire'))
            with plot('coldwater','armory'):cart(5.4,-3.6,.1,.3,'crystal',1.3,3);barrel(7.6,-1.8,1.5)
    def barracks(n):
        g=lambda lv=6,**q:great('coldwater','barracks',lv,**q)
        if n<4:
            with plot('coldwater','barracks'):
                yardof(n,'earth',6,(5.4,6.6,9.4),(4.2,5.0,6.6))
                if n==1:tent(-2.2,1.8,1.7,4.0);men_(2,-1.8);torch(3.8,.4);heap(2.8,2.4,1.5,'spoil',3)
                if n==2:hut(-1.0,2.4,7.4,4.0,3.0,2.8,0,'timber','roof');men_(3,-2.8,2.3,-.8);torch(4.6,-1.0);heap(5.0,2.4,1.8,'spoil',3)
                if n==3:hut(-4.8,3.0,7.2,4.4,3.4,3.2,0,'stone','roof');men_(4,-3.2,2.4,-1.4);rack(-7.8,-1.0,.3,4,2.3)
            if n==3:
                great('coldwater','barracks',1,k=1.02,dx=4.0,dy=1.6,only=('spoil','timber','beam','black','hearth'),minus=((-14,14,-14,-2.6,-1,30),))
                with plot('coldwater','barracks'):cart(7.4,-3.4,.1,.5,'spoil',1.1,4);heap(9.6,.4,1.4,'spoil',5)
        if n==4:
            g(2,k=1.16,dx=1.6,drop=('steel','cloth','gold','copper'),turn={'stone':'timber'})
            with plot('coldwater','barracks'):hut(-8.6,3.0,5.0,4.2,3.4,3.0,0,'timber','roof');logs(-7.6,-3.8,.1,4.4);cart(8.8,-3.0,.1,.6,'spoil',1.2,4);heap(11.4,1.0,1.7,'spoil',5);heap(-11.4,.6,1.5,'spoil',6)
        if n==5:
            g(3,k=1.14,drop=('copper','steel','cloth','gold'))
            with plot('coldwater','barracks'):hut(-9.0,3.4,5.0,4.2,3.4,3.0,0,'timber','roof')
    def stables(n):
        g=lambda lv=6,**q:great('coldwater','stables',lv,**q)
        if n<4:
            with plot('coldwater','stables'):
                yardof(n,'straw' if n<3 else 'earth',8,(5.2,6.4,8.4),(3.8,4.8,5.8))
                if n==1:shed(4.6,3.0,2.9,1.5,-.8,2.0);horse(-.6,.6,-1.3,1.35,'mane');pen(4.8,3.4)
                if n==2:shed(7.6,3.6,3.2,2.0,0,2.2,'roof','log','stone');[horse(u,.8,-1.5,1.35,c) for u,c in((-2.0,'mane'),(1.8,'bay'))];pen(6.0,4.4);hay(-4.8,.6,.3,1.0)
                if n==3:hall(-1.8,3.0,9.4,4.6,0,3.8,3.2);[(window(u,.62,0,1.7,2.7,-PI/2,'black'),horse(u,.6,-1.5,1.2,c)) for u,c in((-4.8,'mane'),(-1.8,'bay'),(1.2,'cream'))];pool(5.6,-2.4,2.2,1.9,.4,'stone','black');[rod('beam',(5.6+q*2.7,-2.4,0),(5.6+q*2.7,-2.4,3.6),.22,5) for q in(-1,1)];rod('timber',(2.4,-2.4,3.4),(8.8,-2.4,3.4),.32,8);rod('leather',(5.6,-2.4,3.4),(5.6,-2.4,.4),.1,5);fence((-7.6,-5.4),(2.6,-5.4),1.3);hay(-7.0,-2.2,.3,1.1)
        if n==4:
            g(4,k=1.0,bare=('roof',),own={'roof':steps(0,-2.4,None)},minus=((2.0,14,-9,6,.4,30,('beam','copper','rust','leather','cream','mane','cloth','gold','steel')),))
            with plot('coldwater','stables',.96):[rod('beam',(5.0+q*2.9,-3.8,0),(5.0+q*2.9,-3.8,3.8),.24,5) for q in(-1,1)];rod('timber',(1.6,-3.8,3.6),(8.4,-3.8,3.6),.34,8);rod('leather',(5.0,-3.8,3.6),(5.0,-3.8,.4),.1,5);logs(0.6,-7.0,.1,4.4)
        if n==5:g(5,k=.98,minus=((2.4,14,-9,6,.8,12.4,('leather','cream','mane','cloth','gold','steel')),(2.0,7.4,-9,6,6.0,30,('beam','copper','leather')),(2.4,14,-9,6,.4,30,('rust',))),drop=('gold',))
    def magetower(n):
        g=lambda lv=6,**q:great('coldwater','magetower',lv,rot=0,**q)
        x,y=mid('coldwater','magetower')
        if n==1:
            with at(x+4,y+2,T*.5,1.3):yardof(1,'spoil',9,(4.6,),(3.4,));glowtent(-1.6,.8);heap(3.2,1.6,1.2,'spoil',4)
        if n==2:g(2,drop=('crystal',),k=1.0,lamps=.3)
        if n==2:
            with at(x+9.4,y+6.4,T*.5,1.25):glowhut(0,0,1.9,3.0,2.4)
        if n==3:g(1,k=1.62,minus=((-30,30,-30,30,2.0,40,('beam','copper','leather')),(-9,9,-9,9,-40,40,('crystal',))),turn={'timber':'stone'})
        if n==3:
            with at(x,y):[gem(u,v,-5.6,s_) for u,v,s_ in((0,-.4,1.9),(-2.4,-1.4,1.2),(2.3,-1.0,1.3))];lamp((0,-5,-1),240,(.25,.6,1));heap(12.6,3.0,2.2,'spoil',5);glowhut(13.2,8.6,2.3,3.6,2.8)
        if n==4:g(3,k=1.16,keep=[[(0,0,1,6.4)]],drop=('copper',),lamps=.8)
        if n==5:g(5,k=1.02,drop=('gold','roof'),minus=((-9,9,-9,9,4.2,40,('copper','glow','stone','trim','roof','timber','beam','black')),))
        if n==4:
            with at(x,y,0,1.16):crane(8.2,2.2,15,9.0,PI+.25,'beam',.5)
class highmere:
    # the horseshoe grows from both heels and is closed last; the riding house is a ring of posts, then bare ribs, then canvas; the lance goes up joint by joint
    def armory(n):
        r=T*.6;g=lambda lv=6,**q:great('highmere','armory',lv,rot=r,**q)
        if n<4:
            with plot('highmere','armory',rot=r):
                yardof(n,'sand',4,(5.2,6.4,8.6),(4.0,5.0,7.4))
                if n==1:[rod('log',(i*2.6-.4,j*1.5+2.0,0),(i*2.6-.4,j*1.5+2.0,3.2+.7*j),.15,6) for i in(-1,1) for j in(-1,1)];add('canvas',[(-3.6,.2,2.7),(2.8,.2,2.7),(2.8,3.9,4.1),(-3.6,3.9,4.1)],[(0,1,2,3),(3,2,1,0)]);box('stone',(-.4,2.4,0),(2.4,1.6,2.0),0,.1);forge(-.4,1.55,.1,1.4,1.5);tools(1)
                if n==2:hut(-.8,2.6,6.4,4.2,3.2,2.6,0,'stone','roof');forge(-2.4,.4,.1,1.6,2.0);lamp((-2.4,-1.6,1.6),80);chimney(2.8,3.8,1.4,0,7.4,None);tools(2)
            if n==2:
                with plot('highmere','armory',rot=r,dx=4.6,dy=-.6):awning(3.6,2.8,3.0,1.4,n=7);[rod('log',(i*2,j*1.5,0),(i*2,j*1.5,3.0),.12,5) for i in(-1,1) for j in(-1,1)]
            if n==3:g(5,k=.86,keep=under(4.6),drop=('fire','cloth','gold'),turn={'rust':'bear','ember':'bear'})
            if n==3:
                with plot('highmere','armory',.86,rot=r):hut(0,3.6,7.0,4.0,4.6,2.6,0,'stone','roof',1.0);forge(0,1.5,1.2,2.0,2.6);logs(-5.0,-7.4,.2)
        if n==4:
            g(5,k=.94,keep=under(11.2),drop=('fire','cloth'),turn={'rust':'bear','ember':'bear'})
            with plot('highmere','armory',.94,rot=r):scaf(-.0,1.6,14.4,4.8,10.4,0,3.4);crane(0,4.6,15.0,5.0,-.9,'block',.35)
        if n==5:
            g(5,k=1.0,minus=((-1.9,1.9,-3,6,10,30),),drop=('fire','cloth'),turn={'rust':'bear','ember':'bear'})
            with plot('highmere','armory',rot=r):scaf(0,1.2,4.4,4.4,16.0,0,4.0)
    def barracks(n):
        r=math.radians(-7);g=lambda lv=6,**q:great('highmere','barracks',lv,rot=r,**q);knights=(-9,11,-7,7,2.0,30,('steel','cream','bay','mane','white','cloth','gold','leather','dark'))
        if n<3:g(n,k=1.0,minus=((-9,9,-7,7,1.76 if n<2 else 2.1,30),))
        if n==1:
            with plot('highmere','barracks',rot=r,dy=6.6):tent(-4.4,0,1.7,4.0);torch(-1.6,-.8)
        if n==2:
            with plot('highmere','barracks',rot=r,dy=7.6):hut(-3.6,0,6.4,3.6,3.0,2.6,0,'timber','roof')
            with plot('highmere','barracks',rot=r):men_(2,-.4,3.0,-.6) if 0 else None
        if n==3:g(3,k=1.0,minus=((-10,10,-7,7,2.62,30),),turn={'gold':'timber'})
        if n==3:
            with plot('highmere','barracks',1,r):
                with at(0,0,0,1,2.5):men_(3,.4,2.8,0)
        if n==4:
            g(5,k=.97,keep=steps(None,2.2,2.72),minus=((-10,10,-7,7,2.9,30),(-30,-9,-9,9,7.0,30,('roof','gold','dark','cloth'))))
            with plot('highmere','barracks',.97,r):scaf(10.6,-.6,12.6,9.6,3.0);blocks(15,-7.4,2,.2);crane(4.6,1.4,7.4,5.0,-.3,'block',.35,2.7)
        if n==5:g(5,k=1.0,minus=((-10,10,-7,7,2.9,30),(-30,30,-9,9,6.0,30,('canvas','cloth','gold','white','roof','dark'))))
    def stables(n):
        g=lambda lv=6,**q:great('highmere','stables',lv,rot=0,**q)
        if n<3:
            with plot('highmere','stables',1.0,T*.5):
                yardof(n,'straw',8,(5.2,6.8),(3.8,4.8))
                if n==1:shed(4.6,3.0,2.9,1.6,-.6,2.0);horse(-.4,.6,-1.3,1.35,'cream');pen(4.8,3.4)
                else:
                    [horse(u,.6,-1.5,1.35,c) for u,c in((-2.6,'cream'),(.4,'bay'))];hut(-1.0,2.8,7.6,3.0,3.2,2.2,0,'stone','roof',0,False);[window(u,1.26,0,1.7,2.6,-PI/2,'black') for u in(-2.6,.4)];pen(6.2,4.4,'timber');hay(4.6,.8,.2,1.1);hay(4.8,-.4,.5,1.0)
        if n==3:
            g(5,k=.88,keep=under(5.2),minus=((-2,2,-2,2,1.0,9),(-12,12,-3.4,12,.9,5.4,('cream','bay','roan','mane','cloth','leather','gold'))))
            with plot('highmere','stables',.88,0):logs(-7.0,-9.4,.3);[rod('log',(7.6*math.cos(a),7.6*math.sin(a),5.0),(7.6*math.cos(a+PI/8),7.6*math.sin(a+PI/8),5.0),.2,5) for a in np.arange(9)*PI/8+.2]
        if n==4:
            K0=[[(1,0,0,-1.0)]];g(5,k=.96,own={'cloth':K0,'white':[[(0,0,1,8.0)],[(0,0,-1,-8.0),(1,0,0,-1.0)]]},drop=('gold',))
            with plot('highmere','stables',.96,0):
                for a in np.linspace(-1.35,1.75,9):c,i=math.cos(a),math.sin(a);tube('beam',[(8.9*c,8.9*i,7.6),(6.7*c,6.7*i,9.2),(3.8*c,3.8*i,11.0),(1.9*c,1.9*i,13.6),(.3*c,.3*i,16.4)],.17,5)
                for r_,z_ in((8.9,7.6),(6.0,9.7),(3.4,11.4)):A=np.linspace(-1.35,1.75,13);[rod('beam',(r_*math.cos(a),r_*math.sin(a),z_),(r_*math.cos(b),r_*math.sin(b),z_),.14,4) for a,b in zip(A,A[1:])]
                scaf(7.4,-6.4,5.0,3.6,6.8)
        if n==5:g(4,k=1.08,drop=('gold',),turn={'white':'canvas','cloth':'canvas'})
    def magetower(n):
        g=lambda lv=6,**q:great('highmere','magetower',lv,rot=0,**q)
        if n<3:
            with plot('highmere','magetower',1.05,0):
                yardof(n,'sand',9,(4.4,4.6),(3.2,3.6))
                if n==1:glowtent(-1.4,.6)
                else:glowhut(-.6,.4,2.5,4.0,3.0)
        if n==3:g(5,k=.92,keep=under(8.6),drop=('gold',))
        if n==3:
            with plot('highmere','magetower',.92,0):scaf(0,0,5.4,5.4,8.2);[rod('white' if k%2 else 'cloth',(3.6,-5.2+1.2*k,.9),(3.6,-4.0+1.2*k,.9),.75,12) for k in range(4)]
        if n==4:
            g(5,k=.98,keep=under(18.2),minus=((2,9,-5,5,12,30),))
            with plot('highmere','magetower',.98,0):scaf(0,0,5.2,5.2,17.6,0,4.2);crane(1.0,1.0,6.4,4.0,-.6,'beam',.3,17.4)
        if n==5:g(5,k=1.0,keep=under(27.6),minus=((2.2,9,-5,5,12,30),(-3,3,-3,3,26,40,('crystal',))))
class pinebarrow:
    # nobody knows the giant is there until level 3
    def armory(n):
        r=math.radians(-14);g=lambda lv=6,**q:great('pinebarrow','armory',lv,rot=r,**q)
        if n<3:
            with plot('pinebarrow','armory',1.05,r):
                yardof(n,'sand',4,(5.4,7.6),(4.2,5.4))
                if n==1:shed(5.4,3.4,3.1,1.8,-.4,1.8);box('stone',(-.6,2.4,0),(2.6,1.6,2.1),0,.1);forge(-.6,1.55,.1,1.5,1.5);tools(1)
                else:hut(-1.2,2.4,6.8,4.4,3.2,3.0,0,'stone','roof');forge(-3.0,.1,.1,1.6,2.0);lamp((-3,-2,1.6),80);chimney(2.6,3.4,1.5,0,7.8,None);tools(2);heap(5.8,1.8,1.7,'sand',3);[rod('log',(4.4+.5*k,-.8,0),(4.8+.5*k,.2,2.6),.09,4) for k in range(2)]
        if n==3:g(1,k=1.36,drop=('cloth',))
        if n==4:g(3,k=1.14,drop=('cloth',),turn={'gild':'bronze'})
        if n==5:g(5,k=1.03,drop=('cloth','gild'),minus=((4,16,2,16,1,30,('stone','trim','coal','ember','fire')),))
    def barracks(n):
        g=lambda lv=6,**q:great('pinebarrow','barracks',lv,rot=0,**q)
        if n<3:
            with plot('pinebarrow','barracks',1.1,T*.4):
                yardof(n,'sand',6,(5.4,6.8),(4.2,5.2))
                if n==1:tent(-2.0,1.8,1.7,4.0);tent(1.8,2.2,1.4,3.4);men_(2,-1.8);torch(4.0,-.8)
                else:hut(-1.6,2.8,6.6,3.8,3.2,2.8,0,'stone','roof');hut(4.4,.6,3.4,3.2,2.8,2.4,PI/2,'timber','roof');men_(3,-2.6,2.3,-1.4);torch(-5.4,-1.0)
        if n==3:g(2,k=1.22,drop=('gild','cloth'))
        if n==4:
            great('pinebarrow','barracks',4,rot=0,k=1.05,minus=((-6,7,8,18,1.0,40,('steel','silver','leather','gild','bronze')),(-14,14,-14,18,8.8,40)),drop=('gild',))
            g(6,k=.98,only=('steel',),keep=under(14.6),minus=((-14,14,-14,4,-1,40),),lamps=0)
            with plot('pinebarrow','barracks',.98,0):scaf(1.6,9.6,6.8,4.0,13.0,0,4.2);crane(6.2,9.8,16.4,5.0,PI-.2,'beam',.45)
        if n==5:g(5,k=1.03,drop=('cloth',),turn={'gild':'leather'})
    def stables(n):
        r=math.radians(-6);g=lambda lv=6,**q:great('pinebarrow','stables',lv,rot=r,**q)
        if n<3:
            with plot('pinebarrow','stables',1.05,r,-4):
                yardof(n,'straw',8,(5.4,7.4),(3.8,4.8))
                if n==1:shed(4.8,3.0,2.9,1.6,-.6,2.0);horse(-.4,.6,-1.3,1.35,'bay');pen(5.0,3.4)
                else:shed(6.6,3.4,3.2,1.9,-2.4,2.2,'roof','log','stone');shed(4.0,3.0,2.8,1.3,4.0,1.6,'thatch','log');[horse(u,.8,-1.5,1.35,c) for u,c in((-3.8,'bay'),(-1.0,'cream'),(4.0,'mane'))];pen(6.8,4.4)
        if n==3:g(1,k=1.12,minus=((6.0,22,-14,14,-2,20,('giant',)),),turn={'gild':'bronze'})
        if n==4:g(3,k=1.06,turn={'gild':'bronze'})
        if n==5:g(5,k=1.0,drop=('gild',),minus=((5,18,-6,8,2.6,12,('steel','cream','cloth','mane','gold','leather','grass')),))
    def magetower(n):
        r=math.radians(-14);g=lambda lv=6,**q:great('pinebarrow','magetower',lv,rot=r,**q)
        g(1,k=1.0,drop=('giant','crystal','bronze','gild','clear') if n<3 else('crystal',),only=('beam','plank','white','spoil') if n<3 else None,lamps=0) if n<4 else None
        if n<3:
            with plot('pinebarrow','magetower',1.0,r,5.6,-1.2):yardof(n,'sand',9,(4.6,5.2),(3.4,4.0));glowtent(-1.2,.6) if n==1 else glowhut(-.2,.4,2.5,4.0,2.8)
        if n==3:pass
        if n==4:g(3,k=1.06,minus=((-14,14,-14,14,-2,40,('crystal',)),),lamps=0)
        if n==5:g(5,k=1.02,minus=((-14,14,-14,14,8,40,('crystal',)),),drop=('gild',),lamps=0)
        if n==3 or n==4:
            with plot('pinebarrow','magetower',1.0,r):scaf(4.4,-1.4,10.6 if n>3 else 9.0,8.0,(0,0,0,5.0,10.4)[n],0,3.4)

# ==== the eleven ====
class gullwatch:
    # the dragon is cast in bronze and stands without fire until the end
    def armory(n):
        g=lambda lv=6,**q:great('gullwatch','armory',lv,**q)
        if n<4:old('gullwatch','armory',n,drop=('bronze','bone','gold','lava','fire') if n<3 else('bronze','bone','gold','lava','fire'))
        if n<4:
            with at(28.0,-25.0,math.radians(-34)):forge((0,-1.2,-1.8)[n-1],(.06,-.14,-.14)[n-1],.1,(1.3,1.6,2.0)[n-1],(1.5,2.1,2.8)[n-1]);n>2 and forge(1.6,-.14,.1,2.0,2.8)
        if n==3:
            with plot('gullwatch','armory',1,-math.radians(34)):hoop(5.6,-6.4,.3,2.6,0,0,'bronze',.3,26);[rod('bone',(-3.4+.9*k,-8.4,.2),(-3.0+.9*k,-7.0,.25),.22,5) for k in range(4)]
        if n==4:
            g(4,k=.94,bare=('roof',),own={'roof':[[(0,1,0,8.6),(0,0,1,30)]]},drop=('fire','ember'))
            with plot('gullwatch','armory',.94):scaf(-4.0,-1.4,7.6,3.0,8.6,-.17);crane(-10.0,-2.6,11.0,5.0,.3,'beam',.35);[tube('bone',spl([(1.0+q,-7.0,.3),(2.6+q,-8.6,.6),(5.0+q,-8.6,1.2),(6.6+q,-7.2,2.2)],4),[.5-.035*j for j in range(13)],8) for q in(0,2.4)]
        if n==5:g(5,k=1.0,turn={'scale':'bronze','scaleb':'bronze','red':'bronze','belly':'bronze','lava':'coal'},drop=('fire','ember','gold'),cut=((-14,-6.6,-9,30,7.0,40,('stone','bronze','trim','coal')),),lamps=.4)
    def barracks(n):
        g=lambda lv=6,**q:great('gullwatch','barracks',lv,**q)
        if n<4:old('gullwatch','barracks',n,drop=('bronze','bone') if n<3 else ('bronze','bone','fire') if 0 else('bronze','bone'),cut=() if n<3 else((3.4,9,-3,6,5.4,30,('stone','trim','fire','ember','coal','iron')),))
        if n==4:
            g(4,k=.92,bare=('roof',),own={'roof':steps(None,-.6,0)},drop=('bronze','gold'),cut=((-14,-7.4,0,9,6.2,30),))
            with plot('gullwatch','barracks',.92):scaf(-9.6,4.4,5.4,5.4,8.0);blocks(4.0,-4.6,2,.2);ladder((3.4,2.2,0),(3.4,4.0,7.0))
        if n==5:g(5,k=.98,drop=('gold','fire','ember'),minus=((-14,14,-14,14,6.2,40,('bronze',)),),cut=((5.4,14,-4,12,7.6,40,('stone','trim','coal','iron','bronze')),))
        if n==5:
            with plot('gullwatch','barracks',.98):scaf(7.6,4.4,5.0,5.0,7.8)
    def stables(n):
        g=lambda lv=6,**q:great('gullwatch','stables',lv,**q)
        if n<4:old('gullwatch','stables',n,drop=('bronze','bone'))
        if n==4:
            g(4,k=.92,bare=('roof',),own={'roof':steps(0,-1.0,None)},drop=('bronze','gold'))
            with plot('gullwatch','stables',.92):logs(-5.0,-5.2,.1,4.4);scaf(-8.4,4.4,4.4,6.4,5.4)
        if n==5:g(5,k=.98,bare=('roof',),own={'roof':[[(1,0,0,99),(0,-1,0,-1.0)],[(-1,0,0,3.4),(0,1,0,1.0)]]},drop=('bronze','gold'))
    def magetower(n):
        g=lambda lv=6,**q:great('gullwatch','magetower',lv,**q)
        if n==1:
            with plot('gullwatch','magetower'):yardof(1,'earth',9,(4.2,));glowtent(-1.4,.6)
        if n==2:old('gullwatch','magetower',2,drop=('bronze',),minus=((-9,9,-9,9,6.4,30,('crystal',)),))
        if n==3:
            old('gullwatch','magetower',3,drop=('bronze',),minus=((-9,9,-9,9,10.4,30,('crystal',)),))
            with plot('gullwatch','magetower'):cone(0,.2,2.6,10.2,3.0,18);[tube('bronze',spl([(3.4,-3.6+q,.3),(5.0,-4.2+q,.4),(6.4,-3.4+q,.8)],4),[.36-.03*j for j in range(9)],7) for q in(0,1.1)]
        if n==4:
            g(4,k=.94,keep=under(13.4),drop=('bronze',))
            with plot('gullwatch','magetower',.94):scaf(0,.8,6.8,6.8,13.0,0,4.2);crane(.2,1.0,5.4,4.4,-.5,'block',.35,13.2);deck(0,.8,4.0,4.0,13.2);blocks(4.4,-4.4,2,.3)
        if n==5:g(4,k=1.05,minus=((-9,9,-9,9,22,40,('crystal','gold')),),drop=('gold',))
class southwatch:
    # the wolf is built up in stone from the paws; his head is carved on the ground and lifted last
    def armory(n):
        g=lambda lv=6,**q:great('southwatch','armory',lv,**q)
        if n<4:old('southwatch','armory',n,drop=('bone',))
        if n==4:
            g(4,k=.94,bare=('shingle',),own={'shingle':steps(None,1.6,0)},drop=('bone','gold'),cut=((-9,3,-2,12,9.0,40,('stone','trim','coal','ember','iron')),))
            with plot('southwatch','armory',.94):logs(5.6,-4.6,.1,4.6);ladder((5.0,-1.6,0),(5.0,.6,6.6));crane(-10.4,2.0,11.0,5.4,.2,'block',.3)
        if n==5:g(5,k=1.0,drop=('bone','gold','fire'),cut=((-9,3,-2,12,14.6,40,('stone','trim','coal','ember','iron')),(3.0,14,-9,1.0,.4,2.0,('steel','leather'))))
    def barracks(n):
        g=lambda lv=6,**q:great('southwatch','barracks',lv,**q)
        if n<4:old('southwatch','barracks',n,drop=('bone',))
        if n==4:
            g(4,k=.94,bare=('shingle',),own={'shingle':steps(0,-2.2,None)},drop=('bone','gold'))
            with plot('southwatch','barracks',.94):logs(5.0,-5.4,.1,4.6);scaf(-8.4,8.4,3.2,8.0,3.6)
        if n==5:g(5,k=.99,drop=('bone','gold'),turn={'roof':'shingle'},minus=((1.0,14,-9.5,-3.0,.25,5),))
    def stables(n):
        g=lambda lv=6,**q:great('southwatch','stables',lv,**q)
        if n<4:old('southwatch','stables',n,drop=('bone',))
        if n==4:
            g(4,k=.92,bare=('shingle',),own={'shingle':steps(None,-1.0,0)},drop=('bone','gold'))
            with plot('southwatch','stables',.92):logs(4.4,-4.8,.1,4.6);ladder((4.4,-1.6,0),(4.4,1.0,5.6))
        if n==5:g(5,k=.98,drop=('bone','gold'),turn={'roof':'shingle'},minus=((-14,14,-14,14,10.4,40),))
    def magetower(n):
        g=lambda lv=6,**q:great('southwatch','magetower',lv,**q)
        if n==1:
            with plot('southwatch','magetower'):yardof(1,'earth',9,(4.4,));glowtent(-1.6,.6)
        if n==2:old('southwatch','magetower',2,drop=('wolf','wolfb','bone','red','coal','ember','cloth','fire','spoil','leaf'),minus=((-9,9,-9,9,5.4,30,('crystal','stone')),))
        if n==2:
            with plot('southwatch','magetower'):cone(.0,.5,3.3,4.7,3.6,18,'shingle')
        if n==3:
            g(6,k=.84,keep=under(6.6),cut=((-14,-6.4,-9,14,3.6,30),),minus=((-14,14,-14,14,5.0,40,('crystal',)),),lamps=.4)
            with plot('southwatch','magetower',.84):scaf(-2.4,4.0,12.0,10.0,6.8);deck(-2.4,4.0,8,7,6.4)
            with plot('southwatch','magetower'):glowhut(7.6,.6,2.1,3.2,2.6,rm='shingle')
        if n==4:
            g(6,k=.94,keep=under(17.0),drop=('red','cloth'),lamps=.6)
            with plot('southwatch','magetower',.94):scaf(-1.4,3.4,9.0,8.6,16.4,0,4.2);deck(-1.4,3.4,6.4,6.4,16.8);crane(-1.0,3.4,7.0,5.6,-.4,'beam',.3,16.9)
            g(6,k=.66,keep=[[(0,0,-1,-20.4)]],drop=('crystal','gold','red','cloth','fire'),dx=7.6,dy=-4.6,z=-13.3,lamps=0)
        if n==5:g(5,k=1.0,minus=((-14,14,-14,14,17,60,('crystal','gold')),),drop=('gold','red','cloth'))
class crowfield:
    # plain stepping stones and stalls on the grass until the board is laid
    def road_barracks(n):
        if n>2:return 'old'
        with Z.own():street([(0,-6),(0,-17),(1.5,-26),(7,-33),(12,-41),(15.5,-50)],3.8,seed=3)
    def road_armory(n):
        if n>2:return 'old'
        with Z.own():street([(4,-3.4),(11,-4.8),(18,-4.0),(28.4,-5.4)],3.8,seed=4)
    def market(n):
        if n>2:return 'old'
        was=Z.crowfield.squares;Z.crowfield.squares=lambda *a,**k:None
        try:Z.crowfield.market()
        finally:Z.crowfield.squares=was
    # every piece is carved out of a raw block of marble
    ROOK=('marble','gold','ember','coal','fire','hearth','trim','lava','slate','black','stone')
    def raw(x,y,w,h,z=0,seed=1):g=np.random.default_rng(seed);[box('marble',(x+.25*(g.random()-.5),y+.25*(g.random()-.5),z+h*j/3),(w*(1.0-.05*j)*(.92+.12*g.random()),w*(.9+.1*g.random()),h/3+.05),.12*(g.random()-.5),.04) for j in range(3)]
    def armory(n):
        g=lambda lv=6,**q:great('crowfield','armory',lv,**q)
        if n<3:old('crowfield','armory',n,minus=(((1.0,5.2,-1.8,3.2,.1,10),),((-.4,6.0,-3.4,3.0,.1,14),))[n-1])
        if n==2:
            with plot('crowfield','armory'):chimney(2.0,3.2,1.4,0,7.6,None);shed(3.2,2.6,2.6,1.1,4.6,-.2,'roof','timber',None)
        if n==3:old('crowfield','armory',3,cut=((-1.4,14,-6,3.6,3.2,30,crowfield.ROOK),))
        if n==3:
            with plot('crowfield','armory'):crowfield.raw(6.0,-3.4,2.4,2.6,0,3)
        if n==4:
            g(4,k=.96,cut=((-9.4,2.4,-5,8,8.6,40,crowfield.ROOK),),drop=('fire',))
            with plot('crowfield','armory',.96):crowfield.raw(-3.4,1.2,5.2,5.6,8.4,4);scaf(-3.4,1.2,8.4,8.4,12.2,0,3.8)
        if n==5:g(5,k=1.0,cut=((-9.4,2.4,-6,8,14.2,40,crowfield.ROOK),),drop=('fire',),turn={'gold':'marble'})
    def barracks(n):
        g=lambda lv=6,**q:great('crowfield','barracks',lv,**q)
        if n<4:old('crowfield','barracks',n,minus=(((1.0,4.2,-.6,2.6,.1,14),),((1.4,5.6,-1.2,3.2,.1,14),),((2.2,7.4,-2.4,2.8,.4,14),))[n-1])
        if n==3:
            with plot('crowfield','barracks'):crowfield.raw(4.8,.2,2.5,5.0,0,5)
        if n==4:
            g(4,k=.95,cut=((-14,-5.4,-9,14,6.6,40,('marble','gold')),(3.6,14,-9,14,3.4,40,('marble','gold'))),minus=((3.6,14,-9,4.4,1.2,3.6,('glow','hearth','lava')),))
            with plot('crowfield','barracks',.95):crowfield.raw(7.0,2.6,2.9,4.6,3.2,6);scaf(7.0,2.6,5.4,5.0,6.4,0,3.2);ball('marble',-9.4,-4.4,1.4,1.5,1.5,1.5,18)
        if n==5:g(4,k=1.02,turn={'gold':'marble'})
    def stables(n):
        g=lambda lv=6,**q:great('crowfield','stables',lv,**q)
        if n<4:old('crowfield','stables',n,minus=(((1.6,4.6,-.6,2.8,.1,14),),((2.4,6.2,-1.0,3.0,.1,14),),((-3,3,-1,5,6.35,30),))[n-1])
        if n==3:
            with plot('crowfield','stables'):crowfield.raw(0,2.0,2.6,2.8,6.3,7)
        if n==4:
            g(4,k=.95,cut=((-6,4,-3,11,9.4,40),),minus=((-6,4,-3,11,9.6,40),))
            with plot('crowfield','stables',.95):crowfield.raw(-1.2,4.4,4.2,6.4,9.4,8);scaf(-1.2,4.4,7.4,7.4,12.4,0,4.0)
        if n==5:g(5,k=.98,turn={'gold':'marble','coal':'marble'},paint=((-9,9,-9,14,8,40,'slate','marble'),),cut=((-6,4,-3,11,15.6,40),))
    def magetower(n):
        g=lambda lv=6,**q:great('crowfield','magetower',lv,**q)
        if n==1:
            with plot('crowfield','magetower'):yardof(1,'earth',9,(4.2,));glowtent(-1.4,.6)
        if n==2:
            with plot('crowfield','magetower'):yardof(2,'earth',9,(4.2,4.8));glowhut(-.4,.4,2.4,3.8,3.0)
        if n==3:
            g(4,k=.88,keep=under(4.6),lamps=.4)
            with plot('crowfield','magetower',.88):crowfield.raw(-1.4,3.0,3.0,5.4,4.4,9)
        if n==4:
            g(4,k=.95,keep=under(12.6),lamps=.5)
            with plot('crowfield','magetower',.95):crowfield.raw(-1.4,3.0,3.4,5.0,12.4,10);scaf(-1.4,3.0,6.6,6.6,16.0,0,4.4)
        if n==5:g(4,k=1.03,cut=((-9,9,-9,14,21.6,60),),minus=((-9,9,-9,14,18,60,('crystal',)),),turn={'gold':'marble'})
class charhold:
    # the ground cracks, the mountain rises on its own, and only then somebody builds on it
    def armory(n):
        g=lambda lv=6,**q:great('charhold','armory',lv,**q)
        if n==1:
            with plot('charhold','armory'):
                yardof(1,'crust',4,(5.0,));shed(5.0,3.2,3.0,1.6,-.4,1.8,'roof','iron');box('basalt',(-.6,2.4,0),(2.6,1.6,2.1),0,.1);forge(-.6,1.55,.1,1.4,1.5);tools(1)
        if n==2:
            with plot('charhold','armory'):yardof(2,'crust',4,(5.0,6.2));hut(-1.2,2.4,6.4,4.4,3.2,2.8,0,'stone','roof');forge(-2.8,.1,.1,1.6,2.0);lamp((-2.8,-2,1.6),90);chimney(2.6,3.4,1.5,0,7.8);tools(2)
        if n==3:
            with plot('charhold','armory'):
                yardof(3,'crust',4,(5.0,6.2,9.6),(3.8,4.6,7.4));hut(-5.4,1.4,6.4,4.8,3.6,3.0,0,'stone','roof');forge(-7.0,-1.1,.1,1.7,2.2);forge(-4.2,-1.1,.1,1.7,2.2);lamp((-5.6,-3.4,1.8),110);chimney(-8.0,2.6,1.5,0,8.6);rack(-9.0,-2.4,.3,4,2.2,'sword');anvil(-3.0,-4.2,.2,1.5)
                lathe('crust',4.0,1.2,[(5.6,-.1),(4.2,1.1),(2.6,2.3),(1.6,2.9),(1.0,2.2)],16,False);lathe('lava',4.0,1.2,[(1.5,2.5),(.1,2.55)],14,False);rocks(4.0,1.2,5.2,4.2,14,.7,6,'basalt');ribbon('lava',[(2.8,-2.4),(4.2,-3.4),(3.6,-5.0),(5.4,-6.0)],.4,.14);lamp((4,-1.4,4.6),150,(1,.42,.14));[ball('smoke',4.4+.5*k,1.4+.2*k,4.6+1.5*k,.7+.3*k,.7+.3*k,.55+.2*k,10) for k in range(3)]
        if n==4:
            g(4,k=.94,cut=((-14,14,-14,20,10.4,60,('crust','fire','ember','basalt')),),drop=('fire','smoke'),turn={'lava':'coal'})
            with plot('charhold','armory',.94):lathe('lava',-4,11,[(4.6,10.0),(.1,10.1)],18,False);lathe('crust',-4,11,[(6.4,9.0),(5.6,10.6),(4.7,10.8),(4.5,9.9)],18,False);lamp((-4,7.4,13),320,(1,.42,.14));[ball('smoke',-3.4+.8*k,11.4+.3*k,13.4+2.6*k,1.6+.5*k,1.6+.5*k,1.2+.3*k,12) for k in range(3)]
        if n==5:
            g(4,k=1.0,drop=('smoke',),minus=((-14,14,-14,24,13.5,60,('fire','ember')),),lamps=.6)
            with plot('charhold','armory'):[ball('smoke',-3.6+.8*k,11.2+.3*k,18.0+2.6*k,1.6+.5*k,1.6+.5*k,1.2+.3*k,12) for k in range(3)]
    def barracks(n):
        g=lambda lv=6,**q:great('charhold','barracks',lv,**q)
        if n<4:old('charhold','barracks',n,drop=('basalt','lava') if n<3 else())
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(0,-2.4,None)},drop=('gold',),turn={'lava':'coal'})
            with plot('charhold','barracks',.93):scaf(-5.4,4.6,5.4,6.4,5.8);blocks(6.4,-3.4,2,.2,'basalt')
        if n==5:g(5,k=.99,drop=('gold',),minus=((-5,3,-4,4,5.4,12,('steel','iron','cloth','gold')),(-14,14,-14,14,10.3,30)))
    def stables(n):
        g=lambda lv=6,**q:great('charhold','stables',lv,**q)
        if n<4:old('charhold','stables',n,cut=() if n>2 else((-12,-1.0 if n<2 else -2.0,-1,12,.4,30,('basalt',)),))
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(None,.6,0)},drop=('gold',))
            with plot('charhold','stables',.93):logs(4.6,-5.6,.1,4.4);blocks(9.0,2.0,2,1.2,'basalt')
        if n==5:g(5,k=.98,drop=('gold','lava'),keep=[[(1,0,0,2.6)],[(-1,0,0,-2.6),(0,0,1,3.6)]],own={'basalt':FAR},bare=('roof',))
    def magetower(n):
        g=lambda lv=6,**q:great('charhold','magetower',lv,**q)
        if n==1:
            with plot('charhold','magetower'):yardof(1,'crust',9,(4.2,));glowtent(-1.4,.6)
        if n==2:
            with plot('charhold','magetower'):yardof(2,'crust',9,(4.2,4.8));glowhut(-.4,.4,2.4,3.8,3.0);rocks(3.0,1.0,1.4,1.2,6,.7,3,'basalt')
        if n==3:
            g(4,k=.90,keep=under(6.6),drop=('basalt',),lamps=.4)
            with plot('charhold','magetower',.90):yard([(8.0*q*math.cos(a)-.6,6.4*q*math.sin(a)+1.8) for a,q in zip(np.linspace(0,2*PI,23)[:-1],.86+.2*np.random.default_rng(3).random(22))],.05,'crust');cone(-.6,2.2,4.6,6.6,4.2,20)
        if n==4:
            g(4,k=.95,keep=under(11.6),cut=((-14,14,-14,14,8.4,60,('basalt',)),),lamps=.5)
            with plot('charhold','magetower',.95):scaf(-.8,2.0,9.2,9.2,11.2,0,3.8);crane(-.8,2.0,6.0,5.0,-.5,'block',.35,11.4);deck(-.8,2,5.4,5.4,11.4);[spike(6.6+1.3*k,-3.6,0,.8,.6,'basalt',5) for k in range(2)]
        if n==5:g(5,k=1.0,minus=((-14,14,-14,14,11,60,('crystal','iron','lava','ember')),(-9,-.5,-9,14,13,60,('basalt',))),lamps=.4)
class thornwall:
    # the anchor is dragged up from the shore, hoisted, and set through the roof; its chain comes last
    def armory(n):
        g=lambda lv=6,**q:great('thornwall','armory',lv,**q)
        if n<4:old('thornwall','armory',n)
        if n==4:
            g(4,k=.92,bare=('roof',),own={'roof':[[(0,1,0,5.0)]]},drop=('black','gold'),keep=[[(0,0,1,99)]])
            with plot('thornwall','armory',.92):scaf(-4.4,5.6,8.6,9.6,8.8,0,4.2);logs(3.6,-4.0,.1)
        if n==5:g(5,k=.98,drop=('black','gold'),cut=((-14,-6.0,-3,14,5.8,40,('roof','stone','trim','glow')),),minus=((-9,9,-9,1,.4,8,('hull','hullb')),))
    def barracks(n):
        g=lambda lv=6,**q:great('thornwall','barracks',lv,**q)
        bx=((-.2,8,-6,8,.1,40,('iron','hullb','gold','hull')),)
        if n<4:old('thornwall','barracks',n,minus=bx if n<3 else((-4,8,-3,9,1.2,40,('iron','hullb','gold','hull')),(-14,14,-14,14,6.6,40,('iron','hullb','gold','hull'))),drop=() if n>2 else('iron','hullb','gold'))
        if n==3:
            with pose((20.5,-35.0,1.3),roll=80,pitch=6,yaw=-40,k=.62):Z.thornwall.anchor()
        if n==4:
            g(4,k=.93,minus=((-14,14,-14,30,8.2,40,('iron','hullb','gold','hull','black')),),drop=('gold',))
            with plot('thornwall','barracks',.93):[rod('beam',(-4+q*4.0,b,0),(-4,0,19.4),.36,6) for q in(-1,1) for b in(-6.4,6.4)];rod('leather',(-4,0,19.4),(-4,0,16.6),.12,5);[rod('leather',(-4,0,19.2),(-10.6,-6.0,.3),.08,4)]
            with plot('thornwall','barracks',.93,T,-4,0):
                with pose((0,0,14.0),roll=0,pitch=8,k=.86):Z.thornwall.anchor()
        if n==5:great('thornwall','barracks',5,k=1.0,drop=('gold','fire','ember'))
    def stables(n):
        g=lambda lv=6,**q:great('thornwall','stables',lv,**q)
        if n<4:old('thornwall','stables',n)
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(None,1.0,0)},drop=('black','gold') if 0 else('gold',),cut=())
            with plot('thornwall','stables',.93):scaf(5.6,4.4,5.0,7.0,4.8);logs(5.0,-4.6,.1)
        if n==5:g(4,k=1.03,drop=('gold',))
    def magetower(n):
        g=lambda lv=6,**q:great('thornwall','magetower',lv,**q)
        if n==1:
            with plot('thornwall','magetower'):yardof(1,'earth',9,(4.2,));glowtent(-1.4,.6)
        if n==2:
            with plot('thornwall','magetower'):yardof(2,'earth',9,(4.2,4.8));glowhut(-.4,.4,2.2,4.0,4.6)
        if n==3:
            old('thornwall','magetower',3,minus=((-9,9,-9,9,8.4,60),),drop=('hullb','beam','hull','cloth','sail'))
            with plot('thornwall','magetower'):cone(0,0,2.6,7.8,5.2,18);rod('hullb',(3.6,-3.4,.7),(9.4,.4,.7),.5,8);[box('timber',(5.0+3.0*k,-2.4+2.0*k,0),(.5,1.6,.35),.6) for k in range(2)]
        if n==4:
            g(4,k=.94,keep=under(18.6),drop=('cloth','sail','gold','beam'),caps=(('hullb',18.6,-3,3,-3,3),))
            with plot('thornwall','magetower',.94):[rod('leather',(q*7.0,b,.1),(.6,.4,17.6),.09,4) for q in(-1,1) for b in(-4,4)];scaf(0,.6,8.4,8.4,10.4,0,3.6)
        if n==5:g(5,k=1.0,minus=((-9,9,-9,9,26.0,60,('crystal',)),),drop=('cloth','sail','gold'))
class stormhaven:
    def road_armory(n):
        # a path in the snow, then slabs of ice, then the crack, and its fire last
        if n<4:street([(1.0,-4.0),(3.6,-12),(8,-18.6),(15,-22.6),(22,-25.6),(27,-25.6)],3.8,('ice','iced','ice') if n>2 else ('cobble','stone','snowy'),seed=6);return
        if n>4:return 'old'
        a,b=Z.ribbon,Z.lamp;Z.ribbon=lambda m,*q,**k:None if m in('bluefire','white') else a(m,*q,**k);Z.lamp=lambda *q,**k:None
        try:Z.stormhaven.road_armory()
        finally:Z.ribbon,Z.lamp=a,b
    # ice takes time: the sword freezes from the roof up, the wave from one end, the snowflake arm by arm
    def armory(n):
        g=lambda lv=6,**q:great('stormhaven','armory',lv,**q)
        if n<3:old('stormhaven','armory',n,drop=('ice',) if n==2 else())
        if n==3:old('stormhaven','armory',3,minus=((-14,14,-14,14,8.4,40,('steel','gold','leather')),))
        if n==4:
            g(4,k=.94,minus=((-14,14,-14,14,9.0,60,('steel','gold','leather','crystal')),),drop=('gold',))
            g(6,k=.94,only=('steel','ice'),keep=[[(0,0,1,21.0),(0,0,-1,-9.6)]],lamps=0)
            with plot('stormhaven','armory',.94):scaf(-1.6,3.6,6.0,5.0,19.6,0,4.4);crane(-9.6,-2.0,15.0,6.0,.4,'beam',.35)
        if n==5:g(5,k=1.0,turn={'gold':'steel'},minus=((-14,14,-14,14,20,60,('crystal',)),),cut=((-14,14,-14,14,28.6,60,('leather','gold','cloth')),))
    def barracks(n):
        g=lambda lv=6,**q:great('stormhaven','barracks',lv,**q)
        if n<4:old('stormhaven','barracks',n,drop=('ice','iced') if n<3 else())
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(None,-1.4,0)},drop=('gold',),minus=((-1.4,14,-6,5,1.0,7,('cloth','ice','iced','iron','gold')),))
            with plot('stormhaven','barracks',.93):scaf(3.6,5.0,8.6,7.4,5.4);[shield(4.0+1.6*k,-4.2,1.0,.8,'ice' if k%2 else 'cloth') for k in range(3)]
        if n==5:g(4,k=1.02,drop=('gold',))
    def stables(n):
        g=lambda lv=6,**q:great('stormhaven','stables',lv,**q)
        if n<4:old('stormhaven','stables',n,drop=('ice','iced') if n<3 else(),cut=() if n<3 else((-.6,14,-14,14,4.6,30,('ice','iced')),))
        if n==3:
            with plot('stormhaven','stables'):[rod('log',(0.4+1.3*k,-.9,4.6),(0.4+1.3*k,1.8,6.0),.13,5) for k in range(5)];[rod('log',(0.4+1.3*k,1.8,6.0),(0.4+1.3*k,4.2,4.4),.13,5) for k in range(5)];rod('log',(0,1.8,6.0),(6.2,1.8,6.0),.15,5);rod('log',(0,-.9,4.6),(6.2,-.9,4.6),.15,5)
        if n==4:
            g(4,k=.95,own={'ice':steps(None,-3.0,0),'iced':steps(None,-3.0,0)},basket=(('ice',),2.3,'beam',.12))
            with plot('stormhaven','stables',.95):logs(4.6,-6.0,.1,4.4);scaf(9.0,3.0,3.4,8.0,8.0)
        if n==5:g(4,k=1.02,keep=[[(1,0,0,5.6)],[(-1,0,0,-5.6),(0,0,1,8.0)]],own={'iced':[[(0,0,0,-1)]]})
    def magetower(n):
        g=lambda lv=6,**q:great('stormhaven','magetower',lv,**q)
        if n==1:
            with plot('stormhaven','magetower'):yardof(1,'snowy',9,(4.2,));glowtent(-1.4,.6)
        if n==2:old('stormhaven','magetower',2,minus=((-9,9,-9,9,5.6,60,('ice','iced','crystal')),))
        if n==3:
            old('stormhaven','magetower',3,minus=((-9,9,-9,9,10.0,60,('ice','iced','crystal')),))
            with plot('stormhaven','magetower'):lathe('roof',0,0,[(1.1,11.2),(.05,13.4)],16,False);frost(3.6,-2.6,1.0,2.6,4,3)
        if n==4:
            g(4,k=.95,cut=((-9,9,-9,9,21.6,60),(-9,-.4,-9,9,16.0,60,('ice','iced','crystal'))),minus=((-9,9,-9,9,15,60,('crystal',)),))
            with plot('stormhaven','magetower',.95):scaf(-.2,.8,7.6,7.6,14.4,0,4.6);crane(4.0,.8,9.0,4.4,PI-.3,'block',.4,14.4)
        if n==5:g(4,k=1.04,minus=((-9,9,-9,9,17,60,('crystal',)),))
class kingsrest:
    def road_armory(n):
        # a garden path first; the briar comes at level 3
        if n>2:return 'old'
        street([(3.4,-4.0),(10,-7.6),(18,-11.0),(25,-11.6),(30,-10.0)],3.6,('cobble','stone','sand'),seed=5)
    # nothing grows at 1 and 2; then the briar sprouts, climbs, buds, and opens at 6
    G=('stem','stemb','leaf','leafb','rose','roseb','thorn')
    def armory(n):
        g=lambda lv=6,**q:great('kingsrest','armory',lv,**q)
        if n<4:old('kingsrest','armory',n,drop=kingsrest.G if n<3 else('rose',))
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(None,.4,0)},drop=('gold',))
            with plot('kingsrest','armory',.93):scaf(4.0,4.0,5.6,8.4,5.6);logs(6.4,-4.6,.1)
        if n==5:g(4,k=1.03,drop=('gold',),cut=((2.0,9,2,14,13.0,40,('stone','trim','iron','coal','ember')),),minus=((2,9,2,14,13,40,('coal','ember','fire')),))
    def barracks(n):
        g=lambda lv=6,**q:great('kingsrest','barracks',lv,**q)
        if n<4:old('kingsrest','barracks',n,drop=kingsrest.G if n<3 else('rose',))
        if n==4:
            g(4,k=.94,bare=('roof',),own={'roof':steps(0,-1.6,None)},drop=('gold','rose','roseb'),cut=((5,14,-9,14,6.4,40,kingsrest.G),))
            with plot('kingsrest','barracks',.94):logs(-5.4,-4.4,.1);ladder((-4.4,1.0,0),(-4.4,2.6,4.6))
        if n==5:g(4,k=1.02,drop=('gold',),turn={'rose':'stemb'})
    def stables(n):
        g=lambda lv=6,**q:great('kingsrest','stables',lv,**q)
        if n<3:old('kingsrest','stables',n,drop=kingsrest.G)
        if n==3:old('kingsrest','stables',3,cut=((-14,14,-14,14,6.0,30,kingsrest.G),))
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(0,-2.0,None)},drop=('gold',))
            with plot('kingsrest','stables',.93):logs(-5.4,-5.6,.1);ladder((-5.4,-2.6,0),(-5.4,-1.4,3.8))
        if n==5:g(5,k=1.0,drop=('gold',))
    def magetower(n):
        g=lambda lv=6,**q:great('kingsrest','magetower',lv,**q)
        if n==1:
            with plot('kingsrest','magetower'):yardof(1,'earth',9,(4.2,));glowtent(-1.4,.6)
        if n==2:old('kingsrest','magetower',2,drop=kingsrest.G,minus=((-9,9,-9,9,6.0,60,('crystal',)),))
        if n==3:
            old('kingsrest','magetower',3,cut=((-9,9,-9,9,5.4,60,kingsrest.G),),minus=((-9,9,-9,9,9.4,60,('crystal',)),),drop=('rose','roseb'))
            with plot('kingsrest','magetower'):cone(0,0,2.8,9.4,3.6,18)
        if n==4:
            g(4,k=.95,minus=((-9,9,-9,9,17.6,60),),cut=((-9,9,-9,9,11.6,60,kingsrest.G),))
            with plot('kingsrest','magetower',.95):scaf(0,.4,7.6,7.6,16.6,0,4.2)
        if n==5:g(4,k=1.04,turn={'rose':'stemb'},minus=((-9,9,-9,9,17.6,60,('crystal',)),))
class windmere:
    # the ring is trodden first; the sun's dome is a cage of ribs, his face a blank disc, and the gold comes last. The ring itself is never made smaller (sundial)
    A=dict(armory=(-44,-4),barracks=(-166,-117),magetower=(28,62))
    def big(R,lv,**q):
        W=Z.windmere;arc=W.arc;br=W.bridge
        if R in windmere.A:arc(*windmere.A[R],0 if lv<6 else 1)
        if R=='stables':W.bridge()
        W.arc=lambda *a,**k:None;W.bridge=lambda:None
        try:great('windmere',R,lv,**q)
        finally:W.arc=arc;W.bridge=br
    def armory(n):
        g=lambda lv=6,**q:windmere.big('armory',lv,**q)
        if n<4:old('windmere','armory',n,drop=('sunny','gold'))
        if n==3:
            with plot('windmere','armory'):lathe('stone',6.4,-4.4,[(2.2,.3),(2.1,.55),(.1,.6)],22,False)
        if n==4:
            g(4,k=.94,own={'sunny':under(8.8)},basket=(('sunny',),1.9,'beam',.15),drop=('gold','fire','lava'),turn={'sunny':'stone'})
            with plot('windmere','armory',.94):scaf(-3.0,.8,12.4,4.0,11.6,.2,3.6)
        if n==5:g(4,k=1.02,turn={'sunny':'stone','gold':'stone'},drop=('fire',))
    def barracks(n):
        g=lambda lv=6,**q:windmere.big('barracks',lv,**q)
        if n<4:old('windmere','barracks',n,drop=('sunny','gold'))
        if n==4:
            g(4,k=.98,keep=steps(None,.4,5.0),bare=('thatch',),turn={'sunny':'sand'})
            with plot('windmere','barracks',.98):blocks(-3.0,-1.0,2,.2)
        if n==5:g(4,k=1.0,turn={'sunny':'sand'})
    def stables(n):
        g=lambda lv=6,**q:windmere.big('stables',lv,**q)
        if n<3:old('windmere','stables',n)
        if n==3:old('windmere','stables',3,minus=((-14,14,-14,24,6.4,30),))
        if n==4:
            g(4,k=.97,minus=((-20,12,-14,30,10.0,40),),keep=[[(-1,0,0,11.0)],[(1,0,0,-11.0),(0,0,1,4.6)]],drop=('gold','sunny'))
            with plot('windmere','stables',.97):scaf(-13.6,18.4,5.4,6.4,5.0)
        if n==5:g(4,k=1.0,turn={'sunny':'stone','gold':'stone'})
    def magetower(n):
        g=lambda lv=6,**q:windmere.big('magetower',lv,**q)
        if n==1:
            with plot('windmere','magetower'):yardof(1,'sand',9,(4.2,));glowtent(-1.4,.6)
        if n==2:
            with plot('windmere','magetower'):yardof(2,'sand',9,(4.2,4.8));glowhut(-.4,.4,2.4,3.6,2.4,'dome')
        if n==3:
            g(4,k=.94,keep=under(5.0),drop=('sunny','gold'),lamps=.4)
            with plot('windmere','magetower',.94):blocks(6.4,-1.6,2,.3)
        if n==4:
            g(4,k=.97,keep=under(15.4),drop=('sunny','gold'),lamps=.5)
            with plot('windmere','magetower',.97):[rod('log',(x_,q*2.6+2,0),(x_*.62+1,q*2.2+2,16.0),.18,5) for q in(-1,1) for x_ in(-6.4,-2.0,3.0)];[rod('log',(-6.4*(1-z_/40)+z_*.06,q*2.5+2,z_),(3.0,q*2.4+2,z_),.13,4) for q in(-1,1) for z_ in(4,8,12)];crane(4.6,3.0,19.0,5.0,PI+.3,'block',.3)
        if n==5:g(4,k=1.0,keep=under(28.6),drop=('gold',),turn={'sunny':'stone'})
class elderwood:
    # the moon is a basket of willow before it is plaster and pearl
    def armory(n):
        g=lambda lv=6,**q:great('elderwood','armory',lv,**q)
        if n<4:old('elderwood','armory',n,drop=('silver','gold') if n<3 else('silver','gold'),own={} if n<3 else{m_:[[(1,0,0,.6)],[(-1,0,0,-.6),(0,1,0,3.4)]] for m_ in('roof','hearth')}|{'stone':[[(1,0,0,.6)],[(-1,0,0,-.6),(0,1,0,3.4)],[(-1,0,0,-.6),(0,-1,0,-3.4),(0,0,1,2.4)]]})
        if n==4:
            g(4,k=.94,bare=('roof',),own={'roof':[[(1,0,0,-1.0)]]},drop=('silver','gold','fire'),cut=((-6,3,-3,6,11.0,60,('stone','ember','coal','trim')),))
            with plot('elderwood','armory',.94):scaf(5.4,3.0,4.6,9.0,6.4,.3);blocks(6.4,-5.0,2,.2)
        if n==5:g(4,k=1.03,drop=('silver','gold','fire'))
    def barracks(n):
        g=lambda lv=6,**q:great('elderwood','barracks',lv,**q)
        if n<4:old('elderwood','barracks',n,drop=('silver','gold'))
        if n==4:
            g(4,k=.93,keep=steps(None,-3.6,8.4,3.6,9.4),drop=('gold',),minus=((-14,14,-14,14,5.4,60,('silver',)),),own={'roof':steps(None,-3.6,0),'log':FAR})
            with plot('elderwood','barracks',.93):scaf(1.4,9.0,12.0,6.4,9.6,0,3.4);blocks(6.0,-4.6,2,.2)
        if n==5:g(4,k=1.03,drop=('gold',),minus=((-14,14,-14,14,5.4,60,('silver',)),))
    def stables(n):
        g=lambda lv=6,**q:great('elderwood','stables',lv,**q)
        if n<4:old('elderwood','stables',n,drop=('silver','gold'))
        if n==4:g(4,k=.95,keep=under(7.5),basket=(('roof',),1.5,'beam',.15),drop=('silver','gold','pearl'))
        if n==5:g(4,k=1.03,drop=('silver','gold','pearl'))
    def magetower(n):
        g=lambda lv=6,**q:great('elderwood','magetower',lv,**q)
        if n==1:
            with plot('elderwood','magetower'):yardof(1,'earth',9,(4.2,));glowtent(-1.4,.6)
        if n==2:old('elderwood','magetower',2,minus=((-9,9,-9,9,6.9,60),),drop=('moon','moonb','silver','pearl'))
        if n==2:
            with plot('elderwood','magetower'):cone(0,.2,1.2,6.4,2.0,16)
        if n==3:
            old('elderwood','magetower',3,minus=((-9,9,-9,9,12.6,60),),drop=('moon','moonb','silver','pearl'))
            with plot('elderwood','magetower'):cone(0,0,2.3,11.0,4.4,18);hoop(4.0,-3.2,.25,1.9,0,0,'timber',.16,20);hoop(4.4,-3.0,1.7,1.9,1.2,.3,'timber',.16,20)
        if n==4:g(4,k=.95,keep=under(21.4),basket=(('moon','moonb'),1.45,'timber',.12),drop=('silver','pearl','crystal') if 0 else('silver','pearl'),minus=((-9,9,-9,9,19,60,('crystal','black','trim')),))
        if n==5:g(4,k=1.04,minus=((-9,9,-9,9,31.6,60),(-9,9,-9,9,27,60,('crystal','trim','stone'))),drop=('silver','pearl'))
class stonehold:
    # the lintel lies at the foot of a ramp of logs until both stones stand
    def armory(n):
        g=lambda lv=6,**q:great('stonehold','armory',lv,**q)
        if n<3:old('stonehold','armory',n)
        if n==3:old('stonehold','armory',3,drop=('gold',))
        if n==4:
            g(4,k=.94,keep=under(6.6),basket=(('roof',),1.6,'beam',.15),drop=('gold','fire'),own={'stone':under(6.6)})
            with plot('stonehold','armory',.94):blocks(6.4,-4.4,2,.3);crane(8.0,4.0,10.4,5.4,PI+.3,'block',.35)
        if n==5:g(5,k=.98,drop=('gold','fire'),minus=((-6,3,-1,9,11.0,40,('stone','trim','coal','black','iron','hearth','ember')),))
    def barracks(n):
        g=lambda lv=6,**q:great('stonehold','barracks',lv,**q)
        if n<3:old('stonehold','barracks',n)
        if n==3:old('stonehold','barracks',3,cut=((-14,-5.0,-14,14,2.2,30),),drop=('gold',))
        if n==4:
            g(4,k=.93,cut=((4.6,14,-14,14,2.6,40),),drop=('gold',),basket=(('roof',),1.5,'beam',.13),keep=[[(1,0,0,-2.0)],[(-1,0,0,2.0),(0,0,1,6.4)]])
            with plot('stonehold','barracks',.93):scaf(8.2,4.0,5.6,6.4,5.6);blocks(1.4,-7.6,2,.2)
        if n==5:g(4,k=1.03,drop=('gold',))
    def stables(n):
        g=lambda lv=6,**q:great('stonehold','stables',lv,**q)
        if n<4:old('stonehold','stables',n,drop=('leaf','red'))
        if n==4:
            g(4,k=.93,bare=('turf',),basket=(('turf',),1.7,'beam',.13),own={'turf':steps(0,-.6,None)})
            with plot('stonehold','stables',.93):logs(-5.0,-5.2,.1);ladder((-5.6,-1.6,0),(-5.6,.6,6.2))
        if n==5:g(4,k=1.0)
    def magetower(n):
        g=lambda lv=6,**q:great('stonehold','magetower',lv,**q)
        if n==1:
            with plot('stonehold','magetower'):yardof(1,'earth',9,(4.4,));glowtent(-1.4,.6)
        if n==2:
            with plot('stonehold','magetower'):yardof(2,'earth',9,(4.4,5.2));glowhut(-.6,.4,2.5,3.8,2.2,'dome')
        if n==3:
            g(4,k=.80,drop=('leaf','gold','iron'),minus=((-1.8,1.8,-4,4,2.4,40,('crystal','stone')),),keep=[[(1,0,0,-.4),(0,0,1,11.0)],[(-1,0,0,.4),(0,0,1,1.8)]],caps=(('menhir',11.0,-9,-.4,-9,9),),lamps=.3)
            with plot('stonehold','magetower'):glowhut(6.4,1.6,2.0,3.2,1.9,'dome');logs(2.6,-5.4,.1,5.0)
        if n==4:
            g(4,k=.95,keep=under(19.0),drop=('leaf','gold','iron'),minus=((-1.8,1.8,-4,4,2.4,40,('crystal','stone')),),caps=(('menhir',19.0,-9,-.2,-5,5),('menhir',19.0,.2,9,-5,5)),lamps=.4)
            with plot('stonehold','magetower',.95):
                box('menhir',(8.4,-5.4,1.0),(9.6,3.4,3.0),.12,.03);[rod('log',(5.0+2.2*k,-7.4,.5),(5.2+2.2*k,-3.4,.5),.5,8) for k in range(4)]
                for q in(-1,1):rod('beam',(9.6,q*2.0+2,0),(2.0,q*2.0+1,19.2),.26,6)
                [rod('log',(9.6-.95*k,-.4,2.4*k),(9.6-.95*k,4.4,2.4*k),.18,5) for k in range(1,8)]
        if n==5:g(4,k=1.0,drop=('leaf','gold','iron'),minus=((-1.8,1.8,-4,4,2.4,40,('crystal','stone')),),lamps=.4)
class ashenhold:
    # the figure stands up course by course with his hem first, and gets his lantern at the very end
    def armory(n):
        g=lambda lv=6,**q:great('ashenhold','armory',lv,**q)
        if n<4:old('ashenhold','armory',n)
        if n==4:
            g(4,k=.94,bare=('roof',),own={'roof':[[(0,1,0,4.4)]]},drop=('gold',),cut=((-14,14,5,14,14.6,40,('stone','trim','iron','coal','ember')),),minus=((-14,14,-14,14,15,40,('ember','fire','coal')),))
            with plot('ashenhold','armory',.94):scaf(-1.4,5.0,9.4,12.6,10.4,0,3.6);blocks(5.8,-4.0,2,.2)
        if n==5:g(5,k=.98,drop=('gold',),cut=((2.8,14,-9,14,.4,40,('stone','trim')),))
    def barracks(n):
        g=lambda lv=6,**q:great('ashenhold','barracks',lv,**q)
        if n<4:old('ashenhold','barracks',n)
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(None,-3.2,0)},drop=('gold',),keep=steps(None,5.0,6.0))
            with plot('ashenhold','barracks',.93):scaf(2.6,9.4,11.0,8.0,7.0,0,3.4);blocks(6.0,-3.8,2,.2)
        if n==5:g(4,k=1.03,drop=('gold',))
    def stables(n):
        g=lambda lv=6,**q:great('ashenhold','stables',lv,**q)
        if n<4:old('ashenhold','stables',n)
        if n==4:
            g(4,k=.93,bare=('roof',),own={'roof':steps(0,-1.4,None)},drop=('gold',))
            with plot('ashenhold','stables',.93):scaf(-7.0,5.0,7.4,7.0,5.6);logs(-5.6,-5.4,.1)
        if n==5:g(4,k=1.0,drop=('gold',))
    def magetower(n):
        g=lambda lv=6,**q:great('ashenhold','magetower',lv,**q)
        if n==1:
            with plot('ashenhold','magetower'):yardof(1,'coal',9,(4.2,));glowtent(-1.4,.6)
        if n==2:
            with plot('ashenhold','magetower'):yardof(2,'coal',9,(4.2,4.8));glowhut(-.4,.4,2.2,4.2,4.8)
        if n==3:
            g(4,k=.86,keep=under(6.4),minus=((-14,14,-14,14,4.8,60,('crystal',)),),lamps=.4)
            with plot('ashenhold','magetower',.86):deck(0,1.4,7.0,6.4,6.4);scaf(0,1.0,12.4,10.6,6.6);blocks(-1.0,2.0,2,.2,'figure');K.M
        if n==4:
            g(4,k=.95,keep=under(16.4),drop=('crystal',) if 0 else(),minus=((-14,14,-14,14,9.0,60,('crystal',)),),lamps=.4)
            with plot('ashenhold','magetower',.95):scaf(0,1.4,10.4,9.4,15.8,0,4.0);deck(0,1.6,7.4,6.0,16.2);crane(0,1.6,7.4,5.6,-.5,'block',.35,16.3)
        if n==5:g(4,k=.98,minus=((-14,14,-14,14,9.0,60,('crystal',)),),lamps=.3)

def draw(D,R,n):
    # 1 if it is drawn here
    import hall_climb2;c=vars(hall_climb2).get(D) if D in Z3.SPOT else globals().get(D);f=getattr(c,R,None) if isinstance(c,type) else None
    if not f or n>5:return 0
    return f(n)!='old'

# The buildings round four castles, each set out for its own ground (HOUSE_HALLS.md, "Every castle its own place"). Concepts, the grandest level only.
# python hall_sites.py site part out-prefix [snow 0|1] [ppu] [samples] ; part: ground, barracks, armory, stables, magetower, market or all
# The whole place is one scene, in castle units as seen on the map: x to the right, -y toward the viewer, the castle's middle at 0,0.
# So every picture of a place is drawn at the castle's own foot point. The castle itself stands turned by T.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import house_halls
from hall_kit import *
T=math.radians(-24)
LV=int(os.environ.get('LEVEL','6'))  # the building's own level, 1 to 6: the idea starts small, only 6 is the showpiece
def lvl(*q):return q[LV-1]
H.METAL['bear']=.55
H.PLAIN.update({'bear':(.125,.135,.165,.42),'rust':(.30,.13,.06,.8),'white':(.86,.82,.74,.85),'spoil':(.21,.22,.25,1),'cut':(.25,.27,.32,.95),'steam':(.9,.92,.95,1)})
_was=H.material
def _mat2(name,snow):
    if name in('giant','giantb','clear'):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links
        if name=='clear':
            N.clear();h=N.new('ShaderNodeHoldout');o=N.new('ShaderNodeOutputMaterial');L.new(h.outputs[0],o.inputs[0]);return m
        # old bronze, gone green where the rain runs
        b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.45;b.inputs['Metallic'].default_value=.45;t=N.new('ShaderNodeTexCoord');p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1,1,.35);L.new(t.outputs['Object'],p.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.42;n.inputs['Detail'].default_value=6;L.new(p.outputs[0],n.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.40;e[0].color=(.50,.28,.095,1);e[1].position=.62;e[1].color=(.15,.36,.29,1);q=e.new(.51);q.color=(.34,.25,.11,1);L.new(n.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);return m
    return _was(name,snow)
H.material=K.material=_mat2
class tip:
    # everything built inside leans back about a line through y,z: its face turns up to the sky
    def __init__(s,y,z,deg):s.p=(y,z,math.radians(deg))
    def __enter__(s):s.n={m:len(q[0]) for m,q in K.M.items()};s.l=len(K.LAMPS)
    def __exit__(s,*e):
        y,z,a=s.p;c,i=math.cos(a),math.sin(a);T=lambda v:(v[0],y+(v[1]-y)*c+(v[2]-z)*i,z-(v[1]-y)*i+(v[2]-z)*c)
        for m,q in K.M.items():n=s.n.get(m,0);q[0][n:]=[T(v) for v in q[0][n:]]
        K.LAMPS[s.l:]=[(T(p),w,c2) for p,w,c2 in K.LAMPS[s.l:]]
_build=K.build
_late={};SMOOTH=['giant','bear','giantb']  # smooth all over
def build(snow=0):
    K.M.update(_late);_build(snow)
    for n in SMOOTH:
        if n in bpy.data.objects:me=bpy.data.objects[n].data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
H.build=K.build=build
def ground_at(x,y,a,b):
    with at(x,y):ground(a,b)
def clear(r=60):add('clear',[(-r,-r,0),(r,-r,0),(r,r,0),(-r,r,0)],[(0,1,2,3)])  # nothing under the ground is seen
class own(at):
    # inside, x and y are the castle's own: its walls run along them
    def __init__(s):super().__init__(0,0,T)
class flip:
    # everything built inside is mirrored left to right
    def __enter__(s):s.n={m:len(q[0]) for m,q in K.M.items()};s.l=len(K.LAMPS)
    def __exit__(s,*e):
        for m,q in K.M.items():n=s.n.get(m,0);q[0][n:]=[(-v[0],v[1],v[2]) for v in q[0][n:]]
        K.LAMPS[s.l:]=[((-p[0],p[1],p[2]),w,c2) for p,w,c2 in K.LAMPS[s.l:]]
def spl(P,n=8,closed=False):
    P=[np.array(p,float) for p in P];m=len(P);O=[]
    for k in range(m if closed else m-1):
        a,b,c,d=(P[(k+j)%m] for j in(-1,0,1,2)) if closed else (P[max(0,k-1)],P[k],P[k+1],P[min(m-1,k+2)])
        for i in range(n):t=i/n;O.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return O+([O[0]] if closed else [P[-1]])
def ribbon(mat,P,w,z=0,h=0):
    # a flat strip along P; h gives it sides
    P=[np.array(p[:2],float) for p in P];n=len(P);A=[]
    for k in range(n):d=P[min(n-1,k+1)]-P[max(0,k-1)];d/=np.linalg.norm(d)+1e-9;A.append(np.array((-d[1],d[0]))*w/2)
    zz=lambda k:z[k] if hasattr(z,'__len__') else z
    V=[v for k in range(n) for v in((*(P[k]+A[k]),zz(k)),(*(P[k]-A[k]),zz(k)))];add(mat,V,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n-1)])
    if h:
        for s in(0,1):W=[v for k in range(n) for v in(V[2*k+s],(V[2*k+s][0],V[2*k+s][1],V[2*k+s][2]-h))];add(mat,W,[(2*k,2*k+2,2*k+3,2*k+1) if s==0 else (2*k,2*k+1,2*k+3,2*k+2) for k in range(n-1)])
def tube(mat,P,r,n=12,flat=1):
    # a round body along P; r is one number or one for each point
    P=[np.array(p,float) for p in P];m=len(P);r=r if hasattr(r,'__len__') else [r]*m;V=[];u=None
    for k in range(m):
        d=P[min(m-1,k+1)]-P[max(0,k-1)];d/=np.linalg.norm(d)+1e-9
        if u is None:u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))
        u=u-d*np.dot(u,d);u/=np.linalg.norm(u);v=np.cross(d,u);V+=[tuple(P[k]+r[k]*(u*math.cos(2*PI*i/n)+flat*v*math.sin(2*PI*i/n))) for i in range(n)]
    add(mat,V,[(k*n+i,k*n+n+i,k*n+n+(i+1)%n,k*n+(i+1)%n) for k in range(m-1) for i in range(n)]+[tuple(range(n)),tuple(range(m*n-1,m*n-n-1,-1))])
def side(P,o):
    P=[np.array(p[:2],float) for p in P];n=len(P);O=[]
    for k in range(n):d=P[min(n-1,k+1)]-P[max(0,k-1)];d/=np.linalg.norm(d)+1e-9;O.append(P[k]+np.array((-d[1],d[0]))*o)
    return O
def even(P,step):
    # points along P at even steps, with the way it runs
    P=[np.array(p,float) for p in P];O=[];left=0
    for a,b in zip(P,P[1:]):
        L=np.linalg.norm(b-a);t=left
        while t<L:O.append((a+(b-a)*t/L,math.atan2(b[1]-a[1],b[0]-a[0])));t+=step
        left=t-L
    return O
def rocks(x,y,rx,ry,n,s,seed=1,mat='spoil',z=0,lo=.0):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=g.random()*6.283;q=lo+(1-lo)*math.sqrt(g.random());u=s*(.5+g.random()*.8);V=[]
        for i in range(2):V+=[(x+q*rx*math.cos(a)+u*(1-.45*i)*(.8+.4*g.random())*math.cos(j*PI/3+i),y+q*ry*math.sin(a)+u*(1-.45*i)*(.8+.4*g.random())*math.sin(j*PI/3+i),z-.1+i*u*(.7+.5*g.random())) for j in range(6)]
        add(mat,V,[(j,(j+1)%6,(j+1)%6+6,j+6) for j in range(6)]+[tuple(range(6,12))])
def cart(x,y,z,rot,load='crystal',s=1,seed=1):
    with at(x,y,rot,s,z):
        for i in(-1,1):
            for j in(-1,1):lathe_y('iron',i*.75,j*.72-.05,.36,.36,.1,10)
        V=[(i*a,j*b,q) for a,b,q in((1.0,.62,.5),(1.4,.88,1.7)) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];add('rust',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);box('iron',(0,0,1.62),(2.9,1.86,.16));box('iron',(0,0,.42),(2.2,1.0,.16))
        if load=='crystal':
            g=np.random.default_rng(seed)
            for k in range(6):gem(-.9+.36*k,.35*math.sin(k*2.1),1.45+.2*g.random(),.42+.22*g.random())
        else:rocks(0,0,1.0,.55,8,.42,seed,load,1.55)
def rail(P,z,mat='iron'):
    # two rails on sleepers
    for o in(-.72,.72):ribbon(mat,side(P,o),.20,z+.16,.16)
    for p,a in even([np.append(q[:2],0) for q in P],1.25):box('timber',(p[0],p[1],z-.18),(.42,2.5,.2),a)
class metalhold:
    # Metalhold, House Metal: a great iron bear sits right of the castle in the snow. Its belly is the furnace, and melted iron runs from its jaws, past the castle's front, to the troops' cooling pool.
    look=house_halls.metal.look
    flow=[(23.2,-19.5),(20.5,-25),(13,-31.5),(1,-34.5),(-10,-33),(-19,-34.5),(-26.5,-39.5)]
    def ground():
        # low walls and paving that tie the left wing to the moat
        with own():
            yard(rect(8.6,15.4,-24.2,-4.2),.10,'cobble');lowwall((-32.6,11),(-32.6,-19.4),2.2);lowwall((-32.6,-19.4),(-24.6,-19.4),2.2)
    def front():
        # the melted iron runs from the bear into the castle's own moat and all along its front, under the gate bridge
        with own():
            z=.98
            for P in([(15.0,-3.5),(15.0,-7),(14.7,-10.0),(13.2,-10.75),(9,-10.75),(5.3,-10.75)],[(-5.3,-10.75),(-9,-10.75),(-13.2,-10.75),(-14.7,-10.75)]):
                Q=spl(P,6);ribbon('black',Q,2.5,z-.05);ribbon('lava',Q,2.25,z);ribbon('fire',side(Q,.2),.6,z+.03)
                for p,a in even([np.append(q,0) for q in Q],3.0):lamp((p[0],p[1]-.6,2.6),70)
    def head(x,y,z,k,rot=0):
        # the iron bear's head alone, over a small forge
        with at(x,y,rot,k,z):
            m='bear';n=26;ball(m,0,.6,0,3.5,3.4,3.1,n);ball('steel',0,.3,1.8,2.5,2.3,1.5,18)
            for s in(-1,1):ball(m,s*2.6,.8,2.4,1.15,.7,1.25,14);ball('coal',s*2.6,.25,2.4,.65,.4,.75,10);ball('fire',s*1.35,-2.75,.9,.5,.4,.42,10)
            ball(m,0,-3.1,.1,1.75,2.1,1.0,18);ball('coal',0,-5.1,.5,.62,.45,.45,10);ball(m,0,-2.6,-2.7,1.65,2.0,.75,18);ball('lava',0,-2.6,-1.5,1.4,2.0,.95,16);ball('fire',0,-3.1,-1.4,.85,1.7,.55,12);lamp((0,-6.5,-1.2),200)
            for s in(-1,1):horn('steel',s*.95,-4.3,-.2,0,-.1,-1.3,.26,.5);horn('steel',s*.9,-3.8,-2.3,0,-.1,1.0,.24,.5)
    def armory():
        gx,gy=lvl((4.4,4.4),(5.2,5.0),(6.0,6.2),(7.6,8.2),(8.8,9.6),(9.6,10.4));x,y=16+gx,-4.4+(10.4-gy)*.35
        with own():
            if LV<3:
                yard(rect(gx,gy,x,y),.08,'cobble')
                if LV==1:
                    # a lean-to with one hearth, and a small bear's head over the fire
                    box('stone',(x,y+1.6,0),(4.2,2.8,3.4),0,.25);forge(x,y+.2,.1,1.9,2.2);metalhold.head(x,y+.6,4.7,.46);chimney(x+1.5,y+2.4,1.0,0,6.6,None)
                    [box('beam',(x+i*3.4,y-1.6,0),(.3,.3,3.2)) for i in(-1,1)];add('thatch',[(x-3.9,y-2.2,3.0),(x-1.9,y-2.2,3.0),(x-1.9,y+2.6,4.4),(x-3.9,y+2.6,4.4)],[(0,1,2,3)]);add('thatch',[(x+1.9,y-2.2,3.0),(x+3.9,y-2.2,3.0),(x+3.9,y+2.6,4.4),(x+1.9,y+2.6,4.4)],[(0,1,2,3)])
                else:
                    box('stone',(x,y+1.6,0),(6.6,4.0,3.8));gable(x,y+1.6,6.6,4.0,3.8,2.6,0,.45);[box('iron',(x+i*3.2,y-.45,0),(.4,.3,3.8)) for i in(-1,1)];box('stone',(x,y-.5,0),(3.4,1.4,5.2),0,.15);forge(x,y-1.15,.1,2.2,2.5);metalhold.head(x,y-.5,6.6,.60);chimney(x+2.5,y+2.4,1.4,0,8.6)
                anvil(x-1.8,y-3.0,.3,1.25);barrel(x+2.8,y-2.6,1.0);rack(x+2.6,y-.6,-.3,3,2.0,'sword')
            else:
                ground_at(x,y,gx,gy)
                if LV==3:
                    # a furnace tower with the head at its top and fire in its mouth
                    box('stone',(x,y+1.4,0),(7.4,6.4,1.4),0,.2);box('stone',(x,y+1.4,1.2),(6.2,5.4,8.2),0,.7);[box('iron',(x,y+1.4,q),(6.3-.17*q,5.5-.17*q,.4)) for q in(2.6,5.0,7.6)];forge(x,y-1.35,1.3,2.8,3.2);metalhold.head(x,y+.4,10.6,.86);chimney(x+2.6,y+3.6,1.4,6,14.0)
                    anvil(x-3.2,y-3.8,.3,1.4);ingots(x+2.8,y-4.2,.1,1.2,2);barrel(x+4.6,y-1.8,1.1)
                elif LV==4:
                    # head and shoulders: it leans out of the furnace house, and a thin stream of iron falls into a trough
                    box('stone',(x,y+2.2,0),(12.6,9.0,5.0),0,.35);[box('iron',(x,y+2.2,q),(12.4-.1*q,8.9-.1*q,.4)) for q in(1.6,3.8)];box('trim',(x,y+2.2,5.0),(12.1,8.6,.3));forge(x-4.0,y-2.25,.1,2.2,3.0);forge(x+4.0,y-2.25,.1,2.2,3.0)
                    with at(x,y+1.6,math.radians(4),.84,-1.4):metalhold.bear(0)
                    box('stone',(x-1.2,y-5.4,0),(6.0,2.6,1.1),0,.15);box('lava',(x-1.2,y-5.4,1.0),(5.2,1.8,.2));lamp((x-1.2,y-6.6,3),120);chimney(x+5.0,y+5.0,1.7,4,14.0);anvil(x+4.4,y-6.0,-.2,1.5);barrel(x+6.2,y-4.4,1.2)
                else:
                    k=lvl(0,0,0,0,.90,1.04);box('stone',(x-.4,y+1.8,0),(gx*1.62,gy*1.31,2.4),0,.5);box('trim',(x-.4,y+1.8,2.3),(gx*1.55,gy*1.24,.3))
                    with at(x-.2,y+1.6,math.radians(4),k,2.5):metalhold.bear(LV-3)
                    chimney(x+gx*.67,y+gy*.69,2.2,2.2,lvl(0,0,0,0,14.5,17.5),'steel')
                    with at(x-1.6*k,y-7.6*k,0,k):ball('stone',0,0,0,4.4,3.1,1.1,24);ball('lava',0,0,.5,3.5,2.3,.75,24);lamp((0,-1.4,3),260)
                    if LV==6:
                        # the stone spout under its jaws leads into the moat
                        P=spl([(x-4,y-7.6),(x-7.4,y-6.6),(x-10.4,y-4.6),(x-11.2,y-1)],6);ribbon('stone',P,3.6,1.15,1.3);ribbon('black',P,2.7,1.2);ribbon('lava',P,2.4,1.24);ribbon('fire',side(P,.2),.55,1.28);[lamp((p[0],p[1]-.5,3),80) for p in P[::5]]
                        rack(x+8.6,y-2.8,1.45,5,2.4,'sword')
                    anvil(x+gx*.58,y-gy*.77,.3,1.6);barrel(x+gx*.85,y-gy*.63,1.3);ingots(x+gx*.3,y-gy*.85,.1,1.4,3)
            # what joins it to the castle: a stub of wall, later a gallery
            if LV<4:box('stone',(15.2,y+2.4,-.2),(3.4,1.4,lvl(2.4,3.0,3.8,0,0,0)))
            else:
                h=lvl(0,0,0,4.0,4.6,5.0);w=4.2;box('stone',(15.4,y+4.6,-.4),(5.0,w,h+.4),0,.2);[box('iron',(15.4,y+4.6+q*2.15,q2),(5.1,.2,.3)) for q in(-1,1) for q2 in(1.6,3.6)];gable(15.4,y+4.6,5.4,w,h,2.6,0,.35);[window(15.4+q,y+2.45,h*.48,.6,1.6,-PI/2,'hearth') for q in(-1.2,1.2)]
    def bear(f=3):
        # f: 0 no legs (it leans out of a building), 2 sits, 3 sits with a paw on the castle's wall
        m='bear';n=30
        ball(m,0,1.0,5.6,5.3,4.7,6.4,n);ball(m,0,.2,10.0,4.5,3.9,3.9,n)
        for s in((-1,1) if f else ()):
            ball(m,s*4.3,-1.2,2.5,2.5,3.6,2.8,24);ball(m,s*4.7,-4.6,1.0,1.7,2.3,1.15,20);[horn('steel',s*4.7+(k-1)*.95,-6.5,.6,0,-.75,-.25,.28,.5) for k in range(3)]
        # one paw rests on its knee, the other lies on the castle's wall
        tube(m,spl([(4.0,.4,10.4),(5.6,-1.8,8.0),(5.0,-4.4,6.2),(3.9,-5.4,5.0)],6),[1.9]*7+[1.7]*6+[1.5]*6,18);ball(m,3.8,-5.6,4.8,1.5,1.4,1.4,18);[horn('steel',3.8+(k-1)*.8,-6.6,4.6,0,-.6,-1.0,.24,.5) for k in range(3)]
        if f<3:tube(m,spl([(-4.0,.4,10.4),(-5.6,-1.8,8.0),(-5.0,-4.4,6.2),(-3.9,-5.4,5.0)],6),[1.9]*7+[1.7]*6+[1.5]*6,18);ball(m,-3.8,-5.6,4.8,1.5,1.4,1.4,18);[horn('steel',-3.8+(k-1)*.8,-6.6,4.6,0,-.6,-1.0,.24,.5) for k in range(3)]
        if f==3:A=spl([(-3.6,.4,10.8),(-6.0,-.8,10.6),(-8.6,-1.4,8.4),(-10.4,-1.6,6.2)],6);tube(m,A,[2.0]*7+[1.85]*6+[1.6]*6,18);ball(m,-11.0,-1.8,4.9,1.9,2.1,1.15,20);[horn('steel',-12.3,-3.2+k*.95,4.7,-1.0,0,-.9,.27,.5) for k in range(4)]
        lathe_y('stone',0,-3.75,5.4,3.05,.5,30);lathe_y('steel',0,-4.05,5.4,2.75,.35,30);lathe_y('lava',0,-4.15,5.4,2.35,.1,30);lathe_y('fire',0,-4.22,4.8,1.3,.05,24)
        for k in range(-2,3):h=math.sqrt(max(.2,2.4**2-(k*.85)**2));box('iron',(k*.85,-4.4,5.4-h),(.24,.24,2*h))
        for q in(-1,.0,1):box('iron',(0,-4.45,5.3+q*1.3),(4.5,.2,.22))
        lamp((0,-7.5,5.4),420)
        ball(m,0,-.6,14.6,3.5,3.2,3.1,n);ball('steel',0,-.9,16.4,2.5,2.3,1.5,20)
        for s in(-1,1):ball(m,s*2.6,.2,17.0,1.15,.7,1.25,16);ball('coal',s*2.6,-.35,17.0,.65,.4,.75,12);ball('fire',s*1.35,-3.35,15.5,.42,.35,.36,12);lamp((s*1.4,-4.6,15.5),30)
        ball(m,0,-3.7,14.7,1.75,2.1,1.0,20);ball('coal',0,-5.7,15.1,.62,.45,.45,12);ball(m,0,-3.2,11.9,1.65,2.0,.75,20)
        ball('lava',0,-3.2,13.1,1.35,1.9,.85,18);ball('fire',0,-3.6,13.2,.8,1.6,.5,14);lamp((0,-6.4,13),260)
        for s in(-1,1):horn('steel',s*.95,-4.9,14.4,0,-.1,-1.3,.26,.5);horn('steel',s*.9,-4.4,12.3,0,-.1,1.0,.24,.5)
        tube('lava',spl([(0,-4.6,12.9),(-.3,-5.9,12.3),(-.8,-7.0,9.8),(-1.2,-7.7,5.5),(-1.5,-8.2,-1.5)],5),[.95]*5+[.8]*5+[.7]*11,12);tube('fire',spl([(.1,-5.0,13.1),(-.2,-6.5,12.2),(-.7,-7.65,9.8),(-1.1,-8.3,5.5),(-1.4,-8.8,-1.4)],5),.27,8)
        for z,r,yy in((8.1,5.05,.8),(2.9,5.2,1.0)):hoop(0,yy,z,r+.05,0,0,'steel',.22,40)
        hoop(0,-.3,12.35,3.1,0,0,'gold',.34,36);[ball('gold',3.1*math.cos(a),-.3+3.1*math.sin(a),12.35,.5,.5,.5,10) for a in np.linspace(-PI,0,8)]
    def barracks():
        k=lvl(.66,.74,.82,.92,1.0,1.1)
        with own():
            with at(-16.4-.9-5.6*k,.4,0,k):house_halls.metal.barracks(LV)
            [box('stone',(-16.0,y*k,-.2),(3.0,1.5,lvl(1.8,2.4,3.4,4.4,5.0,5.6))) for y in(4.4,-3.2)]
    def stables():
        k=lvl(.66,.74,.82,.92,1.0,1.1)
        with own():
            with at(-16.4-1.4-6.0*k,-13.6+(1.1-k)*3,0,k):house_halls.metal.stables(LV)
            box('stone',(-16.6,-11.4,-.2),(3.0,1.4,lvl(1.4,2.0,2.4,3.0,3.6,4.0)))
    def magetower():
        k=lvl(.72,.84,.95,1.08,1.2,1.35)
        with own():
            with at(-17.6-3.7*k,12.4-(1.35-k)*5,0,k):house_halls.metal.magetower(LV)
            h=lvl(2.2,3.0,4.0,5.4,6.8,8.2);box('stone',(-15.4,11.0-(1.35-k)*4,0),(5.4,1.5,h));LV>2 and box('iron',(-15.4,11.0-(1.35-k)*4,h*.6),(5.5,1.6,.35));[box('stone',(-17.4+q*1.35,11.0-(1.35-k)*4,h),(.8,1.5,.8)) for q in range(4)]
    def market():
        with own():
            for k,(x,y) in enumerate(((6.4,-17.6),(-6.4,-17.6),(-12.8,-17.6))[:lvl(1,2,3,3,3,3)]):
                with at(x,y,0,1.0):house_halls.metal.market(k+1)
class coldwater:
    # Coldwater, House Vein: the whole hill is a mine. A raised railway runs round the castle past every building, and a giant crystal grows out of an open pit.
    def look():style((.60,.78,1.08),(.52,.66,.90),(.62,.72,.88))
    H=5.9
    line=[(-20.5,11.5),(-17.2,9.5),(-15.9,5),(-15.9,-6),(-15.2,-10.6),(-12.6,-12.2),(-6,-12.2),(6,-12.2),(12.6,-12.2),(15.6,-10.8),(16.6,-7.5),(18.5,-5.6)]
    def ground():coldwater.way(0)
    def front():coldwater.way(1)
    def way(s):
        # the railway hangs on the castle's own walls: from the ponies' barn, over the gate, to the ore crusher
        with own():
            P=[p for p in spl(coldwater.line,8)];P=[p for p in P if (p[1]>-8.2 and p[0]<0)==(s==0)];z=coldwater.H
            ribbon('timber',P,2.9,z-.18,.3);rail(P,z);Q=[np.append(q[:2],0) for q in P]
            for p,a in even(Q,3.1):
                n=np.array((-math.sin(a),math.cos(a)));low=-1.5 if p[1]<-9 else 0
                if s and abs(p[0])<3.4:continue
                for q in(-1,1):rod('beam',(p[0]+q*1.15*n[0],p[1]+q*1.15*n[1],low),(p[0]+q*1.0*n[0],p[1]+q*1.0*n[1],z-.3),.24,5)
                rod('beam',(p[0]-1.1*n[0],p[1]-1.1*n[1],.8),(p[0]+1.0*n[0],p[1]+1.0*n[1],z-.7),.14,4);rod('copper',(p[0]+1.0*n[0],p[1]+1.0*n[1],z-1.6),(p[0]+3.0*n[0],p[1]+3.0*n[1],z-.4),.16,5)
            E=even(Q,1.0);m=len(E)
            for t,k,l in(((.16,4,'crystal'),(.66,4,'copper')) if s else ((.35,3,'crystal'),)):
                for j in range(k):p,a=E[min(m-1,int(t*m+j*3.3))];cart(p[0],p[1],z+.1,a,l,1.05,int(t*100)+j)
            if s:
                # over the gate it runs on two copper piers
                for i in(-1,1):box('stone',(i*3.6,-12.2,0),(1.3,3.0,z-.3),0,.1);box('copper',(i*3.6,-12.2,z-1.1),(1.5,3.2,.35))
    def magetower():
        # the open pit: ledges cut into the hill, and the crystal that was at the bottom of it
        # it is dug wider level by level, and its near edge stays under the castle's corner
        sc=lvl(.36,.45,.56,.70,.86,1);X,Y=-9.4-9.7*sc,-9.0-12.2*sc
        with at(X,Y,0,sc):coldwater.pit(X,Y,sc)
    def pit(X,Y,sc):
        x,y=0,0;R=(15.6,11.8,8.4);D=lvl(2.6,3.4,4.2,4.8,5.2,5.2);n=48
        big=[(x+70*math.cos(2*PI*k/n),y+70*math.sin(2*PI*k/n),0) for k in range(n)];rim=[(x+R[0]*1.02*math.cos(2*PI*k/n),y+R[0]*1.02*math.sin(2*PI*k/n),0) for k in range(n)];add('clear',big+rim,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)])
        g=np.random.default_rng(8);w=[1+.05*math.sin(3*2*PI*k/n+1)+.03*g.random() for k in range(n)]
        q=[(R[0],0),(R[0]*.95,-D*.62),(R[1],-D*.62),(R[1]*.95,-D*1.24),(R[2],-D*1.24),(R[2]*.93,-D*1.9),(.1,-D*1.9)]
        for j,((a,za),(b,zb)) in enumerate(zip(q,q[1:])):
            V=[(x+r*w[k]*math.cos(2*PI*k/n),y+r*w[k]*math.sin(2*PI*k/n),z) for r,z in((a,za),(b,zb)) for k in range(n)];add('cut' if j%2==0 else 'spoil',V,[(k+n,(k+1)%n+n,(k+1)%n,k) for k in range(n)])
        rm=lvl(16,20,26,32,42,48)
        if LV<3:rocks(0,0,R[0]*1.05,R[0]*1.05,0,1.0,3,'spoil')
        for k in range(rm):a=2*PI*k/rm;box('timber' if LV<3 else 'stone',(x+R[0]*1.035*math.cos(a),y+R[0]*1.035*math.sin(a),-.2),(1.1,2*PI*R[0]/rm*1.08,.55+.5*g.random()),a,.1)
        # ledge lamps, crystals in the walls, a ramp of rails
        for k in range(lvl(0,3,5,7,9,9)):
            a=PI*.05+k*PI*.9/lvl(8,2,4,6,8,8);r=R[1]*1.13;box('beam',(x+r*math.cos(a),y+r*math.sin(a),-D*.62),(.18,.18,1.7));ball('hearth',x+r*math.cos(a),y+r*math.sin(a),-D*.62+1.9,.28);lamp((x+r*math.cos(a),y+r*math.sin(a)-.4,-D*.62+2),14)
        for k in range(lvl(3,5,7,9,11,13)):a=PI*.0+k*PI/lvl(2,4,6,8,10,12)+.1*g.random();r=R[0]*.96;ball('crystal',x+r*math.cos(a),y+r*math.sin(a),-D*.4+g.random(),.55,.5,.8,6)
        if LV>3:spiral=[(x+rr*math.cos(a),y+rr*math.sin(a)) for a,rr in zip(np.linspace(PI*1.02,-.1,20),np.linspace(R[0]*.90,R[1]*1.10,20))];rail(spiral,-D*.62+.25);[cart(spiral[k][0],spiral[k][1],-D*.62+.35,math.atan2(spiral[k+1][1]-spiral[k][1],spiral[k+1][0]-spiral[k][0]),'crystal',.95,k) for k in lvl((),(),(),(6,),(6,8),(5,7,9))]
        # the crystal: one great blade and its children, held in copper rings, with a door and a stair in its foot
        zb=-D*1.9-.5;bh=lvl(.62,.70,.78,.86,.94,1);bw=lvl(.95,.95,.95,.97,1,1)
        def blade(dx,dy,h,r,lx=0,ly=0,rot=0):
            V=[];c=6;h*=bh;r*=bw
            for t,q in((0,.82),(.16,1.0),(.74,.88)):V+=[(x+dx+lx*t+q*r*math.cos(2*PI*k/c+rot),y+dy+ly*t+q*r*math.sin(2*PI*k/c+rot),zb+h*t) for k in range(c)]
            V.append((x+dx+lx+r*.18,y+dy+ly,zb+h));add('crystal',V,[(i*c+k,i*c+(k+1)%c,i*c+c+(k+1)%c,i*c+c+k) for i in range(2) for k in range(c)]+[(2*c+k,2*c+(k+1)%c,3*c) for k in range(c)])
        blade(0,0,25.5,4.3,.5,.3,.25)
        for dx,dy,h,r,lx,ly,o in((-5,-.6,16.5,2.5,-4.0,-1,.1),(4.7,.4,18.5,2.7,3.6,.6,.4),(1.8,-3.8,13,2.1,2.2,-2.6,.2),(-2.6,-3.4,11.5,1.9,-2.0,-2.4,.6),(-1.8,4,19,2.4,-1.8,2.6,.3),(6.4,-3.0,9.5,1.5,2.4,-1.6,.1),(-7.0,-3.2,8.5,1.4,-2.2,-1.4,.5))[:lvl(1,2,3,5,6,7)]:blade(dx,dy,h,r,lx,ly,o)
        def cw_l():lamp((x,y-9,-4),500*sc*sc,(.25,.6,1));lamp((x+6,y-6,8),200*sc*sc,(.25,.6,1));lamp((x-8,y-5,2),200*sc*sc,(.25,.6,1))
        if LV<4:
            # a windlass on three legs lifts the ore out
            t=(R[0]*.0,1.0,lvl(17,17.5,18));rr=R[0]*1.0
            if LV<3:
                for a in(-2.75,-.4,PI/2):rod('beam',(rr*math.cos(a),rr*math.sin(a),0),t,.62,6)
                hoop(*t,1.2,0,PI/2,'copper',.35,18);rod('leather',t,(t[0]+1.2,t[1]-3.4,6),.18,5)
        for z,r in ((.6,4.75),(6.9,4.6))[:lvl(0,0,1,1,2,2)]:hoop(x+.3,y+.2,z,r,0,0,'copper',.42,30);[rod('copper',(x+.3+r*math.cos(a),y+.2+r*math.sin(a),z-1.0),(x+.3+r*math.cos(a),y+.2+r*math.sin(a),z+1.0),.22,6) for a in np.linspace(0,2*PI,7)[:-1]]
        # a gallery and a lit door high on its side, reached by a bridge from the railway
        if LV<4:return cw_l()
        lathe('timber',x+.3,y+.2,[(4.8,2.3),(6.4,2.4),(6.4,2.75),(4.8,2.8)],28,False);[box('beam',(x+.3+6.25*math.cos(a),y+.2+6.25*math.sin(a),2.7),(.16,.16,1.2)) for a in np.linspace(0,2*PI,22)[:-1]];hoop(x+.3,y+.2,3.9,6.25,0,0,'copper',.10,30)
        with at(x+.6,y-3.9,0,1,2.8):box('stone',(0,.3,0),(2.9,1.6,3.3));window(0,-.5,.1,1.5,2.6,-PI/2,'glow');gable(0,.3,1.9,2.9,3.3,1.7,PI/2,.3)
        if LV<5:return cw_l()
        A=np.array((x+5.0,y+4.2,2.7));B=np.array(((-4.6-X)/sc,(-9.4-Y)/sc,.5/sc));N=12
        for k in range(N):p=A+(B-A)*(k+.5)/N;box('timber',(p[0],p[1],p[2]-.2),(np.linalg.norm(B-A)/N*1.05,2.0,.22),math.atan2(B[1]-A[1],B[0]-A[0]))
        for s in(-1,1):rod('copper',tuple(A+np.array((s*.5,-s*.8,1.2))),tuple(B+np.array((s*.5,-s*.8,1.2))),.10)
        cw_l()
    def armory():
        # the ore crusher: a wheel as high as a tower turns two iron stamps, a copper boiler feeds the forge
        sc=lvl(.62,.68,.76,.86,.94,1)
        with own(),at(14.6+10.4*sc,1.2,0,1.2*sc),flip():
            hw=lvl(6.4,7.2,8.0,8.8,9.4,9.6);u=3.6-hw/2;ground(8.2,6.2,'cobble' if LV>2 else 'earth')
            if LV>2:ironhall(u,2.4,hw,5.4,0,lvl(3,3,4.4,5,5.4,5.6),lvl(3,3,3.2,3.6,3.8,3.8),band='copper',nwin=3)
            else:hall(u,2.4,hw,5.0,0,3.4,3.0)
            chimney(4.8,3.2,lvl(1.8,1.9,2,2.1,2.2,2.2),0,lvl(8,9,10.2,11.6,12.8,13.5),'copper' if LV>2 else None);LV>3 and chimney(6.9,2.0,1.6,0,10.2,'copper')
            LV>1 and forge(-3.7,-.35,.1,3.0,3.4);forge(.2,-.35,.1,2.4,2.8)
            # the wheel
            r=lvl(2.7,3.4,4.3,5.3,6.0,6.6);wx,wy,wz=-5.8,-1.8,r+1.0
            wheel(wx,wy,wz,r,'rust',0,10,1.4);wheel(wx,wy-.5,wz,r*.62,'copper',0,6,.5);[box('timber',(wx+r*1.02*math.cos(a),wy,wz+r*1.02*math.sin(a)-.4),(1.1,1.9,.8)) for a in np.linspace(0,2*PI,19)[:-1]]
            for s in(-1,1):rod('beam',(wx-3.6*s,wy-1.5,0),(wx,wy-1.5,wz+.3),.36,6);rod('beam',(wx-3.6*s,wy+1.5,0),(wx,wy+1.5,wz+.3),.36,6)
            lathe_y('copper',wx,wy-1.4,wz,1.1,3.0,18)
            # boiler with a glowing eye
            if LV<4:barrel(5.6,-2.6,1.4);rocks(3.4,-3.2,1.6,1.0,9,.6,2,'crystal' if LV==3 else 'spoil',.5);LV>1 and cart(6.0,-4.6,.1,.3,'crystal',1.1,3)
            else:
             ball('copper',3.6,-2.2,3.1,2.7,2.5,2.9,24);[hoop(3.6,-2.2,q,rr,0,0,'gold',.16,26) for q,rr in((2.0,2.6),(3.1,2.75),(4.3,2.45))];lathe('copper',3.6,-2.2,[(.7,5.6),(.6,7.4),(1.0,8.2),(1.0,8.6)],16);lathe_y('iron',3.4,-4.75,2.6,1.15,.3,20);lathe_y('fire',3.4,-4.86,2.6,.85,.05,20);lamp((3.4,-6.4,2.6),90)
             tube('copper',spl([(3.6,-1.2,5.8),(3.0,0,7.5),(1.2,.6,8.0),(0,1.0,7.2)],5),.42,10)
            # the stamps
            for k in lvl((0,),(0,),(0,1),(0,1),(0,1),(0,1)):box('beam',(-1.4+1.5*k,-3.6,0),(.35,.6,5.4));box('iron',(-.65+1.5*k-.75*(k==1)*0,-3.6,1.0+1.1*k),(1.0,1.0,2.0));rod('timber',(-.65+1.5*k,-3.6,3.0+1.1*k),(-.65+1.5*k,-3.6,5.6),.2)
            box('beam',(-.0,-3.6,5.3),(4.2,.7,.5));box('iron',(-.0,-3.6,0),(3.6,1.8,.9));rocks(-.0,-3.6,1.2,.4,7,.45,2,'crystal',.9);LV>3 and ingots(6.6,-4.6,.1,1.1,3,'copper')
        h=lvl(2.6,3.2,4.0,5.0,5.8,6.4)
        with own():box('stone' if LV>1 else 'timber',(14.2,2.6,0),(3.4,5.0*sc,h),0,.1);LV>2 and box('copper',(14.2,2.6,h-2.2),(3.5,5.1*sc,.35));gable(14.2,2.6,3.4,5.0*sc,h,2.4*sc,0,.3)
    def barracks():
        # a drill hall dug into the heap: round tunnel doors under copper ribs, and a yard of planks over the rock
        sc=lvl(.60,.68,.76,.86,.94,1);D3=((0,4.8),(4.7,3.4),(-4.7,3.4))[:lvl(1,1,2,3,3,3)];hw=lvl(5.4,6.0,7.6,8.2,8.2,8.2)
        with own(),at(12.8+9.8*sc,-12.4-7.0*sc,0,1.05*sc):
            ground(hw,7.2,'cobble' if LV>2 else 'earth');rocks(0,4.4,hw+.2,3.6,lvl(20,26,34,42,46,46),2.0,11,'spoil');ball('spoil',0,4.6,0,lvl(5.6,6.2,7.6,8.6,8.6,8.6),4.6,6.4,26);LV>2 and ball('spoil',5.4,4.2,0,4.4,3.6,4.8,20);LV>3 and ball('spoil',-5.4,4.4,0,4.2,3.6,4.4,20)
            for u,h in D3:
                n=18;r=h*.52
                for q,(m,rr,d) in enumerate((('stone' if LV>1 else 'timber',1.32,.0),('copper' if LV>2 else 'beam',1.16,-.25),('black',1.0,-.32))):lathe_y(m,u,-.4+d,r*1.0,r*rr,1.6 if q==0 else .3,26)
                lathe_y('hearth',u,-.80,r*.62,r*.55,.05,18);lamp((u,-2.2,r),46)
            shield(0,-.75,6.3,1.25,cross=1)
            for i in(-1,1):LV>3 and banner(i*2.5,-.6,5.0,1.1,2.8,off=.5);box('beam',(i*(hw-.6),-6.6,0),(.4,.4,3.0));ball('hearth',i*(hw-.6),-6.6,3.2,.35)
            LV>1 and yard(rect(hw-1.6,2.6,0,-4.0),.14,'plank');[dummy(u,v,.2*u,1.15) for u,v in((-1.5,-5.2),(1.8,-4.1),(4.8,-5.3),(-4.6,-4.2))[:lvl(1,2,3,3,4,4)]];rack(-hw+1,-2.4,1.4,lvl(2,3,4,5,5,5));LV>2 and rack(hw-1,-2.4,1.7,5,2.3,'sword')
    def stables():
        # the pit ponies' barn, and a crane that lets one down into its shaft in a sling
        sc=lvl(.72,.78,.84,.90,.96,1);nb=lvl(1,2,3,3,4,4);hw=nb*2.75;gx=lvl(4.2,5.2,6.6,7.6,8.4,8.4)
        with own(),at(-14.6-1.15*sc*gx,9.0,0,1.15*sc):
            ground(gx,6.2,'earth');hu=-gx+1.3+hw/2;f=.5
            if LV>2:ironhall(hu,2.8,hw,4.6,0,4.2,3.6,band='copper',nwin=1,ww=.01,wh=.01)
            else:hall(hu,2.8,hw,4.6,0,4.0,3.2)
            for k in range(nb):
                u=hu+((k+.5)/nb-.5)*hw;window(u,f-.18,0,1.8,2.9,-PI/2,'black');box('timber',(u,f-.28,0),(1.7,.12,1.1))
                if k!=2:
                    with at(u,f+.35,-PI/2-.2+.2*(k%3),1.15,-.1):c=('mane','cream','bay','roan')[k];ball(c,.25,0,1.95,.40,.24,.40,10);ball(c,.50,0,2.35,.28,.20,.30,10);ball(c,.80,0,2.20,.27,.15,.17,10);[spike(.42,i*.12,2.55,.34,.07,c,5) for i in(-1,1)];ball('mane',.30,0,2.45,.16,.10,.30,7)
            if LV<4:
                # a plain shaft with a windlass
                w=lvl(1.3,1.6,2.0);qx=gx-w-1.0;pool(qx,-2.8,w,w*.85,.35,'timber' if LV<3 else 'stone','black');[rod('beam',(qx+i*(w+.3),-2.8,0),(qx+i*(w+.3),-2.8,3.4),.2,5) for i in(-1,1)];rod('timber',(qx-w-.8,-2.8,3.2),(qx+w+.8,-2.8,3.2),.34,8);rod('leather',(qx,-2.8,3.2),(qx,-2.8,.4),.10,5);LV>1 and wheel(qx+w+.9,-2.8,3.2,1.0,'rust',PI/2,6,.2)
            else:
             with at(gx-8.4,0):
               pool(4.6,-3.0,2.5,2.1,.35,'stone','black')
               for i in(-1,1):rod('beam',(8.2,-3.0+i*2.2,0),(7.2,-3.0,11.4),.34,6)
               rod('beam',(7.2,-3.0,11.4),(3.0,-3.0,13.4),.36,6);rod('beam',(8.2,-1,3.2),(4.5,-3.0,12.6),.2,5);lathe_y('copper',7.2,-3.4,11.4,1.2,.8,18);lathe_y('copper',3.2,-3.35,13.1,.8,.7,16);wheel(8.1,-3.9,4.0,1.9,'rust',0,6,.3)
               for i in(-1,1):rod('leather',(3.2,-3.0,13.0),(4.2+i*.75,-3.0,8.2),.09,5)
               horse(4.4,-3.0,PI+.1,1.35,'cream',1,z=4.6);box('leather',(4.4,-3.0,5.9),(1.5,1.6,.35));rod('leather',(3.2,-3.0,13.0),(3.2,-3.0,11.0),.08,5)
            horse(-gx+2.3,-3.4,-.4,1.2,'mane');LV>2 and horse(-gx+5.4,-3.2,.2,1.25,'bay',0,1);hay(-gx+1.3,-.8,.3,1.2);LV>3 and hay(-.2,-4.8,.1,1.1);fence((-gx+.3,-5.9),(lvl(.6,.8,1.2,1.4,1.6,1.6),-5.9),1.3)
    def market():
        # stalls are ore carts with a copper-poled canopy, on a siding
        P=spl([(29.5,-8.5),(35.5,-12.5),(39.5,-18.5),(41.5,-26)],8);ribbon('spoil',P,3.6,.08);rail(P,.25)
        for k,t in enumerate((4,13,21)):
            p,q=P[t],P[t+1];a=math.atan2(q[1]-p[1],q[0]-p[0])
            with at(p[0],p[1],a,1.12,.3):
                cart(0,0,0,0,('red','loaf','straw')[k],1.35,k+2);[rod('copper',(i*1.9,j*1.2,.6),(i*1.9,j*1.2,4.1),.11,6) for i in(-1,1) for j in(-1,1)];awning(4.0,2.4,4.1,1.6,n=9)
class highmere:
    # Highmere, House Crimson: a tournament on the river. The jousting rail runs down the middle of a bridge.
    def look():style((1.28,.98,.74),(1.12,.80,.58),(1.05,.88,.68))
    def ground():pass
    def barracks():
        # the tilt bridge, with grandstands on its ends
        # level 1 is a plank bridge with one tilting post; the stone arches, the rail, the stands and the towers come level by level
        x,y=-1.0,-17.4;w=lvl(7.0,8.2,10.2,12.6,14.4,15.5);st=LV>2;wall='stone' if st else 'timber'
        with own(),at(x,y,0):
            arch_=[(-7.4,5.4),(0,5.6),(7.4,5.4)] if LV>3 else [(0,5.6)]
            z=lvl(1.7,2.0,2.5,2.7,2.7,2.7);d=lvl(4.6,5.4,6.8,7.6,8.2,8.4);V=[];n=60
            def under(u):
                for c,r in arch_:
                    if abs(u-c)<r*.52:return min(2.2,z-.5)*math.sqrt(max(0,1-((u-c)/(r*.52))**2))
                return -.6
            for sd in(-d/2,d/2):
                for k in range(n+1):u=-w+2*w*k/n;V+=[(u,sd,z),(u,sd,min(z-.4,under(u)))]
            N=2*(n+1);add(wall,V,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)]+[(N+2*k+2,N+2*k+3,N+2*k+1,N+2*k) for k in range(n)]);yard(rect(w,d/2),z,'sand' if st else 'plank')
            for c,r in arch_ if st else ():
                for t in np.linspace(.08,PI-.08,11):box('trim',(c+r*.56*math.cos(t),-d/2-.08,2.3*math.sin(t)-.25),(.55,.3,.5))
            for sd in(-1,1):
                if st:nk=int(w*1.7);[box('stone',(-w+(k+.5)*2*w/nk,sd*(d/2-.15),z),(2*w/nk*.62,.4,.75)) for k in range(nk)];box('stone',(0,sd*(d/2-.15),z-.1),(2*w,.44,.45))
                else:[box('timber',(-w+k*2*w/6,sd*(d/2-.15),-.5),(.4,.4,z+1.7)) for k in range(7)];box('timber',(0,sd*(d/2-.15),z+.9),(2*w,.22,.25))
            # the rail in stripes, and two knights at full gallop
            rn=lvl(0,3,6,9,12,12)
            for k in range(rn):box('cloth' if k%2 else 'white',(-1.7*(rn-1)/2+1.7*k,0,z),(1.7,.24,lvl(1.1,1.1,1.3,1.5,1.55,1.55)))
            if LV<3:
                # the tilting post: a shield on one arm, a sandbag on the other
                rod('timber',(2.6,.9,z),(2.6,.9,z+4.6),.20,8);rod('timber',(.9,.9,z+4.3),(4.4,.9,z+4.3),.16,6);shield(.9,.7,z+3.7,.85);ball('straw',4.4,.9,z+3.3,.45,.45,.6,10);rod('leather',(4.4,.9,z+4.3),(4.4,.9,z+3.6),.06,4)
            for sx,yy,c,m in((-1,-1.9,'cream',1),(1,1.7,'bay',1))[:lvl(1,1,2,2,2,2)]:
                with at(sx*3.4,yy*(d/8.4)**.5,0 if sx<0 else PI,lvl(1.3,1.35,1.42,1.5,1.55,1.55),z):
                    horse(0,0,0,1,c,LV>1,armor=LV>3);lathe('steel',-.1,0,[(.36,2.0),(.42,2.7),(.30,3.1)],12);ball('steel',-.1,0,3.45,.33,.32,.38,12);horn('cloth',-.2,0,3.7,-.7,0,.7,.16,.6);rod('white',(-1.0,-.45,2.45),(3.3,-.25,2.75),.10,8);rod('cloth',(.2,-.40,2.52),(1.4,-.33,2.62),.13,8);spike(3.3,-.25,2.7,.2,.1,'gold',6)
                    with at(.25,-.42,0,1,2.55):shield(0,0,0,.42)
            # stands with striped awnings at both ends
            for s in(-1,1):
              if s in lvl((),(),(),(-1,),(-1,1),(-1,1)):
                with at(s*(w-2.6),2.6,0,1,z):
                    for q in range(3):box('plank',(0,.5+q*.75,0),(5.0,.8,.7+q*.6))
                    g=np.random.default_rng(5+s);[ball(('red','straw','green','white','orange')[g.integers(5)],-2.0+.8*k,.45+q*.75,1.25+q*.6,.27,.25,.42,8) or ball('cream',-2.0+.8*k,.42+q*.75,1.85+q*.6,.2,.2,.22,8) for q in range(3) for k in range(6)]
                    [rod('gold',(i*2.6,j,0),(i*2.6,j,4.5),.12,6) for i in(-1,1) for j in(-.1,2.6)]
                with at(s*(w-2.6),2.6,0,1,z):awning(5.2,2.6,4.6,1.7,y=1.25,n=11)
              for q in(-1,1):
                tx,ty=s*(w+.2),q*(d/2-.2)
                if LV>3:tz=lvl(0,0,0,4.0,5.2,6.3);lathe('stone',tx,ty,[(1.35,-.4),(1.2,1.2),(1.1,tz-.9),(1.35,tz-.4),(1.35,tz)],18);LV>4 and cone(tx,ty,1.25,tz,4.2,16);flag(tx,ty,tz+(4.3 if LV>4 else -.2),1.8,1.5,.85)
                else:rod('gold' if st else 'timber',(tx,ty,0),(tx,ty,z+3.4),.16,6);flag(tx,ty,z+3.0,1.2,1.4,.8)
              ramp('sand',(s*(w-.4),0,z),(s*(w+3.4),0,.05),d*.64)
            for k in range(-2,3) if LV>3 else ():banner(k*3.7-0*(k==0),-d/2+.02,z+.3,1.25,2.0,off=.2) if k%2 else None
            for u in(-3.7,3.7) if st else ():shield(u,-d/2-.1,1.5,.75)
            # the way in from the castle's gate
            ramp('sand' if st else 'plank',(1.0,d/2-.2,z),(1.0,9.4,.3),lvl(3.0,3.4,4.0,4.6,4.6,4.6));st and [box('stone',(1.0+i*2.5,d/2+2.4,0),(.5,5.0,2.2)) for i in(-1,1)]
    def armory():
        # a horseshoe as high as a house stands red hot over the forge fire
        sc=lvl(.62,.68,.76,.86,.94,1);hs=lvl(.42,.55,.70,.84,.94,1)
        with own(),at(13.2+8.4*sc,.2,0,1.12*sc):
            lathe('stone',0,0,[(8.0,0),(7.7,.9),(7.4,1.2)],36);lathe('trim',0,0,[(7.45,1.2),(7.45,1.4),(7.0,1.42)],36);R,Rz,c=5.3*hs,6.4*hs,1.6+6.4*hs;P=[(R*math.cos(t)*(1 if abs(math.cos(t))<2 else 1),1.2,c+Rz*math.sin(t)) for t in np.linspace(-1.02,PI+1.02,64)]
            n=len(P)
            for k in range(n-1):
                p,q=np.array(P[k]),np.array(P[k+1]);d=q-p;L=np.linalg.norm(d);d/=L;o=np.array((d[2],0,-d[0]));a,b=1.35*hs,1.15*hs;hot=True
                V=[tuple(m+s*o*a+np.array((0,j*b,0))) for m in(p-d*.06,q+d*.06) for s,j in((-1,-1),(1,-1),(1,1),(-1,1))];low=abs(k-(n-2)/2)/((n-2)/2);add('ember' if low>lvl(.86,.80,.74,.68,.64,.62) else 'rust' if low>lvl(.7,.65,.6,.52,.48,.46) else 'bear',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)])
                if k%8==5 and k>4 and k<n-6:m=(p+q)/2;box('black',(m[0],m[1]-b-.08,m[2]-.32*hs),(.62*hs,.12,.62*hs),0)
                if k%8==5 and k>4 and k<n-6:m=(p+q)/2;lathe_y('gold',m[0],m[1]-b-.14,m[2],.30*hs,.1,10)
            for s in(-1,1):box('stone',(s*3.3*hs,1.2,1.2),(3.6,3.8,1.6),0,.2);lamp((s*3.4,-2,3.6),80)
            # the hearth in the middle, with smiths' tools round it
            lathe('stone',0,.6,[(2.7,1.2),(2.4,2.6),(2.7,2.9)],24);flames(0,.6,2.9,lvl(.8,.95,1.1,1.3,1.45,1.55));lamp((0,-2.6,5.4),330)
            box('stone' if LV>1 else 'timber',(-8.6,.4,0),(4.6,3.6,4.6),0,.1);gable(-8.6,.4,4.6,3.6,4.6,2.6,0,.35);window(-8.8,-1.4,1.0,1.4,2.4,-PI/2,'hearth')
            anvil(-3.0,-4.2,.2,1.6);K.M  # an anvil before the fire
            LV>2 and anvil(2.6,-4.6,-.3,1.5);barrel(-5.4,-3.0,1.2,1.2);LV>1 and rack(5.3,-2.6,-.7,lvl(2,3,4,5,5,5),2.4)
            for a in((-2.2,-.95) if LV<5 else(-2.75,-2.2,-.95,-.4)) if LV>2 else():u,v=7.0*math.cos(a),7.0*math.sin(a);rod('gold',(u,v,1.0),(u,v,5.2),.12,6);flag(u,v,3.6,1.7,1.5,.9)
    def stables():
        # the riders' camp: pavilions along the back, each in its own pattern, their horses in a fenced yard that runs from the castle's wall to the bridge
        with own():
            n0=lvl(1,1,2,3,3,4);C=('cream','bay','roan','mane','cream','bay');Q=[(-15.4,9.4 if LV>2 else 5.6),(-21.4,8.2),(-27.0,5.2),(-30.6,-.4)][:n0];kk=lvl(.8,.95,1.0,1.08,1.16,1.24)
            X=-13-lvl(6,8,11,15,17,19.5);yb=lvl(-3,-4.5,-6,-8.5,-10.5,-11.6);yard([(-11.4,6),(X+3,6),(X,1.5),(X,yb),(-12.4,yb)],.08,'sand' if LV>3 else 'earth')
            for p,q in(((X,1.5),(X,yb)),((X,yb),(-12.4,yb))):fence(p,q,1.35,'white' if LV>3 else 'timber')
            for k,(x,y) in enumerate(Q):
                with at(x,y,0,kk):
                    n=12;r=2.7;h=4.0;t=8.6+.7*(k%2)
                    for j in range(n):
                        a,b=2*PI*j/n,2*PI*(j+1)/n;c=(a+b)/2
                        if abs(c-1.5*PI)<.40:continue
                        for q in range(3):
                            m=('cloth' if (j if k%3==0 else j+q if k%3==1 else q)%2==0 else 'white');z0,z1=h*q/3,h*(q+1)/3;add(m,[(r*math.cos(a),r*math.sin(a),z0),(r*math.cos(b),r*math.sin(b),z0),(r*math.cos(b),r*math.sin(b),z1),(r*math.cos(a),r*math.sin(a),z1)],[(0,1,2,3)])
                    pr=((r*1.18,h-.25),(r*.72,h+1.5),(r*.36,h+2.8),(.06,t))
                    for (r1,z1),(r2,z2) in zip(pr,pr[1:]):
                        for j in range(n):a,b=2*PI*j/n,2*PI*(j+1)/n;add('cloth' if (j if k%3!=2 else j//2)%2==0 else 'white',[(r1*math.cos(a),r1*math.sin(a),z1),(r1*math.cos(b),r1*math.sin(b),z1),(r2*math.cos(b),r2*math.sin(b),z2),(r2*math.cos(a),r2*math.sin(a),z2)],[(0,1,2,3)])
                    hoop(0,0,h-.2,r*1.18,0,0,'gold',.10,24);ball('gold',0,0,t+.1,.28);flag(0,0,t,1.8,1.5,.85);yard(poly(14,r,r),.1,'black');lamp((0,-1.0,2.2),20)
                    shield(-2.3,-2.0,2.2,.62,('cloth','gold','cloth','steel')[k],-.45);LV>2 and rack(2.7,-2.0,-.3,3,4.6)
            H=[(-16.2,-1.8,.2,1),(-22.6,-3.6,PI-.2,0),(-18.4,-7.6,-.1,1),(-27.4,-.8,.35,1),(-25.6,-8.4,.15,0),(-30.0,-5.4,PI+.2,1)][:lvl(1,2,3,4,5,6)]
            for k,(x,y,a,c) in enumerate(H):
                if x<X+1.5:x=X+3
                y=max(y,yb+1.4);horse(x,y,a,1.42,C[k],c and LV>2,down=k==1 or k==4,armor=LV==6 and k in(0,2))
            hay(-14.0,max(-4.4,yb+1.0),.4,1.35);LV>3 and hay(-14.2,-6.0,.1,1.2)
            if LV>3:hall(-12.6,3.6,5.0,3.6,0,4.4,2.8,rot=1.2);box('stone',(-21.6,1.6,0),(4.2,1.1,.9));box('moat',(-21.6,1.6,.8),(3.8,.8,.12))
    def magetower():
        # a knight's lance as high as the keep, planted in the ground, the crystal on its point
        sc=lvl(.62,.70,.78,.88,.95,1);top=lvl(15.0,17.0,19.5,22.0,24.0,25.5);lo=lvl(1.4,1.4,7.4,7.4,7.4,7.4)
        with own(),at(9.4-1.6*(1-sc),14.2-5.4*(1-sc),0,1.12*sc):
            lathe('stone',0,0,[(5.4,-.1),(5.0,1.0),(4.6,1.3)],30);lathe('trim',0,0,[(4.6,1.3),(4.6,1.5),(.1,1.52)],30);prof=((2.1,1.3),(2.3,2.2),(1.8,3.2),(1.9,5.6))
            if LV>2:lathe('stone',0,0,prof,24);window(0,-2.0,1.5,1.5,2.9,-PI/2,'crystal')
            else:[rod('timber',(3.4*math.cos(a),3.4*math.sin(a),1.3),(.8*math.cos(a),.8*math.sin(a),7.0),.3,6) for a in(-2.6,-.55,PI/2)];hoop(0,0,6.8,1.5,0,0,'gold',.3,20)
            LV>2 and lathe('gold',0,0,[(2.0,5.6),(3.6,6.6),(4.5,8.0),(4.6,8.3),(4.2,8.3),(2.4,7.4),(2.1,7.6)],30,False)
            z0,z1=lo,top;m=lvl(28,32,36,40,44,48);fat=lvl(.5,.6,.8,.9,1,1);r=lambda t:2.25*fat*(1-t)+.62*(.6+.4*fat)*t
            for k in range(m):
                for h in range(2):
                    for i in range(24):
                        a=2*PI*i/24;b=2*PI*(i+1)/24;t1,t2=k/m,(k+1)/m;tw=.9;f=lambda t,a:(r(t)*math.cos(a),r(t)*math.sin(a),z0+(z1-z0)*t);q=((i+k)//6)%2
                        if q==h:add('cloth' if h else 'white',[f(t1,a),f(t1,b),f(t2,b),f(t2,a)],[(0,1,2,3)])
            for t in(.16,.42,.68):zz=z0+(z1-z0)*t;hoop(0,0,zz,r(t)+.06,0,0,'gold',.17,24)
            for t in lvl((),(),(.2,),(.2,),(.2,.5),(.2,.5)):zz=z0+(z1-z0)*t;window(.0,-r(t)-.05,zz,.8,1.9,-PI/2,'crystal')
            lathe('gold',0,0,[(.75,top-.2),(1.5,top+.5),(1.35,top+1.0),(.9,top+1.1)],20);gem(0,0,top+.9,lvl(1.3,1.4,1.5,1.6,1.7,1.75));lamp((0,-3,top+3),260,(.25,.6,1));lamp((2.6,0,top+3),120,(.25,.6,1));LV>1 and flag(1.0,0,top-5.5,3.4,lvl(2,2.2,2.6,3,3.2,3.4),1.8)
            for a in(-2.6,-1.9,-1.2,-.5) if LV>2 else():shield(4.9*math.cos(a),4.9*math.sin(a),1.6,.85,('cloth','gold','cloth','steel')[int((a+2.7)*1.4)%4],a+PI/2)
    def market():
        # stalls on barges tied up along the river
        for k,(x,y,a) in enumerate(((-1.3,-29.0,1.5),(-1.3,-38.0,1.55),(-21.5,-18.6,.15))):
            with at(x,y,a+PI/2-1.35,1.15):
                V=[];sec=((-4.4,.5,1.6),(-3.2,1.7,1.0),(0,2.0,.85),(3.0,1.7,1.0),(4.6,.2,1.8))
                for u,w2,h in sec:V+=[(u,-w2,h),(u,-w2*.7,-.2),(u,w2*.7,-.2),(u,w2,h)]
                add('timber',V,[(4*q+i,4*q+4+i,4*q+5+i,4*q+1+i) for q in range(4) for i in range(3)]);yard([(u,-w2*.9) for u,w2,h in sec]+[(u,w2*.9) for u,w2,h in sec[::-1]],.6,'plank');[rod('gold',(i*2.1,j*1.2,.6),(i*2.1,j*1.2,4.2),.12,6) for i in(-1,1) for j in(-1,1)];awning(4.6,2.6,4.2,1.7,n=9)
                box('plank',(0,-.9,.6),(3.8,.8,1.1));[ball(('red','orange','loaf')[k],-1.5+.6*q,-1.0,1.9,.27,.27,.27,8) for q in range(6)];crate(3.0,0,.9,.3,.7);flag(4.3,0,1.8,2.6,1.6,1.0)
class pinebarrow:
    # Pinebarrow, House Shade: a bronze giant fell here long ago. The house moved into the pieces.
    def look():style((.88,.90,.60),(.70,.70,.44),(.82,.80,.56))
    def ground():
        # his sword, lying as he dropped it, is the way down to the beach
        pass
    def magetower():
        # his hand still stands out of the sea, and holds the crystal up
        with at(37,6.5,math.radians(-14),1.32):
            m='giant';n=24;clear();dz=lvl(-16.2,-13.6,-10.6,-7.2,-3.4,0);low=at(0,0,0,1,dz);low.__enter__()
            lathe(m,0,0,[(3.2,-3),(3.1,1),(2.75,5),(2.35,8.2),(2.3,9.6)],30);lathe('bronze',0,0,[(3.45,.8),(3.6,1.4),(3.35,5.0),(3.5,5.6),(3.0,5.7)],30);[hoop(0,0,z,r,0,0,'gild',.20,34) for z,r in((1.4,3.62),(5.4,3.5))];[ball('gild',3.55*math.cos(a),3.55*math.sin(a),3.3,.42,.42,.42,10) for a in np.linspace(-PI,0,7)]
            window(0,-3.5,2.0,1.4,2.6,-PI/2,'crystal')
            # the palm, turned up and open, five fingers round the stone
            ball(m,0,.4,11.6,3.5,2.6,2.9,n);ball(m,0,.3,13.0,3.7,3.0,2.0,n)
            F=[(-2.9,.9,.62,-1.25,.4),(-1.2,2.2,.70,-.55,1.0),(.8,2.4,.70,.35,1.1),(2.6,1.5,.62,1.1,.7)]
            for x,y,r,ox,oy in F:
                h=1.0 if abs(x)>2 else 1.15;P=spl([(x,y,13.2),(x+ox*1.0,y+oy*.8,16.2),(x+ox*.95,y+oy*.55,18.6*h**.4),(x+ox*.25,y-oy*.5,20.6*h**.5),(x-ox*.45,y-oy*1.4,21.4*h**.5)],5);tube(m,P,[1.02-.46*k/(len(P)-1) for k in range(len(P))],14)
                for q in(5,10,14):p=P[q];ball(m,p[0],p[1],p[2],1.05-.035*q,1.05-.035*q,.8,12)
            P=spl([(3.0,-1.3,11.8),(4.9,-2.6,13.8),(4.7,-2.9,16.2),(3.3,-2.5,18.0)],6);tube(m,P,[1.2-.5*k/(len(P)-1) for k in range(len(P))],14)
            gem(.1,.0,14.0,2.45);lamp((0,-5,17),520,(.25,.6,1));lamp((4,0,17.5),160,(.25,.6,1));lamp((-4,-1,17.5),160,(.25,.6,1))
            low.__exit__();lathe('white',0,0,[(lvl(2.6,2.8,2.4,2.4,2.9,3.3),.05),(4.1,.12),(4.6,.04)],30,False);rocks(-3.6,-2.2,2.0,1.4,9,.9,3,'spoil')
        # a high bridge from the castle's corner tower to the door in his wrist
        A=np.array((17.0,5.4,lvl(.9,.9,2.0,3.2,4.2,5.2)));B=np.array((32.6,5.0,lvl(.9,.9,1.3,1.8,2.6,3.4)));N=15
        for k in range(N):p=A+(B-A)*(k+.5)/N;box('plank',(p[0],p[1],p[2]-.2-1.0*math.sin(PI*(k+.5)/N)),(1.18,2.3,.22))
        for q in(-1,1):
            R=[A+(B-A)*k/N+np.array((0,q*1.1,1.4-1.0*math.sin(PI*k/N))) for k in range(N+1)];tube('bronze',R,.13,6);[rod('beam',tuple(R[k]-np.array((0,0,1.5))),tuple(R[k]),.09,4) for k in range(0,N+1,2)]
        for t in(.36,.70):p=A+(B-A)*t;[rod('beam',(p[0]+i*.9,p[1]+j*1.0,-.6),(p[0]+i*.4,p[1]+j*.9,p[2]-1.1),.26,5) for i in(-1,1) for j in(-1,1)]
    def armory():
        # his head lies on the beach looking up, and the forge burns behind his face
        x,y=18.4,-16.4
        with at(x,y,math.radians(-14),1.3):
            m='giant';sz=lvl(.52,.62,.74,.86,.95,1);clear();ball('sand',0,1.4,-.9,10.6*sz,7.6*sz,2.1,30);rocks(-7.8*sz,-3.2,2.0,1.2,8,.8,6);rocks(8.4*sz,-1.6,1.4,1.4,7,.9,7)
            if LV<6:
                # scaffold, ladders and the heaps they dug out
                h=lvl(2.6,4.0,5.6,7.4,8.6,0);u=5.9*sz+1.2
                for i in(-1,1):
                    for j in(-2.6,2.6):rod('beam',(i*u,j+1,0),(i*u,j+1,h),.17,5)
                    rod('beam',(i*u,-1.6,h*.8),(i*u,3.6,h*.8),.14,5);box('plank',(i*u,1,h*.8),(1.5,5.6,.16));rod('beam',(i*(u+1.7),-2.6,0),(i*u,-1.8,h*.8),.10,4);rod('beam',(i*(u+1.2),-2.8,0),(i*(u-.5),-1.8,h*.8),.10,4)
                rocks(-9.6*sz,3.8,1.8,1.6,16,.9,9,'sand');rocks(9.4*sz,4.2,1.8,1.4,14,.8,12,'sand')
            with at(0,0,0,1,lvl(-11.4,-9.4,-7.2,-4.6,-2.2,0)),tip(1.5,5.2,40):
                # skull and jaw, then a helmet pushed over it
                ball(m,0,1.2,6.0,5.0,5.4,5.6,40);ball(m,0,-1.4,4.0,3.9,4.2,4.6,36);ball(m,0,-3.6,.7,2.2,1.9,1.6,24)
                ball('bronze',0,1.5,7.9,5.55,5.5,5.0,40);ball('bronze',0,2.2,5.4,5.5,4.9,6.0,36);P=[(5.75*math.cos(a),1.4+5.75*math.sin(a),8.6-.25*abs(math.sin(a))) for a in np.linspace(-PI-.1,.1,34)];tube('gild',P,.50,10)
                for s in(-1,1):
                    # cheek guards, eyes full of fire under heavy brows, a nose, lips
                    V=[(s*5.4,-1.2,8.2),(s*3.5,-4.35,8.0),(s*3.15,-4.95,4.6),(s*2.5,-5.0,1.0),(s*4.2,-3.0,.2),(s*5.3,-.8,3.6)];W=[(v[0]*1.10,v[1]-.35,v[2]) for v in V];add('bronze',V+W,[tuple(range(5,-1,-1)),tuple(range(6)),tuple(range(6,12)),tuple(range(11,5,-1))]+[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]+[(k+6,(k+1)%6+6,(k+1)%6,k) for k in range(6)]);tube('gild',W+[W[0]],.17,6)
                    with at(s*1.85,-5.0,s*.30,1,6.15):ball('coal',0,.25,0,1.35,.55,.62,18);ball('lava',0,-.02,-.02,1.12,.42,.40,16);ball('fire',0,-.22,-.02,.66,.28,.24,12)
                    lamp((s*1.8,-8.0,6.3),170);tube(m,spl([(s*.45,-5.75,6.45),(s*1.5,-5.95,7.0),(s*2.6,-5.35,7.55),(s*3.5,-4.3,7.5)],5),[.62]*5+[.60]*5+[.45]*6,12);ball(m,s*2.7,-4.5,4.5,1.15,.95,1.1,18)
                tube(m,spl([(0,-5.6,7.0),(0,-6.35,5.9),(0,-7.0,4.75)],5),[.55]*5+[.70]*5+[.85],12);ball(m,0,-6.35,4.45,1.10,.75,.50,14)
                # the clenched mouth is the forge, fire between the teeth
                ball('coal',0,-5.0,2.75,2.35,.85,.78,22);ball('lava',0,-5.2,2.75,2.1,.85,.60,20);lamp((0,-9.0,3.0),420)
                for k in range(-3,4):box('bronze',(k*.58,-6.02+.06*k*k,2.18),(.17,.2,1.15))
                tube(m,spl([(-2.6,-4.6,2.3),(-1.4,-5.75,3.35),(0,-6.15,3.55),(1.4,-5.75,3.35),(2.6,-4.6,2.3)],5),.42,10);tube(m,spl([(-2.6,-4.6,2.3),(-1.4,-5.7,1.95),(0,-6.0,1.85),(1.4,-5.7,1.95),(2.6,-4.6,2.3)],5),.36,10)
                # the beard, in rows of curls
                for r,(z,w,d,q) in enumerate(((1.1,3.1,-5.0,7),(-.1,2.8,-5.0,6),(-1.3,2.2,-4.7,5),(-2.4,1.4,-4.2,3))):
                    for k in range(q):u=(k/(q-1)-.5)*2*w;ball('bronze',u,d+.16*u*u,z+.10*u*u*.6,.62,.60,.72,12)
                # the crest
                for k in range(26):
                    a=-.55+k*2.75/25;c=np.array((0,1.5,7.4));d=np.array((0,-math.cos(a+.35),math.sin(a+.35)));p=c+d*5.1;q=c+d*(7.9+.25*(k%2));w=.80;t=np.array((0,math.sin(a+.35),math.cos(a+.35)))*.34
                    add('cloth',[tuple(v+np.array((s*u,0,0))) for v,u in((p-t,.55),(p+t,.55),(q+t,w),(q-t,w)) for s in(-1,1)],[(0,1,7,6),(6,7,5,4),(4,5,3,2),(0,6,4,2),(1,3,5,7)])
                tube('gild',[(0,1.5-5.35*math.cos(a+.35),7.4+5.35*math.sin(a+.35)) for a in np.linspace(-.6,2.25,20)],.34,8)
            f=-3.0-4.2*sz
            if LV<4:box('stone',(0,f+2.4,0),(3.4*sz+1,2.2,2.6*sz+1),0,.2);forge(0,f+1.2,.1,2.6*sz+.4,2.2*sz+.7)
            LV>1 and chimney(6.4*sz,5.4,lvl(0,1.0,1.2,1.5,1.7,1.8),0,lvl(0,5.5,7.5,9.5,11,12.0),None,1,'stone')
            anvil(-4.2*sz-.4,f,.2,1.6);LV>2 and anvil(4.6*sz,f+.2,-.3,1.6);barrel(7.4*sz,f+2.2,1.2);LV>1 and rack(-7.8*sz,f+2.2,.4,lvl(2,3,4,5,5,5),2.4,'sword');LV>3 and ingots(1.6,-9.4,.2,1.2,3,'bronze')
    def barracks():
        # his shield fell flat: it is the fighting ring. His sword stands in the ground behind it
        k=lvl(.56,.66,.76,.88,.95,1.08)
        with at(-10.0-10.6*k-(k<1)*1.0,16.3,0,k):
            R=9.6;clear();rg=lvl(.60,.70,.80,.90,1,1)
            if LV<4:rocks(-8.2,3,1.6,1.4,14,.9,3,'sand')
            lathe('stone',0,0,[(R*1.10,-.1),(R*1.06,1.0),(R*1.0,1.5)],44);lathe('bronze',0,0,[(R*1.0,1.5),(R*1.02,2.1),(R*.92,2.2),(R*.90,1.75)],44,False);lathe('giant',0,0,[(R*.90,1.75),(R*.62,1.95),(R*.60,1.9)],44,False);lathe('sand',0,0,[(R*.60,1.92),(.1,1.93)],44,False);hoop(0,0,2.0,R*.61,0,0,'gild',.24,44);hoop(0,0,2.25,R*.97,0,0,'gild',.24,44)
            for k in range(12):a=2*PI*k/12;ball('gild',R*.76*math.cos(a),R*.76*math.sin(a),2.0,.62,.62,.5,12)
            for k in range(8):
                a=2*PI*(k+.5)/8;V=[(r*math.cos(a+w),r*math.sin(a+w),2.08) for r,w in((R*.63,0),(R*.76,-.10),(R*.89,0),(R*.76,.10))];add('cloth',V,[(0,1,2,3)])
            for u,v in((.2,-1.6),(-2.9,.8),(2.9,1.2))[:lvl(1,2,2,3,3,3)]:
                with at(u,v,0,1,1.9):dummy(0,0,.2*u,1.3)
            for a in(-2.6,-.55):lathe('stone',R*1.0*math.cos(a),R*1.0*math.sin(a),[(1.0,0),(.9,2.4),(1.1,2.8)],12);brazier(R*1.0*math.cos(a),R*1.0*math.sin(a),2.8,1.0)
            [box('trim',(0,-R*1.07-.55*k,0),(3.6,.7,1.6-.4*k)) for k in range(4)]
            # the barrack rooms lean on the rim
            for a,w in(((2.25,6.2),(.95,6.2)) if LV>4 else ((.95,6.2),) if LV>1 else ()):
                u,v=R*1.2*math.cos(a),R*1.2*math.sin(a);ironhall(u,v,w,3.8,0,4.2,2.6,a-PI/2-0*PI,band='bronze',nwin=3)
            # the sword
            if LV>2:
             with at(-R*1.02,R*.42,.10,1.12,lvl(0,0,-11.6,-7.4,-3.4,0)):
                rod('silver',(0,0,-.2),(0,0,.1),.1);V=[];b=((1.55,0),(1.7,9.6),(1.75,12.0))
                for w,z in b:V+=[(-w,0,z),(0,-.5,z),(w,0,z),(0,.5,z)]
                add('steel',V,[(4*q+i,4*q+(i+1)%4,4*q+4+(i+1)%4,4*q+4+i) for q in range(2) for i in range(4)]);box('gild',(0,-.55,0),(.34,.2,11.6))
                tube('gild',spl([(-5.0,0,13.0),(-3.0,0,12.2),(0,0,12.1),(3.0,0,12.2),(5.0,0,13.0)],5),.75,10);[ball('gild',s*5.1,0,13.1,1.0,.9,1.0,14) for s in(-1,1)];lathe('leather',0,0,[(.85,12.4),(.72,14.4),(.80,16.6)],14);[hoop(0,0,z,.86,0,0,'gild',.12,16) for z in(13.2,14.3,15.4)];ball('gild',0,0,17.6,1.35,1.2,1.35,18);ball('cloth',0,-1.0,17.6,.7,.4,.7,12)
    def stables():
        # his arm fell across the grass and the hand still holds on to the castle's corner tower. Stalls under the bracer
        with own(),at(-16.4,-11.4,math.radians(-7),1.06):
            m='giant';n=26;N=20;clear();yard(rect(lvl(5.5,7.5,9.5,11,12,13.0),6.0,-14.5+13-lvl(5.5,7.5,9.5,11,12,13.0),-2.2),.06,'earth')
            dz=lvl(-5.6,-4.6,-3.4,-2.0,-.9,0);low=at(0,0,0,1,dz);low.__enter__()
            def half(x0,x1,r0,r1,mat,y=.6):
                V=[]
                for k in range(N+1):
                    t=k/N;x=x0+(x1-x0)*t;r=r0+(r1-r0)*t;V+=[(x,y+r*math.cos(a),r*1.12*math.sin(a)) for a in np.linspace(PI,0,n)]
                add(mat,V,[(k*n+i,k*n+i+1,k*n+n+i+1,k*n+n+i) for k in range(N) for i in range(n-1)])
            half(-27.5,-24,5.2,5.6,m);half(-24,-9.5,5.75,4.6,'bronze');half(-9.5,-5.4,3.9,3.1,m)
            for x,r in((-24,5.85),(-19.4,5.5),(-14.6,5.15),(-9.7,4.75)):tube('gild',[(x,.6+r*math.cos(a),r*1.12*math.sin(a)) for a in np.linspace(PI,0,18)],.32,8)
            add('black',[(-27.55,.6+4.8*math.cos(a),5.3*math.sin(a)) for a in np.linspace(PI,0,18)],[tuple(range(18))])
            for k in range(3) if LV>3 else ():
                u=-21.7+4.75*k;y=.6-5.45+.32*k;low.__exit__() if k==0 else None
                window(u,y+.1,0,2.7,3.7,-PI/2,'black');[box('gild',(u+s*1.55,y+.05,0),(.34,.6,2.8)) for s in(-1,1)];box('timber',(u,y-.15,0),(2.6,.14,1.25));lamp((u,y-1.4,2.6),16)
                with at(u,y+.5,-PI/2-.25+.25*k,1.35,-.1):c=('bay','cream','roan')[k];ball(c,.25,0,1.95,.40,.24,.40,10);ball(c,.50,0,2.35,.28,.20,.30,10);ball(c,.80,0,2.20,.27,.15,.17,10);[spike(.42,i*.12,2.55,.34,.07,c,5) for i in(-1,1)];ball('mane',.30,0,2.45,.16,.10,.30,7)
            if LV<4:
                # until the arm is dug out the horses stand in timber stalls against it
                low.__exit__()
                for k in range(LV):
                    u=-7.2-3.6*k;[box('beam',(u+q*1.7,yy,0),(.28,.28,hh)) for q in(-1,1) for yy,hh in((-6.8,3.0),(-3.6,4.0))];add('thatch',[(u-2.0,-7.3,2.9),(u+2.0,-7.3,2.9),(u+2.0,-3.2,4.2),(u-2.0,-3.2,4.2)],[(0,1,2,3)]);horse(u,-6.2,-PI/2+.3,1.15,('bay','cream','mane')[k])
                hay(-3.6,-6.6,.3,1.2);fence((-9.4-3.6*(LV-1),-9.8),(-2.4,-9.8),1.2)
            else:
                horse(-17.6,-7.0,.25,1.35,'bay',1);horse(-9.6,-6.6,PI-.3,1.3,'mane',0,1);LV>4 and horse(-24.6,-6.4,-.2,1.3,'cream');hay(-13.4,-7.4,.3,1.3);box('timber',(-21.2,-7.8,0),(2.6,1.0,.8));box('moat',(-21.2,-7.8,.7),(2.3,.7,.12))
            if LV<6:rocks(-15-LV*1.4,3.2,3+LV,1.6,14,.9,LV,'sand')
            low=at(0,0,0,1,lvl(-6.6,-5.0,-3.4,-1.9,-.8,0));low.__enter__()
            # the back of the hand against the tower, the fingers round it
            ball(m,-2.6,-.2,3.2,3.6,3.1,3.0,26)
            for z,L in((6.6,1.0),(4.9,1.12),(3.2,1.10),(1.6,.95)):
                P=spl([(-1.4,-1.8,z*.92),(1.2,-3.5,z),(3.6*L,-3.9,z-.1),(5.8*L,-3.0,z-.3),(6.6*L,-1.2,z-.4)],5);tube(m,P,[1.02-.34*k/(len(P)-1) for k in range(len(P))],14);[ball(m,*P[q],.98-.012*q,.95-.012*q,.85,12) for q in(5,11)]
            P=spl([(-2.2,1.0,5.4),(-.8,.2,7.6),(1.4,-.8,8.6),(3.2,-1.6,8.7)],5);tube(m,P,[1.25-.40*k/15 for k in range(16)],14);low.__exit__()
    def market():
        for k,(x,y) in enumerate(((-13.0,-12.2),(2.4,-19.4),(8.8,-23.0))[:lvl(1,2,3,3,3,3)]):  # the gate and its road stay clear
            with at(x,y,T,.94):house_halls.metal.market(k+1)
PARTS=('ground','front','magetower','armory','stables','barracks','market')
def main(G):
    D,R,OUT=sys.argv[1:4];S=int(sys.argv[4]) if len(sys.argv)>4 else 0;PPU=float(sys.argv[5]) if len(sys.argv)>5 else 8;SPP=int(sys.argv[6]) if len(sys.argv)>6 else 24
    if D not in G:import hall_sites2;G=vars(hall_sites2)
    h=G[D];h.look()
    for r in(PARTS if R=='all' else (R,)):hasattr(h,r) and getattr(h,r)()
    if not K.M:print('EMPTY');sys.exit()
    if 'clear' in K.M:_late['clear']=K.M.pop('clear')  # it must not widen the picture
    picture(OUT,PPU,SPP,S,0)
if __name__=='__main__':
    sys.modules['hall_sites']=sys.modules['__main__'];main(globals())

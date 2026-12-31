# Carved beasts for the houses' halls: a snarling bear and a roaring lion, as a head over a throne or as a guardian resting on a sword.
# Each is shaped from soft solids melted together, carved, and cut to a mesh. They face the viewer (-y) and stand on z.
from scene_kit import *
from skimage.measure import marching_cubes
def _ell(P,c,r):
    q=(P-np.array(c))/np.array(r);k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/np.array(r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def _cap(P,a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-(a+t[...,None]*d),axis=-1)-(ra+(rb-ra)*t)
def _u(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def _s(a,b,k):h=np.clip(.5-.5*(a+b)/k,0,1);return a+(-b-a)*h+k*h*(1-h)
def _head(P,kind):
    x,y,z=P[...,0],P[...,1],P[...,2];both=lambda f:np.minimum(f(1),f(-1));lion=kind=='lion'
    d=_ell(P,(0,.02,.62),(.44,.48,.42));d=_u(d,both(lambda s:_ell(P,(s*.27,-.12,.46),(.22,.26,.22))),.12)
    # the upper jaw, the brow drawn down in anger, the nose
    d=_u(d,_cap(P,(0,-.36,.60),(0,-.78,.55),.215,.165),.10);d=_u(d,both(lambda s:_ell(P,(s*.10,-.80,.49),(.12,.14,.10))),.04)
    d=_u(d,both(lambda s:_cap(P,(s*.09,-.46,.80),(s*.33,-.30,.93),.055,.065)),.05);d=_u(d,_ell(P,(0,-.93,.62),(.105,.07,.07)),.03)
    for w in(-.42,-.55,-.67):d=_s(d,_cap(P,(-.12,w,.79+.10*w+.02),(.12,w,.79+.10*w+.02),.016,.016),.03)
    # the open mouth and the lower jaw
    d=_s(d,_ell(P,(0,-.66,.385),(.155,.40,.115)),.05);d=_u(d,_cap(P,(0,-.22,.30),(0,-.68,.145),.17,.105),.05);d=_s(d,_ell(P,(0,-.64,.27),(.075,.24,.075)),.03)
    d=_s(d,both(lambda s:_ell(P,(s*.185,-.47,.715),(.075,.075,.05))),.03);d=_s(d,both(lambda s:_ell(P,(s*.05,-.985,.61),(.022,.04,.022))),.02)
    e=(.33,.10,.99) if not lion else (.33,-.10,1.0);d=_u(d,both(lambda s:_ell(P,(s*e[0],e[1],e[2]),(.155,.075,.165))),.05);d=_s(d,both(lambda s:_ell(P,(s*e[0],e[1]-.075,e[2]+.015),(.09,.06,.10))),.03)
    a=np.arctan2(x,z-.58);r=np.hypot(x,z-.58)
    if lion:
        # the mane: thick locks swept back like flames, in two rows
        m=_ell(P,(0,.16,.56),(.80,.34,.86))+.075*np.sin(a*15+np.sin(r*7)*1.4)*np.clip((r-.30)/.3,0,1);n=_ell(P,(0,-.04,.55),(.60,.28,.64))+.055*np.sin(a*13+1.1+np.sin(r*8))*np.clip((r-.28)/.2,0,1)
        face=_ell(P,(0,-.30,.60),(.40,.42,.40));d=np.minimum(_u(d,_s(np.minimum(m,n),face,.06),.05),9);d=_u(d,_cap(P,(0,-.60,.10),(0,-.52,-.12),.10,.03),.06)
    else:
        m=_ell(P,(0,.22,.34),(.62,.42,.56))+.045*np.sin(a*17+np.sin(r*9)*1.2)*np.clip((.42-z)/.3+.4,0,1);d=_u(d,m,.10)
    return d
def _body(P,kind):
    both=lambda f:np.minimum(f(1),f(-1));w=1 if kind=='bear' else .86
    d=_ell(P,(0,.12,.80),(.56*w,.46,.80));d=_u(d,both(lambda s:_ell(P,(s*.40*w,.05,1.34),(.30,.30,.34))),.14)
    d=_u(d,both(lambda s:_ell(P,(s*.46,-.08,.36),(.27,.46,.38))),.08);d=_u(d,both(lambda s:_cap(P,(s*.50,-.35,.13),(s*.52,-.82,.12),.15,.16)),.07)
    d=_u(d,both(lambda s:_cap(P,(s*.60*w,-.02,1.30),(s*.64*w,-.42,.98),.20,.15)),.09);d=_u(d,both(lambda s:_cap(P,(s*.64*w,-.42,.98),(s*.13,-.80,1.09),.145,.13)),.06);d=_u(d,both(lambda s:_ell(P,(s*.13,-.84,1.10),(.135,.13,.12))),.05)
    y=P[...,2]*22+np.sin(P[...,0]*9)*1.6;return d+.014*np.sin(y)*np.clip(1.4-np.abs(P[...,2]-.75)*1.2,0,1)
def _mesh(f,lo,hi,step,mat,x,y,z,s):
    g=[np.arange(a,b,step) for a,b in zip(lo,hi)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1);v,t,_,_=marching_cubes(f(P),0,spacing=(step,)*3);v=(v+np.array(lo))*s+np.array((x,y,z))
    me=bpy.data.meshes.new('beast');me.from_pydata(v.tolist(),[],t[:,::-1].tolist());me.polygons.foreach_set('use_smooth',[True]*len(t));me.materials.append(H.material(mat,False) if mat not in EXTRA else EXTRA[mat](mat));me.validate();o=bpy.data.objects.new('beast',me);bpy.context.collection.objects.link(o);bpy.context.view_layer.update()
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return o
def _cone(m,p,q,r,n=8):
    p,q=Vector(p),Vector(q);d=(q-p);a=d.orthogonal().normalized();b=d.normalized().cross(a);V=[tuple(p+(a*math.cos(2*PI*i/n)+b*math.sin(2*PI*i/n))*r) for i in range(n)]+[tuple(q)];F=[(i,(i+1)%n,n) for i in range(n)]
    me=bpy.data.meshes.new('fang');me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new('fang',me);bpy.context.collection.objects.link(o)
def _face(kind,x,y,z,s):
    f=lambda a,b,c:(x+a*s,y+b*s,z+c*s);bone=mat_plain((.80,.72,.56),.35)('fang');dark=mat_plain((.02,.012,.012),.5)('mouth')
    for q in(-1,1):
        ball('ember',*f(q*.18,-.455,.715),.047*s,.03*s,.032*s);_cone(bone,f(q*.105,-.80,.455),f(q*.10,-.84,.27),.036*s);_cone(bone,f(q*.075,-.70,.20),f(q*.085,-.74,.365),.030*s)
        for k in range(3):_cone(bone,f(q*(.125+.005*k),-.70+.10*k,.445),f(q*(.12+.005*k),-.70+.10*k,.37),.024*s)
        _cone(bone,f(q*.035,-.87,.45),f(q*.035,-.88,.385),.022*s)
def beasthead(kind,x,y,z,s=1,mat='bronze',step=.022):_mesh(lambda P:_head(P,kind),(-1.0,-1.1,-.25),(1.0,.75,1.55),step,mat,x,y,z,s);_face(kind,x,y,z,s)
def guardian(kind,x,y,z,s=1,mat='bronze',step=.026):
    # sits on its haunches, both paws on the hilt of a great sword
    k=.80;_mesh(lambda P:_u(_body(P,kind),_head((P-np.array((0,-.02,1.42)))/k,kind)*k,.10),(-1.0,-1.15,0),(1.0,.80,2.72),step,mat,x,y,z,s);_face(kind,x,y-.02*s,z+1.42*s,s*k);bone=mat_plain((.80,.72,.56),.35)('claw');f=lambda a,b,c:(x+a*s,y+b*s,z+c*s)
    for q in(-1,1):
        for i in(-1,0,1):_cone(bone,f(q*.52+i*.085,-.95,.12),f(q*.52+i*.09,-1.06,.02),.032*s);_cone(bone,f(q*.13+i*.06,-.955,1.10),f(q*.13+i*.06,-1.0,.99),.024*s)
    box('steel' if 'steel' in PLAIN else 'iron',f(0,-.86,.0),(.17*s,.05*s,.92*s));box('gild',f(0,-.86,.90),(.62*s,.10*s,.08*s));ball('gild',*f(0,-.86,1.27),.08*s,n=10)
def _flat(P,a,b,ra,rb):k=np.array((1,2.6,1));return _cap(P*k,np.array(a)*k,np.array(b)*k,ra,rb)/1.7
def _bird(P):
    # a rook landing: wings thrown up and wide, head turned to its left, claws out
    x,y,z=P[...,0],P[...,1],P[...,2];both=lambda f:np.minimum(f(1),f(-1))
    d=_cap(P,(0,.10,.62),(0,-.16,1.12),.23,.25);d=_u(d,_ell(P,(.03,-.27,1.42),(.185,.21,.175)),.12);d=_u(d,_cap(P,(.10,-.38,1.43),(.38,-.72,1.31),.12,.022),.05);d=_s(d,_cap(P,(.17,-.42,1.37),(.42,-.74,1.265),.012,.012),.02)
    d=_u(d,both(lambda s:_cap(P,(s*.13,.02,.55),(s*.17,-.12,.22),.105,.05)),.06)
    for s in(-1,1):
        sh,el,wr=(s*.20,-.02,1.12),(s*.72,.06,1.50),(s*1.10,.02,1.86);w=np.minimum(_cap(P,sh,el,.13,.10),_cap(P,el,wr,.10,.07))
        for k in range(11):
            t=k/10;b=(s*(.30+.80*t),.05,1.18+.66*t);a=math.radians(-86+92*t);L=.62+.42*t;q=(b[0]+s*math.cos(a)*L,.10,b[2]+math.sin(a)*L);w=_u(w,_flat(P,b,q,.115,.060),.014)
        for k in range(7):
            t=k/6;b=(s*(.26+.70*t),-.03,1.22+.52*t);a=math.radians(-84+70*t);q=(b[0]+s*math.cos(a)*.36,.0,b[2]+math.sin(a)*.36);w=_u(w,_flat(P,b,q,.095,.050),.012)
        d=_u(d,w,.05)
    for k in range(5):a=math.radians(-90+(k-2)*13);d=_u(d,_cap(P,(0,.16,.55),(math.sin(math.radians((k-2)*13))*.62,.26,.02),.075,.05),.02)
    return d+.010*np.sin(z*46+np.sin(x*30)*1.3)*np.clip((1.3-z)*3,0,1)*np.clip((.30-np.abs(x))*8,0,1)
def rookbird(x,y,z,s=1,mat='iron',step=.022):
    _mesh(_bird,(-2.35,-.95,-.1),(2.35,.6,2.75),step,mat,x,y,z,s);f=lambda a,b,c:(x+a*s,y+b*s,z+c*s);g=mat_plain((.80,.52,.14),.35,1)('talon')
    for q in(-1,1):ball('ember',*f(.05+q*.125 if q<0 else .175,-.40,1.47),.030*s,n=8)
    for q in(-1,1):
        for i in(-1,0,1):_cone(g,f(q*.17,-.12,.22),f(q*.17+i*.12,-.34,.03),.035*s)
        _cone(g,f(q*.17,-.10,.22),f(q*.17,.10,.04),.032*s)
def _gaunt(P):
    # a raised iron fist seen from its knuckles, plate over plate
    d=_cap(P,(0,.02,.0),(0,.0,.62),.30,.235)
    for k in range(4):d=np.minimum(d,np.maximum(_cap(P,(0,.02,-.02+.17*k),(0,.02,.07+.17*k),.355-.022*k,.325-.022*k),-(P[...,2]-(-.02+.17*k))-.02))
    d=_u(d,_ell(P,(0,.03,.98),(.40,.27,.34)),.06)
    for i in range(4):
        x=-.315+.21*i;q=.02*(1.5-abs(i-1.5));f=np.minimum(np.minimum(_cap(P,(x,-.02,1.27+q),(x,-.28,1.22+q),.108,.108),_cap(P,(x,-.30,1.20+q),(x,-.33,.98),.104,.098)),_cap(P,(x,-.31,.95),(x,-.20,.84),.095,.085));d=np.minimum(d,f)
        d=_u(d,_ell(P,(x,-.02,1.345+q),(.085,.10,.07)),.02);d=np.minimum(d,_cap(P,(x-.06,-.36,1.10),(x+.06,-.36,1.10),.055,.055))
    d=np.minimum(d,_cap(P,(-.40,-.10,.86),(-.20,-.42,.90),.125,.115));return np.minimum(d,_cap(P,(-.20,-.42,.90),(.10,-.435,.95),.110,.095))
def gauntlet(x,y,z,s=1,mat='bronze',step=.018):
    _mesh(_gaunt,(-.75,-.75,-.4),(.75,.5,1.6),step,mat,x,y,z,s);f=lambda a,b,c:(x+a*s,y+b*s,z+c*s);m=mat_plain((.9,.62,.17),.3,1)('stud')
    for i in range(4):_cone(m,f(-.315+.21*i,-.02,1.38),f(-.315+.21*i,-.02,1.56),.05*s)
def _croc(P):
    # a crocodile's head with its jaws thrown open, scales in rows down the snout, eyes high on the skull
    x,y,z=P[...,0],P[...,1],P[...,2];both=lambda f:np.minimum(f(1),f(-1));k=np.array((1,1,1.35));Q=P*k;c=lambda a,b,ra,rb:_cap(Q,np.array(a)*k,np.array(b)*k,ra,rb)/1.18
    d=_ell(P,(0,.18,.56),(.50,.46,.46));d=_u(d,both(lambda s:_ell(P,(s*.36,.02,.44),(.22,.34,.30))),.10)
    # upper jaw up, lower jaw down, both long and flat, swollen at the tip
    d=_u(d,both(lambda s:c((s*.20,-.10,.80),(s*.13,-1.02,1.16),.24,.13)),.08);d=_u(d,_ell(P,(0,-1.05,1.20),(.25,.17,.13)),.06);d=_u(d,both(lambda s:_ell(P,(s*.10,-1.10,1.30),(.075,.08,.06))),.03)
    d=_u(d,both(lambda s:c((s*.22,-.05,.26),(s*.12,-.98,.03),.20,.11)),.08);d=_u(d,_ell(P,(0,-1.0,.02),(.20,.13,.09)),.05)
    # palate and throat
    d=_s(d,_ell(P,(0,-.52,.56),(.27,.62,.21)),.05);d=_s(d,_ell(P,(0,-.10,.52),(.25,.30,.20)),.05)
    d=_u(d,both(lambda s:_ell(P,(s*.27,.02,1.04),(.15,.18,.15))),.05);d=_s(d,both(lambda s:_ell(P,(s*.29,-.14,1.05),(.085,.07,.075))),.02)
    for i in range(5):d=_u(d,both(lambda s:_ell(P,(s*(.11+.045*i),.12+.09*i,1.08-.055*i),(.055,.07,.11))),.025)
    for i in range(6):d=_u(d,both(lambda s:_ell(P,(s*.105,-.18-.13*i,1.035+.055*i),(.055,.05,.045))),.03)
    return d+.010*np.sin(y*34+x*5)*np.sin(x*30)*np.clip((z-.62)*4,0,1)
def gem(x,y,z,r,mat='diamond',up=1.0):
    # a cut diamond: flat table, eight sided crown, a point below
    n=8;R=[(.56,.36),(1,.06),(.98,0)];V=[(x+r*a*math.cos(2*PI*(i+.5*(j%2))/n),y+r*a*math.sin(2*PI*(i+.5*(j%2))/n),z+r*b*up) for j,(a,b) in enumerate(R[:2]) for i in range(n)]+[(x,y,z-r*.95*up),(x,y,z+r*.36*up)];F=[(i,(i+1)%n,2*n+1) for i in range(n)]
    for i in range(n):q=(i+1)%n;F+=[(i,n+i,q),(n+i,n+q,q),(n+q,n+i,2*n)]
    me=bpy.data.meshes.new('gem');me.from_pydata(V,[],F);me.materials.append(EXTRA[mat](mat));o=bpy.data.objects.new('gem',me);bpy.context.collection.objects.link(o);return o
EXTRA['diamond']=mat_plain((.74,1,.90),.02,.1,.16,trans=.6)
def _crocface(x,y,z,s,eyes='diamond'):
    f=lambda a,b,c:(x+a*s,y+b*s,z+c*s);bone=mat_plain((.93,.95,.90),.18)('tooth')
    for q in(-1,1):
        gem(*f(q*.29,-.155,1.05),.075*s,eyes)
        for i in range(7):t=i/6;w=.27-.105*t+.02*(i%2);_cone(bone,f(q*w,-.22-.80*t,.70+.335*t),f(q*(w+.015),-.24-.80*t,.70+.335*t-(.15+.06*(i%3==1))),.038*s)
        for i in range(7):t=i/6;w=.25-.12*t+.02*(i%2);_cone(bone,f(q*w,-.18-.78*t,.40-.235*t),f(q*(w+.01),-.20-.78*t,.40-.235*t+(.13+.06*(i%3==2))),.034*s)
def crochead(x,y,z,s=1,mat='bronze',step=.022,stone=.27):
    _mesh(_croc,(-.85,-1.4,-.2),(.85,.75,1.5),step,mat,x,y,z,s);_crocface(x,y,z,s)
    if stone:gem(x,y-.66*s,z+.56*s,stone*s);light('POINT',(x,y-1.2*s,z+.6*s),30*s*s,(.75,1,.88),.2)
def crocguard(x,y,z,s=1,mat='bronze',step=.026):
    # reared on its hind legs, a cut diamond held to its chest
    k=.80;_mesh(lambda P:_u(_body(P,'croc'),_croc((P-np.array((0,.02,1.42)))/k)*k,.10),(-1.0,-1.2,0),(1.0,.80,2.72),step,mat,x,y,z,s);_crocface(x,y+.02*s,z+1.42*s,s*k);gem(x,y-.98*s,z+1.16*s,.25*s);bone=mat_plain((.93,.95,.90),.2)('claw');f=lambda a,b,c:(x+a*s,y+b*s,z+c*s)
    for q in(-1,1):
        for i in(-1,0,1):_cone(bone,f(q*.52+i*.085,-.95,.12),f(q*.52+i*.09,-1.06,.02),.032*s)

"""S2 portrait courts: six distinct native rooms, same camera and real lord poses as S1."""
import sys, os, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
NAMES.update({1:['edric','rowan','garran','cedric'],2:['morran','elara','corvin','varek'],4:['brennan','alys','orrin','rhydan'],5:['cassian','lucan','darian','tavian'],6:['emmerich','isolde','alaric','leofric'],7:['selene','liora','aster','silvan']})
def noise(c1,c2,rough=.64,scale=3.1,elong=(1,1,1),bump=.16,metal=0):
    def f(name):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
        tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=elong;ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=3.4;L.new(tc.outputs['Object'],v.inputs[0]);L.new(v.outputs[0],ns.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);L.new(ns.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.045;L.new(ns.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
    return f
def tube(mat,pts,radii,n=12):
    pts=[Vector(p) for p in pts];V=[];F=[]
    for j,(p,r) in enumerate(zip(pts,radii)):
      r=float(r);d=(pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)]).normalized();x=d.cross(Vector((0,0,1)))
      if x.length<.001:x=d.cross(Vector((0,1,0)))
      x.normalize();y=d.cross(x).normalized()
      V.extend(tuple(p+r*(math.cos(a*2*PI/n)*x+math.sin(a*2*PI/n)*y)) for a in range(n))
    F.append(tuple(range(n-1,-1,-1)))
    for j in range(len(pts)-1):F.extend((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n))
    F.append(tuple(range((len(pts)-1)*n,len(pts)*n)));add(mat,V,F)
def bent(mat,a,b,c,r0,r1,n=12):
    a,b,c=map(Vector,(a,b,c));p=[tuple((1-u)**2*a+2*u*(1-u)*b+u*u*c) for u in np.linspace(0,1,12)];tube(mat,p,[r0+(r1-r0)*u for u in np.linspace(0,1,12)],n)
def leaf(mat,a,b,w,d=.03):
    a,b=map(Vector,(a,b));v=b-a;side=v.cross(Vector((0,1,0))).normalized();mid=a+v*.45;front=Vector((0,-d,0));P=[tuple(p) for p in(a,mid+side*w,b,mid-side*w,mid+front,mid-front)];add(mat,P,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,5,1),(1,5,2),(2,5,3),(3,5,0)])
def plate(mat,x,y,z,rx,rz,depth=.075,n=24,rot=0,yaw=0):
    p=[(x+rx*math.cos(a)*math.cos(rot)-rz*math.sin(a)*math.sin(rot),z+rx*math.cos(a)*math.sin(rot)+rz*math.sin(a)*math.cos(rot)) for a in np.linspace(0,2*PI,n,endpoint=False)];V=[(x+(xx-x)*math.cos(yaw)-dy*math.sin(yaw),y+(xx-x)*math.sin(yaw)+dy*math.cos(yaw),zz) for dy in(-depth/2,depth/2) for xx,zz in p];F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];add(mat,V,F)
def lighting(h):
    d={1:((.10,.045,.035),(.95,.74,.55),(.94,.37,.12),670),2:((.014,.019,.048),(.64,.72,1),(.42,.49,.92),430),4:((.08,.12,.04),(.84,1,.61),(.98,.68,.29),520),5:((.16,.09,.02),(1,.87,.57),(1,.51,.08),750),6:((.11,.055,.045),(1,.82,.66),(1,.34,.16),610),7:((.06,.10,.19),(.77,.87,1),(.49,.69,1),580)}
    c,key,side,w=d[h];world(c,.60);light('AREA',(0,-4,5),w,key,4,(0,4,1.8));light('AREA',(-4,3,4.5),430,side,3,(0,4,1.6));light('AREA',(4,5,5.2),330,(.61,.69,.9),3,(0,3,1.8));light('SPOT',(0,2,8.3),720 if h==6 else 500,key,.6,(0,4,1),42)
def room_core(h,t,stone,trim,base,back=True):
    tint(h,2.6);H.STYLE['stone']=stone;H.STYLE['trim']=trim;H.STYLE['wood']=(.18,.09,.038);EXTRA['tile']=mat_tile(base,tuple(v*.60 for v in base),.80,.43)
    W=[3.45,4.5,5.7][t-1];height=[4.1,5.5,6.85][t-1];yard(rect(W+.65,10,0,0),0,'tile')
    if back:
      box('stone',(0,7.7,0),(2*W+.65,.44,height));yard(rect(W+.65,10,0,0),height+.65,'stone')
      for s in(-1,1):box('stone',(s*(W+.17),1,0),(.46,18,height*.79))
    return W,height
def banners(h,t,ht):
    banner_safe(h,0,7.39,ht*.84,1.65+.22*t,1.4+.25*t)
    if t>1:
      for s in(-1,1):banner_safe(h,s*2.66,7.37,ht*.74,.94,1.35+.09*t)
def horse_ellipsoid(mat,c,axis,long,depth,side,n=30):
    """An anatomically oriented sculpted iron mass, in the horse's side plane."""
    c=Vector(c);d=Vector(axis).normalized();x=Vector((d.z,0,-d.x)).normalized();y=d.cross(x).normalized();V=[];F=[];m=n//2
    for i in range(m+1):
      a=-PI/2+PI*i/m
      for j in range(n):
        b=2*PI*j/n;V.append(tuple(c+d*(long*math.sin(a))+x*(side*math.cos(a)*math.cos(b))+y*(depth*math.cos(a)*math.sin(b))))
    for i in range(m):F.extend((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n))
    add(mat,V,F)
def horse_sweep(mat,points,section,n=24):
    """Smooth elliptical cross-sections through the arched neck or jointed limbs."""
    p=[Vector(v) for v in points];V=[];F=[];rings=[]
    for k in range(len(p)-1):
      A=p[max(0,k-1)];B=p[k];C=p[k+1];D=p[min(len(p)-1,k+2)]
      for j in range(5):
        u=j/5;v=.5*((2*B)+(-A+C)*u+(2*A-5*B+4*C-D)*u*u+(-A+3*B-3*C+D)*u*u*u)
        r=tuple((1-u)*a+u*b for a,b in zip(section[k],section[k+1]));rings.append((v,r))
    rings.append((p[-1],section[-1]))
    for k,(v,(r0,r1)) in enumerate(rings):
      d=(rings[min(k+1,len(rings)-1)][0]-rings[max(k-1,0)][0]).normalized();x=Vector((d.z,0,-d.x)).normalized();y=d.cross(x).normalized();V.extend(tuple(v+x*(r0*math.cos(a*2*PI/n))+y*(r1*math.sin(a*2*PI/n))) for a in range(n))
    F.append(tuple(range(n-1,-1,-1)))
    for k in range(len(rings)-1):F.extend((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for j in range(n))
    F.append(tuple(range((len(rings)-1)*n,len(rings)*n)));add(mat,V,F)
def horse_hoof(p,d,q):
    """A broad, bevel-edged equine hoof with a straight bottom, not a mitten."""
    c=Vector(p);d=Vector(d).normalized();x=Vector((d.z,0,-d.x));y=d.cross(x).normalized();V=[];F=[];n=12
    for r,z in ((.077,-.02),(.122,.115),(.108,.153)):
      for j in range(n):a=j*2*PI/n+PI/n;V.append(tuple(c+d*(z*q)+x*(r*q*math.cos(a))+y*(r*q*.95*math.sin(a))))
    F.extend([tuple(range(n-1,-1,-1)),tuple(range(2*n,3*n))]);F.extend((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(2) for i in range(n));add('horsehoof',V,F)
def rearing_charger(t):
    # Rearing in true profile: diagonal barrel, two hind hooves below, and the two
    # foreleg knees project forward with the cannon bones curling back under the chest.
    # The long arched neck, long muzzle, flowing sculpted mane and red barding make
    # the silhouette unmistakably a horse even where the seated lord covers the saddle.
    EXTRA['horsemane']=noise((.035,.028,.024),(.12,.093,.069),.47,3.8,(3.5,1,.35),.19,.68)
    EXTRA['horsehoof']=mat_plain((.045,.034,.028),.34,.74)
    EXTRA['horsecloth']=noise(tuple(v*.85 for v in lin(HOUSE[1])),tuple(v*2.4 for v in lin(HOUSE[1])),.49,3.5,(1,1,1),.09,.13)
    q=[.82,1.02,1.15][t-1];z=2.34+.27*t;y=4.95
    P=lambda x,yy,zz:(q*x,y+q*yy,z+q*zz)
    E=lambda mat,c,a,l,dep,sd:horse_ellipsoid(mat,P(*c),a,l*q,dep*q,sd*q)
    S=lambda mat,points,rs:horse_sweep(mat,[P(*v) for v in points],[(a*q,b*q) for a,b in rs])
    # Chest and haunch blend into an exceptionally long rearing barrel.
    E('charger',(-.27,.05,-.74),(.64,0,.77),.83,.35,.36)
    E('charger',(-.66,.055,-1.08),(.35,0,.94),.44,.35,.36)
    E('charger',(.06,.018,-.35),(.35,0,.94),.46,.33,.33)
    S('charger',[(.025,.04,-.50),(.16,.015,-.18),(.26,-.035,.14),(.38,-.065,.44),(.56,-.085,.63),(.72,-.11,.67)],[(.34,.29),(.33,.29),(.25,.23),(.19,.18),(.16,.145),(.125,.12)])
    # Defined cheek / jaw / poll and the long tapering nasal bone ending in a muzzle.
    E('charger',(.64,-.115,.61),(.74,0,-.67),.255,.17,.20)
    S('charger',[(.65,-.13,.64),(.79,-.14,.49),(.96,-.16,.37),(1.06,-.16,.29)],[(.158,.145),(.127,.13),(.109,.12),(.095,.12)])
    E('charger',(1.01,-.16,.285),(.85,0,-.52),.135,.138,.105)
    E('charger',(.75,-.13,.38),(.66,0,-.75),.21,.14,.12)
    # Ears, eye, nose and a fine mouth seam. Horse ears tilt apart in depth.
    for yy,xx,zz in ((-.23,.52,.79),(.005,.62,.81)):
      S('charger',[(xx,yy,zz),(xx-.065,yy-.015,zz+.16),(xx-.025,yy+.015,zz+.31)],[(.085,.065),(.052,.042),(.005,.005)])
    for sy in (-1,1):
      eye=P(.76,-.12+sy*.15,.57);ball('black',*eye,.048*q,.028*q,.039*q,16)
      glint=P(.77,-.12+sy*.17,.578);ball('gold',*glint,.011*q,.01*q,.010*q,12)
      nost=P(1.065,-.16+sy*.11,.305);ball('horsehoof',*nost,.035*q,.019*q,.022*q,12)
      tube('horsehoof',[P(.91,-.16+sy*.107,.245),P(1.01,-.16+sy*.117,.205),P(1.10,-.16+sy*.06,.23)],[.010*q,.012*q,.005*q],8)
    # Flowing, sculpted strands sweep backward along the arch rather than upright spikes.
    S('horsemane',[(.52,.00,.78),(.29,.025,.62),(.10,.035,.34),(-.06,.09,.08),(-.29,.12,-.15)],[(.075,.145),(.12,.18),(.16,.19),(.12,.14),(.036,.065)])
    for j in range(9):
      u=j/8;x=.39-.54*u;zz=.69-.84*u;yy=-.03-.025*math.sin(u*PI)
      S('horsemane',[(x,yy,zz),(x-.15,yy+.015,zz-.095),(x-.34-.09*u,yy+.065,zz-.19-.15*u),(x-.37-.12*u,yy+.13,zz-.32-.13*u)],[(.047,.064),(.066,.078),(.041,.05),(.003,.008)])
    # Far foreleg and near foreleg: separate shoulder / knee / cannon / real hoof.
    for yy,kx,kz,ux,uz,shift in ((.23,1.16,-.49,.91,-.99,-.08),(-.23,1.03,-.12,.72,-.62,.05)):
      pts=[(.09,yy,-.40+shift),(.55,yy-.035,-.34+shift),(kx,yy-.065,kz),(kx-.07,yy-.08,kz-.20),(ux+.05,yy-.08,uz+.11),(ux,yy-.08,uz)]
      S('charger',pts,[(.205,.165),(.132,.105),(.105,.085),(.072,.060),(.056,.052),(.064,.065)])
      horse_hoof(P(*pts[-1]),(-.68,0,-.73),q)
    # Distinct bent hocks and grounded hind hooves; seat base still hides the mount.
    for yy,xx,delta in ((.23,-.67,.025),(-.22,-.82,-.035)):
      zz=(.49-z)/q;pts=[(-.64,yy,-1.04),(xx-.19,yy,-1.35),(xx-.27,yy-.03,zz+.42),(xx+.04,yy-.06,zz+.09),(xx+.10,yy-.08,zz)]
      S('charger',pts,[(.24,.18),(.16,.12),(.096,.086),(.061,.056),(.075,.07)]);horse_hoof(P(*pts[-1]),(.15,0,-.99),q)
    # Flowing tail, all strands hang behind the haunches, not in the sitter's path.
    for j in range(5):
      yy=.04+j*.048;S('horsemane',[(-.76,yy,-1.09),(-1.06,yy+.06,-1.37),(-1.17,yy+.1,-1.75),(-1.12-.04*j,yy+.19,-1.94)],[(.07,.095),(.055,.065),(.035,.045),(.003,.004)])
    # Red war chestplate with a curved gold edge hugs the visible shoulder, and a
    # separate leather bridle wraps the muzzle and cheek round actual hardware.
    chest=[(-.07,-.305,-.16),(.27,-.335,-.085),(.40,-.305,-.35),(.18,-.36,-.70),(-.19,-.35,-.65),(-.29,-.335,-.36)]
    V=[P(x,yy+off,zz) for off in (-.025,.065) for x,yy,zz in chest];n=len(chest);F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)];add('horsecloth',V,F)
    lp=[P(x,yy-.038,zz) for x,yy,zz in chest+[chest[0]]];tube('gold',lp,[.019*q]*len(lp),10)
    plate('gold',*P(.09,-.39,-.36),.09*q,.105*q,.030*q,16,rot=.26)
    # The near-side bridle is restrained but recognizably crimson; the noseband
    # curls round both sides, with circular gold bit and reins following the arch.
    S('horsecloth',[(.54,-.24,.79),(.62,-.29,.65),(.81,-.28,.38),(.94,-.24,.27)],[(.029,.022)]*4)
    S('horsecloth',[(.95,-.045,.41),(.995,-.11,.35),(1.02,-.28,.32),(1.035,-.21,.19),(1.01,-.07,.22)],[(.035,.028)]*5)
    S('horsecloth',[(.62,-.26,.70),(.82,-.28,.72),(.89,-.25,.61)],[(.023,.019)]*3)
    pts=[P(.94+.052*math.cos(a),-.301,.26+.052*math.sin(a)) for a in np.linspace(0,2*PI,30)];tube('gold',pts,[.011*q]*len(pts),8)
    S('horsecloth',[(.94,-.30,.255),(.67,-.40,-.13),(.24,-.39,-.58),(-.18,-.39,-.58)],[(.019,.018),(.021,.019),(.020,.017),(.013,.012)])
def crimson(t):
    W,ht=room_core(1,t,(.21,.14,.095),(.32,.18,.09),(.22,.14,.08));EXTRA['charger']=noise((.075,.064,.06),(.28,.23,.18),.38,3.2,(1,1,1),.11,.76);EXTRA['leather']=noise((.10,.021,.014),(.32,.065,.035),.75);EXTRA['sand']=noise((.31,.19,.079),(.54,.36,.16),.90,5.1)
    yard(rect(.97,4.1,0,-.67),.018,'sand');banners(1,t,ht)
    for s in(-1,1):
      # Jousting lists stop before the courtiers' footing, as separate rails.
      for y in np.linspace(-2.9,1.9,4+t):
        box('wood',(s*1.08,y,0),(.12,.13,.64));ball('gold',s*1.08,y,.68,.085, .085,.08)
      for z in(.23,.46):beam('wood',(s*1.08,-2.9,z),(s*1.08,1.9,z),.095)
      for j in range(t+1):
        x=s*(1.95+.44*j);y=5.6+.46*j;top=2.50+t*.45
        lathe('trim',x,y,[(.25,0),(.20,.18),(.15,.27),(.13,top-.6)],16);tube('gold',[(x,y,top-.6),(x,y,top+.1),(x,y,top+.38)],[.10,.06,.006],10)
        if j==0:banner_safe(1,x,y-.05,top-.5,.65,.85)
    plinth();seat('charger','leather',False)
    rearing_charger(t)
    plate('leather',0,4.5,1.58,.75,.35,.12,22);plate('gold',0,4.43,1.67,.09,.11,.08,12)
    if t==3:
      for s in(-1,1):lathe('gold',s*1.88,4.65,[(.25,0),(.19,.18),(.10,.5),(.27,.57)],16);flames(s*1.88,4.65,.64,.23)
def raven_bird(x,y,z,k,flight=False,side=1):
    ball('raven',x,y,z,.16*k,.25*k,.15*k,12);ball('raven',x,y-.15*k,z+.11*k,.12*k,.12*k,.12*k,12);tube('beak',[(x,y-.24*k,z+.09*k),(x,y-.41*k,z+.075*k)],[.07*k,.005],8);ball('gold',x+side*.085*k,y-.23*k,z+.15*k,.025*k,.022*k,.025*k,10)
    if flight:
      for s in(-1,1):
        a=(x+s*.11*k,y,z);b=(x+s*.48*k,y+.05*k,z+.24*k);c=(x+s*.85*k,y+.24*k,z+.07*k);bent('raven',a,b,c,.1*k,.007,9)
        for j in range(4):leaf('feather',(x+s*(.20+.14*j)*k,y,z+.16*k),(x+s*(.35+.15*j)*k,y+.39*k,z-.04*k),.10*k,.008*k)
    else:
      for s in(-1,1):leaf('feather',(x+s*.12*k,y-.07*k,z+.075*k),(x+s*.11*k,y+.33*k,z-.09*k),.09*k,.03*k)
      for s in(-1,1):beam('beak',(x+s*.07*k,y,z-.08*k),(x+s*.07*k,y,z-.20*k),.025*k)
    leaf('raven',(x,y+.18*k,z),(x,y+.51*k,z-.055*k),.095*k,.025*k)
def plume(a,b,w):
    a,b=map(Vector,(a,b));v=b-a;side=v.cross(Vector((0,1,0))).normalized();n=14;outline=[]
    for s in(-1,1):
      for j in (range(n+1) if s<0 else range(n,-1,-1)):
        u=j/n;wid=w*(math.sin(PI*u)**.37)*(.91+.09*math.cos(j*PI*.8));p=a+v*u+side*wid*s+Vector((0,-.07*math.sin(PI*u),0));outline.append(tuple(p))
    center=tuple(a+v*.48+Vector((0,-.10,0)));P=outline+[center];add('feather',P,[(j,(j+1)%len(outline),len(outline)) for j in range(len(outline))]);tube('quill',[tuple(a),tuple(a+v*.45+Vector((0,-.12,0))),tuple(b)],[w*.08,w*.045,.004],8)
    for u in (.32,.45,.58,.70,.80):
      c=a+v*u+Vector((0,-.097,0));wid=w*(math.sin(PI*u)**.37)*.70
      for si in (-1,1):tube('quill',[tuple(c),tuple(a+v*(u+.075)+side*si*wid+Vector((0,-.065,0)))],[.009,.0025],5)
def raven(t):
    W,ht=room_core(2,t,(.075,.07,.09),(.12,.105,.14),(.096,.084,.13),False);EXTRA['raven']=noise((.008,.011,.019),(.045,.062,.106),.47,2.4,metal=.12);EXTRA['feather']=noise((.006,.008,.015),(.034,.042,.063),.64,5.8,(2.0,1.0,.9),.15);EXTRA['quill']=mat_plain((.065,.058,.088),.65);EXTRA['beak']=mat_plain((.04,.03,.045),.36);EXTRA['night']=mat_plain((.012,.021,.064),.9,0,.53)
    yard(rect(W+2,9,0,3),-.15,'night');box('night',(0,9.3,0),(2*W+5,.16,ht+5));r=np.random.default_rng(21)
    # open battlement tower with moonless sapphire sky, arch piers and visible roosts.
    for s in(-1,1):
      for j in range(2+t):
        x=s*(2.05+j*.53);y=6.45+j*.38;lathe('stone',x,y,[(.26,0),(.22,.20),(.18,.30),(.17,ht-.6),(.27,ht-.37)],12)
        if j==0:beam('wood',(s*1.63,5.82,2.65),(s*2.52,5.82,2.65),.12);raven_bird(s*1.83,5.78,2.85,.82+.07*t)
      box('stone',(s*2.8,6.8,0),(1.2,.40,.68));banner_safe(2,s*2.32,6.7,3.3+.35*t,.70,1.05)
    for j in range(30+35*t):
      x=r.uniform(-W,W);y=r.uniform(7.6,8.8);z=r.uniform(1.95,ht+1.2);k=r.uniform(.10,.30);raven_bird(x,y,z,k*1.22,True)
    plinth();seat('raven','cloth',False)
    for s in(-1,1):
      for j in range(3+t):
        u=j/(2+t);a=(s*(.11+.28*u),4.74+.035*j,.95+u*.34);b=(s*(.45+1.26*u),4.80+.075*j,3.15+.32*t-1.04*u);plume(a,b,.17+.13*u)
      raven_bird(s*.78,3.84,1.34,.66+.09*t,False,s)
    plate('feather',0,4.84,2.43,.53,.62,.21,32);plume((0,4.77,1.71),(0,4.79,3.29+.18*t),.21)
    banner_safe(2,0,8.9,ht*.84,1.02+.12*t,.85+.15*t)
    for j in range(18+12*t):
      x=r.uniform(-2.8,2.8);y=r.uniform(5.8,7.2);z=r.uniform(2.9,ht+1.1);raven_bird(x,y,z,r.uniform(.15,.24),True)
def rose(x,y,z,k):
    ball('rose',x,y,z,.065*k,.065*k,.065*k,12)
    for j in range(7):
      a=j*2*PI/7;ball('petal',x+.075*k*math.cos(a),y-.024*k,z+.075*k*math.sin(a),.055*k,.04*k,.055*k,10)
def thorn(t):
    W,ht=room_core(4,t,(.16,.21,.10),(.22,.27,.12),(.13,.18,.08));EXTRA['bark']=noise((.030,.017,.008),(.12,.074,.031),.87,3.8,(3,3,.23),.42);EXTRA['moss']=noise((.025,.083,.018),(.20,.35,.054),.92,8);EXTRA['leaf']=noise((.042,.11,.025),(.24,.43,.09),.70,4.2);EXTRA['rose']=mat_plain((.37,.020,.048),.72);EXTRA['petal']=noise((.24,.025,.06),(.78,.22,.23),.60,3.4);r=np.random.default_rng(42)
    plinth();seat('bark','cloth',False)
    # living throne's bifurcating trunk, spiralling roots and blooming interlaced crown.
    for s in(-1,1):
      bent('bark',(s*.69,4.45,.45),(s*1.30,4.76,2.30),(s*.26,5.17,3.45+.26*t),.34,.10,18)
      for j in range(4+t):
        a=(s*(.15+.10*j),4.94,1.15+.22*j);b=(s*(1.02+.09*j),4.85,2.21+.27*j);c=(s*(1.25+.12*j),5.35,3.2+.27*t+.17*j);bent('bark',a,b,c,.19,.022,13);bent('bark',b,(s*(.65+.11*j),4.74,2.60+.25*j),(s*(.31+.04*j),4.71,2.88+.22*j),.09,.015,12)
        for k in range(4+t):
          u=k/(3+t);p=Vector(b)*(1-u)+Vector(c)*u;leaf('leaf',tuple(p),tuple(p+Vector((s*.24,-.03,.10))),.10,.035)
          if (k+j)%2==0:rose(float(p.x),float(p.y-.19),float(p.z),.68+.10*t)
      for j in range(5+t):
        x=s*(.56+.19*j);y=4.31+.10*j;bent('bark',(s*.3,4.74,.48),(x,y,.20),(s*(1.35+.10*j),y-.55,.08),.13,.016,11)
      for j in range(2+t):
        x=s*(1.94+.58*j);y=5.65+.25*j;pts=[(x,y,0),(x+s*.17,y-.1,1.2),(x-s*.08,y+.04,2.7),(x-s*.29,y+.1,ht*.83),(0,y,ht+.1)];tube('bark',pts,[.29,.35,.31,.22,.09],16)
        for k in range(8+t*3):
          u=r.uniform(.2,1);zz=ht*u;xx=x-s*.8*u;yy=y+r.uniform(-.16,.12);leaf('leaf',(xx,yy,zz),(xx+s*r.uniform(.10,.37),yy-.10,zz+.24),.17,.035)
          if k%3==0:rose(xx,yy-.20,zz,.87)
    plate('bark',0,4.85,2.17,.64,.76,.22,28);banner_safe(4,0,7.35,ht*.83,1.2,1.3)
    for j in range(40+t*15):
      x=r.uniform(-W,W);y=r.uniform(2.3,7.1);z=r.uniform(3.0,ht+.1);a=(x,y,z);b=(x+r.uniform(-.35,.35),y-.12,z+r.uniform(.1,.33));leaf('leaf',a,b,r.uniform(.11,.22),.042)
    for s in(-1,1):
      for j in range(5+t):
        x=s*(.91+.14*j);y=4.3+.05*j;ball('moss',x,y,.09,.20,.17,.07,10);rose(x,y-.09,.16,.72)
def sun(t):
    W,ht=room_core(5,t,(.28,.19,.075),(.44,.29,.092),(.28,.17,.059));EXTRA['mirror']=noise((.21,.14,.04),(.57,.43,.19),.34,2.4,(1,1,.7),.06,.86);EXTRA['solar']=mat_plain((.85,.48,.10),.34,.72,.10);EXTRA['sunlight']=mat_plain((.98,.75,.31),.6,0,1.9);EXTRA['goldtone']=noise((.33,.19,.045),(.86,.59,.13),.42,3,(1,1,1),.07,.74)
    plinth();seat('goldtone','cloth',False);plate('goldtone',0,4.88,2.62+.17*t,.99+.10*t,.99+.10*t,.20,48);plate('goldtone',0,4.75,2.62+.17*t,.76+.09*t,.76+.09*t,.10,48);plate('solar',0,4.65,2.62+.17*t,.48,.48,.12,32)
    for j in range(14+4*t):
      a=j*2*PI/(14+4*t);z=2.62+.17*t;r0=.91+.10*t;r1=1.25+.12*t;leaf('goldtone',(math.cos(a)*r0,4.76,z+math.sin(a)*r0),(math.cos(a)*r1,4.76,z+math.sin(a)*r1),.12,.055)
    for s in(-1,1):
      for j in range(t+1):
        x=s*(1.93+.39*j);y=5.70+.47*j;z=2.20+.19*j;lathe('goldtone',x,y,[(.28,0),(.22,.21),(.11,.42),(.11,z-.38)],14)
        # True inward-facing polished mirror panels with thick aureate circular frames.
        plate('goldtone',x,y,z,.48+.05*t,.73+.06*t,.18,36,rot=s*.22,yaw=-s*.38);plate('mirror',x,y-.12,z,.38+.05*t,.61+.06*t,.09,36,rot=s*.22,yaw=-s*.38)
        light('AREA',(x,y-.23,z),70+18*t,(1,.78,.29),.4,(0,4.2,1.35))
        if j==0:banner_safe(5,x,y+.34,4.0+.18*t,.65,.95)
      for j in range(2+t):
        x=s*(2.37+.46*j);y=6.35+j*.18;lathe('trim',x,y,[(.25,0),(.21,.16),(.14,.32),(.14,ht*.82),(.25,ht*.92)],18)
    banners(5,t,ht)
    light('SPOT',(0,2.8,ht+.12),850+120*t,(1,.87,.44),.45,(0,3.9,1.25),37,.65)
    # Inlaid sun rays across the floor, visibly converging on the central seat.
    for s in(-1,1):
      for j in range(3+t):beam('goldtone',(s*(.50+.22*j),3.14,.036),(s*(1.00+.42*j),-2.5,.036),.038,.025)
def dragon(t):
    W,ht=room_core(6,t,(.21,.15,.15),(.34,.25,.20),(.21,.15,.13));EXTRA['bone']=noise((.31,.21,.12),(.75,.59,.37),.67,3.1,(1.2,1.2,2.8),.18);EXTRA['boneedge']=mat_plain((.76,.64,.47),.48);EXTRA['hornbone']=mat_plain((.19,.12,.076),.5);EXTRA['socket']=mat_plain((.024,.014,.02),.83);EXTRA['rubyeye']=mat_plain((.85,.14,.025),.22,.24,.5);EXTRA['hotiron']=mat_plain((.29,.09,.035),.40,.5,.12)
    box('wood',(0,-.6,.015),(1.8,8.8,.03));rows=3+t*2
    for j,y in enumerate(np.linspace(-2,7.2,rows)):
      k=1-.09*j/(rows-1);ww=W*k;zz=ht*k
      for s in(-1,1):tube('bone',[(s*ww,y,.23),(s*ww*.82,y-.12,zz*.20),(s*ww*.97,y-.22,zz*.48),(s*ww*.74,y-.24,zz*.77),(s*ww*.37,y-.09,zz*.96),(0,y,zz+.12)],[.13,.20,.25,.28,.34,.38],14)
      ball('bone',0,y,zz+.08,.47,.44,.38,16)
    # Close inner ribs are deliberately visible in the tall phone crop.
    for j in range(t):
      yy=5.55+.57*j;xx=1.73+.16*j;zz=3.85+.35*t+.12*j
      for s in(-1,1):
        tube('bone',[(s*xx,yy,.09),(s*(xx+.06),yy,.95),(s*(xx+.12),yy-.12,2.07),(s*(xx-.03),yy-.10,3.17),(s*xx*.63,yy,zz-.48),(0,yy,zz)],[.12,.15,.18,.22,.24,.27],13);ball('boneedge',s*(xx+.10),yy-.1,2.02,.19,.20,.26,14)
      ball('bone',0,yy,zz,.31,.40,.28,14)
    q=[.85,1,1.18][t-1];z=[2.47,2.88,3.24][t-1];plinth();seat('bone','cloth',False)
    ball('bone',0,4.98,z,.97*q,.48*q,.72*q,24);tube('boneedge',[(0,4.79,z+.16*q),(0,4.39,z-.01*q),(0,4.06,z-.23*q),(0,3.97,z-.37*q)],[.46*q,.37*q,.265*q,.22*q],8)
    for j in range(4):leaf('bone',(0,4.78-j*.17,z+.32*q-j*.09*q),(0,4.62-j*.17,z+.55*q-j*.13*q),.095*q,.045)
    ball('socket',0,4.46,z-.54*q,.76*q,.14,.55*q,20);ball('bone',0,4.02,z-.34*q,.25*q,.20*q,.16*q,14)
    for s in(-1,1):
      plate('socket',s*.53*q,4.43,z+.11*q,.29*q,.15*q,.065,10,rot=s*.23);plate('rubyeye',s*.53*q,4.37,z+.08*q,.095*q,.045*q,.04,8,rot=s*.23);bent('boneedge',(s*.14*q,4.46,z+.35*q),(s*.50*q,4.24,z+.30*q),(s*.84*q,4.47,z+.15*q),.14*q,.10*q,12);plate('socket',s*.10*q,3.91,z-.36*q,.086*q,.041*q,.035,8,rot=s*.31)
      bent('bone',(s*.73*q,4.68,z-.04*q),(s*1.19*q,4.47,z-.65*q),(s*.80,4.08,1.20),.22*q,.15*q,12);bent('boneedge',(s*.80,4.13,1.20),(s*1.08*q,4.21,.96),(s*.65,3.78,.98),.14*q,.11*q,12)
      for j in range(3+t):
        x=s*(.32+.12*j)*q;yy=4.31+.035*j;zz=z-.44*q+.026*j;tube('boneedge',[(x,yy,zz),(x+s*.018,yy-.04,zz-.16*q),(x+s*.036,yy-.06,zz-(.32+.032*j)*q)],[.085*q,.065*q,.014],9)
      bent('bone',(s*.70*q,4.91,z+.43*q),(s*(1.10+.18*t),5.07,z+.57+.12*t),(s*(1.40+.18*t),4.98,z+.92+.15*t),.27*q,.026,14);bent('hornbone',(s*.81*q,5.18,z+.22*q),(s*(1.21+.13*t),5.54,z+.75),(s*(1.48+.17*t),5.63,z+1.00),.19*q,.02,13);bent('boneedge',(s*.88,4.18,.99),(s*1.04,3.92,1.40),(s*.84,3.77,1.75),.12*q,.018,10)
      lathe('hotiron',s*2.35,5.8,[(.22,0),(.14,.17),(.08,.64),(.26,.86)],12);flames(s*2.35,5.8,.88,.24)
    for j in range(4+t):leaf('hornbone',(0,5.04+j*.18,z+.63+.09*j),(0,5.14+j*.18,z+.94+.09*j),.14,.05)
    banners(6,t,ht)
def moon(t):
    W,ht=room_core(7,t,(.57,.62,.74),(.76,.79,.84),(.25,.34,.48),False);EXTRA['white']=noise((.44,.53,.69),(.83,.86,.93),.42,2.0,(1,1,1),.05);EXTRA['water']=mat_plain((.22,.35,.53),.11,.58,0,trans=.42);EXTRA['night']=mat_plain((.012,.032,.091),.91,0,.60);EXTRA['lunar']=noise((.22,.33,.50),(.79,.86,.99),.73,1.65,(1,1,1),.08);EXTRA['glow']=mat_plain((.67,.79,1),.20,0,1.8)
    box('night',(0,9.0,0),(2*W+4,.16,ht+4));yard(rect(W+.45,10,0,0),.045,'water');plinth(.34);seat('white','cloth',False)
    # Full luminous moon above the actual ruler, ringed by white marble arcades.
    z=2.88+.25*t;rr=.95+.18*t;plate('lunar',0,6.58,z,rr,rr,.08,64);light('AREA',(0,6.20,z),320,(.66,.85,1),1.25,(0,3.9,1.35));
    # Open silver-white crescent is the actual back of the existing seat. Its
    # centre aligns with the *projected* full moon, so the disc is visible through
    # the opening rather than hidden by a white slab. The crescent tapers at both
    # upward horns and is supported by two curved seat uprights.
    ys=4.65;zc=2.95+(z-2.95)*(ys+7.8)/(6.58+7.8);pr=rr*(ys+7.8)/(6.58+7.8);inner=pr+.12;N=64
    V=[];F=[];a0=math.radians(-207);a1=math.radians(27)
    for i in range(N+1):
      u=i/N;a=a0+(a1-a0)*u;w=.016+(.27+.025*t)*(math.sin(PI*u)**.72);dep=.025+.105*(math.sin(PI*u)**.58)
      for r,yy in ((inner,ys-dep),(inner+w,ys-dep),(inner+w,ys+dep),(inner,ys+dep)):
        V.append((r*math.cos(a),yy,zc+r*math.sin(a)))
    for i in range(N):F.extend((4*i+j,4*(i+1)+j,4*(i+1)+(j+1)%4,4*i+(j+1)%4) for j in range(4))
    F.extend([(0,3,2,1),(4*N,4*N+1,4*N+2,4*N+3)]);add('white',V,F)
    # A slender silver luminous rim, leaving the aperture clear.
    for side in (-1,1):
      pts=[];rs=[]
      for j in range(28):
        u=.035+j*.93/27;a=a0+(a1-a0)*(u if side<0 else 1-u);dep=.025+.105*(math.sin(PI*u)**.58);r=inner+.026
        pts.append((r*math.cos(a),ys-dep-.008,zc+r*math.sin(a)));rs.append(.013+.005*math.sin(PI*u))
      tube('glow',pts,rs,8)
    for side in (-1,1):
      end=(side*.67,ys,zc-math.sqrt(max(.1,(inner+.18)**2-.67**2)));bent('white',(side*.73,4.61,.80),(side*1.05,ys-.04,1.40+.09*t),end,.105,.096,16)
    for j in range(2+t):
      r1=rr+.08+j*.10;pts=[(r1*math.cos(a),6.45-j*.02,z+r1*math.sin(a)) for a in np.linspace(0,2*PI,80)];tube('white' if j%2 else 'glow',pts,[.033]*len(pts),9)
    for s in(-1,1):
      for j in range(t+1):
        x=s*(1.87+.61*j);y=5.95+.42*j;lathe('white',x,y,[(.26,0),(.24,.12),(.19,.20),(.16,ht-.58),(.27,ht-.35),(.29,ht-.22)],22);beam('white',(x,y,ht-.22),(0,y,ht+.12),.16)
        if j==0:banner_safe(7,x,y-.12,ht*.80,.81,1.23)
      lathe('white',s*1.61,4.66,[(.27,0),(.19,.14),(.10,.27),(.20,.86),(.26,.95)],22);ball('glow',s*1.61,4.66,1.10,.15,.15,.15,20)
    for j in range(2+t):band('white',0,4.18,1.62+.20*j,.037,.017,.035,80)
    light('AREA',(0,-2,2.9),250,(.69,.80,1),4,(0,4,1.2))
ROOMS={1:crimson,2:raven,4:thorn,5:sun,6:dragon,7:moon}
if __name__=='__main__':
    a=sys.argv.index('--');h=int(sys.argv.pop(a+1));main(h,ROOMS[h],lambda:lighting(h))

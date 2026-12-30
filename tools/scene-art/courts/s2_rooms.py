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
    # Rearing iron war-horse, real equine head/muzzle, mane, articulated hooves around the saddle.
    q=[.82,1.02,1.15][t-1];z=2.34+.27*t;y=4.95
    ball('charger',0,y,z-.68*q,.54*q,.34*q,.85*q,24)
    bent('charger',(0,y,z-.50*q),(.34*q,y,z+.12*q),(.51*q,y-.12,z+.57*q),.39*q,.24*q,20)
    ball('charger',.49*q,y-.19,z+.60*q,.29*q,.30*q,.40*q,22,rot=-.24)
    ball('charger',.72*q,y-.26,z+.32*q,.34*q,.23*q,.21*q,18,rot=-.35)
    ball('black',.93*q,y-.38,z+.30*q,.09*q,.045*q,.058*q,12);ball('gold',.67*q,y-.43,z+.65*q,.068*q,.035,.065*q,12)
    for j in range(9):
      x=.14*q+.03*j*q;zz=z-.03*q+j*.11*q;leaf('charger',(x,y+.07,zz),(x-.29*q,y+.17,zz+.26*q),.11*q,.05)
    for side in(-1,1):
      shard('charger',.46*q+side*.12*q,y-.08,z+.88*q,.38*q,.11*q,side*.04,0,6)
      for shift in(-.10,.12):
        x=side*.37*q;z0=z-.55*q+shift
        bent('charger',(x,y,z0),(side*.88*q,y-.23,z0+.24*q),(side*.89*q,y-.66,z0+.52*q),.14*q,.095*q,10);ball('charger',side*.89*q,y-.66,z0+.50*q,.15*q,.16*q,.10*q,12)
      bent('charger',(side*.28*q,y,z-.82*q),(side*.70*q,y+.06,1.1),(side*.64*q,y-.12,.42),.20*q,.09*q,10);ball('charger',side*.64*q,y-.15,.43,.16*q,.18*q,.12*q,12)
    plate('leather',0,4.5,1.58,.75,.35,.12,22);plate('gold',0,4.43,1.67,.09,.11,.08,12)
    bent('charger',(-.17,y+.10,z-.95),(-.87,y+.12,z-.94),(-1.06,y+.06,.75),.10,.025,13)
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
    box('night',(0,9.0,0),(2*W+4,.16,ht+4));yard(rect(W+.45,10,0,0),.045,'water');plinth(.34);seat('white','cloth',True)
    # Full luminous moon above the actual ruler, ringed by white marble arcades.
    z=2.88+.25*t;rr=.95+.18*t;plate('lunar',0,6.58,z,rr,rr,.08,64);light('AREA',(0,6.20,z),320,(.66,.85,1),1.25,(0,3.9,1.35));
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

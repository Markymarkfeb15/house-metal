import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from scene_kit import *
PCT=int(sys.argv[1]);SPP=int(sys.argv[2]);tint(0,2.4);r=np.random.default_rng(8)
def turf(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=10;L.new(t.outputs['Object'],n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');e=q.color_ramp.elements;c=TC[name];e[0].position=.35;e[0].color=(*c[0],1);e[1].position=.68;e[1].color=(*c[1],1);L.new(n.outputs['Fac'],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=1;return m
TC={'turf':((.06,.11,.025),(.15,.22,.06)),'dust':((.22,.15,.08),(.42,.31,.18))};EXTRA['turf']=turf;EXTRA['dust']=turf
for n,c in(('cr',(.55,.03,.035)),('cw',(.86,.82,.74)),('cg',(.86,.52,.08)),('cb',(.05,.12,.42)),('cn',(.05,.30,.12))):EXTRA[n]=mat_plain(c,.85)
yard(rect(60,60,0,30),0,'turf');box('dust',(0,8,0),(9.4,44,.02))
# the tilt: a striped barrier running away from us
for k in range(26):
    y=-6+k*1.2;box('cloth' if k%2 else 'cw',(0,y,.25),(.10,1.2,1.0));box('timber',(0,y-.6,0),(.16,.16,1.45))
box('gild',(0,9,1.25),(.16,31,.08))
# stands on both sides, three rows, striped awnings
def awn(s,y0,y1,x0,x1,z0,z1):
    n=int((y1-y0)/.9)
    for k in range(n):
        a=y0+k*(y1-y0)/n;b=y0+(k+1)*(y1-y0)/n;m='cloth' if k%2 else 'cw';add(m,[(s*x0,a,z0),(s*x0,b,z0),(s*x1,b,z1),(s*x1,a,z1)],[(0,1,2,3)]);add(m,[(s*x0,a,z0),(s*x0,b,z0),(s*x0,b,z0-.35),(s*x0,(a+b)/2,z0-.62),(s*x0,a,z0-.35)],[(0,1,2,3,4)])
SE=[]
for s in(-1,1):
    for k in range(4):box('plank',(s*(5.5+k*.95),11,0),(.95,26,.7+k*.62))
    box('timber',(s*4.95,11,0),(.12,26,1.15));
    for y in range(-2,25,4):lathe('timber',s*5.05,y,[(.10,0),(.09,5.0)],8);lathe('timber',s*9.2,y,[(.10,0),(.09,6.6)],8);lathe('gild',s*5.05,y,[(.14,5.0),(.02,5.5)],8)
    awn(s,-2,24,4.75,9.4,5.0,6.7)
    for k in range(13):box(['cloth','cr','cg','cb','cn'][k%5],(s*4.88,-1+k*2,.35),(.05,1.5,.72))
    for k in range(4):
        for y in np.arange(-1.6,23.6,.72):
            if r.random()<.90:SE.append((s,s*(5.45+k*.95),y+r.uniform(-.12,.12),.7+k*.62))
# royal box at the far end, castle behind
box('timber',(0,25.5,0),(7,3,2.2));box('cloth',(0,23.95,.8),(7,.08,1.4));
for s in(-1,1):
    for q in(24.1,26.8):lathe('gild',s*3.3,q,[(.12,2.2),(.10,6.0)],8)
pyramid(0,25.5,7,3,6.0,3.0,.4,mat='cloth',eave='gild')
bigbanner(0,0,23.9,6.0,1.8,2.2)
for i,c in enumerate(['cr','cg','cb','cn','cloth','cw','cr','cg','cloth','cb']):
    for s in(-1,1):
        y=-1+i*2.8;h=9.6;lathe('timber',s*9.6,y,[(.07,0),(.05,h)],6);V=[]
        for k in range(9):t=k/8;V+=[(s*9.6+t*1.9,y+.18*math.sin(t*6+i),h-.05-.9*(1-t)*.9-.15*t-.25),(s*9.6+t*1.9,y+.18*math.sin(t*6+i),h-.05-.12*t)]
        add(c,V,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(8)])
# bunting across the lists
for y in(9,):
    for k in range(24):
        a=k/24;b=(k+1)/24;x0,x1=-5+10*a,-5+10*b;z=lambda t:6.6-1.3*math.sin(PI*t);add(['cr','cw','cloth','cg','cb'][k%5],[(x0,y,z(a)),(x1-.05,y,z(b)),((x0+x1)/2,y,(z(a)+z(b))/2-.55)],[(0,1,2)])
def lance(x,y,z,dx,dy,dz,L_,c):
    # a long striped lance from the hand toward (dx,dy,dz)
    d=Vector((dx,dy,dz)).normalized();s=d.cross(Vector((0,0,1))).normalized();u=s.cross(d);p=Vector((x,y,z))-d*.9;n=10;S=26
    for j in range(S):
        t0=j/S;t1=(j+1)/S;rr=lambda t:(.045+.02*math.sin(min(1,t*4)*PI)) if t<.2 else .052*(1-.62*t);V=[]
        for t in(t0,t1):q=p+d*L_*t;V+=[tuple(q+s*rr(t)*math.cos(2*PI*i/n+j*0)+u*rr(t)*math.sin(2*PI*i/n)) for i in range(n)]
        add(c if j%2 else 'cw',V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    q=p+d*1.1;V=[]
    for t,rad in((0,.05),(.05,.2),(.16,.17),(.36,.05)):V+=[tuple(q+d*t+s*rad*math.cos(2*PI*i/14)+u*rad*math.sin(2*PI*i/14)) for i in range(14)]
    add('silver',V,[(j*14+i,j*14+(i+1)%14,j*14+14+(i+1)%14,j*14+14+i) for j in range(3) for i in range(14)]);e=p+d*L_
    ball('silver',*e,.07)
    return e
LANCES=eval(open(C+'lances.txt').read()) if False else [((-1.57,1.45,2.30),(.50,-1,-.05),4.6,'cloth'),((1.57,-.3,2.36),(-.50,1,-.04),4.6,'cr')]
for p,d,l,c in LANCES:lance(*p,*d,l,c)
# splinters and dust
for k in range(60):
    q=np.array([.1,.6,2.2])+r.normal(0,.42,3);a=r.uniform(0,6.3);box('cw' if k%2 else 'timber',tuple(q),(r.uniform(.05,.32),.03,.03),a)
K.build(0)
def dustball(x,y,z,s):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,location=(x,y,z));o=bpy.context.object;o.scale=(s,s*1.3,s*.6);m=bpy.data.materials.get('dv')
    if not m:
        m=bpy.data.materials.new('dv');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.remove(N['Principled BSDF']);v=N.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(.8,.65,.46,1);t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=4;L.new(t.outputs['Object'],n.inputs['Vector']);le=N.new('ShaderNodeVectorMath');le.operation='LENGTH';L.new(t.outputs['Object'],le.inputs[0]);a=N.new('ShaderNodeMath');a.operation='SUBTRACT';a.inputs[0].default_value=1;L.new(le.outputs['Value'],a.inputs[1]);b=N.new('ShaderNodeMath');b.operation='MULTIPLY_ADD';L.new(n.outputs['Fac'],b.inputs[0]);b.inputs[1].default_value=2.4;b.inputs[2].default_value=-1.05;c=N.new('ShaderNodeMath');c.operation='MULTIPLY';c.use_clamp=False;L.new(a.outputs[0],c.inputs[0]);L.new(b.outputs[0],c.inputs[1]);g=N.new('ShaderNodeMath');g.operation='MAXIMUM';g.inputs[1].default_value=0;L.new(c.outputs[0],g.inputs[0]);h=N.new('ShaderNodeMath');h.operation='MULTIPLY';h.inputs[1].default_value=2.4;L.new(g.outputs[0],h.inputs[0]);L.new(h.outputs[0],v.inputs['Density']);L.new(v.outputs[0],[q for q in N if q.type=='OUTPUT_MATERIAL'][0].inputs['Volume'])
    o.data.materials.append(m)
for x,y in((-1.7,4.9),(-1.1,5.8),(-2.0,4.0),(1.5,-3.6),(1.0,-4.2),(2.0,-3.0)):dustball(x,y,.45,1.2)

for n_,x,y,a,c in(('joust-a',-1.2,2.3,6,(.24,.05,.5)),('joust-b',1.2,-1.2,186,(.6,.03,.03))):
    e_=fig(n_,x,y,0,a,1.15);bpy.context.view_layer.update();P=[o.matrix_world@Vector(v) for o in e_.children for v in o.bound_box if 'elmet' in o.name];t=max(P,key=lambda p:p.z);cxp=sum(p.x for p in P)/len(P);cyp=sum(p.y for p in P)/len(P);m=mat_plain(c,.9)('plume')
    for k in range(9):
        u=k/8;bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,location=(cxp+math.sin(math.radians(a))*-.0,cyp+(.42*u*(1 if a<90 else -1)),t.z+.10+.30*math.sin(u*PI*.8)-.10*u));o=bpy.context.object;q=.16*(1-.55*u);o.scale=(q*.7,q,q);o.data.materials.append(m)

# the crowd: a few figures, many times
src=[fig('folk%d'%i,0,-60,0,0) for i in range(6)]
for s,x,y,z in SE:
    e=src[r.integers(6)];g=bpy.data.objects.new('seat',None);bpy.context.collection.objects.link(g);g.location=(x,y,z-.35);g.rotation_euler=(0,0,math.radians(-90*s+r.uniform(-25,25)) if s>0 else math.radians(90+r.uniform(-25,25)));k=r.uniform(.86,1.0);g.scale=(k,k,k)
    for c in e.children:o=bpy.data.objects.new('p',c.data);o.matrix_local=c.matrix_local;bpy.context.collection.objects.link(o);o.parent=g
fig('mark-sit',0,24.9,2.2,0,1.25);fig('hannah-stand',-1.6,25,2.2,8,1.15);fig('vorrak',1.9,25.2,2.2,-8,1.05)
s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;b=N['Background'];t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=10;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,2.6);L.new(t.outputs['Generated'],mp.inputs['Vector']);L.new(mp.outputs[0],n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].position=.46;e[0].color=(.16,.36,.74,1);e[1].position=.66;e[1].color=(.95,.95,.97,1);L.new(n.outputs['Fac'],q.inputs[0]);L.new(q.outputs[0],b.inputs[0]);b.inputs[1].default_value=.9
light('SUN',(0,0,0),4.6,(1,.90,.74),.02,(.55,.62,-.60))
shoot(C+'joust.png',(-.75,-11.2,6.0),(.22,2.2,1.75),44,spp=SPP,expo=.1,pct=PCT)

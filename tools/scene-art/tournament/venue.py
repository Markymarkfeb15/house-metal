"""Three native list venues. Ground and stands are separate stills; metadata projects the
real lanes, flag panels, bunting and royal box into the same picture for the scene.
blender -b -t 3 --python venue.py -- <tier> <ground|stands> <out-folder> [samples]
"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# File name uses hyphen for the kit; its source is imported only here.
import importlib.util
spec=importlib.util.spec_from_file_location('joustkit',os.path.join(os.path.dirname(__file__),'render-kit.py'));kit=importlib.util.module_from_spec(spec);spec.loader.exec_module(kit)
globals().update({k:v for k,v in vars(kit).items() if not k.startswith('_')})
a=sys.argv[sys.argv.index('--')+1:];tier=int(a[0]);part=a[1];out=a[2];spp=int(a[3]) if len(a)>3 else 16
S=900,1200;CAM=(0,-9.7,5.3);TARGET=(0,7.2,1.5);FOV=49
r=np.random.default_rng(87+tier)
def soil(name,c1,c2,scale):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.92;t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=3;L.new(t.outputs['Object'],n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].color=(*c1,1);e[1].color=(*c2,1);L.new(n.outputs['Fac'],q.inputs[0]);L.new(q.outputs[0],b.inputs['Base Color']);return m
EXTRA['green']=lambda n:soil(n,(.10,.17,.045),(.27,.35,.10),1.8)
EXTRA['dirt']=lambda n:soil(n,(.24,.16,.09),(.50,.36,.22),2.5)
EXTRA['tread']=lambda n:soil(n,(.18,.13,.07),(.32,.24,.13),3.5)
EXTRA['canvas']=mat_plain((.74,.66,.50),.85)
EXTRA['darkwood']=mat_plain((.15,.079,.035),.77)
EXTRA['rope']=mat_plain((.53,.38,.18),.95)
EXTRA['cream']=mat_plain((.83,.76,.57),.8)
EXTRA['golden']=mat_plain((.64,.29,.04),.36,.45)
H.STYLE['wood']=(.38,.23,.10);H.STYLE['timber']=(.23,.11,.045);H.STYLE['cloth']=(.39,.31,.24)
flags=[];bunts=[];seats=[]
def pennant(x0,y0,z0,x1,y1,z1):
    bunts.append([(x0,y0,z0),(x1,y1,z1),((x0+x1)*.5,(y0+y1)*.5,min(z0,z1)-.5)])
def steps(s,x,y,length=2.0):
    for i in range(3):box('wood',(s*x,y+i*.27,0),(.95,length*.25,.12+i*.13))
if part=='ground':
    yard(rect(80,80,0,30),0,'green');box('dirt',(0,7,.006),(7.2,35,.019))
    for s in(-1,1):
        for x in(1.0,1.65,2.15):box('tread',(x*s,7,.026),(.08,34,.006))
        for k in range(28):
            x=s*(2.9+r.uniform(-.15,.35));y=r.uniform(-8,22);ball('stone',x,y,.028,r.uniform(.025,.06),.045,.023,6)
    count=24
    for k in range(count):
        y=-7.9+k*1.15
        box('wood',(0,y,0),(.13,.13,[.71,.9,1.1][tier-1]))
        if tier==1:
            beam('rope',(0,y,.55),(0,y+1.15,.55),.043);beam('rope',(0,y,.26),(0,y+1.15,.26),.032)
        else:
            box('wood',(0,y+.575,.30),(.14,1.15,[.42,.59][tier-2]));box('cream',(0,y+.575,.72 if tier==2 else .89),(.18,1.15,.10));ball('golden',0,y,.90 if tier==2 else 1.08,.075)
elif part=='stands':
    # Low benches at the humble level, proper open timber bleachers at II, roofed four-row stands at III.
    L=[12,18,24][tier-1];Y=[6.5,7.0,8.0][tier-1];n=[1,3,4][tier-1];xbase=4.1
    for s in(-1,1):
        for i in range(n):
            x=s*(xbase+i*.82);z=.32+i*.55
            box('wood',(x,Y,0),(.82,L,z));box('darkwood',(x,Y,z),(.89,L,.10))
            for y in np.arange(Y-L/2+.4,Y+L/2,.95):
                if tier==1 and r.random()<.48:continue
                if tier==2 and r.random()<.10:continue
                seats.append((s,x,float(y+r.uniform(-.09,.09)),z+.10))
        # fence rails; stronger growth is visible from the phone
        for y in np.arange(Y-L/2,Y+L/2+.2,1.8):
            box('wood',(s*(xbase-.48),float(y),0),(.12,.12,.92 if tier>1 else .68))
            if tier>1:ball('golden',s*(xbase-.48),float(y),.92,.07)
        beam('rope' if tier==1 else 'wood',(s*(xbase-.48),Y-L/2,.70),(s*(xbase-.48),Y+L/2,.70),.045 if tier==1 else .13)
        if tier>1:
            for k in range(int(L/1.8)):
                y=Y-L/2+k*1.8+.08;x=s*(xbase-.55)
                flags.append([(x,y,.68),(x,y+1.60,.68),(x,y+1.60,.18),(x,y,.18)])
            for y in np.arange(Y-L/2+.4,Y+L/2,4.0):
                beam('darkwood',(s*(xbase+n*.82),float(y),0),(s*(xbase+n*.82),float(y),n*.55+.66),.25)
        if tier==3:
            for y in np.arange(Y-L/2,Y+L/2+.01,3.0):
                beam('wood',(s*(xbase-.17),float(y),0),(s*(xbase-.17),float(y),4.6),.18);beam('wood',(s*(xbase+n*.82+.33),float(y),0),(s*(xbase+n*.82+.33),float(y),5.95),.18)
                ball('golden',s*(xbase-.17),float(y),4.65,.10)
            # neutral striped tent canvas; actual participant colors are supplied by the overlaid buntings/crests.
            for k in range(32):
                a=Y-L/2+L*k/32;b=Y-L/2+L*(k+1)/32
                P=[(s*(xbase-.4),a,4.54),(s*(xbase-.4),b,4.54),(s*(xbase+n*.82+.45),b,6.00),(s*(xbase+n*.82+.45),a,6.00)]
                add('canvas' if k%2 else 'cream',P,[(0,1,2,3)]);add('canvas' if k%2 else 'cream',[P[0],P[1],(P[1][0],b,4.18),(P[0][0],(a+b)/2,3.97),(P[0][0],a,4.18)],[(0,1,2,3,4)])
    # Centered royal box: a seat and small canopy, then platform and banners, then grand box with gilded finials.
    zy=[.58,1.15,1.85][tier-1];w=[3.3,4.7,6.6][tier-1];top=zy+[2.0,2.6,3.25][tier-1];yy=17.8
    box('wood',(0,yy,0),(w,2.55,zy));box('canvas',(0,yy-1.32,zy*.40),(w-.18,.065,max(.25,zy*.45)))
    for s in(-1,1):
        for v in(-1.11,1.11):
            x=s*(w*.5-.22);y=yy+v
            beam('wood',(x,y,zy),(x,y,top),.14+.04*tier)
            ball('golden',x,y,top,.10+.025*tier)
        # small ceremonial seats from the player's actual style, no invented named figures.
        box('darkwood',(s*w*.26,yy+.24,zy),(1.0,.65,.42));box('wood',(s*w*.26,yy+.58,zy+.37),(1.04,.16,.63))
    pyramid(0,yy,w,2.6,top,.72+.32*tier,.18+.12*tier,mat='canvas',eave='golden')
    # Behind the far seats, a central back rail and banner field reserved for host crest.
    box('wood',(0,yy+1.1,zy),(w-.35,.14,.80))
    for s in(-1,1):
        for y in [5.7,13.5][:2 if tier==3 else 1]:
            beam('wood',(s*3.7,y,0),(s*3.7,y,4.4 if tier>1 else 3.3),.10)
    if tier>1: # overhead participant bunting arcs as an actual projected polygon series
        for y in [6.0,13.6] if tier==3 else [10.0]:
            zz=4.5
            for k in range(12):
                a=k/12;b=(k+1)/12;x0=-3.8+7.6*a;x1=-3.8+7.6*b
                z=lambda f:zz-.66*math.sin(PI*f)
                beam('rope',(x0,y,z(a)),(x1,y,z(b)),.027);pennant(x0,y,z(a),x1-.04,y,z(b))
    else:
        # small fair flags along each side at the humble level.
        for s in(-1,1):
            for y in [5,10,15]:pennant(s*3.72,y,1.8,s*3.72,y+.55,1.8)
else:raise ValueError(part)
K.build(0)
if part=='stands':
    # The living crowd is the native game folk, instanced rather than generated faces.
    src=[fig('folk'+str(i),0,-100,0) for i in range(6)];bpy.context.view_layer.update()
    for s,x,y,z in seats:
        e=src[r.integers(len(src))];g=bpy.data.objects.new('seat',None);bpy.context.collection.objects.link(g);g.location=(x,y,z);g.rotation_euler=(0,0,math.radians(-90*s+r.uniform(-18,18)));k=r.uniform(.81,.94);g.scale=(k,k,k)
        for c in e.children_recursive:
            if c.type!='MESH':continue
            o=bpy.data.objects.new('spectator',c.data);o.matrix_local=e.matrix_world.inverted()@c.matrix_world;bpy.context.collection.objects.link(o);o.parent=g
    for e in src:clear(e)
    # Catcher yields only cast shadows under transparent stands; ground itself remains a separate image.
    bpy.ops.mesh.primitive_plane_add(size=120);bpy.context.object.is_shadow_catcher=True
sunlight();s,o=cam_setup('Lists',CAM,TARGET,S,fov=FOV)
if part=='stands':
    xy=lambda p:show(s,o,p)
    ys=[-4,-2,0,2.5,5,9,14]
    meta=dict(flags=[[xy(p) for p in v] for v in flags],bunting=[[xy(p) for p in v] for v in bunts],lanes=[[dict(y=y,p=xy((sign*1.53,y,0)),ppm=span(s,o,(sign*1.53,y,0))) for y in ys] for sign in (-1,1)],crest=xy((0,17.8-1.39,zy*.65)),crestWidth=round(abs(xy((.7,16.4,zy*.65))[0]-xy((-.7,16.4,zy*.65))[0]),4),castle=xy((0,23,0)))
    with open(f'{out}/venue-{tier}.json','w') as f:json.dump(meta,f)
fast_render(f'{out}/lists-{part}-{tier}.png',spp,part=='stands')

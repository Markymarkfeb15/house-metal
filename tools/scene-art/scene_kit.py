# The kit for House Metal's painted rooms and scenes (throne room, courts, crowning, tournament): it builds on the castles' kit
# (tools/campaign-art/house_kit.py), so stone, wood and cloth look the same everywhere. Run with a Python that has bpy, numpy and pillow.
# x right, y away from the camera, z up, one unit is about a meter. Figures come from pose-figures.mjs, which writes plain .glb files into WORK.
import sys,os,math,bpy,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));WORK=os.environ.get('SCENE_WORK',os.path.join(HERE,'work'))
sys.path.insert(0,os.path.join(HERE,'../campaign-art'))
from house_kit import *
import house_kit as H, cliff_kit as K
from mathutils import Vector
C=WORK+'/'
def lin(h):
    h=h.lstrip('#');f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4);return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))
HOUSE=dict(zip(range(16),['#64457e','#ad443e','#792a40','#288b91','#4e8a3e','#b78825','#a34b79','#686caa','#9a603b','#68747b','#416b47','#611d31','#b95a20','#4a6378','#6e7034','#234936']))
bpy.ops.wm.read_factory_settings(use_empty=True)
def tint(h,k=2.2):
    c=lin(HOUSE[h]) if isinstance(h,int) else lin(h);H.STYLE['cloth']=tuple(v*k for v in c);H.STYLE['roof']=tuple(v*k for v in c)
_old=H.material
EXTRA={}
def material(name,snow):
    if name in EXTRA:return EXTRA[name](name)
    return _old(name,snow)
K.material=material
def mat_plain(c,rough=.6,metal=0,em=0,noise=0,trans=0):
    def f(name):
        m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
        if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
        if trans:b.inputs['Transmission Weight'].default_value=trans
        return m
    return f
def mat_tile(c1=(.17,.16,.18),c2=(.10,.095,.11),size=1.25,rough=.18):
    def f(name):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];t=N.new('ShaderNodeTexCoord');br=N.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=size;br.inputs['Row Height'].default_value=size;br.inputs['Mortar Size'].default_value=.02;br.inputs['Color1'].default_value=(*c1,1);br.inputs['Color2'].default_value=(*c2,1);br.inputs['Mortar'].default_value=(.03,.03,.03,1);L.new(t.outputs['Object'],br.inputs['Vector']);L.new(br.outputs['Color'],b.inputs['Base Color'])
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=6;L.new(t.outputs['Object'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough;r.inputs['To Max'].default_value=rough+.35;L.new(n.outputs['Fac'],r.inputs['Value']);L.new(r.outputs[0],b.inputs['Roughness']);bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.3;bu.inputs['Distance'].default_value=.02;bu.invert=True;L.new(br.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
    return f
EXTRA['tile']=mat_tile()
EXTRA['ember']=mat_plain((1,.22,.03),.6,0,2.2)
EXTRA['paper']=mat_plain((.72,.60,.40),.9)
EXTRA['pane']=mat_plain((.62,.75,1),.5,0,3.2)
EXTRA['panewarm']=mat_plain((1,.70,.36),.5,0,3.0)
def picplane(path,x,y,z,w,h,n=(0,-1,0),up=(0,0,1),em=0,alpha=True,rough=.8,name='pic',wave=0):
    n=Vector(n).normalized();up=Vector(up);up=(up-n*up.dot(n)).normalized();s=up.cross(n);c=Vector((x,y,z));k=14 if wave else 1;V=[];F=[];U=[]
    for i in range(k+1):
        t=i/k;d=n*(wave*math.sin(t*9))
        for u in(-.5,.5):V.append(tuple(c+s*w*u+up*h*(.5-t)+d));U.append((u+.5,1-t))
    for i in range(k):F.append((2*i+2,2*i+3,2*i+1,2*i))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);uv=me.uv_layers.new();j=0
    for f in F:
        for i in f:uv.data[j].uv=U[i];j+=1
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];q=N.new('ShaderNodeTexImage');q.image=bpy.data.images.load(path,check_existing=True);L.new(q.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if alpha:L.new(q.outputs['Alpha'],b.inputs['Alpha'])
    if em:L.new(q.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    me.materials.append(m);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return o
def crest(h,x,y,z,w,n=(0,-1,0),up=(0,0,1),k='e',em=0,wave=0):
    im=bpy.data.images.load(C+'crests/%d-%s.png'%(h,k),check_existing=True);return picplane(C+'crests/%d-%s.png'%(h,k),x,y,z,w,w*im.size[1]/im.size[0],n,up,em,wave=wave)
def bigbanner(h,x,y,z,w,l,ang=-PI/2,crestk=.72):
    # a hanging house banner with its crest; z is the top
    banner(x,y,z,w,l,ang,.12);g=K.M['gold'];n=len(g[0])
    # leave out the kit's little gold diamond: the 4 corners added just before the 8 of the rail
    for i in range(n-12,n-8):g[0][i]=g[0][n-12]
    # leave out the kit's little gold diamond
    ox,oy=math.cos(ang),math.sin(ang);crest(h,x+ox*.30,y+oy*.30,z-l*.47,w*crestk,(ox,oy,0),k='s')
FIRE=[]
def flames(x,y,z,s=1):FIRE.append((x,y,z,s))
def flame_mat():
    m=bpy.data.materials.new('flame');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.remove(N['Principled BSDF']);o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0];t=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(t.outputs['Generated'],s.inputs[0]);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(1,.80,.36,1);e[1].position=1;e[1].color=(.85,.06,.005,1);q=e.new(.42);q.color=(1,.42,.05,1);L.new(s.outputs['Z'],r.inputs[0]);em=N.new('ShaderNodeEmission');L.new(r.outputs[0],em.inputs[0]);em.inputs[1].default_value=3.2
    tr=N.new('ShaderNodeBsdfTransparent');lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;a=N.new('ShaderNodeMapRange');a.inputs['From Min'].default_value=.25;a.inputs['From Max'].default_value=.95;a.inputs['To Min'].default_value=.12;a.inputs['To Max'].default_value=1;L.new(lw.outputs['Facing'],a.inputs['Value']);mx=N.new('ShaderNodeMixShader');L.new(a.outputs[0],mx.inputs[0]);L.new(em.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs['Surface']);return m
def fires():
    m=flame_mat();r=np.random.default_rng(9)
    for x,y,z,s in FIRE:
        for k in range(6):
            a=r.uniform(0,6.3);d=0 if k==0 else r.uniform(.25,.5)*s;h=s*(2.1 if k==0 else r.uniform(.9,1.6));w=s*(.42 if k==0 else r.uniform(.2,.3));n=12;V=[];F=[];px,py=r.uniform(0,6),r.uniform(0,6);J=14
            for j in range(J+1):
                t=j/J;q=w*math.sin(PI*min(1,t*1.0+.12)**.62)*(1-t*.25) if t<1 else .001;q=max(.001,w*(math.sin(PI*t**.55)**1.0)+ (0.25*w*(1-t)));bx=.16*s*t*math.sin(px+t*5);by=.16*s*t*math.sin(py+t*5)
                for i in range(n):b=2*PI*i/n;V.append((x+d*math.cos(a)+bx+q*math.cos(b),y+d*math.sin(a)+by+q*math.sin(b),z+h*t))
            for j in range(J):
                for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
            me=bpy.data.meshes.new('flame');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(m);o=bpy.data.objects.new('flame',me);bpy.context.collection.objects.link(o);o.visible_shadow=False
def fig(name,x,y,z=0,rot=0,s=1):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=C+'figures/%s.glb'%name);new=[o for o in bpy.data.objects if o not in a];e=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(rot));e.scale=(s,s,s);return e
def light(kind,p,w,c=(1,.62,.30),size=.35,to=None,spot=50,blend=.6):
    l=bpy.data.lights.new('l',kind);l.energy=w;l.color=c;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p
    if kind=='AREA':l.size=size
    elif kind=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=math.radians(spot);l.spot_blend=blend
    if to is not None:o.rotation_euler=(Vector(p)-Vector(to)).to_track_quat('Z','Y').to_euler()
    return o
def world(c=(.02,.025,.05),k=1):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k
def fog(lo,hi,d=.02,c=(1,.9,.8),aniso=.4):
    bpy.ops.mesh.primitive_cube_add(location=[(a+b)/2 for a,b in zip(lo,hi)]);o=bpy.context.object;o.scale=[(b-a)/2 for a,b in zip(lo,hi)];m=bpy.data.materials.new('fog');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.remove(N['Principled BSDF']);v=N.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=d;v.inputs['Color'].default_value=(*c,1);v.inputs['Anisotropy'].default_value=aniso;L.new(v.outputs[0],[q for q in N if q.type=='OUTPUT_MATERIAL'][0].inputs['Volume']);o.data.materials.append(m)
def shoot(out,cam,to,fov,W=860,Hh=1746,spp=96,expo=0,look='AgX - Medium High Contrast',shift=0,pct=100,ortho=0):
    fires();s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.max_bounces=6;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.sample_clamp_indirect=4;s.cycles.volume_bounces=0
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look=look
    except Exception as e:print(e)
    s.view_settings.exposure=expo;s.render.resolution_x=W;s.render.resolution_y=Hh;s.render.resolution_percentage=pct;c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.angle=math.radians(fov);c.clip_end=2000;c.shift_y=shift;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=cam;o.rotation_euler=(Vector(cam)-Vector(to)).to_track_quat('Z','Y').to_euler();s.camera=o
    s.render.image_settings.file_format='PNG';s.render.filepath=out;bpy.ops.render.render(write_still=True);print('DONE',out)

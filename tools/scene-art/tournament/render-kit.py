# Offline native tournament image utilities. Shared game scene/house kit remains untouched.
import os,sys,math,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scene_kit import *
from bpy_extras.object_utils import world_to_camera_view
def beam(mat,a,b,w,d=None):
    a,b=Vector(a),Vector(b);v=b-a;d=d or w;X=v.cross(Vector((0,0,1)))
    if X.length<.01:X=v.cross(Vector((0,1,0)))
    X.normalize();Y=v.cross(X).normalized();P=[tuple(p+X*x*w*.5+Y*y*d*.5) for p in(a,b) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,P,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
def cam_setup(name,pos,target,size,ortho=None,fov=46):
    s=bpy.context.scene;c=bpy.data.cameras.new(name);c.sensor_fit='VERTICAL';c.clip_end=400
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    else:c.angle=math.radians(fov)
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(pos)-Vector(target)).to_track_quat('Z','Y').to_euler();s.camera=o
    s.render.resolution_x,s.render.resolution_y=size;s.render.resolution_percentage=100;bpy.context.view_layer.update();return s,o
def show(s,o,v):
    q=world_to_camera_view(s,o,Vector(v));return [round(q.x,5),round(1-q.y,5)]
def span(s,o,v):
    p=show(s,o,v);q=show(s,o,(v[0],v[1],v[2]+1));return round(p[1]-q[1],5)
def sky():
    world((.17,.32,.57),.75)
    N=bpy.context.scene.world.node_tree.nodes;L=bpy.context.scene.world.node_tree.links;b=N['Background'];t=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=-.65;m.inputs['From Max'].default_value=.2;L.new(t.outputs['Normal'],s.inputs[0]);L.new(s.outputs['Z'],m.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.05,.16,.40,1);r.color_ramp.elements[1].color=(.53,.67,.84,1);L.new(m.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs[0])
def sunlight():
    sky();light('SUN',(0,0,0),2.8,(1,.91,.77),.12,(.55,.62,-.60));light('AREA',(0,-7,7),280,(.84,.91,1),6,(0,1,1))
def fast_render(out,spp=16,alpha=True):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.max_bounces=4;s.cycles.sample_clamp_indirect=3;s.cycles.volume_bounces=0
    s.cycles.use_denoising=False # compatible with system Blender without the optional OIDN library
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.15
    s.render.film_transparent=alpha;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.filepath=out;bpy.ops.render.render(write_still=True);print('DONE',out,flush=True)
def clear(o):
    if not o:return
    for m in list(o.children_recursive):bpy.data.objects.remove(m,do_unlink=True)
    bpy.data.objects.remove(o,do_unlink=True)
    # Remove unused native glTF data without touching the retained horse, lights or cameras.
    for data in [bpy.data.meshes,bpy.data.materials,bpy.data.images,bpy.data.armatures]:
        for x in list(data):
            if x.users==0:data.remove(x)
def bounds(o):
    pts=[m.matrix_world@Vector(v) for m in o.children_recursive if m.type=='MESH' for v in m.bound_box]
    return [min(v[i] for v in pts) for i in range(3)],[max(v[i] for v in pts) for i in range(3)]
def anchor(v):
    # glTF y up, z forward -> Blender z up, -y forward.
    return Vector((v[0],-v[2],v[1]))

"""Shared court camera, throne seating and native transparent lord renders.
SCENE_WORK holds game crest PNGs and pose-figures.mjs GLBs. Run court-*.py with Blender:
blender -b -t 6 --python tools/scene-art/courts/frost.py -- 1 /tmp/court-3-1.png 32
Add 'lords' rather than a level to render the independently removable lords.
"""
import os,sys,json,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scene_kit import *
from bpy_extras.object_utils import world_to_camera_view
# Fixed camera and seat across all three tiers (seating is genuine geometry, not cut-out of the room).
CAM=((0,-7.8,2.95),(0,3.6,3.4),43)
# Portrait audience: keep the authentic court perspective and move its film gate
# downward to leave the stone floor for the diplomatic controls.
SHIFT_Y=-.235
SIZE=(1080,1900)
SEAT=(0,4.1,.66)
# two visible courtiers beside the raised throne; all three standing slots can be used there
LEFT=(-1.57,3.15,0,15,.98)
RIGHT=(1.57,3.15,0,-15,.98)
# actual seated model's floor-normalized feet rest at the footboard, not on the cushion
SIT=(0,3.7,.32,0,1.16)
NAMES={3:['halvard','sigrid','eirik','sten'],8:['ragnar','astrid','ulf','hakon'],9:['aurelian','theon','marcus','gideon']}
def beam(mat,a,b,w,d=None):
    a,b=Vector(a),Vector(b);v=b-a;d=d or w
    X=v.cross(Vector((0,0,1)))
    if X.length<.01:X=v.cross(Vector((0,1,0)))
    X.normalize();Y=v.cross(X).normalized()
    P=[tuple(p+X*x*w*.5+Y*y*d*.5) for p in(a,b) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    add(mat,P,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
def shard(mat,x,y,z,h,r,dx=0,dy=0,n=5):
    P=ring(x,y,r,z,n,PI/7)+ring(x+dx*.4,y+dy*.4,r*.8,z+h*.54,n,PI/7)+[(x+dx,y+dy,z+h)]
    add(mat,P,[tuple(range(n-1,-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(n+i,n+(i+1)%n,n*2) for i in range(n)])
def band(mat,x,y,r,z,h,width,n=64,start=0,arc=2*PI):
    P=[];F=[]
    for k in range(n+1):
        a=start+arc*k/n
        P.extend((x+math.cos(a)*rr,y+math.sin(a)*rr,zz) for rr,zz in ((r-width/2,z),(r+width/2,z),(r+width/2,z+h),(r-width/2,z+h)))
    for k in range(n):
        F.extend((4*k+j,4*(k+1)+j,4*(k+1)+(j+1)%4,4*k+(j+1)%4) for j in range(4))
    F.extend([(0,3,2,1),(4*n,4*n+1,4*n+2,4*n+3)]);add(mat,P,F)
def plinth(z=.32):
    slab(rect(1.95,1.42,0,4.2),0,z,'trim');slab(rect(1.45,1.08,0,4.25),z,z+.08,'stone')
def seat(material='wood',cushion='cloth',back=True):
    x,y,z=SEAT
    box(material,(x,y,z-.30),(1.40,1.10,.40))
    box(cushion,(x,y-.05,z+.10),(1.30,1.04,.14))
    if back:box(material,(x,y+.48,z),(1.4,.28,2.10))
    for s in(-1,1):
        box(material,(x+s*.78,y,z-.17),(.20,1.24,.76))
        ball('gold',x+s*.78,y-.52,z+.59,.135)
def banner_safe(h,x,y,z,w,l):
    if os.path.exists(C+'crests/%d-s.png'%h):bigbanner(h,x,y,z,w,l,crestk=.75)
    else:banner(x,y,z,w,l)
def camera():
    s=bpy.context.scene;c=bpy.data.cameras.new('Court camera');c.sensor_fit='VERTICAL';c.angle=math.radians(CAM[2]);c.shift_y=SHIFT_Y;c.clip_end=100
    o=bpy.data.objects.new('Court camera',c);bpy.context.collection.objects.link(o);o.location=CAM[0];o.rotation_euler=(Vector(CAM[0])-Vector(CAM[1])).to_track_quat('Z','Y').to_euler();s.camera=o
    s.render.resolution_x,s.render.resolution_y=SIZE;s.render.resolution_percentage=int(os.environ.get("SCENE_SCALE","100"))
    return s,o
def render(out,spp,transparent=False,rect=None,expo=.4):
    s=bpy.context.scene
    s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.max_bounces=5;s.cycles.sample_clamp_indirect=4;s.cycles.volume_bounces=0
    try:s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.use_denoising=True
    except (ValueError,TypeError):s.cycles.use_denoising=False
    # Some system Blender 4.3 builds list OIDN but cannot load the optional library.
    if os.environ.get('SCENE_NO_OIDN'):s.cycles.use_denoising=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=expo
    s.render.film_transparent=transparent;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    if rect:
        x0,x1,y0,y1=rect;s.render.use_border=True;s.render.use_crop_to_border=True
        s.render.border_min_x,s.render.border_max_x=x0,x1;s.render.border_min_y,s.render.border_max_y=y0,y1
    else:s.render.use_border=False
    s.render.filepath=out;bpy.ops.render.render(write_still=True);print('DONE',out,flush=True)
def draw_lords(h,out,lighting,spp):
    os.makedirs(out,exist_ok=True);lighting();s,o=camera();R={}
    # Render one seated image, and every standing figure independently (position can be mirrored only
    # by relocating, not by reversing heraldry or weapons). Each slot has a common foot anchor.
    for i,n in enumerate(NAMES[h]):
        place=SIT if i==0 else LEFT
        f=fig(n,*place);bpy.context.view_layer.update()
        P=[world_to_camera_view(s,o,m.matrix_world@Vector(v)) for m in f.children_recursive if m.type=='MESH' for v in m.bound_box]
        x0,x1=max(0,min(p.x for p in P)-.008),min(1,max(p.x for p in P)+.008);y0,y1=max(0,min(p.y for p in P)-.008),min(1,max(p.y for p in P)+.008)
        a=world_to_camera_view(s,o,Vector(place[:3]));b=world_to_camera_view(s,o,Vector(RIGHT[:3]))
        R[i]=dict(x=round(x0,5),y=round(1-y1,5),w=round(x1-x0,5),h=round(y1-y0,5),right=round(x0+b.x-a.x,5))
        render(f'{out}/ruler-{h}-{i}.png',spp,True,(x0,x1,y0,y1),expo=.6)
        for m in list(f.children_recursive):bpy.data.objects.remove(m,do_unlink=True)
        bpy.data.objects.remove(f,do_unlink=True)
    with open(f'{out}/ruler-{h}.json','w') as f:json.dump(R,f)
def args():
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    return a[0],a[1],int(a[2]) if len(a)>2 else 40
def main(h,room,lighting):
    tier,out,spp=args()
    if tier=='lords':draw_lords(h,out,lighting,spp)
    else:
        room(int(tier));K.build(0);fires();lighting();camera();render(out,spp,expo=.55)

# The lords who stand in the throne room, each on a clear ground, lit like the hall: python throne_lords.py <house> <out-folder>
# Same camera as throne_room.py, so a lord's picture goes back to its own place. Writes <house>-<slot>.png and prints where each belongs.
import json
from throne_room import *
from bpy_extras.object_utils import world_to_camera_view as wc
HALL={0:['mark-sit','hannah-stand','braxton-stand','reuben-stand'],10:['jeff-sit','alicia','granite','tavian'],11:['tyler-sit','vorrak','nyra','garrick'],12:['kyle-sit','fenrik','dorian','veyra'],13:['austin-sit','ashley','mordren','gerald'],14:['glenn-sit','dale','kai','ollo'],15:['chase-sit','martha','charlie','ava']}
# the seat is measured at level 4 (z .66); the page moves it to the seat of each level
PLACE=[(0,7.75,.66,0,1.28),(-1.75,-3.7,0,24,1.16),(2.95,2.0,0,-42,1.2),(-3.0,1.7,0,44,1.2)]
if __name__=='__main__':
    h=int(sys.argv[1]);out=sys.argv[2];os.makedirs(out,exist_ok=True);s=bpy.context.scene;F=[]
    if h==15:PLACE[3]=(-2.9,3.5,0,30,1.12)   # Ava is as wide as two lords: so stands further back, clear of Martha
    for n,(x,y,z,a,k) in zip(HALL[h],PLACE):F.append(fig(n,x,y,z,a,k))
    light('SPOT',(0,-1.5,9.5),1700,(1,.88,.70),.3,(0,8.2,1.8),34);light('AREA',(-5,-10,7.5),620,(1,.84,.68),5,(0,0,1.5));light('AREA',(6,-6,6),300,(1,.78,.55),4,(0,1,1.2));light('AREA',(-7,7,7),500,(.60,.76,1),3,(0,1,1));light('AREA',(7,7,7),500,(.60,.76,1),3,(0,1,1));world((.10,.085,.08),1)
    s.render.film_transparent=True;R={}
    c=bpy.data.cameras.new('m');o=bpy.data.objects.new('m',c);bpy.context.collection.objects.link(o)
    for i,e in enumerate(F):
        for j,q in enumerate(F):
            for m in q.children_recursive:m.hide_render=j!=i
        # measure with the hall's camera, then draw only his part of the picture, a little sharper than the hall
        c.sensor_fit='VERTICAL';c.angle=math.radians(CAM[2]);o.location=CAM[0];o.rotation_euler=(Vector(CAM[0])-Vector(CAM[1])).to_track_quat('Z','Y').to_euler();s.render.resolution_x,s.render.resolution_y=SIZE;s.camera=o;bpy.context.view_layer.update()
        P=[wc(s,o,m.matrix_world@Vector(v)) for m in e.children_recursive if m.type=='MESH' for v in m.bound_box];x0,x1=min(p.x for p in P)-.004,max(p.x for p in P)+.004;y0,y1=min(p.y for p in P)-.006,max(p.y for p in P)+.006
        s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=x0,x1,y0,y1
        s.render.image_settings.color_mode='RGBA';shoot('%s/%d-%d.png'%(out,h,i),*CAM,W=SIZE[0],Hh=SIZE[1],spp=48,expo=.75,pct=125)
        f=wc(s,o,Vector(PLACE[i][:3]));R[i]=dict(x=round(x0,4),y=round(1-y1,4),w=round(x1-x0,4),h=round(y1-y0,4),foot=[round(f.x,4),round(1-f.y,4)])
    seat={l:round(1-wc(s,o,Vector((0,7.75,.22*(l-1) if l>1 else .22))).y-R[0]['foot'][1],4) for l in range(1,7)}
    json.dump(dict(lords=R,seat=seat),open('%s/%d.json'%(out,h),'w'));print('LORDS',json.dumps(dict(lords=R,seat=seat)))

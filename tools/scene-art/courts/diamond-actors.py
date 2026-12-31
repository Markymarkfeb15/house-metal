import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from diamond import lighting
from bpy_extras.object_utils import world_to_camera_view
out=sys.argv[sys.argv.index('--')+1];os.makedirs(out,exist_ok=True)
lighting();s,o=camera();R=json.load(open(f'{out}/ruler-diamond.json'))
selected=set(map(int,sys.argv[sys.argv.index('--')+2:])) or set(range(4))
for i,n in enumerate(['chase','martha','charlie','ava']):
    if i not in selected:continue
    place=SIT if not i else LEFT
    f=fig(n,*place);bpy.context.view_layer.update()
    def bounds():
        P=[world_to_camera_view(s,o,m.matrix_world@Vector(v)) for m in f.children_recursive if m.type=='MESH' for v in m.bound_box]
        return (min(p.x for p in P)-.008,max(p.x for p in P)+.008,min(p.y for p in P)-.008,max(p.y for p in P)+.008)
    # A true quadruped retains its own GLB idle. Keep it outside the throne rather
    # than forcing a human stand, and avoid clipping the wings at the portrait edge.
    if i==3:
        f.location.y+=.87;f.location.x-=.14;bpy.context.view_layer.update()
        for k in range(8):
            x0,x1,y0,y1=bounds()
            if x0>=.008 and x1<=.52 and y0>=.05 and y1<=.90:break
            f.scale*=.9;f.location.x+=.07;bpy.context.view_layer.update()
    x0,x1,y0,y1=bounds();assert x0>=0 and x1<=1 and y0>=0 and y1<=1,(n,x0,x1,y0,y1)
    a=world_to_camera_view(s,o,Vector(f.location));b=world_to_camera_view(s,o,Vector((abs(f.location.x),f.location.y,f.location.z)))
    right=x0+b.x-a.x
    R[str(i)]=dict(x=round(x0,5),y=round(1-y1,5),w=round(x1-x0,5),h=round(y1-y0,5),right=round(right,5),model=n,scale=round(f.scale[0],5))
    render(f'{out}/ruler-diamond-{i}.png',18,True,(x0,x1,y0,y1),expo=.6)
    for m in list(f.children_recursive):bpy.data.objects.remove(m,do_unlink=True)
    bpy.data.objects.remove(f,do_unlink=True)
open(f'{out}/ruler-diamond.json','w').write(json.dumps(R,indent=2))

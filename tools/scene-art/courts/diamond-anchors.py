import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
s,o=camera();bpy.context.view_layer.update()
def anchor(p):
    v=world_to_camera_view(s,o,Vector(p[:3]));return {'x':round(v.x,6),'y':round(1-v.y,6)}
out={'camera':CAM,'shiftY':SHIFT_Y,'size':SIZE,'seat':SEAT,'world':{'seated':SIT,'left':LEFT,'right':RIGHT},'projectedFeet':{'seated':anchor(SIT),'left':anchor(LEFT),'right':anchor(RIGHT)},'actorCrops':'Not supplied. Derive x,y,w,h,right for actual posed Diamond GLBs using common.draw_lords.'}
open(sys.argv[sys.argv.index('--')+1],'w').write(json.dumps(out,indent=2))

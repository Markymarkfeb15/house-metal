"""Native Diamond tactical keep and regional fallback, from the approved house recipe.
Run: blender -b -t 2 -P tools/campaign-art/make-diamond-field-keep.py
Then bake castle-diamond and keep-diamond with tools/battle-art/still.mjs.
The six approved Diamondhold map stages are not touched.
"""
import sys, pathlib, runpy, math
import bpy
root=pathlib.Path.cwd(); kit=root/'tools/campaign-art'; sys.path.insert(0,str(kit))
import house_kit as H
import cliff_kit as K
D=runpy.run_path(str(kit/'house-castles/diamondhold.py'))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
# Keep on the battle courtyard: the moat and siege walls are separate game scenery.
materials={
 'stone':(.62,.70,.71),'trim':(.73,.78,.79),'floor':(.48,.54,.52),
 'roof':(.13,.25,.18),'jade':(.07,.18,.105),'jade_dark':(.04,.105,.067),
 'whitegem':(.82,.90,.94),'gemlight':(.63,.78,.86),'silver':(.56,.64,.67),
 'wood':(.29,.18,.095),'timber':(.30,.185,.10),'beam':(.13,.075,.04),
 'window':(.04,.064,.07),'glow':(.85,.57,.18),'iron':(.13,.16,.16),
 'cloth':(.14,.25,.18),'gold':(.55,.63,.66),'flag':(.14,.25,.18),
 'shadow':(.055,.07,.065),'dark':(.08,.102,.1),'sand':(.48,.45,.34)}
def stage(n,model):
 K.M.clear();K.LAMPS.clear();model();parent=bpy.data.objects.new('Stage'+str(n),None);bpy.context.collection.objects.link(parent)
 for name,(V,F,U) in K.M.items():
  if not V or not F:continue
  mesh=bpy.data.meshes.new(name);mesh.from_pydata(V,[],F);mesh.update()
  color=materials.get(name,(.50,.54,.53));mat=bpy.data.materials.new(('HouseBanner' if name in ('cloth','flag','roof') else 'Diamond '+name));mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Roughness'].default_value=.67;bs.inputs['Metallic'].default_value=.25 if name in ('jade','silver','iron','whitegem') else 0;mesh.materials.append(mat)
  ob=bpy.data.objects.new('S'+str(n)+' '+name,mesh);bpy.context.collection.objects.link(ob);ob.parent=parent
 return parent
# Cumulative architecture: a central faceted keep, later lateral wings, finally a fortified gate and two watch towers.
def one():
 D['facet_tower'](0,1,5.5,4.8,0,7.6,0,False,False);D['lens_crown'](0,1,8.1,1.35,3.3)
 H.hall(-3.65,1.3,3.6,4.0,0,3.15,1.6,ww=.42,wh=.95,butt=False);H.banner(0,-1.45,5.4,1.2,2.2,off=.2)
def two():
 H.hall(3.75,1.55,3.5,4.1,0,3.5,1.8,ww=.42,wh=.95,butt=False)
 H.box('stone',(0,4.0,0),(9,1.0,1.45));H.flag(3.75,1.55,5.5,1.3,1.3,.68)
def three():
 for x in (-4.9,4.9):D['facet_tower'](x,-2.2,2.8,2.5,0,4.4,1.6,True,False)
 H.wall((-4.9,-2.2),(-1.5,-2.2),0,2.2,.6);H.wall((1.5,-2.2),(4.9,-2.2),0,2.2,.6)
 D['jaw_gate'](-2.2,0,1.5,1.7,.65,2)
for n,fn in enumerate((one,two,three),1):stage(n,fn)
# Native tactical castles use compact dimensions; art remains proportional.
for obj in bpy.context.scene.objects:
 if obj.type=='EMPTY':obj.scale=(.72,.72,.72)
out=root/'assets/battle3d/models/castles/castle-diamond.glb';bpy.ops.export_scene.gltf(filepath=str(out),export_format='GLB',export_yup=True,export_materials='EXPORT');print(out)

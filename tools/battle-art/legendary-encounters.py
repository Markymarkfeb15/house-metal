#!/usr/bin/env python3
"""Create the three original legendary encounter figures from the game's own animated
anatomy and rigs. Existing figures are immutable. New rigid sculpted parts are attached
to the correct native bones and retain Idle, Walk and procedural battle moves.
Requires Python 3 and Pillow. No third-party assets.
"""
import io, json, math, random, struct
from pathlib import Path
from PIL import Image, ImageOps
import runpy
__helpers=runpy.run_path(str(Path(__file__).with_name("outlaw-commanders.py")))
read,write,c3,material,Mesh,append_accessor,norm,cross,vec_sub=(__helpers[k] for k in ("read","write","c3","material","Mesh","append_accessor","norm","cross","vec_sub"))
ROOT=Path(__file__).resolve().parents[2]
MODELS=ROOT/'assets/campaign3d'
OUT=ROOT/'assets/legendary3d/models'

def addmat(d,name,color,rough=.8,metal=.1,glow=None):
 i=material(d,name,color,rough,metal)
 if glow:d['materials'][i]['emissiveFactor']=glow
 return i

def recolor(d,i,color,metal=None,rough=None):
 m=d['materials'][i];p=m.setdefault('pbrMetallicRoughness',{})
 p['baseColorFactor']=c3(color)
 if metal is not None:p['metallicFactor']=metal
 if rough is not None:p['roughnessFactor']=rough

def texture_gray(d,b,mat,low,high):
 p=d['materials'][mat].get('pbrMetallicRoughness',{})
 tex=p.get('baseColorTexture')
 if not tex:return
 src=d['textures'][tex['index']]['source'];im=d['images'][src];v=d['bufferViews'][im['bufferView']]
 start=v.get('byteOffset',0);image=Image.open(io.BytesIO(bytes(b[start:start+v['byteLength']]))).convert('RGB')
 out=ImageOps.colorize(ImageOps.grayscale(image),low,high)
 bio=io.BytesIO();out.save(bio,format='JPEG',quality=88);data=bio.getvalue()
 b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(data)
 d['bufferViews'].append({'buffer':0,'byteOffset':offset,'byteLength':len(data)})
 d['images'].append({'name':'Legendary neutral-dyed woven texture','mimeType':'image/jpeg','bufferView':len(d['bufferViews'])-1})
 old=d['textures'][tex['index']];d['textures'].append({**old,'source':len(d['images'])-1})
 p['baseColorTexture']={'index':len(d['textures'])-1,**{k:v for k,v in tex.items() if k!='index'}}
 p['baseColorFactor']=[1,1,1,1]

def parent(d,name):return next(i for i,n in enumerate(d['nodes']) if n.get('name')==name)
def hide(d,pred):
 for n in d['nodes']:
  if 'children' in n:
   n['children']=[j for j in n['children'] if not pred(d['nodes'][j])]
   if not n['children']:n.pop('children',None)

def remove_invisible_mesh_refs(d):
 visible=set()
 def walk(i):
  if i in visible:return
  visible.add(i)
  for j in d['nodes'][i].get('children',[]):walk(j)
 for scene in d['scenes']:
  for i in scene['nodes']:walk(i)
 for i,n in enumerate(d['nodes']):
  if i not in visible:n.pop('mesh',None);n.pop('skin',None)
  if not n.get('children'):n.pop('children',None)
def face(m,verts,center=None):
 if len(verts)<3:return
 for i in range(1,len(verts)-1):
  tri=[verts[0],verts[i],verts[i+1]];n=norm(cross(vec_sub(tri[1],tri[0]),vec_sub(tri[2],tri[0])))
  if center is not None:
   c=tuple(sum(p[k] for p in tri)/3-center[k] for k in range(3))
   if sum(x*y for x,y in zip(c,n))<0:tri[1],tri[2]=tri[2],tri[1];n=tuple(-x for x in n)
  a=len(m.v);m.v.extend(tri);m.n.extend([n]*3);m.i.extend([a,a+1,a+2])
 return m

def rings(m,rs,n=12,phase=0,center=(0,0,0)):
 # tuple cx,y,cz,rx,rz; triangulated with outward normals, bevels baked into geometry.
 rows=[]
 for x,y,z,rx,rz in rs:
  rows.append([(x+rx*math.sin(phase+2*math.pi*k/n),y,z+rz*math.cos(phase+2*math.pi*k/n)) for k in range(n)])
 for a,b in zip(rows,rows[1:]):
  for k in range(n):face(m,[a[k],a[(k+1)%n],b[(k+1)%n],b[k]],center)
 face(m,list(reversed(rows[0])),center);face(m,rows[-1],center)

def soften(m,angle=.34):
 # Average neighboring triangle normals at common vertices when the crease is
 # below the threshold; preserve deliberately sharp material edges.
 groups={}
 for i,p in enumerate(m.v):groups.setdefault(tuple(round(q,5) for q in p),[]).append(i)
 old=list(m.n)
 for ids in groups.values():
  for i in ids:
   near=[old[j] for j in ids if sum(a*b for a,b in zip(old[i],old[j]))>=math.cos(angle)]
   m.n[i]=norm(tuple(sum(v[k] for v in near) for k in range(3)))
 return m

def slab(m,outline,z0,z1):
 a=[(x,y,z0) for x,y in outline];b=[(x,y,z1) for x,y in outline];center=(sum(x for x,y in outline)/len(a),sum(y for x,y in outline)/len(a),(z0+z1)/2)
 face(m,a,center);face(m,b,center)
 for k in range(len(a)):face(m,[a[k],a[(k+1)%len(a)],b[(k+1)%len(a)],b[k]],center)

def tube(m,pts,rad):
 m.strand(pts,rad if isinstance(rad,list) else [rad]*len(pts),8)
def prism(d,b,bone,name,mat,outline,z0,z1):
 m=Mesh();slab(m,outline,z0,z1);m.add(d,b,bone,name,mat)
def ornament(d,b,bone,name,mat,lines,r):
 m=Mesh()
 for pts in lines:tube(m,pts,r)
 m.add(d,b,bone,name,mat)

def stone_chunk(m,c,rx,ry,rz,seed):
 # Individually beveled quarry stone, with substantial facets and chipped
 # edges rather than uniform polygon balls. Every rock retains its own seed.
 r=random.Random(seed);x,y,z=c;rs=[];n=9
 phase=r.uniform(-.21,.21)
 radial=[r.uniform(.83,1.15) for _ in range(n)]
 for level,sh in [(-.90,.63),(-.57,1.0),(-.12,.99),(.53,.92),(.85,.59)]:
  rs.append([(x+rx*sh*math.sin(k*math.tau/n+phase)*radial[k]*r.uniform(.96,1.05)+rx*.10*level,
               y+ry*(level+r.uniform(-.10,.10)),
               z+rz*sh*math.cos(k*math.tau/n+phase)*radial[k]*r.uniform(.95,1.05)) for k in range(n)])
 for a,b in zip(rs,rs[1:]):
  for k in range(n):face(m,[a[k],a[(k+1)%n],b[(k+1)%n],b[k]],c)
 face(m,rs[0],c);face(m,rs[-1],c)

def clean_meshes(d,b):
 """Compact only unreachable mesh data. Keep every joint, skin and clip index.
 All original compressed view bytes used by the animation or remaining rig stay exact."""
 rm=lambda key,ids:{old:new for new,old in enumerate(sorted(ids))}
 def remap(key,ids):
  r=rm(key,ids); d[key]=[d[key][i] for i in sorted(ids)];return r
 meshes=remap('meshes',{n['mesh'] for n in d['nodes'] if 'mesh' in n})
 for n in d['nodes']:
  if 'mesh' in n:n['mesh']=meshes[n['mesh']]
 prims=[p for m in d['meshes'] for p in m['primitives']]
 mats=remap('materials',{p['material'] for p in prims})
 for p in prims:p['material']=mats[p['material']]
 texture_infos=[]
 def walk_tex(v):
  if isinstance(v,dict):
   for k,x in v.items():
    if k.endswith('Texture') and isinstance(x,dict) and 'index' in x:texture_infos.append(x)
    elif isinstance(x,(dict,list)):walk_tex(x)
  elif isinstance(v,list):
   for x in v:walk_tex(x)
 walk_tex(d['materials'])
 if 'textures' in d:
  ts=remap('textures',{x['index'] for x in texture_infos})
  for t in texture_infos:t['index']=ts[t['index']]
  ims=remap('images',{t['source'] for t in d['textures'] if 'source' in t})
  for t in d['textures']:
   if 'source' in t:t['source']=ims[t['source']]
 used=set()
 for p in prims:
  used.update(p['attributes'].values())
  if 'indices' in p:used.add(p['indices'])
  for t in p.get('targets',[]):used.update(t.values())
 for skin in d.get('skins',[]):
  if 'inverseBindMatrices' in skin:used.add(skin['inverseBindMatrices'])
 for a in d.get('animations',[]):
  for s in a['samplers']:used.update([s['input'],s['output']])
 aa=remap('accessors',used)
 for p in prims:
  p['attributes']={k:aa[v] for k,v in p['attributes'].items()}
  if 'indices' in p:p['indices']=aa[p['indices']]
  if 'targets' in p:p['targets']=[{k:aa[v] for k,v in t.items()} for t in p['targets']]
 for skin in d.get('skins',[]):
  if 'inverseBindMatrices' in skin:skin['inverseBindMatrices']=aa[skin['inverseBindMatrices']]
 for a in d.get('animations',[]):
  for s in a['samplers']:s['input']=aa[s['input']];s['output']=aa[s['output']]
 vs={a['bufferView'] for a in d['accessors'] if 'bufferView' in a}|{im['bufferView'] for im in d.get('images',[]) if 'bufferView' in im}
 for a in d['accessors']:
  if 'sparse' in a:vs.update(x['bufferView'] for x in [a['sparse']['indices'],a['sparse']['values']])
 vv=remap('bufferViews',vs)
 for a in d['accessors']:
  if 'bufferView' in a:a['bufferView']=vv[a['bufferView']]
  if 'sparse' in a:
   for x in [a['sparse']['indices'],a['sparse']['values']]:x['bufferView']=vv[x['bufferView']]
 for im in d.get('images',[]):
  if 'bufferView' in im:im['bufferView']=vv[im['bufferView']]
 raw=bytearray()
 def copy_span(o):
  start=o.get('byteOffset',0);raw.extend(b'\0'*(-len(raw)%4));o['byteOffset']=len(raw);raw.extend(b[start:start+o['byteLength']])
 for v in d['bufferViews']:
  if v['buffer']==0:copy_span(v)
  e=v.get('extensions',{}).get('EXT_meshopt_compression')
  if e and e['buffer']==0:copy_span(e)
 for k in ['images','textures','samplers']:
  if k in d and not d[k]:d.pop(k)
 return raw

def bone_ring(d,b,bone,name,mat,rows,n=12,phase=0,soft=False):
 m=Mesh();rings(m,rows,n,phase,(sum(r[0] for r in rows)/len(rows),sum(r[1] for r in rows)/len(rows),sum(r[2] for r in rows)/len(rows)))
 if soft:soften(m,.58)
 m.add(d,b,parent(d,bone) if isinstance(bone,str) else bone,name,mat)

def foot_plate(d,b,bone,name,mat,wide,front,back,depth):
 # Toe-base local +y is forward and +z is upward. A broad scavenged shoe has a
 # narrower heel, rounded toe and multiple beveled sole/upper transitions.
 # The top slopes down from ankle to toe instead of a rectangular slab.
 xy=[(-wide*.72,back),(-wide*.96,back*.35),(-wide,front*.38),(-wide*.80,front*.78),(-wide*.37,front),(wide*.37,front),(wide*.80,front*.78),(wide,front*.38),(wide*.96,back*.35),(wide*.72,back)]
 rows=[];center=(0,(front+back)*.5,1)
 for z,scale,top in [(-3,.87,False),(-1,1,False),(depth*.4,.94,False),(depth,.76,True)]:
  rows.append([(x*scale,y*scale+(front+back)*.5*(1-scale),z*((.82 if y>front*.3 else 1.04) if top else 1)) for x,y in xy])
 m=Mesh()
 for r0,r1 in zip(rows,rows[1:]):
  for k in range(len(xy)):face(m,[r0[k],r0[(k+1)%len(xy)],r1[(k+1)%len(xy)],r1[k]],center)
 face(m,rows[-1],center);face(m,rows[0],center);soften(m,.36).add(d,b,parent(d,bone),name,mat)

def solid_ring(d,b,bone,name,mat,y,rx,rz,wide=1.1,n=12):
 bone_ring(d,b,bone,name,mat,[(0,y-wide,0,rx*.92,rz*.92),(0,y,0,rx,rz),(0,y+wide,0,rx*.92,rz*.92)],n,.1)

def oriented_shell(m,start,end,sections,n=14,ragged=0,seed=0):
 # Segmented cloth wrapped round a limb vector, with angular ragged edges.
 axis=norm(vec_sub(end,start));u=norm(cross(axis,(0,0,1)));v=cross(axis,u);r=random.Random(seed)
 rows=[]
 for j,(t,rx,rz) in enumerate(sections):
  row=[]
  for k in range(n):
   a=math.tau*k/n;w=1+.07*math.sin(k*2.4+j);offset=ragged*r.uniform(-1,1) if j==len(sections)-1 else 0
   row.append(tuple(start[c]+(end[c]-start[c])*t+u[c]*rx*w*math.cos(a)+v[c]*rz*w*math.sin(a)+axis[c]*offset for c in range(3)))
  rows.append(row)
 for a,z in zip(rows,rows[1:]):
  for k in range(n):face(m,[a[k],a[(k+1)%n],z[(k+1)%n],z[k]])
 return m

def draw_gauntlet(d,b,bone,mat,metal,scale=1.0):
 # Separate palm/knuckles and thumb; fist center intersects the weapon anchor.
 m=Mesh();rs=[(0,-3,0,3.7,4.1),(0,2,0,5.1,5.2),(0,10,0,5.6,5.4),(0,16,0,4.8,4.4),(0,18,-.4,3.2,3.5)]
 rings(m,[tuple(v*scale for v in row) for row in rs],10,.15,(0,8*scale,0));m.add(d,b,parent(d,bone),'Heavy articulated closed gauntlet palm',mat)
 m=Mesh()
 for x in [-3.3,-1.1,1.1,3.3]:
  pts=[(x*scale,y*scale,z*scale) for y,z in [(7,3.5),(13,5),(17,3),(15,0)]]
  tube(m,pts,[1.3*scale,1.6*scale,1.45*scale,.6*scale])
 tube(m,[(5*scale,2*scale,0),(6.5*scale,8*scale,2*scale),(4.7*scale,11*scale,4.6*scale)],[1.7*scale,2*scale,1.4*scale])
 m.add(d,b,parent(d,bone),'Four folded sculpted knuckles and thumb',metal)

def mountain_free_hand(d,b,bone,hide_mat,granite,slate):
 # The free left hand has a broad tapered palm that stops at the knuckles,
 # then five separate, thick half-curled digits. The finger tips extend clear
 # of the palm, so they read as a hand from the back as well as the front.
 # Do not alter the accepted closed hammer hand or the native hand rig.
 hand=parent(d,bone);m=Mesh()
 rings(m,[(0,-3,0,5.1,5.4),(0,1,0,6.1,6.1),(0,6,0,8.0,6.3),(0,10.5,0,8.0,5.7),(0,13.1,-.25,7.5,4.6)],14,.13,(0,6,0))
 soften(m,.48).add(d,b,hand,'Broad taper left gauntlet palm with separate finger roots',hide_mat)
 digits=Mesh();knuckles=Mesh()
 for j,x in enumerate([-6.15,-2.05,2.12,6.0]):
  length=[7.1,9.6,9.25,7.55][j];r=[1.75,1.9,1.88,1.70][j]
  pts=[(x,10.9,-1.35),(x*1.035,14.2,-2.0),(x*1.035,14.2+length*.54,-1.25),
       (x*1.02,14.2+length*.83,1.9),(x*.98,14.2+length*.70,5.0),(x*.93,14.2+length*.39,6.5)]
  pts.append((x*.90,14.2+length*.25,6.1))
  digits.strand(pts,[r*.94,r*1.07,r,r*.96,r*.86,r*.61,r*.15],10)
  face(digits,list(digits.v[-10:]),pts[-2])
  # Small dorsal knuckle caps sit atop their own proximal phalanges,
  # separated by clear channels rather than a single massive block.
  stone_chunk(knuckles,(x*1.025,14.2,-3.5),r*.87,2.1,1.15,1930+j)
 # Thumb branches from side, bends towards the curled fingers and has a fleshy
 # rounded tip, leaving a readable half-open gap between thumb and index.
 pts=[(6.35,2.8,1.7),(8.6,5.8,2.3),(10.1,9.5,3.4),(9.2,13.1,5.25),(6.9,15.1,6.5),(6.3,15.2,6.25)]
 digits.strand(pts,[2.6,2.65,2.45,2.1,1.45,.28],11)
 face(digits,list(digits.v[-11:]),pts[-2])
 digits.add(d,b,hand,'Four individually sculpted half-closed fingers and separate curled thumb',hide_mat)
 knuckles.add(d,b,hand,'Four weathered rough-iron knuckle plates',granite)
 # Three articulated metacarpal splints are visible on the dorsum, leaving
 # the touch side and flexion joints as the same hide material as the other hand.
 splints=Mesh()
 for k,x in enumerate([-4.1,0,4.1]):
  stone_chunk(splints,(x,6.0,-5.6),1.6,3.5,1.15,1950+k)
 splints.add(d,b,hand,'Fitted dorsal slate gauntlet splints',slate)

def rear_leg_bindings(d,b,bone,levels,burnished,slate,granite,calf,side):
 # +z is the posterior surface of each downward-pointing native leg joint.
 # Curved straps wrap the back and sides and terminate under the accepted
 # front plates. Stone splints continue down the calves, stopping short of
 # the ankle/knee motion seams. The thighs already have center-back slabs;
 # these two flanking layers and straps finish their outer exposed hide.
 plates=Mesh();plates2=Mesh();seed=1980+(30 if side=='Right' else 0)+(10 if calf else 0)
 if calf:
  for j,(pos,rad) in enumerate([((-2.0,8.0,11.4),(9.0,8.2,5.2)),((2.2,21.0,10.5),(8.6,8.0,5.1)),((-0.8,32.1,9.5),(7.4,7.0,4.6))]):
   stone_chunk(plates if j%2 else plates2,pos,*rad,seed+j)
 else:
  for j,(pos,rad) in enumerate([((-8.0,13.5,10.5),(4.8,8.6,4.0)),((8.0,17.5,9.9),(4.8,8.3,4.0)),((-6.7,31.0,9.2),(4.2,6.4,3.8))]):
   stone_chunk(plates if j%2 else plates2,pos,*rad,seed+j)
 plates.add(d,b,parent(d,bone),'Posterior slate leg splints and braces',slate)
 plates2.add(d,b,parent(d,bone),'Rear irregular granite leg splints',granite)
 # Raised curved rough-iron ligatures wrap around the actual hide profile.
 # No front leg geometry is modified. Strap volume has a double-beveled lip
 # and real side clasps anchoring into the existing front/side plates.
 band=Mesh();rivets=Mesh()
 for j,(y,rx,rz) in enumerate(levels):
  rows=[]
  for dy,offset in [(-1.75,0),(-1.18,.70),(1.18,.70),(1.75,0)]:
   rows.append([(math.sin(a)* (rx+offset),y+dy,math.cos(a)*(rz+offset)) for a in [-1.60+3.20*q/16 for q in range(17)]])
  for a,z in zip(rows,rows[1:]):
   for k in range(16):face(band,[a[k],a[k+1],z[k+1],z[k]],(0,y,0))
  for side_x in [-1,1]:
   stone_chunk(rivets,(side_x*(rx-.5),y,.65),1.65,2.25,1.6,seed+8+j*2+(side_x==1))
 band.add(d,b,parent(d,bone),'Round-back weathered iron and rawhide fastening straps',burnished)
 rivets.add(d,b,parent(d,bone),'Rounded rock plate fastening buckles',slate)

def replace_mountain_body(d,b,hide_mat,slate,granite,basalt,burnished,rune):
 # The giant's entire visible body is newly constructed. The original skin remains
 # only as the animation joint table; no Vorrak plate, head or footwear is drawn.
 # Bone lengths preserve native walk and attack, but thicker volumes, giant shoulder
 # capstones, hands and boots redefine the proportions independently.
 bone_ring(d,b,'Hips','Massive tapered hide hip core',hide_mat,[(0,-19,0,19,13),(0,-7,0,23,17),(0,6,0,25,19),(0,12,0,23,17)],16,.1,True)
 bone_ring(d,b,'Spine02','Layered iron and hide waist underbody',hide_mat,[(0,-10,0,23,18),(0,1,0,24,18),(0,16,0,27,21)],16,.14,True)
 bone_ring(d,b,'Spine01','Broad complete granite cuirass backing',slate,[(0,-11,0,24,20),(0,1,0,28,22),(0,14,0,31,24),(0,25,0,26,21)],16,.15)
 bone_ring(d,b,'Spine','Rock-mass trapezius and massive chest top',basalt,[(0,-5,0,26,21),(0,3,0,29,20),(0,9,0,20,15),(0,15,0,14,13)],14,.1)
 bone_ring(d,b,'neck','Granite king thick neck under helmet',hide_mat,[(0,-4,0,12.2,12.5),(0,4,0,13.7,12.8),(0,11,0,12.8,12.3)],16,0,True)
 # Actual angular cracked slabs sit in front of the full outer cuirass surface,
 # and wrap past the side/back. Nothing sinks into a donor breastplate.
 for sign in [-1,1]:
  m=Mesh();m2=Mesh()
  for j,(pos,radii) in enumerate([((sign*17,10,21),(12,14,7)),((sign*6,6,26),(7.4,11,5.5)),((sign*20,-7,17),(9.4,7,8)),((sign*22,12,-18),(12,14,7)),((sign*9,5,-23),(9.8,12,7)),((sign*18,-9,-18),(11,7,8)),((sign*29,6,1),(6.8,12,15))]):
   stone_chunk(m if j%2 else m2,pos,*radii,1200+j+7*(sign+1))
  m.add(d,b,parent(d,'Spine01'), 'Raised irregular gray front & rear granite slabs',granite)
  m2.add(d,b,parent(d,'Spine01'),'Dark basalt split crags with no plate outlines',basalt)
 # Back protective crown across shoulder peaks and central spine.
 m=Mesh()
 for i in range(5):
  stone_chunk(m,((i-2)*10,11-abs(i-2)*2,-21),9,8,6,1400+i)
 m.add(d,b,parent(d,'Spine'),'Distinct jagged shoulder-and-back mountain ridge',granite)
 ornament(d,b,parent(d,'Spine01'),'Fractures across both sides of mountain breast',rune,[[(-21,15,26),(-18,7,27),(-12,3,30)],[(16,15,29),(13,8,31),(16,2,25)],[(0,-5,-31),(3,3,-30),(-3,12,-30)]],.55)
 ornament(d,b,parent(d,'Spine01'),'Weathered iron chest fastening meander',burnished,[[(-25,18,12),(-25,11,21),(-18,-10,24),(-11,-14,20)],[(25,18,12),(25,11,21),(18,-10,24),(11,-14,20)]],1.0)
 # Great belt of hide with oversized rock plaques, not a metallic fauld.
 bone_ring(d,b,'Hips','Multiple dark braided hide belt layers',hide_mat,[(0,-6,0,23,17),(0,-2,0,25,19),(0,4,0,25,19),(0,7,0,23,18)],12)
 m=Mesh()
 for j in range(9):
  a=math.tau*j/9;stone_chunk(m,(24*math.sin(a),-2,19*math.cos(a)),5.3,6,5.0,1530+j)
 m.add(d,b,parent(d,'Hips'),'Belt of raw mountain keystones',granite)
 # Heavy leather tassels from the rock belt and rough iron interlocking
 # clasps provide material transitions rather than a single brown bodysuit.
 m=Mesh();lacing=Mesh()
 for k in range(7):
  a=(k-3)*.42
  x=23*math.sin(a);z=20*math.cos(a)
  p=[(x-3.1,-2,z),(x+3.1,-2,z),(x+2.7,-16-(k%3)*2,z+3),(x,-19-(k%3)*2,z+3.4),(x-2.8,-16-(k%3)*2,z+3)]
  slab(m,[(u,v) for u,v,w in p],z,z+2)
  tube(lacing,[(x-2,-2,z+2.15),(x+2,-6,z+2.4),(x-2,-10,z+2.7),(x+2,-14,z+2.7)],[.45,.56,.56,.43])
 m.add(d,b,parent(d,'Hips'),'Articulated seven elk-hide belt tabs',hide_mat);lacing.add(d,b,parent(d,'Hips'),'Rough stitch lacing on mountain belt tabs',burnished)
 # The joint-oriented frames point +y down each arm and leg.
 for side in ['Right','Left']:
  arm,fore,hand=(side+x for x in ['Arm','ForeArm','Hand'])
  upper=d['nodes'][parent(d,fore)]['translation'][1];lower=d['nodes'][parent(d,hand)]['translation'][1]
  bone_ring(d,b,arm,'Heavy muscular hide upper arm',hide_mat,[(0,-9,0,11,11.5),(0,-1,0,15,14),(0,9,0,15.8,15),(0,upper,0,11.6,11.7),(0,upper+3,0,10,10)],14,.13,True)
  bone_ring(d,b,fore,'Huge forearm hide wrap',hide_mat,[(0,-4,0,10,10),(0,0,0,12,12),(0,5,0,14,13),(0,lower-4,0,10,11),(0,lower+1,0,7.6,8.2)],14,.09,True)
  m=Mesh();m2=Mesh()
  for j,(pos,rad) in enumerate([((0,-3,8),(13,12,10)),((-11,3,1),(10,13,12)),((11,3,1),(10,13,12)),((0,8,-11),(13,14,10)),((0,8,12),(13,12,10)),((0,14,0),(14,7,15)),((0,-9,0),(12,9,17))]):
   stone_chunk(m if j%2 else m2,pos,*rad,1600+j+(10 if side=='Right' else 0))
  m.add(d,b,parent(d,arm),'Colossal jagged monolithic boulder pauldron',basalt);m2.add(d,b,parent(d,arm),'Raised weathered mountain shoulder facets',granite)
  m=Mesh()
  for j,(pos,rad) in enumerate([((0,5,10),(8,8,6)),((-10,8,2),(6,7,8)),((9,13,2),(5,8,8)),((0,12,-10),(7,9,6)),((0,18,8),(7,5,6))]):stone_chunk(m,pos,*rad,1650+j)
  m.add(d,b,parent(d,fore),'Irregular slate bracer splints on hide wrap',slate)
  for y in [4,lower-4]:
   bone_ring(d,b,fore,'Rough iron binding hoops for bracer',burnished,[(0,y-1.3,0,12,13),(0,y+1.3,0,12,13)],10)
  if side=='Left':mountain_free_hand(d,b,hand,hide_mat,granite,slate)
  else:draw_gauntlet(d,b,hand,hide_mat,granite,1.30)
  # Complete thick legs protected by uneven quarry stone panels; no knight-thigh plates.
  thigh,shin,foot,toe=(side+x for x in ['UpLeg','Leg','Foot','ToeBase'])
  u=d['nodes'][parent(d,shin)]['translation'][1];v=d['nodes'][parent(d,foot)]['translation'][1]
  bone_ring(d,b,thigh,'Mountain thick hide thigh core',hide_mat,[(0,-6,0,14,14),(0,6,0,15,15),(0,18,0,14,14),(0,u-4,0,10.8,11.3),(0,u+2,0,10,10)],14,.2,True)
  bone_ring(d,b,shin,'Mountain pillar-like shin core',hide_mat,[(0,-4,0,11,11),(0,3,0,12,12),(0,15,0,11,11.5),(0,v-3,0,9,10),(0,v+1,0,8,9)],14,.12,True)
  for bn,jobs in [(thigh,[((-9,9,-10),(8,11,9)),((8,12,-11),(7.6,12,9)),((0,28,-11),(13,10,7)),((0,8,13),(12,12,7)),((0,25,13),(13,12,7)),((0,36,11),(9,8,5))]),(shin,[((0,3,-9),(13,9,9)),((0,15,-10),(10,10,8)),((0,30,-8),(11,10,7)),((8,15,0),(7,14,8)),((-8,14,0),(7,14,8))])]:
   m=Mesh();m2=Mesh()
   for j,(pos,rad) in enumerate(jobs):stone_chunk(m if j%2 else m2,pos,*rad,1710+j+(20 if side=='Right' else 0))
   m.add(d,b,parent(d,bn),'Quarry-stone irregular plates and knee cap',slate);m2.add(d,b,parent(d,bn),'Natural exposed granite plates with split edges',granite)
  rear_leg_bindings(d,b,thigh,[(13,15.0,15.0),(30,12.9,13.6)],burnished,slate,granite,False,side)
  rear_leg_bindings(d,b,shin,[(10,11.7,12.3),(26,10.6,11.1)],burnished,slate,granite,True,side)
  bone_ring(d,b,foot,'Deep hide ankle fitting',hide_mat,[(0,-4,0,9,10),(0,2,0,11,11),(0,14,0,11,10),(0,18,0,8,9)],12,.1,True)
  foot_plate(d,b,toe,'Massive wide rock-soled hide boot',hide_mat,12,15,-13,7)
  foot_plate(d,b,toe,'Thick fractured iron and granite toe cap',granite,10.8,15,-4,8.8)
  m=Mesh()
  for j,x in enumerate([-6.5,0,6.5]):stone_chunk(m,(x,6,5.7),4.6,7.5,4,1760+j)
  m.add(d,b,parent(d,toe),'Three sculpted rock toe treads',slate)


def mountain():
 d,b=read(MODELS/'models/char/vorrak-ironskull.glb')
 d['nodes'][0]['name']='Mountain King • ancient sovereign of stone'
 d['nodes'][0]['scale']=[s*f for s,f in zip(d['nodes'][0]['scale'],(1.47,1.43,1.44))]
 hide(d,lambda n:'mesh' in n and n.get('name') not in (None,''))
 for i in d['skins'][0]['joints']:d['nodes'][i].setdefault('children',[])
 for i,col in [(4,'#382f26'),(5,'#85857c'),(6,'#655d4e'),(7,'#a8a08c'),(8,'#57564f'),(9,'#dabd82'),(10,'#ad936b'),(13,'#635c48'),(14,'#9f8d67')]:recolor(d,i,col)

 # Bright bronze over dark weathered granite. A custom sealed faceplate and crown
 # are one structure; the crown's low band rests on the helmet, rather than floating.
 iron=addmat(d,'Mountain sandstone-forged steel','#777c78',.67,.55)
 dark=addmat(d,'Mountain fractured slate','#485858',.96,.03)
 pale=addmat(d,'Mountain weathered exposed granite','#515a58',.96,.04)
 basalt=addmat(d,'Mountain dark basalt armor crags','#354449',.93,.04)
 edge=addmat(d,'Mountain weathered bronze ridge','#8c805c',.61,.62)
 jade=addmat(d,'Mountain glacial rune','#69dbcc',.35,.15,[.12,.55,.48])
 void=addmat(d,'Mountain visor shadow','#161f23',.8,0)
 hide_mat=addmat(d,'Mountain soot-brown and gray elk hide','#51463c',.97,.015)
 replace_mountain_body(d,b,hide_mat,dark,pale,basalt,edge,jade)
 head=parent(d,'Head');m=Mesh()
 rings(m,[(0,-9,2,11,13),(0,-4,2,14,14),(0,7,2,14.8,15.3),(0,17,0,14.7,13.7),(0,24,-1,10,9.8),(0,27,-1,5,5)],12,math.pi/12,(0,9,1))
 m.add(d,b,head,'Forged hewn angular mountain king closed helm',iron)
 prism(d,b,head,'Mountain visor continuous black recess',void,[(-10,8),(-9,13),(0,11),(9,13),(10,8),(0,6)],14.7,15.6)
 for side in [-1,1]:
  prism(d,b,head,'Mountain visor glacial eye',jade,[(side*2,9.2),(side*8.1,10.6),(side*8.3,9),(side*2,7.9)],15.65,15.8)
  prism(d,b,head,'Angular descending cheek guard',edge,[(side*3,7),(side*9,9),(side*11,4),(side*8,-7),(side*3,-5)],12.6,15.7)
 crown=Mesh();rings(crown,[(0,17,0,12.8,13.2),(0,19,0,13.3,13.6),(0,22,0,12.3,12.6)],24,math.pi/24,(0,20,0))
 crown.add(d,b,head,'Worn bronze fastening band around crown',edge);crown=Mesh()
 # Unequal rock spires crown the ring; shorter behind, taller at the brow.
 for k in range(8):
  a=2*math.pi*k/8;cx=10.5*math.sin(a);cz=10.5*math.cos(a);h=[12,7,4,5,7,4,5,8][k]
  rings(crown,[(cx,20,cz,3.4,3.8),(cx,23,cz,3.6,3.0),(cx*.95,24+h*.40,cz*.95,2.5,2.0),(cx*.90,23+h,cz*.90,.6,.8)],7,a,(cx,25,cz))
 crown.add(d,b,head,'Irregular attached eight-peak crag crown',dark)
 ornament(d,b,head,'Raised helmet central spine and sculpted brow',edge,[[(-10,13,12.2),(-6,15,15.2),(0,13.5,16), (6,15,15.2),(10,13,12.2)],[(0,13,15.4),(0,20,13.4),(0,26,7)]],.7)
 # Huge granite crown-cladding stands clear of the helmet, with the glacial
 # crystal between the brows and sculpted angular stone jaw wings.
 m=Mesh();m2=Mesh()
 for j,(pos,rad) in enumerate([((-11,8,10),(5,9,7)),((11,8,10),(5,9,7)),((-10,13,-10),(5,10,7)),((10,13,-10),(5,10,7)),((0,15,-13),(8,10,5)),((0,24,-2),(8,6,8))]):
  stone_chunk(m if j%2 else m2,pos,*rad,1780+j)
 m.add(d,b,head,'Hewn helmet slate relief and broad angular cheeks',dark);m2.add(d,b,head,'Stone planes carved across the helmet back',pale)
 prism(d,b,head,'Protective iron face jaw frame',edge,[(-7,8),(-2,7),(0,3),(2,7),(7,8),(8,0),(5,-5),(0,-8),(-5,-5),(-8,0)],15.2,16.6)
 prism(d,b,head,'Crown crystal between eyes',jade,[(0,14),(-2,18),(0,25),(2,18)],15,17)
 ornament(d,b,head,'Angular face respirator struts',dark,[[(-7,2,16.7),(-3,-2,17),(0,-3,17),(3,-2,17),(7,2,16.7)]],.8)
 # Distinct rectangular stone warhammer, held by original native closed grip.
 grip=parent(d,'Vorrak_Giant_Mace_Grip');m=Mesh()
 rings(m,[(0,.59,0,.20,.18),(0,.64,0,.37,.21),(0,.79,0,.37,.22),(0,.84,0,.20,.18)],8,math.pi/8,(0,.72,0))
 m.add(d,b,grip,'Monolithic split mountain warhammer',dark)
 m=Mesh();stone_chunk(m,(-.30,.73,.008),.10,.128,.19,114);stone_chunk(m,(.30,.73,.004),.11,.132,.19,115);m.add(d,b,grip,'Irregular protruding split quarry faces',pale)
 m=Mesh()
 for x in [-.25,.25]:
  rings(m,[(x,.612,0,.046,.192),(x,.66,0,.049,.225),(x,.79,0,.049,.225),(x,.827,0,.046,.192)],8,math.pi/8,(x,.72,0))
 m.add(d,b,grip,'Bronze bands locked round stone hammer',edge)
 ornament(d,b,grip,'Glacial fissure across hammer',jade,[[(-.17,.69,.214),(-.06,.75,.222),(.02,.70,.222),(.11,.76,.216),(.17,.74,.21)]],.011)
 remove_invisible_mesh_refs(d);write(OUT/'mountain-king.glb',d,clean_meshes(d,b))

def replace_knight_body(d,b,cloth,steel,rim,bonecol,shadow,light):
 # A revenant in old funerary iron: narrow sculptured torso, long strips of burial
 # wrapping and exposed segmented skeletal iron ribs. Never Braxton's quilt or tabard.
 bone_ring(d,b,'Hips','Decayed burial wrapping hip foundation',cloth,[(0,-20,0,15,12),(0,-8,0,19,14),(0,6,0,16,13),(0,12,0,15,13)],14,.13)
 bone_ring(d,b,'Spine02','Narrow funerary iron abdomen',steel,[(0,-11,0,15,13),(0,-2,0,16,13),(0,12,0,18,14),(0,18,0,19,15)],12,.15)
 bone_ring(d,b,'Spine01','Revenant sculpted pointed black breast shell',steel,[(0,-10,0,17,14),(0,-2,0,19,16),(0,10,0,23,19),(0,20,0,21,15),(0,25,0,16,13)],10,.2)
 bone_ring(d,b,'Spine','Funerary taper shoulder yoke in ancient steel',cloth,[(0,-4,0,19,14),(0,8,0,18,13),(0,16,0,11,11)],12,0,True)
 bone_ring(d,b,'neck','Raised segmented spectral collar',shadow,[(0,-6,0,10,10),(0,3,0,10.4,10.5),(0,11,0,9.1,10)],10)
 # Skeletal curved iron ribs form the breastplate itself, not the old gilt cuirass.
 body=parent(d,'Spine01');m=Mesh()
 for s in [-1,1]:
  for j in range(4):
   y=16-j*7;span=19-j*1.4
   tube(m,[(0,y-4,18),(s*6,y+2,21),(s*13,y+3,20),(s*span,y-1,14),(s*(span+1),y-5,8)],[1.1,1.9,2.0,1.5,.6])
 m.add(d,b,body,'Four pairs of prominent skeletal cast iron ribs',rim)
 m=Mesh()
 for j in range(5):
  y=-10+7*j;pr=[(-4,y-1),(0,y+4),(4,y-1),(0,y-5)]
  slab(m,pr,-14,-19.6)
 m.add(d,b,body,'Exposed plated spine running down back',bonecol)
 prism(d,b,body,'Pointed central funerary breast-keel',bonecol,[(-3,17),(0,24),(3,17),(4,-6),(0,-12),(-4,-6)],19,22)
 ornament(d,b,body,'Spectral narrow chest fracture',light,[[(-1,18,22.15),(1,10,22.15),(-1.5,2,22.15),(.8,-8,22.15)]],.55)
 # Separate narrow shoulder mantle with rough burnt folds flowing down the back,
 # clear of the skeleton breast and exposing its old funerary silver plate.
 shroud=Mesh();frays=Mesh()
 for k in [0,1,2,5,6,7]:
  x=(k-3.5)*4.1;ln=19+(k%3)*5
  p=[(x-3,11,-12),(x+3,11,-12),(x+3,1,-19),(x+2.4,-ln+3,-21),(x+1,-ln-1,-22),(x-2,-ln+4,-20),(x-3,2,-18)]
  face(shroud,[p[0],p[1],p[2],p[-1]]);face(shroud,[p[-1],p[2],p[3],p[5]]);face(shroud,[p[3],p[4],p[5]])
 shroud.add(d,b,parent(d,'Spine'),'Short torn funerary shoulder mantle',cloth)
 # Asymmetrical tattered shroud with nine ragged vertical linen strips, an open
 # frontal silhouette; layered at hip, each attached to native Hips.
 m=Mesh();trim=Mesh()
 for k in range(13):
  a=math.tau*k/13;ang=math.pi*.82+1.55*math.pi*k/12;w=3.0+1.3*(k%3);s=math.sin(ang);c=math.cos(ang);x=17*s;z=14*c
  # preserve visible armored legs; only cloth down back / sides, end unequal.
  ln=24+(k%4)*7;shift=3*math.sin(k*2.7)
  outline=[(x-w*c,-5,z+w*s),(x+w*c,-5,z-w*s),(x*1.1+w*c+shift,-ln+2,z*1.2-w*s),(x*1.13+shift,-ln-5-(k%3),z*1.24),(x*1.1-w*c+shift,-ln+3,z*1.2+w*s)]
  face(m,outline);face(m,list(reversed(outline)))
  tube(trim,[outline[0],outline[-1],outline[-2]],.35)
 m.add(d,b,parent(d,'Hips'),'Long irregular shredded slate burial shroud',cloth);trim.add(d,b,parent(d,'Hips'),'Torn silver thread and hem remnants',shadow)
 bone_ring(d,b,'Hips','Two heavy funerary iron waist rings',shadow,[(0,-5,0,17,13),(0,-2,0,19,15),(0,2,0,19,15),(0,5,0,17,13)],12)
 prism(d,b,parent(d,'Hips'),'Diamond iron grave clasp',rim,[(-3,0),(0,4),(3,0),(0,-4)],15,18)
 for side in ['Right','Left']:
  arm,fore,hand=(side+x for x in ['Arm','ForeArm','Hand'])
  u=d['nodes'][parent(d,fore)]['translation'][1];v=d['nodes'][parent(d,hand)]['translation'][1]
  bone_ring(d,b,arm,'Thin antique armor upper arm core',cloth,[(0,-5,0,8.5,8.5),(0,4,0,10,9),(0,15,0,9,7.5),(0,u+2,0,6,6.1)],14,.10,True)
  bone_ring(d,b,fore,'Fitted funeral wrap and vambrace',steel,[(0,-3,0,6.7,6.7),(0,1,0,7.7,7.2),(0,9,0,8,7.9),(0,v-3,0,5.4,5.7),(0,v+1,0,5.1,5.2)],10,.15)
  # Serrated shoulder fins on only the right; low overlapping shoulder iron on left.
  m=Mesh();m2=Mesh()
  for j in range(4 if side=='Right' else 3):
   y=j*4.2-3
   rings(m,[(0,y-2,0,10.2,10.2),(0,y,0,13-j,14-j),(0,y+3.3,0,10.3-j*.6,11-j*.5)],8,.25,(0,y,0))
   if side=='Right':tube(m2,[(0,y,11-j*.5),(0,y-3,17-j*.5),(0,y-7,20-j*.5)],[3.3,2.3,.35])
  m.add(d,b,parent(d,arm),'Layered dented funerary shoulder iron',steel);m2.add(d,b,parent(d,arm),'Unequal serrated ghostly shoulder spurs',rim)
  for y in [3,9,15,v-2]:
   bone_ring(d,b,fore,'Segmented grave-knight forearm hoops',rim,[(0,y-.8,0,7.2,7.2),(0,y+.8,0,7.2,7.2)],10)
  # Right hand retains the native closed gauntlet fitted to the hilt. Left
  # gets a new palm at the shield handle exactly (in shield frame below).
  if side=='Left':draw_gauntlet(d,b,hand,cloth,steel,.83)
  thigh,shin,foot,toe=(side+x for x in ['UpLeg','Leg','Foot','ToeBase'])
  u=d['nodes'][parent(d,shin)]['translation'][1];v=d['nodes'][parent(d,foot)]['translation'][1]
  bone_ring(d,b,thigh,'Charcoal wrapped thigh underlayer',cloth,[(0,-5,0,10,10),(0,9,0,10,10),(0,30,0,8,8),(0,u+3,0,7,7.1)],12,.13,True)
  bone_ring(d,b,shin,'Narrow iron skeletal greave',steel,[(0,-4,0,7.5,8),(0,3,0,9,9),(0,16,0,7.6,8),(0,v-3,0,6.3,7),(0,v+2,0,6.2,6.4)],10,.13)
  # Long central greave spine, with curved side shoulders and etched edge
  # ribs. Three fitted rows over the knee are actual layered bands, not decals.
  prism(d,b,parent(d,shin),'Raised longitudinal tapered crypt greave plate',steel,[(-7,-1),(-8,6),(-7,15),(-5,28),(0,37),(5,28),(7,15),(8,6),(7,-1),(0,-6)],-10.8,-6)
  m=Mesh()
  for x in [-1,1]:
   tube(m,[(x*6,-1,-10),(x*7,8,-11),(x*5,23,-11),(x*2,34,-9.9)],[.65,.85,.8,.3])
  tube(m,[(0,-5,-11),(0,7,-12),(0,22,-11.7),(0,36,-10.8)],[1.2,1.8,1.1,.4])
  m.add(d,b,parent(d,shin),'Carved and beveled triple greave ridges',rim)
  m=Mesh();rings(m,[(0,-5,0,8,8.8),(0,-2,0,10,11),(0,3,0,10,11),(0,7,0,8,8.8)],10,.16,(0,0,0));m.add(d,b,parent(d,shin),'Sculpted knee guard with rounded forged shell',steel)
  prism(d,b,parent(d,shin),'Bright raised keel on knee guard',rim,[(-3,0),(0,-4),(3,0),(2,4),(0,6),(-2,4)],-12,-9)
  prism(d,b,parent(d,thigh),'Long split casket-shaped thigh panel',steel,[(-6,4),(5,4),(8,14),(6,25),(0,30),(-7,25),(-8,14)],-13,-8)
  ornament(d,b,parent(d,thigh),'Two dark side edges on funeral armor',rim,[[(-6,5,-13.2),(-8,14,-13.2),(-6,24,-13.2),(0,30,-13.2)],[(5,5,-13.2),(8,14,-13.2),(6,24,-13.2),(0,30,-13.2)]],.57)
  bone_ring(d,b,foot,'Dark wrapped leather ankle boot',cloth,[(0,-4,0,6.8,7),(0,1,0,7.7,8),(0,13,0,8,8),(0,17,0,6,6.5)],10,.15)
  foot_plate(d,b,toe,'Pointed armored crypt boot',steel,8,12,-11,5.5)
  foot_plate(d,b,toe,'Mottled silver grave toe plate',rim,6.7,11.8,1.5,6.2)

def qapply(q,v):
 x,y,z,w=q;u=(x,y,z);a=cross(u,v);second=cross(u,a)
 return tuple(v[k]+2*w*a[k]+2*second[k] for k in range(3))


def knight():
 d,b=read(MODELS/'braxton.glb');d['nodes'][0]['name']='Hollow Knight • revenant of the broken oath'
 d['nodes'][0]['scale']=[s*1.11 for s in d['nodes'][0]['scale']]
 # Strip all donor visible body parts, including the underlying head that
 # previously poked through the mask. Keep only the original right-hand hilt
 # and the native closed gauntlet that seats it.
 grip=parent(d,'Braxton sword attached to closed gauntlet')
 closed=parent(d,'Closed_Gauntlet_Grip')
 allowed={j for j in d['nodes'][grip].get('children',[]) if not any(q in d['nodes'][j].get('name','') for q in ['blade','border'])}|set(d['nodes'][closed].get('children',[]))
 for n in d['nodes']:
  if 'children' in n:n['children']=[j for j in n['children'] if 'mesh' not in d['nodes'][j] or j in allowed]
 for i in d['skins'][0]['joints']:d['nodes'][i].setdefault('children',[])
 for i,col in [(2,'#352e2a'),(3,'#687a79'),(4,'#6a7774'),(8,'#827a65'),(12,'#382f2a')]:recolor(d,i,col)
 steel=addmat(d,'Hollow weathered black iron','#353e43',.59,.78)
 rim=addmat(d,'Hollow corroded silver bevel','#87999a',.58,.64)
 bone=addmat(d,'Hollow ancient carved mask','#7c8987',.61,.57)
 shadow=addmat(d,'Hollow empty eye socket','#091617',.9,0)
 light=addmat(d,'Hollow spectral sea-glass light','#7af1df',.36,.12,[.12,.75,.60])
 cloth=addmat(d,'Hollow decayed gray teal burial linen','#424e4d',.99,.015)
 replace_knight_body(d,b,cloth,steel,rim,bone,shadow,light)
 head=parent(d,'Head');m=Mesh()
 rings(m,[(0,-4,0,9.0,10.3),(0,0,0,11.8,11.9),(0,13,0,12.3,14.2),(0,23,-1,10.4,10.6),(0,28,-1,6.2,7.5),(0,30,-1,1.6,2.8)],28,math.pi/28,(0,11,0))
 soften(m,.53).add(d,b,head,'High pointed tarnished hollow helmet',steel)
 # Integrate the skull into the helmet itself: a sculpted multi-row panel
 # with beveled cheek/jaw transitions. The wide temple surfaces wrap rearward
 # rather than floating as an extruded flat plate.
 skull=Mesh()
 rows=[]
 for y,w,dz,c in [(19,7.6,11.1,14.8),(15.8,10.6,9.2,16.3),(11.4,10.5,9.5,16.8),(7.0,9.9,10.4,16.5),(3.0,7.8,10.6,17.0),(-2.5,5.4,9.2,15.5),(-5,3.4,9.5,13.1)]:
  row=[]
  for k in range(13):
   a=math.pi*(k/12-.5);row.append((w*math.sin(a),y,dz+(c-dz)*math.cos(a)))
  rows.append(row)
 for x,y in zip(rows,rows[1:]):
  for k in range(len(x)-1):face(skull,[x[k],x[k+1],y[k+1],y[k]],(0,10,0))
 # Cover narrow side seams with thin tapered side flanges into the shell.
 for row in (rows[0],rows[-1]):face(skull,row+[(0,row[0][1],7)],(0,10,0))
 soften(skull,.40).add(d,b,head,'Integrated curved hollow skull face with bevelled crown seams',bone)
 for s in [-1,1]:
  # Angled cheek flange wraps the helmet shell; no oversized extruded block.
  m=Mesh();outer=[(s*6,17,14.2),(s*11.0,15,10.8),(s*12.6,3,7.8),(s*7,-5,11.2),(s*5,-3,13.9),(s*8,7,14.7)]
  inner=[(x*.91,y,z-.85) for x,y,z in outer]
  face(m,outer,(0,10,0));face(m,inner,(0,10,0))
  for k in range(len(outer)):face(m,[outer[k],outer[(k+1)%len(outer)],inner[(k+1)%len(outer)],inner[k]],(0,10,0))
  m.add(d,b,head,'Tapered wrapping hollow cheek guard flange',steel)
  m=Mesh();face(m,[(s*1.8,13.5,17.15),(s*8.4,14.8,15.0),(s*7.8,10.7,15.3),(s*3.9,9.5,17.0)],(0,10,0));m.add(d,b,head,'Deep angular spectral eye socket',shadow)
  m=Mesh();face(m,[(s*2.9,12.7,17.3),(s*7.1,13.5,15.9),(s*6.7,11.6,16.05),(s*4,11.1,17.07)],(0,10,0));m.add(d,b,head,'Narrow luminous spectral eyes',light)
 prism(d,b,head,'Hollow nasal break',shadow,[(-1.7,9),(1.7,9),(2.5,5),(0,4),(-2.5,5)],16.6,17.08)
 ornament(d,b,head,'Mask jaw carved vertical teeth',shadow,[[(x,3,16.15),(x,-1.8,16.15)] for x in [-4,-2,0,2,4]],.38)
 # Tall broken crown ridge wrapping the helmet from side to side.
 crest=Mesh()
 for side in [-1,1]:
  # Two taller swept-back broken helmet fins form a single unmistakable outline.
  tube(crest,[(side*9,22,-3),(side*13,28,-7),(side*15,39 if side==1 else 31,-12),(side*12,43 if side==1 else 33,-17)],[3.1,3.6,2.2,.22 if side==1 else 1.2])
 crest.add(d,b,head,'Twin swept-back fractured helmet fins',steel)
 shield=parent(d,'Braxton left-hand mounted curved Bear shield')
 # The shield is rigid under LeftHand. Its recessed cross-grip center is
 # mathematically placed at the native palm center, so every pose shares
 # the exact same closed grip and no floating gap. Preserve front orientation.
 n=d['nodes'][shield];n['name']='Hollow Knight left-hand tomb ward with fixed grip'
 n['children']=[];scl=n['scale'][0];grip_center=(0,0,-.07)
 move=qapply(n['rotation'],[scl*x for x in grip_center])
 n['translation']=[v-m for v,m in zip((0,8,0),move)]
 # Black iron grip spans a real hand; leather forearm loops are not floating.
 ornament(d,b,shield,'Fixed steel cross-grip bracket',rim,[[ (0,-.145,.023),(0,-.145,-.072),(0,.145,-.072),(0,.145,.023)]],.014)
 m=Mesh();rings(m,[(0,-.10,-.072,.022,.022),(0,.10,-.072,.022,.022)],10,0,(0,0,-.072))
 m.add(d,b,shield,'Leather closed-hand ward handle',cloth)
 # Native left palm covers the handle; four knuckles curl around from the outer face.
 # Ward names deliberately do not opt into the game's automatic floating forearm
 # shield positioning: the closed hand and ward are one group throughout every move.
 m=Mesh()
 for y in [-.051,-.017,.017,.051]:
  tube(m,[(-.046,y,-.064),(-.035,y,-.045),(.014,y,-.037),(.042,y,-.065),(.023,y,-.101)],[.014,.018,.018,.016,.010])
 tube(m,[(-.04,-.07,-.09),(-.058,-.035,-.065),(-.049,.012,-.044)],[.019,.02,.016])
 m.add(d,b,shield,'Five fitted closed iron digits around ward grip',steel)
 # New long, notched grave-slab shield. Original grip remains; replace only visible shield plates.
 outline=[(-.23,.26),(-.13,.40),(.11,.40),(.24,.24),(.23,.03),(.18,-.09),(.23,-.23),(.12,-.44),(0,-.53),(-.16,-.42),(-.23,-.25),(-.20,-.05)]
 prism(d,b,shield,'Tombstone shaped fractured ward',steel,outline,.025,.115)
 inset=[(-.19,.24),(-.11,.35),(.09,.35),(.20,.21),(.19,.03),(.14,-.09),(.18,-.22),(.09,-.40),(0,-.48),(-.13,-.38),(-.19,-.23),(-.16,-.05)]
 prism(d,b,shield,'Dark sea-glass inset ward field',addmat(d,'Hollow deep shadow ward field','#253c3e',.8,.25),inset,.115,.124)
 ornament(d,b,shield,'Corroded tomb ward rim',rim,[[(*v,.127) for v in outline+[outline[0]]]],.016)
 m=Mesh()
 # Two separate angular arcs have obvious breaks on both sides. No tail.
 for arc in [(35,165),(215,345)]:
  pts=[(.145*math.cos(math.radians(arc[0]+(arc[1]-arc[0])*k/8)),.12+.153*math.sin(math.radians(arc[0]+(arc[1]-arc[0])*k/8)),.141) for k in range(9)]
  tube(m,pts,.018)
 m.add(d,b,shield,'Two severed arcs of the luminous broken ring',light)
 prism(d,b,shield,'Broken sword hilt in shattered ring',rim,[(-.014,-.113),(.014,-.113),(.014,-.06),(.055,-.06),(.055,-.034),(.016,-.034),(.018,.045),(-.012,.026),(-.017,-.034),(-.055,-.034),(-.055,-.06),(-.014,-.06)],.13,.145)
 prism(d,b,shield,'Displaced snapped sword blade',rim,[(.025,.07),(.057,.058),(.066,.155),(.045,.198),(.024,.16)],.13,.145)
 # New larger tapering jagged blade mounted on the original handle; no change to hands.
 grip=parent(d,'Braxton sword attached to closed gauntlet')
 prism(d,b,grip,'Hollow oathbreaker chipped great blade',steel,[(-.043,.086),(-.065,.20),(-.064,.59),(-.043,.74),(-.057,.84),(0,1.12),(.057,.84),(.045,.72),(.064,.59),(.065,.20),(.043,.086)],-.018,.018)
 prism(d,b,grip,'Long luminous spectral fuller',light,[(-.010,.20),(-.007,.94),(0,1.04),(.008,.94),(.010,.20)],.019,.022)
 ornament(d,b,grip,'Hollow silver chipped bevels',rim,[[(-.043,.086,.020),(-.065,.20,.020),(-.064,.59,.020),(-.043,.74,.020),(-.057,.84,.020),(0,1.12,.020)],[(.043,.086,.020),(.065,.20,.020),(.064,.59,.020),(.045,.72,.020),(.057,.84,.020),(0,1.12,.020)]],.006)
 remove_invisible_mesh_refs(d);write(OUT/'hollow-knight.glb',d,clean_meshes(d,b))

def witch_ragged_clothes(d,b,cloth,light_cloth,dark_cloth,fray,obs,brass,ember):
 # A nomadic volcanic prophetess, not a Char noble: broad torn ash shawl,
 # two asymmetrical lengths of cloth and jagged sleeves with bare hands.
 # Native leggings and boots remain covered everywhere under the torn layers.
 for i in [cloth,light_cloth,dark_cloth,fray]:d['materials'][i]['doubleSided']=True
 # New textured silhouette around her waist using segmented, slashed skirt
 # panels attached to the hip, with the leg rig free beneath them.
 hips=parent(d,'Hips');m=Mesh()
 rings(m,[(0,-.20,0,.20,.15),(0,-.09,0,.21,.155),(0,.02,0,.19,.145),(0,.125,0,.16,.13)],14,.1,(0,-.04,0));m.add(d,b,hips,'Ashen layered wrap waist foundation',cloth)
 # Two naturally uneven cloth layers with continuous seams and broad scalloped
 # folds. Jagged ends are defined by a shared vertex ring, not two coplanar
 # overlaid panels; separate outer hem triangles never fight for depth.
 for outer in [False,True]:
  m=Mesh();hem=Mesh();rng=random.Random(810+outer)
  count=34
  rows=[[],[],[],[],[],[]]
  for k in range(count):
   theta=math.tau*(k+.38*outer)/count;back=max(0,-math.cos(theta));fold=1+.11*math.cos(theta*8)+.03*math.sin(theta*4)
   base_len=(.50 + .30*back + .06*math.sin(theta*2.3)) if outer else (.66+.17*back)
   length=base_len+rng.uniform(-.07,.06)-(.11 if k%4==1 and outer else 0)
   top=.02 if outer else -.09
   rx=.231 if outer else .208;rz=.172 if outer else .156
   for row,(y,fl) in zip(rows,[(top,1),(-length*.20,1.07),(-length*.49,1.14),(-length*.78,1.23),(-length+.045,1.29),(-length,1.33)]):
    row.append((math.sin(theta)*rx*fl*fold,y,math.cos(theta)*rz*fl*fold))
  for j,(x,y) in enumerate(zip(rows,rows[1:])):
   mesh=hem if j==len(rows)-2 else m
   for k in range(count):
    nextk=(k+1)%count;face(mesh,[x[k],x[nextk],y[nextk],y[k]],(0,-.25,0))
  # Inner turned lip is actual cloth thickness, not a single sheet edge.
  for k in range(count):
   j=(k+1)%count;p=rows[-1][k];q=rows[-1][j];pi=(p[0]*.98,p[1]+.011,p[2]*.98);qi=(q[0]*.98,q[1]+.011,q[2]*.98)
   face(hem,[p,q,qi,pi],(0,-.25,0))
  soften(m,.53).add(d,b,hips,'Asymmetric scorched ragged dress layers' if outer else 'Short split underrobe',light_cloth if outer else dark_cloth)
  hem.add(d,b,hips,'Continuous deep burnt fabric hem and irregular tears',fray)
 # Obsidian-and-copper corset replaces the donor's sculpted breastplate.
 sp=parent(d,'Spine01');m=Mesh()
 rings(m,[(0,-.12,0,.153,.135),(0,-.04,0,.152,.148),(0,.045,0,.193,.153),(0,.105,0,.168,.128)],14,.12,(0,.01,0))
 m.add(d,b,sp,'Obsidian cracked corset stays',obs)
 prism(d,b,sp,'Split chest pendant volcanic relic',brass,[(-.046,.05),(0,.095),(.046,.05),(.025,-.063),(0,-.084),(-.025,-.063)],.139,.159)
 prism(d,b,sp,'Heated heart shard set into chest pendant',ember,[(-.021,.04),(0,.07),(.021,.04),(0,-.055)],.160,.169)
 for s in [-1,1]:
  ornament(d,b,sp,'Layered obsidian corset fracture trims',fray,[[(s*.155,.07,.08),(s*.10,.025,.144),(s*.06,-.08,.144)]],.008)
 # Ragged winglike shoulder shawl, a single open-front collar with broad
 # torn scallops. Overlapping cowl-free cloth hangs free at the shoulder edges.
 shoulder=parent(d,'Spine');m=Mesh();hem=Mesh()
 rng=random.Random(233)
 rows=[[],[],[],[]]
 count=27
 for k in range(count):
  theta=math.pi*.24+math.pi*1.52*k/(count-1);l=.10+.12*max(0,-math.cos(theta))+.05*(k%3)/2+rng.uniform(-.025,.03)
  for row,(y,x,z) in zip(rows,[(.05,.125,.104),(.005,.221,.16),(-l+.027,.273,.211),(-l,.285,.219)]):
   row.append((math.sin(theta)*x,y,math.cos(theta)*z))
 for j,(x,y) in enumerate(zip(rows,rows[1:])):
  mesh=hem if j==2 else m
  for k in range(count-1):face(mesh,[x[k],x[k+1],y[k+1],y[k]],(0,0,0))
 m.add(d,b,shoulder,'Broad ragged ash-gray shoulder shawl',light_cloth);hem.add(d,b,shoulder,'Scorched irregular shawl edge',fray)
 # Shorter torn cloth tassels at back, not a solid cloak.
 mantle=parent(d,'Mantle');m=Mesh();hem=Mesh()
 for j in range(5):
  x=(j-2)*.071;len_=.38+.13*((j+2)%3)
  p=[(x-.044,.04,-.025),(x+.044,.04,-.025),(x+.042,-.25,-.063),(x+.025,-len_+.06,-.085),(x-.002,-len_,-.102),(x-.025,-len_+.035,-.06),(x-.034,-.25,-.048)]
  face(m,[p[0],p[1],p[2],p[-1]]);face(m,[p[-1],p[2],p[3],p[5]]);face(hem,[p[3],p[4],p[5]])
 m.add(d,b,mantle,'Shredded split charcoal rear strips',dark_cloth);hem.add(d,b,mantle,'Burnt ends of severed mantle strips',fray)
 # Bell sleeves pulled down over the forearm rather than Nyra's fitted mail.
 for side in ['Left','Right']:
  arm=parent(d,side+'Arm');vector=d['nodes'][parent(d,side+'ForeArm')]['translation'];m=Mesh()
  oriented_shell(m,(0,0,0),vector,[(-.15,.078,.079),(.17,.095,.084),(.52,.106,.095),(.75,.121,.11)],16,0,22+(side=='Right'))
  m.add(d,b,arm,'Torn ash-fabric bell sleeve',light_cloth if side=='Left' else cloth)
  m=Mesh();oriented_shell(m,(0,0,0),vector,[(.75,.121,.11),(.98,.13,.12)],16,.043,25+(side=='Right'))
  m.add(d,b,arm,'Burnt jagged sleeve ends',fray)


def witch():
 d,b=read(MODELS/'models/char/nyra.glb');d['nodes'][0]['name']='Ash Witch • keeper of the volcanic ruins'
 d['nodes'][0]['scale']=[1.02,1.05,1.02]
 hide(d,lambda n:any(x in (n.get('name') or '') for x in ['House Char','Round sun girdle clasp','Gold sun earring','Set ruby earring','Draped raven-red stitched hood','Deep oxblood cloth hood lining','Hood 0 wide crimson sewn border','Hood 0 raised rolled hem detail','Hood 1 wide crimson sewn border','Hood 1 raised rolled hem detail','Closed stitched hood crown apex','Sculpted curling gilt staff prong','Raised twisted bronze filigree at staff prong','Gold curved leaf terminal','Forged spiral of blood staff gilding','Ruby seat gold central stem','Gilded ruby socket','Great faceted blood-red ruby orb','swept wavy hair ribbon','Full pleated coal-black ankle length robe','Crimson woven robe hem','Raised rust-gold hem thread','Fine textile lower robe edging','Pointed charcoal tabard','Crimson embroidered tabard edge','Fine embroidered crimson tabard herringbone','Full-length red folded mantle','Mantle hand-stitched crimson edge panel','Herringbone mantle embroidery','Mantle crimson rolled hem','Rich crimson rounded layered shoulder mantle','Rolled silk shoulder mantle hem','Embroidered rounded mantle bottom band','Contoured overlapping hip tasset','Tasset forged rolled edge','Antique brass tasset rivet','Anatomically fitted blackened breastplate','Gunmetal raised chest seam','High standing black robe collar','Gunmetal collar roll','Black mantle neckline','Fitted layered leather girdle','Antique bronze girdle edge']))
 # Pale ash-stained skin, weathered smoky white hair, burnt linen, dark copper.
 for i,col in [(0,'#c2b8ac'),(1,'#6e6254'),(2,'#b28f6d'),(3,'#64584d'),(4,'#514c48'),(5,'#67574e'),(6,'#b4aba0'),(7,'#514842'),(8,'#9f6b4e'),(9,'#8e6a47'),(10,'#634531'),(11,'#ff9e37'),(12,'#c4bcb0'),(13,'#756c5e'),(14,'#bd914c'),(15,'#c0ab9f'),(17,'#a67c65')]:recolor(d,i,col)
 # Nyra's pigment map couples hair and face. Pull the hair lighter without bleaching facial detail.
 texture_gray(d,b,16,'#343a40','#d3d6d5')
 if d['materials'][6].get('pbrMetallicRoughness',{}).get('baseColorTexture'):texture_gray(d,b,6,'#211916','#8a5140');recolor(d,6,'#b5a59b')
 if d['materials'][7].get('pbrMetallicRoughness',{}).get('baseColorTexture'):texture_gray(d,b,7,'#1a171a','#746d63');recolor(d,7,'#9f9790')
 for mesh in d['meshes']:
  for prim in mesh['primitives']:
   if prim.get('material') in [0,4,6,7,8,12,15,16,17]:prim['attributes'].pop('COLOR_0',None)
 recolor(d,0,'#b9b5ae');recolor(d,17,'#b9b5ae');recolor(d,12,'#929a9e');d['materials'][11]['emissiveFactor']=[.85,.26,.045]
 obs=addmat(d,'Ash Witch obsidian glass','#3d302a',.54,.3)
 brass=addmat(d,'Ash Witch worn copper','#996243',.56,.62)
 ember=addmat(d,'Ash Witch volcanic ember','#ffad52',.28,.15,[.9,.22,.035])
 ash=addmat(d,'Ash Witch ashen hair highlights','#92989a',.87,.02)
 hair_mid=addmat(d,'Ash Witch dark ash hair roots','#747d81',.91,.01)
 hair_alt=addmat(d,'Ash Witch silver ash hair locks','#b2babd',.88,.02)
 # A forged flared tiara surrounds the front and sides of the fitted hood.
 head=parent(d,'Head');m=Mesh()
 # Local female skeleton is already in meters. Burner circlet follows skull.
 rings(m,[(0,.104,-.02,.113,.116),(0,.123,-.02,.116,.120),(0,.139,-.02,.109,.114)],24,0,(0,.12,-.02))
 m.add(d,b,head,'Ash Witch hammered copper hood circlet',brass)
 # Three obsidian horn-shaped peaks and a central live ember, all attached to band.
 spikes=Mesh()
 for side in [-1,1]:
  for j in range(3):
   x=side*(.06+j*.021);z=.064-j*.039
   tube(spikes,[(x,.137,z),(side*(abs(x)+.026),.211,z-.021),(side*(abs(x)+.052),.28+j*.022,z-.05),(side*(abs(x)+.032),.34+j*.014,z-.088)],[.022,.026,.017,.0018])
 rings(spikes,[(0,.132,.105,.036,.014),(0,.19,.10,.035,.017),(0,.27,.082,.018,.012),(0,.305,.065,.002,.005)],7,0,(0,.20,.1))
 spikes.add(d,b,head,'Seven-pronged sweeping obsidian crown',obs)
 # Long, loose pale hair strands frame her face instead of the ordinary mage hood.
 scalp=Mesh();scalp.scalp((0,.023,-.026),(.151,.182,.166),.95,2.78);scalp.add(d,b,head,'Fully fitted swept ash-colored scalp',hair_mid)
 hair=Mesh();hair2=Mesh();rng=random.Random(316)
 # Sculpt the crown rather than leaving an untextured scalp surface. Locks
 # curve over the top and sweep down/back, matching the lower strands.
 for k in range(34):
  a=math.tau*k/34;end=.99+1.58*(1-math.cos(a))/2
  points=[]
  for j in range(8):
   t=j/7;th=.10+(end-.10)*t;aa=a+.16*math.sin(math.pi*t)
   points.append((.155*math.sin(th)*math.sin(aa),.023+.187*math.cos(th),-.026+.169*math.sin(th)*math.cos(aa)))
  tube(hair if k%4 else hair2,points,[.004,.009,.011,.012,.011,.010,.006,.001])
 for side in [-1,1]:
  for k in range(14):
   x=side*(.090+rng.uniform(-.011,.023));z=-.030-rng.uniform(0,.135);end=-.18-rng.uniform(0,.07)
   tube(hair if k%3 else hair2,[(x,.085,z),(side*(abs(x)+.020),.01,z-.005),(side*(abs(x)+.025),-.092,z+.012),(side*(abs(x)+.003),end,z-.018)],[.009,.016,.015,.001])
 for k in range(23):
  a=math.pi/2+math.pi*k/22;x=.150*math.sin(a);z=-.026+.161*math.cos(a);end=-.19-rng.uniform(0,.115)
  tube(hair if k%3 else hair2,[(x*.78,.120,z*.73),(x,.02,z),(x*1.09,-.115,z-.013),(x*.85,end,z-.06)],[.012,.017,.014,.001])
 hair.add(d,b,head,'Individually shaped flowing ashen hair locks',ash)
 hair2.add(d,b,head,'Fine individual silvered ash hair strands',hair_alt)
 # Large, broken volcanic crescent mounted around a living ember on the staff.
 grip=parent(d,'RightHand');flame=Mesh()
 for side in [-1,1]:
  tube(flame,[(.01,.31,.03),(.01+side*.085,.39,.03),(.01+side*.14,.53,.03),(.01+side*.097,.66,.025),(.01+side*.032,.73,.005)],[.026,.035,.037,.025,.002])
 flame.add(d,b,grip,'Obsidian crescent staff crown',obs)
 m=Mesh();rings(m,[(.01,.38,.03,.004,.005),(.01,.44,.03,.048,.041),(.01,.51,.03,.065,.055),(.01,.63,.03,.027,.024),(.01,.69,.03,.003,.003)],7,0,(.01,.51,.03));m.add(d,b,grip,'Large suspended molten volcanic crystal',ember)
 ornament(d,b,grip,'Molten fractures on obsidian staff crown',ember,[[(-.065,.405,.056),(-.117,.52,.056),(-.075,.635,.046)],[(.085,.405,.056),(.136,.52,.056),(.095,.635,.046)]],.009)
 prism(d,b,head,'Crown central molten teardrop',ember,[(-.022,.159),(0,.195),(.022,.159),(0,.137)],.118,.126)
 # Custom charcoal, dusty ash, off-white wrap layers with scorched hems.
 cloth=addmat(d,'Witch worn gray charcoal woven linen','#60686a',.97,0)
 light_cloth=addmat(d,'Witch pale ash-stained outer linen','#858b87',.95,0)
 dark_cloth=addmat(d,'Witch ragged black volcanic undercloth','#454d4e',.97,0)
 fray=addmat(d,'Witch burnt black hems and frayed seams','#292f32',.99,0)
 for i in range(len(d['nodes'])):d['nodes'][i].setdefault('children',[])
 witch_ragged_clothes(d,b,cloth,light_cloth,dark_cloth,fray,obs,brass,ember)
 # F2: omit the loose orange cuff entirely. The accepted native bare hand
 # and its fitted sleeve end remain; no floating ring or new accessory.
 remove_invisible_mesh_refs(d);write(OUT/'ash-witch.glb',d,clean_meshes(d,b))

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 mountain();knight();witch()
 for q in sorted(OUT.glob('*.glb')):print(q.name,q.stat().st_size)

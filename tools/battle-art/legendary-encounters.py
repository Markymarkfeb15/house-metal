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
 r=random.Random(seed);x,y,z=c;rs=[]
 for level,sh in [(-.84,.72),(-.43,1.0),(.42,.92),(.91,.45)]:
  rs.append([(x+rx*sh*math.sin(k*math.tau/7)*r.uniform(.84,1.15)+rx*.09*level,y+ry*(level+r.uniform(-.12,.12)),z+rz*sh*math.cos(k*math.tau/7)*r.uniform(.88,1.14)) for k in range(7)])
 for a,b in zip(rs,rs[1:]):
  for k in range(7):face(m,[a[k],a[(k+1)%7],b[(k+1)%7],b[k]],c)
 face(m,rs[0],c);face(m,rs[-1],c)

def mountain():
 d,b=read(MODELS/'models/char/vorrak-ironskull.glb')
 d['nodes'][0]['name']='Mountain King • ancient sovereign of stone'
 d['nodes'][0]['scale']=[s*1.18 for s in d['nodes'][0]['scale']]
 hide(d,lambda n:any(x in (n.get('name') or '') for x in ['Raised solid crimson solar insignia','Vorrak_Heavy_Mace_Head','Vorrak_Fantasy_Forged_Mace_Ornament']))
 for i,col in [(4,'#382f26'),(5,'#85857c'),(6,'#655d4e'),(7,'#a8a08c'),(8,'#57564f'),(9,'#dabd82'),(10,'#ad936b'),(13,'#635c48'),(14,'#9f8d67')]:recolor(d,i,col)
 texture_gray(d,b,7,'#303b41','#808987');texture_gray(d,b,9,'#4a4640','#b4a88d')
 # Bright bronze over dark weathered granite. A custom sealed faceplate and crown
 # are one structure; the crown's low band rests on the helmet, rather than floating.
 iron=addmat(d,'Mountain sandstone-forged steel','#777c78',.67,.55)
 dark=addmat(d,'Mountain fractured slate','#485858',.96,.03)
 pale=addmat(d,'Mountain weathered exposed granite','#515a58',.96,.04)
 basalt=addmat(d,'Mountain dark basalt armor crags','#354449',.93,.04)
 edge=addmat(d,'Mountain weathered bronze ridge','#8c805c',.61,.62)
 jade=addmat(d,'Mountain glacial rune','#69dbcc',.35,.15,[.12,.55,.48])
 void=addmat(d,'Mountain visor shadow','#161f23',.8,0)
 head=parent(d,'Head');m=Mesh()
 rings(m,[(0,-7,2,9.8,11),(0,-3,3,11.3,12),(0,8,2,12.8,14.4),(0,18,1,12,13.2),(0,23,1,9.8,10.1),(0,26,0,6,6),(0,27,0,2,2)],28,math.pi/28,(0,9,1))
 soften(m,.53).add(d,b,head,'Forged mountain king fitted helmet',iron)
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
 # Ancient mountain emblem, heraldically neutral.
 sp=parent(d,'Spine01')
 prism(d,b,sp,'Three mountain peaks embossed bronze badge',edge,[(-10,0),(-5,8),(0,2),(5,11),(10,0)],21.0,22.1)
 ornament(d,b,sp,'Glacial seams in mountain badge',jade,[[(-8,1,22.25),(-5,6,22.25),(-2,2,22.25)],[(0,1,22.25),(5,9,22.25),(8,2,22.25)]],.38)
 # Additional overlapping slate plates are wide but not spiky. They follow the shoulders.
 for bone in ['RightArm','LeftArm']:
  p=parent(d,bone);m=Mesh()
  for k in range(3):
   y=2+4*k
   rings(m,[(0,y-2,0,11.8,12.8),(0,y,0,15.7-k*.8,16.0-k*.8),(0,y+2.4,0,13.3,13.1)],9,.2,(0,y,0))
  m.add(d,b,p,'Layered irregular boulder pauldrons',dark)
  # Stone growth wraps the shoulder at the surface, with a taller crag on one side.
  rock=Mesh();rock2=Mesh()
  for j,(pos,radii) in enumerate([((0,3,12),(9,6,6)),((-9,4,6),(6,8,5)),((9,4,6),(7,7,6)),((0,5,-11),(8,6,6)),((10,7,-5),(6,6,6))]):
   stone_chunk(rock if j%2 else rock2,pos,*radii,830+j+(0 if bone=='RightArm' else 50))
  if bone=='LeftArm':stone_chunk(rock2,(0,1,-13),7,12,7,812)
  rock.add(d,b,p,'Dark crag formations on fitted shoulder',basalt);rock2.add(d,b,p,'Pale fracture planes on uneven pauldrons',pale)
 # Torso has asymmetric raised basalt panels around the bronze peak sigil.
 sp=parent(d,'Spine01');stone=Mesh()
 for j,(pos,radii) in enumerate([((-12,4,15),(7,8,4)),((12,4,15),(7,8,4)),((-10,-5,16),(7,5,3)),((10,-5,16),(7,5,3))]):
  stone_chunk(stone,pos,*radii,900+j)
 stone.add(d,b,sp,'Four asymmetric granite cuirass slabs',basalt)
 ornament(d,b,sp,'Glacial fissures between the granite chest slabs',jade,[[(-17,8,18),(-13,2,20),(-10,3,20),(-8,-3,18)],[(17,8,18),(13,2,20),(10,3,20),(8,-3,18)]],.48)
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
 remove_invisible_mesh_refs(d);write(OUT/'mountain-king.glb',d,b)

def knight():
 d,b=read(MODELS/'braxton.glb');d['nodes'][0]['name']='Hollow Knight • revenant of the broken oath'
 d['nodes'][0]['scale']=[s*1.11 for s in d['nodes'][0]['scale']]
 # The knight is not of House Metal; remove the bear and its ornamental crest.
 hide(d,lambda n:any(x in (n.get('name') or '') for x in ['Rounded Braxton sallet crown','Bright brow rim','Beveled forged brow ring','Recessed black visor slit','House Metal bear embossed shield artwork','Symmetric intact raised shield lozenge','Braxton long silver sword blade','Decorative bright blade border']))
 texture_gray(d,b,0,'#131b20','#a9b2b5')
 for i,col in [(6,'#41484c'),(7,'#858c8b'),(8,'#827a65'),(9,'#262c30'),(10,'#1d353b'),(11,'#233e43'),(12,'#382f2a'),(13,'#081416')]:recolor(d,i,col)
 steel=addmat(d,'Hollow weathered black iron','#353e43',.59,.78)
 rim=addmat(d,'Hollow corroded silver bevel','#87999a',.58,.64)
 bone=addmat(d,'Hollow ancient carved mask','#7c8987',.61,.57)
 shadow=addmat(d,'Hollow empty eye socket','#091617',.9,0)
 light=addmat(d,'Hollow spectral sea-glass light','#7af1df',.36,.12,[.12,.75,.60])
 head=parent(d,'Head');m=Mesh()
 rings(m,[(0,-4,0,9.0,10.3),(0,0,0,11.8,11.9),(0,13,0,12.3,14.2),(0,23,-1,10.4,10.6),(0,28,-1,6.2,7.5),(0,30,-1,1.6,2.8)],28,math.pi/28,(0,11,0))
 soften(m,.53).add(d,b,head,'High pointed tarnished hollow helmet',steel)
 prism(d,b,head,'Sculpted angular hollow-skull mask',bone,[(-10,15),(-7,18),(0,19),(7,18),(10,15),(9,7),(6,4),(5,-2),(0,-4),(-5,-2),(-6,4),(-9,7)],9.4,14.6)
 for s in [-1,1]:
  prism(d,b,head,'Recessed helmet side cheek flange',steel,[(s*6,17),(s*10.9,14),(s*11.5,3),(s*7,-5),(s*5,-3),(s*8,7)],8.5,13.9)
  prism(d,b,head,'Deep empty carved eye hollow',shadow,[(s*1.6,13.5),(s*8.5,15),(s*8.0,10.5),(s*4,9.5)],14.65,15.0)
  prism(d,b,head,'Hollow luminous spectral eyes',light,[(s*2.9,12.8),(s*7.1,13.5),(s*6.6,11.5),(s*4,11.2)],15.02,15.15)
 prism(d,b,head,'Hollow nasal break',shadow,[(-1.7,9),(1.7,9),(2.5,5),(0,4),(-2.5,5)],14.65,15.0)
 ornament(d,b,head,'Mask jaw carved vertical teeth',shadow,[[(x,3,14.8),(x,-1.8,14.8)] for x in [-4,-2,0,2,4]],.38)
 # Tall broken crown ridge wrapping the helmet from side to side.
 crest=Mesh()
 for side in [-1,1]:
  # Two taller swept-back broken helmet fins form a single unmistakable outline.
  tube(crest,[(side*9,22,-3),(side*13,28,-7),(side*15,39 if side==1 else 31,-12),(side*12,43 if side==1 else 33,-17)],[3.1,3.6,2.2,.22 if side==1 else 1.2])
 crest.add(d,b,head,'Twin swept-back fractured helmet fins',steel)
 sp=parent(d,'Spine01')
 ornament(d,b,sp,'Carved skeletal breastplate ribs',rim,[[(s*2,10,21),(s*8,6,22),(s*14,7,17)] for s in [-1,1]]+[[(s*3,2,21),(s*9,-1,21),(s*13,1,17)] for s in [-1,1]],.9)
 shield=parent(d,'Braxton left-hand mounted curved Bear shield')
 # New long, notched grave-slab shield. Original grip remains; replace only visible shield plates.
 d['nodes'][shield]['children']=[j for j in d['nodes'][shield]['children'] if 'leather arm loop' in (d['nodes'][j].get('name') or '')]
 outline=[(-.23,.26),(-.13,.40),(.11,.40),(.24,.24),(.23,.03),(.18,-.09),(.23,-.23),(.12,-.44),(0,-.53),(-.16,-.42),(-.23,-.25),(-.20,-.05)]
 prism(d,b,shield,'Tombstone shaped fractured shield',steel,outline,.025,.115)
 inset=[(-.19,.24),(-.11,.35),(.09,.35),(.20,.21),(.19,.03),(.14,-.09),(.18,-.22),(.09,-.40),(0,-.48),(-.13,-.38),(-.19,-.23),(-.16,-.05)]
 prism(d,b,shield,'Dark sea-glass inset shield field',addmat(d,'Hollow deep shadow shield field','#253c3e',.8,.25),inset,.115,.124)
 ornament(d,b,shield,'Corroded grave-shield rim',rim,[[(*v,.127) for v in outline+[outline[0]]]],.016)
 ornament(d,b,shield,'Spectral broken oath shield mark',light,[[(-.12,.09,.133),(-.03,.17,.135),(.10,.12,.133)],[(.10,.12,.133),(.13,-.01,.133),(.02,-.10,.13)],[(-.05,-.11,.13),(-.12,-.025,.133),(-.12,.09,.133)]],.012)
 ornament(d,b,shield,'Runic downward shield cracks',light,[[(-.02,-.10,.132),(-.01,-.16,.132),(.025,-.23,.132),(-.01,-.31,.132)]],.009)
 # Ghostly skeletal chains across the body and a war-torn shoulder mantle.
 sp=parent(d,'Spine01')
 chains=Mesh()
 for side in [-1,1]:
  for j in range(5):
   x=side*(4+2.5*j);y=12-j*2.8;z=20-abs(x)*.12
   pts=[(x+1.7*math.cos(k*math.tau/16),y+2.3*math.sin(k*math.tau/16),z+.8*math.sin(2*k*math.tau/16)) for k in range(17)]
   tube(chains,pts,.38)
 chains.add(d,b,sp,'Ancient broken oath chainwork on breastplate',rim)
 # New larger tapering jagged blade mounted on the original handle; no change to hands.
 grip=parent(d,'Braxton sword attached to closed gauntlet')
 prism(d,b,grip,'Hollow oathbreaker chipped great blade',steel,[(-.043,.086),(-.065,.20),(-.064,.59),(-.043,.74),(-.057,.84),(0,1.12),(.057,.84),(.045,.72),(.064,.59),(.065,.20),(.043,.086)],-.018,.018)
 prism(d,b,grip,'Long luminous spectral fuller',light,[(-.010,.20),(-.007,.94),(0,1.04),(.008,.94),(.010,.20)],.019,.022)
 ornament(d,b,grip,'Hollow silver chipped bevels',rim,[[(-.043,.086,.020),(-.065,.20,.020),(-.064,.59,.020),(-.043,.74,.020),(-.057,.84,.020),(0,1.12,.020)],[(.043,.086,.020),(.065,.20,.020),(.064,.59,.020),(.045,.72,.020),(.057,.84,.020),(0,1.12,.020)]],.006)
 remove_invisible_mesh_refs(d);write(OUT/'hollow-knight.glb',d,b)

def witch():
 d,b=read(MODELS/'models/char/nyra.glb');d['nodes'][0]['name']='Ash Witch • keeper of the volcanic ruins'
 d['nodes'][0]['scale']=[1.02,1.05,1.02]
 hide(d,lambda n:any(x in (n.get('name') or '') for x in ['House Char','Round sun girdle clasp','Gold sun earring','Set ruby earring','Draped raven-red stitched hood','Deep oxblood cloth hood lining','Hood 0 wide crimson sewn border','Hood 0 raised rolled hem detail','Hood 1 wide crimson sewn border','Hood 1 raised rolled hem detail','Closed stitched hood crown apex','Sculpted curling gilt staff prong','Raised twisted bronze filigree at staff prong','Gold curved leaf terminal','Forged spiral of blood staff gilding','Ruby seat gold central stem','Gilded ruby socket','Great faceted blood-red ruby orb']))
 # Pale ash-stained skin, weathered smoky white hair, burnt linen, dark copper.
 for i,col in [(0,'#c2b8ac'),(1,'#6e6254'),(2,'#b28f6d'),(3,'#64584d'),(4,'#514c48'),(5,'#67574e'),(6,'#b4aba0'),(7,'#514842'),(8,'#9f6b4e'),(9,'#8e6a47'),(10,'#634531'),(11,'#ff9e37'),(12,'#c4bcb0'),(13,'#756c5e'),(14,'#bd914c'),(15,'#c0ab9f'),(17,'#a67c65')]:recolor(d,i,col)
 # Nyra's pigment map couples hair and face. Pull the hair lighter without bleaching facial detail.
 texture_gray(d,b,16,'#49382f','#d9bba2')
 if d['materials'][6].get('pbrMetallicRoughness',{}).get('baseColorTexture'):texture_gray(d,b,6,'#211916','#8a5140');recolor(d,6,'#b5a59b')
 if d['materials'][7].get('pbrMetallicRoughness',{}).get('baseColorTexture'):texture_gray(d,b,7,'#1a171a','#746d63');recolor(d,7,'#9f9790')
 for mesh in d['meshes']:
  for prim in mesh['primitives']:
   if prim.get('material') in [4,6,7,8,12]:prim['attributes'].pop('COLOR_0',None)
 d['materials'][11]['emissiveFactor']=[.85,.26,.045]
 obs=addmat(d,'Ash Witch obsidian glass','#3d302a',.54,.3)
 brass=addmat(d,'Ash Witch worn copper','#996243',.56,.62)
 ember=addmat(d,'Ash Witch volcanic ember','#ffad52',.28,.15,[.9,.22,.035])
 ash=addmat(d,'Ash Witch ashen hair highlights','#6e675e',.87,.02)
 hair_mid=addmat(d,'Ash Witch dark ash hair roots','#655c53',.91,.01)
 hair_alt=addmat(d,'Ash Witch silver ash hair locks','#8b8171',.88,.02)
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
 scalp=Mesh();scalp.scalp((0,.019,-.024),(.142,.177,.150),.86,2.45);scalp.add(d,b,head,'Fully fitted swept ash-colored scalp',hair_mid)
 hair=Mesh();hair2=Mesh();rng=random.Random(316)
 # Sculpt the crown rather than leaving an untextured scalp surface. Locks
 # curve over the top and sweep down/back, matching the lower strands.
 for k in range(34):
  a=math.tau*k/34;end=.91+1.38*(1-math.cos(a))/2
  points=[]
  for j in range(8):
   t=j/7;th=.10+(end-.10)*t;aa=a+.16*math.sin(math.pi*t)
   points.append((.145*math.sin(th)*math.sin(aa),.019+.179*math.cos(th),-.024+.151*math.sin(th)*math.cos(aa)))
  tube(hair if k%4 else hair2,points,[.004,.009,.011,.012,.011,.010,.006,.001])
 for side in [-1,1]:
  for k in range(14):
   x=side*(.090+rng.uniform(-.011,.023));z=-.030-rng.uniform(0,.115);end=-.18-rng.uniform(0,.07)
   tube(hair if k%3 else hair2,[(x,.085,z),(side*(abs(x)+.020),.01,z-.005),(side*(abs(x)+.025),-.092,z+.012),(side*(abs(x)+.003),end,z-.018)],[.009,.016,.015,.001])
 for k in range(23):
  a=math.pi/2+math.pi*k/22;x=.120*math.sin(a);z=-.024+.142*math.cos(a);end=-.19-rng.uniform(0,.115)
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
 # New asymmetric ash mantle badges replace the house insignia.
 sp=parent(d,'Spine01');prism(d,b,sp,'Obsidian volcanic sigil plate',obs,[(-.057,-.02),(0,.056),(.057,-.02),(0,-.065)],.181,.195)
 prism(d,b,sp,'Burning ember sigil',ember,[(-.022,-.013),(0,.025),(.02,-.013),(0,-.04)],.196,.20)
 # Fitted copper wrist sigil; left hand conjures a small glowing cinder as part of its pose.
 palm=parent(d,'LeftHand');d['nodes'][palm].setdefault('children',[]);m=Mesh();rings(m,[(0,-.023,.01,.035,.03),(0,-.009,.01,.043,.032),(0,.011,.01,.035,.03)],10,0,(0,-.009,.01));m.add(d,b,palm,'Copper cinder-channel wrist cuff',brass)
 remove_invisible_mesh_refs(d);write(OUT/'ash-witch.glb',d,b)

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 mountain();knight();witch()
 for q in sorted(OUT.glob('*.glb')):print(q.name,q.stat().st_size)

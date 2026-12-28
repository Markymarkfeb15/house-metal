#!/usr/bin/env python3
"""Rebuild the twelve identity-bound native outlaw commanders using the existing shared rigs.
No external models or textures. Outlaw portrait order is the authoritative identity order.
Hair, face proportions, armor and scarf colors are individually authored rather than random.
"""
import copy, json, math, random, re, struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
MODELS=ROOT/'assets/battle3d/models/outlaws'
# model, hair style/color, beard style, face width/height, complexion, mantle, leather, metal, rank
DATA=[
 ('brigand-axe','tousled','#392116','none',.94,1.06,'#c89876','#65513a','#68452e','#77706b',1),
 ('officer-woman','wavy','#261d18','none',.98,1.08,'#c18f71','#5d3028','#57402e','#8b7770',1),
 ('brigand-mace','waves','#201a16','goatee',1.02,1.03,'#a36d49','#5a5033','#6c4831','#716a60',1),
 ('chief-northern','curls','#a34b26','short',1.12,.95,'#ce9679','#785440','#573726','#777775',1),
 ('chief-lowland','long','#a59a86','long',1.05,1.05,'#bf9174','#837052','#60432c','#85817a',2),
 ('officer-woman','cropped','#3b2b24','none',.91,1.05,'#bf9279','#654a37','#685040','#7e716a',2),
 ('brigand-mace','bald','#211813','full',1.12,.99,'#73492f','#703a30','#634634','#81766f',2),
 ('brigand-axe','hood','#34251b','short',.99,1.12,'#b78361','#62513b','#644731','#756e63',2),
 ('chief-northern','long','#c4b9a7','long',1.05,1.10,'#c29679','#8f8267','#615240','#89847d',3),
 ('officer-woman','longwaves','#231914','none',.98,1.07,'#c39773','#743d31','#684a32','#91867c',3),
 ('chief-lowland','wavy','#33241c','full',1.1,1.02,'#b9896a','#62342a','#6a4a35','#89827c',3),
 ('brigand-mace','bald','#a29887','full',1.13,.98,'#bf8b6e','#4d4035','#66513e','#85827a',3),
]
def c3(hex):
 v=[int(hex[i:i+2],16)/255 for i in (1,3,5)]
 return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]+[1.]
def tone(hex,f):
 return '#'+''.join(f'{max(0,min(255,int(int(hex[i:i+2],16)*f))):02x}' for i in (1,3,5))
def read(path):
 b=path.read_bytes(); n,=struct.unpack_from('<I',b,12)
 return json.loads(b[20:20+n]),bytearray(b[28+n:])
def write(path,d,b):
 d['buffers'][0]['byteLength']=len(b)
 j=json.dumps(d,separators=(',',':')).encode();j+=b' '*(-len(j)%4);b+=b'\0'*(-len(b)%4)
 path.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+b)
def material(d,name,color,rough=.88,metal=0):
 d['materials'].append(dict(name=name,pbrMetallicRoughness=dict(baseColorFactor=c3(color),roughnessFactor=rough,metallicFactor=metal)))
 return len(d['materials'])-1
def append_accessor(d,b,values,components,ctype=5126,target=34962):
 fmt={5126:'f',5123:'H'}[ctype]; b+=b'\0'*(-len(b)%4);offset=len(b)
 flat=[v for val in values for v in val] if components>1 else values
 b.extend(struct.pack('<'+fmt*len(flat),*flat))
 d['bufferViews'].append(dict(buffer=0,byteOffset=offset,byteLength=len(b)-offset,target=target))
 a=dict(bufferView=len(d['bufferViews'])-1,componentType=ctype,count=len(values),type={1:'SCALAR',3:'VEC3'}[components])
 if components>1: a.update(min=[min(x[i] for x in values) for i in range(components)],max=[max(x[i] for x in values) for i in range(components)])
 d['accessors'].append(a);return len(d['accessors'])-1
def vec_sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a):
 l=math.sqrt(sum(x*x for x in a));return tuple(x/(l or 1) for x in a)
class Mesh:
 def __init__(self):self.v=[];self.i=[];self.n=[]
 def ring(self,points,normals):
  start=len(self.v);self.v.extend(points);self.n.extend(normals);return start
 def join(self,a,b,k):
  for m in range(k):
   n=(m+1)%k;self.i.extend([a+m,b+m,a+n,a+n,b+m,b+n])
 def strand(self,points,width,sides=7):
  prev=None
  for j,(p,r) in enumerate(zip(points,width)):
   if j==0:t=norm(vec_sub(points[1],p))
   elif j==len(points)-1:t=norm(vec_sub(p,points[j-1]))
   else:t=norm(vec_sub(points[j+1],points[j-1]))
   u=norm(cross(t,(0,0,1) if abs(t[2])<.95 else (1,0,0)));v=cross(t,u)
   nn=[tuple(math.cos(2*math.pi*k/sides)*a+math.sin(2*math.pi*k/sides)*q for a,q in zip(u,v)) for k in range(sides)]
   cur=self.ring([tuple(q+r*a for q,a in zip(p,z)) for z in nn],nn)
   if prev is not None:self.join(prev,cur,sides)
   prev=cur
 def scalp(self,center,radii,front=.98,back=2.0):
  prev=None;K=36
  # front +z; the cap extends down behind the ears and stops above eyes.
  for j in range(13):
   p=[];n=[]
   for k in range(K):
    a=2*math.pi*k/K;theta=(.008+(j/12)*(front+(back-front)*(1-math.cos(a))/2))
    xyz=(math.sin(theta)*math.sin(a),math.cos(theta),math.sin(theta)*math.cos(a));p.append(tuple(c+r*x for c,r,x in zip(center,radii,xyz)));n.append(norm(tuple(x/r for x,r in zip(xyz,radii))))
   cur=self.ring(p,n)
   if prev is not None:self.join(prev,cur,K)
   prev=cur
 def add(self,d,b,parent,name,mat):
  if not self.v:return
  po=append_accessor(d,b,self.v,3); no=append_accessor(d,b,self.n,3); idx=append_accessor(d,b,self.i,1,5123,34963)
  d['meshes'].append(dict(name=name,primitives=[{'attributes':{'POSITION':po,'NORMAL':no},'indices':idx,'material':mat}]))
  n=dict(name=name,mesh=len(d['meshes'])-1);d['nodes'].append(n);d['nodes'][parent]['children'].append(len(d['nodes'])-1)
def graft(d,b,donor,select,colors,scale=1.):
 """Copy only selected bone-attached native rigid meshes. Both rigs share the
 authored twenty-four joints; existing skin, animations and props stay intact."""
 src,raw=read(MODELS/(donor+'.glb'))
 b.extend(b'\0'*(-len(b)%4));base=len(b);b.extend(raw)
 fallback=d['buffers'][1]['byteLength'];d['buffers'][1]['byteLength']+=src['buffers'][1]['byteLength']
 mats={};views={};accs={};meshes={}
 def access(a):
  if a in accs:return accs[a]
  obj=copy.deepcopy(src['accessors'][a]);old=obj['bufferView']
  if old not in views:
   view=copy.deepcopy(src['bufferViews'][old])
   view['byteOffset']=view.get('byteOffset',0)+(base if view['buffer']==0 else fallback)
   if view.get('extensions',{}).get('EXT_meshopt_compression'):
    e=view['extensions']['EXT_meshopt_compression'];e['byteOffset']=e.get('byteOffset',0)+base
   views[old]=len(d['bufferViews']);d['bufferViews'].append(view)
  obj['bufferView']=views[old];accs[a]=len(d['accessors']);d['accessors'].append(obj);return accs[a]
 def mesh(m):
  if m in meshes:return meshes[m]
  obj=copy.deepcopy(src['meshes'][m])
  for p in obj['primitives']:
   p['attributes']={n:access(a) for n,a in p['attributes'].items()}
   if 'indices' in p:p['indices']=access(p['indices'])
   mat=p['material']
   if mat not in mats:
    v=copy.deepcopy(src['materials'][mat]);v['pbrMetallicRoughness']['baseColorFactor']=c3(colors[1 if 'tips' in v['name'].lower() else 0]);v['name']='Recovered outlaw '+v['name']
    mats[mat]=len(d['materials']);d['materials'].append(v)
   p['material']=mats[mat]
  meshes[m]=len(d['meshes']);d['meshes'].append(obj);return meshes[m]
 parents={j:i for i,n in enumerate(src['nodes']) for j in n.get('children',[])}
 for i,n in enumerate(src['nodes']):
  if 'mesh' not in n or not select(n['name']):continue
  p=src['nodes'][parents[i]]['name'];dest=next((j for j,x in enumerate(d['nodes']) if x.get('name')==p),None)
  if dest is None:continue
  obj=copy.deepcopy(n);obj['name']='Recovered outlaw '+obj['name'];obj['mesh']=mesh(obj['mesh'])
  if 'scale' in obj:obj['scale']=[x*scale for x in obj['scale']]
  if 'translation' in obj:obj['translation']=[x*scale for x in obj['translation']]
  d['nodes'][dest].setdefault('children',[]).append(len(d['nodes']));d['nodes'].append(obj)
def create(i):
 source,hair,hcol,beard,fw,fh,skin,cloth,leather,metal,rank=DATA[i]
 d,b=read(MODELS/(source+'.glb'));r=random.Random(73821+i); head=next(j for j,n in enumerate(d['nodes']) if n.get('name')=='Head');spine=next(j for j,n in enumerate(d['nodes']) if n.get('name')=='Spine01')
 d['nodes'][0]['name']=f'Outlaw portrait {i:02d} native commander'
 d['nodes'][0]['scale']=[d['nodes'][0]['scale'][0]*(1.03 if rank==1 else 1.06 if rank==2 else 1.10)]*3
 def change_material(m,color):
  p=m.setdefault('pbrMetallicRoughness',{});p['baseColorFactor']=c3(color)
 for m in d['materials']:
  name=m.get('name','').lower()
  if 'fur' in name or 'bearskin' in name:change_material(m,tone(cloth,.75 if 'tips' not in name else 1.12))
  elif re.search(r'\bskin\b|complexion|flesh',name):change_material(m,skin)
  elif re.search(r'\bhair\b|beard|\bbrows?\b',name):change_material(m,hcol)
  elif any(q in name for q in ['cloth','wool','scarf','hood','cloak','sash','linen']) and not any(q in name for q in ['hose','gambeson','undershirt','linen fold']):change_material(m,cloth if 'dark' not in name else tone(cloth,.67))
  elif 'leather' in name and not any(q in name for q in ['boot','sole','grip','belt']):change_material(m,leather)
  elif ('steel' in name or 'iron' in name or 'plate' in name) and not any(q in name for q in ['forged','worn bright','edge','maul']):change_material(m,metal)
 # Preserve rig animation. Individual sculpt proportions affect all facial parts as a cohesive whole.
 h=d['nodes'][head];keep=[]
 for j in h['children']:
  n=d['nodes'][j];name=n.get('name','').lower()
  if 'mesh' not in n:keep.append(j);continue
  oldheadwear=any(q in name for q in ['helmet','nasal','cheek side panel','neck curtain','headscarf','scarf tied','scarf short','headband','cropped beneath','crown hair','hair bun','temple hair','beard','mustache','hood'])
  if oldheadwear:
   if hair=='hood' and 'hood' in name:keep.append(j)
   continue
  p=n.get('translation',[0,0,0]);n['translation']=[p[0]*fw,9+(p[1]-9)*fh,p[2]];s=n.get('scale',[1,1,1]);n['scale']=[s[0]*fw,s[1]*fh,s[2]]
  keep.append(j)
 h['children']=keep
 # Female officer prop meshes are retained only for the sword. The base is native
 # female geometry, not a male head recolor. Strip the officer crest for neutral outlaws.
 if source=='officer-woman':
  for n in d['nodes']:
   n['children']=[k for k in n.get('children',[]) if not d['nodes'][k].get('name','').startswith('Officer raised central crest')]+[] if 'children' in n else n.get('children',[])
  for n in d['nodes']:
   if not n.get('children'):n.pop('children',None)
 hm=[material(d,f'Outlaw {i:02d} hair {k}',tone(hcol,v)) for k,v in enumerate([.78,1.,1.2,1.35])]
 if hair not in ('bald','hood'):
  hairmesh=Mesh();long=hair in ('long','longwaves','wavy');cropped=hair=='cropped';curls=hair=='curls'
  rc=(11.5*fw,(17.0 if source=='officer-woman' else 14.7)*fh,14.0)
  yc=10.2 if source=='officer-woman' else 9.;hairmesh.scalp((-.8,yc,.2),rc,.78 if cropped else .83,2.08 if not long else 2.35)
  hairmesh.add(d,b,head,'Sculpted scalloped crown hair foundation',hm[0])
  locks=[Mesh() for _ in range(3)]
  # Layer flowing directional locks on the crown. Each is a shaped volumetric
  # taper with a subtle tone shift, not a painted face or flat billboard.
  count=28 if cropped else 42
  for k in range(count):
   a=2*math.pi*k/count;theta0=r.uniform(.10,.38);end=.95+(1.95 if long else 1.70-1.03)*(1-math.cos(a))/2
   if long:end=min(2.1,.96+.9*(1-math.cos(a))/2)
   points=[]
   for j in range(6):
    t=j/5;th=theta0+(end-theta0)*t;aa=a+(.25 if hair=='tousled' else .14)*math.sin(math.pi*t)+(.10*math.sin(9*t+a) if curls else 0)
    points.append((-.8+(rc[0]+.5)*math.sin(th)*math.sin(aa),yc+(rc[1]+.4)*math.cos(th),.2+(rc[2]+.5)*math.sin(th)*math.cos(aa)))
   width=r.uniform(.9,2.1)*(0.64 if cropped else 1.4 if curls else 1)
   locks[k%3].strand(points,[.4,width,width,width*.82,width*.52,.06])
  if hair in ('tousled','waves','wavy','longwaves','curls'):
   for k in range(12 if curls else 7):
    x=-8+16*k/(11 if curls else 6);q=r.uniform(-2,2);dy=r.uniform(2,5)
    # Thick irregular locks curling forward and sideways rather than a straight fringe.
    locks[k%3].strand([(x*.70,22.4,6.5),(x+q,24.0,9.5),(x+q+2,21.8,13.0),(x+q+1,17.0-dy*.35,12.4),(x+q-1,15.7-dy*.45,11.9)],[.8,2.3,2.0,1.3,.1])
  if long:
   for k in range(20):
    a=math.pi/2+math.pi*k/19;ln=r.uniform(18,28) if hair in ('long','longwaves') else r.uniform(12,22)
    x=-.8+(11.5*fw)*math.sin(a);z=.2+13.5*math.cos(a)
    points=[(x,15,z),(x*1.08,9,z-.5),(x*.98+r.uniform(-2,2),4,z-1),(x*1.13,15-ln,z-2)]
    locks[k%3].strand(points,[.95,1.9,1.65,.12])
  for k,m in enumerate(locks):m.add(d,b,head,f'Individual swept natural hair locks {k}',hm[k+1])
 if beard!='none':
  beards=[Mesh() for _ in range(3)]; length={'goatee':4,'short':7.5,'full':12,'long':17}[beard]
  if beard!='goatee':
   # Full cheeks sweeping down to a tapered, shaped beard, leaving the lips open.
   for k in range(17):
    a=-1+2*k/16;x=a*8.4*fw-.5;start=4+5*abs(a);z=11.5-1.6*abs(a)
    pts=[(x,start,z),(x*.96,-.1,z+1.6),(x*.72,-length*.55,z+2.4),(x*.55,-length*(1-.36*abs(a)),z+.9)]
    beards[k%3].strand(pts,[.8,2.0 if beard in ('full','long') else 1.7,1.6,.1])
  else:
   for k in range(7):
    x=-3+6*k/6;beards[k%3].strand([(x,2,10.6),(x,0,12),(x*.55,-length,11.5)],[.8,1.4,.1])
  for sign in [-1,1]:
   beards[1].strand([(-.5,6.4,12.1),(sign*3,6.35,12.1),(sign*5,5.2,11.3),(sign*5.7,3.7,10.7)],[.35,1.05,.8,.1])
  for k,m in enumerate(beards):m.add(d,b,head,f'Individually shaped {beard} beard locks {k}',hm[k+1])
 # Rank increases through armor and recognizable silhouettes; distinct palette and
 # shoulder mantle variations retain brigand styling across regions.
 if rank>=2 and source!='chief-northern' and i not in (4,9,11):
  # Spine01 origin is sternum below the shoulders. The fixed rough pelts wrap
  # the rear shoulder surface, not the arms, preserving rig movement.
  fur=[Mesh(),Mesh()];fm=[material(d,'Weathered trophy pelt',tone(cloth,.88)),material(d,'Trophy pelt light tips',tone(cloth,1.38))]
  for k in range(26 if rank==2 else 40):
   a=math.pi*.25+math.pi*1.50*k/(25 if rank==2 else 39)
   # x/z circular drape around back and sides; no fur across central face
   x=26*math.sin(a);z=12*math.cos(a)-3
   if z>3:continue
   l=r.uniform(4,11 if rank==3 else 7);fur[k%2].strand([(x*.78,29,z*.8),(x,24,z),(x*1.08,24-l,z-1)],[1.1,3 if rank==3 else 2.3,.12])
  for k,m in enumerate(fur):m.add(d,b,spine,f'Rank {rank} asymmetric rough trophy mantle {k}',fm[k])
 if i in (4,9,11):
  graft(d,b,'chief-northern',lambda label: 'bearskin' in label.lower() or 'tapered drooping' in label.lower(),[tone(cloth,.78),tone(cloth,1.23)],{4:.93,9:.84,11:1.04}[i])
 write(MODELS/f'chief-person-{i:02d}.glb',d,b)
if __name__=='__main__':
 import sys
 for i in (map(int,sys.argv[1:]) if sys.argv[1:] else range(12)):create(i)

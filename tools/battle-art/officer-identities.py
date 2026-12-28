#!/usr/bin/env python3
"""Officer head variants for the 32 canonical illustrated busts. Eight native
gender-consistent groups, four heads each; all three officer weapons share
each group's same humanoid rig and all retain house-colour masks.
"""
import copy, json, math, random, re, struct, sys, types
from pathlib import Path
# Tiny local GLB mesh builder. Kept here so the enemy-officer art can reproduce
# independently while the separate outlaw commander branch is being reviewed.
ROOT=Path(__file__).resolve().parents[2]
MODELS=ROOT/'assets/battle3d/models/outlaws'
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
m=types.SimpleNamespace(MODELS=MODELS,c3=c3,tone=tone,read=read,write=write,material=material,Mesh=Mesh)
GROUPS=[[0,1,3,4],[5,7,8,9],[11,12,13,15],[16,17,19,20],[21,23,24,25],[27,28,29,31],[2,6,10,14],[18,22,26,30]]
DETAILS=[
 ('#bb9478','#49382d','cropped','stubble',1.03,1.00),('#77523d','#292421','bald','full',1.07,.99),('#d8b08c','#a65e39','bun','none',.97,1.02),('#ad8b72','#77736e','swept','moustache',1.05,1.03),
 ('#c8a88d','#353231','swept','none',.96,1.08),('#c9a17d','#b49b6e','cropped','short',1.09,.98),('#b99a7a','#443a32','bun','none',.95,1.06),('#80583f','#322a24','curls','none',1.02,1.04),
 ('#c3a08b','#bcb9b2','swept','long',1.08,1.04),('#a17c60','#342c24','swept','full',1.10,.99),('#8d624a','#312829','braid','none',.99,1.06),('#c19f82','#6b503a','tousled','none',.94,1.08),
 ('#ca9a7e','#905c40','cropped','scar',1.05,1.02),('#b58d6d','#323034','knot','moustache',1.00,1.05),('#d3ae91','#806d53','pixie','none',.94,1.01),('#a78062','#3e342e','waves','goatee',1.03,1.06),
 ('#b39479','#b7b1a7','swept','none',1.04,1.05),('#c5a080','#a16943','cropped','full',1.11,.98),('#d4ad90','#a45c36','pixie','none',.97,1.02),('#946c51','#35302b','bald','moustache',1.05,1.03),
 ('#af8c6d','#625d56','waves','full',1.10,1.0),('#c8ab8c','#b1a17f','long','none',.97,1.06),('#b69277','#77736c','braid','none',1.02,1.04),('#805b45','#342c25','bald','goatee',1.04,1.01),
 ('#b19075','#75624d','bald','full',1.10,.97),('#bd997f','#3a322a','swept','sideburns',.98,1.08),('#835a41','#392c24','curls','none',1.00,1.03),('#af8a70','#5c5349','knot','goatee',1.02,1.07),
 ('#c6a183','#a46c4a','cropped','scar',.99,1.07),('#aa856e','#5b5043','waves','moustache',1.07,1.04),('#d6b392','#c1ab83','braid','none',.95,1.08),('#a17a5b','#392d24','bald','full',1.13,.99)
]
def create(g):
 ids=GROUPS[g];source='officer-woman' if g>=6 else 'officer-man'
 d,b=m.read(m.MODELS/(source+'.glb'));d['nodes'][0]['name']=f'Officer native identity group {g}'
 idx=lambda q:next(i for i,x in enumerate(d['nodes']) if x.get('name')==q and x.get('mesh') is None)
 head=idx('Head');neck=idx('neck')
 originals=[i for i in d['nodes'][head]['children'] if 'mesh' in d['nodes'][i] and not any(q in d['nodes'][i]['name'].lower() for q in ['helmet','hair','bun'])]
 necks=[i for i in d['nodes'][neck]['children'] if 'mesh' in d['nodes'][i]]
 d['nodes'][head]['children']=[i for i in d['nodes'][head]['children'] if 'mesh' not in d['nodes'][i]]
 d['nodes'][neck]['children']=[i for i in d['nodes'][neck]['children'] if 'mesh' not in d['nodes'][i]]
 # Distinct armor profiles between groups, neutral house masks untouched.
 allnodes=d['nodes'][:]
 for n in allnodes:
  name=n.get('name','').lower()
  if 'cloak' in name and 'scale' in n:
   a=n['scale'];n['scale']=[a[0]*[.92,1.03,1.12,.90,1.,1.08,.82,1.03][g],a[1]*[.82,.96,1.18,1.1,.85,1.25,.95,1.12][g],a[2]]
  if 'pauldron' in name and 'scale' in n:
   a=n['scale'];n['scale']=[a[0]*[.87,1.02,.90,1.10,.93,1.05,.82,.91][g],a[1],a[2]]
  if 'crest' in name and 'scale' in n:
   n['scale']=[x*[.89,1.0,.72,1.1,.80,1.15,.85,1.12][g] for x in n['scale']]
 for l,identity in enumerate(ids):
  skin,hair,hstyle,beard,fw,fh=DETAILS[identity];rnd=random.Random(11691+identity);tag=f'Look{l} '
  matmap={};meshmap={}
  def coremat(old):
   if old in matmap:return matmap[old]
   obj=copy.deepcopy(d['materials'][old]);name=obj['name'].lower();p=obj.setdefault('pbrMetallicRoughness',{})
   if re.search(r'\bskin\b',name):p['baseColorFactor']=m.c3(m.tone(skin,.80 if 'shaded' in name else 1.0))
   if re.search(r'\bbrows?\b',name):p['baseColorFactor']=m.c3(hair)
   if 'lips' in name:p['baseColorFactor']=m.c3(m.tone(skin,.58))
   obj['name']=f'Officer {identity:02d} '+obj['name'];matmap[old]=len(d['materials']);d['materials'].append(obj);return matmap[old]
  def clone(i,parent):
   n=copy.deepcopy(d['nodes'][i]);n['name']=tag+n['name'];old=n['mesh']
   if old not in meshmap:
    obj=copy.deepcopy(d['meshes'][old])
    for p in obj['primitives']:p['material']=coremat(p['material'])
    meshmap[old]=len(d['meshes']);d['meshes'].append(obj)
   n['mesh']=meshmap[old]
   # Keep all facial features in the same affine head shape. Eye meshes are
   # already local-space while quantized facial components have translations.
   p=n.get('translation',[0,0,0]);n['translation']=[p[0]*fw,11*(1-fh)+p[1]*fh,p[2]] if parent==head else p
   sc=n.get('scale',[1,1,1]);n['scale']=[sc[0]*fw,sc[1]*fh,sc[2]] if parent==head else sc
   d['nodes'][parent]['children'].append(len(d['nodes']));d['nodes'].append(n)
  for i in originals:clone(i,head)
  for i in necks:clone(i,neck)
  mats=[m.material(d,f'Officer {identity:02d} sculpt hair tone {k}',m.tone(hair,f)) for k,f in enumerate([.72,1.,1.18])]
  if hstyle!='bald':
   female=g>=6;rx=(9.9 if female else 11.0)*fw;ry=15.7*fh;rz=12.3;yc=11.1
   scalp=m.Mesh();front={'cropped':.85,'pixie':.9,'swept':.88,'curls':.90,'waves':1.00,'tousled':.98,'long':.99,'bun':.81,'braid':.80,'knot':.75}[hstyle]
   scalp.scalp((-1,yc,-.8),(rx,ry,rz),front,2.08 if hstyle in ('long','waves','bun','braid') else 1.97);scalp.add(d,b,head,tag+'shaped scalp',mats[0])
   locks=[m.Mesh(),m.Mesh()]
   for j in range(32):
    a=2*math.pi*j/32;points=[]
    for k in range(6):
     t=k/5;end=front+.9*(1-math.cos(a))/2;th=.11+(end-.11)*t;da=.3*math.sin(math.pi*t)+(0.14*math.sin(t*11+a) if hstyle in ('waves','curls','tousled') else 0)
     points.append((-1+(rx+.7)*math.sin(th)*math.sin(a+da),yc+(ry+.4)*math.cos(th),-.8+(rz+.7)*math.sin(th)*math.cos(a+da)))
    wid=rnd.uniform(.7,1.55)*(1.3 if hstyle=='curls' else 1.0);locks[j%2].strand(points,[.45,wid,wid,wid*.82,wid*.5,.08])
   if hstyle in ('waves','tousled','swept','pixie','curls'):
    for j in range(7):
     x=-7+14*j/6;dy=rnd.uniform(0,3);locks[j%2].strand([(x*.52,24.0,5),(x+1.2,25.5,8.7),(x+2.1,22.0,10.0),(x+2.1,17.0-dy,10.1)],[.55,2.0,1.5,.08])
   if hstyle=='long':
    for j in range(15):
     a=math.pi*.5+math.pi*j/14;x=-1+rx*math.sin(a);z=-.8+rz*math.cos(a);locks[j%2].strand([(x,17,z),(x*1.05,9,z-1),(x*1.12,3,z-1),(x*.99,-4-rnd.uniform(0,4),z-2)],[.65,1.8,1.7,.08])
   if hstyle in ('bun','braid','knot'):
    # Native tied hair behind the head with interwoven plaits following the skull.
    for j in range(11):
     a=2*math.pi*j/11;xx=3.4*math.cos(a);yy=3.3*math.sin(a);locks[j%2].strand([(xx,13+yy,-10.8),(xx*1.18,13+yy*1.10,-14.1),(xx*.68,13+yy*.72,-17.0)],[.5,1.6,.12])
    if hstyle=='braid':
     for side in [-1,1]:
      for j in range(8):
       y=19-j*2.1;x=-1+side*(rx*.8+.6*math.sin(j*2.0));locks[j%2].strand([(x,y,0),(x+side*1.1,y-.6,-2.2),(x,y-1.6,-4.5)],[.65,1.55,.1])
   for j,z in enumerate(locks):z.add(d,b,head,tag+'shaped hair locks '+str(j),mats[j+1])
  if beard!='none':
   z=m.Mesh()
   if beard=='scar':
    # Slight reddish raised slash, anatomically seated across the cheek.
    z.strand([(6.3,15.6,7.1),(5.7,13.4,9.0),(6.8,11.4,8.8),(5.8,9.4,9.6)],[.15,.35,.27,.05]);ma=m.material(d,'Officer healed scar','#8d5949')
   else:
    ma=mats[1];length={'stubble':1.8,'short':5,'full':9,'long':13,'moustache':0,'goatee':4,'sideburns':2}[beard]
    if length:
     count=11 if beard in ('goatee','sideburns') else 17
     for j in range(count):
      a=-1+2*j/(count-1)
      if beard=='sideburns' and abs(a)<.7:continue
      x=a*(3.5 if beard=='goatee' else 8.5)*fw-.8;y=5.6+abs(a)*4.6;zz=9.1-1.6*abs(a)
      z.strand([(x,y,zz),(x*.95,3,zz+1.3),(x*.72,3-length*.65,zz+2),(x*.55,3-length,zz+1.5)],[.65,1.6 if length>3 else 1.05,1.25 if length>3 else .65,.08])
    if beard!='sideburns':
     for sig in [-1,1]:z.strand([(-.7,8.7,9.8),(sig*2.8,8.35,10.4),(sig*4.8,7.6,10),(sig*5.7,6.4,9.7)],[.25,.95,.75,.08])
   z.add(d,b,head,tag+'individual facial hair or scar',ma)
 m.write(m.MODELS/f'officer-identity-{g}.glb',d,b)

if __name__=='__main__':
 for g in (map(int,sys.argv[1:]) if sys.argv[1:] else range(8)):create(g)

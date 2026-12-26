#!/usr/bin/env python3
"""Generate original farm variants using game-owned base farmstead GLBs and native still baker.
Requires Pillow/numpy/scipy and Node Three/esbuild/Playwright; TOOLS_PATH and CHROME_PATH may point to local tooling.
"""
import copy,hashlib,json,math,os,random,shutil,struct,subprocess,tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import label,binary_dilation
ROOT=Path(__file__).resolve().parents[2]
TYPES=['fallow','corn','wheat','garden','cattle','goats','corncattle','wheatgoats','gardengoats'];COW_TYPES=('cattle','corncattle');GOAT_TYPES=('goats','wheatgoats','gardengoats');ANIMAL_TYPES=COW_TYPES+GOAT_TYPES;MIXED_TYPES=('corncattle','wheatgoats','gardengoats');SEASONS=['green','autumn','snow'];PPM=23
def quat_y(a):return [0,math.sin(a/2),0,math.cos(a/2)]
def mul(q,p):
 x,y,z,w=q;a,b,c,d=p
 return [w*a+x*d+y*c-z*b,w*b-x*c+y*d+z*a,w*c+x*b-y*a+z*d,w*d-x*a-y*b-z*c]
def bend(n,a,cy,cz):
 x,y,z=n['translation'];c,s=math.cos(a),math.sin(a);dy,dz=y-cy,z-cz;n['translation']=[x,cy+dy*c-dz*s,cz+dy*s+dz*c];n['rotation']=mul([math.sin(a/2),0,0,math.cos(a/2)],n.get('rotation',[0,0,0,1]))
def rgb(h):
 a=[int(h[i:i+2],16)/255 for i in [0,2,4]];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a]+[1]
class Model:
 def __init__(self,season,var):
  self.season=season;self.var=var;self.mixed=var in MIXED_TYPES
  raw=(ROOT/f'assets/battle3d/models/scenery/farmstead-{season}.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];self.j=json.loads(raw[20:20+n]);self.B=bytearray(raw[28+n:]);self.N=self.j['nodes'];self.root=self.N[0]
  self.cows=[i for i,n in enumerate(self.N) if n['name']=='Recognizable cattle silhouette'];self.sheep=[i for i,n in enumerate(self.N) if n['name']=='Recognizable sheep silhouette']
  self.root['children']=[i for i in self.root['children'] if i not in self.sheep and (var in COW_TYPES or i not in self.cows)]
  self.matcache={};self.meshcache={};self.geom={}
  if var=='corncattle':
   # The two original cows graze in the retained right-hand grassy paddock, not in the corn.
   self.root['children'].remove(self.cows[2])
   self.N[self.cows[0]]['translation']=[4.55,0,-1.75];self.N[self.cows[0]]['rotation']=quat_y(.25)
   self.N[self.cows[1]]['translation']=[4.60,0,.65];self.N[self.cows[1]]['rotation']=quat_y(2.2)
  if var in ('corn','wheat','garden','fallow'):
   self.root['children']=[i for i in self.root['children'] if 'Trough' not in self.N[i]['name'] and 'watering trough' not in self.N[i]['name']]
   for i in self.root['children']:
    n=self.N[i]
    if n['name']=='Low split rail fence' and n['translation'][1]>.5:n['translation'][1]=.43
  barn=next(n for n in self.N if n['name']=='Weathered medieval timber barn')
  barn['scale']={'fallow':[.81,.80,.91],'corn':[.93,1.,.91],'wheat':[.96,.91,1.],'garden':[.78,.83,.79],'cattle':[1.,.94,1.],'goats':[.80,.72,.88],'corncattle':[.91,.87,.95],'wheatgoats':[.97,.76,1.],'gardengoats':[.73,.77,.83]}[var]
  if var in ('fallow','wheat'):self.root['children']=[i for i in self.root['children'] if not(self.N[i]['name']=='Low split rail fence' and self.N[i]['translation'][2]>3)]
  if var=='garden':self.root['children']=[i for i in self.root['children'] if not(self.N[i]['name']=='Low split rail fence' and self.N[i]['translation'][0]<0)]
  pal={'fallow':['80674d','65543d','95795a'],'corn':['765245','5d3d32','936a55'],'wheat':['8b7555','6c593f','ab9168'],'garden':['5f6e62','4b554c','7c8876'],'cattle':['6a5750','51423b','826c5f'],'goats':['78776b','595b52','8b8a7f'],'corncattle':['745243','574133','a07b58'],'wheatgoats':['71674d','57513b','948460'],'gardengoats':['606b63','46524a','7b8a78']}[var]
  for m in self.j['materials']:
   if m['name'] in ('roof0','roof1','roof2'):m['pbrMetallicRoughness']['baseColorFactor']=rgb(pal[int(m['name'][-1])])
  self.sphere=self.N[next(i for i,n in enumerate(self.N) if n['name']=='Cow barrel torso')]['mesh'];self.rng=random.Random(876246+TYPES.index(var)*37)
  # A few distinct real building forms, not different colors alone. Retain existing barn timber walls.
  if var in ('cattle','wheatgoats','gardengoats'):
   self.hip_roof(barn,pal)
  if var in ('garden','corncattle'):
   self.lean_to()
  if var=='gardengoats':
   for m in self.j['materials']:
    if m['name'] in ('wood1','wood0','wood2','wood3'):
     m['pbrMetallicRoughness']['baseColorFactor']=rgb({'wood1':'a9a394','wood0':'837b6c','wood2':'bbb4a1','wood3':'999080'}[m['name']])
   self.box(self.mat('Weathered farmhouse chimney stone','8a8376'),-4.50,-1.35,.56,.53,1.12,2.86)
   self.box(self.mat('Charcoal chimney cap','655d50'),-4.50,-1.35,.69,.65,.11,3.98)
  if self.mixed:
   # Two stand-alone enclosed pens, rather than a single outer fence with a divider.
   # Keep the original signed-off outer farm yard and barn in the same position.
   # Crops occupy the left pen, livestock & their original trough occupy the right pen.
   old_fence=('Short weathered fence post','Low split rail fence','Pale fence post snow cap')
   self.root['children']=[i for i in self.root['children'] if self.N[i]['name'] not in old_fence]
   self.separate_pens()

 def mat(self,name,col):
  k=(name,col)
  if k not in self.matcache:
   self.j['materials'].append({'name':name,'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':rgb(col),'roughnessFactor':.94,'metallicFactor':0}});self.matcache[k]=len(self.j['materials'])-1
  return self.matcache[k]
 def node(self,name,parent=0,**kw):
  self.N.append({'name':name,**kw});i=len(self.N)-1;self.N[parent].setdefault('children',[]).append(i);return i
 def ell(self,name,c,r,color,parent=0,rotation=None):
  m=self.mat(name.split(' ')[0],color);k=(self.sphere,m)
  if k not in self.meshcache:
   mesh=copy.deepcopy(self.j['meshes'][self.sphere]);mesh['name']=name
   for p in mesh['primitives']:p['material']=m
   self.j['meshes'].append(mesh);self.meshcache[k]=len(self.j['meshes'])-1
  kw={'mesh':self.meshcache[k],'translation':list(c),'scale':list(r)}
  if rotation:kw['rotation']=rotation
  return self.node(name,parent,**kw)
 def tri(self,mat,a,b,c):self.geom.setdefault(mat,[]).append((a,b,c))
 def box(self,mat,x,z,w,l,h=.06,y=.025):
  a=[x-w/2,y,z-l/2];b=[x+w/2,y,z-l/2];c=[x+w/2,y,z+l/2];d=[x-w/2,y,z+l/2];e=[x-w/2,y+h,z-l/2];f=[x+w/2,y+h,z-l/2];g=[x+w/2,y+h,z+l/2];t=[x-w/2,y+h,z+l/2]
  for q in [(e,t,g,f),(a,b,f,e),(b,c,g,f),(c,d,t,g),(d,a,e,t)]:self.tri(mat,q[0],q[1],q[2]);self.tri(mat,q[0],q[2],q[3])
 def separate_pens(self):
  # A real open grassy aisle separates two full closed independent pens, visible at normal zoom.
  # Both fences stay strictly within the previous paddock footprint (x -0.2..6.13, z -3.73..3.27).
  post=self.mat('Weathered separate pen timber posts','765a40')
  rail=self.mat('Separate pen timber rails','86664a')
  trim=self.mat('Separate pen gate frame','614c37')
  frost=self.mat('Winter pale fence dusting','e0e4d9')
  self.box(self.mat('Worn farm walkway between separate pens','ac9670' if self.season!='snow' else 'c6c8bb'),3.235,-.16,.37,6.18,.018,.020)
  for left,right in [(-.13,2.98),(3.50,6.06)]:
   far,near=-3.59,3.18
   # Each pen has its own four closed sides, including its own front gate.
   for z in np.linspace(far,near,8):
    for x in [left,right]:
     self.box(post,x,float(z),.13,.13,.69,.025)
     if self.season=='snow':self.box(frost,x,float(z),.14,.14,.055,.715)
   for z in [far,near]:
    for x in np.linspace(left,right,4):
     self.box(post,float(x),z,.13,.13,.69,.025)
     if self.season=='snow':self.box(frost,float(x),z,.14,.14,.055,.715)
   for y in [.26,.51]:
    for x in [left,right]:self.box(rail,x,(far+near)/2,.095,near-far,.10,y)
    self.box(rail,(left+right)/2,far,right-left,.10,.10,y)
    # Distinct narrower front gate between two reinforced posts; closed, gap in rail on each side replaced by gate.
    gate_mid=(left+right)/2;gate_w=1.02
    self.box(rail,(left+gate_mid-gate_w/2)/2,near,gate_mid-gate_w/2-left,.10,.10,y)
    self.box(rail,(right+gate_mid+gate_w/2)/2,near,right-gate_mid-gate_w/2,.10,.10,y)
    self.box(trim,gate_mid,near,gate_w,.10,.10,y)
   for x in [gate_mid-gate_w/2,gate_mid+gate_w/2]:
    self.box(trim,x,near,.15,.17,.77,.025)
   # Closed wooden gate has its own three vertical slats and a clearly darker diagonal brace.
   for x in np.linspace(gate_mid-.40,gate_mid+.40,3):self.box(rail,float(x),near,.10,.10,.43,.15)
   a=[gate_mid-.46,.16,near+.065];b=[gate_mid-.30,.16,near+.065];c=[gate_mid+.46,.66,near+.065];d=[gate_mid+.30,.66,near+.065]
   self.tri(trim,a,b,c);self.tri(trim,a,c,d)
 def hip_roof(self,barn,pal):
  # Actual four sloped roof planes (with half-length ridge), preserving original wall/eave positions.
  names=('Timber triangular gable','Steep weathered gabled roof','Weathered dark broad shingle','Gable bargeboard','Dark roof ridge cap','Loft door','Irregular soft winter roof')
  barn['children']=[i for i in barn['children'] if not any(self.N[i]['name'].startswith(x) for x in names)]
  t=np.array(barn['translation']);scale=np.array(barn['scale']);mat=[self.mat('Weathered hipped roof tile',p) for p in pal];snow=self.mat('Settled snow on hipped roof','e2e5db')
  a=np.array([-3.15,2.56,-2.91]);b=np.array([3.15,2.56,-2.91]);c=np.array([3.15,2.56,2.91]);d=np.array([-3.15,2.56,2.91]);r=np.array([0,4.17,-1.12]);s=np.array([0,4.17,1.12])
  for f,(v0,v1,v2,v3) in enumerate([(a,b,r,r),(b,c,s,r),(c,d,s,s),(d,a,r,s)]):
   for i in range(7):
    u=i/7;v=(i+1)/7
    q=[v0*(1-u)+v3*u,v1*(1-u)+v2*u,v1*(1-v)+v2*v,v0*(1-v)+v3*v];q=[list(t+k*scale) for k in q]
    m=snow if self.season=='snow' and i>=4 else mat[(i+f)%3];self.tri(m,q[0],q[1],q[2]);self.tri(m,q[0],q[2],q[3])
  self.box(mat[1],float(t[0]),float(t[2]),.13,2.24*scale[2],.08,4.17*scale[1])
 def lean_to(self):
  # A small side shelter attached within the reserved original barnyard, roof noticeably lower.
  wood=self.mat('Weathered side shed timber','73604b');roof=self.mat('Lean-to roof','645342');edge=self.mat('Lean-to roof edge','8f7861')
  snow=self.mat('Snow on lean-to','dce1d7')
  self.box(wood,-5.81,.30,1.20,2.10,1.29,0)
  a=[-6.48,1.31,-.88];b=[-5.05,2.12,-.88];c=[-5.05,2.12,1.48];d=[-6.48,1.31,1.48]
  self.tri(snow if self.season=='snow' else roof,a,b,c);self.tri(snow if self.season=='snow' else roof,a,c,d)
  self.box(edge,-6.48,.30,.10,2.38,.10,1.26)
 def crop(self):
  var={'corncattle':'corn','wheatgoats':'wheat','gardengoats':'garden'}.get(self.var,self.var);snow=self.season=='snow';aut=self.season=='autumn';rng=self.rng
  soil=self.mat('Worked brown soil','716052' if snow else '4c3020' if var=='fallow' else '69503a');ridge=self.mat('Sunlit ploughed furrow','9b8b78' if snow else '765137' if var=='fallow' else '846241');dark=self.mat('Shadowed furrow','574b43' if snow else '3b261c' if var=='fallow' else '513923')
  greens=(['46672b','607f34','88a143'] if var=='corn' else ['627936','7b8d40','9da64c']) if not aut else ['a28b40','c49b50','d4b36c']
  if snow:greens=['9c8e69','b2a17a','c0b094']
  leaf=[self.mat('Crop foliage',p) for p in greens];stalk=self.mat('Stem',greens[1]);ear=self.mat('Golden corn ear','d9b44d' if not snow else 'c5b88d')
  self.box(soil,1.52 if self.mixed else 2.90,-.18,2.72 if self.mixed else 5.65,6.27,.035)
  for row in range(3 if self.mixed else 7 if var=='fallow' else 6):
   x=.48+row*(.79 if var=='fallow' else .93);self.box(dark,x+.22,-.18,.15,6.04,.042);self.box(ridge,x,-.18,.40 if var=='fallow' else .50,6.08,.075)
   if var=='fallow':continue
   for n in range(10 if var=='corn' else 13 if var=='wheat' else 8):
    z=-2.87+n*(.60 if var=='corn' else .46 if var=='wheat' else .79);X=x+rng.uniform(-.06,.06);Z=z+rng.uniform(-.08,.08)
    if var=='corn':
     h=(1.48+rng.uniform(-.12,.15)) if not snow else .15+rng.uniform(0,.1);self.box(stalk,X,Z,.075,.075,h,.085)
     if snow:continue
     for y,sg in [(h*.36,-1),(h*.56,1),(h*.75,-1)]:
      a=[X,.085+y,Z];b=[X+sg*.23,.085+y+.15,Z+.13];c=[X+sg*.49,.085+y-.03,Z];d=[X+sg*.23,.085+y+.11,Z-.13];self.tri(leaf[0],a,b,c);self.tri(leaf[1],a,c,d)
     self.ell('Corn golden ear',(X+.08,h*.72,Z),(.067,.18,.065),'d2ab44' if not aut else 'e0bf65');self.box(ear,X,Z,.105,.11,.14,h+.075)
    elif var=='wheat':
     for k in [-1,0,1]:
      xx=X+k*.13;h=(.58+rng.random()*.22) if not snow else .12+rng.random()*.12;self.box(stalk,xx,Z,.035,.035,h,.10)
      if not snow:self.box(ear,xx,Z,.095,.095,.16,h+.08)
    else:
     if snow:continue
     for k in range(3):
      angle=k*math.tau/3;dx=.11*math.cos(angle);dz=.11*math.sin(angle);self.ell('Cabbage layered leaves',(X+dx,.19,Z+dz),(.18,.12,.16),greens[(row+n+k)%3])
     self.ell('Cabbage heart',(X,.28,Z),(.14,.11,.14),'708b47' if not aut else '98734b')
  if snow:
   snowmat=self.mat('Field frost dusting','dce2dc')
   for row in range(3 if self.mixed else 6):self.box(snowmat,.72+row*.95,-.18,.12,5.8,.015,.13)
 def goats(self):
  self.goat_heads=[]
  for i,(x,z,a,col) in enumerate([(4.35,-1.9,.45,'e1d5bb'),(4.65,1.75,-1.6,'9b7857'),(4.65,.10,1.1,'ddd4bf')] if self.mixed else [(1.35,-1.9,.45,'e1d5bb'),(4.35,-1.6,-1.6,'9b7857'),(2.6,.25,1.1,'ddd4bf'),(1.25,2.08,2.0,'8f806d'),(4.6,1.15,-.6,'d8cfb6')]):
   g=self.node('Recognizable horned domestic goat',translation=[x,0,z],rotation=quat_y(a));self.ell('Goat slim barrel',(0,.72,0),(.31,.27,.57),col,g);self.ell('Goat shoulder',(0,.72,.37),(.26,.28,.26),col,g);self.ell('Goat hindquarter',(0,.70,-.38),(.27,.27,.27),col,g)
   for side in [-1,1]:
    for zz in [-.34,.35]:
     self.ell('Goat slender leg',(side*.20,.33,zz),(.065,.29,.065),col,g);self.ell('Goat dark hoof',(side*.20,.062,zz),(.073,.065,.075),'50483f',g)
   self.ell('Goat upward tail',(0,.89,-.56),(.075,.18,.08),col,g,rotation=[.35,0,0,.93675])
   h=self.node('Goat grazing head and neck',g,translation=[0,0,0]);self.goat_heads.append(h)
   self.ell('Goat raised narrow neck',(0,.88,.45),(.16,.33,.19),col,h,rotation=[.16,0,0,.9871]);self.ell('Goat distinct tapered head',(0,1.04,.65),(.16,.21,.25),col,h);self.ell('Goat muzzle',(0,.95,.84),(.135,.105,.13),'b5a48f',h);self.ell('Goat small beard',(0,.79,.71),(.065,.15,.075),'8b755e',h)
   for si in [-1,1]:
    self.ell('Goat long swept back horn',(si*.105,1.25,.56),(.055,.24,.063),'b29b74',h,rotation=[-.29,0,si*.12,.949]);self.ell('Goat outstretched ear',(si*.19,1.10,.65),(.13,.065,.08),col,h);self.ell('Goat dark eye',(si*.139,1.07,.77),(.026,.031,.026),'433e35',h)
 def flush(self):
  for m,tris in self.geom.items():
   v=np.asarray(tris,dtype='<f4').reshape(-1,3);n=np.cross(v[1::3]-v[::3],v[2::3]-v[::3]);n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-9);n=np.repeat(n,3,axis=0).astype('<f4')
   def acc(arr):
    off=len(self.B);self.B.extend(arr.tobytes());self.B.extend(b'\0'*((-len(self.B))%4));self.j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':arr.nbytes,'target':34962});self.j['accessors'].append({'bufferView':len(self.j['bufferViews'])-1,'componentType':5126,'count':len(arr),'type':'VEC3','min':arr.min(0).tolist(),'max':arr.max(0).tolist()});return len(self.j['accessors'])-1
   self.j['meshes'].append({'name':'Original sculpted cultivated rows','primitives':[{'attributes':{'POSITION':acc(v),'NORMAL':acc(n)},'material':m,'mode':4}]});self.node('Cultivated field mesh',mesh=len(self.j['meshes'])-1)
 def save(self,p,phase=0):
  j=copy.deepcopy(self.j)
  if phase and self.var in COW_TYPES:
   for i in j['nodes'][self.cows[0]]['children']:
    v=j['nodes'][i]
    if any(t in v.get('name','').lower() for t in ['neck','head','muzzle','ear','horn','eye']):bend(v,.82*phase,.99,.52)
  if phase and self.var in GOAT_TYPES:
   for idx in j['nodes'][self.goat_heads[2]]['children']:bend(j['nodes'][idx],1.05*phase,.72,.35)
  j['buffers'][0]['byteLength']=len(self.B);d=json.dumps(j,separators=(',',':')).encode();d+=b' '*((-len(d))%4);B=self.B;L=12+8+len(d)+8+len(B);p.write_bytes(struct.pack('<4sII',b'glTF',2,L)+struct.pack('<I4s',len(d),b'JSON')+d+struct.pack('<I4s',len(B),b'BIN\0')+B)
def gen(work):
 files=[];motion=[]
 for season in SEASONS:
  for var in TYPES:
   model=Model(season,var)
   if var in GOAT_TYPES:model.goats()
   if var not in ('cattle','goats'):model.crop()
   model.flush();id=f'{season}-{var}';model.save(work/(id+'.glb'));files.append({'id':id,'file':id+'.glb','views':[{'name':f'{id}-{v}','turn':t} for v,t in enumerate([-24,24])]})
   if var in ANIMAL_TYPES:
    for phase,val in enumerate([.50,1.],1):
     s=id+f'-phase{phase}';model.save(work/(s+'.glb'),val);motion.append({'id':s,'file':s+'.glb','views':[{'name':f'{id}-{v}-phase{phase}','turn':t} for v,t in enumerate([-24,24])]})
 return files,motion
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bake(work):
 files,motion=gen(work);scene=work/'tools/battle-art';scene.mkdir(parents=True)
 for n in ['still.mjs','page.src.js','moves.js']:shutil.copy2(ROOT/'tools/battle-art'/n,scene/n)
 sets=[{'id':'campaign-farm-diversity','ppm':PPM,'width':1024,'rich':1.06,'expose':.92,'files':files},{'id':'campaign-farm-motion','ppm':PPM,'width':1024,'rich':1.06,'expose':.92,'files':motion}];(scene/'still-sets.mjs').write_text('export function stillSets(root){return '+json.dumps(sets)+'}')
 env=os.environ.copy();env.setdefault('TOOLS_PATH',str(ROOT/'node_modules'));env['TOOLS_PATH']=str(Path(env['TOOLS_PATH']).resolve());env.setdefault('LANES','1');subprocess.run(['node',str(scene/'still.mjs'),'campaign-farm-'],cwd=work,env=env,check=True)
 d=work/'assets/battle3d/still';out=ROOT/'assets/battle3d/still';life=ROOT/'assets/campaign-life';base=d/'campaign-farm-diversity';mov=d/'campaign-farm-motion';meta=json.loads(base.with_suffix('.json').read_text());mmeta=json.loads(mov.with_suffix('.json').read_text());bimg=Image.open(base.with_suffix('.webp')).convert('RGBA');mimg=Image.open(mov.with_suffix('.webp')).convert('RGBA');patches=[];variants={}
 for name,rect in meta['pics'].items():
  if not any('-'+k+'-' in name for k in ANIMAL_TYPES):continue
  x,y,w,h,ox,oy=rect;a=np.array(bimg.crop((x,y,x+w,y+h)));frames=[]
  for phase in [1,2]:
   X,Y,W,H,OX,OY=mmeta['pics'][f'{name}-phase{phase}'];p=Image.new('RGBA',(w,h));p.paste(mimg.crop((X,Y,X+W,Y+H)),(ox-OX,oy-OY));z=np.array(p);color=np.max(np.abs(a[:,:,:3].astype(int)-z[:,:,:3].astype(int)),axis=2);yy,xx=np.where((color>45)&(a[:,:,3]==255)&(z[:,:,3]==255))
   if len(xx)<20:raise ValueError(name+' no actual moving animal')
   candidate=(color>26)&(a[:,:,3]==255)&(z[:,:,3]==255);lbl,count=label(binary_dilation(candidate,iterations=2));sizes=np.bincount(lbl.ravel());sizes[0]=0;idx=sizes.argmax();Yc,Xc=np.where(lbl==idx)
   if len(Xc)<20:raise ValueError('empty motion '+name)
   x0=max(0,Xc.min()-5);x1=min(w,Xc.max()+6);y0=max(0,Yc.min()-5);y1=min(h,Yc.max()+6);pch=z[y0:y1,x0:x1].copy();hh,ww=pch.shape[:2];yy,xx=np.indices((hh,ww));fade=np.minimum(1,np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy])/4);pch[:,:,3]=(255*fade*(a[y0:y1,x0:x1,3]==255)*(pch[:,:,3]==255)).astype(np.uint8);frames.append((Image.fromarray(pch),[int(x0),int(y0),int(ww),int(hh)]))
  l=min(q[1][0] for q in frames);t=min(q[1][1] for q in frames);r=max(q[1][0]+q[1][2] for q in frames);bot=max(q[1][1]+q[1][3] for q in frames);rw=r-l;rh=bot-t;cells=[]
  for im,dr in frames:
   cv=Image.new('RGBA',(rw,rh));cv.paste(im,(dr[0]-l,dr[1]-t));cells.append(len(patches));patches.append(cv)
  variants[name]={'base':rect,'dest':[l,t,rw,rh],'cells':cells}
 W=512;x=y=row=0;loc=[]
 for im in patches:
  w,h=im.size
  if x+w>W:x=0;y+=row+1;row=0
  loc.append([x,y,w,h]);x+=w+1;row=max(row,h)
 H=y+row;can=Image.new('RGBA',(W,H))
 for im,(x,y,w,h) in zip(patches,loc):can.paste(im,(x,y))
 dest=life/'farm-diversity-motion.webp';can.save(dest,'WEBP',quality=91,method=6,alpha_quality=100)
 for v in variants.values():
  a,b=v.pop('cells');v['frames']=[{'src':None,'ms':1360},{'src':loc[a],'ms':680},{'src':loc[b],'ms':1360},{'src':loc[a],'ms':680}]
 for ext in ['.webp','-mask.webp','.json']:shutil.copy2(d/('campaign-farm-diversity'+ext),out/('campaign-farm-diversity'+ext))
 mask=Image.open(out/'campaign-farm-diversity-mask.webp').convert('RGBA');black=Image.new('RGBA',mask.size,(0,0,0,0));black.putalpha(mask.getchannel('A'));black.save(out/'campaign-farm-diversity-mask.webp','WEBP',lossless=True,method=6)
 data={'v':1,'w':W,'h':H,'baseSheet':'campaign-farm-diversity','baseSheetSha256':sha(out/'campaign-farm-diversity.webp'),'baseMetaSha256':sha(out/'campaign-farm-diversity.json'),'image':'farm-diversity-motion.webp','imageSha256':sha(dest),'durationMs':4080,'variants':variants};(life/'farm-diversity-motion.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
 h=hashlib.sha1();sheets={}
 for p in sorted(out.glob('*.json')):
  id=p.stem
  for ext in ['.webp','-mask.webp','.json']:h.update((out/(id+ext)).read_bytes())
  sheets[id]=json.loads(p.read_text())
 (out/'index.js').write_text('// Written by tools/battle-art/still.mjs. Pictures of scenery, castles and towns made from the 3D models.\nglobalThis.hmStill='+json.dumps({'v':h.hexdigest()[:8],'sheets':sheets},separators=(',',':'))+';\n');print('BAKED',len(meta['pics']),'variants',len(variants),'graze loops',dest.stat().st_size,'motion bytes')
if __name__=='__main__':
 with tempfile.TemporaryDirectory(prefix='farm-diversity-') as directory:bake(Path(directory))

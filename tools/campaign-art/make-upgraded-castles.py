#!/usr/bin/env python3
"""Original game architecture, campaign-only variants of exact existing GLBs.
Grounded courtyard placement measured from native stage1/2/3 top raster. No original mesh changes."""
import json,struct,math,copy,hashlib,random,pathlib,sys
import numpy as np
P=pathlib.Path
src=out=P(__file__).resolve().parents[2]/'assets/battle3d/models/castles'
measurements=P(sys.argv[1]) if len(sys.argv)>1 else P.cwd()
def read(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);return j,bytearray(b[28+n:])
def write(j,b,p):
 j['buffers'][0]['byteLength']=len(b);x=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();x+=b' '*((-len(x))%4);b+=b'\0'*((-len(b))%4)
 p.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(x)+len(b))+struct.pack('<I4s',len(x),b'JSON')+x+struct.pack('<I4s',len(b),b'BIN\0')+b)
profiles={
 'metal':('flat','gable','hip'), 'crimson':('hip','gable','steep'), 'raven':('steep','gable','hip'),
 'frost':('steep','gable','steep'), 'thorn':('gable','timber','hip'), 'sun':('dome','hip','flat'),
 'dragon':('dome','steep','hip'), 'moon':('dome','hip','gable'), 'wolf':('timber','steep','gable'),
 'crown':('hip','flat','gable'), 'stone':('flat','hip','flat'), 'char':('steep','flat','hip'),
 'ashborne':('steep','flat','hip'), 'vein':('hip','gable','steep'), 'shade':('flat','hip','flat'),
 'free':('timber','gable','steep')
}
class Build:
 def __init__(self,house,var):
  self.house=house;self.var=var;self.j,self.bin=read(src/f'castle-{house}.glb');self.orig=copy.deepcopy(self.j);self.baseBin=bytes(self.bin);self.ns=self.j['nodes'];self.stages={i:next(n for n in self.ns if n.get('name')=='Stage'+str(i)) for i in (1,2,3)}
  self.rng=random.Random(house+var+'-castle-upgrade');self.parts={};self.d=json.loads((measurements/(house+'-height.json')).read_text());self.height=np.array(self.d['hs']).reshape(3,self.d['M'],self.d['N']).max(0);self.occupied=[]
  self.mats={m['name'].lower():i for i,m in enumerate(self.j['materials'])}
  def mat(*opts):
   for op in opts:
    if op in self.mats:return self.mats[op]
    q=next((v for k,v in self.mats.items() if k.endswith(' '+op)),None)
    if q is not None:return q
   raise Exception((house,opts,self.mats))
  self.stone=mat('wall','stone');self.light=mat('walllight','light','stone');self.dark=mat('recess','dark','walldark','shade');self.reef=mat('roof','roofshade','walldark','shade');self.wood=mat('wooddark','timber','wood','dark');self.trim=mat('trim','accent','light','walllight','stone');self.shade=mat('roofshade','shade','roof','walldark')
 def poly(self,mat,pts):
  for i in range(1,len(pts)-1):
   a,b,c=map(np.array,[pts[0],pts[i],pts[i+1]]);n=np.cross(b-a,c-a);l=np.linalg.norm(n)
   if l<1e-8:continue
   n=n/l;g=self.parts.setdefault(mat,[[],[]]);g[0].extend([a,b,c]);g[1].extend([n,n,n])
 def box(self,mat,x0,x1,y0,y1,z0,z1):
  a=(x0,y0,z0);b=(x1,y0,z0);c=(x1,y0,z1);d=(x0,y0,z1);e=(x0,y1,z0);f=(x1,y1,z0);g=(x1,y1,z1);h=(x0,y1,z1)
  for q in [(a,b,f,e),(b,c,g,f),(c,d,h,g),(d,a,e,h),(e,f,g,h),(d,c,b,a)]:self.poly(mat,list(reversed(q)))
 def panel(self,mat,x0,x1,y0,y1,z):self.poly(mat,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)])
 def cone(self,mat,y,h,r1,r2,n=12,z0=0,x0=0):
  lower=[(x0+r1*math.cos(2*math.pi*k/n),y,z0+r1*math.sin(2*math.pi*k/n)) for k in range(n)]
  upper=[(x0+r2*math.cos(2*math.pi*k/n),y+h,z0+r2*math.sin(2*math.pi*k/n)) for k in range(n)]
  for k in range(n):k1=(k+1)%n;self.poly(mat,[lower[k],upper[k],upper[k1],lower[k1]])
  if r2>0:self.poly(mat,list(reversed(upper)))
 def dome(self,y,r,h):
  for k in range(6):
   a=k*math.pi/12;b=(k+1)*math.pi/12;self.cone(self.reef if k%2==0 else self.reef,y+h*math.sin(a),h*(math.sin(b)-math.sin(a)),r*math.cos(a),r*math.cos(b),14)
  self.cone(self.trim,y+h-.02,.35,.14,.025,6)
 def footprint(self,x,z,w,d,angle):
  if angle: w,d=d,w
  return (x-w*.59-.20,x+w*.59+.20,z-d*.59-.20,z+d*.59+.20)
 def place(self,w,d,angle,stage,target):
  x0,z0=target
  opts=[]
  for x in np.arange(-10.5,10.51,.5):
   for z in np.arange(-7.5,8.01,.5):
    if abs(x)<3.7 and z>0:continue # open main gate approach
    l,r,t,b=self.footprint(x,z,w,d,angle)
    if l<-11.2 or r>11.2 or t<-8.5 or b>8.2:continue
    if l<2.2 and r> -2.2 and b>1.5:continue
    if any(not(r+.45<aa or l-.45>bb or b+.45<cc or t-.45>dd) for aa,bb,cc,dd in self.occupied):continue
    D=self.d;sp=D['step'];ix0=math.floor((l-D['minX'])/sp);ix1=math.ceil((r-D['minX'])/sp);iz0=math.floor((t-D['minZ'])/sp);iz1=math.ceil((b-D['minZ'])/sp)
    zone=self.height[iz0:iz1+1,ix0:ix1+1]
    # Existing roof/wall/courtyard structures cannot be overlapped by appended meshes.
    if zone.max()>.36:continue
    cost=(x-x0)**2+(z-z0)**2+self.rng.random()*.4
    opts.append((cost,float(x),float(z),(l,r,t,b),float(zone.max())))
  if not opts:return None
  _,x,z,fp,highest=min(opts);self.occupied.append(fp);return x,z,fp,highest
 def roof(self,style,w,d,h,rh):
  x0=-w*.57;x1=w*.57;z0=-d*.57;z1=d*.57
  if style=='flat':
   self.box(self.shade,x0,x1,h,h+.18,z0,z1);self.box(self.light,x0-.02,x1+.02,h+.18,h+.3,z0-.02,z1+.02)
   for s in [-1,1]:
    for k in range(3):
     xx=x0+(k+.5)*(x1-x0)/3;zz=s*(d*.56-.12)
     self.box(self.stone,xx-.22,xx+.22,h+.30,h+.81,zz-.13,zz+.13)
    for k in range(2):
     zz=z0+(k+.5)*(z1-z0)/2;xx=s*(w*.56-.12);self.box(self.stone,xx-.13,xx+.13,h+.30,h+.81,zz-.22,zz+.22)
  elif style=='dome':
   radius=min(w,d)*.53
   self.box(self.shade,x0,x1,h,h+.17,z0,z1);self.cone(self.light,h+.17,.55,radius,radius*.87,12);self.dome(h+.72,radius*.88,rh)
  elif style=='hip':
   a=(x0,h,z0);b=(x1,h,z0);c=(x1,h,z1);d0=(x0,h,z1);e=(0,h+rh,z0*.53);f=(0,h+rh,z1*.53)
   self.poly(self.reef,[a,d0,f,e]);self.poly(self.shade,[b,e,f,c]);self.poly(self.reef,[a,e,b]);self.poly(self.shade,[d0,c,f])
   self.box(self.reef,-.095,.095,h+rh-.045,h+rh+.08,z0*.54,z1*.54)
  else:
   a=(x0,h,z0);b=(x1,h,z0);c=(x1,h,z1);d0=(x0,h,z1);e=(0,h+rh,z0);f=(0,h+rh,z1)
   self.poly(self.reef,[a,d0,f,e]);self.poly(self.shade,[e,f,c,b]);self.poly(self.stone,[a,e,b]);self.poly(self.stone,[d0,c,f]);self.box(self.reef,-.075,.075,h+rh-.04,h+rh+.09,z0-.02,z1+.02)
   for sign in [-1,1]:
    xx=sign*w*.55;self.box(self.wood,xx-.075,xx+.075,h-.13,h+.05,z0-.02,z1+.02)
   # Small gable vent, visibly reads as a different roof shape.
   self.panel(self.dark,-.16,.16,h+.35,h+min(.85,rh*.63),z1+.006)
 def build(self,stage,style,w,d,h,rh,target,angle=False,tower=False):
  placed=self.place(w,d,angle,stage,target)
  if placed is None:return None
  x,z,fp,highest=placed;self.parts={};cap=max(b[1][1] for b in self.d['bd'][:stage])-.22;roof_extra=.81 if style=='flat' else rh+(.72+.35 if style=='dome' else .10);h=min(h,cap-roof_extra);x0=-w/2;x1=w/2;z0=-d/2;z1=d/2
  # Varied low service buildings within reserved decorative courtyard footprints.
  self.box(self.light,x0-.08,x1+.08,0,.28,z0-.08,z1+.08)
  self.box(self.stone,x0,x1,.28,h,z0,z1)
  self.box(self.trim,x0-.035,x1+.035,h-.3,h-.16,z0-.035,z1+.035)
  if tower:self.box(self.light,x0-.06,x1+.06,h*.52,h*.52+.20,z0-.06,z1+.06)
  self.roof(style,w,d,h,rh)
  door=min(.85,w*.34);self.box(self.wood,-door*.62,door*.62,.26,h*.64 if not tower else 1.92,z1,z1+.08);self.box(self.dark,-door*.43,door*.43,.28,h*.53 if not tower else 1.68,z1+.08,z1+.102)
  # Window recesses and lintels on front and side faces.
  for s in [-1,1]:
   xx=s*w*.31;yy=h*.56
   self.box(self.light,xx-.22,xx+.22,yy-.08,yy+.65,z1,z1+.045);self.box(self.dark,xx-.12,xx+.12,yy,yy+.52,z1+.045,z1+.07)
   xx=s*w*.5
   for zz in [-d*.24,d*.24]:self.box(self.dark,xx-.052,xx+.052,h*.48,h*.68,zz-.13,zz+.13)
   if style=='timber' or self.house in ('wolf','free','thorn'):
    self.box(self.wood,xx-.056,xx+.056,.28,h-.05,z1-.055,z1+.07)
    self.box(self.wood,xx-.056,xx+.056,.28,h-.05,z0-.055,z0+.07)
  if tower:
   self.box(self.light,x0-.065,x1+.065,h-.65,h-.48,z0-.065,z1+.065)
   self.box(self.dark,-.22,.22,h*.72,h*.85,z1,z1+.08)
  if style=='timber' or self.house in ('wolf','free','thorn'):
   self.box(self.wood,x0,x1,h*.38,h*.38+.12,z1,z1+.075);self.box(self.wood,x0,x1,h*.76,h*.76+.115,z1,z1+.075)
  name=f'Campaign {self.var} Stage{stage} '+('decorative lookout' if tower else style+' courtyard building')+' '+str(len(self.occupied))
  prim=[];j=self.j
  for mat,(pos,normal) in sorted(self.parts.items()):
   # Per-face normals preserved with indexed exact position-normal deduplication.
   pv=np.array(pos,dtype='<f4');nv=np.array(normal,dtype='<f4');v=np.concatenate([pv,nv],axis=1);v,inv=np.unique(v,axis=0,return_inverse=True);idx=inv.astype('<u2')
   def acc(a,target,typ,ct):
    self.bin+=b'\0'*((-len(self.bin))%4);off=len(self.bin);blob=a.tobytes();self.bin+=blob;bv=len(j['bufferViews']);j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(blob),'target':target});ac={'bufferView':bv,'componentType':ct,'count':len(a),'type':typ}
    if typ=='VEC3':ac.update(min=a.min(0).tolist(),max=a.max(0).tolist())
    j['accessors'].append(ac);return len(j['accessors'])-1
   prim.append({'attributes':{'POSITION':acc(v[:,:3].copy(),34962,'VEC3',5126),'NORMAL':acc(v[:,3:].copy(),34962,'VEC3',5126)},'indices':acc(idx,34963,'SCALAR',5123),'material':mat,'mode':4})
  mi=len(j['meshes']);j['meshes'].append({'name':name,'primitives':prim});node={'name':name,'translation':[x,0,z],'mesh':mi}
  if angle:node['rotation']=[0,math.sin(math.pi/4),0,math.cos(math.pi/4)]
  self.stages[stage]['children'].append(len(self.ns));self.ns.append(node)
  return dict(stage=stage,style=style,tower=tower,x=x,z=z,dimensions=[w,d,h,rh],rotation=90 if angle else 0,footprint=fp,existingMaxHeight=highest,triangles=sum(len(p[0])//3 for p in self.parts.values()))
 def finish(self):
  allrows=[];a=self.var=='a';f=profiles[self.house];index=list(profiles).index(self.house);sign=1 if (index%2==0)==a else -1
  # Contrasting asymmetric arrangements: a front-oriented pair, or rear/side long halls.
  # Vary width, depth, roof profiles and placement by house and layout, without changing gameplay.
  if a: specs=[(2,f[0],4.0,3.15,3.3,1.8,(-sign*5.5,3.7),False),(2,f[1],3.1,4.6,3.85,2.0,(sign*9.4,1.8),True),(2,f[2],2.5,3.35,3.05,1.35,(-sign*9.4,1.0),False)]
  else: specs=[(2,f[2],3.4,5.0,3.75,2.15,(sign*9.3,-.2),False),(2,f[0],3.25,3.25,4.35,1.85,(-sign*5.1,4.0),True),(2,f[1],2.9,3.0,2.75,1.35,(sign*4.5,4.0),False)]
  tower=(self.house,self.var) in {('metal','b'),('raven','a'),('char','b'),('shade','a'),('free','b')}
  stage=3;style='flat' if tower else f[(index+int(a))%3]
  if tower:w=2.5;d=2.6;h=7.7+index%3*.6;rh=0.
  else:w=3.5;d=3.7;h=5.2+index%3*.4;rh=0 if style=='flat' else 1.75+(style=='steep')*.6
  row=None
  for scale in [1,.82,.68,.56]:
   row=self.build(stage,style,w*scale,d*scale,h,rh,(-sign*9.2,-3.5),False,tower)
   if row:break
  if row:allrows.append(row)
  for k,(stage,style,w,d,h,rh,target,angle) in enumerate(specs):
   # Architecture scale variation is restrained; original main keep and towers stay highest.
   w*=.88+self.rng.random()*.17;d*=.90+self.rng.random()*.16;h*=.86+self.rng.random()*.20
   if k==0:h+=1.8 if a else 2.2
   if k==1:h+=.72 if a else 1.1
   if style=='steep':rh*=1.33
   if style=='flat':rh=0
   row=None
   for scale in [1,.84,.71,.60]:
    row=self.build(stage,style,w*scale,d*scale,h,rh,target,angle)
    if not row and angle:row=self.build(stage,style,w*scale,d*scale,h,rh,target,False)
    if row:break
   if row:allrows.append(row)
  if sum(r['stage']==2 for r in allrows)<2:
   row=self.build(2,f[1],1.8,2.2,2.9,1.25,(-sign*9.4,1),False)
   if row:allrows.append(row)
  assert sum(r['stage']==2 for r in allrows)>=1,(self.house,self.var,allrows)
  assert any(r['stage']==3 for r in allrows),(self.house,self.var,allrows)
  # Verify original JSON records byte-for-byte canonical after undoing appended stage child references/buffer size.
  j=copy.deepcopy(self.j)
  for k in ['nodes','materials','meshes','bufferViews','accessors']:j[k]=j[k][:len(self.orig[k])]
  for n in j['nodes']:
   if 'children' in n:n['children']=[i for i in n['children'] if i<len(self.orig['nodes'])]
  j['buffers'][0]['byteLength']=self.orig['buffers'][0]['byteLength'];assert j==self.orig
  assert bytes(self.bin[:len(self.baseBin)])==self.baseBin
  p=out/f'castle-campaign-upgrade-{self.house}-{self.var}.glb';write(self.j,self.bin,p);buf=p.read_bytes();original=(src/f'castle-{self.house}.glb').read_bytes()
  return dict(file=p.name,house=self.house,layout=self.var,originalGitBlob=''+hashlib.sha1(f'blob {len(original)}\0'.encode()+original).hexdigest(),gitBlob=hashlib.sha1(f'blob {len(buf)}\0'.encode()+buf).hexdigest(),sha256=hashlib.sha256(buf).hexdigest(),bytes=len(buf),addedBytes=len(buf)-len(original),originalTri=self.d['tri'],addedTri=sum(r['triangles'] for r in allrows),originalJSONExact=True,originalBINPrefixExact=True,additions=allrows)
if __name__=='__main__':
 manifest=[]
 for n in profiles:
  for v in ('a','b'):
   b=Build(n,v);row=b.finish();manifest.append(row);print(row['file'],row['addedBytes'],row['addedTri'],[(r['stage'],r['style'],r['x'],r['z'],r['tower']) for r in row['additions']])
 (measurements/'upgrade-manifest.json').write_text(json.dumps(manifest,indent=2))

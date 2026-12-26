#!/usr/bin/env python3
# Campaign-only starting house capital models; generated from canonical assets.
import json,struct,math,copy,sys
from pathlib import Path
base=Path(__file__).resolve().parents[2]/'assets/battle3d/models/castles'
src=base
def read(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);offset=20+n;length=struct.unpack_from('<I',b,offset)[0];return j,bytearray(b[offset+8:offset+8+length])
def write(j,b,p):
 j['buffers'][0]['byteLength']=len(b)
 x=json.dumps(j,separators=(',',':')).encode();x+=b' '*((-len(x))%4);b+=b'\0'*((-len(b))%4)
 p.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(x)+len(b))+struct.pack('<I4s',len(x),b'JSON')+x+struct.pack('<I4s',len(b),b'BIN\x00')+b)
class Build:
 def __init__(self,house):
  self.house=house;self.j,self.bin=read(src/f'castle-{house}.glb')
  self.ns=self.j['nodes'];self.stages={i:next(n for n in self.ns if n.get('name')=='Stage'+str(i)) for i in [1,2,3]}
  self.parts={};self.layout=[]
 def group(self,name,ch,translation,scale,parent):
  i=len(self.ns);self.ns.append({'name':name,'children':ch,'translation':translation,'scale':scale});self.stages[parent]['children'].append(i)
 def movehall(self,center,target,scale):
  ch=self.stages[1]['children'];cut=next(k for k,i in enumerate(ch) if self.ns[i]['name']=='Rear wall')
  hall=ch[:cut];self.stages[1]['children']=ch[cut:];self.layout.append({'originalHallTransform':[target,scale],'originalCenterZ':center})
  self.group('Original principal hall',hall,[target[0],0,target[1]-center*scale[2]],scale,1)
 def poly(self,mat,pts):
  for i in range(1,len(pts)-1):
   a,b,c=pts[0],pts[i],pts[i+1];u=[b[k]-a[k] for k in range(3)];v=[c[k]-a[k] for k in range(3)];n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];length=math.sqrt(sum(x*x for x in n));n=[x/length for x in n]
   vals=self.parts.setdefault(mat,[[],[]]);vals[0].extend([a,b,c]);vals[1].extend([n]*3)
 def box(self,mat,x0,x1,y0,y1,z0,z1):
  a=(x0,y0,z0);b=(x1,y0,z0);c=(x1,y0,z1);d=(x0,y0,z1);e=(x0,y1,z0);f=(x1,y1,z0);g=(x1,y1,z1);h=(x0,y1,z1)
  for q in [(a,b,f,e),(b,c,g,f),(c,d,h,g),(d,a,e,h),(e,f,g,h),(d,c,b,a)]: self.poly(mat,list(reversed(q))) # outward
 def radial(self,mat,r0,r1,y0,y1,n=12,center=(0,0),phase=0):
  cx,cz=center
  for i in range(n):
   a=i*math.tau/n+phase;b=(i+1)*math.tau/n+phase
   p=lambda r,y,t:(cx+r*math.cos(t),y,cz+r*math.sin(t))
   self.poly(mat,[p(r0,y0,a),p(r0,y0,b),p(r1,y1,b),p(r1,y1,a)][::-1])
 def building(self,name,x,z,w,d,h,roofH,palette,stage=2,style='gable',angle=0,timbered=False):
  self.parts={};stone,light,dark,roof,timber=palette
  x0=-w/2;x1=w/2;z0=-d/2;z1=d/2
  self.layout.append(dict(name=name,x=x,z=z,width=w,depth=d,height=h,roof=roofH,style=style,angle=angle,stage=stage))
  if style in ('dome','turret'):
   r=w/2;N=12
   self.radial(light,r+.08,r+.08,0,.26,N);self.radial(stone,r,r,.26,h,N)
   self.radial(light,r+.06,r+.10,h-.18,h+.03,N)
   for q in [0,math.pi/2,math.pi,3*math.pi/2]:
    xx,zz=r*math.cos(q),r*math.sin(q);self.box(dark,xx-.12,xx+.12,h*.49,h*.76,zz-.13,zz+.13)
   self.box(timber,-.38,.38,.27,min(h*.67,2.1),r-.13,r+.08);self.box(dark,-.27,.27,.29,min(h*.61,1.9),r+.08,r+.11)
   if style=='dome':
    self.radial(roof,r*1.10,r*1.06,h,h+roofH*.20,N)
    self.radial(roof,r*1.06,r*.84,h+roofH*.20,h+roofH*.66,N)
    self.radial(roof,r*.84,r*.44,h+roofH*.66,h+roofH*.93,N)
    self.radial(roof,r*.44,.045,h+roofH*.93,h+roofH,N)
    self.radial(light,r*1.1,r*1.09,h-.025,h+.11,N)
   else:
    self.radial(roof,r*1.17,r*.88,h,h+roofH*.23,N)
    self.radial(roof,r*.88,.055,h+roofH*.23,h+roofH,N)
    self.radial(timber,r*1.18,r*1.16,h-.04,h+.10,N)
   self.box(timber,-.06,.06,h+roofH,h+roofH+.26,-.06,.06)
  else:
   self.box(light,x0-.08,x1+.08,0,.24,z0-.08,z1+.08)
   self.box(stone,x0,x1,.24,h,z0,z1)
   # Main body sits on masonry foot; subtle courses and pale window reveals.
   self.box(light,x0-.035,x1+.035,h-.23,h-.10,z0-.035,z1+.035)
   if style=='flat':
    self.box(dark,x0-.14,x1+.14,h,h+.18,z0-.14,z1+.14)
    self.box(light,x0-.18,x1+.18,h+.18,h+.31,z0-.18,z1+.18)
    for zz in [z0,z1-.33]:
     for xx in [x0,-.20,x1-.33]:self.box(stone,xx,xx+.33,h+.31,h+.78,zz,zz+.33)
    for xx in [x0,x1-.33]:
     self.box(stone,xx,xx+.33,h+.31,h+.78,-.2,.2)
   else:
    a=(-w*.58,h,-d*.57);b=(w*.58,h,-d*.57);c=(w*.58,h,d*.57);q=(-w*.58,h,d*.57)
    if style=='hip':
     e=(0,h+roofH,-d*.29);f=(0,h+roofH,d*.29)
     self.poly(roof,[a,q,f,e]);self.poly(roof,[e,f,c,b]);self.poly(roof,[a,e,b]);self.poly(roof,[q,c,f])
    else:
     e=(0,h+roofH,-d*.57);f=(0,h+roofH,d*.57)
     self.poly(roof,[a,q,f,e]);self.poly(roof,[e,f,c,b]);self.poly(stone,[a,e,b]);self.poly(stone,[q,c,f])
    # Trim and raised ridge; a few shingle courses are visible from game angle.
    for side in [-1,1]:
     xx=side*w*.56;self.box(timber,xx-.045,xx+.045,h-.095,h+.055,-d*.58,d*.58)
     for t in [.25,.5,.75]:
      xx=side*w*.58*t;yy=h+roofH*(1-t);length=d*(.29+.28*t) if style=='hip' else d*.57
      self.box(roof,xx-.035,xx+.035,yy,yy+.045,-length,length)
    self.box(roof,-.07,.07,h+roofH-.02,h+roofH+.065,e[2]-.06,f[2]+.06)
   # Door face, inset windows and lintels on both sides; no game mechanism.
   door=min(.95,w*.29);self.box(timber,-door*.62,door*.62,.24,h*.68,z1,z1+.08);self.box(dark,-door*.43,door*.43,.27,h*.59,z1+.08,z1+.10)
   for sign in [-1,1]:
    xx=sign*w*.31;self.box(light,xx-.22,xx+.22,h*.47,h*.78,z1,z1+.046);self.box(dark,xx-.13,xx+.13,h*.50,h*.75,z1+.046,z1+.075)
    # Two side windows, with pale casing standing very slightly proud of face.
    xx=sign*w*.5
    for zz in [-d*.24,d*.24]:
     self.box(light,xx-.062,xx+.062,h*.48,h*.79,zz-.21,zz+.21)
     self.box(dark,xx-.088,xx+.088,h*.52,h*.75,zz-.13,zz+.13)
   if timbered:
    for xx in [-w*.48,0,w*.48]:self.box(timber,xx-.068,xx+.068,.27,h,z1-.055,z1+.075)
    self.box(timber,x0,x1,h*.38,h*.38+.12,z1,z1+.09)
    self.box(timber,x0,x1,h*.86,h*.86+.1,z1,z1+.09)
    for sign in [-1,1]:
     xx=sign*w*.5;self.box(timber,xx-.065,xx+.065,h*.37,h*.48,z0,z1)
     self.box(timber,xx-.065,xx+.065,h*.83,h*.92,z0,z1)
     for zz in [-d*.46,0,d*.46]:self.box(timber,xx-.065,xx+.065,.27,h,zz-.06,zz+.06)
  prim=[];j=self.j
  for mat,(pos,normal) in self.parts.items():
   # Indexed flat-faced geometry for compact mobile assets. Original compressed
   # geometry/accessor/buffer bytes remain exactly as present in source GLB.
   vertices=[];normals=[];index=[];seen={}
   for p,n in zip(pos,normal):
    key=tuple(round(v,6) for v in list(p)+list(n))
    i=seen.get(key)
    if i is None:i=len(vertices);seen[key]=i;vertices.append(p);normals.append(n)
    index.append(i)
   acc=[]
   for vals,position in [(vertices,True),(normals,False)]:
    self.bin+=b'\0'*((-len(self.bin))%4);off=len(self.bin);blob=struct.pack('<'+'f'*(len(vals)*3),*(x for xyz in vals for x in xyz));self.bin+=blob
    bv=len(j['bufferViews']);j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(blob),'target':34962})
    a={'bufferView':bv,'componentType':5126,'count':len(vals),'type':'VEC3'}
    if position:a.update(min=[min(v[i] for v in vals) for i in range(3)],max=[max(v[i] for v in vals) for i in range(3)])
    acc.append(len(j['accessors']));j['accessors'].append(a)
   self.bin+=b'\0'*((-len(self.bin))%4);off=len(self.bin);blob=struct.pack('<'+'H'*len(index),*index);self.bin+=blob
   bv=len(j['bufferViews']);j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(blob),'target':34963});ia=len(j['accessors']);j['accessors'].append(dict(bufferView=bv,componentType=5123,count=len(index),type='SCALAR'))
   prim.append({'attributes':{'POSITION':acc[0],'NORMAL':acc[1]},'indices':ia,'material':mat})
  mi=len(j['meshes']);j['meshes'].append({'name':name,'primitives':prim});node={'name':name,'translation':[x,0,z],'mesh':mi}
  if angle:node['rotation']=[0,math.sin(angle/2),0,math.cos(angle/2)]
  self.stages[stage]['children'].append(len(self.ns));self.ns.append(node)
 def finish(self):write(self.j,self.bin,base/f'castle-campaign-capital-{self.house}.glb');return self.layout
# Only house-capital L1 uses these new, separate stage2 variants. stage2 is a
# cumulative stage1+stage2 group; source tactical and upgraded meshes untouched.
layouts={}
def finish(b,originalBuildings,actualCount=None):
 layouts[b.house]={'baseBuildingCount':originalBuildings,'visibleBuildingCount':originalBuildings+sum('name' in x for x in b.layout) if actualCount is None else actualCount,'layout':b.finish()}
# Exact approved Metal six-building prototype arrangement, less tiny surface noise.
b=Build('metal');P=(1,2,3,0,5);b.movehall(-3,[-3.2,-2.6],[.60,.85,.57])
b.building('East castellated hall',3.5,-2.5,4.1,4.0,4.6,0,P,stage=1,style='flat')
b.building('West gate courtyard store',-4.35,2.9,3.25,2.6,2.95,1.35,P,stage=1)
b.building('East gate courtyard chapel',4.4,2.8,3.1,2.7,3.4,1.55,P,stage=1,angle=math.pi/2)
b.building('West outer courtyard armory',-9.55,1.0,2.5,4.3,4.25,1.3,P)
b.building('East outer courtyard hall',9.55,1.4,2.6,4.6,4.7,1.3,P,style='hip')
finish(b,1)
# Crimson: asymmetrical warm red-roofed estate, single tall keep wing.
b=Build('crimson');P=(1,2,3,4,5);b.movehall(-3,[-2.4,-2.8],[.73,.90,.63])
b.building('Sunward estate hall',3.7,-2.1,3.4,3.8,4.6,1.75,P,stage=1,style='hip')
b.building('Red roof gatehouse workshop',-4.2,3.0,3.8,2.7,3.5,1.45,P,stage=1)
b.building('Eastern courtyard pavilion',4.6,3.1,3.0,2.8,3.2,1.6,P,stage=1,style='hip',angle=math.pi/2)
finish(b,1)
# Raven: retain the signature spired tower and hall as one reduced precinct.
b=Build('raven');P=(0,2,3,4,6);b.movehall(-3,[-.1,-3.05],[.81,.89,.66])
b.building('Western slate chapel',-4.4,2.4,3.6,3.8,3.35,2.35,P,stage=1)
b.building('Eastern courtyard library',4.35,3.4,3.15,2.45,3.2,1.65,P,stage=1,style='hip',angle=math.pi/2)
b.building('Western narrow observatory',-9.5,.1,2.6,2.6,5.3,2.25,P,style='turret')
finish(b,2)
# Frost: original steep roof, northern annexes with rich blue roofs.
b=Build('frost');P=(1,2,3,4,6);b.movehall(-1.9,[0,-2.55],[.87,.88,.53])
b.building('Western steep-roof annex',-4.35,2.0,2.8,4.0,3.4,2.2,P,stage=1)
b.building('Eastern side chapel',4.5,2.1,2.7,3.6,3.8,2.6,P,stage=1,angle=math.pi/2)
b.building('Western outer court longhouse',-9.55,2.0,2.6,4.1,4.1,2.35,P)
b.building('Eastern outer court store',9.55,2.1,2.65,4.2,3.9,2.1,P)
finish(b,1)
# Thorn: green half-timber court, three compact separate houses.
b=Build('thorn');P=(1,5,2,4,3);b.movehall(-3,[.1,-2.6],[.83,.9,.62])
b.building('West timber gathering hall',-4.4,2.8,3.4,3.6,3.5,1.85,P,stage=1,timbered=True)
b.building('East green-roof workshop',4.35,3.3,3.55,2.55,3.25,1.65,P,stage=1,angle=math.pi/2,timbered=True)
b.building('West outer court cottage',-9.35,-.65,2.55,4.0,3.65,1.9,P,timbered=True,style='hip')
finish(b,1)
# Sun: gold domed main sanctuary in a spacious asymmetric three-building court.
b=Build('sun');P=(1,2,3,4,6);b.movehall(-3,[-1.8,-2.5],[.76,.90,.67])
b.building('Eastern golden domed pavilion',4.05,-2.25,3.55,3.55,3.55,2.25,P,stage=1,style='dome')
b.building('Southern shaded receiving hall',-4.2,3.1,3.5,2.6,3.65,1.45,P,stage=1,style='hip',angle=math.pi/2)
finish(b,1)
# Dragon: copper/gold battlemented house with two compact red-roofed compounds.
b=Build('dragon');P=(1,2,3,4,6);b.movehall(-3,[.4,-2.8],[.8,.86,.61])
b.building('West courtyard stone pavilion',-4.45,2.75,3.4,3.25,3.65,1.7,P,stage=1,style='hip')
b.building('East ceremonial court turret',4.55,2.8,3.0,3.0,4.6,2.0,P,stage=1,style='dome')
b.building('West outer court storehouse',-9.45,-.5,2.55,4.2,3.6,1.3,P)
b.building('East outer court longhall',9.45,.8,2.6,4.7,4.0,1.4,P,style='hip')
finish(b,1)
# Moon: luminous pale dome, small moon observatory and roofed hospice.
b=Build('moon');P=(1,2,3,4,6);b.movehall(-3,[-1.0,-2.5],[.81,.9,.62])
b.building('East crescent domed observatory',4.65,-.1,3.1,3.1,3.65,1.9,P,stage=1,style='dome')
b.building('West hospice entrance hall',-4.55,3.2,3.2,2.65,3.35,1.4,P,stage=1,style='hip',angle=math.pi/2)
finish(b,1)
# Merged source meshes: preserve every original wall, keep and pre-existing hall
# node and all geometry. Fit original palette additions in previously open
# courtyard side/front clearings, leaving the central gate route free.
b=Build('wolf');P=(2,10,4,5,3)
b.building('Northwest timber service hall',-9.0,-3.15,2.85,3.8,3.6,1.65,P,timbered=True,angle=math.pi/2)
b.building('North East watch store',8.6,-4.0,2.8,3.55,3.5,1.75,P,style='hip',timbered=True)
finish(b,3)
b=Build('crown');P=(0,1,2,7,9)
b.building('West forecourt reception wing',-5.3,4.6,3.8,3.2,3.85,1.75,P,style='hip')
b.building('East outer court longhouse',8.85,-1.9,2.65,4.4,3.9,1.55,P)
b.building('East forecourt steward hall',4.7,5.25,3.2,3.0,3.5,1.4,P,angle=math.pi/2,style='hip')
finish(b,1)
b=Build('stone');P=(0,1,2,7,9)
b.building('West stone mason court hall',-8.5,-1.55,3.15,4.5,3.85,1.25,P,style='flat')
b.building('East stone court lodge',8.55,-1.7,3.0,4.4,3.25,1.45,P,style='hip')
b.building('West south court archive',-5.95,4.8,2.8,3.1,3.15,1.1,P,style='gable')
finish(b,2)
b=Build('char');P=(0,1,2,7,9)
b.building('West dark stone storehouse',-8.3,-2.2,3.1,4.1,3.95,1.75,P)
b.building('East red-roof narrow lookout',8.6,-3.4,2.8,2.8,5.4,2.5,P,style='turret')
b.building('West gate courtyard hall',-4.85,5.1,3.4,3.3,3.9,1.55,P,style='hip')
b.building('East gate workshop',4.75,5.2,3.2,3.15,3.25,1.45,P,angle=math.pi/2)
finish(b,1)
b=Build('ashborne');P=(0,1,2,7,9)
b.building('West courtyard gabled manor',-8.25,-1.1,3.25,4.1,4.0,1.65,P)
b.building('West south courtyard chapel',-4.55,5.15,3.4,3.0,3.9,1.8,P,style='hip',angle=math.pi/2)
b.building('East rear orange-roof watch lodge',8.35,-4.2,2.85,3.1,4.1,1.55,P,style='hip')
finish(b,2)
b=Build('vein');P=(0,1,2,7,9)
b.building('Northwest copper roof service lodge',-8.9,-4.0,2.75,3.45,3.7,1.65,P,style='hip')
b.building('Northeast copper-roof counting house',8.8,-3.4,2.75,4.2,3.8,1.65,P)
b.building('East gate courtyard storehouse',4.2,4.7,3.5,2.8,3.4,1.35,P,style='hip',angle=math.pi/2)
finish(b,2)
b=Build('shade');P=(0,1,2,3,7)
b.building('West shadow court flat-roof hall',-8.65,-2.5,2.8,4.2,4.1,0,P,style='flat')
b.building('Southwest olive-clad lodge',-5.0,4.9,3.65,3.3,3.6,1.3,P,style='hip')
b.building('East south terrace storehouse',5.05,5.2,3.35,2.95,3.65,0,P,style='flat')
finish(b,1)
proof=Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
proof.mkdir(parents=True,exist_ok=True)
(proof/'capital-layouts.json').write_text(json.dumps(layouts,indent=2))
for h,x in layouts.items(): print(h,x['visibleBuildingCount'],'principal buildings', (base/f'castle-campaign-capital-{h}.glb').stat().st_size)

#!/usr/bin/env python3
# Campaign-only level-one castles. Reuse each native castle's materials and
# walls. Build courtyard additions as static game meshes; no tactical rules.
# The original castle-*.glb and keep-* sheets are not edited.
import json,struct,math,copy
from pathlib import Path
base=src=Path(__file__).resolve().parents[2]/'assets/battle3d/models/castles'
def read(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);offset=20+n;length=struct.unpack_from('<I',b,offset)[0];return j,bytearray(b[offset+8:offset+8+length])
def write(j,b,p):
 j['buffers'][0]['byteLength']=len(b)
 x=json.dumps(j,separators=(',',':')).encode();x+=b' '*((-len(x))%4);b+=b'\0'*((-len(b))%4)
 p.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(x)+len(b))+struct.pack('<I4s',len(x),b'JSON')+x+struct.pack('<I4s',len(b),b'BIN\x00')+b)
class Build:
 def __init__(self,house,layout):
  self.house=house;self.layout=layout;self.j,self.bin=read(src/f'castle-{house}.glb')
  self.ns=self.j['nodes'];self.stages={i:next(n for n in self.ns if n.get('name')=='Stage'+str(i)) for i in [1,2,3]}
  self.parts={}
 def group(self,name,ch,translation,scale,parent):
  i=len(self.ns);self.ns.append({'name':name,'children':ch,'translation':translation,'scale':scale});self.stages[parent]['children'].append(i)
 def movehall(self,center,target,scale):
  ch=self.stages[1]['children'];cut=next(k for k,i in enumerate(ch) if self.ns[i]['name']=='Rear wall')
  hall=ch[:cut];self.stages[1]['children']=ch[cut:]
  self.group('Original principal hall',hall,[target[0],0,target[1]-center*scale[2]],scale,1)
 def poly(self,mat,pts):
  for i in range(1,len(pts)-1):
   a,b,c=pts[0],pts[i],pts[i+1];u=[b[k]-a[k] for k in range(3)];v=[c[k]-a[k] for k in range(3)];n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];length=math.sqrt(sum(x*x for x in n))
   if length<1e-8:continue
   n=[x/length for x in n]
   vals=self.parts.setdefault(mat,[[],[]]);vals[0].extend([a,b,c]);vals[1].extend([n]*3)
 def box(self,mat,x0,x1,y0,y1,z0,z1):
  a=(x0,y0,z0);b=(x1,y0,z0);c=(x1,y0,z1);d=(x0,y0,z1);e=(x0,y1,z0);f=(x1,y1,z0);g=(x1,y1,z1);h=(x0,y1,z1)
  for q in [(a,b,f,e),(b,c,g,f),(c,d,h,g),(d,a,e,h),(e,f,g,h),(d,c,b,a)]: self.poly(mat,list(reversed(q))) # outward
 def building(self,name,x,z,w,d,h,roofH,palette,stage=1,style='gable',angle=0):
  self.parts={};stone,light,dark,roof,timber=palette
  x0=-w/2;x1=w/2;z0=-d/2;z1=d/2
  self.box(light,x0-.08,x1+.08,0,.27,z0-.08,z1+.08)
  self.box(stone,x0,x1,.27,h,z0,z1)
  # roof, with thick eaves and gable faces
  if style=='flat':
   self.box(dark,x0-.14,x1+.14,h,h+.18,z0-.14,z1+.14)
   self.box(light,x0-.18,x1+.18,h+.18,h+.32,z0-.18,z1+.18)
   for xx in [x0,x1-.33]:
    for zz in [z0,z1-.33]:self.box(stone,xx,xx+.33,h+.32,h+.78,zz,zz+.33)
   self.box(stone,-.22,.22,h+.32,h+.78,z0,z0+.33);self.box(stone,-.22,.22,h+.32,h+.78,z1-.33,z1)
  elif style=='dome':
   N=16;r=min(w,d)*.52;previous=None
   self.box(light,x0-.12,x1+.12,h-.08,h+.12,z0-.12,z1+.12)
   for k in range(6):
    a=(math.pi/2)*k/5;rr=r*math.cos(a);y=h+.10+roofH*math.sin(a)
    ring=[(rr*math.cos(2*math.pi*i/N),y,rr*math.sin(2*math.pi*i/N)) for i in range(N)]
    if previous:
     for i in range(N):
      q=(i+1)%N;self.poly(roof,[previous[i],ring[i],ring[q],previous[q]])
    previous=ring
  elif style in ['hip','tower']:
   a=(-w*.58,h,-d*.57);b=(w*.58,h,-d*.57);c=(w*.58,h,d*.57);q=(-w*.58,h,d*.57);e=(0,h+roofH,-d*(.19 if style=='hip' else .015));f=(0,h+roofH,d*(.19 if style=='hip' else .015))
   self.poly(roof,[a,q,f,e]);self.poly(roof,[e,f,c,b]);self.poly(roof,[a,e,b]);self.poly(roof,[q,c,f])
   self.box(roof,-.07,.07,h+roofH-.04,h+roofH+.07,e[2]-.04,f[2]+.04)
  else:
   a=(-w*.58,h,-d*.57);b=(w*.58,h,-d*.57);c=(w*.58,h,d*.57);q=(-w*.58,h,d*.57);e=(0,h+roofH,-d*.57);f=(0,h+roofH,d*.57)
   self.poly(roof,[a,q,f,e]);self.poly(roof,[e,f,c,b]);self.poly(stone,[a,e,b]);self.poly(stone,[q,c,f])
   # trim under eaves and ridge
   for side in [-1,1]:
    xx=side*w*.56;self.box(timber,xx-.065,xx+.065,h-.10,h+.07,-d*.58,d*.58)
   self.box(roof,-.09,.09,h+roofH-.04,h+roofH+.08,-d*.59,d*.59)
  # lintel, door, narrow dark windows on both visible walls
  door=min(.9,w*.28);self.box(timber,-door*.62,door*.62,.25,h*.68,z1,z1+.08);self.box(dark,-door*.44,door*.44,.27,h*.58,z1+.08,z1+.10)
  for sign in [-1,1]:
   xx=sign*w*.31;self.box(light,xx-.23,xx+.23,h*.48,h*.79,z1,z1+.045);self.box(dark,xx-.13,xx+.13,h*.51,h*.76,z1+.045,z1+.07)
   xx=sign*w*.5;self.box(timber,xx-.06,xx+.06,.27,h,z1-.06,z1+.06)
   for zz in [-d*.24,d*.24]:
    self.box(dark,xx-.075,xx+.075,h*.52,h*.76,zz-.15,zz+.15)
  if self.house in ['free','wolf','thorn']:
   for xx in [-w*.48,0,w*.48]:self.box(timber,xx-.065,xx+.065,.3,h,z0-.065,z0+.065)
   self.box(timber,x0,x1,h*.45,h*.45+.12,z1,z1+.08)
  prim=[];j=self.j
  for mat,(pos,normal) in self.parts.items():
   acc=[]
   for vals,position in [(pos,True),(normal,False)]:
    self.bin+=b'\0'*((-len(self.bin))%4);off=len(self.bin);blob=struct.pack('<'+'f'*(len(vals)*3),*(x for xyz in vals for x in xyz));self.bin+=blob
    bv=len(j['bufferViews']);j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(blob),'target':34962})
    a={'bufferView':bv,'componentType':5126,'count':len(vals),'type':'VEC3'}
    if position:a.update(min=[min(v[i] for v in vals) for i in range(3)],max=[max(v[i] for v in vals) for i in range(3)])
    acc.append(len(j['accessors']));j['accessors'].append(a)
   prim.append({'attributes':{'POSITION':acc[0],'NORMAL':acc[1]},'material':mat})
  mi=len(j['meshes']);j['meshes'].append({'name':name,'primitives':prim});node={'name':name,'translation':[x,0,z],'mesh':mi}
  if angle:node['rotation']=[0,math.sin(angle/2),0,math.cos(angle/2)]
  self.stages[stage]['children'].append(len(self.ns));self.ns.append(node)
 def finish(self):
  self.ns[0]['name']=f'castle-campaign-start-{self.house}-{self.layout}'
  write(self.j,self.bin,base/f'castle-campaign-start-{self.house}-{self.layout}.glb')
# Palette maps reference the existing material indices in each canonical castle.
# Narrow original courts have a separate mesh hierarchy for the main keep.
NARROW={
 'metal':(-3,(1,2,3,0,5),('flat','gable','hip'),3,5,False),
 'crimson':(-3,(1,2,3,4,5),('gable','hip','tower'),4,5,True),
 'raven':(-3,(0,2,3,4,6),('gable','hip','tower'),3,5,True),
 'frost':(-1.9,(1,2,3,4,6),('gable','gable','hip'),3,5,False),
 'thorn':(-3,(5,1,2,4,3),('gable','hip','gable'),4,5,False),
 'sun':(-3,(1,2,3,4,6),('dome','flat','hip'),3,5,False),
 'dragon':(-3,(1,2,3,4,6),('flat','dome','tower'),3,5,True),
 'moon':(-3,(1,2,3,4,6),('dome','hip','flat'),3,5,False),
}
# Wider compounds have fused original architecture meshes. Keep the original
# keep/motte and palisade untouched; fill the vacant lateral courtyards.
WIDE={
 'wolf':((2,8,4,5,1),('gable','hip','gable'),2,4,False),
 'crown':((0,1,2,7,3),('hip','gable','flat'),3,5,False),
 'stone':((0,1,2,7,3),('hip','flat','gable'),2,5,False),
 'char':((0,1,2,7,3),('hip','tower','flat'),3,5,True),
 'ashborne':((0,1,2,7,3),('gable','hip','tower'),2,4,True),
 'vein':((0,1,2,7,3),('gable','hip','tower'),2,4,True),
 'shade':((0,1,2,3,7),('flat','hip','gable'),3,5,False),
 'free':((2,9,4,5,1),('gable','hip','gable'),3,5,True)
}
def narrow(h,layout):
 cz,pal,styles,small,big,tower=NARROW[h];b=Build(h,layout)
 # Royal keep silhouette remains tall; make its footprint slightly smaller,
 # simply moving original geometry within the exact original stage-one wall.
 if layout=='a':
  shift=-1.8 if small==4 else 0
  b.movehall(cz,[shift,-2.45],[.72,.90,.55])
  for i,x in enumerate([-4.35,4.35]):
   st=styles[(i+1)%3]
   if st=='tower':st='hip'
   b.building('Front courtyard hall '+str(i+1),x,3.15 if h=='thorn' else 2.55,2.9,2.8 if h=='thorn' else 3.0,3.2+i*.45,1.6+i*.3,pal,style=st,angle=math.pi/2 if i==1 else 0)
  if small==4:
   b.building('Rear east annex',4.45,-2.8,3.0,3.0,3.4,1.9,pal,style=styles[0])
 else:
  # Split the front and rear courtyards around the original central keep.
  b.movehall(cz,[0,-2.6],[.55,.68 if h in ['sun','moon'] else .78,.54])
  for i,(x,z,w,d,height) in enumerate([(-4.6,-2.5,2.65,3.35,3.9),(4.6,-2.4,2.7,3.2,4.2),(-4.45,2.55,3.1,3.0,3.1),(4.45,2.65,2.8,2.8,3.35)]):
   style=styles[i%3]
   if h=='thorn' and i>=2:z+=.65;d-=.15
   if tower and i==1:style='tower';w=2.4;d=2.4;height=5.0
   elif style=='tower':style='hip'
   b.building('Split courtyard building '+str(i+1),x,z,w,d,height,1.5 if style=='flat' else 1.65,pal,style=style,angle=math.pi/2 if i%2 else 0)
 b.finish()
def wide(h,layout):
 pal,styles,small,big,tower=WIDE[h];b=Build(h,layout)
 # 2, 3, 4 or 5 independently roofed additions, sited outside the original
 # central architecture and leaving the existing main gate approach clear.
 n=small if layout=='a' else big
 if h=='free':n={'a':2,'b':3,'c':4,'d':5,'e':3}[layout]
 if n==2: spots=[(-8.4,-3.4,4.2,5.0,4.1),(8.4,2.7,4.0,4.7,3.5)]
 elif n==3:spots=[(-8.4,-4.0,3.9,4.4,4.3),(-8.3,3.5,3.8,4.2,3.3),(8.45,-1.7,4.2,6.0,4.8)]
 elif n==4:spots=[(-8.6,-3.8,3.8,4.2,4.2),(-8.3,3.4,3.8,4.0,3.4),(8.7,-4.0,3.8,4.1,4.45),(8.4,3.2,3.9,3.7,3.6)]
 else:spots=[(-8.65,-6,3.5,3.7,3.8),(-8.55,-.5,3.7,3.6,3.6),(-8.4,5.0,3.6,3.4,3.1),(8.55,-3.9,3.7,4.0,4.3),(8.4,3.25,3.8,3.55,3.5)]
 if h=='free' and layout=='e':spots=[(-8.5,-3.9,3.8,4.3,4.2),(-8.4,3.0,3.9,4,3.35),(8.8,-5.4,2.75,2.8,6.0)]
 # Wider canonical houses have central halls with different footprint widths.
 # Pull side additions farther into the open lateral chambers without crossing
 # the outer curtain. Preserve their original broad hall/annex eaves.
 if h!='free':
  spots=[(math.copysign(9.35,x),z,min(w,3.2),min(d,4.0),ht) for x,z,w,d,ht in spots]
 if h in ['wolf','vein']:
  if layout=='a':spots=[(-9.35,-5.3,2.9,3.8,4.1),(9.25,3.5,3.15,3.7,3.6)]
  else:spots=[(-9.35,-5.5,2.85,3.6,4.15),(-9.7,7.7,2.5,2.4,3.25),(9.3,-3.8,3.1,4.0,4.4),(9.3,3.2,3.1,3.7,3.6)]
 if h=='ashborne':
  spots=[(math.copysign(9.75,x),z,min(w,2.8),min(d,3.4),ht) for x,z,w,d,ht in spots]
 for i,(x,z,w,d,height) in enumerate(spots):
  style=styles[(i+(0 if layout=='a' else 1))%3]
  if (tower and layout=='b' and i==0) or (h=='free' and layout=='e' and i==2):style='tower';w=min(w,2.7);d=min(d,2.7);height=max(height,5.8)
  elif style=='tower':style='hip'
  b.building('Independent courtyard building '+str(i+1),x,z,w,d,height,1.7+i%2*.45,pal,style=style,angle=math.pi/2 if i%2 else 0)
 b.finish()
if __name__=='__main__':
 for h in NARROW:
  for l in 'ab':narrow(h,l)
 for h in WIDE:
  for l in ('abcde' if h=='free' else 'ab'):wide(h,l)

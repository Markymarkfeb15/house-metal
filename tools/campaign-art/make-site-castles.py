#!/usr/bin/env python3
"""Native 3-D, site-specific campaign castle structures; no original GLB changed.
Five distinct prototype floorplans with cumulative Stage1/2/3 architecture.
All house materials are copied from the corresponding original campaign model.
"""
import math, json, struct, hashlib, copy
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'assets/battle3d/models/castles'
TAU=math.pi*2
def canonical(h):
 b=(DIR/f'castle-{h}.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0]
 return json.loads(b[20:20+n]),hashlib.sha256(b).hexdigest()
def unit(v):
 q=np.linalg.norm(v)
 return v/q if q>1e-9 else v
def ring(x,z,r,n=16,angle=0):
 return [(x+r*math.cos(angle+TAU*i/n),z+r*math.sin(angle+TAU*i/n)) for i in range(n)]
class Castle:
 def __init__(self,house,site,recipe):
  old,sha=canonical(house);self.house=house;self.site=site;self.recipe=recipe;self.sourceSha=sha
  self.materials=copy.deepcopy(old['materials'])
  by={m['name'].lower().split()[-1]:i for i,m in enumerate(self.materials)}
  def mat(*names):
   for n in names:
    if n in by:return by[n]
   raise ValueError((house,names,by))
  self.stone=mat('wall','stone','timber');self.light=mat('walllight','light','trim','stone');self.dark=mat('recess','dark','walldark','door','shade');self.shade=mat('wallDark'.lower(),'shade','stone');self.roof=mat('roof','shade','roofshade','stone');self.roofShade=mat('roofshade','shade','roof','walldark');self.wood=mat('timber','wooddark','door','dark');self.trim=mat('accent','trim','light','walllight');self.banner=mat('housebanner');self.edges=mat('housebanneredge','housebanner')
  self.parts={i:{} for i in [1,2,3]};self.stage=1;self.metadata={}
 def tri(self,mat,a,b,c):
  a,b,c=map(lambda p:np.asarray(p,dtype=float),(a,b,c));n=unit(np.cross(b-a,c-a))
  if np.linalg.norm(n)<.1:return
  q=self.parts[self.stage].setdefault(mat,[]);q.extend([(*p,*n) for p in (a,b,c)])
 def face(self,mat,ps):
  for i in range(1,len(ps)-1):self.tri(mat,ps[0],ps[i],ps[i+1])
 def prism(self,mat,ps,y0,y1,upper=None):
  a=[(x,y0,z) for x,z in ps];b=[(x,y1,z)for x,z in (upper or ps)]
  for i in range(len(a)):
   k=(i+1)%len(a);self.face(mat,[a[i],b[i],b[k],a[k]])
  self.face(mat,list(reversed(b)));self.face(mat,a)
 def rockterrace(self,ps,y0,y1,upper=None):
  if not hasattr(self,'rockMats'):
   source=ROOT/'assets/battle3d/models/scenery/rock-1.glb';raw=source.read_bytes();native=json.loads(raw[20:20+struct.unpack_from('<I',raw,12)[0]])['materials'][0];self.rockMats=[]
   for k,f in enumerate([.25,.37,.51,.66] if self.house in ('char','ashborne') else [.55,.72,.88,1.03]):
    m=copy.deepcopy(native);m['name']='Campaign weathered slate facet '+str(k);rgb=m['pbrMetallicRoughness']['baseColorFactor'];m['pbrMetallicRoughness']['baseColorFactor']=[min(1,rgb[i]*f)for i in range(3)]+[rgb[3]];m['pbrMetallicRoughness']['roughnessFactor']=.96
    self.rockMats.append(len(self.materials));self.materials.append(m)
  upper=upper or ps;B=[];T=[];M=[];n=len(ps);cx=sum(x for x,z in ps)/n;cz=sum(z for x,z in ps)/n
  for i in range(n):
   a,b=ps[i],ps[(i+1)%n];u,v=upper[i],upper[(i+1)%n]
   for k,t in enumerate([0,.32,.69]):
    bx=a[0]*(1-t)+b[0]*t;bz=a[1]*(1-t)+b[1]*t;tx=u[0]*(1-t)+v[0]*t;tz=u[1]*(1-t)+v[1]*t
    f=.27+.39*((i*7+k*3)%11)/10;inward=.015+.065*((i*5+k*7)%9)/8
    mx=bx*(1-f)+tx*f;mz=bz*(1-f)+tz*f;mx=mx*(1-inward)+cx*inward;mz=mz*(1-inward)+cz*inward
    B.append((bx,y0,bz));T.append((tx,y1,tz));M.append((mx,y0+(y1-y0)*(.18+.52*((i*11+k*5)%13)/12),mz))
  for i in range(len(B)):
   j=(i+1)%len(B);m0=self.rockMats[(i*7+i//3)%4];m1=self.rockMats[(i*3+1+i//4)%4]
   self.tri(m0,B[i],M[i],M[j]);self.tri(m1,B[i],M[j],B[j]);self.tri(m1,M[i],T[i],T[j]);self.tri(m0,M[i],T[j],M[j])
  self.face(self.rockMats[2],list(reversed(T)));self.face(self.rockMats[1],B)
 def box(self,mat,x,z,w,d,y0,y1,angle=0):
  c,s=math.cos(angle),math.sin(angle)
  p=[(x+xx*c+zz*s,z-xx*s+zz*c)for xx,zz in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]]
  self.prism(mat,p,y0,y1)
 def cylinder(self,mat,x,z,r,y0,y1,rt=None,n=16,angle=math.pi/8):
  self.prism(mat,ring(x,z,r,n,angle),y0,y1,ring(x,z,r if rt is None else rt,n,angle))
 def wall(self,a,b,h=3.15,y=0,width=.7,mat=None,battles=True):
  x,z=a;u,v=b;dx=u-x;dz=v-z;l=math.hypot(dx,dz);ang=math.atan2(-dz,dx);mid=((x+u)/2,(z+v)/2);m=self.stone if mat is None else mat
  self.box(self.shade,*mid,l+.08,width+.18,y,y+.32,ang)
  self.box(m,*mid,l+.06,width,y+.32,y+h,ang)
  self.box(self.light,*mid,l+.11,width+.18,y+h-.23,y+h,ang)
  self.box(self.shade,*mid,l+.06,width+.04,y+h*.44,y+h*.44+.11,ang)
  for side in [-1,1]:
   px=mid[0]+side*math.sin(ang)*width/2;pz=mid[1]+side*math.cos(ang)*width/2
   self.masonry(px,pz,l,y,h,ang if side==1 else ang+math.pi,mat==self.wood)
  if battles:
   n=max(1,int(l/1.3))
   for k in range(n):
    t=(k+.5)/n;xx=x+t*dx;zz=z+t*dz
    self.box(m,xx,zz,min(.65,l/n*.61),width+.04,y+h,y+h+.54,ang)
    self.box(self.light,xx,zz,min(.69,l/n*.65),width+.11,y+h+.48,y+h+.57,ang)
 def polywalls(self,poly,gate=None,width=.72,h=3.15,y=0,mat=None):
  for i,a in enumerate(poly):
   b=poly[(i+1)%len(poly)]
   if gate is not None and i==gate:
    l=math.dist(a,b);t=(l-3.0)/2/l;u=1-t
    q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);v=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
    self.wall(a,q,h,y,width,mat);self.wall(v,b,h,y,width,mat)
   else:self.wall(a,b,h,y,width,mat)
 def panel(self,mat,px,pz,pts,angle=0,depth=0):
  C,S=math.cos(angle),math.sin(angle)
  self.face(mat,[(px+x*C+depth*S,y,pz-x*S+depth*C)for x,y in pts])
 def archpanel(self,px,pz,y,outer,inner,height,angle=0):
  center=y+height
  a=[(-outer,y),(outer,y)]+[(outer*math.cos(k*math.pi/10),center+outer*math.sin(k*math.pi/10))for k in range(11)]
  b=[(-inner,y+.07),(inner,y+.07)]+[(inner*math.cos(k*math.pi/10),center+inner*math.sin(k*math.pi/10))for k in range(11)]
  self.panel(self.light,px,pz,a,angle,.045);self.panel(self.dark,px,pz,b,angle,.067)
  self.panel(self.shade,px,pz,[(-outer-.05,y-.10),(outer+.05,y-.10),(outer+.05,y-.045),(-outer-.05,y-.045)],angle,.072)
 def masonry(self,px,pz,width,y,h,angle=0,timber=False):
  line=self.wood if timber else self.shade;step=.93 if timber else .82
  for i in range(max(0,int((h-.8)/step))):
   yy=y+.53+i*step
   self.panel(line,px,pz,[(-width/2+.02,yy),(width/2-.02,yy),(width/2-.02,yy+.034),(-width/2+.02,yy+.034)],angle,.014)
   for j in range(max(1,int(width/2.0))):
    xx=-width/2+(j+.25+(.5 if i%2 else 0))*width/max(1,int(width/2.0))
    if xx>width/2-.09:continue
    self.panel(line,px,pz,[(xx-.018,yy),(xx+.018,yy),(xx+.018,min(y+h-.07,yy+step)),(xx-.018,min(y+h-.07,yy+step))],angle,.014)
  if timber:
   for xx in [-width*.45,width*.45]:
    self.panel(self.wood,px,pz,[(xx-.065,y+.32),(xx+.065,y+.32),(xx+.065,y+h-.15),(xx-.065,y+h-.15)],angle,.032)
   yy=y+h*.55;self.panel(self.wood,px,pz,[(-width*.46,yy),(width*.46,yy),(width*.46,yy+.12),(-width*.46,yy+.12)],angle,.032)
 def heraldic_panel(self,x,z,y,w=.85,angle=0):
  self.panel(self.trim,x,z,[(-w*.56,y),(w*.56,y),(w*.56,y+.82),(-w*.56,y+.82)],angle,.07)
  self.panel(self.banner,x,z,[(-w*.48,y+.04),(w*.48,y+.04),(w*.48,y+.76),(-w*.48,y+.76)],angle,.083)
 def facade(self,x,z,w,d,y,h,levels=2,door=True):
  # Architectural details: stone framed vertical windows, plinths and belt courses.
  self.box(self.light,x,z,w+.15,d+.15,y,y+.32)
  self.box(self.stone,x,z,w,d,y+.32,y+h)
  for lv in range(1,levels):
   yy=y+h*lv/levels
   self.box(self.shade,x,z,w+.05,d+.05,yy,yy+.13)
   self.box(self.light,x,z,w+.10,d+.10,yy+.12,yy+.22)
  timber=self.house in ('free','wolf','thorn')
  for sign in [-1,1]:
   self.masonry(x,z+sign*d/2,w,y,h,0 if sign==1 else math.pi,timber)
   self.masonry(x+sign*w/2,z,d,y,h,sign*math.pi/2,timber)
  def win(px,pz,yy,rot):
   self.archpanel(px,pz,yy,.28,.15,.50,rot)
  for ly in range(levels):
   yy=y+.80+(ly+.22)*max(.8,(h-1.4)/levels)
   for sx in [-1,1]:
    for k in range(max(1,int(w/2.5))):
     xx=x+(k+.5)*w/max(1,int(w/2.5))-w/2
     if ly==0 and door and abs(xx-x)<.78 and sx==1:continue
     win(xx,z+sx*d/2,yy,0 if sx==1 else math.pi)
    for k in range(max(1,int(d/2.7))):
     zz=z+(k+.5)*d/max(1,int(d/2.7))-d/2
     win(x+sx*w/2,zz,yy,sx*math.pi/2)
  if door:
   self.box(self.light,x,z+d/2,1.35,.15,y+.20,y+2.15)
   self.box(self.wood,x,z+d/2+.04,.98,.19,y+.26,y+1.90)
   for k in [-.27,0,.27]:self.box(self.dark,x+k,z+d/2+.16,.035,.035,y+.35,y+1.83)
   self.box(self.light,x,z+d/2+.07,1.45,.24,y+2.04,y+2.24)
 def roof_gable(self,x,z,w,d,y,rh,axis='z'):
  # Native roof ridge, with eaves and raised shingle courses.
  rot=0 if axis=='z' else math.pi/2;c,s=math.cos(rot),math.sin(rot)
  def P(a,b,h):return (x+a*c+b*s,h,z-a*s+b*c)
  a,b=w*.55,d*.55;A=P(-a,-b,y);B=P(a,-b,y);C=P(a,b,y);D=P(-a,b,y);E=P(0,-b,y+rh);F=P(0,b,y+rh)
  self.face(self.roof,[A,D,F,E]);self.face(self.roofShade,[E,F,C,B])
  self.face(self.stone,[A,E,B]);self.face(self.stone,[D,C,F])
  # Fine ridge cap and strips follow the roof plane, preserving actual geometry.
  for side in [-1,1]:
   for k in range(1,5):
    xx=side*a*k/5;yy=y+rh*(1-k/5)+.035
    self.face(self.roof if k%2 else self.roofShade,[P(xx-.06,-b,yy),P(xx-.06,b,yy),P(xx+.06,b,yy),P(xx+.06,-b,yy)])
  self.box(self.roof,x,z,.14,d*1.12,y+rh-.04,y+rh+.10,rot)
 def hiproof(self,x,z,w,d,y,rh):
  a=w*.55;b=d*.55;ridge=min(b*.45,max(.05,b-a*.65))
  A=(x-a,y,z-b);B=(x+a,y,z-b);C=(x+a,y,z+b);D=(x-a,y,z+b);E=(x,y+rh,z-ridge);F=(x,y+rh,z+ridge)
  self.face(self.roof,[A,D,F,E]);self.face(self.roofShade,[E,F,C,B]);self.face(self.roof,[A,E,B]);self.face(self.roofShade,[D,C,F])
  self.box(self.roof,x,z,.14,max(.16,2*ridge+.1),y+rh-.04,y+rh+.10)
 def domedroof(self,x,z,r,y,rh):
  self.cylinder(self.light,x,z,r,y-.12,y+.15,n=16)
  for k in range(7):
   a=k*math.pi/14;b=(k+1)*math.pi/14
   self.cylinder(self.roof if k%3!=1 else self.roofShade,x,z,r*math.cos(a),y+.12+rh*math.sin(a),y+.12+rh*math.sin(b),r*math.cos(b),n=16)
  self.cylinder(self.trim,x,z,.115,y+rh+.1,y+rh+.46,.025,n=8)
 def keep(self,x,z,w,d,y,h,roof='flat',rh=2.0,axis='z',levels=2):
  self.facade(x,z,w,d,y,h,levels)
  if roof=='gable':
   if axis=='x':self.roof_gable(x,z,d,w,y+h,rh,'x')
   else:self.roof_gable(x,z,w,d,y+h,rh,'z')
  elif roof in ('hip','steep','pyramid'):
   self.hiproof(x,z,w,d,y+h,rh)
  elif roof=='dome':
   self.box(self.light,x,z,w+.13,d+.13,y+h-.12,y+h+.18)
   self.domedroof(x,z,min(w,d)*.47,y+h+.16,rh)
  else:
   self.box(self.shade,x,z,w+.24,d+.24,y+h-.26,y+h+.02)
   self.box(self.light,x,z,w+.33,d+.33,y+h+.02,y+h+.2)
   for side in [-1,1]:
    for k in range(max(2,int(w/1.5))):
     xx=x+(k+.5)*w/max(2,int(w/1.5))-w/2
     self.box(self.stone,xx,z+side*(d/2-.1),.52,.42,y+h+.2,y+h+.80)
    for k in range(max(2,int(d/1.5))):
     zz=z+(k+.5)*d/max(2,int(d/1.5))-d/2
     self.box(self.stone,x+side*(w/2-.1),zz,.42,.52,y+h+.2,y+h+.8)
   self.box(self.trim,x,z,w+.05,d+.05,y+h-.18,y+h-.08)
 def roundtower(self,x,z,r,y,h,roof='cone',rh=2.1,n=16):
  self.cylinder(self.light,x,z,r+.12,y,y+.3,n=n);self.cylinder(self.stone,x,z,r,y+.3,y+h,n=n)
  for frac in [.40,.75]:
   yy=y+h*frac;self.cylinder(self.light,x,z,r+.08,yy,yy+.13,n=n)
  # Real fine round masonry courses; radius remains within the existing
  # flared tower foot and cornice. Sparse vertical joints vary the courses.
  for i in range(max(0,int((h-.7)/.95))):
   yy=y+.55+i*.95;self.cylinder(self.shade,x,z,r+.014,yy,yy+.029,n=n)
   for k in range(8):
    a=TAU*(k+.5*(i%2))/8;px=x+(r+.013)*math.sin(a);pz=z+(r+.013)*math.cos(a)
    self.panel(self.shade,px,pz,[(-.018,yy),(.018,yy),(.018,min(y+h-.14,yy+.9)),(-.018,min(y+h-.14,yy+.9))],a,.006)
  for ly in range(max(1,int(h/3.0))):
   yy=y+1.2+ly*2.6
   for k in range(4):
    a=k*math.pi/2;px=x+(r+.02)*math.sin(a);pz=z+(r+.02)*math.cos(a)
    self.archpanel(px,pz,yy,.25,.15,.58,a)
  if self.site not in ('metalhold','highmere','stonehold','redwater','northpass','obsidian-pass'):
   self.archpanel(x,z+r,y+.24,.48,.32,min(1.15,h*.28),0)
  self.cylinder(self.light,x,z,r+.17,y+h-.25,y+h+.10,n=n)
  if roof=='cone':
   self.cylinder(self.roof,x,z,r*1.11,y+h+.10,y+h+.10+rh,.03,n=n)
   for k in range(1,5):
    t=k/6;yy=y+h+.10+rh*t;rr=r*1.11*(1-t)+.03*t
    self.cylinder(self.roofShade,x,z,rr+.01,yy,yy+.025,max(.03,rr-r*.015),n=n)
   self.cylinder(self.trim,x,z,.075,y+h+rh+.05,y+h+rh+.62,.035,n=8)
  elif roof=='dome':
   for k in range(6):
    a=k*math.pi/12;b=(k+1)*math.pi/12
    self.cylinder(self.roof,x,z,r*1.04*math.cos(a),y+h+.10+rh*math.sin(a),y+h+.10+rh*math.sin(b),r*1.04*math.cos(b),n=n)
  else:
   self.cylinder(self.roof,x,z,r+.14,y+h+.10,y+h+.24,n=n)
   for k in range(8):
    a=k*TAU/8;px=x+(r-.06)*math.sin(a);pz=z+(r-.06)*math.cos(a);self.box(self.stone,px,pz,.49,.43,y+h+.24,y+h+.78,a)
 def squaretower(self,x,z,w,y,h,roof='flat',rh=2):
  self.keep(x,z,w,w,y,h,roof,rh,levels=max(1,int(h/2.8)))
 def gate(self,x,z,width=3.0,h=4.2,y=0,roof='flat'):
  # Visible open gatehouse in the medieval miniature, with no hidden mechanics.
  flank=1.48
  for side in [-1,1]:
   self.box(self.light,x+side*(width/2+flank/2),z,flank+.14,1.82,y,y+.30)
   self.box(self.stone,x+side*(width/2+flank/2),z,flank,1.74,y+.30,y+h)
   self.box(self.light,x+side*(width/2+flank/2),z,flank+.16,1.9,y+h-.15,y+h+.12)
   self.box(self.dark,x+side*(width/2+flank/2),z+.89,.31,.08,y+h*.55,y+h*.73)
  self.box(self.shade,x,z,width+2*flank,1.70,y+h*.62,y+h*.76)
  self.box(self.stone,x,z,width+2*flank,1.70,y+h*.76,y+h)
  self.box(self.light,x,z,width+2*flank+.16,1.85,y+h-.06,y+h+.14)
  # Owner tint is only on actual banner cloth.
  self.box(self.trim,x,z+.91,1.35,.065,y+h*.77,y+h*.89)
  self.box(self.banner,x,z+.95,1.32,.065,y+h*.70,y+h*.86)
  for k in range(10):
   a=k*math.pi/10+.013;b=(k+1)*math.pi/10-.013;inn=width*.46;out=width*.55;cy=y+h*.34
   self.panel(self.light if k%2==0 else self.stone,x,z,[(inn*math.cos(a),cy+inn*math.sin(a)),(out*math.cos(a),cy+out*math.sin(a)),(out*math.cos(b),cy+out*math.sin(b)),(inn*math.cos(b),cy+inn*math.sin(b))],0,.93)
  for side in [-1,1]:
   self.masonry(x+side*(width/2+flank/2),z+.87,flank,y,h,0,False)
  if self.house=='metal':
   for dx,dy,sx in [(-.30,.02,.12),(-.10,.09,.12),(.11,.09,.12),(.30,.02,.12),(0,-.16,.25)]:
    self.panel(self.light,x,z,[(dx+sx*math.cos(TAU*k/8),y+h*.79+dy+sx*.68*math.sin(TAU*k/8))for k in range(8)],0,.976)
  if roof=='gable':self.roof_gable(x,z,1.95,width+2*flank,y+h+.15,1.4,'x')
  else:
   for k in range(5):
    xx=x+(k-2)*(width+2*flank-.4)/5
    self.box(self.stone,xx,z+.65,.52,.48,y+h+.12,y+h+.68)
 def flag(self,x,z,y,dir=1):
  self.box(self.wood,x,z,.095,.095,y,y+2.25)
  self.box(self.banner,x+dir*.44,z,.85,.065,y+1.33,y+2.12)
  self.box(self.edges,x+dir*.43,z,.89,.08,y+2.08,y+2.16)
 def finish(self,poly,gate,describe,turn=0,firstGate=None):
  firstGate=firstGate or gate
  if turn:
   assert turn in (1,2,3)
   def T(x,z):return (z,-x) if turn==1 else (-x,-z) if turn==2 else (-z,x)
   def rotate(row):
    x,y,z,nx,ny,nz=row;a,b=T(x,z);c,d=T(nx,nz);return (a,y,b,c,ny,d)
   for stage in self.parts.values():
    for mat,rows in stage.items():stage[mat]=[rotate(row)for row in rows]
   poly=[T(x,z)for x,z in poly];gate=T(*gate);firstGate=T(*firstGate)
  # Export compact independent native GLB with material names preserved, exact
  # face-normal geometry, stage nodes and no dependency on original GLB buffers.
  j={'asset':{'version':'2.0','generator':'House Metal site-specific castle architecture','extras':{'site':self.site,'house':self.house,'recipe':self.recipe,'sourceMaterialSHA256':self.sourceSha,'campaignOnly':True}},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'name':self.site+' structural castle','children':[1,2,3]}],'materials':self.materials,'meshes':[],'accessors':[],'bufferViews':[],'buffers':[{'byteLength':0}]}
  blob=bytearray();bounds={};groundFootprints={};visualFootprints={};projectedFootprints={};overall=[];tris=0
  def hull(points):
   pts=sorted(set((round(float(x),5),round(float(z),5))for x,z in points))
   def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
   def half(seq):
    a=[]
    for q in seq:
     while len(a)>1 and cross(a[-2],a[-1],q)<=0:a.pop()
     a.append(q)
    return a
   return half(pts)[:-1]+half(pts[::-1])[:-1] if len(pts)>2 else pts
  C=math.cos(math.radians(-24));S=math.sin(math.radians(-24))
  def acc(a,target,typ,ct):
   blob.extend(b'\0'*((-len(blob))%4));off=len(blob);bb=a.tobytes();blob.extend(bb);bv=len(j['bufferViews']);j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(bb),'target':target});q={'bufferView':bv,'componentType':ct,'count':len(a),'type':typ}
   if typ=='VEC3' and target==34962:q.update(min=a.min(0).tolist(),max=a.max(0).tolist())
   j['accessors'].append(q);return len(j['accessors'])-1
  for stage in [1,2,3]:
   primitives=[]
   for mat,rows in sorted(self.parts[stage].items()):
    vv=np.array(rows,dtype='<f4');tris+=len(vv)//3;overall.extend(vv[:,:3].tolist());uniq,inv=np.unique(vv,axis=0,return_inverse=True);idx=inv.astype('<u4' if len(uniq)>65535 else '<u2')
    primitives.append({'attributes':{'POSITION':acc(uniq[:,:3].copy(),34962,'VEC3',5126),'NORMAL':acc(uniq[:,3:].copy(),34962,'VEC3',5126)},'indices':acc(idx,34963,'SCALAR',5125 if idx.dtype.itemsize==4 else 5123),'material':mat,'mode':4})
   j['meshes'].append({'name':f'Stage{stage} structural architecture','primitives':primitives});j['nodes'].append({'name':f'Stage{stage}','mesh':stage-1})
   a=np.array(overall);key=str(stage);bounds[key]=[a.min(0).tolist(),a.max(0).tolist()]
   groundFootprints[key]=hull(a[a[:,1]<.42][:,[0,2]])
   visualFootprints[key]=hull(a[:,[0,2]])
   projectedFootprints[key]=hull([(C*x+S*z,.6*(-S*x+C*z)-.8*y)for x,y,z in a])
  j['buffers'][0]['byteLength']=len(blob);s=json.dumps(j,separators=(',',':')).encode();s+=b' '*((-len(s))%4);blob+=b'\0'*((-len(blob))%4)
  b=struct.pack('<4sII',b'glTF',2,28+len(s)+len(blob))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(blob),b'BIN\0')+blob
  id=f'castle-campaign-site-{self.site}-{self.house}';p=DIR/(id+'.glb');p.write_bytes(b)
  return {'id':id,'site':self.site,'house':self.house,'recipe':self.recipe,'description':describe,'structuralFootprint':poly,'gate':gate,'stageBounds':bounds,'stageGatePoints':{'1':firstGate,'2':gate,'3':gate},'groundHull':groundFootprints,'overheadGeometryHull':visualFootprints,'nativeProjectedHull':projectedFootprints,'triangles':tris,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'sourceMaterialSHA256':self.sourceSha}
def metalhold():
 c=Castle('metal','metalhold','H-winged keep')
 p=[(-12.2,-9.0),(-5.55,-9.0),(-5.55,-3.5),(5.55,-3.5),(5.55,-9.0),(12.2,-9.0),(12.2,9.0),(5.55,9.0),(5.55,3.5),(-5.55,3.5),(-5.55,9.0),(-12.2,9.0)]
 c.keep(-8.7,0,5.25,15.7,0,5.9,'flat',levels=2);c.keep(8.7,0,5.25,15.7,0,5.9,'flat',levels=2)
 c.keep(0,0,14.4,5.0,0,6.8,'flat',levels=2);c.heraldic_panel(0,2.5,4.5)
 c.stage=2;c.polywalls(p,gate=8,h=2.65,width=.67);c.gate(0,3.5,3,3.4)
 for x in [-10.9,10.9]:
  for z in [-7.7,7.7]:c.squaretower(x,z,2.65,0,7.3,'flat')
 for x in [-8.7,8.7]:c.flag(x,-7.4,7.3)
 c.stage=3
 c.squaretower(-8.7,-4.4,4.35,5.9,7.0,'flat');c.squaretower(8.7,-4.4,4.35,5.9,9.1,'flat')
 c.keep(0,0,5.3,4.6,6.8,3.1,'flat',levels=1);c.flag(-8.7,-4.4,13.65);c.flag(8.7,-4.4,15.75)
 return c.finish(p,[0,3.5],'H-shaped paired keeps, bridging hall, recessed front and rear courts',firstGate=[0,2.5])
def highmere():
 c=Castle('crimson','highmere','Tall octagonal tower precinct')
 p=[(-4.9,-8.0),(4.9,-8.0),(8.0,-4.9),(8.0,4.9),(4.9,8.0),(-4.9,8.0),(-8.0,4.9),(-8.0,-4.9)]
 c.roundtower(0,-1.0,3.35,0,9.0,'cone',4.0);c.keep(0,4.0,5.0,3.1,0,3.6,'gable',1.85,'x',1);c.heraldic_panel(0,5.55,2.4)
 c.stage=2;c.polywalls(p,gate=4,h=3.0,width=.72);c.gate(0,8.0,3.0,4.0)
 c.roundtower(-4.4,-5.0,1.85,0,5.7,'cone',2.65);c.roundtower(4.4,-5.0,1.85,0,5.7,'cone',2.65)
 c.roundtower(-4.9,5.3,1.55,0,4.8,'cone',2.4);c.roundtower(4.9,5.3,1.55,0,4.8,'cone',2.4)
 c.flag(-4.4,-5,8.45);c.flag(4.4,-5,8.45)
 c.stage=3
 # A separate dramatic rear spire, joined to the central tower by a raised wing.
 c.roundtower(0,-5.1,2.10,0,15.2,'cone',4.7)
 c.box(c.stone,0,-3.3,2.5,4.1,5.9,8.25);c.box(c.light,0,-3.3,2.65,4.24,8.17,8.43)
 c.flag(0,-5.1,20.5);c.flag(-4.9,5.3,7.35)
 return c.finish(p,[0,8.0],'Compact octagonal court, connected tall towers and red conical spires',turn=1,firstGate=[0,5.55])
def stonehold():
 c=Castle('stone','stonehold','Mountain terrace fortress')
 p=[(-12,-7.5),(-5,-9),(3,-7.7),(10.7,-6.0),(12.7,-2.0),(12.3,7.6),(6.6,8.9),(-6.7,8.9),(-12,5.5)]
 # Rock buttress masses and usable terraced levels: native site-local rock geometry.
 rock1=[(-12.8,-8),(-7,-10),(-1,-9.1),(2.0,-5),(.8,1),(-5.6,3.0),(-12.2,1)]
 rock2=[(1.0,-6.9),(9,-8),(12.9,-2.5),(10.8,3.0),(3.7,4),(0,1.2)]
 c.rockterrace(rock1,0,2.35,[(-11.8,-7.4),(-6.8,-9),(-1.8,-8.5),(1.4,-5),(.3,.3),(-5.5,2.3),(-11.4,.5)])
 c.rockterrace([(-10.9,-7.0),(-5.7,-8.7),(-2.4,-7.2),(-1,-3.4),(-4.2,-.7),(-9.7,-.4)],2.35,3.2)
 c.rockterrace(rock2,0,1.75,[(1.7,-6.0),(8.5,-7.3),(11.8,-2.3),(10.1,2.3),(4.1,3.1),(.7,1.0)])
 # Original Stone palette, round green-roofed keeps stepping up rock tiers.
 c.roundtower(-7.2,-4.3,2.5,3.2,5.6,'dome',.85);c.roundtower(5.9,-2.0,2.7,1.75,5.2,'dome',.95)
 c.keep(-1.8,4.0,6.0,4.5,0,3.9,'flat',levels=1);c.heraldic_panel(-1.8,6.25,2.55)
 c.stage=2;c.polywalls(p,gate=6,h=2.4,width=.74);c.gate(-.05,8.9,3.0,3.7)
 c.wall((-10.5,-5.2),(-5.0,-7.8),2.0,3.2,width=.60);c.wall((-5.0,-7.8),(-2.0,-5.0),2.0,3.2,width=.60)
 c.wall((2.0,-5.2),(8.4,-5.7),2.05,1.75,width=.62);c.wall((8.4,-5.7),(10.3,-2.5),2.05,1.75,width=.62)
 c.roundtower(-10,3.4,1.6,0,4.0,'dome',.65);c.roundtower(10.4,4.5,1.6,0,4.0,'dome',.65)
 c.flag(-7.2,-4.3,9.7);c.flag(5.9,-2,8.0)
 c.stage=3
 c.roundtower(-5.35,-6.5,1.8,3.2,9.1,'dome',.80)
 # Terraced connecting stone galleries joining the elevated structures.
 c.box(c.stone,-1.7,-3.1,7.3,2.45,2.3,5.4);c.box(c.trim,-1.7,-3.1,7.5,2.58,5.18,5.55)
 c.keep(6.5,2.2,3.6,3.2,1.75,4.9,'flat',levels=2);c.flag(-5.35,-6.5,13.3)
 return c.finish(p,[-.05,8.9],'Irregular mountain-founded terraces, rock buttresses and elevated round keeps',firstGate=[-1.8,6.25])
def redwater():
 c=Castle('frost','redwater','Long linear fortress')
 p=[(-12.7,-5.65),(12.7,-5.65),(12.7,5.65),(-12.7,5.65)]
 c.keep(0,-1.1,18.1,4.25,0,4.9,'gable',3.0,'x',2);c.heraldic_panel(0,1.025,2.85)
 c.stage=2;c.polywalls(p,gate=2,h=2.6,width=.72);c.gate(0,5.65,3.0,3.55,roof='gable')
 for x in [-11.0,11.0]:
  for z in [-4.2,4.2]:c.squaretower(x,z,2.95,0,5.85,'gable',2.1)
 for x in [-6.8,6.8]:c.keep(x,3.5,4.1,2.45,0,3.25,'gable',1.6,'x',1)
 c.flag(-11,-4.2,8.1);c.flag(11,-4.2,8.1)
 c.stage=3
 c.squaretower(-6.2,-2.0,3.7,4.9,5.3,'gable',2.7);c.squaretower(6.2,-2.0,3.7,4.9,5.3,'gable',2.7)
 c.keep(0,-1.1,8.85,3.3,4.9,4.0,'gable',2.15,'x',1);c.flag(-6.2,-2,13.05)
 return c.finish(p,[0,5.65],'Long east-west curtain fortress with low linear connecting halls and steep blue roofs',firstGate=[0,1.025])
def northpass():
 c=Castle('free','northpass','Ring court and fortified gateway')
 p=[(-3.8,-9),(3.8,-9),(9,-3.8),(9,3.8),(3.8,9),(-3.8,9),(-9,3.8),(-9,-3.8)]
 c.keep(0,-2.0,8.2,4.8,0,3.8,'gable',2.8,'x',1)
 c.polywalls(p,gate=4,h=2.2,width=.58,mat=c.wood)
 c.gate(0,9,3.0,2.95,roof='gable')
 c.stage=2
 c.keep(-5.3,0,3.5,4.25,0,3.7,'gable',2.0,'z',1);c.keep(5.3,0,3.5,4.25,0,3.7,'gable',2.0,'z',1)
 for x,z in [(-6.7,-5.9),(6.7,-5.9),(-6.7,5.8),(6.7,5.8)]:c.squaretower(x,z,2.55,0,4.8,'gable',1.8)
 c.flag(-6.7,-5.9,6.75);c.flag(6.7,-5.9,6.75)
 c.stage=3
 c.squaretower(0,-3.3,3.45,3.8,4.7,'gable',2.4);c.squaretower(-2.45,7.6,2.75,0,5.3,'gable',2.2);c.squaretower(2.45,7.6,2.75,0,5.3,'gable',2.2);c.flag(0,-3.3,11.0)
 return c.finish(p,[0,9],'Timbered octagonal ring court with a dominant paired gatehouse')
def obsidian():
 c=Castle('char','obsidian-pass','Ridge-line stronghold')
 p=[(-12.4,-5.7),(-7.7,-7.5),(1.7,-7.25),(11.6,-6.4),(12.8,-2.2),(12.8,6.4),(-12.4,6.4)]
 # The long, dark ridge is split into visible low and high rock shelves.
 c.rockterrace([(-13,-6.1),(-7.7,-8.2),(-1.3,-7.9),(1.2,-2.8),(-3.4,.7),(-12.7,.3)],0,2.0,[(-12.2,-5.7),(-7.5,-7.7),(-2.0,-7.4),(.4,-2.7),(-3.6,.2),(-12.0,0)])
 c.rockterrace([(-10.5,-6.8),(-4.2,-7.0),(-1.8,-4.5),(-3.9,-2.8),(-10,-3.0)],2.0,3.5)
 c.rockterrace([(0,-5.6),(8.9,-7.0),(12.8,-3.0),(10.9,1.2),(3.9,1.0)],0,1.1,[(.8,-5.0),(8.6,-6.5),(12,-3),(10.4,.7),(4.1,.5)])
 c.keep(-7.1,-4.75,6.8,3.5,3.5,4.8,'gable',2.65,'x',2)
 c.keep(6.2,-2.4,8.0,3.7,1.1,4.1,'gable',2.5,'x',2);c.heraldic_panel(6.2,-.55,3.65)
 c.stage=2;c.polywalls(p,gate=5,h=2.75,width=.68);c.gate(.2,6.4,3.0,3.85)
 c.squaretower(-10.35,-4.75,2.9,3.5,6.15,'gable',2.6);c.squaretower(10.0,-3.2,2.75,1.1,5.65,'gable',2.35)
 c.wall((-7.8,-3.0),(-2.0,-2.1),2.25,2.0,width=.65);c.wall((-2.0,-2.1),(2.3,-2.0),2.3,1.1,width=.65)
 c.keep(-6.8,3.1,5.25,2.8,0,3.2,'gable',1.75,'x',1);c.flag(-10.35,-4.75,12.3)
 c.stage=3
 c.squaretower(-5.6,-5.0,3.4,3.5,9.0,'gable',3.0);c.squaretower(5.6,-3.5,3.4,1.1,7.5,'gable',2.7)
 c.box(c.stone,-.2,-3.15,7.1,2.1,1.1,4.05);c.box(c.light,-.2,-3.15,7.25,2.2,3.91,4.15)
 c.flag(-5.6,-5.0,15.7);c.flag(5.6,-3.5,11.5)
 return c.finish(p,[.2,6.4],'Long ascending Char mountain fortress with two rock-founded citadels along a dark ridge',firstGate=[6.2,-.55])
def load_recipes(name):
 import importlib.util
 p=ROOT/'tools/campaign-art'/('site-castle-recipes-'+name+'.py')
 spec=importlib.util.spec_from_file_location('site_castle_'+name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return getattr(m,'build_'+name)
# Neutral stage-I settlements are built natively inside their existing reserved geometry.
import importlib.util as _neutral_import
_neutral_spec=_neutral_import.spec_from_file_location('neutral_start_settlements',ROOT/'tools/campaign-art/neutral-start-settlements.py')
_neutral_module=_neutral_import.module_from_spec(_neutral_spec);_neutral_spec.loader.exec_module(_neutral_module);_neutral_module.install(Castle)
def generate(batch='all'):
 designs=json.loads((ROOT/'tools/campaign-art/site-castle-designs.json').read_text())
 path=ROOT/'tools/campaign-art/site-castle-structures.json'
 results=[]
 if batch in ('all','six'):results.extend(f()for f in [metalhold,highmere,stonehold,redwater,northpass,obsidian])
 if batch in ('all','rest','north'):results.extend(load_recipes('north')(Castle,designs))
 if batch in ('all','rest','south'):results.extend(load_recipes('south')(Castle,designs))
 if batch=='all':merged={}
 elif path.exists():merged={r['site']:r for r in json.loads(path.read_text())}
 elif (ROOT/'tools/campaign-art/site-castle-prototypes.json').exists():merged={r['site']:r for r in json.loads((ROOT/'tools/campaign-art/site-castle-prototypes.json').read_text())}
 else:merged={}
 merged.update({r['site']:r for r in results})
 meta={r['name'].lower().replace(' ','-'):r for r in designs}
 for site,r in merged.items():
  d=meta[site];r['siteIndex']=d['i'];r['terrain']=d['terrain'];r['region']=d['region'];r['gateTurn']=d['gateTurn'];r['priorBounds']=d['priorBounds'];r['designConcept']=d['concept']
 rows=sorted(merged.values(),key=lambda r:r['siteIndex'])
 path.write_text(json.dumps(rows,indent=2)+'\n')
 if len(rows)==54:
  assert len({r['id']for r in rows})==54
  assert {r['siteIndex']for r in rows}=={r['i']for r in designs}
 for r in results:print(r['id'],r['triangles'],'triangles',r['bytes'],'bytes',r['stageBounds']['3'],r['gate'])
 return rows
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--batch',choices=['all','six','rest','north','south'],default='all');args=parser.parse_args();generate(args.batch)

import importlib.util,math,copy,json,random
from pathlib import Path
HERE=Path(__file__).parent
spec=importlib.util.spec_from_file_location('base',HERE/'make-site-castles.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
TAU=math.tau
class Hero(m.Castle):
 def __init__(self):
  super().__init__('metal','metalhold','H-winged keep')
  def add(name,rgb):
   i=len(self.materials);self.materials.append({'name':name,'pbrMetallicRoughness':{'baseColorFactor':[*rgb,1],'metallicFactor':0,'roughnessFactor':.94}});return i
  self.blocks=[add('Weathered granite '+str(i),rgb) for i,rgb in enumerate([[.14,.18,.21],[.19,.225,.26],[.22,.26,.295],[.26,.305,.34],[.29,.33,.36],[.16,.20,.24]])]
  self.coping=add('Silver blue cut ashlar',[.31,.355,.39])
  self.mortar=add('Charcoal granite recess',[.075,.09,.108])
  self.slate=add('Dark plum slate',[.055,.050,.075])
  self.tiles=[add('Slate course '+str(i),rgb) for i,rgb in enumerate([[.065,.052,.090],[.075,.060,.102],[.060,.049,.083],[.085,.069,.114]])]
  self.gold=add('Weathered bronze ornament',[.35,.24,.115])
  self.oak=add('Dark oak',[.095,.061,.04])
  self.glass=add('Lead glass',[.065,.095,.11])
  self.cloth=add('Royal plum fixed trim',[.15,.063,.22])
 def wallblock(self,px,pz,x0,x1,y0,y1,angle,depth,mat,bevel=.035):
  if x1-x0<.045 or y1-y0<.045:return
  C,S=math.cos(angle),math.sin(angle)
  def P(x,y,z):return (px+x*C+z*S,y,pz-x*S+z*C)
  b=min(bevel,(x1-x0)/5,(y1-y0)/5)
  a=[P(x0,y0,depth-.075),P(x1,y0,depth-.075),P(x1,y1,depth-.075),P(x0,y1,depth-.075)]
  f=[P(x0+b,y0+b,depth),P(x1-b,y0+b,depth),P(x1-b,y1-b,depth),P(x0+b,y1-b,depth)]
  self.face(mat,f)
  for i in [2]:self.face(mat,[a[i],a[(i+1)%4],f[(i+1)%4],f[i]])
 def stoneface(self,px,pz,w,y,h,rot,openings=()):
  # Actual relief cut masonry and negative-space openings, inset structural backing.
  rows=max(2,int(h/.82));dy=h/rows
  for i in range(rows):
   yy=y+i*dy+.025;top=y+(i+1)*dy-.025
   cuts=[(-w/2,w/2)]
   for xx,base,head,r in openings:
    if top<base or yy>head+r:continue
    half=r if yy<=head else math.sqrt(max(0,r*r-(yy-head)**2))
    lo,hi=xx-half-.03,xx+half+.03
    cuts=[(a,b) for l,u in cuts for a,b in [(l,min(u,lo)),(max(l,hi),u)] if b-a>.04]
   bw=1.75;left=-w/2-(i%2)*bw*.5
   while left<w/2:
    right=left+bw
    for a,b in cuts:
     lo,hi=max(a,left)+.018,min(b,right)-.018
     if hi-lo>.075:self.wallblock(px,pz,lo,hi,yy,top,rot,.055+(.009*((i+int((left+w)*3))%3)),self.blocks[(i*11+int((left+w)*13))%len(self.blocks)])
    left=right
  for xx,base,head,r in openings:self.cutarch(px,pz,xx,base,head,r,rot)
 def cutarch(self,px,pz,x,b,head,r,rot,door=False):
  # Recessed dark opening at depth -0.18 with cut stone voussoirs proud of facade.
  pts=[(x-r,b),(x+r,b)]+[(x+r*math.cos(k*math.pi/10),head+r*math.sin(k*math.pi/10))for k in range(11)]
  self.panel(self.oak if door else self.mortar,px,pz,pts,rot,-.10)
  rim=.17 if door else .105
  for side in [-1,1]:
   self.wallblock(px,pz,x+side*r-rim*(side<0),x+side*r+rim*(side>0),b,head,rot,.155,self.coping)
  for k in range(9):
   a=k*math.pi/9+.022;z=(k+1)*math.pi/9-.022
   p=[(x+r*math.cos(a),head+r*math.sin(a)),(x+(r+rim)*math.cos(a),head+(r+rim)*math.sin(a)),(x+(r+rim)*math.cos(z),head+(r+rim)*math.sin(z)),(x+r*math.cos(z),head+r*math.sin(z))]
   self.panel(self.coping if k%2 else self.blocks[3],px,pz,p,rot,.155)
   # Reveals run into the actual inset cavity.
   C,S=math.cos(rot),math.sin(rot)
   def P(q,d):return (px+q[0]*C+d*S,q[1],pz-q[0]*S+d*C)
   self.face(self.shade,[P(p[0],.15),P(p[3],.15),P(p[3],-.1),P(p[0],-.1)])
  if not door:
   self.wallblock(px,pz,x-r-.12,x+r+.12,b-.105,b,rot,.18,self.coping)
   self.panel(self.glass,px,pz,[(x-r*.73,b+.07),(x+r*.73,b+.07),(x+r*.73,head),(x-r*.73,head)],rot,-.085)
   self.wallblock(px,pz,x-.045,x+.045,b+.04,head+r*.75,rot,-.05,self.coping,.01)
  else:
   for dx in [-.4,-.2,0,.2,.4]:
    if abs(dx)<r*.8:self.wallblock(px,pz,x+dx-.017,x+dx+.017,b+.03,head+.05,rot,-.06,self.mortar,.01)
   self.wallblock(px,pz,x-r*.9,x+r*.9,b+.58,b+.66,rot,-.035,self.gold,.01)
 def facade(self,x,z,w,d,y,h,levels=2,door=True):
  self.box(self.mortar,x,z,w-.25,d-.25,y+.23,y+h)
  self.box(self.shade,x,z,w+.11,d+.11,y,y+.18);self.box(self.coping,x,z,w+.15,d+.15,y+.18,y+.32)
  for sign in [-1,1]:
   for width,px,pz,rot in [(w,x,z+sign*d/2,0 if sign==1 else math.pi),(d,x+sign*w/2,z,sign*math.pi/2)]:
    arr=[]
    for lv in range(levels):
     head=y+.68+(lv+.68)*(h-1.4)/levels
     for i in range(max(1,int(width/2.7))):
      xx=(i+.5)*width/max(1,int(width/2.7))-width/2
      if lv==0 and door and rot==0 and abs(xx)<.9:continue
      arr.append((xx,head-.60,head,.25 if width<5 else .30))
    if door and rot==0:arr.append((0,y+.32,y+1.58,.46))
    self.stoneface(px,pz,width,y+.32,h-.32,rot,arr)
    # Projecting corner ashlar quoins, impart vertical depth without expanding castle plan.
    for side in [-1,1]:
     for k in range(max(2,int((h-.32)/.65))):
      a=y+.32+k*.65;b=min(y+h-.12,a+.60)
      if b>a:self.wallblock(px,pz,side*(width/2-.29)-.22,side*(width/2-.29)+.22,a,b,rot,.12,self.coping)
  for lv in range(1,levels):
   yy=y+h*lv/levels
   self.box(self.shade,x,z,w+.18,d+.18,yy-.055,yy+.05)
   self.box(self.coping,x,z,w+.21,d+.21,yy+.05,yy+.16)
  self.box(self.shade,x,z,w+.14,d+.14,y+h-.22,y+h-.10)
 def keep(self,x,z,w,d,y,h,roof='flat',rh=2,axis='z',levels=2):
  self.facade(x,z,w,d,y,h,levels)
  self.box(self.shade,x,z,w+.24,d+.24,y+h-.26,y+h+.02)
  self.box(self.coping,x,z,w+.33,d+.33,y+h+.02,y+h+.20)
  # Recessed plum slate pitched roof with real staggered tiled surface, within old flat crown envelope.
  a=w*.39;b=d*.40
  self.box(self.slate,x,z,w*.87,d*.89,y+h+.18,y+h+.24)
  for side in [-1,1]:
   for k in range(5):
    v0=k/5;v1=(k+1)/5;xx0=x+side*a*v0;xx1=x+side*a*v1
    y0=y+h+.69-.43*v0;y1=y+h+.69-.43*v1
    n=max(3,int(2*b/.78))
    for j in range(n):
     z0=z-b+j*2*b/n;z1=z-b+(j+1)*2*b/n-.015
     self.face(self.tiles[(k*7+j)%4],[(xx0,y0,z0),(xx0,y0,z1),(xx1,y1,z1),(xx1,y1,z0)])
  self.box(self.slate,x,z,.12,2*b,y+h+.67,y+h+.76)
  for sign in [-1,1]:
   for width,px,pz,rot in [(w,x,z+sign*d/2,0 if sign==1 else math.pi),(d,x+sign*w/2,z,sign*math.pi/2)]:
    n=max(2,int(width/1.25))
    for k in range(n):
     xx=(k+.5)*width/n-width/2
     self.wallblock(px,pz,xx-.24,xx+.24,y+h-.45,y+h-.08,rot,.13,self.blocks[3])
     C,S=math.cos(rot),math.sin(rot);cx=px+xx*C-.07*S;cz=pz-xx*S-.07*C
     self.box(self.blocks[2],cx,cz,.53,.32,y+h+.2,y+h+.70,rot)
     self.box(self.coping,cx,cz,.58,.37,y+h+.70,y+h+.80,rot)
 def wall(self,a,b,h=3.15,y=0,width=.7,mat=None,battles=True):
  x,z=a;u,v=b;dx=u-x;dz=v-z;l=math.hypot(dx,dz);ang=math.atan2(-dz,dx);mid=((x+u)/2,(z+v)/2)
  self.box(self.shade,*mid,l+.08,width+.18,y,y+.32,ang)
  self.box(self.mortar,*mid,l+.06,width-.19,y+.32,y+h,ang)
  for sign in [-1,1]:
   px=mid[0]+sign*math.sin(ang)*width/2;pz=mid[1]+sign*math.cos(ang)*width/2
   self.stoneface(px,pz,l,y+.32,h-.32,ang if sign==1 else ang+math.pi)
  self.box(self.coping,*mid,l+.11,width+.18,y+h-.2,y+h,ang)
  if battles:
   n=max(1,int(l/1.22))
   for k in range(n):
    t=(k+.5)/n;xx=x+t*dx;zz=z+t*dz
    self.box(self.blocks[2],xx,zz,min(.66,l/n*.60),width+.04,y+h,y+h+.47,ang)
    self.box(self.coping,xx,zz,min(.70,l/n*.65),width+.11,y+h+.47,y+h+.57,ang)
 def gate(self,x,z,width=3.,h=4.2,y=0,roof='flat'):
  # Actual open arch assembled from masonry sides and arch spandrel; central gate void remains open.
  flank=1.48;outer=width+2*flank
  self.box(self.shade,x,z,outer+.12,1.80,y+h-.27,y+h+.15)
  for sign in [-1,1]:
   px=x+sign*(width/2+flank/2)
   self.box(self.mortar,px,z,flank-.16,1.58,y,y+h)
   for face in [-1,1]:self.stoneface(px,z+face*.85,flank,y+.27,h-.27,0 if face==1 else math.pi,[(0,y+h*.49,y+h*.65,.17)])
   self.box(self.coping,px,z,flank+.13,1.8,y,y+.27)
  r=width*.50;cy=y+h*.31
  for k in range(16):
   a=k*math.pi/16;bb=(k+1)*math.pi/16;x0=r*math.cos(a);x1=r*math.cos(bb);y0=cy+r*math.sin(a);y1=cy+r*math.sin(bb)
   self.face(self.blocks[2],[(x+x0,y0,z+.85),(x+x1,y1,z+.85),(x+x1,y+h-.22,z+.85),(x+x0,y+h-.22,z+.85)])
   self.face(self.shade,[(x+x0,y0,z-.85),(x+x1,y1,z-.85),(x+x1,y1,z+.85),(x+x0,y0,z+.85)])
   t=r+.26
   self.panel(self.coping,x,z,[(r*math.cos(a+.015),cy+r*math.sin(a+.015)),(t*math.cos(a+.015),cy+t*math.sin(a+.015)),(t*math.cos(bb-.015),cy+t*math.sin(bb-.015)),(r*math.cos(bb-.015),cy+r*math.sin(bb-.015))],0,.93)
  for k in range(5):
   xx=x+(k-2)*(outer-.4)/5
   self.box(self.blocks[2],xx,z+.65,.54,.48,y+h+.12,y+h+.56)
   self.box(self.coping,xx,z+.65,.58,.53,y+h+.56,y+h+.68)
  self.heraldic_panel(x,z+.96,y+h*.75,w=.72)
 def heraldic_panel(self,x,z,y,w=.85,angle=0):
  self.panel(self.gold,x,z,[(-w*.52,y),(w*.52,y),(w*.52,y+.75),(-w*.52,y+.75)],angle,.08)
  self.panel(self.banner,x,z,[(-w*.47,y+.04),(w*.47,y+.04),(w*.47,y+.70),(0,y+.01)],angle,.11)
  # Silver bear paw motif, sculpted medallion on fixed banner.
  for dx,dy,rr in [(-.22,.47,.075),(-.075,.53,.075),(.075,.53,.075),(.22,.47,.075),(0,.30,.15)]:
   self.panel(self.coping,x,z,[(dx*w+rr*w*math.cos(TAU*k/10),y+dy+rr*math.sin(TAU*k/10))for k in range(10)],angle,.126)
def build():
 c=Hero()
 p=[(-12.2,-9.0),(-5.55,-9.0),(-5.55,-3.5),(5.55,-3.5),(5.55,-9.0),(12.2,-9.0),(12.2,9.0),(5.55,9.0),(5.55,3.5),(-5.55,3.5),(-5.55,9.0),(-12.2,9.0)]
 c.keep(-8.7,0,5.25,15.7,0,5.9,'flat',levels=2);c.keep(8.7,0,5.25,15.7,0,5.9,'flat',levels=2)
 c.keep(0,0,14.4,5.0,0,6.8,'flat',levels=2);c.heraldic_panel(0,2.5,4.5,1.6)
 c.stage=2;c.polywalls(p,gate=8,h=2.65,width=.67);c.gate(0,3.5,3,3.4)
 for x in [-10.9,10.9]:
  for z in [-7.7,7.7]:c.squaretower(x,z,2.65,0,7.3,'flat')
 for x in [-8.7,8.7]:c.flag(x,-7.4,7.3)
 c.stage=3
 c.squaretower(-8.7,-4.4,4.35,5.9,7.0,'flat');c.squaretower(8.7,-4.4,4.35,5.9,9.1,'flat')
 c.keep(0,0,5.3,4.6,6.8,3.1,'flat',levels=1);c.flag(-8.7,-4.4,13.65);c.flag(8.7,-4.4,15.75)
 return c.finish(p,[0,3.5],'Royal H-winged keep with carved granite ashlar, inset arched windows, plum slate roofs and heraldic vaulted gateway',firstGate=[0,2.5])
if __name__=='__main__':
 r=build();(HERE/'metalhold-hero.json').write_text(json.dumps(r,indent=2)+'\n');print(r['triangles'],r['bytes'],r['stageBounds'])

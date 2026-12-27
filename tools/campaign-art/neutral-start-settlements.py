"""Native stage I neutral settlement yards inside already reserved castle outlines.

Move intact original Stage II wall/one or more grounded hall groups earlier,
without removing any mature architecture; fill remaining unoccupied ground with
small genuinely modeled service homes. All are cumulative native geometry.
No runtime, terrain or gameplay changes. Deterministic per-site choices.
"""
from functools import wraps
from pathlib import Path
import math,hashlib,json,copy
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2]
def point_in(p,x,z):
 inside=False
 for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
  if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:inside=not inside
 return inside
def distseg(p,a,b):
 ax,az=a;bx,bz=b;x,z=p;dx,dz=bx-ax,bz-az;n=dx*dx+dz*dz
 t=max(0,min(1,((x-ax)*dx+(z-az)*dz)/n)) if n else 0
 return math.hypot(x-ax-t*dx,z-az-t*dz)
def local_to_world(x,z,turn):
 return (z,-x) if turn==1 else (-x,-z) if turn==2 else (-z,x) if turn==3 else (x,z)
def projected(rows,turn):
 if not rows:return 0
 a=np.array(rows)[:,:3];x,z=a[:,0],a[:,2]
 if turn==1:x,z=z,-x
 elif turn==2:x,z=-x,-z
 elif turn==3:x,z=-z,x
 C,S=math.cos(math.radians(-24)),math.sin(math.radians(-24))
 p=np.stack([(C*x+S*z)*13,(.6*(-S*x+C*z)-.8*a[:,1])*13],axis=1)
 mn=p.min(0);mx=p.max(0);im=Image.new('1',tuple(np.ceil(mx-mn).astype(int)+3));d=ImageDraw.Draw(im)
 for tri in (p-mn+1).reshape(-1,3,2):d.polygon([tuple(q)for q in tri],fill=1)
 return int(np.count_nonzero(np.asarray(im)))
def groups(c,stage):return [v for rows in c.parts[stage].values() for v in rows]
def allrows(c):return [v for s in [1,2,3]for v in groups(c,s)]
def old_pixels(index):
 n=math.sin((index+1)*91.7+(7391+3)*17.3)*43758.5453;v='abcde'[int((n-math.floor(n))*5)]
 s=ROOT/'assets/battle3d/still'/('castle-campaign-start-free-'+v)
 j=json.loads(s.with_suffix('.json').read_text());x,y,w,h,*_=j['pics']['1'];a=np.asarray(Image.open(s.with_suffix('.webp')).convert('RGBA').crop((x,y,x+w,y+h)))[:,:,3]
 return int(np.count_nonzero(a>128)),v
def install(Castle):
 if getattr(Castle,'_neutralInstalled',False):return
 Castle._neutralInstalled=True
 # Record whole architectural groups, not primitive/material fragments. These
 # exact existing triangles can move into earlier native tier without duplication.
 for name in ['keep','squaretower','roundtower','polywalls','gate']:
  original=getattr(Castle,name)
  def wrap(orig,name):
   @wraps(orig)
   def call(c,*args,**kw):
    if c.house!='free' or getattr(c,'_neutralRecording',False):return orig(c,*args,**kw)
    c._neutralRecording=True
    try:
     stage=c.stage;before={m:len(v)for m,v in c.parts[stage].items()};res=orig(c,*args,**kw)
     spans={m:(before.get(m,0),len(v))for m,v in c.parts[stage].items()if len(v)>before.get(m,0)}
     if not hasattr(c,'_neutralGroups'):c._neutralGroups=[]
     c._neutralGroups.append({'name':name,'stage':stage,'spans':spans,'args':args})
     return res
    finally:c._neutralRecording=False
   return call
  setattr(Castle,name,wrap(original,name))
 original=Castle.finish
 def finish(c,p,gate,describe,turn=0,firstGate=None):
  if c.house!='free':return original(c,p,gate,describe,turn,firstGate)
  designs={x['name'].lower().replace(' ','-'):x for x in json.loads((ROOT/'tools/campaign-art/site-castle-designs.json').read_text())}
  row=designs[c.site];old,variant=old_pixels(row['i']);target=old*.62
  before=projected(groups(c,1),turn);rec=c._neutralGroups
  # Existing perimeter is a finished standalone enclosure even without the later
  # gatehouse. Retain the stage-II gateway and later watchtower silhouette.
  moved=[]
  enclosed=any(g['stage']==1 and g['name']=='polywalls'for g in rec)
  # Existing ground-level service halls (not towers or elevated unsupported wings)
  # establish an occupied courtyard from the first stage.
  hs=[g for g in rec if g['stage']==2 and g['name']=='keep' and len(g['args'])>=6 and abs(g['args'][4])<.05]
  hs.sort(key=lambda g:g['args'][2]*g['args'][3],reverse=True)
  if hs:moved.append(hs[0])
  # Ground occupancy of all future native geometry, not just stage I.
  old_all=allrows(c);grid=.25;extent=18;size=int(2*extent/grid)+1
  occ=Image.new('1',(size,size));paint=ImageDraw.Draw(occ)
  for v in np.asarray(old_all)[:,:3].reshape(-1,3,3):
   paint.polygon([((x+extent)/grid,(z+extent)/grid)for x,y,z in v],fill=1)
  occupied=np.array(occ)
  def free(x,z,w,d,outline=None):
   outline=outline or p
   margin=.25 if c.site in ("pinebarrow","oldmill","copperhill","redcliff","briar-glen") else .35
   # The full roof overhang and a small access margin must be empty in all
   # subsequent stages, separated from walls and gate route.
   a=w*.56+.18;b=d*.56+.18
   points=[(x+i*a,z+j*b)for i in [-1,0,1]for j in [-1,0,1]]
   if not all(point_in(outline,X,Z) and min(distseg((X,Z),l,r)for l,r in zip(outline,outline[1:]+outline[:1]))>margin for X,Z in points):return False
   # preserve open entry to existing keep from the perimeter; keep the front
   # gate passage and immediately interior 2.4m clear in the site-specific plan.
   if math.hypot(x-gate[0],z-gate[1])<3.5:return False
   i0=max(0,int((x-a+extent)/grid));i1=min(size,int((x+a+extent)/grid)+2)
   j0=max(0,int((z-b+extent)/grid));j1=min(size,int((z+b+extent)/grid)+2)
   return not np.any(occupied[j0:j1,i0:i1])
  def mark(x,z,w,d):
   a=w*.56+.18;b=d*.56+.18
   i0=max(0,int((x-a+extent)/grid));i1=min(size,int((x+a+extent)/grid)+2)
   j0=max(0,int((z-b+extent)/grid));j1=min(size,int((z+b+extent)/grid)+2);occupied[j0:j1,i0:i1]=True
  # Compact decorative homes with actual walls, recessed dark doors, timber
  # posts, low plinth, and native gabled roof. Score placements by available
  # width, geographic spread, and varied local orientation.
  homes=[];seed=int(hashlib.sha1(c.site.encode()).hexdigest()[:8],16)
  c.stage=1
  # The low early fence lies wholly within the future thicker stone curtain.
  # Stage II therefore replaces its visible silhouette by real masonry, not
  # by removing architecture. The same physical doorway remains open.
  if not enclosed:
   nearest=min(range(len(p)),key=lambda j:distseg(gate,p[j],p[(j+1)%len(p)]))
   for j,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
    x,z=a;u,v=b;dx,dz=u-x,v-z;L=math.hypot(dx,dz);ang=math.atan2(-dz,dx)
    if L<.5:continue
    sections=[(0.,1.)]
    if j==nearest:
     mid=max(0,min(1,((gate[0]-x)*dx+(gate[1]-z)*dz)/(L*L)));half=1.50/L
     sections=[(0,max(0,mid-half)),(min(1,mid+half),1)]
    for lo,hi in sections:
     ll=L*(hi-lo)
     if ll<.15:continue
     t=(lo+hi)/2;xx=x+t*dx;zz=z+t*dz
     rocky=row['terrain']=='mountain'
     c.box(c.shade if rocky else c.wood,xx,zz,ll+.015,.25,0,.26 if rocky else .14,ang)
     if rocky:c.box(c.stone,xx,zz,ll,.23,.24,1.22,ang)
     else:
      c.box(c.wood,xx,zz,ll,.17,.22,1.02,ang)
      c.box(c.shade,xx,zz,ll,.25,.98,1.10,ang)
     n=max(2,math.ceil(ll/1.33)+1)
     for k in range(n):
      t=lo+(hi-lo)*k/(n-1);xx=x+t*dx;zz=z+t*dz
      c.box(c.light if rocky else c.shade,xx,zz,.25,.26,0,1.32 if rocky else 1.26,ang)
   # Finished earth courtyard: triangulate the actual concave site boundary
   # rather than an enclosing rectangular plinth. Thin native soil only;
   # no change to real terrain/elevation/reservation/road movement.
   yardmat=next((i for i,m in enumerate(c.materials)if m['name'].lower().endswith(' motte')),c.shade)
   # Match the native earth motif but use a darker, weathered courtyard soil
   # rather than a broad flat pale platform. True native stairs/stone pathways
   # punctuate the open ground in front of the cottage doors.
   mm=copy.deepcopy(c.materials[yardmat]);mm['name']='Neutral weathered courtyard soil';v=mm['pbrMetallicRoughness']['baseColorFactor'];mm['pbrMetallicRoughness']['baseColorFactor']=[v[0]*.68,v[1]*.78,v[2]*.72,v[3]]
   yardmat=len(c.materials);c.materials.append(mm)
   poly=list(p)
   signed=sum(a[0]*b[1]-b[0]*a[1]for a,b in zip(poly,poly[1:]+poly[:1]))
   if signed<0:poly.reverse()
   def cross(a,b,q):return (b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0])
   def intri(a,b,d,q):return min(cross(a,b,q),cross(b,d,q),cross(d,a,q))>=-.000001
   ids=list(range(len(poly)));loops=0
   while len(ids)>2 and loops<500:
    loops+=1;found=False
    for k,i in enumerate(ids):
     u=ids[k-1];v=ids[(k+1)%len(ids)];a,b,d=poly[u],poly[i],poly[v]
     if cross(a,b,d)<=1e-6 or any(intri(a,b,d,poly[j])for j in ids if j not in (u,i,v)):continue
     c.tri(yardmat,(a[0],.045,a[1]),(d[0],.045,d[1]),(b[0],.045,b[1]));ids.pop(k);found=True;break
    if not found:break
   # A short stone approach just inside the actual opening. Individual paving
   # stones are placed only inside the exact polygon, leaving the gate gap.
   cx=sum(x for x,z in p)/len(p);cz=sum(z for x,z in p)/len(p)
   lx,lz=cx-gate[0],cz-gate[1];ll=math.hypot(lx,lz)
   if ll>1:
    dx,dz=lx/ll,lz/ll;ang=math.atan2(-dz,dx)
    for j in range(min(7,int(ll/.72))):
     t=.68+j*.72;xx=gate[0]+dx*t;zz=gate[1]+dz*t
     if all(point_in(p,xx+i*.5,zz+k*.5)for i in [-1,1]for k in [-1,1]):
      c.box(c.shade,xx,zz,.60,1.26,.046,.075,ang)
  def home(x,z,w,d,idx):
   h=2.0+((seed+idx*7)%5)*.16;rh=.95+((seed//17+idx*3)%4)*.18
   c.box(c.shade,x,z,w+.12,d+.12,0,.22)
   c.box(c.stone if (seed+idx)%3 else c.light,x,z,w,d,.22,h)
   # one complete doorway and contrasting wood framing on the visible face.
   c.box(c.wood,x,z+d*.5+.025,.55,.065,.27,1.26)
   for q in [-1,1]:
    c.box(c.shade,x+q*(w*.43),z+d*.5+.035,.10,.075,.22,h)
   c.box(c.shade,x,z+d*.5+.045,w*.94,.07,h-.12,h)
   c.box(c.dark,x+w*.5+.025,z,.05,.42,.91,1.40)
   if (seed+idx)%2:c.roof_gable(x,z,w,d,h,rh)
   else:c.roof_gable(x,z,d,w,h,rh,'x')
  # Sparse actual free yards, not pasted props: larger options first then small.
  dims=[(4.0,3.1),(3.2,3.65),(3.6,2.6),(2.8,3.0),(2.55,2.55),(2.2,2.35),(1.85,1.95),(1.55,1.75)]
  for idx in range(5):
   cand=[]
   for w,d in dims:
    for x in np.arange(-13.5,13.6,.75):
     for z in np.arange(-13.5,13.6,.75):
      if not free(float(x),float(z),w,d):continue
      spread=min([math.hypot(x-a,z-b)for a,b,*_ in homes]or[8])
      # modest front placement makes distinct visible roofs, but never covers the road mouth.
      face=local_to_world(float(x),float(z),turn)[1]
      tie=((int((x+20)*4)*17+int((z+20)*4)*31+seed)%19)/50
      cand.append((w*d+min(8,spread)*.35+face*.07+tie,float(x),float(z),w,d))
    if cand:break
   if not cand:break
   _,x,z,w,d=max(cand);home(x,z,w,d,idx);mark(x,z,w,d);homes.append((x,z,w,d))
   # Up to 5 unique homes only where all future geometry leaves space.
   if len(homes)>=3:break
  def move(g):
   stage=g['stage']
   for m,(a,b) in g['spans'].items():
    c.parts[1].setdefault(m,[]).extend(c.parts[stage][m][a:b])
  # Group spans refer to intact original lists; copy selected triangles to stage1
  # first, then remove the exact source intervals in descending order.
  existing1=groups(c,1);moved_ids={(g['stage'],id(g)) for g in moved}
  def predicted(extra=None):
   rows=existing1[:]
   for g in moved+([extra]if extra else []):
    for m,(a,b) in g['spans'].items():rows.extend(c.parts[g['stage']][m][a:b])
   return projected(rows,turn)
  value=predicted()
  # If initial native size still too small, promote a second authentic service
  # house where available; then a single grounded lower ward tower if necessary.
  candidates=[g for g in rec if g['stage'] in (2,3) and g not in moved and g['name']=='keep' and len(g['args'])>=6 and abs(g['args'][4])<.05]
  low=[g for g in rec if g['stage']==2 and g not in moved and g['name'] in ('squaretower','roundtower') and len(g['args'])>=5 and abs(g['args'][3])<.05 and g['args'][4]<6.2]
  candidates+=low
  while value<target and candidates:
   scored=[(predicted(g),i,g)for i,g in enumerate(candidates)]
   v,_,g=max(scored,key=lambda x:(x[0],-x[1]));candidates.remove(g)
   if v<=value:break
   moved.append(g);value=v
   if len(moved)>=4:break
  if c.site=='thistledown':
   # Its existing H fortress has only two independently finished roofs until
   # the other ward is present. Both original side halls belong to Stage I;
   # the later stage still adds its material stone curtain and gatehouse.
   for g in hs:
    if g not in moved:moved.append(g)
   value=predicted()
  if value<target and c.site in ("pinebarrow","oldmill","copperhill","redcliff","briar-glen"):
   # Even the genuinely open native stone gateway can precede the later
   # substantial curtain. Only a grounded original gateway may move.
   gate_candidates=[g for g in rec if g['stage']==2 and g['name']=='gate' and (len(g['args'])<5 or abs(g['args'][4])<.05)]
   if gate_candidates:
    g=gate_candidates[0];v=predicted(g)
    if v>value:moved.append(g);value=v
  if value<target and c.site in ("pinebarrow","oldmill","copperhill","redcliff","briar-glen"):
   # The approved compact zigzag/cross/L-shaped castles have open pockets
   # in their existing convex reserved footprint. One or two genuinely
   # separate small cottages can occupy such recesses without filling the
   # recognizable primary enclosure, touching real roads or expanding hulls.
   pts=sorted(set(tuple(q)for q in p))
   def cross(a,b,q):return (b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0])
   def half(seq):
    out=[]
    for q in seq:
     while len(out)>1 and cross(out[-2],out[-1],q)<=0:out.pop()
     out.append(q)
    return out
   hp=half(pts)[:-1]+half(pts[::-1])[:-1]
   for idx in range(2):
    cand=[]
    for w,d in [(2.45,2.65),(2.05,2.25),(1.65,1.85)]:
     for x in np.arange(-13.5,13.6,.5):
      for z in np.arange(-13.5,13.6,.5):
       if point_in(p,x,z) or not free(float(x),float(z),w,d,hp):continue
       cand.append((w*d+local_to_world(float(x),float(z),turn)[1]*.11,float(x),float(z),w,d))
     if cand:break
    if not cand:break
    _,x,z,w,d=max(cand);home(x,z,w,d,len(homes));mark(x,z,w,d);homes.append((x,z,w,d));existing1=groups(c,1);value=predicted()
    if value>=target:break
  # Redcliff's compact cross courtyard is physically full at all stages.
  # A modest earlier central guard tower rises within its exact eventual
  # Stage III donjon footprint; mature 3.8m tower completely encloses it.
  # This adds real native silhouette without widening or losing later growth.
  if c.site=='redcliff' and value<target:
   c.keep(0,0,3.40,3.40,5.25,4.34,'gable',1.64,'z',2)
   existing1=groups(c,1);value=predicted()
   # Four compact diagonal garden/storage yards occupy only the unused
   # concave corners inside the existing cross castle's convex reservation.
   # Clear open entrances and low timber edging preserve the four-gable
   # shape while giving the tiny estate actual finished courtyard space.
   for a,b,d in [
    ((-8.7,-3.9),(-4.2,-3.9),(-4.2,-8.5)),
    ((4.2,-8.5),(4.2,-3.9),(8.7,-3.9)),
    ((8.7,4.0),(4.2,4.0),(4.2,8.5)),
    ((-4.2,8.5),(-4.2,4.0),(-8.7,4.0))]:
    if (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])<0:b,d=d,b
    c.tri(yardmat,(a[0],.045,a[1]),(d[0],.045,d[1]),(b[0],.045,b[1]))
    # Two corner supports and a broken diagonal low fence, leaving a
    # distinct gap rather than an unbroken new wall around the site.
    e=max([(a,b),(b,d),(d,a)],key=lambda q:math.dist(*q));u,v=e;dx,dz=v[0]-u[0],v[1]-u[1];L=math.hypot(dx,dz);ang=math.atan2(-dz,dx)
    for lo,hi in [(0.08,.40),(.60,.92)]:
     t=(lo+hi)/2;xx=u[0]+t*dx;zz=u[1]+t*dz
     c.box(c.wood,xx,zz,L*(hi-lo),.18,.16,.68,ang)
     for t in [lo,hi]:c.box(c.shade,u[0]+t*dx,u[1]+t*dz,.22,.22,0,.82,ang)
    existing1=groups(c,1);value=predicted()
    if value>=target:break
  for g in moved:move(g)
  for stage in [2,3]:
   spans={}
   for g in moved:
    if g['stage']==stage:
     for m,ab in g['spans'].items():spans.setdefault(m,[]).append(ab)
   for m,rows in spans.items():
    for a,b in sorted(rows,reverse=True):del c.parts[stage][m][a:b]
    if not c.parts[stage][m]:del c.parts[stage][m]
  # Existing stage-II enclosure gate opening remains the real Stage-I entrance.
  c.stage=3
  result=original(c,p,gate,describe,turn,gate if not enclosed else firstGate)
  result['stageOneSettlement']={'oldVariant':variant,'oldAlpha':old,'initialProjectedAlpha':before,'newProjectedAlpha':projected(groups(c,1),0),'homeCount':len(homes),'houses':homes,'promoted':[{'stage':g['stage'],'type':g['name']}for g in moved],'target':target}
  return result
 Castle.finish=finish

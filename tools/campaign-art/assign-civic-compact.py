"""Choose a stable native donor / courtyard cell mapping using actual clipped pixel visibility.
Requires completed civic layer sheets and native donor sheets. No game state edits.
"""
from pathlib import Path
from PIL import Image
import json,math,sys,itertools,os,numpy as np
from functools import lru_cache
here=Path(__file__).resolve().parents[2];donor=Path(sys.argv[1]);still=here/'assets/battle3d/still';halls=donor/'assets/battle3d/still'
M=json.loads((here/'assets/battle3d/civic-compact-layouts.json').read_text())
ordinary=json.loads((donor/'tools/campaign-art/civic-hall-bounds.json').read_text())['houses']
compact_file=donor/'tools/campaign-art/civic-hall-compact-bounds.json';compact=json.loads(compact_file.read_text())['houses'] if compact_file.exists() else None
roles=['magetower','stables','barracks','armory']
levels=[str(k) for k in range(1,7)]
theta=math.radians(-24);co=math.cos(theta);si=math.sin(theta)
def proj(x,y,z):return co*x+si*z,.6*(-si*x+co*z)-.8*y
@lru_cache(maxsize=48)
def atlas(p):
 j=json.loads(p.with_suffix('.json').read_text());im=Image.open(p.with_suffix('.webp')).convert('RGBA');return im,j
@lru_cache(maxsize=2048)
def frame(p,key):
 im,j=atlas(p);x,y,w,h,ox,oy=j['pics'][key];return im.crop((x,y,x+w,y+h)),ox,oy,j['ppm']
def compare(c,role,house,fore,otherLayers,kind,view,vals,anisotropic=False):
 # Common horizontal and vertical fit across every completed building level.
 roleB=vals[house][role];W=max(x['width'] for x in roleB.values());L=max(x['length'] for x in roleB.values());H=max(x['height'] for x in roleB.values())
 if view:W,L=L,W
 hfit=min((c['box'][2]-c['box'][0])/W,(c['box'][3]-c['box'][1])/L);scale=round(min(hfit,c['height']/H),7)
 # Anisotropic is diagnostic, not selected for production. Keep native physical
 # geometry in final mapping; optional compact assets preserve actual 3D details.
 yfit=min(c['height']/H,scale*2.2) if anisotropic else scale
 p=halls/(('castle-campaign-civic-compact-' if kind=='compact' else 'castle-campaign-civic-halls-')+house)
 if not p.with_suffix('.json').exists():return None
 masks=[]
 for f,fox,foy,_ in [fore,*otherLayers]:
  fa=np.array(f.getchannel('A'),dtype=np.float32)/255;masks.append((fa,-fox,-foy))
 dest=proj(c['center'][0],c['groundY'],c['center'][1]);dest=[a*13 for a in dest];metrics=[];layers=[]
 for level in levels:
  b=roleB[level];im,ox,oy,ppm=frame(p,role+'-'+level+'-'+str(view));cx,cz=b['center'][0],b['center'][2]
  if view:cx,cz=cz,-cx
  center=proj(cx,b['min'][1],cz);sx=scale*13/ppm
  # Simulate screen vertical stretch while keeping ground pivot fixed.
  ratio=scale if not anisotropic else ((im.height/ppm-.8*b['height'])*scale+.8*b['height']*yfit)/(im.height/ppm)
  sy=ratio*13/ppm
  out=im.resize((max(1,round(im.width*sx)),max(1,round(im.height*sy))),Image.Resampling.LANCZOS)
  x0=round(dest[0]-(ox+center[0]*ppm)*sx);y0=round(dest[1]-(oy+center[1]*ppm)*sy);data=np.array(out,dtype=np.float32)/255;alpha=data[:,:,3].copy()
  rw,rh=out.size;cut=alpha.copy();structure=0
  for mi,(fa,fx,fy) in enumerate(masks):
   fh,fw=fa.shape;lx=max(fx,x0);ly=max(fy,y0);rx=min(fx+fw,x0+rw);ry=min(fy+fh,y0+rh)
   if lx<rx and ly<ry:cut[ly-y0:ry-y0,lx-x0:rx-x0]*=1-fa[ly-fy:ry-fy,lx-fx:rx-fx]
   if mi==0:structure=int((cut>10/255).sum())
  data[:,:,3]=cut
  total=int((alpha>10/255).sum());visible=int((cut>10/255).sum())
  # ensure pixels remain in projected native exact envelope with AA margin.
  Ls,Ts,Rs,Bs=[q*13 for q in c['screen']];xx=np.arange(x0,x0+rw);yy=np.arange(y0,y0+rh);outside=((xx[None,:]<Ls-2)|(xx[None,:]>Rs+2)|(yy[:,None]<Ts-2)|(yy[:,None]>Bs+2))
  overflow=int(((cut>10/255)&outside).sum())
  metrics.append(dict(level=int(level),total=total,visible=visible,structureVisible=structure,ratio=round(visible/max(1,total),4),overflow=overflow))
  layers.append((data,x0,y0))
 # Adjacent-rank visible RGBA change, aligned to the same castle origin.
 lx=min(x for _,x,y in layers);ly=min(y for _,x,y in layers);rx=max(x+a.shape[1] for a,x,y in layers);ry=max(y+a.shape[0] for a,x,y in layers)
 planes=[]
 for a,x,y in layers:
  z=np.zeros((ry-ly,rx-lx,4),dtype=np.float32);a=a.copy();a[:,:,:3]*=a[:,:,3:4];z[y-ly:y-ly+a.shape[0],x-lx:x-lx+a.shape[1]]=a;planes.append(z)
 differences=[int((np.abs(a-b).sum(2)>24/255).sum()) for a,b in zip(planes,planes[1:])]
 minVisible=min(m['visible'] for m in metrics);minRatio=min(m['ratio'] for m in metrics);minDiff=min(differences)
 return {'source':kind,'facing':view,'scale':round(scale,7),'yScale':round(yfit,7),'minVisible':minVisible,'minCoverage':minRatio,'minRankDifference':minDiff,'levels':metrics,'rankDifferences':differences}
def pair_score(x):return (x['minVisible']>0,x['minRankDifference']>0,x['minVisible'],x['minRankDifference'],x['minCoverage'],sum(k['visible'] for k in x['levels']),-max(k['overflow'] for k in x['levels']))
def stage_score(a):return (sum(x['minVisible']>0 for x in a),sum(x['minRankDifference']>0 for x in a),min(x['minVisible'] for x in a),min(x['minRankDifference'] for x in a),sum(x['minVisible'] for x in a),sum(x['minCoverage'] for x in a))
output={};failed=[];stats={'stages':0,'roles':0,'zeroVisible':0,'zeroRankDifference':0,'minVisible':100000,'minCoverage':1,'minRankDifference':100000,'bySource':{},'maxOverflow':0}
for variant,stages in M['layouts'].items():
 h=variant.split('-')[3];
 if os.environ.get('HOUSES') and h not in os.environ['HOUSES'].split(','):continue
 p=still/('castle-campaign-civic-'+variant.removeprefix('castle-campaign-'))
 if not p.with_suffix('.json').exists():continue
 for s,d in stages.items():
  table={}
  for k,c in enumerate(d['cells']):
   fore=frame(p,c['view']);cellDepth=-si*c['center'][0]+co*c['center'][1]
   otherLayers=[frame(p,s+'-slot-'+str(i)) for i,o in enumerate(d['slots']) if i!=c['slot'] and (not os.environ.get('CIVIC_ACTUAL_SORT') or -si*(o['box'][0]+o['box'][2])/2+co*(o['box'][1]+o['box'][3])/2>=cellDepth-1e-5)]
   for role in roles:
    options=[compare(c,role,h,fore,otherLayers,'ordinary',v,ordinary) for v in (0,1)]
    if compact:options.append(compare(c,role,h,fore,otherLayers,'compact',0,compact))
    options=[x for x in options if x]
    # if a resampled native pixel slightly crosses the projected bbox, diagnostic only:
    # antialias can add a one-pixel halo; the physical envelope is strictly fitted.
    table[k,role]=max(options,key=pair_score)
  scored=[(stage_score([table[k,role] for k,role in enumerate(perm)]),perm) for perm in itertools.permutations(roles)]
  score,perm=max(scored,key=lambda x:x[0]);assigned=[]
  for k,role in enumerate(perm):
   q={'cell':k,'role':role,**table[k,role]};assigned.append(q);stats['roles']+=1;stats['minVisible']=min(stats['minVisible'],q['minVisible']);stats['minCoverage']=min(stats['minCoverage'],q['minCoverage']);stats['minRankDifference']=min(stats['minRankDifference'],q['minRankDifference']);stats['maxOverflow']=max(stats['maxOverflow'],max(x['overflow'] for x in q['levels']))
   stats['bySource'][q['source']]=stats['bySource'].get(q['source'],0)+1
   if not q['minVisible'] or not q['minRankDifference']:
    if not q['minVisible']:stats['zeroVisible']+=1
    if not q['minRankDifference']:stats['zeroRankDifference']+=1
    failed.append([variant,s,role,k,q['minVisible'],q['minRankDifference'],q['source']])
  (output.setdefault(variant,{}))[s]=assigned;stats['stages']+=1
 print(variant,[stage_score(a) for a in output.get(variant,{}).values()],flush=True)
(here/'proof').mkdir(exist_ok=True)
out=here/'proof'/'native-compact-assignment.json';out.write_text(json.dumps({'layouts':output,'stats':stats,'failed':failed},separators=(',',':'))+'\n')
runtime={'v':1,'layouts':{v:{s:[{key:q[key] for key in ('cell','role','source','facing','scale','yScale')} for q in a] for s,a in g.items()} for v,g in output.items()}}
(here/'assets/battle3d/civic-compact-assignment.js').write_text('globalThis.hmCivicAssignment='+json.dumps(runtime,separators=(',',':'))+';\n')
print(json.dumps(stats));print('FAILURES',json.dumps(failed))

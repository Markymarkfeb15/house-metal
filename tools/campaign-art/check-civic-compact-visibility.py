"""Native visibility of independent completed roles, all 8 subsets of other
roles and union of their six ranks; exact rank products if conservative fails."""
from pathlib import Path
from PIL import Image
from functools import lru_cache
import json,sys,math,itertools,os,numpy as np
root=Path(__file__).resolve().parents[2];donor=Path(sys.argv[1]);halls=donor/'assets/battle3d/still';still=root/'assets/battle3d/still'
manifest=json.loads((root/'assets/battle3d/civic-compact-layouts.json').read_text())['layouts'];assignments=json.loads((root/'proof/native-compact-assignment.json').read_text())['layouts']
bounds={'ordinary':json.loads((donor/'tools/campaign-art/civic-hall-bounds.json').read_text())['houses'],'compact':json.loads((donor/'tools/campaign-art/civic-hall-compact-bounds.json').read_text())['houses']}
theta=-24*math.pi/180;co=math.cos(theta);si=math.sin(theta)
def proj(x,y,z):return co*x+si*z,.6*(-si*x+co*z)-.8*y
@lru_cache(maxsize=48)
def atlas(path):
 j=json.loads(path.with_suffix('.json').read_text());im=Image.open(path.with_suffix('.webp')).convert('RGBA');return im,j
@lru_cache(maxsize=2048)
def pic(path,key):
 im,j=atlas(path);x,y,w,h,ox,oy=j['pics'][key];return im.crop((x,y,x+w,y+h)),ox,oy,j['ppm']
def maskframe(path,key):
 im,ox,oy,ppm=pic(path,key);return np.array(im.getchannel('A'),dtype=np.float32)/255,-ox,-oy
def multiply(a,x0,y0,mask):
 m,fx,fy=mask;fh,fw=m.shape;rh,rw=a.shape
 l=max(fx,x0);t=max(fy,y0);r=min(fx+fw,x0+rw);b=min(fy+fh,y0+rh)
 if l<r and t<b:a[t-y0:b-y0,l-x0:r-x0]*=1-m[t-fy:b-fy,l-fx:r-fx]
def layer(v,s,q,c,lv,path,h):
 source=q['source'];role=q['role'];facing=q['facing'];scale=q['scale'];b=bounds[source][h][role][str(lv)]
 p=halls/(('castle-campaign-civic-compact-' if source=='compact' else 'castle-campaign-civic-halls-')+h)
 im,ox,oy,ppm=pic(p,f'{role}-{lv}-{facing}');cx,cz=b['center'][0],b['center'][2]
 if facing:cx,cz=cz,-cx
 center=proj(cx,b['min'][1],cz);dest=np.array(proj(c['center'][0],c['groundY'],c['center'][1]))*13;sx=scale*13/ppm
 out=im.resize((max(1,round(im.width*sx)),max(1,round(im.height*sx))),Image.Resampling.LANCZOS)
 x=round(dest[0]-(ox+center[0]*ppm)*sx);y=round(dest[1]-(oy+center[1]*ppm)*sx)
 a=np.array(out,dtype=np.float32)/255;alpha=a[:,:,3];multiply(alpha,x,y,maskframe(path,c['view']))
 return a,x,y
def union_region(a):
 l=min(x for p,x,y in a);t=min(y for p,x,y in a);r=max(x+p.shape[1] for p,x,y in a);b=max(y+p.shape[0] for p,x,y in a);return l,t,r,b
def plane(a,region):
 p,x,y=a;l,t,r,b=region;o=np.zeros((b-t,r-l,4),dtype=np.float32);o[y-t:y-t+p.shape[0],x-l:x-l+p.shape[1]]=p;return o
def count(ranks,region,masks):
 l,t,r,b=region;factor=np.ones((b-t,r-l),np.float32)
 for m in masks:multiply(factor,l,t,m)
 alpha=[x[:,:,3]*factor for x in ranks];visible=[int((x>10/255).sum()) for x in alpha]
 prem=[np.concatenate([x[:,:,:3]*a[:,:,None],a[:,:,None]],axis=2) for x,a in zip(ranks,alpha)]
 dif=[int((np.abs(a-b).sum(2)>24/255).sum()) for a,b in zip(prem,prem[1:])]
 return min(visible),min(dif),visible,dif
stats={'stages':0,'roles':0,'otherBuildSubsets':0,'exactRankCombosWhenNeeded':0,'conservativeFailures':0,'exactFailures':0,'minVisible':100000,'minRankDifference':100000};failures=[];worst=[]
for v,stages in manifest.items():
 if v not in assignments:continue
 h=v.split('-')[3];p=still/('castle-campaign-civic-'+v.removeprefix('castle-campaign-'))
 for s,d in stages.items():
  q=assignments[v][s];C=d['cells'];order=sorted(range(4),key=lambda k:(-si*C[k]['center'][0]+co*C[k]['center'][1],k))
  own={k:[layer(v,s,q[k],C[k],lv,p,h) for lv in range(1,7)] for k in range(4)};region={k:union_region(a) for k,a in own.items()};planes={k:[plane(a,region[k]) for a in own[k]] for k in range(4)}
  unions={k:(np.maximum.reduce([a[:,:,3] for a in planes[k]]),region[k][0],region[k][1]) for k in range(4)}
  old=[maskframe(p,s+'-slot-'+str(i)) for i in range(len(d['slots']))]
  for k in range(4):
   others=[j for j in range(4) if j!=k];minVis=100000;minDiff=100000;worstCase=None
   for subset in range(8):
    built={k}|{j for z,j in enumerate(others) if subset>>z&1};cellDepth=-si*C[k]['center'][0]+co*C[k]['center'][1];oldMasks=[old[i] for i,slot in enumerate(d['slots']) if not any(c in built for c in slot['cells']) and (not os.environ.get('CIVIC_ACTUAL_SORT') or -si*(slot['box'][0]+slot['box'][2])/2+co*(slot['box'][1]+slot['box'][3])/2>=cellDepth-1e-5)]
    later=[j for j in built if order.index(j)>order.index(k)]
    a,b,vis,dif=count(planes[k],region[k],oldMasks+[unions[j] for j in later]);stats['otherBuildSubsets']+=1
    if not a or not b:
     stats['conservativeFailures']+=1;realA=100000;realB=100000;realCase=None
     for ranks in itertools.product(range(6),repeat=len(later)):
      ma=[(planes[j][lvl][:,:,3],region[j][0],region[j][1]) for j,lvl in zip(later,ranks)]
      av,bv,vi,di=count(planes[k],region[k],oldMasks+ma);stats['exactRankCombosWhenNeeded']+=1
      if av<realA or bv<realB:realCase=[list(later),list(ranks),vi,di]
      realA=min(realA,av);realB=min(realB,bv)
     a,b=realA,realB
     if not a or not b:stats['exactFailures']+=1;failures.append({'variant':v,'stage':s,'role':q[k]['role'],'cell':k,'othersBuilt':sorted(built-{k}),'minVisible':a,'minRankDifference':b,'exactCase':realCase})
    if a<minVis or b<minDiff:worstCase=[sorted(built-{k}),a,b]
    minVis=min(minVis,a);minDiff=min(minDiff,b)
   stats['roles']+=1;stats['minVisible']=min(stats['minVisible'],minVis);stats['minRankDifference']=min(stats['minRankDifference'],minDiff);worst.append({'variant':v,'stage':s,'role':q[k]['role'],'cell':k,'minVisible':minVis,'minRankDifference':minDiff,'case':worstCase})
  stats['stages']+=1
 print(v,'checked',len(stages),flush=True)
out={'stats':stats,'failures':failures,'roles':worst};(root/'proof').mkdir(exist_ok=True);(root/'proof/native-compact-visibility-QA.json').write_text(json.dumps(out,separators=(',',':'))+'\n');print(json.dumps(stats));print('FAILURES',json.dumps(failures))

"""Exact native compact donor composition inspection, not live game rendering."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,math,sys,numpy as np
from functools import lru_cache
here=Path(__file__).resolve().parents[2];donor=Path(sys.argv[1]);original=Path(sys.argv[2]);proof=here/'proof';proof.mkdir(exist_ok=True)
M=json.loads((here/'assets/battle3d/civic-compact-layouts.json').read_text())['layouts'];A=json.loads((proof/'native-compact-assignment.json').read_text())['layouts']
B={'ordinary':json.loads((donor/'tools/campaign-art/civic-hall-bounds.json').read_text())['houses'],'compact':json.loads((donor/'tools/campaign-art/civic-hall-compact-bounds.json').read_text())['houses']}
still=here/'assets/battle3d/still';halls=donor/'assets/battle3d/still';theta=math.radians(-24);co=math.cos(theta);si=math.sin(theta)
def proj(x,y,z):return co*x+si*z,.6*(-si*x+co*z)-.8*y
@lru_cache(maxsize=24)
def atlas(p):
 j=json.loads(p.with_suffix('.json').read_text());im=Image.open(p.with_suffix('.webp')).convert('RGBA');return im,j
def pic(p,key):
 im,j=atlas(p);x,y,w,h,ox,oy=j['pics'][key];return im.crop((x,y,x+w,y+h)),ox,oy,j['ppm']
def put(c,layer,anchor,scale=1):
 im,ox,oy,ppm=layer
 if abs(scale-1)>1e-5:im=im.resize((max(1,round(im.width*scale)),max(1,round(im.height*scale))),Image.Resampling.LANCZOS)
 c.alpha_composite(im,(round(anchor[0]-ox*scale),round(anchor[1]-oy*scale)))
def comp(v,s,lv):
 d=M[v][s];h=v.split('-')[3];path=still/('castle-campaign-civic-'+v.removeprefix('castle-campaign-'));assign=A[v][s];anchor=(350,370);im=Image.new('RGBA',(700,650));put(im,pic(path,s+'-base'),anchor);layers=[]
 for k,c in enumerate(d['cells']):
  if not lv[k]:continue
  q=assign[k];b=B[q['source']][h][q['role']][str(lv[k])];scale=q['scale'];facing=q['facing'];cx,cz=b['center'][0],b['center'][2]
  if facing:cx,cz=cz,-cx
  dx,dy=proj(c['center'][0]-cx*scale,c['groundY']-b['min'][1]*scale,c['center'][1]-cz*scale)
  native=halls/(('castle-campaign-civic-compact-' if q['source']=='compact' else 'castle-campaign-civic-halls-')+h)
  layer=Image.new('RGBA',im.size);put(layer,pic(native,f'{q["role"]}-{lv[k]}-{facing}'),(anchor[0]+dx*13,anchor[1]+dy*13),scale*13/24)
  mask=Image.new('RGBA',im.size);put(mask,pic(path,c['view']),anchor);alpha=np.array(layer.getchannel('A'),dtype=np.float32)*(1-np.array(mask.getchannel('A'),dtype=np.float32)/255);layer.putalpha(Image.fromarray(np.round(alpha).astype(np.uint8)))
  layers.append((proj(c['center'][0],0,c['center'][1])[1],layer))
 for k,slt in enumerate(d['slots']):
  if not any(lv[j] for j in slt['cells']):
   layer=Image.new('RGBA',im.size);put(layer,pic(path,s+'-slot-'+str(k)),anchor);x,z,X,Z=slt['box'];layers.append((proj((x+X)/2,0,(z+Z)/2)[1],layer))
 for _,layer in sorted(layers,key=lambda x:x[0]):im.alpha_composite(layer)
 return im
samples=[('castle-campaign-start-metal-a','1','Metal • L1 start'),('castle-campaign-capital-frost','2','Frost • capital'),('castle-campaign-upgrade-char-a','3','Char • upgraded')]
canvas=Image.new('RGB',(1900,1300),'#30372e');dr=ImageDraw.Draw(canvas)
f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';font=lambda n,b=False:ImageFont.truetype(bold if b else f,n)
dr.text((25,18),'NATIVE COMPACT COURTYARD PROGRESSION',font=font(35,True),fill='#f6e9cb')
dr.text((25,66),'Exact existing castle land. Native 3D functional architecture appears only when completed; compact scale fits the courtyard.',font=font(21),fill='#e9d9b7')
for i,(v,s,title) in enumerate(samples):
 y=110+i*385;dr.text((25,y),title,font=font(26,True),fill='#fff1d0');o=pic(original/v,s);orig=Image.new('RGBA',(700,650));put(orig,o,(350,370));crop=(350-o[1]-10,370-o[2]-10,350-o[1]+o[0].width+10,370-o[2]+o[0].height+10)
 for j,(lv,lab) in enumerate([([0]*4,'Original / none'),([1,0,0,0],'Single L1 function'),([1]*4,'Four L1 functions'),([3]*4,'Four L3 functions'),([6]*4,'Four L6 functions')]):
  im=comp(v,s,lv) if any(lv) else orig;im=im.crop(crop);im.thumbnail((355,318),Image.Resampling.LANCZOS);x=j*380+10;dr.text((x+8,y+38),lab,font=font(18),fill='#e9d9b7');canvas.paste(im,(x+182-im.width//2,y+65+(315-im.height)//2),im)
canvas.save(proof/'native-compact-donor-progression.jpg',quality=95)

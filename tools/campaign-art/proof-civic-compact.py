"""Native compact layer QA: compare original castle still with base+visible decor reconstruction.
Draw four exact cell rectangles/masks over the structural base as inspection, never game art.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys,numpy as np
here=Path(__file__).resolve().parents[2]
orig=Path(sys.argv[1])
new=here/'assets/battle3d/still'
manifest=json.loads((here/'assets/battle3d/civic-compact-layouts.json').read_text())
proof=here/'proof';proof.mkdir(exist_ok=True)
board=Image.new('RGB',(1520,1260),'#30372e')
D=ImageDraw.Draw(board)
fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font=lambda n,b=False:ImageFont.truetype(bold if b else fontfile,n)
D.text((32,20),'COMPACT CIVIC COURTYARD • NATIVE LAYER PROOF',font=font(32,True),fill='#f6e9cb')
D.text((32,64),'Original castle geometry, exact same view. Colored marks are inspection only.',font=font(22),fill='#e9d9b7')
examples=[('castle-campaign-start-metal-a','1','Metal • L1 start'),
 ('castle-campaign-capital-frost','2','Frost • capital'),
 ('castle-campaign-upgrade-char-a','3','Char • upgraded')]
metrics=[]
def pic(sheet,key):
 d=json.loads((sheet.with_suffix('.json')).read_text());x,y,w,h,ox,oy=d['pics'][key]
 a=Image.open(sheet.with_suffix('.webp')).convert('RGBA').crop((x,y,x+w,y+h))
 return a,ox,oy
def place(dest,layer,origin):
 a,x,y=layer;dest.alpha_composite(a,(origin[0]-x,origin[1]-y))
for i,(variant,stage,title) in enumerate(examples):
 v=manifest['layouts'][variant][stage]
 o=orig/variant; n=new/('castle-campaign-civic-'+variant.removeprefix('castle-campaign-'))
 old=pic(o,stage);base=pic(n,f'{stage}-base')
 layers=[pic(n,f'{stage}-slot-{j}') for j in range(len(v['slots']))]
 canvas=Image.new('RGBA',(700,650));anchor=(350,370);A=canvas.copy();B=canvas.copy();C=canvas.copy()
 place(A,old,anchor);place(B,base,anchor);C=B.copy()
 for layer in layers:place(C,layer,anchor)
 a=np.array(A,dtype=int);c=np.array(C,dtype=int);mask=(a[:,:,3]>20)|(c[:,:,3]>20)
 ma=np.mean(np.abs(a[:,:,:3]-c[:,:,:3])[mask]);coverage=np.count_nonzero((a[:,:,3]>20)!=(c[:,:,3]>20));cnt=mask.sum()
 metrics.append(dict(variant=variant,stage=stage,meanColorDiff=round(float(ma),2),silhouetteXor=int(coverage),unionPixels=int(cnt),xorPercent=round(100*float(coverage)/cnt,2)))
 # Color-coded cell screen envelope plus native pixels of foreground structure
 inspect=B.copy(); colors=['#f9bd52','#6ee7bd','#67bbff','#e699f2'];dr=ImageDraw.Draw(inspect)
 for k,cell in enumerate(v['cells']):
  screen=cell['screen'];x0,y0,x1,y1=[(anchor[0] if j%2==0 else anchor[1])+val*13 for j,val in enumerate(screen)]
  # colored outline around exact donor screen volume; red mask shows structure clipping donor
  dr.rectangle((x0,y0,x1,y1),outline=colors[k],width=3);dr.text((x0+2,y0+2),str(k+1),font=font(18,True),fill=colors[k])
  p=pic(n,cell['view']);im=p[0];over=Image.new('RGBA',im.size,'#f15f4b');alpha=im.getchannel('A').point(lambda x:round(x*.55));over.putalpha(alpha);place(inspect,(over,p[1],p[2]),anchor)
 y=110+i*370;D.text((28,y),title,font=font(24,True),fill='#fff1d0')
 # same scale in each row, crop against original full bounds
 crop=(anchor[0]-old[1]-7,anchor[1]-old[2]-7,anchor[0]-old[1]+old[0].width+7,anchor[1]-old[2]+old[0].height+7)
 imgs=[A,B,C,inspect];labels=['Original native','Structural base','Recombined original slots','Cell envelope + masks']
 for j,(im,lab) in enumerate(zip(imgs,labels)):
  im=im.crop(crop);im.thumbnail((350,305),Image.Resampling.LANCZOS)
  x=j*380+15;D.text((x,y+32),lab,font=font(17),fill='#e9d9b7')
  board.paste(im,(x+175-im.width//2,y+58+(295-im.height)//2),im)
board.save(proof/'native-compact-layer-proof.jpg',quality=95)
(proof/'recomposition-metrics.json').write_text(json.dumps(metrics,indent=2))
print(json.dumps(metrics))

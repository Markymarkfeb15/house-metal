"""Compose same-camera level comparison from the actual native assets, plus actual
phone screenshots from tests/check.mjs. No model geometry, pixels or saves edited.
Run after the full Diamond throne test; output folder provided as argv[1]."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,re,sys
R=Path(__file__).resolve().parent.parent.parent;A=R/'assets/scenes';O=Path(sys.argv[1]);O.mkdir(parents=True,exist_ok=True)
s=(A/'throne-room.js').read_text();P=json.loads(re.search(r'/\*@lords\*/(\{.*?\});',s)[1])['15'];S=json.loads(re.search(r'/\*@seat\*/(\{.*?\});',s)[1])
font='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
F=lambda n,b=False:ImageFont.truetype(bold if b else font,n)
INK='#e5e9e4';DIM='#a8c0ae';BG='#142921';BORDER='#bfc9ce'
labels=['Raised marsh lodge','Timber strong house','Cut-stone wet court','Silver-ribbed vault','Guardian crocodile hall','Grand diamond citadel']
def room(l):
 im=Image.open(A/f'hall-15-{l}.webp').convert('RGBA');w,h=im.size
 for i,(x,y,ww,hh) in enumerate(P):
  if i==0:y+=S[str(l)] or 0
  actor=Image.open(A/f'lord-15-{i}.webp').convert('RGBA').resize((round(ww*w),round(hh*h)),Image.Resampling.LANCZOS)
  im.alpha_composite(actor,(round(x*w),round(y*h)))
 return im.convert('RGB')
def header(d,title,sub):
 d.text((42,24),title,font=F(42,True),fill=INK)
 d.text((44,83),sub,font=F(25),fill=DIM)
cw,ch=850,510;gap=22;pad=40;top=133;lh=55
im=Image.new('RGB',(2*cw+gap+2*pad,top+3*(ch+lh+gap)+64),BG);d=ImageDraw.Draw(im);header(d,'HOUSE DIAMOND  •  THE THRONE ROOM','Six real construction stages • identical camera and scale')
for l in range(1,7):
 x=pad+((l-1)%2)*(cw+gap);y=top+((l-1)//2)*(ch+lh+gap)
 pic=room(l).resize((cw,ch),Image.Resampling.LANCZOS);im.paste(pic,(x,y+lh));d.rectangle((x-1,y+lh-1,x+cw,y+lh+ch),outline=BORDER,width=2);d.text((x,y+9),f'LEVEL {l}  ·  {labels[l-1]}',font=F(26,True),fill=INK)
d.text((pad,im.height-49),'Native candidate artwork and removable actual game lord layers • not yet live',font=F(21),fill=DIM)
im.save(O/'diamond-throne-six-levels.webp',quality=88,method=6)
room(6).save(O/'diamond-throne-grand.webp',quality=90,method=6)
shots=[('Grand hall • left','diamond-throne-430-grand-left.png'),('Grand hall • center','diamond-throne-430-level-6.png'),('Grand hall • right','diamond-throne-430-grand-right.png')]
width=430;height=873;gap=16;pad=28;top=126;cap=45
m=Image.new('RGB',(3*width+2*gap+2*pad,top+cap+height+50),BG);d=ImageDraw.Draw(m);header(d,'HOUSE DIAMOND  •  ACTUAL PHONE VIEW','All 16 council places • swipe left or right')
for j,(label,name) in enumerate(shots):
 x=pad+j*(width+gap);p=Image.open(R/'tests/out'/name).convert('RGB').resize((width,height),Image.Resampling.LANCZOS);m.paste(p,(x,top+cap));d.text((x,top+9),label,font=F(23,True),fill=INK)
d.text((pad,m.height-37),'Actual native game capture at 430×873 CSS px • local candidate',font=F(20),fill=DIM)
m.save(O/'diamond-throne-phone.webp',quality=88,method=6)
print('Proof sheets',[(f.name,f.stat().st_size) for f in O.glob('diamond-throne-*.webp')])

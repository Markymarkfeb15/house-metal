"""Actual fresh-browser-game captures only; one sheet per native house."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent;root=here.parents[2];shots=root/'tests/out';out=here/'proofs';out.mkdir(exist_ok=True)
def font(size):
 try:return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
 except OSError:return ImageFont.load_default()
names={1:'Crimson — Edric',2:'Raven — Morran',4:'Thorn — Brennan',5:'Sun — Cassian',6:'Dragon — Emmerich',7:'Moon — Selene'};sizes=((430,873),(390,844),(375,667))
for h,name in names.items():
 sheet=Image.new('RGB',(3*430+40,70+sum(ht+42 for w,ht in sizes)+10),(19,24,33));d=ImageDraw.Draw(sheet);d.text((10,7),name+' — native portrait audience',fill='#f6e2b5',font=font(25))
 for j,label in enumerate(('Humble • castle 1–2','Strong • castle 3–4','Grand • castle 5–6')):d.text((10+j*440,41),label,fill='#e7d0a0',font=font(18))
 y=70
 for w,ht in sizes:
  d.text((10,y),f'{w} × {ht} • actual game, no mockup',fill='#c4ccd4',font=font(17));y+=28
  for t in (1,2,3):
   p=shots/f'rival-court-{h}-{t}-{w}x{ht}.png';im=Image.open(p).convert('RGB').resize((w,ht),Image.Resampling.LANCZOS);sheet.paste(im,(10+(t-1)*440+(430-w)//2,y))
  y+=ht+14
 sheet.save(out/(name.split(' ')[0].lower()+'.webp'),quality=86,method=6)

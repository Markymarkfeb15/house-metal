from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
root=Path(__file__).resolve().parents[3];A=root/'assets/scenes';P=root/'proofs';R=json.loads((A/'diamond-actors.json').read_text())
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';font=lambda n:ImageFont.truetype(F,n)
c=Image.new('RGB',(1356,884),'#19232b');d=ImageDraw.Draw(c)
d.text((18,13),'HOUSE DIAMOND • GROWING COURT',fill='#e7d6aa',font=font(25))
d.text((18,47),'Native 3D room renders + authentic game-model pose layers · standalone art proof, not live campaign',fill='#c1c8c3',font=font(15))
for i,title in enumerate(['Early timber lodge','Developed marsh hall','Grand diamond atrium']):
 p=Image.open(A/f'court-15-{i+1}.webp').convert('RGB')
 for k in [0,1,2]:
  a=R[str(k)];im=Image.open(A/f'ruler-15-{k}.webp').convert('RGBA');im=im.resize((round(a['w']*1080),round(a['h']*1900)),Image.Resampling.LANCZOS)
  x=a['right'] if k==2 else a['x'];p.paste(im,(round(x*1080),round(a['y']*1900)),im)
 x=18+i*448;d.text((x,78),title+' · '+str(i+1),font=font(19),fill='#e6d6ae')
 c.paste(p.resize((432,760),Image.Resampling.LANCZOS),(x,106))
c.save(P/'House-Diamond-native-courts.png')
# Compare the same exact S2 fit function at phone screens, and a separate alternate chimera audience.
s=Image.new('RGB',(1340,1305),'#19232b');d=ImageDraw.Draw(s)
d.text((16,10),'HOUSE DIAMOND • STANDALONE MOBILE FIT',font=font(23),fill='#e7d6aa')
d.text((16,42),'Same S2 CSS, fit math and native assets; controls illustrative only. Physical iPhone unverified.',font=font(14),fill='#bbbfb8')
items=[('430x873',1,''),('430x873',2,''),('430x873',3,''),('390x844',1,''),('375x667',2,''),('375x667',3,'-ava')]
for i,(sz,t,extra) in enumerate(items):
 p=Image.open(P/f'fit-{sz}-tier{t}{extra}.png').convert('RGB')
 p.thumbnail((410,590),Image.Resampling.LANCZOS);x=18+(i%3)*445;y=74+(i//3)*615
 d.text((x,y),sz.replace('x',' × ')+' · Tier '+str(t)+(' · Ava alternate' if extra else ''),fill='#e6d6ae',font=font(17))
 s.paste(p,(x+(410-p.width)//2,y+25))
s.save(P/'House-Diamond-court-mobile-fit.png')

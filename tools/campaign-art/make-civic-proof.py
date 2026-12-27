"""Visual QA from native baked pictures, common ground anchor and scale across all tiers."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json
P=Path('assets/battle3d/still')
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font=lambda n,s=False:ImageFont.truetype(B if s else F,n)
houses=['metal','char','frost','crimson','raven','thorn','sun','dragon','moon','wolf','crown','stone','ashborne','vein','shade','free']
kinds=['armory','stables','magetower','barracks']
titles=['ARMORY • SMITHY','STABLES • RANCH','MAGE TOWER • SHRINE','BARRACKS • YARD']
def load(h):
 p=P/('castle-campaign-civic-halls-'+h)
 return Image.open(p.with_suffix('.webp')).convert('RGBA'),json.load(open(p.with_suffix('.json')))['pics']
def pic(sheet,k):
 a,j=sheet; x,y,w,h,ox,oy=j[k]; return a.crop((x,y,x+w,y+h)),ox,oy
Path('proof').mkdir(exist_ok=True)
for h in ['metal','char','frost']:
 board=Image.new('RGB',(1500,1070),'#344036');d=ImageDraw.Draw(board)
 d.text((24,22),h.upper()+' • NATIVE BUILDING PROGRESSION',font=font(37,True),fill='#fff1cf')
 d.text((24,75),'Six actual geometry levels; same native scale and ground anchor; +15% exterior placement not shown.',font=font(19),fill='#e4dfc6')
 sheet=load(h)
 for l in range(1,7):d.text((210+(l-1)*212,122),f'LEVEL {l}',font=font(21,True),fill='#efdcaa')
 for row,(k,title) in enumerate(zip(kinds,titles)):
  y=158+row*218;d.rectangle((7,y,1491,y+209),fill='#2d372f' if row%2==0 else '#39453b')
  d.text((17,y+15),title.split(' • ')[0],font=font(17,True),fill='#f2e2b8')
  d.text((17,y+42),title.split(' • ')[1],font=font(15),fill='#d2c9b0')
  for l in range(1,7):
   a,ox,oy=pic(sheet,f'{k}-{l}-0');scale=1.4
   a=a.resize((round(a.width*scale),round(a.height*scale)),Image.Resampling.LANCZOS)
   cx=210+(l-1)*212+85;cy=y+169;board.paste(a,(round(cx-ox*scale),round(cy-oy*scale)),a)
 board.save('proof/Civic-'+h.title()+'-level-progression.jpg',quality=94)
board=Image.new('RGB',(1320,1880),'#303b32');d=ImageDraw.Draw(board)
d.text((25,24),'ALL 16 CASTLE STYLES • NATIVE LEVEL III',font=font(35,True),fill='#fff1d0')
d.text((25,73),'Exact castle-native palettes, four recognizable building types, no copied concept art.',font=font(19),fill='#e2d9c1')
for i,h in enumerate(houses):
 col=i%2;row=i//2;x=col*660;y=116+row*218
 d.rectangle((x+6,y,x+655,y+211),fill='#405045' if row%2 else '#29362d')
 d.text((x+20,y+11),h.upper(),font=font(22,True),fill='#f2dfb2');sheet=load(h)
 for j,k in enumerate(kinds):
  a,ox,oy=pic(sheet,k+'-3-0');scale=.95
  a=a.resize((round(a.width*scale),round(a.height*scale)),Image.Resampling.LANCZOS)
  cx=x+90+j*160;cy=y+161;board.paste(a,(round(cx-ox*scale),round(cy-oy*scale)),a)
  d.text((x+33+j*160,y+184),k,font=font(14),fill='#e1d6bc')
board.save('proof/Civic-all-house-styles.jpg',quality=94)

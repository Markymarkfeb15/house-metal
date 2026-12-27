"""Native original castle + four level-VI current civic donors, household architectural audit."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys,os
P=Path(os.environ.get('CIVIC_CASTLE_STILLS','assets/battle3d/still')); C=Path('assets/battle3d/still')
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';font=lambda n,b=False:ImageFont.truetype(B if b else F,n)
profiles={
'metal':'Approved • gray masonry / crenellated eaves','frost':'Approved • pale stone / blue steep gables','char':'Approved • dark stone / deep crimson roofs',
'crimson':'Round arches • red hipped gable / cone', 'raven':'Pointed Gothic • steep dark gable / spire',
'thorn':'Green ivy • crossed half-timber gables','sun':'Gilded domes • round colonnades','dragon':'Rose sandstone • gold dome / crenels',
'moon':'Pale marble • silver dome / blue bands','wolf':'Timber framing • shingle roof / braces',
'crown':'White ashlar • blue hipped roof / layered cone','stone':'Round green roof • cylindrical masonry',
'ashborne':'Charcoal buttresses • orange pyramid','vein':'Copper hipped roof • blue stone / wheel crest',
'shade':'Stepped blockwork • crenellated parapet','free':'Plain timber • rough gables / simple beams'}
def pic(dir,p,key):
 p=dir/p;j=json.load(open(p.with_suffix('.json')))['pics'][key];im=Image.open(p.with_suffix('.webp')).convert('RGBA')
 return im.crop((j[0],j[1],j[0]+j[2],j[1]+j[3]))
def board(houses,name):
 W,H=1600,120+len(houses)//2*460;b=Image.new('RGB',(W,H),'#26372f');d=ImageDraw.Draw(b)
 d.text((25,18),'CASTLE-MATCHED ARCHITECTURE • EVERY CIVIC HOUSE',font=font(34,True),fill='#f8e6c1')
 d.text((25,70),'Original native castle (left) and four actual Level VI miniature models (right), enlarged for inspection.',font=font(20),fill='#ddd8bc')
 for i,h in enumerate(houses):
  x=(i%2)*800;y=120+(i//2)*460;d.rectangle((x+8,y,x+790,y+450),fill='#304238' if i%2 else '#1f3028')
  d.text((x+22,y+12),h.upper(),font=font(25,True),fill='#f9e8b8')
  d.text((x+22,y+47),profiles[h],font=font(17),fill='#ded8ba')
  c=pic(P,'castle-'+h,'3');c.thumbnail((330,335),Image.Resampling.LANCZOS);b.paste(c,(x+176-c.width//2,y+76+175-c.height//2),c)
  d.text((x+87,y+419),'ORIGINAL CASTLE',font=font(17,True),fill='#d0d6b9')
  for k,role in enumerate(['armory','stables','magetower','barracks']):
   im=pic(C,'castle-campaign-civic-halls-'+h,role+'-6-0')
   # common native physical pixels, scaled 1.28x for mobile readability
   im=im.resize((round(im.width*1.28),round(im.height*1.28)),Image.Resampling.LANCZOS)
   px=x+445+(k%2)*215;py=y+80+(k//2)*184
   b.paste(im,(px-im.width//2,py+139-im.height),im)
   d.text((px-42,py+147),role.upper(),font=font(13,True),fill='#e0ddbd')
 b.save('proof/'+name,quality=94)
if '--priority' in sys.argv:board(['raven','thorn','shade','dragon','wolf','crown'],'Civic-style-priority-six.jpg')
else:
 board(['metal','char','frost','crimson','raven','thorn','sun','dragon'],'Civic-style-castle-match-1.jpg')
 board(['moon','wolf','crown','stone','ashborne','vein','shade','free'],'Civic-style-castle-match-2.jpg')

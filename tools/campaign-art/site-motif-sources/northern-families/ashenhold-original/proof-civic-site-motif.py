"""Real native Ashenhold castle and civic motif crops, not a map mockup."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys,os
root=Path('assets/battle3d/still');out=Path(sys.argv[1] if len(sys.argv)>1 else 'proof');out.mkdir(parents=True,exist_ok=True)
site=os.environ.get('CIVIC_SITE','ashenhold');house=os.environ.get('CIVIC_SITE_HOUSE','ashborne')
ff='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';fs='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';F=lambda n:ImageFont.truetype(ff,n);S=lambda n:ImageFont.truetype(fs,n)
BG='#dedfd1';head='#252b30';text='#4a5553'
old='castle-campaign-civic-halls-'+house;new='castle-campaign-civic-site-'+site+'-halls';castle='castle-campaign-site-'+site+'-'+house
roles=['armory','stables','barracks','magetower']
def crop(base,key):
 j=json.load(open(root/(base+'.json')));p=j['pics'][key];x,y,w,h,ox,oy=p;return Image.open(root/(base+'.webp')).convert('RGBA').crop((x,y,x+w,y+h)),ox,oy

def paste(im,base,key,x,y,sc):
 a,ox,oy=crop(base,key);a=a.resize((round(a.width*sc),round(a.height*sc)),Image.Resampling.LANCZOS);im.paste(a,(round(x-ox*sc),round(y-oy*sc)),a)
W,H=1360,1050;im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,W,83),fill=head);d.text((20,12),site.upper()+' • GOTHIC CIVIC QUARTER',font=F(28),fill='white');d.text((20,49),'Actual native castle reference and new site-local civic geometry • enlarged inspection',font=S(18),fill='#d0d7cc')
paste(im,castle,'3',200,357,1.05);d.text((24,95),'ACTUAL LOCAL KEEP',font=F(18),fill=head);d.text((24,469),'Tall charcoal donjons',font=S(16),fill=text);d.text((24,493),'Steep rectangular copper gables',font=S(16),fill=text)
for i,r in enumerate(roles):
 X=410+(i%2)*470;Y=100+(i//2)*470
 d.rectangle((X+5,Y+5,X+461,Y+455),outline='#a8b2a4',width=1);d.text((X+16,Y+15),r.upper(),font=F(20),fill=head)
 d.text((X+52,Y+46),'Earlier donor • tier 6',font=S(16),fill=text);d.text((X+264,Y+46),'New native • tier 6',font=S(16),fill=text)
 paste(im,old,r+'-6-0',X+113,Y+295,1.6);paste(im,new,r+'-6-0',X+346,Y+295,1.6)
 d.text((X+18,Y+415),'Identical grounded footprint and role props',font=S(14),fill=text)
d.text((24,552),'NEW LOCAL MOTIF',font=F(18),fill=head);d.text((24,581),'• Full steep gables instead of pyramids',font=S(15),fill=text);d.text((24,607),'• Dark slate chapel roofs and copper seams',font=S(15),fill=text);d.text((24,633),'• Recessed narrow Gothic lancets',font=S(15),fill=text);d.text((24,659),'• Buttressed charcoal masonry',font=S(15),fill=text);d.text((24,685),'• True tier growth, unchanged role props',font=S(15),fill=text)
im.save(out/'Ashenhold-Native-Local-Contrast.jpg',quality=93)
W,H=1320,1130;im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,W,77),fill=head);d.text((20,12),'ASHENHOLD • NATIVE CIVIC TIER GROWTH',font=F(28),fill='white');d.text((20,47),'Actual native view crops • no terrain compositing • all tiers separately baked',font=S(18),fill='#d0d7cc')
for i,r in enumerate(roles):
 Y=82+i*258;d.rectangle((10,Y,1310,Y+252),outline='#a8b2a4',width=1);d.text((20,Y+12),r.upper(),font=F(19),fill=head)
 for n,(l,v) in enumerate([(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(6,1)]):
  X=102+n*184;d.text((X-32,Y+37),f'Tier {l}'+(' / 90°' if v else ''),font=S(14),fill=text);paste(im,new,f'{r}-{l}-{v}',X,Y+207,1.28)
im.save(out/'Ashenhold-Native-All-Tiers.jpg',quality=93)

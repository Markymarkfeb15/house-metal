"""Use the existing castle's exact native material colors on its smaller B-scale quarters."""
import struct,json,copy
from pathlib import Path
root=Path('assets/battle3d/models')
def read(p):
 b=Path(p).read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),bytes(b[28+n:])
def write(j,b,p):
 x=json.dumps(j,separators=(',',':')).encode();x+=b' '*((-len(x))%4);b+=b'\0'*((-len(b))%4);Path(p).write_bytes(struct.pack('<4sII',b'glTF',2,28+len(x)+len(b))+struct.pack('<I4s',len(x),b'JSON')+x+struct.pack('<I4s',len(b),b'BIN\0')+b)
def mat(j,*opts):
 for op in opts:
  q=next((m for m in j['materials'] if m['name'].lower().split()[-1]==op.lower()),None)
  if q is not None:return q
 raise ValueError(opts)
palettes={}
for h in ['wolf','sun']:
 j,_=read(root/'castles'/f'castle-{h}.glb')
 stone=mat(j,'wall','stone');light=mat(j,'walllight','light','stone');dark=mat(j,'recess','dark','walldark','shade')
 roof=mat(j,'roof','shade','roofshade','walldark');wood=mat(j,'wooddark','timber','door','dark')
 trim=mat(j,'accent','trim','walllight','light');shade=mat(j,'roofshade','shade','roof','walldark')
 mapping={'stone':stone,'stoneDark':shade,'plaster':stone,'wood':wood,'woodDark':dark,'roof':roof,'slate':roof,'roofRed':trim if h=='metal' else roof,'door':dark,'trim':light,'gold':trim,'iron':dark,'HouseCloth':mat(j,'HouseBanner')}
 def tint(m,amount):
  r=copy.deepcopy(m);v=r['pbrMetallicRoughness']['baseColorFactor'];r['pbrMetallicRoughness']['baseColorFactor']=[min(1,x*amount) for x in v[:3]]+[v[3]];return r
 if h=='wolf':
  mapping.update(wardStone=mat(j,'stone'),woodHoney=mat(j,'woodlight'),woodWarm=mat(j,'wall'),tileCopper=mat(j,'roof'),tileDark=mat(j,'roofshade'))
 else:
  mapping.update(sandLight=light,sandDark=shade,sunGold=tint(roof,1.22))
 if h=='char':mapping['roofRed']=mat(j,'roofshade','roof')
 # Native canonical linear material RGB values converted to display-space swatches
 # (renderer lighting still determines actual pixels). Parent uses for road/plinth colors.
 def css(m):
  def srgb(x):return min(255,max(0,round(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055))))
  return '#'+''.join(f'{srgb(c):02x}' for c in m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1,1,1,1])[:3])
 palettes[h]={'stone':css(stone),'light':css(light),'dark':css(dark),'roof':css(roof),'trim':css(trim)}
 for kind in ['armory','stables','magetower','barracks']:
  p=root/'scenery'/f'civic-hall-{h}-{kind}.glb'
  a,b=read(p)
  for i,m in enumerate(a['materials']):
   name=m['name']
   if name in mapping:
    a['materials'][i]=copy.deepcopy(mapping[name]);a['materials'][i]['name']='HouseBanner' if name=='HouseCloth' else 'District '+name
  write(a,b,p)
Path('tools/campaign-art/civic-hall-palette.json').write_text(json.dumps(palettes,separators=(',',':'))+'\n')

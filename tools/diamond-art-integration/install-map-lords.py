"""Keep original 60 lord fallbacks byte-exact; register the four native Diamond-only atlas files."""
import pathlib,json,hashlib,shutil
BASE=pathlib.Path('assets/campaign3d');NEW=pathlib.Path('diamond-map-fixture')
read=lambda p:json.loads(p.read_text().split('globalThis.hmMapLords=')[1].strip().rstrip(';'))
a=read(BASE/'map-lords.js');b=read(NEW/'map-lords.js')
for k,f in [('pics','map-lords'),('far','map-lords-far'),('walks','map-lords-walk')]:
 dest=BASE/(f.replace('map-lords','map-lords-diamond')+'.webp');shutil.copyfile(NEW/(f+'.webp'),dest)
 for key,row in b[k].items():assert key.startswith('15:');a[k][key]=row
a['diamondV']=b['v'];assert len(a['pics'])==len(a['far'])==len(a['walks'])==64
(BASE/'map-lords.js').write_text('// Stock original map-lords atlases plus separately loaded native Diamond atlas.\nglobalThis.hmMapLords='+json.dumps(a,separators=(',',':'))+';\n')

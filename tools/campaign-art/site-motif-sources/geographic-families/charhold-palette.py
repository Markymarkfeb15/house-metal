"""Native Charhold dark roof variant, exact source geometry/owner masks preserved."""
import argparse,json,struct,hashlib,copy
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('--repo',required=True,type=Path);parser.add_argument('--out',required=True,type=Path);a=parser.parse_args();r=a.out.resolve();repo=a.repo.resolve()
src=r/'civic-family-free-timber/assets/battle3d/models/scenery';out=r/'civic-family-free-charred/assets/battle3d/models/scenery'
out.mkdir(parents=True,exist_ok=True);(r/'civic-family-free-charred/proof').mkdir(exist_ok=True)

def load(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
j,_=load(repo/'assets/battle3d/models/castles/castle-campaign-site-charhold-free.glb')
recess=next(m for m in j['materials'] if m['name'].endswith(' Recess'));shade=copy.deepcopy(recess)
base=recess['pbrMetallicRoughness']['baseColorFactor'];shade['pbrMetallicRoughness']['baseColorFactor']=[x*.78 for x in base[:3]]+[base[3]]
rows=[]
for f in sorted(src.glob('*.glb')):
 a,b=load(f);n=0
 for i,m in enumerate(a['materials']):
  if m['name'] in ['District roof','District roofRed','District slate','District tileCopper','District tileDark']:
   m2=copy.deepcopy(shade if m['name']=='District tileDark' else recess);m2['name']=m['name'];a['materials'][i]=m2;n+=1
 assert n>0
 raw=json.dumps(a,separators=(',',':')).encode();raw+=b' '*((-len(raw))%4)
 blob=struct.pack('<4sII',b'glTF',2,28+len(raw)+len(b))+struct.pack('<I4s',len(raw),b'JSON')+raw+struct.pack('<I4s',len(b),b'BIN\0')+b
 q=out/f.name;q.write_bytes(blob);a2,b2=load(q);assert b2==b
 rows.append({'id':q.name,'materials':n,'meshBinarySHA256':hashlib.sha256(b).hexdigest(),'sha256':hashlib.sha256(blob).hexdigest()})
(r/'civic-family-free-charred/proof/charhold-palette.json').write_text(json.dumps(rows,indent=2))

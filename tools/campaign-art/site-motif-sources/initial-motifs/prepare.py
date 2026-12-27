"""Prepare exact initial Stonehold and Southwatch/Windmere native motif sources."""
import argparse,hashlib,json,shutil
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo',required=True,type=Path)
parser.add_argument('--out',required=True,type=Path)
parser.add_argument('--node-modules',required=True,type=Path)
parser.add_argument('--geographic-source',type=Path,help='Existing geographic-families template folder; default sibling')
a=parser.parse_args();repo=a.repo.resolve();out=a.out.resolve();src=Path(__file__).resolve().parent;geo=(a.geographic_source or src.parent/'geographic-families').resolve()
locked=json.loads((src/'exact-source-sha256.json').read_text())
for fam,homes,templates,env in [('stone',['stone'],src/'stone','civic-style-envelope.json'),('sun-wolf',['sun','wolf'],geo,'civic-prior-bounds.json')]:
 p=out/('civic-initial-'+fam);t=p/'tools/campaign-art';t.mkdir(parents=True,exist_ok=True);(p/'proof').mkdir(exist_ok=True)
 (p/'tools/battle-art').mkdir(parents=True,exist_ok=True)
 for path in (repo/'tools/battle-art').glob('*'):
  if path.is_file():shutil.copyfile(path,p/'tools/battle-art'/path.name)
 for kind in ['scenery','castles']:(p/'assets/battle3d/models'/kind).mkdir(parents=True,exist_ok=True)
 (p/'assets/battle3d/still').mkdir(parents=True,exist_ok=True)
 sy=p/'node_modules'
 if not sy.exists():sy.symlink_to(a.node_modules.resolve())
 for n in ['make-civic-halls.mjs','make-civic-special.mjs','color-civic-halls.py','color-civic-special.py']:
  b=(templates/n).read_bytes()
  if fam=='sun-wolf' and n.endswith('.mjs'):b=b.replace(b"roofmat);\n\n if(style==='wolf'){",b"roofmat);\n \n if(style==='wolf'){",1)
  assert hashlib.sha256(b).hexdigest()==locked[fam]['templates'][n],(fam,n)
  (t/n).write_bytes(b)
 for n in ['compress-civic-halls.mjs','measure-compact-civic-halls.py']:
  shutil.copyfile(repo/'tools/campaign-art'/n,t/n)
 for source,dest in [('civic-style-envelope.json','civic-style-envelope.json'),('civic-hall-bounds.json','civic-prior-bounds.json'),('civic-special-bounds.json','civic-special-envelope.json')]:
  if fam=='stone' and dest=='civic-prior-bounds.json':continue
  if fam=='sun-wolf' and dest=='civic-style-envelope.json':continue
  b=(repo/'tools/campaign-art'/source).read_bytes()
  assert hashlib.sha256(b).hexdigest()==locked[fam]['bounds'][dest],(fam,source)
  (t/dest).write_bytes(b)
 for h in homes:
  b=(repo/f'assets/battle3d/models/castles/castle-{h}.glb').read_bytes()
  assert hashlib.sha256(b).hexdigest()==locked[fam]['donor'][h],h
  (p/f'assets/battle3d/models/castles/castle-{h}.glb').write_bytes(b)
 print(fam,'exact prior source and input hashes verified:',p)

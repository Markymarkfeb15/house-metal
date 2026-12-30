"""Pack H2's revised levels 1–5 only. Keep the approved level 6 pixels and its two far atlases byte-for-byte."""
import copy,hashlib,json,os,sys
from pathlib import Path
import pack_house_castles as P
N=('Oldmill','Briar Glen','Brackenfield','Glenwatch')
R=Path(sys.argv[1])
for n in N:
 for k in P.KEYS:
  if k[0]=='6':continue
  stem=R/(P.slug(n)+'-'+k[0]+('-snow' if 's' in k else ''))
  assert all(Path(str(stem)+s).exists() for s in ('.png','-roof.png','.log')),stem
  assert 'VIEW' in Path(str(stem)+'.log').read_text(),stem
original=copy.deepcopy(P.data)
far_old={f:Path(P.D+f).read_bytes() for f in os.listdir(P.D) if f.startswith('castle-campaign-seats-far-6')}
near_old={f:Path(P.D+f).read_bytes() for f in os.listdir(P.D) if any(f.startswith('castle-campaign-seat-'+P.slug(n)+'-6') for n in N)}
for n in N:
 old=original['seats'][n];q=P.pack(str(R),n)
 for k in ('6','6s'):q['at'][k]=old['at'][k]
 for k in ('gates','flag','side'):q[k]['6']=old[k]['6']
P.far()
# In case the installed WebP encoder differs, restore the unchanged grand-castle atlas bytes explicitly.
for f,data in far_old.items():Path(P.D+f).write_bytes(data)
for k in ('6','6s'):
 P.data['far'][k]=original['far'][k]
 for n,q in P.data['seats'].items():q['at'][k]=original['seats'][n]['at'][k]
assert all(Path(P.D+f).read_bytes()==data for f,data in near_old.items())
assert all(Path(P.D+f).read_bytes()==data for f,data in far_old.items())
P.data['seats']=dict(sorted(P.data['seats'].items()));h=hashlib.sha1()
for f in sorted(os.listdir(P.D)):
 if f.startswith('castle-campaign-seat'):h.update(open(P.D+f,'rb').read())
P.data['v']=h.hexdigest()[:8];j=lambda o:json.dumps(o,separators=(',',':'))
Path(P.F).write_text(P.HEAD+'{"v":"'+P.data['v']+'","far":'+j(P.data['far'])+',"seats":{\n'+',\n'.join(j(n)+':'+j(q) for n,q in P.data['seats'].items())+'\n}};\n')
print('Preserved',len(near_old),'level-6 seat art blobs and',len(far_old),'level-6 atlas blobs, packed',len(N)*10,'summer/winter early-stage pictures:',P.data['v'])

#!/usr/bin/env python3
"""Attach a *native baked* local civic art family to one established castle.

The generator does not create or scale geometry. It only installs validated
source models/atlases, attaches exact measured bounds and keeps the existing
geographic anchors, role links, castle and ownership tint untouched. Public
release requires running the full native geometry, alpha visibility, touch,
owner tint and asset budget checks after refreshing civic fingerprints.
"""
import argparse, hashlib, json, shutil, struct,re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('site',help='exact site name (for shared family, first member)')
parser.add_argument('--family',help='stable shared native family slug')
parser.add_argument('--members',nargs='*',default=[],help='other exact matching site names using the family')
parser.add_argument('--house',required=True,help='original geographic castle house/style')
parser.add_argument('--model-dir',required=True,type=Path)
parser.add_argument('--still-dir',required=True,type=Path)
parser.add_argument('--full-bounds',required=True,type=Path)
parser.add_argument('--special-bounds',type=Path)
parser.add_argument('--replace',action='store_true',help='replace an existing local prototype, never shared house art')
args=parser.parse_args()
plan_path=root/'assets/campaign3d/expanded-district-plans.js'
s=plan_path.read_text();d=json.loads(s[s.index('{'):s.rindex('}')+1]);names=[args.site,*args.members];assert len(names)==len(set(names)) and (args.family or not args.members)
rows=[next(q for q in d['plans'].values() if q['name']==name) for name in names];row=rows[0];c=row['campus'];site=c['siteArt'];assert all(q['campus']['siteArt']['house']==args.house for q in rows),(names,args.house)
slug=args.family or site['id'].removeprefix('castle-campaign-site-').removesuffix('-'+args.house)
assert re.fullmatch(r'[a-z0-9-]+',slug)
kindid='family' if args.family else 'site'
assert all(not q['campus'].get('siteMotif') or args.replace for q in rows),'motif already attached; use --replace only for a named local revision'
assert not args.family or args.family not in d.get('motifFamilies',{}) or args.replace,'family already exists'
full=json.loads(args.full_bounds.read_text())['houses'][args.house]
roles=['armory','barracks','stables','magetower'];assert set(full)==set(roles)
needed=sorted({q['special'] for r in rows for q in r['roles'].values() if q.get('special')})
special=json.loads(args.special_bounds.read_text())['houses'][args.house] if args.special_bounds else {}
assert all(role in special for role in needed)
bounds={**full,**(special if needed else {})}
for role,levels in bounds.items():
 assert set(levels)==set(map(str,range(1,7))),role
 for level,b in levels.items():
  assert len(b['min'])==len(b['max'])==len(b['center'])==3 and abs(b['min'][1])<1e-5 and b['height']>0,(role,level,b)
  assert abs(b['max'][0]-b['min'][0]-b['width'])<1e-4 and abs(b['max'][2]-b['min'][2]-b['length'])<1e-4,(role,level,b)
# Native sheets must contain all six actual tiers and both physical views.
# Keep all special source roles in their existing atlas if included, but only
# register the role-specific measured bounds used by this site's plan.
assets=[];model_out=root/'assets/battle3d/models/scenery';still_out=root/'assets/battle3d/still';role_models=roles+needed
for role in role_models:
 src=args.model_dir/f'civic-hall-{args.house}-{role}.glb'
 if not src.is_file():src=args.model_dir/f'civic-hall-site-{slug}-{role}.glb'
 data=src.read_bytes();assert data[:4]==b'glTF',src
 j=json.loads(data[20:20+struct.unpack_from('<I',data,12)[0]])
 assert all(any(n.get('name')==f'CivicTier{level}' for n in j['nodes']) for level in range(1,7)),src
 dst=model_out/f'civic-hall-{kindid}-{slug}-{role}.glb';assets.append((src,dst))
entry={'house':args.house,'full':f'castle-campaign-civic-{kindid}-{slug}-halls'}
if needed:entry['special']=f'castle-campaign-civic-{kindid}-{slug}-special'
entry['bounds']=bounds
for kind,actual_roles in [('halls',roles),('special',['stables-long','magetower-rooftop'])] if needed else [('halls',roles)]:
 srcbase=f'castle-campaign-civic-{kind}-{args.house}';destbase=f'castle-campaign-civic-{kindid}-{slug}-{kind}'
 if not (args.still_dir/(srcbase+'.json')).is_file():srcbase=destbase
 j=json.loads((args.still_dir/(srcbase+'.json')).read_text());assert j['ppm']==24 and set(j['pics'])=={f'{role}-{level}-{turn}' for role in actual_roles for level in range(1,7) for turn in [0,1]},(kind,j.keys())
 assert j['w']*j['h']*8<8*1024*1024,(kind,j['w'],j['h'])
 if kind=='special':entry['special']=destbase
 for ext in ['.json','.webp','-mask.webp']:assets.append((args.still_dir/(srcbase+ext),still_out/(destbase+ext)))
for src,dst in assets:
 assert src.is_file() and (not dst.exists() or args.replace),(src,dst)
for src,dst in assets:
 shutil.copyfile(src,dst)
 print(hashlib.sha256(dst.read_bytes()).hexdigest(),dst.relative_to(root))
if args.family:
 d.setdefault('motifFamilies',{})[args.family]=entry
 for q in rows:q['campus']['siteMotif']={'family':args.family,'castleRecipe':q['campus']['siteArt']['recipe']}
else:c['siteMotif']=entry
plan_path.write_text(s[:s.index('{')]+json.dumps(d,separators=(',',':'),ensure_ascii=False)+s[s.rindex('}')+1:])
print('Attached',names,'actual native',len(assets),'files; existing castle, anchor, roads and role geometry scale are unchanged. Refresh content fingerprints and verify before native map use.')

"""Update exact native site metadata after deterministic lossless compression.

Run from repository root after compress-neutral-castles.mjs, with its JSON
summary filename as the one command argument. Only neutral rows are changed.
"""
import argparse,json,hashlib
from pathlib import Path
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('summary',type=Path);a=ap.parse_args()
p=Path('tools/campaign-art/site-castle-structures.json');j=json.loads(p.read_text());r=json.loads(a.summary.read_text());comp={x['name']:x for x in r['rows']}
for x in j:
 if x['house']!='free' or x['id']+'.glb' not in comp:continue
 f=Path('assets/battle3d/models/castles')/(x['id']+'.glb');b=f.read_bytes()
 x['bytes']=len(b);x['sha256']=hashlib.sha256(b).hexdigest();x['stageOneSettlement']['rawBytes']=comp[f.name]['original'];x['stageOneSettlement']['losslessDecodedSHA256']=comp[f.name]['decodedSHA256']
p.write_text(json.dumps(j,indent=2)+'\n')

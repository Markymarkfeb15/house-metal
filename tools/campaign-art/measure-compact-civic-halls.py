"""Measure exact source geometry of the native compact view (.62 horizontal masonry,
uniform .62 animal meshes and donkey pack), keeping architecture vertically full height.
Uncompressed native donor GLBs from stage 2 are the input; no reconstruction."""
import json,struct,re
from pathlib import Path
import numpy as np
raw=Path(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'assets/battle3d/models/scenery')
source=json.loads(Path('tools/campaign-art/civic-hall-bounds.json').read_text())
out=dict(v=1,units='native model metres',turns=[-24],compactXZScale=.62,houses={})
for house,roles in source['houses'].items():
 out['houses'][house]={}
 for role,levels in roles.items():
  b=(raw/f'civic-hall-{house}-{role}.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);bin=b[28+n:]
  assert 'EXT_meshopt_compression' not in j.get('extensionsUsed',[]), 'measure before compressing'
  result={}
  for level in levels:
   tier=next(n for n in j['nodes'] if n['name']=='CivicTier'+level)
   lo=np.full(3,np.inf);hi=np.full(3,-np.inf)
   for ix in tier['children']:
    node=j['nodes'][ix];q=j['meshes'][node['mesh']]['primitives'][0];a=j['accessors'][q['attributes']['POSITION']];v=j['bufferViews'][a['bufferView']]
    pos=np.frombuffer(bin,dtype='<f4',count=a['count']*3,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,3).astype('f8')
    if re.search(r'(horse|horseDark|horseCream|horseCreamDark|mane|donkey|donkeyMuzzle)$',node['name']):pos[:,1]*=.62
    if node['name']=='armory-wood':
     x,y,z=pos[:,0],pos[:,1],pos[:,2];select=(x>.70)&(x<1.17)&(z>1.08)&(z<1.76)&(y>.39)&(y<.72);pos[select,1]*=.62
    pos[:,0]*=.62;pos[:,2]*=.62
    lo=np.minimum(lo,pos.min(axis=0));hi=np.maximum(hi,pos.max(axis=0))
   center=(lo+hi)/2;size=hi-lo
   result[level]=dict(min=lo.round(4).tolist(),max=hi.round(4).tolist(),width=round(float(size[0]),4),length=round(float(size[2]),4),height=round(float(size[1]),4),center=center.round(4).tolist())
  out['houses'][house][role]=result
Path('tools/campaign-art/civic-hall-compact-bounds.json').write_text(json.dumps(out,separators=(',',':'))+'\n')

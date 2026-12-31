"""Apply only House Diamond art references; compatible with roster/map candidate source changes."""
from pathlib import Path
import json,re,hashlib,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
src=Path(__file__).resolve().parent
p=root/'index.html';s=p.read_text()
load=lambda f:json.loads((src/f).read_text());compact=lambda d:json.dumps(d,separators=(',',':'))
portraits=load('portrait-map.json');alt=load('secondary-sprite-map.json');crest=load('diamond-device.json')
def once(old,new):
 global s
 if old in s:s=s.replace(old,new,1)
 elif new not in s:raise ValueError('Missing art anchor: '+old[:100])
if 'const diamondIllustratedArt=' not in s:
 m='function expansionArt(name,portrait=false){'
 once(m,'const diamondIllustratedArt=Object.freeze('+compact(portraits)+');\n'+m+"if(Object.prototype.hasOwnProperty.call(diamondIllustratedArt,name))return diamondIllustratedArt[name][portrait?'portrait':'sprite'];")
if '"Chase":{"weapon":"Twin Scimitars","sprite":' not in s:
 m='const secondaryWeaponArt=Object.freeze({';once(m,m+compact(alt)[1:-1]+',')
if 'heraldicDevices[15]=' not in s:
 m='function houseHeraldry(owner,canonical=false)';once(m,'heraldicDevices[15]='+compact(crest)+';\n'+m)
if "'stone','char','ashborne','vein','shade','diamond'],TOWN_STILL=" not in s:once("'stone','char','ashborne','vein','shade'],TOWN_STILL=","'stone','char','ashborne','vein','shade','diamond'],TOWN_STILL=")
if "'spire','gabled','coast','coast'];\nfunction settlementCourt" not in s:once("'spire','gabled','coast'];\nfunction settlementCourt","'spire','gabled','coast','coast'];\nfunction settlementCourt")
old="const ELITE_PAINTED=new Set(['metal','crimson','raven','frost','thorn','sun','dragon','moon','wolf','crown','stone','char','ashborne','vein','shade']);";new=old.replace("'shade']","'shade','diamond']");once(old,new)
once("s.im.src='./assets/campaign3d/'+id+'.webp?v='+hmMapLords.v;","s.im.src='./assets/campaign3d/'+id+'.webp?v='+(id.startsWith('map-lords-diamond')?hmMapLords.diamondV:hmMapLords.v);")
once("let m=globalThis.hmMapLords,far=mapZoom<DETAILED_LORD_ZOOM||!mapLordSheet('map-lords')?.ready,id=far?'map-lords-far':'map-lords',at=(far?m?.far:m?.pics)?.[key],ppu=far?m?.farPpu:m?.ppu;","let m=globalThis.hmMapLords,base=key.startsWith('15:')?'map-lords-diamond':'map-lords',far=mapZoom<DETAILED_LORD_ZOOM||!mapLordSheet(base)?.ready,id=far?base+'-far':base,at=(far?m?.far:m?.pics)?.[key],ppu=far?m?.farPpu:m?.ppu;")
once("if(step!=null&&m.walks[key]&&mapLordSheet('map-lords-walk')?.ready){id='map-lords-walk';","if(step!=null&&m.walks[key]&&mapLordSheet(base+'-walk')?.ready){id=base+'-walk';")
# Diamond-specific labels reflect carried weapon rather than native engine class shorthand.
old="['SWORD','SPEAR','BOW','CAV','STAFF','AXE','MACE'][heroBattleType(S.heroes[a.commander])]"
new="(expansionLordProfiles[a.commander]?.house===15?(lordWeaponSets[a.commander]?.[S.heroes[a.commander]?.arm===1?1:0]?.[0]||expansionLordProfiles[a.commander]?.weapon):['SWORD','SPEAR','BOW','CAV','STAFF','AXE','MACE'][heroBattleType(S.heroes[a.commander])])"
if new not in s:once(old,new)
for f in ['assets/campaign3d/manifest.js','assets/campaign3d/map-lords.js','assets/battle3d/index.js','assets/battle3d/still/index.js','assets/campaign3d/house-castles-art.js']:
 if (root/f).exists():
  h=hashlib.sha256((root/f).read_bytes()).hexdigest()[:12];s=re.sub(r'(<script src="\./'+re.escape(f)+r')(?:\?[^"]*)?(")',lambda m:m[1]+'?v='+h+m[2],s)
p.write_text(s)
c=root/'assets/campaign3d/civic-district-map.js';s=c.read_text()
old="side=turn===0?'frontleft':turn===1?'right':turn===2?'rearleft':'left',face=civicFacePoint(layout,h,art.stage,side,0).face,gate=Math.abs(face),"
new="side=turn===0?'frontleft':turn===1?'right':turn===2?'rearleft':'left',face=c.siteArt?.stageGatePoints?.[art.stage]?0:civicFacePoint(layout,h,art.stage,side,0).face,gate=Math.abs(face),"
if old in s:s=s.replace(old,new,1)
elif new not in s:raise ValueError('Missing native civic gate anchor')
c.write_text(s)
print('Scoped Diamond art index and native site gate references applied')

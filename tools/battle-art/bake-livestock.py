#!/usr/bin/env python3
"""Rebake real grazing motion from the original campaign-farms miniatures.

Requires Pillow, numpy, Node, Three.js, esbuild, Playwright and Chromium as for
still.mjs. Set TOOLS_PATH to the renderer's node_modules directory and CHROME_PATH
to the Chromium executable. Run: python tools/battle-art/bake-livestock.py
Use --lossless-input <earlier-native-patch-sheet.webp> to only compress a saved bake.
All temporary GLBs and still sheets are produced in an isolated directory.
The original farm meshes, still atlas/index, and game source are never modified.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile

from PIL import Image
import numpy as np

NAMES = ['green-0', 'green-1', 'autumn-0', 'autumn-1', 'snow-0', 'snow-1']
W, H = 100, 104
DURATION = [1360, 680, 1360, 680]  # standing, lowering, grazing, rising
FARM = 'assets/battle3d/still/campaign-farms'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def mul(q, p):
    x, y, z, w = q
    a, b, c, d = p
    return [w*a+x*d+y*c-z*b, w*b-x*c+y*d+z*a, w*c+x*b-y*a+z*d, w*d-x*a-y*b-z*c]

def bend(v, angle, cy, cz):
    x, y, z = v['translation']
    c, s = math.cos(angle), math.sin(angle)
    dy, dz = y-cy, z-cz
    v['translation'] = [x, cy+dy*c-dz*s, cz+dy*s+dz*c]
    v['rotation'] = mul([math.sin(angle/2), 0, 0, math.cos(angle/2)], v.get('rotation', [0,0,0,1]))

def poses(root, work):
    """Move only the original cow's head/neck and one original sheep.
    Both keep their feet on the original ground; all paddock/barn art is intact."""
    for season in ['green', 'autumn', 'snow']:
        b = (root / f'assets/battle3d/models/scenery/farmstead-{season}.glb').read_bytes()
        n = struct.unpack_from('<I', b, 12)[0]
        raw = b[20+n:]
        for phase in range(1, 4):
            j = json.loads(b[20:20+n])
            cow = (.50, 1., .50)[phase-1]
            sheep = (.45, 1., .55)[phase-1]
            for node in j['nodes']:
                name = node.get('name', '')
                if name == 'Recognizable cattle silhouette' and node['translation'][0] < 2:
                    for index in node['children']:
                        v = j['nodes'][index]
                        if any(t in v.get('name','') for t in ('neck','head','muzzle','ear','horn','eye')):
                            bend(v, cow*.82, .99, .52)
                if name == 'Recognizable sheep silhouette' and 2 < node['translation'][0] < 3:
                    a = sheep*.48
                    node['rotation'] = mul([0,math.sin(a/2),0,math.cos(a/2)], node['rotation'])
                    for index in node['children']:
                        v = j['nodes'][index]
                        if v.get('name','').startswith(('Sheep small dark head','Sheep wool cap','Sheep side ear')):
                            bend(v, sheep*.65, .58, .22)
            d = json.dumps(j, separators=(',', ':')).encode()
            d += b' ' * (-len(d) % 4)
            (work / f'farmstead-{season}-{phase}.glb').write_bytes(
                struct.pack('<4sII I4s', b'glTF', 2, 20+len(d)+len(raw), len(d), b'JSON')+d+raw)

def native_bake(root, work, base):
    scene = work / 'tools/battle-art'
    scene.mkdir(parents=True)
    for name in ['still.mjs', 'page.src.js', 'moves.js']:
        shutil.copy2(root / 'tools/battle-art' / name, scene / name)
    # Exact same camera, lighting, resolution and view angles as campaign-farms.
    (scene / 'still-sets.mjs').write_text("""
export function stillSets(root){return [1,2,3].map(phase=>({id:'settlement-life-'+phase,ppm:27,rich:1.06,expose:.92,files:['green','autumn','snow'].map(c=>({id:'farmstead-'+c,file:'farmstead-'+c+'-'+phase+'.glb',views:[{name:c+'-0',turn:-24},{name:c+'-1',turn:24}]}))}))}
""")
    poses(root, work)
    env = os.environ.copy()
    env['TOOLS_PATH'] = str(Path(env.get('TOOLS_PATH', root / 'node_modules')).resolve())
    env.setdefault('LANES', '1')
    subprocess.run(['node', str(scene/'still.mjs'), 'settlement-life'], cwd=work, env=env, check=True)
    d = work/'assets/battle3d/still'
    canvas = Image.new('RGBA', (W*6,H*3))
    for pose in (1,2,3):
        meta = json.loads((d/f'settlement-life-{pose}.json').read_text())
        if meta != base:
            raise ValueError('Frame origins, bounds, or camera no longer match campaign-farms; rebake and review')
        im = Image.open(d/f'settlement-life-{pose}.webp').convert('RGBA')
        for col, name in enumerate(NAMES):
            x,y,w,h,*_ = base['pics'][name]
            dx,dy = (210,140) if col%2==0 else (232,64)
            patch = np.array(im.crop((x+dx,y+dy,x+dx+W,y+dy+H)))
            yy,xx = np.indices((H,W))
            fade = np.minimum.reduce([xx,yy,W-1-xx,H-1-yy])
            patch[:,:,3] = (patch[:,:,3].astype(float)*np.minimum(1,fade/5)).astype('uint8')
            canvas.paste(Image.fromarray(patch), (col*W,(pose-1)*H))
    return canvas

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument('--lossless-input', type=Path, help='Compress a previously verified native bake without rerendering')
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    root = args.root.resolve()
    output = args.output or root/'assets/campaign-life'
    output.mkdir(parents=True, exist_ok=True)
    base = json.loads((root/(FARM+'.json')).read_text())
    if args.lossless_input:
        canvas = Image.open(args.lossless_input).convert('RGBA')
    else:
        with tempfile.TemporaryDirectory(prefix='livestock-bake-') as work:
            canvas = native_bake(root, Path(work), base)
    if canvas.size != (600,312):
        raise ValueError('Unexpected patch sheet size')
    image = output/'livestock.webp'
    # q100 preserves the silhouettes while keeping size below the 120 KB gate.
    canvas.save(image, format='WEBP', lossless=False, quality=100, method=6, alpha_quality=100, exact=True)
    if image.stat().st_size > 120_000:
        raise ValueError('Livestock exceeds 120 KB')
    decoded = Image.open(image).convert('RGBA')
    if not np.array_equal(np.asarray(canvas)[:,:,3], np.asarray(decoded)[:,:,3]):
        raise ValueError('Decoded patch alpha must be exact')
    variants = {}
    for col, name in enumerate(NAMES):
        dx,dy = (210,140) if col%2==0 else (232,64)
        variants[name] = {
            'base':base['pics'][name],
            'dest':[dx,dy,W,H],
            'frames': [
                {'src':None,'ms':DURATION[0]},
                *[{'src':[col*W,(pose-1)*H,W,H],'ms':DURATION[pose]} for pose in (1,2,3)]
            ],
        }
    meta = {
        'v':1,'w':600,'h':312,'baseSheet':'campaign-farms',
        'baseSheetSha256':sha(root/(FARM+'.webp')),
        'baseMetaSha256':sha(root/(FARM+'.json')),
        'image':'livestock.webp','imageSha256':sha(image),
        'durationMs':sum(DURATION),'variants':variants
    }
    (output/'livestock.json').write_text(json.dumps(meta, separators=(',',':'))+'\n')
    print(f'{image.stat().st_size} bytes, {len(variants)} variants, {sum(DURATION)} ms loop')
if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Ages the four siege engines from pale board to dark oak and iron, in the baked pictures (battle looks 3, 28 Dec 2026).

A stand-in until the engines have new models (BATTLE_LOOKS.md, L3): baking them again with still.mjs replaces it.
Run it once, on freshly baked sheets: python3 tools/battle-art/weather-engines.py
"""
import hashlib, json, pathlib
import numpy as np
from PIL import Image, ImageFilter
out = pathlib.Path(__file__).resolve().parents[2] / 'assets/battle3d/still'
rng = np.random.default_rng(7)

def noise(h, w, sx, sy):
    a = rng.random((h // sy + 3, w // sx + 3)).astype('float32')
    return np.asarray(Image.fromarray((a * 255).astype('uint8')).resize((a.shape[1] * sx, a.shape[0] * sy), Image.BICUBIC), 'float32')[:h, :w] / 255

def ramp(l, stops):
    xs = [s[0] for s in stops]
    return np.stack([np.interp(l, xs, [s[1][k] for s in stops]) for k in range(3)], -1)

for name in ['catapult', 'ram', 'scorpion', 'siegetower']:
    f = out / f'engine-{name}.webp'
    im = np.asarray(Image.open(f).convert('RGBA'), 'float32'); mask = np.asarray(Image.open(out / f'engine-{name}-mask.webp').convert('RGB'), 'float32')
    rgb, a = im[..., :3], im[..., 3]; h, w = a.shape
    l = rgb @ np.array([.3, .59, .11], 'float32') / 255
    blue = np.clip((rgb[..., 2] - rgb[..., 0] + 6) / 14, 0, 1)                      # iron leans to blue
    sat = rgb.max(-1) - rgb.min(-1)
    pale = np.clip((26 - sat) / 10, 0, 1) * np.clip((l - .42) / .1, 0, 1) * (1 - blue)  # the ram's roof
    grain = .8 + .24 * noise(h, w, 3, 14) + .16 * noise(h, w, 14, 3)
    wood = ramp(np.clip(l, 0, 1), [(0, (12, 8, 5)), (.25, (38, 24, 14)), (.45, (78, 52, 31)), (.6, (118, 82, 48)), (.72, (154, 113, 68)), (.9, (190, 148, 96))]) * grain[..., None]
    iron = ramp(np.clip(l, 0, 1), [(0, (10, 11, 13)), (.3, (48, 52, 58)), (.55, (104, 112, 120)), (.9, (196, 204, 210))])
    hide = ramp(np.clip(l, 0, 1), [(0, (14, 8, 6)), (.4, (66, 38, 26)), (.62, (112, 66, 42)), (.75, (146, 92, 58))]) * (.72 + .5 * noise(h, w, 22, 16))[..., None]
    hidesOnTower = name == 'siegetower'
    if hidesOnTower:  # its hides are the yellower patches: less red over green than board
        y = np.clip((26 - (rgb[..., 0] - rgb[..., 1])) / 8, 0, 1) * np.clip((l - .3) / .1, 0, 1) * (1 - blue) * np.clip((sat - 24) / 10, 0, 1)
        pale = np.maximum(pale, y * .85)
    new = wood * (1 - blue[..., None]) + iron * blue[..., None]
    new = new * (1 - pale[..., None]) + hide * pale[..., None]
    # a light upper edge on every beam, so that dark wood still reads
    up = np.clip((l - np.roll(l, 2, 0)) * 3, 0, .35)
    new = new * (1 + up[..., None])
    house = (np.clip(mask[..., 0] / 255 * 4, 0, 1) * 1.0)[..., None]
    new = new * (1 - house) + rgb * house
    img = Image.fromarray(np.dstack([np.clip(new, 0, 255), a]).astype('uint8'), 'RGBA')
    img.save(f, quality=88, alpha_quality=92, method=6)
    print(name, f.stat().st_size)

h, sheets = hashlib.sha1(), {}
for i in sorted(p.stem for p in out.glob('*.json')):
    for x in ['.webp', '-mask.webp', '.json']:
        h.update((out / (i + x)).read_bytes())
    sheets[i] = json.loads((out / (i + '.json')).read_text())
(out / 'index.js').write_text('// Written by tools/battle-art/still.mjs. Pictures of scenery, castles and towns made from the 3D models.\nglobalThis.hmStill=' + json.dumps({'v': h.hexdigest()[:8], 'sheets': sheets}, separators=(',', ':'), ensure_ascii=False) + ';\n')

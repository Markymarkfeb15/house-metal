#!/usr/bin/env python3
"""Packs caravan.c's pictures into the sheets the game loads: python3 pack.py <folder of out-*.raw> <assets/campaign3d>"""
import sys, json, hashlib, io
from pathlib import Path
import numpy as np
from PIL import Image
src, out = Path(sys.argv[1]), Path(sys.argv[2])
DIRS, book, files = 24, {'dirs': 24}, {}
def frames(kind, steps):
    W, H, ox, oy = (float(v) for v in (src / f'out-{kind}-{steps}.txt').read_text().split()[:4]); W, H = int(W), int(H); n = max(1, steps); list_ = [None] * (DIRS * n)
    for part in range(4):
        d = np.fromfile(src / f'out-{kind}-{steps}-{part}.raw', np.uint8).reshape(-1, H, W, 5)
        for k, f in enumerate(d): list_[k * 4 + part] = f
    assert all(f is not None for f in list_); return list_, ox, oy
for name, steps, ppm, width, q in (('stand', 0, 30, 1536, 82), ('walk', 6, 18, 2040, 72)):
    items = []
    for kind in ('wagon', 'cart'):
        fs, ox, oy = frames(kind, steps)
        for k, f in enumerate(fs):
            ys, xs = np.nonzero(f[..., 3] > 5); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            items.append(dict(kind=kind, k=k, px=f[y0:y1, x0:x1], ox=round(ox - x0, 1), oy=round(oy - y0, 1), w=int(x1 - x0), h=int(y1 - y0)))
    x = y = row = 0
    for i in sorted(items, key=lambda i: -i['h']):
        w, h = i['w'] + 2 + i['w'] % 2, i['h'] + 2 + i['h'] % 2
        if x + w > width: x, y, row = 0, y + row, 0
        i['x'], i['y'] = x, y; x += w; row = max(row, h)
    H = y + row; sheet = np.zeros((H, width, 5), np.uint8)
    for i in items: sheet[i['y']:i['y'] + i['h'], i['x']:i['x'] + i['w']] = i['px']
    im = Image.fromarray(sheet[..., :4], 'RGBA'); mask = Image.fromarray(sheet[..., 4], 'L').resize((width // 2, H // 2), Image.BOX)
    for f, pic, qq in ((f'caravans-{name}.webp', im, q), (f'caravans-{name}-house.webp', mask, 70)):
        b = io.BytesIO(); pic.save(b, 'WEBP', quality=qq, method=6, alpha_quality=95); (out / f).write_bytes(b.getvalue()); files[f] = b.getvalue(); print(f, pic.size, len(b.getvalue()) // 1024, 'KB')
    book[name] = dict(ppm=ppm, steps=max(1, steps), **{kind: [[i['x'], i['y'], i['w'], i['h'], i['ox'], i['oy']] for i in items if i['kind'] == kind] for kind in ('wagon', 'cart')})
book['v'] = hashlib.sha1(b''.join(files.values()) + json.dumps(book).encode()).hexdigest()[:8]
(out / 'caravans-book.js').write_text('// Written by tools/campaign-art/pack-caravans.py. Where each picture of a caravan is on its sheet: x, y, width, height, and the point on the road.\nglobalThis.hmCaravanBook=' + json.dumps(book, separators=(',', ':')) + ';\n')

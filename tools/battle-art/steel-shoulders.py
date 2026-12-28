"""Turn the gold on the new named veterans' shoulder plates to steel.

The player likes everything about a named veteran's rank except gold shoulders,
so the plates keep their engraving and lose its color. Helmets, brooches and
collars are left alone. Run once on freshly packed sheets:
  python3 tools/battle-art/steel-shoulders.py <folder of sheets> <out folder>
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RIGHT = [(7.0, 10.1), (6.95, 8.3), (7.7, 7.2), (10.1, 6.8), (10.1, 10.1)]
# Shoulder plates of each picture, in tenths of its square.
PLATES = {
 'archer': {'m1': [RIGHT], 'f1': [RIGHT], 'f2': [[(7.4, 7.8), (10.1, 7.4), (10.1, 10.1), (7.5, 10.1)], [(0, 7.9), (1.4, 7.9), (1.4, 10.1), (0, 10.1)]]},
 'axeman': {'m1': [RIGHT, [(0, 8), (2.2, 7.2), (3, 7.2), (3, 9), (0, 10.1)]], 'f1': [RIGHT],
            'f2': [[(0, 6.45), (3.6, 6.45), (3.6, 9), (3.2, 10.1), (0, 10.1)], [(8.5, 7), (10.1, 7.4), (10.1, 10.1), (8.9, 10.1)]]},
 'cavalry': {'m1': [[(7.5, 7.2), (10.1, 6.9), (10.1, 10.1), (7.5, 10.1)], [(0, 8.1), (2.3, 8), (2.9, 8.9), (2.9, 10.1), (0, 10.1)]],
             'f1': [[(7.4, 7.4), (10.1, 6.9), (10.1, 10.1), (7.4, 10.1)], [(0, 8.1), (2.3, 8), (2.9, 8.9), (2.9, 10.1), (0, 10.1)]],
             'f2': [[(0, 6.8), (2.9, 7.1), (3.2, 8.3), (2.9, 10.1), (0, 10.1)]]},
 'maceman': {'m1': [RIGHT, [(0, 8.4), (1.5, 7.5), (1.9, 8.2), (1.4, 9), (0, 10.1)]], 'f1': [RIGHT, [(.8, 8.2), (2.3, 7.9), (2.3, 8.8), (.8, 9.4)]],
             'f2': [[(0, 5.9), (3.4, 5.9), (3.4, 9), (2.6, 9.4), (.6, 10.1), (0, 10.1)]]},
 'spearman': {'m1': [[(6.3, 10.1), (6.4, 8.5), (7.3, 7.1), (10.1, 6.8), (10.1, 10.1)]], 'f1': [RIGHT],
              'f2': [[(0, 6.55), (2.8, 6.55), (3.9, 8.3), (3.2, 10.1), (0, 10.1)], [(8, 7.1), (10.1, 7.9), (10.1, 10.1), (8.2, 10.1)]]},
}


def steel(rgb, plate):
    a = np.asarray(rgb).astype(float)
    hsv = np.asarray(rgb.convert('HSV')).astype(float)
    hue, sat = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255
    gold = np.clip((hue - 20) / 8, 0, 1) * np.clip((75 - hue) / 10, 0, 1) * np.clip((sat - .08) / .1, 0, 1)
    k = (gold * np.asarray(plate) / 255)[..., None]
    lum = (a @ [.3, .59, .11])[..., None] * np.array([.97, .965, .955])
    return Image.fromarray(np.uint8(np.clip(a * (1 - k) + lum * k, 0, 255)))


src, out = sys.argv[1:3]
for kind, pics in PLATES.items():
    name = 'veteran-variety-' + kind
    sheet = Image.open(os.path.join(src, name + '.webp')).convert('RGBA')
    at = json.load(open(os.path.join(src, name + '.json')))['pics']
    for key, plates in pics.items():
        x, y, w, h = at[key][:4]
        pic = sheet.crop((x, y, x + w, y + h))
        mask = Image.new('L', (w, h))
        for p in plates:
            ImageDraw.Draw(mask).polygon([(px * w / 10, py * h / 10) for px, py in p], fill=255)
        rgb = steel(pic.convert('RGB'), mask.filter(ImageFilter.GaussianBlur(1.2)))
        rgb.putalpha(pic.getchannel('A'))
        sheet.paste(rgb, (x, y))
    sheet.save(os.path.join(out, name + '.webp'), quality=90, method=6, alpha_quality=100)

#!/usr/bin/env python3
"""Make the 15 elite UI portraits from their existing native close-up Idle art.
No new models or paint: crop the fixed front/three-quarter frame, fit to the same
transparent square used by ordinary campaign troop cards, and save losslessly.
Run from anywhere with Pillow: python tools/battle-art/bake-elite-portraits.py.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
CLOSE = ROOT / "assets/battle3d/close"
OUT = ROOT / "assets/battle3d/portraits"
# Forward for foot soldiers: shields and face visible; three-quarter for riders:
# both rider and horse armor show. These directions are the native 0/45-degree Idle views.
DIRECTIONS = {
    "metal": 0, "crimson": 1, "raven": 0, "frost": 0, "thorn": 0,
    "sun": 1, "dragon": 0, "moon": 0, "wolf": 0, "crown": 0,
    "stone": 0, "char": 0, "ashborne": 0, "vein": 0, "shade": 0,
}
OUT.mkdir(parents=True, exist_ok=True)
for house, angle in DIRECTIONS.items():
    name = "special-" + house
    j = json.loads((CLOSE / (name + ".json")).read_text())
    assert j["dirs"] == 5 and j["moves"]["idle"][0] == 0
    x, y, w, h, *_ = j["frames"][angle]
    with Image.open(CLOSE / (name + ".webp")) as sheet:
        assert 0 <= x < x + w <= sheet.width and 0 <= y < y + h <= sheet.height
        crop = sheet.convert("RGBA").crop((x, y, x + w, y + h))
    assert crop.getchannel("A").getbbox()
    # Full silhouette in a 192px transparent tile; avoid enlarging the source,
    # because these native close frames already exceed the mobile display size.
    crop.thumbnail((178, 178), Image.Resampling.LANCZOS)
    tile = Image.new("RGBA", (192, 192))
    tile.alpha_composite(crop, ((192 - crop.width) // 2, (192 - crop.height) // 2))
    tile.save(OUT / (name + ".webp"), "WEBP", lossless=True, method=6)
    print(name, angle, (w, h), (crop.width, crop.height))

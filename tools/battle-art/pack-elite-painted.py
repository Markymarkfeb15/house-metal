#!/usr/bin/env python3
"""Pack original transparent painted 192px full-body elite source PNGs to UI WebPs.
Pass the working artwork directory containing special-<house>.png alpha tiles.
Original native close-crop fallback art stays separate and unchanged.
"""
from pathlib import Path
import sys
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
out = ROOT / "assets/battle3d/portraits/painted"
out.mkdir(parents=True, exist_ok=True)
for source in sorted(Path(sys.argv[1]).glob("special-*.png")):
    with Image.open(source) as im:
        assert im.mode == "RGBA" and im.size == (192,192), source
        alpha=im.getchannel('A')
        assert alpha.getextrema()[0]==0 and alpha.getbbox(),source
        im.save(out / (source.stem + ".webp"), "WEBP", quality=93, method=6, alpha_quality=100)
    print(source.name, (out / (source.stem + ".webp")).stat().st_size)

"""Temporary Meet the Houses panel made only from approved game art.
The full posed Diamond scene will replace this after its own review.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance
import json, math
ROOT=Path(__file__).resolve().parents[2]
S=ROOT/'assets/scenes'
W,H=1000,1000
bg=Image.new('RGB',(W,H))
pix=bg.load()
for y in range(H):
 for x in range(W):
  r=max(0,1-math.hypot((x-500)/720,(y-400)/750))
  pix[x,y]=(int(14+29*r),int(29+43*r),int(29+31*r))
bg=bg.convert('RGBA')
d=ImageDraw.Draw(bg)
d.rounded_rectangle((44,12,956,988),radius=28,outline=(166,179,160,255),width=3)
castle=Image.open(ROOT/'assets/battle3d/still/castle-campaign-seat-diamondhold-6.webp').convert('RGBA')
castle.thumbnail((330,310),Image.Resampling.LANCZOS)
bg.alpha_composite(castle,((W-castle.width)//2,12))
d.line((100,330,900,330),fill=(190,201,174,255),width=3)
roster=json.loads((ROOT/'tools/diamond-art-integration/portrait-map.json').read_text())
for i,name in enumerate(('Chase','Martha','Charlie','Ava')):
 x=(290,710)[i%2]; y=(380,690)[i//2];sz=240
 d.rounded_rectangle((x-sz//2-6,y-6,x+sz//2+6,y+sz+6),radius=14,fill=(21,31,30,255),outline=(202,211,186,255),width=4)
 portrait=Image.open(ROOT/roster[name]['portrait']).convert('RGBA').resize((sz,sz),Image.Resampling.LANCZOS)
 bg.alpha_composite(portrait,(x-sz//2,y))
bg.convert('RGB').save(S/'house-15.webp',quality=83,method=6)
bg.crop((0,25,1000,295)).convert('RGB').resize((800,216),Image.Resampling.LANCZOS).save(S/'house-door-15.webp',quality=82,method=6)

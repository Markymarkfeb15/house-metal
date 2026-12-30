"""Make labelled contact sheets from the repository's native mobile regression PNGs."""
from pathlib import Path
import os
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[3]
p=Path(os.environ.get('PROOF_DIR',root/'tests/out/tournament'))
o=Path(__file__).resolve().parent/'proofs';o.mkdir(exist_ok=True)
delivery=Path(os.environ.get('PROOF_DELIVERY','/tmp/s3-fullbleed-review'));delivery.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',23)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
def sheet(mode,titles,files,dims):
    width=sum(w for w,h in dims)+12*(len(dims)+1);height=max(h for w,h in dims)+84
    out=Image.new('RGB',(width,height),'#171d29');draw=ImageDraw.Draw(out)
    draw.text((12,9),'HOUSE METAL · GRAND TOURNAMENT · '+mode.upper(),font=font,fill='#ead29f')
    x=12
    for title,file,(w,h) in zip(titles,files,dims):
        draw.text((x,46),title,font=small,fill='#ead29f')
        im=Image.open(p/file).convert('RGB').resize((w,h),Image.Resampling.LANCZOS);out.paste(im,(x,72));x+=w+12
    out.save(o/f'grand-tournament-{mode}.webp',quality=83,method=6)
    out.save(delivery/f'grand-tournament-full-bleed-{mode}.png')
growth=['CASTLE I–II · OPEN LISTS','CASTLE III–IV · TIMBER STANDS','CASTLE V–VI · ROYAL GRANDSTAND']
for mode in ['final','champion']:
    sheet(mode,growth,[f'430-tier-{i}-{mode}.png' for i in range(1,4)],[(430,873)]*3)
sheet('phones',['430×873','390×844','375×667'],[f'{i}-tier-3-final.png' for i in [430,390,375]],[(430,873),(390,844),(375,667)])

"""Contact sheets made only from the game's native mobile regression screenshots.
Run ONLY='rival courts' node tests/check.mjs before this script.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
root=here.parents[2]
shots=root/'tests/out'
out=here/'proofs';out.mkdir(exist_ok=True)
def font(size):
    try:return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
    except OSError:return ImageFont.load_default()
names={3:'Frost — Halvard',8:'Wolf — Ragnar',9:'Crown — Aurelian'}
sizes=((430,873),(390,844),(375,667))
def shot(path,size):
    return Image.open(path).convert('RGB').resize(size,Image.Resampling.LANCZOS)
for h,name in names.items():
    sheet=Image.new('RGB',(3*430+40,70+sum(ht+42 for w,ht in sizes)+10),(19,24,33))
    d=ImageDraw.Draw(sheet);d.text((10,7),name+' — native portrait audience',fill='#f6e2b5',font=font(25))
    for i,label in enumerate(('Humble • castle 1–2','Strong • castle 3–4','Grand • castle 5–6')):
        d.text((10+i*440,41),label,fill='#e7d0a0',font=font(18))
    y=70
    for w,ht in sizes:
        d.text((10,y),f'{w} × {ht} • actual game, no mockup',fill='#c4ccd4',font=font(17))
        y+=28
        for t in (1,2,3):
            x=10+(t-1)*440+(430-w)//2
            sheet.paste(shot(shots/f'rival-court-{h}-{t}-{w}x{ht}.png',(w,ht)),(x,y))
        y+=ht+14
    sheet.save(out/(name.split(' ')[0].lower()+'.webp'),quality=86,method=6)
# The other six courts reuse the original throne room's hall and ruler art.
sheet=Image.new('RGB',(3*430+40,2*(873+44)+50),(19,24,33));d=ImageDraw.Draw(sheet)
d.text((10,8),'The six existing halls — portrait audience crops',fill='#f6e2b5',font=font(25))
for i,(h,name) in enumerate(((0,'Metal'),(10,'Stone'),(11,'Char'),(12,'Ashborne'),(13,'Vein'),(14,'Shade'))):
    x=10+i%3*440;y=47+i//3*(873+44)
    d.text((x,y),name,fill='#e7d0a0',font=font(18));f=shots/('rival-court-reused-metal.png' if h==0 else f'rival-reused-{h}.png')
    sheet.paste(shot(f,(430,873)),(x,y+28))
sheet.save(out/'reused.webp',quality=86,method=6)

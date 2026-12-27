# pack.py raw json-size out-base box?  -> out-base.webp and out-base-roof.webp, both cut to one box
import sys,json;from PIL import Image
raw,js,out=sys.argv[1:4];j=json.load(open(js));S=(j['w'],j['h']);im=Image.frombytes('RGBA',S,open(raw,'rb').read());rf=Image.frombytes('RGBA',S,open(raw+'.roof','rb').read())
bb=(0,int((j['oy']-41)*j['ppu']),j['w'],j['h']);im=im.crop(bb);rf=rf.crop(bb);rb=rf.getbbox();im.save(out+'.webp',quality=86,method=6);rf.crop(rb).save(out+'-roof.webp',quality=84,method=6)
print(out.split('/')[-1],im.size,'ox',j['ox'],'oy',round(j['oy']-bb[1]/j['ppu'],3),'roof',rb)

#!/usr/bin/env python3
"""Ten additional geographically selected farm layouts; old original atlas is untouched."""
import importlib.util
from pathlib import Path
sp=importlib.util.spec_from_file_location('base_farm',Path(__file__).with_name('bake-farm-diversity.py'))
base=importlib.util.module_from_spec(sp);sp.loader.exec_module(base)
globals().update({k:v for k,v in vars(base).items() if not k.startswith('_') and k not in ('gen','bake')})
# name, direction relative to barn, contents in separate enclosed plots, roof treatment.
PLANS={
 'fallow':('north',('cattle','fallow'),'hip'),
 'corn':('south',('goats','corn'),'lean'),
 'wheat':('west',('cattle','wheat'),'long'),
 'garden':('north',('fallow','garden'),'chimney'),
 'cattle':('south',('wheat','cattle'),'gable'),
 'goats':('west',('garden','goats'),'hip'),
 'corncattle':('north',('corn','garden','cattle'),'long'),
 'wheatgoats':('south',('fallow','wheat','goats'),'lean'),
 'gardengoats':('west',('wheat','garden','goats'),'chimney'),
 'mixed':('south',('garden','sheep','cattle'),'hip')
}
class Companion(Model):
 def __init__(self,season,kind):
  super().__init__(season,'fallow');self.kind=kind
  direction,contents,roof=PLANS[kind]
  # Rectangles within the original 13x7.5m irregular grassy yard; independent fence/gates.
  three=len(contents)==3
  if direction=='north':
   center=(-4.25,1.12) if kind=='fallow' else (-3.75,1.12);rects=[(-5.7,-1.6,-3.25,-.65),(-1.13,5.75,-3.25,3.05)]
   if three:rects=[(-5.7,-1.65,-3.25,-.65),(-1.18,1.95,-3.25,-.65),(2.4,5.75,-3.25,3.05)]
  elif direction=='south':
   center=(-3.75,-1.42);rects=[(-5.7,-1.6,.32,3.03),(-1.13,5.75,-3.25,3.05)]
   if three:rects=[(-5.7,-1.6,.32,3.04),(-1.13,1.92,-3.25,3.05),(2.40,5.75,-3.25,3.05)]
  else:
   center=(3.65,-1.42);rects=[(-5.75,.95,-3.25,3.05),(1.42,5.7,.32,3.04)]
   if three:rects=[(-5.75,-2.25,-3.25,3.05),(-1.8,1.1,-3.25,3.05),(1.58,5.7,.32,3.04)]
  # Preserve only original grassy ground and landscape tones; rebuild yard, barn and independently enclosed plots.
  self.root['children']=[i for i in self.root['children'] if self.N[i]['name'].startswith(('Irregular grassy','Subtle irregular','Weathered medieval timber'))]
  self.geom={};self.rng=random.Random(882119+list(PLANS).index(kind)*47)
  barn=next(n for n in self.N if n['name']=='Weathered medieval timber barn')
  barn['translation']=[center[0],0,center[1]]
  barn['scale']={'hip':[.54,.81,.47],'lean':[.50,.78,.44],'long':[.58,.60,.44],'chimney':[.51,.75,.45],'gable':[.50,.87,.45]}[roof]
  if kind=='fallow':barn['scale']=[.46,.66,.42]
  pal={'hip':['7f6951','68533f','a18a66'],'lean':['79604a','5c4534','a08165'],'long':['69594c','53443a','8c7660'],'chimney':['697b70','4b6056','8b9885'],'gable':['966b4f','73523c','ac8b65']}[roof]
  for m in self.j['materials']:
   if m['name'] in ('roof0','roof1','roof2'):m['pbrMetallicRoughness']['baseColorFactor']=rgb(pal[int(m['name'][-1])])
  if roof in ('hip','long','chimney'):self.hip_roof(barn,pal)
  if roof=='chimney':
   for m in self.j['materials']:
    if m['name'] in ('wood1','wood0','wood2','wood3'):m['pbrMetallicRoughness']['baseColorFactor']=rgb({'wood1':'a9a394','wood0':'837b6c','wood2':'bbb4a1','wood3':'999080'}[m['name']])
   self.box(self.mat('Masonry farmhouse chimney','8a8376'),center[0]-.8,center[1]-.52,.44,.41,.97,2.35)
   self.box(self.mat('Masonry chimney cap','655d50'),center[0]-.8,center[1]-.52,.54,.51,.09,3.31)
  if roof=='lean':
   # Side lean-to remains within the compact barn footprint, creates a visibly sloping ancillary roof.
   x,z=center;wood=self.mat('Companion shed timber','7e6349');r=self.mat('Companion lean roof','dce1d7' if season=='snow' else '66503c')
   self.box(wood,x+1.43,z,.54,1.72,1.00)
   a=[x+1.12,1.68,z-.94];b=[x+1.77,1.10,z-.94];c=[x+1.77,1.10,z+.94];d=[x+1.12,1.68,z+.94];self.tri(r,a,b,c);self.tri(r,a,c,d)
  self.motioncow=False;self.motiongoat=False
  for rect,typ in zip(rects,contents):
   self.fence(rect)
   inner=(rect[0]+.26,rect[1]-.26,rect[2]+.26,rect[3]-.26)
   if typ in ('fallow','corn','wheat','garden'):self.crops_in(typ,inner)
   else:self.animals_in(typ,inner)
  if kind=='fallow':
   self.N[self.cows[0]]['translation']=[-4.5,0,-2.25];self.N[self.cows[1]]['translation']=[-2.33,0,-1.55];self.N[self.cows[1]]['rotation']=quat_y(.55);self.cows[0],self.cows[1]=self.cows[1],self.cows[0]
  self.var='cattle' if self.motioncow else 'goats' if self.motiongoat else 'fallow'
 def save(self,p,phase=0):
  # The frontmost goat makes a natural, slightly deeper grazing bob; north cattle use the unobscured cow.
  super().save(p,phase*1.13 if self.var=='goats' else phase)
 def fence(self,r):
  l,h,f,n=r;post=self.mat('Separate pen timber posts','6a4b31');rail=self.mat('Separate pen rails','8c6b4e');gate=self.mat('Independent closed gate','5f4b37')
  for z in [f,n]:
   for x in np.linspace(l,h,max(3,round((h-l)/.9)+1)):self.box(post,float(x),z,.13,.13,.65)
  for x in [l,h]:
   for z in np.linspace(f,n,max(3,round((n-f)/.9)+1)):self.box(post,x,float(z),.13,.13,.65)
  for y in [.25,.48]:
   for x in [l,h]:self.box(rail,x,(f+n)/2,.10,n-f,.10,y)
   self.box(rail,(l+h)/2,f,h-l,.10,.10,y)
   m=(l+h)/2;gw=.80
   self.box(rail,(l+m-gw/2)/2,n,m-gw/2-l,.10,.10,y)
   self.box(rail,(h+m+gw/2)/2,n,h-m-gw/2,.10,.10,y)
   self.box(gate,m,n,gw,.10,.10,y)
  for x in [(l+h)/2-.4,(l+h)/2+.4]:self.box(gate,x,n,.15,.15,.72)
 def crops_in(self,typ,r):
  old=self.geom;self.geom={};n=len(self.N);self.var=typ;self.mixed=True;self.crop();new=self.geom;self.geom=old
  l,h,f,t=r;sx=(h-l)/2.85;sz=(t-f)/6.30
  def trans(p):return [l+(p[0]-.16)*sx,p[1],f+(p[2]+3.33)*sz]
  for m,tris in new.items():self.geom.setdefault(m,[]).extend(tuple(trans(p) for p in tri) for tri in tris)
  for node in self.N[n:]:
   if 'translation' in node:node['translation']=trans(node['translation']);node['scale']=[node['scale'][0]*min(sx,1),node['scale'][1],node['scale'][2]*min(sz,1)]
 def animals_in(self,typ,r):
  l,h,f,t=r;w=h-l;d=t-f;small=min(w,d)<3.1;mid=(l+h)/2;zmid=(f+t)/2
  if typ=='goats':
   n=len(self.N);self.mixed=True;self.goats();nodes=[i for i in range(n,len(self.N)) if self.N[i]['name']=='Recognizable horned domestic goat'];self.motiongoat=True
   for k,i in enumerate(nodes):
    self.N[i]['translation']=[mid+(k%2-.5)*min(w*.36,1),0,zmid+(k-1)*min(d*.25,1.15)];self.N[i]['scale']=[.78 if small else .88]*3
  else:
   nodes=self.cows[:2] if typ=='cattle' else self.sheep[:3]
   if typ=='cattle':self.motioncow=True
   for k,i in enumerate(nodes):
    self.root['children'].append(i);n=self.N[i];s=.76 if small else .91;n['scale']=[s]*3;n['rotation']=quat_y(.4+k*1.7);n['translation']=[mid+(k%2-.5)*min(w*.32,1.6),0,zmid+(k-(len(nodes)-1)/2)*min(d*.36,1.7)]
  # trough only within actual animal pen; not another pen or outside the fence.
  water=self.mat('Trough shaded water','60645c');wood=self.mat('Trough timber','795a3c')
  x,z=l+.42,t-.29;self.box(wood,x,z,.58,.48,.32);self.box(water,x,z,.43,.34,.025,.31)
def gen(work):
 files=[];motion=[]
 for season in SEASONS:
  for kind in PLANS:
   model=Companion(season,kind);model.flush();id=f'{season}-companion-{kind}';model.save(work/(id+'.glb'));files.append({'id':id,'file':id+'.glb','views':[{'name':f'{id}-{v}','turn':t} for v,t in enumerate([-24,24])]})
   if model.motioncow or model.motiongoat:
    for phase,val in enumerate([.50,1.],1):
     s=id+f'-phase{phase}';model.save(work/(s+'.glb'),val);motion.append({'id':s,'file':s+'.glb','views':[{'name':f'{id}-{v}-phase{phase}','turn':t} for v,t in enumerate([-24,24])]})
 return files,motion
def bake(work):
 files,motion=gen(work);scene=work/'tools/battle-art';scene.mkdir(parents=True)
 for n in ['still.mjs','page.src.js','moves.js']:shutil.copy2(ROOT/'tools/battle-art'/n,scene/n)
 sets=[{'id':'campaign-farm-companions','ppm':PPM,'width':2048,'rich':1.06,'expose':.92,'files':files},{'id':'campaign-companion-motion','ppm':PPM,'width':2048,'rich':1.06,'expose':.92,'files':motion}];(scene/'still-sets.mjs').write_text('export function stillSets(root){return '+json.dumps(sets)+'}')
 env=os.environ.copy();env.setdefault('TOOLS_PATH',str(ROOT/'node_modules'));env['TOOLS_PATH']=str(Path(env['TOOLS_PATH']).resolve());env.setdefault('LANES','1');subprocess.run(['node',str(scene/'still.mjs'),'campaign-'],cwd=work,env=env,check=True)
 d=work/'assets/battle3d/still';out=ROOT/'assets/battle3d/still';life=ROOT/'assets/campaign-life';base=d/'campaign-farm-companions';mov=d/'campaign-companion-motion';meta=json.loads(base.with_suffix('.json').read_text());mmeta=json.loads(mov.with_suffix('.json').read_text());bimg=Image.open(base.with_suffix('.webp')).convert('RGBA');mimg=Image.open(mov.with_suffix('.webp')).convert('RGBA');patches=[];variants={}
 for name,rect in meta['pics'].items():
  if f'{name}-phase1' not in mmeta['pics']:continue
  x,y,w,h,ox,oy=rect;a=np.array(bimg.crop((x,y,x+w,y+h)));frames=[]
  for phase in [1,2]:
   X,Y,W,H,OX,OY=mmeta['pics'][f'{name}-phase{phase}'];p=Image.new('RGBA',(w,h));p.paste(mimg.crop((X,Y,X+W,Y+H)),(ox-OX,oy-OY));z=np.array(p);color=np.max(np.abs(a[:,:,:3].astype(int)-z[:,:,:3].astype(int)),axis=2);yy,xx=np.where((color>45)&(a[:,:,3]==255)&(z[:,:,3]==255))
   if len(xx)<20:raise ValueError(name+' no actual moving animal')
   candidate=(color>26)&(a[:,:,3]==255)&(z[:,:,3]==255);lbl,count=label(binary_dilation(candidate,iterations=2));sizes=np.bincount(lbl.ravel());sizes[0]=0;idx=sizes.argmax();Yc,Xc=np.where(lbl==idx)
   if len(Xc)<20:raise ValueError('empty motion '+name)
   x0=max(0,Xc.min()-5);x1=min(w,Xc.max()+6);y0=max(0,Yc.min()-5);y1=min(h,Yc.max()+6);pch=z[y0:y1,x0:x1].copy();hh,ww=pch.shape[:2];yy,xx=np.indices((hh,ww));fade=np.minimum(1,np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy])/4);pch[:,:,3]=(255*fade*(a[y0:y1,x0:x1,3]==255)*(pch[:,:,3]==255)).astype(np.uint8);frames.append((Image.fromarray(pch),[int(x0),int(y0),int(ww),int(hh)]))
  l=min(q[1][0] for q in frames);t=min(q[1][1] for q in frames);r=max(q[1][0]+q[1][2] for q in frames);bot=max(q[1][1]+q[1][3] for q in frames);rw=r-l;rh=bot-t;cells=[]
  for im,dr in frames:
   cv=Image.new('RGBA',(rw,rh));cv.paste(im,(dr[0]-l,dr[1]-t));cells.append(len(patches));patches.append(cv)
  variants[name]={'base':rect,'dest':[l,t,rw,rh],'cells':cells}
 W=512;x=y=row=0;loc=[]
 for im in patches:
  w,h=im.size
  if x+w>W:x=0;y+=row+1;row=0
  loc.append([x,y,w,h]);x+=w+1;row=max(row,h)
 H=y+row;can=Image.new('RGBA',(W,H))
 for im,(x,y,w,h) in zip(patches,loc):can.paste(im,(x,y))
 dest=life/'farm-companions-motion.webp';can.save(dest,'WEBP',quality=91,method=6,alpha_quality=100)
 for v in variants.values():
  a,b=v.pop('cells');v['frames']=[{'src':None,'ms':1360},{'src':loc[a],'ms':680},{'src':loc[b],'ms':1360},{'src':loc[a],'ms':680}]
 for ext in ['.webp','-mask.webp','.json']:shutil.copy2(d/('campaign-farm-companions'+ext),out/('campaign-farm-companions'+ext))
 mask=Image.open(out/'campaign-farm-companions-mask.webp').convert('RGBA');black=Image.new('RGBA',mask.size,(0,0,0,0));black.putalpha(mask.getchannel('A'));black.save(out/'campaign-farm-companions-mask.webp','WEBP',lossless=True,method=6)
 data={'v':1,'w':W,'h':H,'baseSheet':'campaign-farm-companions','baseSheetSha256':sha(out/'campaign-farm-companions.webp'),'baseMetaSha256':sha(out/'campaign-farm-companions.json'),'image':'farm-companions-motion.webp','imageSha256':sha(dest),'durationMs':4080,'variants':variants};(life/'farm-companions-motion.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
 h=hashlib.sha1();sheets={}
 for p in sorted(out.glob('*.json')):
  id=p.stem
  for ext in ['.webp','-mask.webp','.json']:h.update((out/(id+ext)).read_bytes())
  sheets[id]=json.loads(p.read_text())
 (out/'index.js').write_text('// Written by tools/battle-art/still.mjs. Pictures of scenery, castles and towns made from the 3D models.\nglobalThis.hmStill='+json.dumps({'v':h.hexdigest()[:8],'sheets':sheets},separators=(',',':'))+';\n');print('BAKED',len(meta['pics']),'variants',len(variants),'graze loops',dest.stat().st_size,'motion bytes')

if __name__=='__main__':
 with tempfile.TemporaryDirectory(prefix='farm-companions-') as directory:bake(Path(directory))

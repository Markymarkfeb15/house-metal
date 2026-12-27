from pathlib import Path
import argparse,shutil
parser=argparse.ArgumentParser(description='Prepare isolated native civic geographic motif families.')
parser.add_argument('--repo',required=True,type=Path);parser.add_argument('--out',required=True,type=Path);parser.add_argument('--node-modules',required=True,type=Path);parser.add_argument('families',nargs='*')
args=parser.parse_args();base=args.repo.resolve();root=args.out.resolve();src=Path(__file__).resolve().parent

families={'free-rock':('free','rock',True),'free-timber':('free','timber',True),'free-ceremonial':('free','ceremonial',True),'moon-elderwood':('moon','arcade',False),'moon-marshgate':('moon','bridge',False),'crown-crowfield':('crown','palace',False)}
for family,(house,motif,special) in families.items():
 if args.families and family not in args.families:continue
 p=root/('civic-family-'+family);t=p/'tools/campaign-art';t.mkdir(parents=True,exist_ok=True)
 (p/'proof').mkdir(exist_ok=True);(p/'tools/battle-art').mkdir(exist_ok=True)
 for path in (base/'tools/battle-art').glob('*'):
  if path.is_file():shutil.copyfile(path,p/'tools/battle-art'/path.name)
 for a in ['scenery','castles']:(p/'assets/battle3d/models'/a).mkdir(parents=True,exist_ok=True)
 (p/'assets/battle3d/still').mkdir(parents=True,exist_ok=True)
 sy=p/'node_modules'
 if not sy.exists():sy.symlink_to(args.node_modules.resolve())
 shutil.copyfile(base/f'assets/battle3d/models/castles/castle-{house}.glb',p/f'assets/battle3d/models/castles/castle-{house}.glb')
 for name in ['compress-civic-halls.mjs','measure-compact-civic-halls.py','civic-hall-bounds.json','civic-special-bounds.json']:
  shutil.copyfile(base/'tools/campaign-art'/name,t/name)
 shutil.copyfile(t/'civic-hall-bounds.json',t/'civic-prior-bounds.json');shutil.copyfile(t/'civic-special-bounds.json',t/'civic-special-envelope.json')
 for name in ['make-civic-halls.mjs','make-civic-special.mjs']:
  if name=='make-civic-special.mjs' and not special:continue
  s=(src/name).read_text();s=s.replace('roofmat);\n\n if(style===\'wolf\'){','roofmat);\n \n if(style===\'wolf\'){',1);a=s.index('const houses=');b=s.index('\n',a);s=s[:a]+f"const houses=['{house}'];\nconst localMotif='{motif}';"+s[b:]
  if name=='make-civic-special.mjs':s=s.replace("const kinds=['magetower-rooftop'];","const kinds=['stables-long','magetower-rooftop'];")
  s=s.replace("style==='wolf'","(style==='wolf'||localMotif==='timber')").replace("style==='sun'","(style==='sun'||['arcade','ceremonial','palace'].includes(localMotif))")
  # family-specific roof construction, native geometry not atlas recolor.
  needle="const r=profile.roof;"
  s=s.replace(needle,"""const r=localMotif==='timber'?'timber-shingle':localMotif==='rock'||localMotif==='bridge'?'hipped-gable':localMotif==='ceremonial'?'slate-hip':localMotif==='palace'?'slate-hip':profile.roof;""")
  # roof courtyards read as true layered stone bridge/tower, palace/arcades preserve their identity.
  needle="roofGeometry(x,y,z,w,d,h,m,ridge);"
  s=s.replace(needle,needle+"""
  if(['rock','bridge','palace','ceremonial'].includes(localMotif)){
   const cap=localMotif==='bridge'?'sandLight':'wardStone';
   for(let q of [-1,1]){box(x+q*w*.44,y+.08,z,.13,.13,d*.91,cap);box(x,y+.08,z+q*d*.44,w*.87,.13,.13,cap)}
   for(let q of [-1,1])for(let k=0;k<3;k++){let zz=z+(k-1)*d*.29;
    box(x+q*w*.43,y+.17,zz,.16,.19,.18,'trim')}
  }""")
  # moon crescent must remain rounded pale domes; add appropriate piers and ringed roof drum.
  needle="if(kind==='marble-dome'){"
  a=s.index(needle);b=s.index('\n }',a)
  s=s[:b]+"""
  if(localMotif==='arcade'&&kind==='marble-dome'){
   for(let i=0;i<8;i++){let a=i*Math.PI/4;let rib=new T.SphereGeometry(1,4,6,a-.028,.056,0,Math.PI/2);rib.scale(w*.508,h*1.143,d*.508);shape(rib,x,y+.012,z,'sandDark')}
   let dsk=new T.CylinderGeometry(1,1,.115,20);dsk.scale(w*.49,1,d*.49);shape(dsk,x,y+.07,z,'sandLight');
  }
"""+s[b:]
  # For stone terrace / mountain bridge: architectural near/far pillars and exposed hewn rock, no raised role props.
  needle="const timber=a.includes('timber'),round="
  i=s.index(needle)
  s=s[:i]+"""
 if(['rock','bridge'].includes(localMotif)){
   const F=z+d/2+.055,rows=Math.max(3,Math.round(h/.25)),dy=h/rows,step=Math.max(.26,w*.19),N=Math.ceil(w/step);
   box(x,.17,z,w+.09,.24,d+.10,'wardStone');box(x,.32,z,w+.07,.13,d+.08,'sandDark');
   let bays=Math.max(1,Math.round(w/.65));
   for(let j=0;j<rows;j++){let yy=.27+j*dy;if(yy>h-.07)break;
    for(let k=0;k<N;k++){let u=x-w/2+(k+.5)*w/N,skip=Array.from({length:bays},(_,i)=>x+(i+.5)*w/bays-w/2).some(c=>Math.abs(u-c)<.15&&yy<h*.70);
     if(!skip)box(u,yy,F-.02,w/N-.024,Math.min(dy-.02,h-yy),.075,(j+k)%4===0?'sandDark':'sandLight')}
   }
   for(let j=0;j<bays;j++){let u=x+(j+.5)*w/bays-w/2;box(u,h*.36,F+.018,.22,h*.65,.08,'door');let r=Math.min(.19,w/bays*.34),head=h*.59;
    for(let k=0;k<9;k++){let a=(k+.5)*Math.PI/9,g=new T.BoxGeometry(r*.32+.025,.075,.13);g.rotateZ(a+Math.PI/2);shape(g,u+Math.cos(a)*(r+.036),head+Math.sin(a)*(r+.036),F+.025,'trim')}
    for(let q of [-1,1])box(u+q*(r+.035),head*.52,F+.025,.075,head,.13,'wardStone')
   }
   // Stepped terrace piers with genuine round / square ward caps and bridge archways.
   for(let q of [-1,1]){
    let u=x+q*w*.42;box(u,.29,F+.02,.20,.46,.18,'wardStone');box(u,.58,F+.02,.15,.18,.16,'sandDark');
    box(u,h*.79+.06,F+.025,.15,.32,.16,'sandLight');box(u,h*.94+.05,F+.025,.20,.10,.20,'trim');
    for(let j=0;j<Math.ceil(d/.35);j++){let zz=z-d/2+(j+.5)*d/Math.ceil(d/.35);box(x+q*w*.49,.22,zz,.12,.34,d/Math.ceil(d/.35)-.017,'wardStone')}
    box(x+q*w*.50,h*.70,z,.05,.30,.19,'door');
   }
   box(x,h*.85+.08,F,w*.97,.10,.13,'sandLight');
   if(localMotif==='bridge'&&w>=1.4){for(let q of [-1,1]){let xx=x+q*w*.40;box(xx,h*.87,F+.02,.28,.37,.25,'trim');box(xx,h*1.03,F+.02,.35,.08,.30,'sandLight')}}
   return
 }
"""+s[i:]
  # Palace stone crown/arcades: correction for site square fortress not simply general golden sun.
  needle="if(level>=4)for(let q of [-1,1]){let u=x+q*(w*.34);cyl(u,h*.92+.06,front,.085,.115,.20,'sunGold',12)}"
  s=s.replace(needle,needle+"""
  if(localMotif==='palace'){
   for(let q of [-1,1]){let u=x+q*w*.43;box(u,h*.60,front,.15,h*.86,.16,'sandLight');box(u,h*.96,front,.23,.12,.23,'trim')}
   for(let k=0;k<5;k++)box(x+(k-2)*w*.18,h+.13,front,.17,.16,.12,'sandLight');
  }
  if(localMotif==='arcade'){
   for(let q of [-1,1]){let u=x+q*w*.40;cyl(u,h*.58,front,.08,.09,h*.80,'sandLight',12);cyl(u,h*.93,front,.12,.11,.10,'trim',12)}
  }
""")
  # Rock/bridge mage lower tower visible ward base and distinct lintel/bridge panel.
  needle="box(0,.45,.84,.37,.78,.07,'door');box(0,.06,1.01,.54,.12,.35,'stone');"
  s=s.replace(needle,needle+"""
  if(['rock','bridge'].includes(localMotif)){
   for(let j=0;j<12;j++){let a=j*Math.PI/6;shape(new T.BoxGeometry(.38,.37,.075),Math.sin(a)*.84,.38,Math.cos(a)*.84,'wardStone',a);shape(new T.BoxGeometry(.29,.20,.06),Math.sin(a)*.83,.68,Math.cos(a)*.83,'sandLight',a)}
   cyl(0,.85,0,.845,.85,.10,'trim',16);arch(0,.73,.90,.23,.07,.12,'sandLight');
  }
""")
  # Long stable special family visible facade detailed; rooftop sage support similarly.
  if special and name=='make-civic-special.mjs':
   s=s.replace("const bays=level>=5?4:level>=3?3:2;","""const bays=level>=5?4:level>=3?3:2;
   for(let q of [-1,1])for(let j=0;j<Math.ceil(L/.34);j++){let zz=-half+(j+.5)*L/Math.ceil(L/.34);if(q===1&&Array.from({length:bays},(_,i)=>(i-(bays-1)/2)*L/bays).some(z=>Math.abs(zz-z)<.27))continue;
    box(q===1?facex+.025:backx-.025,.36,zz,.07,.44,L/Math.ceil(L/.34)-.025,localMotif==='timber'?'woodHoney':'wardStone')}
""")
   s=s.replace("const F=cz+D/2+.045;","""const F=cz+D/2+.045;
   for(let j=0;j<5;j++){let x=cx+(j-2)*W*.18;box(x,GY*.48,F,.13,GY*.80,.13,localMotif==='timber'?'woodDark':'sandLight');box(x,GY*.91,F,.16,.09,.15,'trim')}
   box(cx,.20,cz,W+.10,.13,D+.08,'wardStone');
""")
  (t/name).write_text(s)
 for name in ['color-civic-halls.py','color-civic-special.py']:
  if name=='color-civic-special.py' and not special:continue
  s=(src/name).read_text();a=s.index('for h in ');b=s.index('\n',a);s=s[:a]+f"for h in ['{house}']:"+s[b:]
  if name=='color-civic-special.py':s=s.replace(" for kind in ['magetower-rooftop']:"," for kind in ['stables-long','magetower-rooftop']:")
  a=s.index(" if h=='wolf':");b=s.index(" if h=='char':",a)
  s=s[:a]+""" mapping.update(wardStone=tint(stone,.72),woodHoney=tint(wood,1.32),woodWarm=tint(stone,.87),tileCopper=roof,tileDark=tint(roof,.70),sandLight=tint(light,.96),sandDark=tint(stone,.76),sunGold=tint(trim,1.06))
"""+s[b:];(t/name).write_text(s)
 print(family,house,motif,'special',special)

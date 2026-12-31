"""House Diamond's six playable throne rooms.

The native throne room kit provides the existing 15 places to tap, camera, fire
positions and page geometry. Diamond adds its own marsh architecture and motif
family using the approved three-tier court's silver facets, reeds and sculpted
crocodile forms. Each upgrade adds real geometry; the rooms are not crops of
three images. All characters use the identical current campaign model source.

Run: SCENE_WORK=<work> blender -b -t 4 --python tools/scene-art/throne_diamond.py -- room 1 <png> [percent] [samples]
     SCENE_WORK=<work> blender -b -t 4 --python tools/scene-art/throne_diamond.py -- actors <folder>
"""
import sys,os,json,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import throne_room as T
from scene_kit import *
from bpy_extras.object_utils import world_to_camera_view as wc
HOUSE[15]='#234936'
T.PALETTE[15]=((.90,1.08,1.03),(.67,.74,.57),(.61,1,.90),1.18)

def tube(mat,pts,radii,n=8):
    """Faceted swept solid used for the crocodile's jaws, teeth and carved reeds."""
    V=[];F=[]
    for k,p in enumerate(pts):
        d=np.asarray(pts[min(k+1,len(pts)-1)])-np.asarray(pts[max(k-1,0)])
        d=d/np.linalg.norm(d)
        ref=np.array([0,0,1.]) if abs(d[2])<.92 else np.array([0,1.,0])
        a=np.cross(d,ref);a/=np.linalg.norm(a);b=np.cross(d,a)
        V.extend([tuple(np.array(p)+radii[k]*(math.cos(i*2*PI/n)*a+math.sin(i*2*PI/n)*b)) for i in range(n)])
    for k in range(len(pts)-1):
        F.extend([(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)])
    F += [tuple(reversed(range(n))),tuple(range((len(pts)-1)*n,len(pts)*n))]
    add(mat,V,F)

def gem(x,y,z,w,h,depth=.14):
    # Same five-sided upright, faceted diamond shape used in the approved court.
    V=[(x-w*.5,y,z),(x-w*.26,y,z+h*.37),(x+w*.26,y,z+h*.37),(x+w*.5,y,z),(x,y,z-h*.63),(x,y-depth,z+.04*h),(x,y+depth,z)]
    for i in range(5):
        add(['dfacet0','dfacet1','dfacet2','dfacet1','dfacet0'][i],V,[(i,(i+1)%5,5),(i,6,(i+1)%5)])

def mats():
    EXTRA.update({
        'gild':mat_plain((.73,.85,.86),.29,.66),'gold':mat_plain((.62,.75,.77),.39,.61),
        'silver':mat_plain((.80,.86,.88),.29,.66),'bronze':mat_plain((.45,.57,.50),.44,.52),
        'dcroc':mat_plain((.065,.17,.093),.43,.25),'dscale':mat_plain((.19,.34,.23),.47,.31),
        'dwood':mat_plain((.16,.12,.060),.82),'dwater':mat_plain((.024,.115,.071),.15,.35,0,trans=.16),
        'dstone':mat_plain((.34,.45,.38),.46,.12),'dleaf':mat_plain((.10,.25,.086),.78),
        'dreed':mat_plain((.23,.40,.13),.8),'dcattail':mat_plain((.24,.13,.04),.85),
        'ddark':mat_plain((.018,.032,.021),.67),'dfacet0':mat_plain((.68,.86,.90),.17,.56,.08),
        'dfacet1':mat_plain((.33,.57,.62),.22,.64,.08),'dfacet2':mat_plain((.91,.99,1),.12,.42,.20)})

def crocodile(x,y,z,s=1,angle=.35,mat='dcroc'):
    # Angled elongated snout and open lower jaw, raised ridge scales and diamond eyes/teeth.
    # It is a carved crest beast, not the family chimera.
    def P(a,b,c):
        co,si=math.cos(angle),math.sin(angle);return (x+s*(a*co-b*si),y+s*(a*si+b*co),z+s*c)
    tube(mat,[P(0,.39,.04),P(0,.11,.31),P(0,-.16,.32),P(0,-.58,.23),P(0,-.94,.20)],[.17*s,.24*s,.23*s,.15*s,.12*s],10)
    tube(mat,[P(0,.07,.11),P(0,-.17,.065),P(0,-.54,-.005),P(0,-.91,.065)],[.17*s,.15*s,.10*s,.095*s],9)
    for q in(-1,1):
        for i in range(6):
            a=q*(.158-.011*i);b=-.17-i*.132;d=.20-.010*i
            tube('silver',[P(a,b,d),P(a,b-.012,d-.11)],[.034*s,.004*s],5)
        p=P(q*.174,-.07,.39);ball('dfacet2',*p,.07*s,.066*s,.067*s,n=8)
        p=P(q*.065,-.91,.28);ball('ddark',*p,.027*s,.035*s,.022*s,n=8)
        for i in range(5):
            p=P(q*.11,.27-.12*i,.43-.014*i);ball('dscale',*p,.105*s,.07*s,.046*s,n=6)
    for i in range(5):
        p=P(0,.34-.13*i,.43-.018*i);r=P(0,.31-.13*i,.55-.018*i)
        tube('dscale',[p,r],[.092*s,.004*s],4)

def reeds(x,y,key,n=11,scale=1):
    r=np.random.default_rng(key)
    for j in range(n):
        a=x+r.uniform(-.25,.25);b=y+r.uniform(-.25,.25);h=r.uniform(.25,.75)*scale
        pt=[(a,b,.07),(a+r.uniform(-.07,.07),b+.04,h*.58),(a+r.uniform(-.18,.18),b+.1,h)]
        tube('dreed',pt,[.025,.016,.008],5)
        if j%3==0:ball('dcattail',*pt[-1],.027,.030,.078,n=8)
        else:
            x1,y1,z1=pt[1];add('dleaf',[(x1,y1,z1),(x1+.14*scale,y1+.04,z1+.12),(x1+.22*scale,y1+.10,z1-.02),(x1+.10,y1+.03,z1-.044)],[(0,1,2,3)])

def jewel_thr(h,lv,x,y,z,m):
    mats()
    # Real carved throne-arm crocodiles, added at the strong-house level and refined thereafter.
    if lv>=2:
        zz=.22*(lv-1)+.84
        for q in(-1,1):crocodile(q*(1.2 if lv>=5 else 1.03),y-.64,zz,.70+.066*lv,q*.36,'dcroc' if lv>=3 else 'dwood')
    if lv==1:
        crocodile(x,y-.12,z-.04,.60,.58,'dwood')
    else:
        # Crest-size gem is initially modest. Only the grand hall has the huge faceted crown.
        w=(.36,.52,.78,1.15,1.54,2.16)[lv-1];hh=w*1.10
        gem(x,y-.06,z+.14+w*.23,w,hh,w*.125)
        if lv>=5:
            for q in(-1,1):gem(x+q*.87,y-.10,z-.32,.37,.42,.075)

def diamond_guardian(h,x,y,z,s,m):
    # Pedestal in the late hall, stylized long-backed stone crocodile with jeweled jaws.
    slab(rect(.65*s,.72*s,x,y),z,z+.42*s,'dstone')
    ball('dcroc',x,y+.11*s,z+.7*s,.43*s,.63*s,.37*s,n=10)
    for q in(-1,1):
        ball('dscale',x+q*.36*s,y-.16*s,z+.56*s,.22*s,.27*s,.14*s,n=8)
        ball('dscale',x+q*.36*s,y+.38*s,z+.56*s,.22*s,.27*s,.14*s,n=8)
    crocodile(x,y-.43*s,z+.95*s,1.15*s,math.copysign(.40,x),'dcroc')
    tube('dcroc',[(x,y+.4*s,z+.65*s),(x,y+.81*s,z+.7*s),(x+.34*s,y+1.13*s,z+.85*s)], [.23*s,.13*s,.015],8)
    for j in range(4):
        a=y+.42*s-j*.23*s;t=z+1.03*s
        tube('dscale',[(x,a,t-.05),(x,a,t+.12*s)],[.15*s,.003],4)
    gem(x,y-.79*s,z+.22*s,.32*s,.35*s,.045*s)

def diamond_adorn(h,lv,W,YB):
    # Early stages show a raised marsh lodge with narrow boardwalks, then a cut
    # stone wet court. Pools, crenellated banks and silver ribs are separate
    # construction phases, not the same backdrop enlarged.
    mats()
    if lv==1:
        # Simple central paths over shallow marsh, wet recesses left and right.
        for i in range(21):
            y=-7.5+i*.68
            if abs(y+3.6)>1.05:box('plank',(0,y,.015),(3.0,.65,.048))
        for q in(-1,1):
            for y in (-7.0,-1.2,5.8):
                box('dwater',(q*2.55,y,.016),(.85,1.45,.019))
                reeds(q*2.55,y,201+q*8+int((y+8)*10),8)
            for y in (-6.6,-1.7,5.1,6.6):box('log',(q*1.76,y,.02),(.16,.16,.78))
    elif lv==2:
        for q in(-1,1):
            for y in (-6.8,-.9,5.7):
                box('dwater',(q*2.70,y,.014),(1.10,1.43,.02))
                for dy in(-.8,.8):box('beam',(q*2.70,y+dy,.03),(1.34,.13,.12))
                reeds(q*2.8,y,701+q*8+int((y+8)*10),13)
            for y in(-5.75,-3.0,.0,3.35,6.8):box('timber',(q*3.35,y,.01),(.16,.16,.86))
    else:
        for q in(-1,1):
            x=q*(1.78+.19*lv);wid=.43+.15*(lv-3);y0,y1=-8.25,.0
            # Rim, water plane, both ends. Keep floor-level to preserve the paths.
            box('dwater',(x,(y0+y1)/2,.024),(wid,y1-y0,.024))
            for a in(-1,1):
                box('dstone',(x+a*(wid/2+.08),(y0+y1)/2,.028),(.12,y1-y0+.18,.14))
            for y in (y0,y1):box('dstone',(x,y,.028),(wid+.18,.15,.12))
            for j,y in enumerate((-6.9,-3.5,-.95)):
                reeds(x+q*.06,y,(lv*39+q*4+j*13),4+lv//2,.55)
            for y in(-6.0,-1.9):
                for j in range(3):box('trim',(x,y+.14*j,.16),(wid+.08,.11,.045))
            for y in (-5.9,-4.65,-1.7,-.4):
                # pale facet inlay along the central path, flush with the tile.
                a=q*(1.18+.10*lv);z=.075;yard([(a-.19,y),(a,y+.19),(a+.19,y),(a,y-.19)],z,'dfacet0' if lv<5 else 'dfacet2')
        if lv>=4:
            # Diamond's silver strakes rise beside the masonry arch ribs.
            Ht={4:9.2,5:10.4,6:11.2}[lv]
            for s in(-1,1):
                for x in(4.7,):
                    for y in (3.6,8.6):
                        X=s*x;lathe('silver',X,y,[(.56,1.12),(.57,1.25),(.51,1.34),(.45,1.45)],12)
                        for j in range(4 if lv==4 else 6):
                            a=2*PI*j/(4 if lv==4 else 6)
                            tube('silver',[(X+.49*math.cos(a),y+.49*math.sin(a),1.6),(X+.48*math.cos(a),y+.48*math.sin(a),Ht-2.7)],[.034 if lv==4 else .055,.030 if lv==4 else .045],6)
                        if lv>=5 and y==8.6:gem(X,y-.56,3.35,.53,.60,.12)
        if lv==6:
            # Low paired pools flank the dais in the final room; stone bridges
            # and jewel sconces rise behind them. They never obstruct court tags.
            for s in(-1,1):
                x=s*5.85;y=6.4
                box('dwater',(x,y,.035),(1.20,2.0,.025))
                for a in(-1,1):
                    box('trim',(x+a*.67,y,.035),(.14,2.18,.2));box('trim',(x,y+a*1.07,.035),(1.48,.13,.2))
                for i in range(3):reeds(x+s*.30,y-.55+i*.50,630+i*9+s*3,5,.5)
                lathe('silver',s*3.50,10.1,[(.24,0),(.27,.15),(.13,.32),(.14,2.3),(.31,2.42)],10)
                gem(s*3.50,10.04,2.72,.56,.68,.16)
                light('POINT',(s*3.50,9.9,2.83),23,(.61,.89,1),.28)

def native_shoot(out,cam,to,fov,W,Hh,spp,expo,pct=90,transparent=False,border=None):
    # Same native camera/lighting as scene_kit.shoot. OIDN is optional only
    # because some local Blender builds do not ship it.
    fires();s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.max_bounces=6
    s.cycles.sample_clamp_indirect=4;s.cycles.volume_bounces=0;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.055
    try:
        s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.use_denoising=True
    except (TypeError,ValueError):s.cycles.use_denoising=False;print('Local Blender has no OIDN; render with native Cycles samples')
    if os.environ.get('SCENE_NO_OIDN')=='1':s.cycles.use_denoising=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=expo
    s.render.resolution_x=W;s.render.resolution_y=Hh;s.render.resolution_percentage=pct
    c=bpy.data.cameras.new('diamond-camera');c.sensor_fit='VERTICAL';c.angle=math.radians(fov);c.clip_end=2000;o=bpy.data.objects.new('diamond-camera',c);bpy.context.collection.objects.link(o);o.location=cam;o.rotation_euler=(Vector(cam)-Vector(to)).to_track_quat('Z','Y').to_euler();s.camera=o
    s.render.film_transparent=transparent;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    if border:
        s.render.use_border=s.render.use_crop_to_border=True
        s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=border
    s.render.filepath=out;bpy.ops.render.render(write_still=True);print('DIAMOND DONE',out)

def room(level,out,pct,spp):
    T.HO=15;T.LV=level;mats()
    T.beast=jewel_thr;T.statue=diamond_guardian;T.adorn=diamond_adorn
    T.main();native_shoot(out,*T.CAM,W=T.SIZE[0],Hh=T.SIZE[1],spp=spp,expo=.90 if level<3 else .86,pct=pct)
    bpy.context.view_layer.update();json.dump(T.points(),open(out.replace('.png','.json'),'w'))

def actors(out,spp=48):
    os.makedirs(out,exist_ok=True);s=bpy.context.scene
    # Chase sits at the exact native level-four seat. Ava's quadruped rig
    # plays its own idle, never a human pose; give her a clear left aisle.
    P=[(0,7.75,.66,0,1.28),(-1.75,-3.7,0,24,1.16),(3.45,3.6,0,-42,1.2),(-6.45,.55,0,32,1.03)]
    F=[fig(n,x,y,z,a,k) for n,(x,y,z,a,k) in zip(['chase','martha','charlie','ava'],P)]
    light('SPOT',(0,-1.5,9.5),1650,(.88,1,.92),.3,(0,8.2,1.8),34);light('AREA',(-5,-10,7.5),680,(.94,1,.94),5,(0,0,1.5));light('AREA',(6,-6,6),310,(.81,.94,.87),4,(0,1,1.2));light('AREA',(-7,7,7),500,(.60,.85,1),3,(0,1,1));light('AREA',(7,7,7),500,(.65,1,.82),3,(0,1,1));world((.10,.11,.10),1)
    c=bpy.data.cameras.new('measure');o=bpy.data.objects.new('measure',c);bpy.context.collection.objects.link(o);c.sensor_fit='VERTICAL';c.angle=math.radians(T.CAM[2]);o.location=T.CAM[0];o.rotation_euler=(Vector(T.CAM[0])-Vector(T.CAM[1])).to_track_quat('Z','Y').to_euler();s.render.resolution_x,s.render.resolution_y=T.SIZE;s.camera=o
    R={}
    for i,e in enumerate(F):
        for j,q in enumerate(F):
            for m in q.children_recursive:m.hide_render=j!=i
        bpy.context.view_layer.update()
        v=[wc(s,o,m.matrix_world@Vector(p)) for m in e.children_recursive if m.type=='MESH' for p in m.bound_box]
        x0,x1=min(p.x for p in v)-.004,max(p.x for p in v)+.004;y0,y1=min(p.y for p in v)-.006,max(p.y for p in v)+.006
        if not (0<x0<x1<1 and 0<y0<y1<1):raise ValueError('Actor outside frame '+str((i,x0,x1,y0,y1)))
        native_shoot('%s/15-%d.png'%(out,i),*T.CAM,W=T.SIZE[0],Hh=T.SIZE[1],spp=spp,expo=.75,pct=125,transparent=True,border=(x0,x1,y0,y1))
        f=wc(s,o,Vector(P[i][:3]));R[i]=dict(x=round(x0,4),y=round(1-y1,4),w=round(x1-x0,4),h=round(y1-y0,4),foot=[round(f.x,4),round(1-f.y,4)])
    seat={l:round(1-wc(s,o,Vector((0,7.75,.22*(l-1) if l>1 else .22))).y-R[0]['foot'][1],4) for l in range(1,7)}
    json.dump(dict(lords=R,seat=seat),open('%s/15.json'%out,'w'));print('DIAMOND ACTORS',R)

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if args[0]=='room':room(int(args[1]),args[2],int(args[3]) if len(args)>3 else 90,int(args[4]) if len(args)>4 else 32)
    elif args[0]=='actors':actors(args[1],int(args[2]) if len(args)>2 else 48)
    else:raise ValueError('room or actors')

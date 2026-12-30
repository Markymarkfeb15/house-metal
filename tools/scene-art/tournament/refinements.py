"""Native ornamental layers and two-branch laurel requested in S3 review.
Uses the unchanged tournament camera. Fair layer sits behind the old stands;
winners' step and standing native folk sit in front of the tilt only on the end card.
"""
import sys,os,math,json,importlib.util
spec=importlib.util.spec_from_file_location('joustkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'render-kit.py'))
kit=importlib.util.module_from_spec(spec);spec.loader.exec_module(kit)
globals().update({k:v for k,v in vars(kit).items() if not k.startswith('_')})
a=sys.argv[sys.argv.index('--')+1:];part=a[0];out=a[1];spp=int(a[2]) if len(a)>2 else 20;os.makedirs(out,exist_ok=True)
S=900,1200;CAM=(0,-9.7,5.3);TARGET=(0,7.2,1.5);FOV=49
EXTRA['canvas']=mat_plain((.76,.70,.55),.86)
EXTRA['hem']=mat_plain((.88,.82,.65),.75)
EXTRA['soilwood']=mat_plain((.22,.125,.055),.82)
EXTRA['ironrim']=mat_plain((.19,.21,.22),.52,.45)
EXTRA['rope']=mat_plain((.53,.38,.18),.95)
EXTRA['leaf1']=mat_plain((.10,.24,.065),.78)
EXTRA['leaf2']=mat_plain((.18,.31,.09),.78)
EXTRA['bark']=mat_plain((.15,.085,.039),.92)
EXTRA['stepwood']=mat_plain((.34,.19,.09),.68)
EXTRA['stepedge']=mat_plain((.62,.39,.13),.62)
EXTRA['clothneutral']=mat_plain((.65,.58,.46),.85)
r=np.random.default_rng(93)
def polygon(mat,P):add(mat,P, [tuple(range(len(P)))])
def tree(x,y,h):
    beam('bark',(x,y,0),(x,y,h*.78),h*.08)
    for i,(dx,dy,dz,rad) in enumerate([(-.18,-.06,.70,.29),(.18,.1,.76,.29),(0,0,.93,.31),(-.03,-.18,.82,.28)]):
        if i<3:beam('bark',(x,y,h*.52),(x+h*dx,y+h*dy,h*dz),h*.034)
        ball('leaf1' if i%2 else 'leaf2',x+h*dx,y+h*dy,h*dz,h*rad,h*rad*.83,h*rad,11)
def tent(x,y,w,d,h):
    # Four independently projected roof panels allow actual attending-house palette at runtime.
    p=[(x-w/2,y-d/2,h*.58),(x+w/2,y-d/2,h*.58),(x+w/2,y+d/2,h*.58),(x-w/2,y+d/2,h*.58)]
    top=(x,y,h)
    for i in range(4):
        tri=[p[i],p[(i+1)%4],top];polygon('canvas',tri);beam('hem',p[i],p[(i+1)%4],.055)
    for i in (1,2,3):
        q=[(p[i][0],p[i][1],.07),(p[(i+1)%4][0],p[(i+1)%4][1],.07),p[(i+1)%4],p[i]];polygon('canvas',q)
    # Split front flaps show a dark doorway rather than a sealed blank cube.
    l,r=p[0],p[1];l0=(l[0],l[1],.07);r0=(r[0],r[1],.07);m=(x,y-d/2,h*.57)
    polygon('canvas',[l0,l,m,(x-w*.16,y-d/2,.07)])
    polygon('canvas',[(x+w*.16,y-d/2,.07),m,r,r0])
    for px,py,pz in p:beam('rope',(px,py,pz),(x+(px-x)*1.24,y+(py-y)*1.24,0),.023)
    beam('soilwood',(x,y,0),(x,y,h+.08),.047)
    # The front and near flank carry the real participant colors as projected cloth.
    return [[p[0],p[1],top],[p[1],p[2],top],[p[3],p[0],top]]
def cart(x,y):
    box('soilwood',(x,y,.55),(1.0,1.34,.12))
    for s in (-1,1):
        box('wood',(x+s*.45,y,.63),(.10,1.34,.38))
        for yy in (-.42,.42):
            # wheels are upright, perpendicular to the axis
            cen=(x+s*.59,y+yy,.30)
            for k in range(14):
                a=math.tau*k/14;b=math.tau*(k+1)/14
                beam('ironrim',(cen[0],cen[1]+.30*math.cos(a),cen[2]+.30*math.sin(a)),(cen[0],cen[1]+.30*math.cos(b),cen[2]+.30*math.sin(b)),.064)
            for k in range(7):
                a=math.tau*k/7;beam('wood',cen,(cen[0],cen[1]+.27*math.cos(a),cen[2]+.27*math.sin(a)),.03)
            ball('ironrim',*cen,.075,.06,.06)
        beam('wood',(x+s*.26,y-.7,.64),(x+s*.23,y-1.85,.47),.095)
    box('wood',(x,y+.63,.63),(.95,.1,.38))
    for xx,yy in ((-.23,-.22),(.22,.08),(-.09,.39)):
        box('canvas',(x+xx,y+yy,.68),(.35,.41,.30),rot=.1)
def laurel():
    EXTRA['leafgold']=mat_plain((.60,.28,.025),.35,.66)
    EXTRA['leaflight']=mat_plain((.86,.51,.085),.29,.59)
    EXTRA['stemgold']=mat_plain((.54,.27,.03),.42,.56)
    def branch(side,t):
        u=-math.pi/2+(math.pi-.50)*t
        return Vector((side*(.035+.48*math.cos(u)),.47*math.sin(u),.018+(.024*t)))
    for side in (-1,1):
        points=[branch(side,k/32) for k in range(33)]
        for p,q in zip(points,points[1:]):beam('stemgold',p,q,.018)
        for j in range(11):
            u=.07+j*.086
            p=branch(side,u);t=(branch(side,min(.999,u+.014))-branch(side,max(0,u-.014))).normalized()
            v=Vector((-t.y,t.x,0)).normalized()
            for sign in (-1,1):
                q=p+t*(.022 if sign==1 else -.012)
                d=(t*.68+v*(sign*.84)).normalized();w=Vector((-d.y,d.x,0)).normalized()
                length=.17-.045*u;width=.045-.009*u
                base=q+Vector((0,0,.016));tip=base+d*length+Vector((0,0,.016));mid=base+d*length*.50+Vector((0,0,.028))
                o1=base+d*length*.39+w*width*.56;o2=base+d*length*.73+w*width*.33
                i1=base+d*length*.39-w*width*.56;i2=base+d*length*.73-w*width*.33
                mat='leaflight' if (j+sign)%3==0 else 'leafgold'
                polygon(mat,[base,o1,o2,tip,mid]);polygon('leafgold',[base,mid,tip,i2,i1])
                beam('stemgold',base,mid,.007);beam('stemgold',mid,tip,.004)
    beam('stemgold',(-.035,-.47,.012),(.035,-.47,.012),.024)
    K.build(0);sunlight();light('AREA',(1.9,-2.5,3.2),180,(1,.86,.65),2,(0,0,0))
    s,o=cam_setup('Laurel',(0,-3.2,3.1),(0,-.01,0),(384,384),ortho=1.33)
    fast_render(f'{out}/laurel-refined.png',32,True)
if part=='laurel':
    laurel();sys.exit(0)
panels=[];folks=[];crestpos=None
if part=='fair':
    # These tents stand beyond the low-tier fence, on the existing green.
    for x,y,w,d,h in [(-5.6,17.4,2.75,2.35,2.5),(5.2,17.9,2.7,2.3,2.7),(-7.45,22.0,2.65,2.1,2.45),(7.0,23.5,3.0,2.55,2.9)]:
        panels.append(tent(x,y,w,d,h))
    cart(4.25,12.75)
    for x,y,h in [(-9.3,18,3.4),(-8.2,25,4.25),(9.0,19.5,3.8),(10.25,25,4.5),(-5.5,27,3.7)]:
        tree(x,y,h)
elif part=='victory':
    # Small two-step dais placed at a surveyed world point, with a visible host-colored cloth.
    y=1.15;box('stepwood',(0,y-.25,0),(3.05,1.32,.13));box('stepedge',(0,y-.25,.13),(3.05,1.32,.045))
    box('stepwood',(0,y+.13,.17),(2.62,1.05,.20));box('stepedge',(0,y+.13,.37),(2.66,1.09,.045))
    # Trim and a visible neutral cloth face awaiting the exact host palette.
    yy=y+.13-.525-.021
    box('clothneutral',(0,yy,.183),(2.26,.041,.18))
    cloth=[(-1.13,yy-.024,.36),(1.13,yy-.024,.36),(1.13,yy-.024,.183),(-1.13,yy-.024,.183)]
    for s in (-1,1):
        for j,(x,dy) in enumerate([(2.0,.55),(2.6,1.18),(2.18,1.85),(2.85,2.43),(2.37,3.12),(3.02,3.74)]):
            folks.append((s*x,y+dy, s*27+r.uniform(-12,12),r.uniform(.92,1.09)))
else:raise ValueError(part)
K.build(0)
if part=='victory':
    # Native canonical folk, posed separately from the champion and reused in both rows.
    src=[fig('folk'+str(i),0,-100,0) for i in range(6)];bpy.context.view_layer.update()
    for i,(x,y,rot,sz) in enumerate(folks):
        e=src[(i*3+i//2)%6];g=bpy.data.objects.new('cheering crowd',None);bpy.context.collection.objects.link(g);g.location=(x,y,0);g.rotation_euler=(0,0,math.radians(rot));g.scale=(sz,sz,sz)
        for c in e.children_recursive:
            if c.type!='MESH':continue
            o=bpy.data.objects.new('native spectator',c.data);o.matrix_local=e.matrix_world.inverted()@c.matrix_world;bpy.context.collection.objects.link(o);o.parent=g
    for e in src:clear(e)
# Contact shadow layer is physically rendered; no opaque ground introduced.
bpy.ops.mesh.primitive_plane_add(size=120);bpy.context.object.is_shadow_catcher=True
sunlight();s,o=cam_setup('Lists refinement',CAM,TARGET,S,fov=FOV)
xy=lambda p:show(s,o,p)
if part=='fair':meta=dict(tents=[[[xy(p) for p in tri] for tri in t] for t in panels])
else:meta=dict(ground=xy((0,1.28,.415)),cloth=[xy(p) for p in cloth],crest=xy((0,yy-.028,.27)),crestWidth=abs(xy((.15,yy-.028,.27))[0]-xy((-.15,yy-.028,.27))[0]))
with open(f'{out}/{part}-refined.json','w') as f:json.dump(meta,f)
fast_render(f'{out}/{part}-refined.png',spp,True)

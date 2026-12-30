"""Native horse + actual posed game lord stills; genuine separate lance/laurel and castles.
blender -b -t 3 --python actors.py -- sample <out> [samples]
or -- houses:0:5 <out> [samples] / -- castles <out> / -- props <out>
Every image has a transparent backdrop, a physical scale and real projected rig anchor.
"""
import sys,os,json,re,glob,importlib.util
spec=importlib.util.spec_from_file_location('joustkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'render-kit.py'));kit=importlib.util.module_from_spec(spec);spec.loader.exec_module(kit)
globals().update({k:v for k,v in vars(kit).items() if not k.startswith('_')})
a=sys.argv[sys.argv.index('--')+1:];mode=a[0];out=a[1];spp=int(a[2]) if len(a)>2 else 12;os.makedirs(out,exist_ok=True)
F=360,420;CH=340,420;CS=320,240
HOUSE[15]="#234936"
def lit():
    sunlight();light('AREA',(4,2,5.0),255,(1,.86,.68),3,(0,0,1.4))
def imginfo(s,o,ground,hand=None):
    p=dict(ground=show(s,o,ground),ppm=span(s,o,ground))
    if hand is not None:p['hand']=show(s,o,hand)
    return p
def export_json(n,v):
    with open(f'{out}/{n}.json','w') as f:json.dump(v,f)
def draw_creature(n):
    # Ava is a quadrupedal chimera, so she runs the lane herself, not on a horse.
    D=json.load(open(C+'figures/'+n+'-mounted.json'));body=fig(n+'-mounted',0,0,0)
    bpy.context.view_layer.update()
    info={}
    for view,pos in [('front',(-2.55,-8,3.7)),('back',(-2.35,8,3.7))]:
        s,o=cam_setup('Chimera',pos,(0,0,1.34),F,ortho=4.55)
        info[view]=imginfo(s,o,(0,0,0),anchor(D['Head']))
        fast_render(f'{out}/{n}-{view}.png',spp,True);bpy.data.objects.remove(o,do_unlink=True)
    clear(body)
    D=json.load(open(C+'figures/'+n+'-laurel.json'));body=fig(n+'-laurel',0,0,0)
    bpy.context.view_layer.update()
    # Laurel displayed above the lion head, without an invented human hand.
    s,o=cam_setup('Chimera laureate',(0,-7,2.6),(0,0,1.36),CH,ortho=4.40)
    hand=anchor(D['Head']);hand.z+=.32
    info['champion']=imginfo(s,o,(0,0,0),hand)
    fast_render(f'{out}/{n}-champion.png',spp,True);bpy.data.objects.remove(o,do_unlink=True);clear(body)
    info['horseScale']=1;info['creature']=True;export_json(n,info)
def drawpair(n):
    if n=='lord-15-ava':return draw_creature(n)
    # Actual body is mounted via the game's own posed Hips anchor, not an unrelated generic rider.
    D=json.load(open(C+'figures/'+n+'-mounted.json'));body=fig(n+'-mounted',0,0,0);horse=fig('horse',0,0,0)
    h=anchor(D['Hips']);torso=abs(D['Head'][1]-D['Hips'][1]);hs=max(.82,min(1.32,torso/.67))
    horse.scale=(hs,hs,hs);body.location=(0,.13*hs-h.y,1.60*hs+.04-h.z)
    house=int(n.split('-')[1]);c=lin(HOUSE[house]);c=tuple(max(.022,min(.8,v*1.7)) for v in c)
    for m in horse.children_recursive:
        if m.type=='MESH':
            for mat in m.data.materials:
                if mat and 'house' in mat.name.lower() and mat.use_nodes:
                    bs=mat.node_tree.nodes.get('Principled BSDF')
                    if bs:bs.inputs['Base Color'].default_value=(*c,1)
    bpy.context.view_layer.update();hand=body.matrix_world@anchor(D['RightHand'])
    info={}
    for view,pos in [('front',(-2.55,-8,3.7)),('back',(-2.35,8,3.7))]:
        s,o=cam_setup('Mount',pos,(0,0,1.74),F,ortho=4.55);info[view]=imginfo(s,o,(0,0,0),hand)
        fast_render(f'{out}/{n}-{view}.png',spp,True);bpy.data.objects.remove(o,do_unlink=True)
    clear(body);clear(horse)
    D=json.load(open(C+'figures/'+n+'-laurel.json'));body=fig(n+'-laurel',0,0,0);bpy.context.view_layer.update()
    hand=body.matrix_world@((anchor(D['RightHand'])+anchor(D['LeftHand']))*.5)
    s,o=cam_setup('Laureate',(0,-7,2.6),(0,0,1.48),CH,ortho=3.8);info['champion']=imginfo(s,o,(0,0,0),hand)
    fast_render(f'{out}/{n}-champion.png',spp,True);bpy.data.objects.remove(o,do_unlink=True);clear(body);info['horseScale']=round(hs,4);export_json(n,info)
def draw_castle(h):
    ob=fig('castle-'+str(h),0,0,0);bpy.context.view_layer.update();lo,hi=bounds(ob);size=max(hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]);scale=1/max(size,.1);ob.scale=(scale,scale,scale);ob.location=(-(lo[0]+hi[0])*.5*scale,-(lo[1]+hi[1])*.5*scale,-lo[2]*scale);bpy.context.view_layer.update()
    s,o=cam_setup('Capital',(0,-3.9,1.26),(0,0,.40),CS,ortho=1.25);export_json('castle-'+str(h),imginfo(s,o,(0,0,0)))
    fast_render(f'{out}/castle-{h}.png',20,True);bpy.data.objects.remove(o,do_unlink=True);clear(ob)
def prop_lance():
    EXTRA['ivory']=mat_plain((.85,.78,.58),.4);EXTRA['ochre']=mat_plain((.55,.35,.12),.4);EXTRA['band']=mat_plain((.29,.31,.34),.33,.45)
    # Horizontal still; scene positions the hand at the gold guard and the tip toward the rival.
    for j in range(20):
        t=j/20;u=(j+1)/20;x=-1.1+4.6*t;y=-1.1+4.6*u;r=.044*(1-.6*t);beam('ivory' if j%2 else 'ochre',(x,0,0),(y,0,0),r*2)
    for x,q in [(-.36,.07),(-.27,.16),(-.12,.13),(.02,.07)]:ball('band',x,0,0,.085,q,q,14)
    ball('silver',3.51,0,0,.07,.048,.048,14);K.build(0)
    s,o=cam_setup('Lance',(1.2,-7,2.0),(1.2,0,0),(600,90),ortho=.82);fast_render(f'{out}/lance.png',20,True);export_json('lance',dict(hand=show(s,o,(-.27,0,0))))
def prop_laurel():
    EXTRA['leafgold']=mat_plain((.70,.35,.035),.25,.75);EXTRA['leaflight']=mat_plain((.92,.58,.10),.32,.62)
    # Golden open laurel wreath, each leaf has an independent vein and curved branch.
    for side in (-1,1):
        for j in range(11):
            u=j/10;a=-PI/2+(PI*.86)*u;px=side*.42*math.cos(a);pz=.45+.48*math.sin(a)
            if j:
                v=(j-1)/10;b=-PI/2+PI*.86*v;beam('leafgold',(side*.42*math.cos(b),0,.45+.48*math.sin(b)),(px,0,pz),.043)
            dx=side*.16*(.45+.55*math.sin(PI*u));dz=.12
            for zsign in [-1,1]:
                q=(px+dx*zsign, -.04, pz+.055)
                ball('leaflight' if j%3==0 else 'leafgold',*q,.11,.035,.073,12,rot=side*u*.6)
    ball('leafgold',0,0,-.018,.10,.04,.062);K.build(0)
    s,o=cam_setup('Laurel',(0,-4,.6),(0,0,.48),(240,240),ortho=1.21);fast_render(f'{out}/laurel.png',24,True)
if __name__=='__main__':
    lit()
    if mode=='sample':
        drawpair('lord-0-mark');drawpair('lord-11-vorrak-ironskull')
    elif mode.startswith('houses:'):
        _,lo,hi=mode.split(':')
        for h in range(int(lo),int(hi)):
            names=sorted([os.path.basename(p).replace('-mounted.glb','') for p in glob.glob(C+f'figures/lord-{h}-*-mounted.glb')])
            if len(names)!=4:raise ValueError(f'Missing game lords for house {h}: {names}')
            for n in names:
                if not all(os.path.exists(f'{out}/{n}-{v}.png') for v in ['front','back','champion']) or not os.path.exists(f'{out}/{n}.json'):drawpair(n)
    elif mode=='castles':
        for h in range(15):draw_castle(h)
    elif mode=='diamond-castle':
        draw_castle(15)
    elif mode=='props':
        prop_lance();K.M.clear()
        for o in list(bpy.context.scene.objects):
            if o.type=='MESH':bpy.data.objects.remove(o,do_unlink=True)
        prop_laurel()

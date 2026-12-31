# "Choose your house": the four lords of a house stand before their own castle, in their own country.
#   python choose_house.py <house> <out.png> [pct] [spp]
# One portrait picture per house. The castles are the ones on the campaign map (tools/campaign-art/house_castles.py), seen from the ground.
from scene_kit import *
HID=int(sys.argv[1]);OUT=sys.argv[2];PCT=int(sys.argv[3]) if len(sys.argv)>3 else 100;SPP=int(sys.argv[4]) if len(sys.argv)>4 else 48
P=os.path.join(HERE,'../campaign-art/house_castles.py');src=open(P).read().split('\n');cut=next(i for i,l in enumerate(src) if l.startswith('CASTLES') or l.startswith('if __name__'))
ns={'__name__':'hc','__file__':P};argv=sys.argv;sys.argv=['x','charhold','3','/tmp/x','8','8'];exec('\n'.join(l for l in src[:cut] if not l.startswith('import bpy')),ns);sys.argv=argv;ns['L']=3
# castle, ground dark and light, sky low/horizon/high, sky strength, sun strength/color/direction, fog color, key light, how high the hills rise
HOUSES={
 0:dict(castle='metalhold',ground=((.32,.35,.40),(.80,.84,.92)),rock=(.12,.12,.15),sky=((.86,.40,.46),(1,.62,.34),(.10,.10,.34)),sk=.85,sun=(3.4,(1,.78,.62),(.55,.80,-.36)),fog=((.80,.80,1),.0035),key=(520,(1,.86,.74)),rim=(900,(.70,.72,1)),hill=1.3,lords=('mark-stand','braxton-stand','hannah-stand','reuben-stand')),
 10:dict(castle='stonehold',ground=((.05,.10,.025),(.20,.27,.08)),rock=(.36,.35,.32),sky=((.42,.60,.74),(1,.86,.56),(.06,.22,.62)),sk=.95,sun=(4.6,(1,.90,.70),(.60,.72,-.55)),fog=((.90,.95,1),.0025),key=(340,(1,.92,.80)),rim=(900,(1,.95,.80)),hill=.85,lords=('jeff','granite','alicia','tavian')),
 11:dict(castle='charhold',ground=((.025,.02,.024),(.12,.085,.08)),rock=(.035,.03,.032),sky=((.30,.045,.02),(.95,.30,.09),(.035,.012,.03)),sk=.9,sun=(3.2,(1,.50,.26),(.62,.80,-.42)),fog=((1,.45,.25),.0035),key=(900,(1,.80,.64)),rim=(1100,(1,.42,.18)),hill=1,lords=('tyler','vorrak','nyra','garrick')),
 12:dict(castle='ashenhold',ground=((.045,.042,.045),(.17,.155,.15)),rock=(.05,.045,.05),sky=((.62,.17,.04),(1,.42,.08),(.05,.035,.05)),sk=.9,sun=(2.8,(1,.62,.34),(-.62,.78,-.36)),fog=((.75,.60,.50),.0065),key=(700,(1,.82,.66)),rim=(1000,(1,.55,.22)),hill=1.15,lords=('kyle','fenrik','dorian','veyra')),
 13:dict(castle='coldwater',ground=((.07,.09,.13),(.22,.27,.35)),rock=(.15,.19,.27),sky=((.08,.26,.48),(.36,.68,.86),(.008,.02,.10)),sk=.85,sun=(2.6,(.70,.82,1),(.58,.80,-.40)),fog=((.55,.75,1),.0045),key=(620,(1,.88,.76)),rim=(1100,(.30,.68,1)),hill=1.45,lords=('austin','ashley','mordren','gerald')),
 14:dict(castle='vesperhold',ground=((.05,.065,.02),(.20,.20,.075)),rock=(.13,.12,.08),sky=((.62,.40,.09),(1,.66,.18),(.05,.09,.07)),sk=.85,sun=(3.4,(1,.80,.45),(.62,.78,-.40)),fog=((.80,.85,.50),.0055),key=(620,(1,.88,.70)),rim=(950,(1,.78,.35)),hill=.9,lords=('glenn','dale','kai','ollo')),
 15:dict(castle='diamondhold',ground=((.035,.075,.025),(.13,.21,.075)),rock=(.17,.20,.16),sky=((.40,.66,.60),(1,.88,.62),(.03,.20,.26)),sk=.9,sun=(3.8,(1,.90,.70),(.58,.76,-.46)),fog=((.70,.95,.82),.006),key=(480,(1,.92,.80)),rim=(1000,(.75,1,.88)),hill=.75,lords=('chase','martha','charlie','ava'))}
Q=HOUSES[HID];tint(HID,4.2 if HID==15 else 3.0)
def diamondhold():
    # ChatGPT's castle for House Diamond, a file of its own beside the other houses' castles
    sys.path.insert(0,os.path.join(HERE,'../campaign-art/house-castles'));import diamondhold as D;D.castle(3)
k=.84;dx,dy,dz=1.0,66,8.2
# the kit's plain stone bears and lions, big in this picture, give way to the carved ones
from beasts import guardian
def carved(kind,foot):
    def f(x,y,z,s=1,mat='statue'):box('stone',(x,y,z),(2.6*s,2.8*s,foot*s));guardian(kind,x*k+dx,y*k+dy,(z+foot*s)*k+dz,1.62*s*k,mat)
    return f
ns['bear'],ns['lion']=carved('bear',1.1),carved('lion',1.0);ns[Q['castle']]() if HID!=15 else diamondhold()
for q in K.M.values():q[0][:]=[(v[0]*k+dx,v[1]*k+dy,v[2]*k+dz) for v in q[0]]
LA=[((p[0]*k+dx,p[1]*k+dy,p[2]*k+dz),w*k*k,c) for p,w,c in K.LAMPS];K.LAMPS[:]=[];FIRE[:]=[]
way=lambda y:1.5+2.2*np.sin(y*.16)
def gz(x,y):
    h=2.2*(K.fbm(x*.09+3+HID,y*.09+1)-.5)*np.clip((y+2)/8,0,1);up=8.6*K.smooth(10,54,y);rim=13*Q['hill']*K.smooth(17,36,abs(x-dx))*K.smooth(8,55,y)*(.55+K.ridged(x*.07,y*.07));path=np.exp(-((x-way(y))/1.7)**2)
    return h*(1-path*.7)+up+rim-.35*path
X=np.linspace(-42,46,320);Y=np.linspace(-9,95,360);XX,YY=np.meshgrid(X,Y);Z=gz(XX,YY)
V=np.stack([XX,YY,Z],-1).reshape(-1,3);nx=len(X);F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(len(Y)-1) for i in range(nx-1)]
def noisy(lo,hi,scale,rough=.95,bump=.6,trod=None):
    def f(name):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=10;L.new(t.outputs['Object'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(*lo,1);e[1].position=.68;e[1].color=(*hi,1);L.new(n.outputs['Fac'],r.inputs[0]);out=r.outputs[0]
        if trod:
            # the trodden way up to the gate: x near 1.5 + 2.2 sin(.16 y)
            sp=N.new('ShaderNodeSeparateXYZ');L.new(t.outputs['Object'],sp.inputs[0]);M=lambda op,a,b_=None:(lambda q:([L.new(v,q.inputs[i]) if hasattr(v,'links') else setattr(q.inputs[i],'default_value',v) for i,v in enumerate((a,b_)) if v is not None],setattr(q,'operation',op),q.outputs[0])[2])(N.new('ShaderNodeMath'))
            d=M('ABSOLUTE',M('SUBTRACT',sp.outputs['X'],M('ADD',M('MULTIPLY',M('SINE',M('MULTIPLY',sp.outputs['Y'],.16)),2.2),1.5)));d=M('ADD',d,M('MULTIPLY',n.outputs['Fac'],1.4));g=N.new('ShaderNodeMapRange');g.inputs['From Min'].default_value=1.7;g.inputs['From Max'].default_value=2.7;L.new(d,g.inputs['Value']);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(g.outputs[0],x.inputs['Factor']);x.inputs[6].default_value=(*trod,1);L.new(out,x.inputs[7]);out=x.outputs[2]
        L.new(out,b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.12;L.new(n.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
    return f
EXTRA['ground']=noisy(*Q['ground'],.6,trod={0:(.42,.38,.38),10:(.44,.36,.24),13:(.16,.17,.21),14:(.26,.21,.12),15:(.30,.26,.17)}.get(HID));EXTRA['boulder']=noisy([c*.6 for c in Q['rock']],Q['rock'],1.6);K.add('ground',V.tolist(),F)
z0=lambda x,y:float(gz(np.float64(x),np.float64(y)));r=np.random.default_rng(4+HID)
def spots(n,x0,x1,y0,y1,clear=2.6):
    while n:
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);n-=1
        if abs(x-way(y))>clear:yield float(x),float(y),z0(x,y)
for x,y,z in spots(60,-11,12,3,34):s=r.uniform(.12,.55);ball('boulder',x,y,z+s*.1,s,s*.8,s*.55,9,r.uniform(0,3))
def pine(x,y,z,h,snow=True):
    lathe('beam',x,y,[(h*.035,z-.2),(h*.02,z+h*.3)],6)
    for k in range(5):t=k/5;q=z+h*(.16+.68*t);w=h*.21*(1-t*.78);lathe('needles',x,y,[(w,q),(w*.5,q+h*.12),(.02,q+h*.26)],9);snow and lathe('snow',x+.02,y,[(w*.8,q+h*.045),(w*.46,q+h*.14),(.02,q+h*.27)],9)
def deadtree(x,y,z,h,m='boulder'):
    def limb(p,d,l,w,n):
        q=p+d*l
        for t in range(4):a=p+d*l*t/4;b=p+d*l*(t+1)/4;s=d.orthogonal().normalized();u=d.cross(s);A=[tuple(a+(s*math.cos(i*1.571)+u*math.sin(i*1.571))*w*(1-.12*t)) for i in range(4)]+[tuple(b+(s*math.cos(i*1.571)+u*math.sin(i*1.571))*w*(1-.12*(t+1))) for i in range(4)];add(m,A,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)])
        if n:
            for _ in range(3 if n>1 else 2):limb(q-d*l*r.uniform(0,.4),(d*.7+Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(.0,.7)))).normalized(),l*r.uniform(.5,.75),w*.5,n-1)
    limb(Vector((x,y,z-.2)),Vector((r.uniform(-.2,.2),r.uniform(-.2,.2),1)).normalized(),h*.45,h*.035,3)
def tuft(m,x,y,z,h,n=7,w=.02):
    for _ in range(n):a=r.uniform(0,6.3);q=r.uniform(.1,.45)*h;ox,oy=r.uniform(-.12,.12,2);add(m,[(x+ox-w*math.sin(a),y+oy+w*math.cos(a),z-.03),(x+ox+w*math.sin(a),y+oy-w*math.cos(a),z-.03),(x+ox+q*math.cos(a),y+oy+q*math.sin(a),z+h*r.uniform(.6,1))],[(0,1,2),(2,1,0)])
def smoke(x,y,z,s,n=26,c=(.10,.09,.09)):
    EXTRA['smoke']=mat_plain(c,1)
    for i in range(n):t=i/n;ball('smoke',x+s*(t*2.6+r.normal(0,.25)),y,z+s*(t*3.6+r.normal(0,.18)),s*(.35+.75*t)*r.uniform(.7,1.1),None,None,12)
EXTRA['needles']=mat_plain((.03,.075,.05),.95);EXTRA['snow']=mat_plain((.86,.90,.98),.8)
if HID==0:
    for x,y,z in spots(110,-24,26,9,56,5.5):pine(x,y,z,r.uniform(3.4,7.5))
    for x,y,h in((-5.2,6.4,6.6),(6.1,5.4,7.4),(-7.6,10.5,8.0),(8.6,11,8.2)):pine(x,y,z0(x,y),h)
if HID==10:
    EXTRA['blade']=mat_plain((.15,.26,.05),.9);EXTRA['bloom']=mat_plain((.95,.78,.16),.8);EXTRA['bloomw']=mat_plain((.95,.93,.88),.8);EXTRA['leaf']=mat_plain((.09,.18,.04),.95)
    for x,y,z in spots(1500,-9,10,-1.5,17,1.9):tuft('blade',x,y,z,r.uniform(.14,.34),6)
    for x,y,z in spots(330,-9,10,0,17,1.9):q=r.uniform(.14,.32);box('blade',(x,y,z),(.012,.012,q));ball('bloom' if r.random()<.6 else 'bloomw',x,y,z+q,.045,n=6)
    for x,y,z in spots(46,-24,26,11,52,6):
        h=r.uniform(3.6,6);lathe('beam',x,y,[(.22,z-.2),(.13,z+h*.5)],7)
        for _ in range(9):a=r.uniform(0,6.3);q=r.uniform(0,.24)*h;ball('leaf',x+q*math.cos(a),y+q*math.sin(a),z+h*r.uniform(.5,.92),h*r.uniform(.13,.21),n=9)
if HID in(11,12):
    EXTRA['lava']=mat_plain((1,.20,.015),.6,0,3.5)
    for _ in range(26 if HID==12 else 12):
        x,y=r.uniform(-8,9),r.uniform(3,26);a=r.uniform(-.6,.6)+PI/2*(r.random()<.35)
        if abs(x-way(y))<2.6:continue
        for j in range(12):
            b=a+r.uniform(-.55,.55);x1,y1=x+.42*math.cos(b),y+.42*math.sin(b);w=.05*math.sin(PI*(j+.5)/12)+.012;nxx,nyy=-math.sin(b)*w,math.cos(b)*w;add('lava',[(x-nxx,y-nyy,z0(x,y)+.03),(x1-nxx,y1-nyy,z0(x1,y1)+.03),(x1+nxx,y1+nyy,z0(x1,y1)+.03),(x+nxx,y+nyy,z0(x,y)+.03)],[(0,1,2,3)]);x,y=x1,y1
if HID==12:
    EXTRA['bark']=mat_plain((.045,.038,.04),.95)
    for x,y,z in spots(34,-20,22,6,46,4.5):deadtree(x,y,z,r.uniform(3,6.5),'bark')
    for x,y,h in((-5.4,6.6,7.5),(6.4,7.2,8.2)):deadtree(x,y,z0(x,y),h,'bark')
    EXTRA['ash']=mat_plain((.55,.50,.48),1);EXTRA['spark']=mat_plain((1,.40,.08),.6,0,9)
    for _ in range(420):x,y,z=r.uniform(-7,8),r.uniform(-4,20),r.uniform(.2,11);ball('spark' if r.random()<.22 else 'ash',x,y,z,r.uniform(.008,.03),n=4)
if HID==13:
    EXTRA['shard']=mat_plain((.16,.50,1),.12,0,1.5,0,0)
    for x,y,z in spots(30,-12,13,4.5,32,3.2):
        b=r.uniform(.5,1.7)
        for _ in range(r.integers(3,7)):a=r.uniform(0,6.3);t=r.uniform(.0,.5);h=b*r.uniform(.4,1);w=h*.13;px,py=x+t*.5*math.cos(a),y+t*.5*math.sin(a);n=6;lo=[(px+w*math.cos(i*PI/3),py+w*math.sin(i*PI/3),z-.1) for i in range(n)];tx,ty=px+t*h*.8*math.cos(a),py+t*h*.8*math.sin(a);mi=[(px+(tx-px)*.75+w*1.1*math.cos(i*PI/3),py+(ty-py)*.75+w*1.1*math.sin(i*PI/3),z+h*.75) for i in range(n)];add('shard',lo+mi+[(tx,ty,z+h)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)])
    for x,y in((-4.4,6),(6.0,8),(-6,13)):light('POINT',(x,y,z0(x,y)+1.2),150,(.25,.6,1),.5)
if HID==14:
    # the volcano behind the arena, and rough grass before it
    EXTRA['cone']=noisy((.035,.035,.03),(.11,.10,.07),.16);EXTRA['lava']=mat_plain((1,.20,.015),.6,0,3.2);cx,cy=-25,150;n=72;R=[(74,2),(52,15),(34,31),(20,48),(12,62),(9.5,64),(7,60)];VV=[]
    for q,z in R:
        for i in range(n):a=2*PI*i/n;w=1+.13*(K.fbm(math.cos(a)*3+5,math.sin(a)*3+z*.04)-.5)*2;VV.append((cx+q*w*math.cos(a),cy+q*w*math.sin(a),z))
    add('cone',VV,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(R)-1) for i in range(n)]);yard([(cx+8*math.cos(2*PI*i/24),cy+8*math.sin(2*PI*i/24)) for i in range(24)],61.5,'lava')
    for a0 in(-1.75,-1.35,-1.05):
        for j in range(26):
            t=j/26;q=11+t*30;z=63-t*32;a=a0+.05*math.sin(j*.9);w=.9*(1-t*.8);p=lambda q,a,z,s:(cx+(q+.8)*math.cos(a)+s,cy+(q+.8)*math.sin(a)-1.2,z+.6);q2=11+(j+1)/26*30;z2=63-(j+1)/26*32;a2=a0+.05*math.sin((j+1)*.9);add('lava',[p(q,a,z,-w),p(q,a,z,w),p(q2,a2,z2,w),p(q2,a2,z2,-w)],[(0,1,2,3)])
    smoke(cx,cy-2,66,9);light('POINT',(cx,cy-12,72),9000,(1,.35,.08),6)
    EXTRA['blade']=mat_plain((.20,.21,.06),.95);EXTRA['bark']=mat_plain((.10,.085,.045),.95)
    for x,y,z in spots(1300,-9,10,-1.5,18,1.9):tuft('blade',x,y,z,r.uniform(.2,.55),6)
    for x,y,z in spots(24,-20,22,9,46,5):deadtree(x,y,z,r.uniform(3,6),'bark')
if HID==15:
    # a marsh in the morning: pools with lilies, reeds and cattails, willows, and cut diamonds that grow out of the water
    from beasts import gem
    EXTRA['pool']=mat_plain((.02,.13,.10),.03,.3);EXTRA['lily']=mat_plain((.07,.25,.06),.6);EXTRA['blade']=mat_plain((.13,.22,.05),.9);EXTRA['cat']=mat_plain((.17,.08,.03),.95);EXTRA['petal']=mat_plain((.94,.98,.95),.6);EXTRA['willow']=mat_plain((.10,.19,.05),.95);EXTRA['bark']=mat_plain((.09,.075,.05),.95)
    for cx_,cy_,a_,b_ in((-5.2,4.6,3.0,2.3),(6.0,5.8,2.6,2.8),(-7.6,11.5,3.4,3.6),(8.6,13.5,3.2,3.6),(-4.6,.6,1.7,1.3),(5.2,.7,1.7,1.5)):
        P_=[(cx_+a_*(1+.14*math.sin(3*t+cx_))*math.cos(t),cy_+b_*(1+.12*math.cos(4*t+cy_))*math.sin(t)) for t in np.linspace(0,2*PI,33)[:-1]];zz=sorted(z0(*p) for p in P_)[5]+.02;add('pool',[(x,y,zz) for x,y in P_],[tuple(range(32))])
        for _ in range(16):
            t,q=r.uniform(0,6.3),r.uniform(.1,.85)**.5;x,y,c=cx_+q*a_*math.cos(t),cy_+q*b_*math.sin(t),r.uniform(.13,.30);lathe('lily',x,y,[(c,zz+.02),(.001,zz+.025)],9);r.random()<.4 and [ball('petal',x+.06*math.cos(u),y+.06*math.sin(u),zz+.09,.045,.045,.08,n=5) for u in np.linspace(0,5.2,5)]
        for _ in range(46):
            t=r.uniform(0,6.3);x,y,h_=cx_+a_*r.uniform(.94,1.2)*math.cos(t),cy_+b_*r.uniform(.94,1.2)*math.sin(t),r.uniform(.6,1.5)
            if abs(x-way(y))<1.9 or y<-.4:continue
            tuft('blade',x,y,max(zz,z0(x,y))-.05,h_,5,.03);r.random()<.6 and (lathe('blade',x,y,[(.016,zz),(.013,zz+h_*1.05)],4),lathe('cat',x,y,[(.012,zz+h_*.95),(.05,zz+h_),(.05,zz+h_*1.25),(.012,zz+h_*1.3)],6))
        for _ in range(3):
            t=r.uniform(0,6.3);x,y,q=cx_+.55*a_*math.cos(t),cy_+.55*b_*math.sin(t),r.uniform(.22,.5)*(1 if cy_>2 else .6);gem(x,y,zz+q*.75,q);light('POINT',(x,y-.5,zz+q),26*q,(.55,1,.80),.2)
    for x,y,z in spots(900,-9,10,-1.5,18,1.9):tuft('blade',x,y,z,r.uniform(.12,.34),6)
    for x,y,z in spots(26,-24,26,12,50,6.5):
        h=r.uniform(4,7);lathe('bark',x,y,[(.26,z-.2),(.16,z+h*.55)],7)
        for _ in range(8):a=r.uniform(0,6.3);q=r.uniform(.05,.25)*h;ball('willow',x+q*math.cos(a),y+q*math.sin(a),z+h*r.uniform(.6,.9),h*r.uniform(.12,.18),n=9)
        for _ in range(60):a=r.uniform(0,6.3);q=r.uniform(.12,.38)*h;x_,y_=x+q*math.cos(a),y+q*math.sin(a);zt=z+h*r.uniform(.6,.85);add('willow',[(x_-.05,y_,zt),(x_+.05,y_,zt),(x_+.03,y_,zt-h*r.uniform(.25,.5))],[(0,1,2)])
# banners and fires along the way
for x,y in((-3.3,7.5),(4.0,9),(-4.6,16),(6.2,19)):
    z=z0(x,y)-.1;lathe('timber',x,y,[(.13,z),(.10,z+7.2)],8);box('timber',(x,y,z+6.8),(2.3,.14,.14));bigbanner(HID,x,y-.20,z+6.85,1.9,3.6)
    s=1.5 if x<0 else (-1.5 if y>10 else -2.35);lathe('iron',x+s,y-.6,[(.3,z),(.07,z+.2),(.06,z+1.3),(.34,z+1.6),(.38,z+1.8)],10);flames(x+s,y-.6,z+1.7,.5);light('POINT',(x+s,y-.8,z+2.4),160,(1,.48,.16),.3)
K.build(0)
A,B,C_,D=Q['lords'];PL=[(A,.05,-1.6,6,1.15),(B,1.65,1.5,-14,1),(C_,-1.55,.35,18,1),(D,-.95,3.6,8,1)]
if HID==15:PL=[(A,.05,-1.6,6,1.15),(B,-1.86,1.2,16,1),(C_,-.86,-.45,12,1.05),(D,1.55,.9,-22,1.05)]
for n,x,y,a,s_ in PL:fig(n,x,y,z0(x,y)+(.05 if y>3 else 0),a,s_)
for p,w,c in LA:light('POINT',p,w*3,c,.6)
sk=Q['sky'];s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;b=N['Background'];t=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(t.outputs['Generated'],sp.inputs[0]);r_=N.new('ShaderNodeValToRGB');e=r_.color_ramp.elements;e[0].position=0;e[0].color=(*sk[1],1);e[1].position=.62;e[1].color=(*sk[2],1);q=e.new(.20);q.color=(*sk[0],1)
n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.4;n.inputs['Detail'].default_value=9;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.6);L.new(t.outputs['Generated'],mp.inputs['Vector']);L.new(mp.outputs[0],n.inputs['Vector']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;L.new(n.outputs['Fac'],a.inputs[0]);su=N.new('ShaderNodeMath');su.operation='SUBTRACT';L.new(sp.outputs['Z'],su.inputs[0]);su.inputs[1].default_value=.25;L.new(su.outputs[0],a.inputs[2]);L.new(a.outputs[0],r_.inputs[0]);L.new(r_.outputs[0],b.inputs[0]);b.inputs[1].default_value=Q['sk']
light('SUN',(0,0,0),Q['sun'][0],Q['sun'][1],.03,Q['sun'][2]);light('AREA',(-3.5,-8,5.5),Q['key'][0]*1.35,Q['key'][1],2.5,(0,0,1.4));light('SPOT',(5,5,6.5),Q['rim'][0],Q['rim'][1],.4,(0,-1,1.6),50)
fog((-42,12,-3),(46,90,30),Q['fog'][1]*.35,Q['fog'][0],.3)
shoot(OUT,(-.1,-9.6,2.15),(.25,6,3.35),47,W=1000,Hh=1720,spp=SPP,expo=.62,look='AgX - Punchy',pct=PCT)
from bpy_extras.object_utils import world_to_camera_view as wc
import json
at=lambda p:[round(q,4) for q in(lambda v:(v.x,1-v.y))(wc(s,s.camera,Vector(p)))]
json.dump(dict(lords=[at((x,y,z0(x,y)))+at((x,y,z0(x,y)+1.95*s_)) for n,x,y,a,s_ in PL],fires=[at((x,y,z+.45*q)) for x,y,z,q in FIRE]),open(OUT.replace('.png','.json'),'w'));print('DONE',OUT)

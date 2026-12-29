"""Wolf: a weathered ship's prow throne, fire pit, woven shields and reclining wolves."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
def lighting():
    world((.07,.045,.035),.65);light('AREA',(0,-5,4),350,(1,.82,.62),4,(0,4,1.8))
    light('AREA',(-4,3,4),280,(1,.52,.24),3,(0,3,1.5));light('AREA',(4,5,5),360,(.50,.70,1),2,(0,3,1.7))
    light('SPOT',(0,1,7.3),540,(1,.74,.42),.6,(0,4,1.6),50)
def wolf(s,x,y,k):
    # narrow muzzle, pointed ear outlines, shoulder haunches and front paws on the ground
    def B(mat,xx,yy,z,a,b,c,n=14):ball(mat,x+s*xx*k,y+yy*k,z*k,a*k,b*k,c*k,n,rot=s*.15)
    B('wolffur',.45,.13,.35,.64,.33,.30)
    B('wolffur',.04,-.12,.38,.37,.31,.38)
    B('wolfgray',-.25,-.42,.43,.28,.34,.27)
    B('wolfgray',-.30,-.64,.35,.18,.30,.15)
    B('black',-.30,-.88,.36,.12,.10,.075)
    B('wolfgray',.94,.31,.27,.37,.24,.25)
    for q in(-.13,.15):
        B('wolfgray',q,-.55,.11,.12,.46,.085)
        # upright triangular ears
        xx=x+s*(-.28+q)*k;yy=y-.30*k
        shard('wolffur',xx,yy,.63*k,.34*k,.12*k,s*q*.35*k,.025*k,4)
        B('gold',-.26+q,-.58,.48,.035,.052,.035)
    for j in range(5):
        B('wolffur',1.05+j*.13,.14-j*.11,.17,.25-j*.025,.12,.12)
def room(t):
    tint(8,2.5);H.STYLE['wood']=(.32,.19,.09);H.STYLE['timber']=(.12,.068,.033);H.STYLE['stone']=(.22,.19,.16)
    EXTRA['tile']=mat_tile((.16,.105,.058),(.085,.05,.029),.75,.53);EXTRA['pelt']=mat_plain((.31,.27,.22),.92)
    EXTRA['wolffur']=mat_plain((.105,.095,.083),.92);EXTRA['wolfgray']=mat_plain((.26,.24,.22),.92)
    # Dark weathered oak, with elongated grain rather than flat yellow timber.
    def oak(name,c1,c2):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;bs=N['Principled BSDF'];bs.inputs['Roughness'].default_value=.77
        uv=N.new('ShaderNodeTexCoord');scale=N.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value=(3.8,3.8,.48);noise=N.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=3.4;noise.inputs['Detail'].default_value=2.6
        L.new(uv.outputs['Object'],scale.inputs[0]);L.new(scale.outputs[0],noise.inputs['Vector']);ramp=N.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(*c1,1);ramp.color_ramp.elements[1].color=(*c2,1);L.new(noise.outputs['Fac'],ramp.inputs[0]);L.new(ramp.outputs[0],bs.inputs['Base Color'])
        bump=N.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.21;bump.inputs['Distance'].default_value=.035;L.new(noise.outputs['Fac'],bump.inputs['Height']);L.new(bump.outputs[0],bs.inputs['Normal']);return m
    EXTRA['wood']=lambda name:oak(name,(.045,.021,.008),(.27,.13,.055));EXTRA['timber']=lambda name:oak(name,(.023,.012,.005),(.13,.054,.018))
    r=np.random.default_rng(81);W=[3.65,4.8,5.65][t-1];height=[4.4,5.8,7.4][t-1]
    yard(rect(W,10,0,0),0,'tile')
    for s in(-1,1):
        for j,y in enumerate(np.linspace(-5,7,16+t*3)):box('wood',(s*W,y,0),(.27,.74,height*.66))
        for y in np.linspace(-4,6.7,t+3):
            beam('timber',(s*(W-.12),y,0),(s*(W-.12),y,height*.66),.42)
            beam('timber',(s*(W-.12),y,height*.65),(0,y,height),.48)
            if t>=2:beam('trim',(s*(W-.13),y,height*.66),(s*(W-1.05),y,height*.78),.22)
        for y in [-2,1.0,4.1][:t]:
            # Benches and iron-rimmed round shields mounted on side beams.
            box('wood',(s*(W-.68),y,.39),(1.0,2.0,.18))
            for dy in(-.65,.65):box('timber',(s*(W-.68),y+dy,0),(.20,.20,.39))
            a=(s*(W-.29),y,2.3);ball('iron',*a,.10,.62,.62)
            ball('wood',s*(W-.42),y,2.3,.12,.53,.53)
            ball('silver',s*(W-.55),y,2.3,.16,.17,.17)
            light('POINT',(s*(W-.48),y,3),36,(1,.44,.16),.24)
        for a in np.linspace(0,1,5):
            x=s*W*(1-a);z=height*.66+(height-height*.66)*a
            if a<1:beam('wood',(x,-7,z),(x,7.8,z),.22)
        # plank roof panels, separate beams above the open passage
        add('timber',[(s*W,-7,height*.66),(s*W,8,height*.66),(0,8,height),(0,-7,height)],[(0,1,2,3)])
    # Continuous overlapping underlay behind the ridge closes the triangular cracks
    # between the two inclined board fields. The carved ridge stays visible inside.
    for side in (-1,1):
        add('timber',[(side*(W+.08),-7.20,height*.66-.06),(side*(W+.08),8.15,height*.66-.06),(-side*.14,8.15,height-.035),(-side*.14,-7.20,height-.035)],[(0,1,2,3)])
    beam('timber',(0,-7.20,height-.12),(0,8.15,height-.12),.34,.35)
    for x in np.linspace(-W,W,21):box('wood',(x,7.6,0),(.55,.32,height*.82))
    # Join the back planks all the way to the roof ridge.
    add('wood',[(-W,7.60,height*.65),(W,7.60,height*.65),(0,7.60,height+.06)],[(0,1,2)])
    # keel-style gable, layered crossbeams and a carved ship prow behind the seat
    beam('trim',(-W,7.1,height*.65),(0,7.1,height),.28)
    beam('trim',(W,7.1,height*.65),(0,7.1,height),.28)
    beam('timber',(-W,7.2,height*.64),(W,7.2,height*.64),.38)
    banner_safe(8,0,7.2,height*.79,1.4+t*.4,1.35+t*.38)
    if t>1:
        for s in(-1,1):banner_safe(8,2.75*s,7.15,height*.66,1.3,1.75)
    plinth();seat('wood','pelt',False)
    # The ascending ship bow: sloping overlapping boards and raised carved keel.
    top=[2.85,3.72,4.82][t-1]
    for side in(-1,1):
        for j in range(6+t):
            u=j/(5+t);z=.65+u*(top-.65);q=.88*(1-u)**.6+.10
            beam('wood',(side*q,4.25,z),(0,4.95+u*.34,z+.10),.28,.22)
        beam('iron',(side*.94,4.14,.54),(side*.65,4.62,1.70),.13)
        # Carved shoulder posts with small bronze eyes.
        horn('wood',side*.76,4.58,1.1,side*.40,.3,1.25,.23)
        ball('gold',side*.83,4.36,1.38,.10)
    for j in range(12):
        u=j/11;z=.50+(top-.50)*u;v=min(1,u+.11);z2=.5+(top-.5)*v
        beam('trim',(0,4.80+.43*math.sin(u*2.0),z),(0,4.80+.43*math.sin(v*2.0),z2),.22)
    horn('wood',0,5.17,top-.4,0,-.75,.90,.38,.66)
    horn('gold',0,5.05,top+.24,0,-.35,.32,.13,.72)
    # The ship bow's rising carved animal head is readable against the banner,
    # with a projecting muzzle and split tusks made of dark oak over bronze bands.
    ball('wood',0,4.60,top+.48,.34,.40,.28,12)
    ball('wood',0,4.28,top+.40,.23,.29,.17,12)
    for s in (-1,1):
        ball('gold',s*.27,4.39,top+.53,.055,.07,.055)
        horn('iron',s*.18,4.15,top+.37,s*.10,-.12,.19,.07)
        if t>1:horn('wood',s*.22,4.73,top+.58,s*.21,.11,.32+.10*t,.13)
    if t==3:
        # Bronze rowlock rings and old shields of conquered crews along the rear of the hall.
        for s in (-1,1):
            for k in range(3):
                x=s*(2.4+.68*k);z=3.25+.16*k
                ball('iron',x,7.19,z,.39,.10,.39);ball('cloth' if k%2==0 else 'wood',x,7.10,z,.31,.08,.31);ball('gold',x,7.0,z,.105,.09,.105)

    ball('pelt',0,4.0,.82,.64,.53,.13)
    for s in(-1,1):
        # Pelt fringes trail outward under guard posts, two wolves asleep beside the king.
        P=[(s*.76,3.53,.42),(s*1.30,3.31,.42),(s*1.65,3.7,.42),(s*1.31,4.31,.42),(s*.8,4.58,.42)]
        yard([(x,y) for x,y,z in P],.43,'pelt')
        for n in range(6):ball('pelt',s*(1.27+.10*n),3.45+.11*n,.405,.18,.15,.08)
        wolf(s,s*1.80,3.03,.67+.06*t)
    # Hearth low in front, so it does not obscure the ruler's body, with split logs and firewood baskets.
    rr=.64+.10*t;y=.72
    for j in range(12):
        a=j*2*PI/12;box('stone',(math.cos(a)*rr,y+math.sin(a)*rr,0),(.29,.40,.19),a)
    for j in range(5):box('wood',(0,y,.10+j*.035),(rr*1.25,.17,.14),j*PI/5)
    flames(0,y,.27,.32+.07*t);light('POINT',(0,y,.86),140+65*t,(1,.36,.09),.6)
if __name__=='__main__':main(8,room,lighting)

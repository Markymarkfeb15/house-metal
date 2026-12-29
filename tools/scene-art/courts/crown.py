"""Crown: chalk-white open rotunda with a vast suspended crown and a gilded dais."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
def lighting():
    world((.055,.19,.42),.62)
    # Camera-facing sky has a natural blue horizon-to-zenith gradient; illuminate the
    # room separately to preserve white stone and the heraldic palette.
    w=bpy.context.scene.world;N=w.node_tree.nodes;L=w.node_tree.links;b=N['Background'];out=N['World Output']
    ray=N.new('ShaderNodeLightPath');coord=N.new('ShaderNodeTexCoord');sep=N.new('ShaderNodeSeparateXYZ');L.new(coord.outputs['Normal'],sep.inputs[0])
    mapr=N.new('ShaderNodeMapRange');mapr.inputs['From Min'].default_value=-.48;mapr.inputs['From Max'].default_value=.26;L.new(sep.outputs['Z'],mapr.inputs[0])
    col=N.new('ShaderNodeValToRGB');col.color_ramp.elements[0].color=(.045,.12,.30,1);col.color_ramp.elements[1].color=(.38,.57,.82,1);L.new(mapr.outputs[0],col.inputs[0])
    sky=N.new('ShaderNodeBackground');sky.inputs['Strength'].default_value=.85;L.new(col.outputs[0],sky.inputs[0]);mix=N.new('ShaderNodeMixShader');L.new(ray.outputs['Is Camera Ray'],mix.inputs[0]);L.new(b.outputs[0],mix.inputs[1]);L.new(sky.outputs[0],mix.inputs[2]);L.new(mix.outputs[0],out.inputs[0])
    light('SUN',(-6,-4,9),1.15,(1,.88,.67),.12,(0,3,1))
    light('AREA',(0,-5,6),320,(1,.93,.82),5,(0,4,2.0))
    light('AREA',(4,6,6),220,(.62,.76,1),4,(0,3,2))
def room(t):
    tint(9,2.5);H.STYLE['stone']=(.78,.79,.81);H.STYLE['trim']=(.90,.87,.76)
    EXTRA['tile']=mat_tile((.56,.61,.67),(.30,.36,.44),.85,.30)
    def marble(name):
        m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.31
        t=N.new('ShaderNodeTexCoord');wave=N.new('ShaderNodeTexWave');wave.wave_type='BANDS';wave.bands_direction='DIAGONAL';wave.inputs['Scale'].default_value=.90;wave.inputs['Distortion'].default_value=8.5;wave.inputs['Detail'].default_value=3
        L.new(t.outputs['Object'],wave.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.12;r.color_ramp.elements[0].color=(.62,.65,.69,1);r.color_ramp.elements[1].position=.25;r.color_ramp.elements[1].color=(.80,.82,.84,1);L.new(wave.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
        return m
    EXTRA['marble']=marble;EXTRA['gold']=mat_plain((.65,.30,.025),.25,.75);EXTRA['blue']=mat_plain((.045,.16,.43),.18,.45)
    EXTRA['ruby']=mat_plain((.55,.03,.025),.18,.35);EXTRA['ivory']=mat_plain((.94,.91,.81),.26)
    rr=[4.15,5.1,6.15][t-1];height=[3.8,5.2,6.8][t-1];center=2.6
    slab(poly(80,rr+.55,rr+.55,0,center),-.14,0,'tile')
    # The lower portrait frame includes a paved approach outside the rotunda.
    slab(rect(3.2,5.5,0,-3.5),-.16,-.02,'tile')
    # Inlaid radiating floor tracery.
    for r in (1.45,2.25,rr-.52):band('gold',0,center,r,.012,.025,.035)
    for a in np.linspace(0,2*PI,12,endpoint=False):
        beam('trim',(1.45*math.cos(a),center+1.45*math.sin(a),.025),((rr-.57)*math.cos(a),center+(rr-.57)*math.sin(a),.025),.022)
    num=[8,12,16][t-1]
    for j in range(num):
        a=(j+.5)*2*PI/num;x=rr*math.cos(a);y=center+rr*math.sin(a)
        # Leave the near opening completely clear: the player approaches the dais.
        if y<-.6 and abs(x)<3.5:continue
        lathe('marble',x,y,[(.48,0),(.40,.15),(.31,.28),(.24,height-.48),(.33,height-.35),(.48,height-.20),(.48,height)],22)
        lathe('gold',x,y,[(.33,.25),(.33,.30)],22,False)
        if t>1:
            lathe('gold',x,y,[(.34,height-.42),(.34,height-.35)],22,False)
            for k in range(10):
                q=k*2*PI/10;lathe('ivory',x+.245*math.cos(q),y+.245*math.sin(q),[(.035,.36),(.035,height-.54)],6)
            for k in range(4):
                q=PI*k/2;ball('gold',x+.28*math.cos(q),y+.28*math.sin(q),height-.35,.10)

    # A broad annular cornice, open to the sky. The crown hangs from radial flying stays.
    for a,h,w in [(height-.05,.27,.66),(height+.22,.13,.82),(height+.37,.30,.55)]:
        band('marble',0,center,rr,a,h,w,n=100)
    if t>1:
        band('gold',0,center,rr,height+.51,.055,.60,n=100)
        # The larger rotunda has a continuous frieze of gilded rosettes and a second,
        # open gallery above it. The low tier is merely a ring of columns.
        for j in range(num*3):
            a=j*2*PI/(num*3);x=(rr-.38)*math.cos(a);y=center+(rr-.38)*math.sin(a)
            ball('gold',x,y,height+.09,.08,.08,.11)
        if t==3:
            band('marble',0,center,rr-.04,height+.74,.18,.50,n=100)
            for j in range(num):
                a=j*2*PI/num;x=rr*math.cos(a);y=center+rr*math.sin(a)
                lathe('marble',x,y,[(.17,height+.51),(.11,height+.69),(.15,height+.91)],14)

        for j in range(num):
            a=j*2*PI/num;x=rr*math.cos(a);y=center+rr*math.sin(a)
            if y<-.6 and abs(x)<3.5:continue
            ball('gold',x,y,height+.69,.13,.13,.17)
    # Crown-shaped hanging canopy; still iconic at humble tier, rising with the room.
    cr=[1.14,1.65,2.16][t-1];cz=[2.55,2.96,3.15][t-1]
    cy=3.82
    for z,w,h in [(cz,.22,.15),(cz+.18,.17,.10),(cz+.32,.20,.12)]:
        band('gold',0,cy,cr,z,h,w)
    N=[6,8,10][t-1]
    for j in range(N):
        a=2*PI*j/N;ox=math.cos(a);oy=math.sin(a);tx=-oy;ty=ox
        p=(cr*ox,cy+cr*oy,cz+.40)
        # Three-dimensional fleur points, not a flat silhouette.
        P=[(p[0]+tx*u+ox*v,p[1]+ty*u+oy*v,p[2]+z) for v in(-.09,.09) for u,z in ((-.37*cr,0),(-.16*cr,.30*cr),(0,.54*cr),(.16*cr,.30*cr),(.37*cr,0))]
        add('gold',P,[(0,1,2,3,4),(9,8,7,6,5)]+[(k,(k+1)%5,(k+1)%5+5,k+5) for k in range(5)])
        ball('ruby' if j%2 else 'blue',p[0]+ox*.12,p[1]+oy*.12,cz+.25,.13+.03*t,.13+.03*t,.15+.03*t)
        ball('gold',p[0],p[1],cz+.42+.54*cr,.10+.02*t)
    for j in range(4):
        a=PI/4+j*PI/2;beam('iron',(cr*math.cos(a),cy+cr*math.sin(a),cz+.27),(rr*math.cos(a),center+rr*math.sin(a),height+.32),.032)
    # low central throne on the steps, airy white draped royal court.
    plinth();seat('ivory','cloth',True)
    for s in (-1,1):
        # Shaped curling gilded arm supports, jewel eyes, and a relief finial above each post.
        ball('gold',s*.78,3.53,1.10,.24,.21,.21)
        ball('ivory',s*.78,3.34,1.10,.16,.20,.14)
        ball('blue',s*.68,3.29,1.16,.04,.045,.04);ball('blue',s*.88,3.29,1.16,.04,.045,.04)
        horn('gold',s*.74,4.54,2.0,s*.28,.04,.45,.13)
    # Fine royal seat back: central gilded crown relief above the ruler's head.
    box('gold',(0,4.33,2.15),(.60,.065,.10))
    for k in [-1,0,1]:shard('gold',k*.18,4.29,2.24,.24 if k==0 else .18,.11,0,0,4)

    for s in(-1,1):
        lathe('gold',s*.68,4.52,[(.10,.65),(.075,1.62),(.11,2.23),(.03,2.43)],12)
        ball('blue',s*.68,4.52,2.43,.12)
        x=s*(2.85+.05*t)
        lathe('marble',x,4.85,[(.32,0),(.24,.26),(.14,.70),(.22,.84),(.34,.95)],24)
        lathe('gold',x,4.85,[(.36,.95),(.33,1.11),(.18,1.29)],24)
        flames(x,4.85,1.26,.21);light('POINT',(x,4.85,1.65),40,(1,.56,.20),.25)
        # House banners on discreet back posts, not walls that would close the open sky.
        x=s*(2.75+.25*t);beam('gold',(x,6.25,0),(x,6.25,height-.12),.085)
        banner_safe(9,x,6.25,height-.28,.92+.17*t,1.15+.28*t)
if __name__=='__main__':main(9,room,lighting)

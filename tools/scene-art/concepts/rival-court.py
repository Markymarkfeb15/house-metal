import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from scene_kit import *
PCT=int(sys.argv[1]);SPP=int(sys.argv[2]);tint(3,2.2)
EXTRA['tile']=mat_tile((.30,.40,.46),(.20,.29,.36),1.1,.06);EXTRA['frost']=mat_plain((.80,.90,.97),.45);EXTRA['icy']=mat_plain((.50,.78,.90),.08,0,0,0,.55);EXTRA['icelit']=mat_plain((.30,.72,.95),.2,0,1.6);EXTRA['fur']=mat_plain((.62,.58,.52),1)
H.STYLE['stone']=(.50,.62,.74);H.STYLE['trim']=(.72,.86,.98);r=np.random.default_rng(2);W=4.6
yard(rect(W+1,14,0,0),0,'tile');box('stone',(0,8.5,0),(2*W+2,1,13));box('cloth',(0,-2,0),(1.8,14,.04))
for s in(-1,1):
    box('stone',(s*(W+.4),0,0),(.8,22,12));box('silver',(s*.92,-2,0),(.1,14,.06))
    for y in(-6,-2,2,6):
        x=s*3.7
        # pillars grown out of ice
        for k in range(7):
            a=r.uniform(0,6.3);d=0 if k==0 else r.uniform(.25,.5);h=9.5 if k==0 else r.uniform(1.0,5.2);q=.46 if k==0 else r.uniform(.16,.28);lathe('icy' if k%2 else 'icelit' if k==4 else 'frost' if k==0 else 'icy',x+d*math.cos(a),y+d*math.sin(a),[(q*1.15,0),(q,h*.75),(.02,h)] if k else [(.62,0),(.42,1),(.38,7.8),(.62,9.6)],6)
    for y in(-4,0,4):
        add('pane',[(s*(W-.02),y-.55,3.2),(s*(W-.02),y+.55,3.2),(s*(W-.02),y+.55,7),(s*(W-.02),y,8),(s*(W-.02),y-.55,7)],[(0,1,2,3,4)]);[box('trim',(s*(W-.05),y+q,3.1),(.18,.1,4.6)) for q in(-.55,0,.55)]
# icicles from the roof
yard(rect(W+1,14,0,0),11.5,'timber')
for k in range(150):x,y=r.uniform(-W,W),r.uniform(-6,8);h=r.uniform(.5,2.6);lathe('icy',x,y,[(.02,11.5-h),(r.uniform(.06,.16),11.5)],6)
for k in range(3):slab(rect(3.1-.4*k,2.2-.3*k,0,5.4),.24*k,.24*k+.24,'trim')
z=.72;ty=5.9
# throne: a fan of ice blades round a fur seat
for k in range(11):
    t=(k-5)/5;a=t*1.05;h=5.4-1.9*abs(t);lathe('icy' if k%2 else 'icelit' if k in(4,6) else 'frost',math.sin(a)*1.15,ty+.75+.15*abs(t),[(.26,z),(.24,z+h*.6),(.01,z+h)],5)
for k in range(11):
    t=(k-5)/5;x0=math.sin(t*1.05);h=5.6-1.6*abs(t);V=[(x0*.9,ty+.62,z+.8),(x0*.9+.16,ty+.55,z+1.4),(x0*2.3,ty+.75,z+h),(x0*.9-.16,ty+.55,z+1.4)];add('icy' if k%2 else 'frost',V,[(0,1,2,3),(3,2,1,0)])
box('frost',(0,ty,z),(1.5,1.3,.62));box('fur',(0,ty-.1,z+.6),(1.35,1.25,.14))
for s in(-1,1):box('frost',(s*.82,ty,z),(.3,1.3,1.15));ball('icelit',s*.82,ty-.62,z+1.2,.16);ball('fur',s*.35,ty-.75,z+.45,.32,.16,.42)
for s in(-1,1):lathe('silver',s*3.0,5.6,[(.4,0),(.08,.25),(.07,1.3),(.45,1.6),(.5,1.8)],10);[ball('icelit',s*3.0+.18*math.cos(k*1.3),5.6+.18*math.sin(k*1.3),2.0+.1*(k%2),.13,.13,.3,6) for k in range(5)];light('POINT',(s*2.9,5.2,2.6),90,(.45,.80,1),.25)
bigbanner(3,0,7.9,10.4,2.9,3.4,crestk=.8)
for s in(-1,1):bigbanner(3,s*2.75,7.9,9.6,1.5,3.6,crestk=.8)
K.build(0)
fig('halvard-sit',0,ty-1.05,z,0,1.32);fig('sigrid',-1.75,1.6,.0,26,1.12);fig('sten',1.8,1.5,0,-26,1.12)
for y in(-4,0,4):light('AREA',(-W+.2,y,5.4),520,(.62,.82,1),1.3,(2,y-.5,.5))
light('SPOT',(0,-2,10.8),2100,(.86,.94,1),.35,(0,5.0,1.9),30);light('AREA',(1.5,-9,5),240,(1,.90,.82),3,(0,3,1.6));light('AREA',(0,7.6,3),160,(.3,.75,1),2,(0,2,3))
world((.03,.05,.09),1);fog((-4.6,-11,.02),(4.6,8,11.4),.004,(.8,.92,1))
shoot(C+'rival.png',(0,-9.2,2.9),(0,2.5,3.05),47,spp=SPP,expo=.5,pct=PCT)

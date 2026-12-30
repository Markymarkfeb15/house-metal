"""Frost: the ruler's seat grows from three blades into a glacial cathedral."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
def lighting():
    world((.13,.22,.35),.65)
    light('AREA',(0,-5,5),650,(.77,.89,1),4,(0,4,2.1))
    light('AREA',(-4,2,4.5),440,(.35,.65,1),3,(0,3,2.1))
    light('AREA',(4,2,4.5),250,(.62,.82,1),2.5,(0,4,2.3))
    light('SPOT',(0,2,8),1100,(.55,.82,1),.6,(0,4,1.4),42)
def room(t):
    tint(3,2);r=np.random.default_rng(32)
    H.STYLE['stone']=(.29,.38,.48);H.STYLE['trim']=(.64,.82,.96)
    EXTRA['tile']=mat_tile((.32,.44,.53),(.22,.34,.43),.9,.28)
    EXTRA['ice']=mat_plain((.26,.58,.79),.14,.18,0,0,0)
    EXTRA['snowice']=mat_plain((.57,.78,.93),.26,.08)
    EXTRA['litice']=mat_plain((.12,.53,.91),.20,.05,.65)
    EXTRA['fur']=mat_plain((.60,.64,.68),.92)
    W=[3.65,4.5,5.25][t-1];ceil=[5.4,7.2,9.4][t-1]
    yard(rect(W,10,0,1),0,'tile')
    for s in(-1,1):
        box('stone',(s*(W+.3),1,0),(.6,18,ceil))
        for j,y in enumerate(np.linspace(-1,7,t+2)):
            x=s*(W-.46)
            lathe('snowice',x,y,[(.48,0),(.32,.40),(.26,ceil*.85),(.42,ceil)],6)
            for k in range(t+2):
                a=r.uniform(0,2*PI);q=r.uniform(.20,.58);shard('ice' if k%2 else 'litice',x+math.cos(a)*q,y+math.sin(a)*q,0,r.uniform(.9,2.6+t*.5),r.uniform(.10,.25),r.uniform(-.3,.3),r.uniform(-.2,.2))
            if j<t+1:
                ymid=y+.7
                window(s*(W-.04),ymid,1.8,.82,ceil*.52,0 if s<0 else PI,'pane',True)
        # snow folds along the passage and inset silver borders
        box('silver',(s*.91,0,.025),(.08,12,.035))
    box('stone',(0,7.6,0),(2*W+.8,.65,ceil))
    yard(rect(W+.5,9,0,0),ceil,'stone')
    for y in np.linspace(-1,7,t*3+2):
        for x in np.linspace(-W+.25,W-.25,t*3+4):
            if r.random()<.72:
                h=r.uniform(.24,.9+t*.45);lathe('ice',x,y,[(.008,ceil-h),(r.uniform(.06,.14),ceil)],6)
    # Hanging banners behind and around the ice, and sapphire carpet to lead the eye.
    banner_safe(3,0,7.15,ceil-.35,1.75+t*.35,1.4+t*.25)
    if t>1:
        for s in(-1,1):banner_safe(3,s*(2.2+t*.28),7.10,ceil-.55,1.2,1.8+t*.3)
    box('cloth',(0,-.5,.018),(1.7,8.3,.028));plinth()
    # Signature ice blades: wider, taller, more numerous, while the cushion remains usable.
    count=[5,9,15][t-1];spread=[1.18,1.72,2.40][t-1];high=[3.15,4.35,5.65][t-1]
    for i in range(count):
        u=(i/(count-1)-.5)*2
        x=u*.94;y=4.8+abs(u)*.16
        shard(['ice','snowice','litice'][i%3],x,y,.40,high-abs(u)*.95,.22+(.055*t),u*(spread-.94),.05)
    seat('snowice','fur',False)
    for s in(-1,1):
        box('ice',(s*.84,4.08,.30),(.26,1.24,.84))
        ball('litice',s*.83,3.53,1.20,.13)
        for j in range(t):
            x=s*(3.15+j*.25);y=3.9+j*.65
            lathe('silver',x,y,[(.25,0),(.15,.18),(.06,1.03),(.24,1.16),(.28,1.38)],12)
            for k in range(3+j):shard('litice',x+.12*math.cos(k*2.4),y+.12*math.sin(k*2.4),1.33,.28+j*.1,.11)
            light('POINT',(x,y,1.7),34,(.32,.70,1),.35)
    # A glacier has grown around the royal dais; large, leaning facets frame the throne.
    for s in (-1,1):
        if t>1:
            for k in range(t+1):
                x=s*(2.55+.28*k);y=5.48+.26*k
                shard('ice' if k%2 else 'snowice',x,y,.07,2.45+.80*t+.24*k,.34+.06*t,-s*(.6+.24*k),.18)
            if t==3:
                for k in range(5):
                    x=s*(2.9+.32*k);y=6.15+.23*k
                    shard('litice' if k%3==0 else 'ice',x,y,.18,4.7+.36*k,.26,-s*.85,.15)
                for k in range(2):
                    beam('silver',(s*(W-.45),2.0+k*3.5,5.7),(0,2.0+k*3.5,8.2),.23)

if __name__=='__main__':main(3,room,lighting)

# The throne room: python throne_room.py <house 0..15> <castle level 1..6> <out.png> [percent] [samples]
# One camera and the same places at every level, so the taps and the lords fit all six. Level 1 is a log hut, level 6 the grand hall.
from scene_kit import *
from beasts import beasthead,guardian,rookbird,gauntlet,crochead,crocguard,gem
CAM=((0,-17.5,6.4),(0,3,3.35),46);SIZE=(2200,1320)
# each house's stone and wood (how it colors the kit's own), the light in its windows, and how strong the lamps are
PALETTE={0:((1,1,1),(1,1,1),(.58,.74,1),1),10:((1.16,1.08,.90),(1.25,1.12,.86),(1,.95,.84),.85),11:((.22,.20,.22),(.52,.42,.40),(1,.42,.22),1.15),12:((.36,.33,.35),(.56,.50,.52),(1,.66,.40),1.1),13:((.60,.84,1.20),(.66,.78,.98),(.34,.66,1),1.12),14:((.98,.98,.62),(.92,.92,.62),(1,.88,.60),.9),15:((.74,.92,.80),(.52,.66,.50),(.66,1,.84),.54)}
def main():
    r=np.random.default_rng(11);W=13.2;YB=11.0;tint(HO,3.4 if HO==15 else 2.4)
    def at(cx,cy,ang,fn,s=1):
        # build a piece at the origin, then turn and move it to its place
        b={k:len(v[0]) for k,v in K.M.items()};nf=len(FIRE);fn();co,si=math.cos(ang),math.sin(ang)
        for k,v in K.M.items():
            for i in range(b.get(k,0),len(v[0])):x,y,z=v[0][i];v[0][i]=(cx+s*(x*co-y*si),cy+s*(x*si+y*co),z*s)
        for i in range(nf,len(FIRE)):x,y,z,q=FIRE[i];FIRE[i]=(cx+s*(x*co-y*si),cy+s*(x*si+y*co),z*s,q*s)
    EXTRA['dirt']=mat_plain((.12,.08,.05),1);EXTRA['fur']=mat_plain((.16,.10,.06),1);EXTRA['coin']=mat_plain((1,.62,.14),.25,.9)
    TC=({3:((.20,.165,.13),(.135,.11,.088),1.0,.6),4:((.17,.16,.17),(.115,.11,.12),1.3,.35),5:((.20,.18,.20),(.10,.095,.115),1.25,.16),6:((.30,.27,.29),(.075,.065,.095),1.25,.07)}.get(LV,((.17,.16,.17),(.12,.11,.12),1.3,.5)))
    H.STYLE['stone']={1:None,2:None,3:(.52,.50,.48),4:(.52,.52,.58),5:(.56,.55,.62),6:(.66,.64,.72)}[LV];H.STYLE['trim']={6:(.96,.93,.97),5:(.78,.76,.82)}.get(LV,(.62,.60,.64));H.STYLE['floor']=(.62,.60,.58)
    # each house builds in its own stone and wood, under its own light: Stone in warm ivory, Char in black, Ashborne in charcoal, Vein in blue slate, Shade in olive
    st_,wd_,win,lit=PALETTE[HO];lit=lit*{11:1.65,12:1.55}.get(HO,1) if LV<3 else lit
    T3=lambda c,k:None if c is None else tuple(a*b for a,b in zip(c,k));soft=tuple(.45+.55*v for v in st_);H.STYLE['trim']=T3(H.STYLE['trim'],soft);H.STYLE['floor']=T3(H.STYLE['floor'],soft);H.STYLE['stone']=T3(H.STYLE['stone'],st_)
    EXTRA['tile']=mat_tile(T3(TC[0],soft),T3(TC[1],soft),*TC[2:])
    for k_ in('timber','beam','plank','log','thatch'):PLAIN[k_]=T3(PLAIN[k_][:3],wd_)+(PLAIN[k_][3],)
    if HO==15:EXTRA['gild']=mat_plain((.80,.87,.84),.18,1);EXTRA['bronze']=mat_plain((.52,.60,.56),.3,1);EXTRA['croc']=mat_plain((.020,.12,.058),.40,.45)
    EXTRA['blaze']=mat_plain((1,.13,.02),.5,0,1.1);EXTRA['pane']=mat_plain(win if HO else (.62,.75,1),.5,0,3.2)
    HT={1:5.0,2:6.0,3:7.6,4:9.2,5:10.4,6:11.2}[LV]       # where the roof starts
    metal='bronze' if LV<6 else 'gild'
    # ---- floor
    box({1:'dirt',2:'plank',}.get(LV,'tile'),(0,-2,-.1),(2*W+8,30,.1))
    if LV==1:
        for k in range(1100):x,y=r.uniform(-W,W),r.uniform(-13,YB);box('thatch',(x,y,.005),(r.uniform(.25,.5),.022,.012),r.uniform(0,6.3))
    if LV==2:
        for x in np.arange(-W,W,.55):box('beam',(x,-2,.0),(.03,30,.006))
    if LV==2:
        # hides on the boards: body, four legs and the head, one outline each
        half=[(.0,1.02),(.16,1.0),(.20,.80),(.34,.70),(.62,.86),(.86,.98),(.95,.84),(.74,.60),(.56,.42),(.60,.10),(.62,-.28),(.72,-.56),(.98,-.76),(.90,-.94),(.62,-.86),(.40,-.74),(.12,-.80)];hide=[(1.15*q,1.05*w) for q,w in half]+[(-1.15*q,1.05*w) for q,w in half[:0:-1]]
        for x,y,a,s in((0,-3.6,.15,1.5),(-7.2,-4.2,-.4,1.25),(7.4,-4.4,.5,1.2)):at(x,y,a,lambda:slab(hide,.01,.05,'fur'),s)
    if LV>2:
        w=(1.5,2.0,2.4,2.8)[LV-3];box('cloth',(0,-3.4,0),(w,21,.05))
        if LV>3:[box('gild',(s*(w/2+.06),-3.4,0),(.12,21,.06)) for s in(-1,1)]
    # ---- walls
    if LV<3:
        m='log' if LV==1 else 'timber'
        for k in range(int(HT/.42)+1):
            box(m,(0,YB+.2,.02+k*.42),(2*W,.44,.41))
            for s in(-1,1):box(m,(s*(W+.2),-2,.02+k*.42),(.44,26,.41))
        for x in np.arange(-W+1.1,W,3.7 if LV==1 else 2.75):lathe('beam' if LV==2 else 'timber',x,YB-.12,[(.2,0),(.17,HT)],8)
        if LV==2:box('beam',(0,YB-.1,HT-.2),(2*W,.3,.3));box('beam',(0,YB-.1,2.6),(2*W,.16,.2))
        slab([(-W,YB+.05),(W,YB+.05),(W,YB+.45),(-W,YB+.45)],HT,HT+.02,m)
        add('log' if LV==1 else 'timber',[(-W,YB,HT),(W,YB,HT),(0,YB,HT+5.6)],[(0,1,2)])
    else:
        box('stone',(0,YB+.5,0),(2*W+2,1,HT+7));[box('stone',(s*(W+.5),-2,0),(1,28,HT+3)) for s in(-1,1)]
        box('trim',(0,YB-.06,0),(2*W,.2,.55))
        if LV==3:box('timber',(0,YB-.05,0),(2*W,.16,2.3));box('beam',(0,YB-.09,2.3),(2*W,.22,.2));[box('beam',(x,YB-.12,0),(.14,.14,2.3)) for x in np.arange(-W,W,1.35)]
        if LV>4:box('trim',(0,YB-.08,HT-.7),(2*W,.24,.32));box('gild',(0,YB-.12,HT-.42),(2*W,.22,.12))
    # ---- roof
    if LV<4:
        rm='thatch' if LV==1 else 'plank'
        for s in(-1,1):
            add(rm,[(s*(W+.6),-14,HT-.4),(s*(W+.6),YB+1,HT-.4),(0,YB+1,HT+5.8),(0,-14,HT+5.8)],[(0,1,2,3)])
            for y in np.arange(-6,YB+.5,1.5 if LV==1 else 2.2):
                a=np.array((s*W,HT-.35));b=np.array((0,HT+5.5));V=[(a[0],y,a[1]),(a[0],y+.2,a[1]),(b[0],y+.2,b[1]),(b[0],y,b[1]),(a[0],y,a[1]-.24),(a[0],y+.2,a[1]-.24),(b[0],y+.2,b[1]-.24),(b[0],y,b[1]-.24)];add('timber',V,[(4,5,6,7),(0,3,7,4),(1,2,6,5)])
        for y in((5.4,) if LV<3 else (1.5,6.5)):box('timber',(0,y,HT+.1),(2*W,.28,.34));lathe('timber',0,y,[(.15,HT+.4),(.13,HT+5.4)],8);[add('timber',[(s*.1,y-.1,HT+2.4),(s*.1,y+.1,HT+2.4),(s*4.4,y+.1,HT+.45),(s*4.4,y-.1,HT+.45),(s*.1,y-.1,HT+2.1),(s*4.1,y-.1,HT+.45)],[(0,1,2,3),(4,0,3,5)]) for s in(-1,1)]
    else:
        # vaults over the nave and both aisles
        PX=4.7
        def vault(x0,x1,z,h,m,rib):
            c=(x0+x1)/2;a=(x1-x0)/2;P=[(c-a*math.cos(t),z+h*math.sin(t)**.85) for t in np.linspace(0,PI,17)]
            for p,q in zip(P,P[1:]):add(m,[(p[0],-9,p[1]),(p[0],YB,p[1]),(q[0],YB,q[1]),(q[0],-9,q[1])],[(0,1,2,3)])
            for y in(-1.4,3.6,8.6):
                for p,q in zip(P,P[1:]):add(rib,[(p[0],y-.2,p[1]-.3),(p[0],y+.2,p[1]-.3),(q[0],y+.2,q[1]-.3),(q[0],y-.2,q[1]-.3),(p[0],y-.2,p[1]),(p[0],y+.2,p[1]),(q[0],y+.2,q[1]),(q[0],y-.2,q[1])],[(0,1,2,3),(0,3,7,4),(1,5,6,2)])
        vault(-PX,PX,HT-.3,(3.4,3.9,4.3)[LV-4],'plank' if LV==4 else 'stone','timber' if LV==4 else 'trim')
        for s in(-1,1):vault(*(sorted((s*PX,s*(W+.2)))),HT-1.6,(2.2,2.7,3.0)[LV-4],'plank' if LV==4 else 'stone','timber' if LV==4 else 'trim');box('stone',(s*PX,1,HT-1.7),(.7,20,1.9))
        for s in(-1,1):
            for y in(3.6,8.6):
                x=s*PX;lathe('trim',x,y,[(.88,0),(.88,.45),(.62,.75),(.55,1.05)],12);lathe('stone',x,y,[(.52,1),(.47,HT-2.6)],16)
                if LV>4:
                    for q in range(6):a=q*PI/3;lathe('trim',x+.52*math.cos(a),y+.52*math.sin(a),[(.13,.8),(.13,HT-2.6)],6)
                lathe('gild' if LV==6 else 'trim',x,y,[(.5,HT-2.7),(.85,HT-2.1),(.92,HT-1.7)],12)
                if LV==6:lathe('gild',x,y,[(.60,2.0),(.66,2.1),(.60,2.2)],16)
    # ---- windows in the back wall over the aisles
    if LV>2:
        for s in(-1,1):
            for x in((7.0,10.6) if LV>3 else (8.8,)):
                x*=s;w,z0,z1=(.8,4.9,HT-1.6) if LV>3 else (.7,3.6,5.8);y=YB-.03;pane='pane'
                if LV>4:
                    n=6;cs=['cp','cg','cw2'];EXTRA['cp']=mat_plain(tuple(min(1,v*1.8) for v in lin(HOUSE[HO])),.4,0,1.5);EXTRA['cg']=mat_plain((1,.55,.12),.4,0,1.3);EXTRA['cw2']=mat_plain(win if HO else (.62,.75,1),.4,0,1.6)
                    for i in range(n):
                        for j in range(2):
                            a,b=z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n;add(cs[(i+j*2+(i//2))%3],[(x-w+j*w+.02,y,a+.02),(x+j*w-.02,y,a+.02),(x+j*w-.02,y,b-.02),(x-w+j*w+.02,y,b-.02)],[(0,1,2,3)])
                    add('cp',[(x-w+.03,y,z1),(x+w-.03,y,z1),(x,y,z1+.95)],[(0,1,2)])
                else:add(pane,[(x-w,y,z0),(x+w,y,z0),(x+w,y,z1),(x,y,z1+.7),(x-w,y,z1)],[(0,1,2,3,4)])
                for q in(-w,0,w):box('trim',(x+q,y-.05,z0-.05),(.13,.16,z1-z0+(.05 if q else .8)))
                box('trim',(x,y-.05,z0-.15),(2*w+.4,.26,.18));light('AREA',(x,YB-.5,(z0+z1)/2),(260,420,560,680)[LV-3],win,1.4,(x*.72,-3,0))
    else:
        for s in(-1,1):
            x=s*8.8;add('pane',[(x-.5,YB-.05,2.9),(x+.5,YB-.05,2.9),(x+.5,YB-.05,3.9),(x-.5,YB-.05,3.9)],[(0,1,2,3)]);box('beam',(x,YB-.1,2.8),(1.3,.14,.12));box('beam',(x,YB-.1,3.9),(1.3,.14,.12));box('beam',(x,YB-.1,2.9),(.08,.12,1.0));light('AREA',(x,YB-.6,3.4),150,win,1,(x*.8,0,0))
    # ---- the dais and the throne
    n=(0,1,2,3,4,5)[LV-1];y0=8.4;st={1:'plank',2:'plank',3:'floor'}.get(LV,'trim')
    if LV==1:slab(rect(1.7,1.4,0,y0),0,.22,'plank');z=.22
    else:
        for k in range(n):slab(rect(2.2+.42*(n-k),1.7+.32*(n-k),0,y0),.22*k,.22*k+.22,st)
        z=.22*n
        if LV>2:
            for k in range(n):yy=y0-(1.7+.32*(n-k));box('cloth',(0,yy+.16,.22*k+.22),(1.9,.34,.03));box('cloth',(0,yy-.012,.22*k),(1.9,.03,.24))
            box('cloth',(0,y0-.3,z),(1.9,2.8,.03))
    ty=y0+.45;TH={1:2.3,2:2.8,3:3.2,4:3.8,5:4.3,6:5.0}[LV];wd='timber'
    box(wd,(0,ty,z),(1.6,1.35,.62));box('fur' if LV<3 else 'cloth',(0,ty-.05,z+.62),(1.35,1.25,.13));slab([(-.85,ty+.55),(.85,ty+.55),(.85,ty+.78),(-.85,ty+.78)],z,z+TH,wd)
    if LV>2:box('cloth',(0,ty+.52,z+.8),(1.25,.07,TH-1.5))
    for s in(-1,1):
        box(wd,(s*.85,ty,z),(.26,1.35,1.18))
        if LV>3:ball(metal,s*.85,ty-.66,z+1.3,.2);lathe(wd,s*.95,ty+.66,[(.2,z),(.16,z+TH+.2)],8);ball(metal,s*.95,ty+.66,z+TH+.35,.24)
        if LV>4:box(metal,(s*.85,ty,z+1.18),(.3,1.4,.06))
        if LV==6:lathe('gild',s*1.25,ty+.7,[(.16,z),(.13,z+TH*.8),(.02,z+TH*1.2)],6)
    beast(HO,LV,0,ty+.66,z+TH,metal)
    # house banners behind the throne
    if LV==1:bigbanner(HO,0,YB-.15,4.85,1.5,1.9)
    elif LV==2:bigbanner(HO,0,YB-.3,5.55,1.7,2.1)
    else:
        bigbanner(HO,0,YB-.15,(8.6,10.4,12.2,13.2)[LV-3],(2.7,3.4,4.2,4.8)[LV-3],(4.0,4.9,5.4,5.8)[LV-3],crestk=.84)
        if LV>3:[bigbanner(HO,s*3.35,YB-.15,(8.8,9.6,10.2)[LV-4],1.35,(3.6,4.0,4.4)[LV-4],crestk=.8) for s in(-1,1)]
    if LV>4:
        for s in(-1,1):statue(HO,s*2.95,y0+1.0,0,(1.0,1.25)[LV-5],metal)
    # side walls: hangings, shields, a dado rail
    for sd in(-1,1):
        an=0 if sd<0 else PI
        for y in(-1.5,3.2,7.6):
            if LV>2:bigbanner(HO,sd*(W-.1),y,(5.4,6.4,7.0,7.4)[LV-3],(1.4,1.6,1.9,2.1)[LV-3],(2.4,2.9,3.3,3.6)[LV-3],an,crestk=.8)
            elif LV==2:box('fur',(sd*(W-.12),y,2.3),(.08,1.3,1.8))
        if LV>3:
            for y in(.9,5.4):box('iron',(sd*(W-.2),y,3.5),(.32,.09,.09));lathe('iron',sd*(W-.42),y,[(.05,3.4),(.17,3.8),(.19,3.98)],8);flames(sd*(W-.42),y,3.9,.28);light('POINT',(sd*(W-.8),y,4.4),95,(1,.56,.24),.18)
            box('trim',(sd*(W-.06),-2,0),(.2,26,.55));box('timber',(sd*(W-.04),-2,.55),(.14,26,1.9));box('gild' if LV==6 else 'beam',(sd*(W-.08),-2,2.45),(.24,26,.16))
    if LV>3:[(box('timber',(q*9.0,YB-.03,.55),(8.0,.12,1.9)),box('gild' if LV==6 else 'beam',(q*9.0,YB-.08,2.45),(8.0,.22,.16)),[box('beam',(q*9.0+x,YB-.1,.55),(.1,.08,1.9)) for x in np.arange(-3.9,4,.78)]) for q in(-1,1)]
    adorn(HO,LV,W,YB)
    # ---- fires
    def basket(x,y,s=1,h=1.5):lathe('iron',x,y,[(.38*s,0),(.08,.25),(.07,h),(.42*s,h+.3),(.46*s,h+.5)],10);flames(x,y,h+.35,.5*s);light('POINT',(x,y-.25,h+1.1),150*s,(1,.52,.20),.25)
    if LV<3:
        fy=-1.0+.0;at(-3.9,-6.0,0,lambda:None)
        for k in range(13):a=2*PI*k/13;ball('rubble',5.2*0+.85*math.cos(a),-3.6+.75*math.sin(a),.1,.2,.17,.17)
        for k in range(5):a=k*1.25;box('log',(.26*math.cos(a),-3.6+.26*math.sin(a),.07),(.85,.13,.13),a)
        flames(0,-3.6,.12,.46);light('POINT',(0,-3.6,1.1),330,(1,.50,.18),.35)
    else:[basket(s*(2.75+.16*LV),4.6 if LV<4 else 5.2,.9+.03*LV) for s in(-1,1)]
    tz=3.0 if LV<4 else 3.7
    for s in(-1,1):
        T=[(s*4.6,YB-.35),(s*12.2,YB-.35)] if LV<4 else [(s*4.7,3.0),(s*4.7,8.0),(s*12.3,YB-.35)]
        for x,y in T:box('iron',(x,y,tz-.4),(.09,.32,.09));lathe('iron',x,y-.16,[(.05,tz-.5),(.17,tz-.1),(.19,tz+.08)],8);flames(x,y-.16,tz,.28);light('POINT',(x,y-.5,tz+.55),75 if LV<4 else 110,(1,.56,.24),.18)
    if LV>4:
        for x in((0,) if LV==5 else (-8.9,0,8.9)):
            zc=HT-2.2 if x else HT+.1;R=1.3;yy=2.2
            for k in range(16):a=2*PI*k/16;box('iron' if LV==5 else 'gild',(x+R*math.cos(a+PI/16),yy+R*math.sin(a+PI/16),zc),(.54,.10,.12),a+PI/2+PI/16);k%2==0 and (lathe('bone',x+R*math.cos(a),yy+R*math.sin(a),[(.05,zc+.1),(.05,zc+.42)],6),flames(x+R*math.cos(a),yy+R*math.sin(a),zc+.42,.07))
            box('iron',(x,yy,zc),(.05,.05,4));[add('iron',[(x,yy,zc+1.5),(x+R*math.cos(a),yy+R*math.sin(a),zc+.1),(x+R*math.cos(a)+.05,yy+R*math.sin(a),zc+.1)],[(0,1,2)]) for a in(0,2.1,4.2)];light('POINT',(x,yy,zc+.7),220,(1,.72,.42),.8)
    # ================= the places to tap =================
    wood={1:'log',2:'timber',3:'timber'}.get(LV,'timber');fine=LV>3
    # war table: field armies
    TY=1.3
    def table():
        w,d=(2.0,2.4,2.9,3.4,3.7,4.0)[LV-1],(1.3,1.5,1.9,2.2,2.4,2.6)[LV-1];box(wood,(0,0,.82),(w,d,.15));fine and box('gild',(0,0,.97),(w+.05,d+.05,.025))
        for a in(-1,1):
            for b in(-1,1):lathe(wood,a*(w/2-.2),b*(d/2-.2),[(.14,0),(.09,.35),(.13,.82)] if LV>2 else [(.08,0),(.08,.82)],8)
        box('paper',(0,0,.97),(w-.35,d-.3,.035))
        for i,(a,b,m) in enumerate([(-.55,.2,'cloth'),(-.3,-.35,'cloth'),(.25,.35,'gild' if fine else 'bone'),(.55,-.1,'iron'),(.1,-.1,'iron'),(.7,.45,'bronze')][:3+LV//2]):x,y=a*w/2*.8,b*d/2;lathe(m,x,y,[(.1,1.0),(.04,1.07),(.07,1.19),(.015,1.32)],8)
        lathe('bronze',-w/2+.2,d/2-.2,[(.09,.97),(.02,1.02),(.02,1.22)],8);flames(-w/2+.2,d/2-.2,1.22,.12)
    at(0,TY,0,table)
    # orders: a lectern with sealed scrolls, a war horn beside it from level 3
    def orders():
        lathe(wood,0,0,[(.34,0),(.09,.14),(.07,.95)],8);add(wood,[(-.5,-.28,.92),(.5,-.28,.92),(.5,.3,1.28),(-.5,.3,1.28),(-.5,-.28,.84),(.5,-.28,.84),(.5,.3,1.2),(-.5,.3,1.2)],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(3,2,6,7),(0,3,7,4)])
        add('paper',[(-.36,-.2,.99),(.36,-.2,.99),(.36,.2,1.24),(-.36,.2,1.24)],[(0,1,2,3)]);ball('ember2',.2,-.12,1.05,.06,.06,.03)
        for k in range(1+LV//2):lathe('paper',.62+.13*(k%3),.1+.13*(k//3),[(.055,0),(.055,.75+.08*(k%2))],8);box('ember2',(.62+.13*(k%3),.1+.13*(k//3),.4),(.13,.13,.05))
        if LV>2:horn('bone',-.75,0,.25,.35,0,1.05,.17,.6);box('iron',(-.68,0,0),(.4,.4,.06));box('iron',(-.68,.1,0),(.06,.06,.9))
    EXTRA['ember2']=mat_plain((.55,.03,.02),.5);at(2.75,-3.5,-.3,orders,1.12)
    # rivals: envoys' standards
    def envoys():
        HS=[h for h in(1,3,5,9,4,6) if h!=HO][:2+LV//2];box(wood,(0,.1,0),(.5*len(HS)+.3,.5,.22));fine and box('gild',(0,-.16,.16),(.5*len(HS)+.3,.03,.06))
        for i,h in enumerate(HS):
            x=(i-(len(HS)-1)/2)*.5;lathe('timber',x,.1,[(.035,.2),(.03,3.1+.16*(i%2))],6);m='hb%d'%h;EXTRA[m]=mat_plain(lin(HOUSE[h]),.8);zt=3.0+.16*(i%2);add(m,[(x-.21,.03,zt),(x+.21,.03,zt),(x+.21,.03,zt-1.25),(x,.03,zt-1.55),(x-.21,.03,zt-1.25)],[(0,1,2,3,4)]);PICS.append(('c',h,x,.0,zt-.55,.30))
            ball('gild' if fine else 'iron',x,.1,zt+.12,.055)
    PICS=[];at(4.0 if LV>3 else 3.8,5.9 if LV<4 else 6.3,-.25,envoys);EP=(4.0 if LV>3 else 3.8,5.9 if LV<4 else 6.3,-.25);pics0,PICS=PICS,[]
    # research: desk, books, a crystal
    def shelf(w=3.0,h=3):
        for k in range(h+1):box(wood,(0,0,.08+k*.92),(w,.55,.08))
        for s in(-1,1):box(wood,(s*w/2,0,0),(.1,.6,.2+h*.92))
        for k in range(h):
            x=-w/2+.1
            while x<w/2-.25:
                b=r.uniform(.08,.17);q=r.uniform(.45,.74);x+=b
                if r.random()<(.45 if LV<3 else .9):box(['cloth','bronze','plank','slate','ivy','plank'][r.integers(6)],(x-b/2,-.04,.16+k*.92),(b*.92,.38,q))
    if LV>1:at(-8.3,1.2,.12,lambda:shelf((1.8,2.4,3.0,3.4,3.8)[LV-2],(2,2,3,3,4)[LV-2]))
    def desk():
        w=1.5+.1*LV;box(wood,(0,0,.8),(w,.95,.1));[box(wood,(s*(w/2-.12),0,0),(.12,.8,.8)) for s in(-1,1)]
        box('paper',(-.1,-.08,.9),(.62,.45,.05));[box(c,(-w/2+.3,.1,.9+k*.12),(.42,.32,.11),.12*k) for k,c in enumerate(['cloth','bronze','slate','ivy'][:1+LV//2])]
        lathe('bronze',w/2-.18,.25,[(.08,.9),(.02,.94),(.02,1.12)],8);flames(w/2-.18,.25,1.12,.11);crystal(w/2-.42,-.12,.9,.14+.025*LV)
        LV>4 and (lathe('gild',.0,.3,[(.16,.9),(.03,.96),(.03,1.1)],8),ball('slate',0,.3,1.34,.22))
    at(-7.5,-1.5,.22,desk,1.12)
    # treasury: chest, coins and the chronicle
    def treasury():
        box(wood,(0,0,0),(1.5,.9,.62));[box('iron' if LV<5 else 'gild',(x,0,0),(.09,.94,.66)) for x in(-.55,0,.55)]
        n=10
        for k in range(n):a,b=PI*k/n,PI*(k+1)/n;add(wood,[(-.75,.45+.42*math.cos(a)*.3-.05,.62+.62*math.sin(a)*.0+.75*k/n),(.75,.45+.42*math.cos(a)*.3-.05,.62+.75*k/n),(.75,.45+.42*math.cos(b)*.3-.05,.62+.75*(k+1)/n),(-.75,.45+.42*math.cos(b)*.3-.05,.62+.75*(k+1)/n)],[(0,1,2,3)])
        for k in range(30+45*LV):
            a=r.uniform(-.66,.66);b=r.uniform(-.38,.38);q=.60+(.05+.045*LV)*(1-(a/.7)**2)*r.uniform(.4,1);lathe('coin',a,b,[(.065,q),(.065,q+.02)],7)
        for k in range(8*LV):a=r.uniform(0,6.3);d=r.uniform(.7,1.15+.06*LV);x,y=d*math.cos(a)*1.1,-.2-abs(d*math.sin(a))*.55;lathe('coin',x,y,[(.07,.0+r.uniform(0,.03)),(.07,.05)],7)
        if LV>3:
            for x,m in((-1.15,.35),(1.2,.30)):lathe('coin',x,-.1,[(m*1.7,0),(m*1.2,.18),(m*.6,.36),(.03,.48)],12);[lathe('coin',x+r.uniform(-.5,.5),-.1+r.uniform(-.45,.2),[(.07,.02),(.07,.05)],7) for _ in range(14)]
        LV>4 and lathe('gild',1.15,.35,[(.16,.3),(.04,.4),(.05,.55),(.18,.72),(.2,.9)],12)
    at(-5.35,3.2,.25,treasury,1.25)
    # dynasties: a family tree on cloth
    dz=(3.5,4.1,4.3,4.6,4.7,4.8)[LV-1];dw=(1.7,2.0,2.2,2.3,2.5,2.6)[LV-1];X=-8.8;y=YB-.28 if LV<4 else YB-.2;EXTRA['weave']=mat_plain((.52,.44,.30),.95);EXTRA['thread']=mat_plain((.13,.21,.07),.9);dl=dw*1.0
    add('weave',[(X-dw/2,y,dz),(X+dw/2,y,dz),(X+dw/2,y,dz-dl),(X-dw/2,y,dz-dl)],[(0,1,2,3)]);box('gild' if fine else 'beam',(X,y-.03,dz),(dw+.3,.09,.09))
    def branch(x0,z0,a,l,w,d):
        x1,z1=x0+l*math.cos(a),z0+l*math.sin(a);nx,nz=-math.sin(a)*w,math.cos(a)*w;add('plank',[(x0-nx,y-.02,z0-nz),(x0+nx,y-.02,z0+nz),(x1+nx*.6,y-.02,z1+nz*.6),(x1-nx*.6,y-.02,z1-nz*.6)],[(0,1,2,3)])
        if d:[branch(x1,z1,a+q,l*.74,w*.66,d-1) for q in(-.52,.52)]
        else:add('thread',[(x1+.10*math.cos(t),y-.03,z1+.10*math.sin(t)) for t in np.linspace(0,2*PI,7)[:-1]],[tuple(range(6))]);add('gild' if fine else 'cloth',[(x1+.05*math.cos(t),y-.035,z1+.05*math.sin(t)) for t in np.linspace(0,2*PI,7)[:-1]],[tuple(range(6))])
    branch(X,dz-dl+.12,PI/2,dl*.27,.055,3)
    # the wizard's orb
    def orb():lathe('stone' if LV>2 else 'timber',0,0,[(.34,0),(.3,.12),(.13,.25),(.12,.85),(.27,1.0)],10);ball('orb',0,0,1.27,.25);[horn(metal if LV>2 else 'timber',.16*math.cos(a),.16*math.sin(a),1.0,.16*math.cos(a),.16*math.sin(a),.3,.045) for a in(0.5,2.6,4.7)]
    EXTRA['orb']=mat_plain((.32,.45,1),.15,0,2.6);at(-10.9,3.0,0,orb,1.2);light('POINT',(-10.9,2.5,1.7),35,(.45,.6,1),.3)
    # governors: a bench of seats with chains of office
    def seats():
        n=2+(LV>2)+(LV>4)
        for i in range(n):
            x=(i-(n-1)/2)*.95;box(wood,(x,0,0),(.72,.62,.46));box('cloth' if LV>2 else 'fur',(x,-.02,.46),(.6,.56,.07));box(wood,(x,.28,.46),(.72,.1,.85+.08*LV));LV>1 and box('cloth',(x,.22,.7),(.5,.03,.5+.06*LV));LV>3 and (add(metal,[(x-.11,.19,1.05),(x,.19,.94),(x+.11,.19,1.05),(x,.19,1.16)],[(0,1,2,3)]),[ball(metal,x+q*.32,.28,1.35+.08*LV,.06) for q in(-1,1)])
    at(-4.75,-5.7,.5,seats,1.05)
    # bounties
    def board():
        w=1.9+.12*LV;[box(wood,(s*w/2,0,0),(.14,.14,2.7)) for s in(-1,1)];box('plank',(0,0,.95),(w,.1,1.5));box(wood,(0,-.05,2.62),(w+.35,.5,.1));n=min(8,2+LV)
        for k in range(n):
            c=4 if n>4 else 3;x=(-(c-1)/2+k%c)*w/c*.92;q=2.05 if k<c else 1.33;t=r.uniform(-.05,.05);add('paper',[(x-.2,-.07,q-.29+t),(x+.2,-.07,q-.29-t),(x+.2,-.07,q+.29-t),(x-.2,-.07,q+.29+t)],[(0,1,2,3)]);ball('bronze',x,-.075,q+.03,.10,.02,.13);box('ember2',(x,-.09,q+.2),(.05,.03,.05));box('beam',(x,-.08,q-.2),(.22,.01,.025))
    at(8.9,-1.5,-.34,board,1.12)
    # officers: arms on a rack and a training post
    def arms():
        w=1.7+.08*LV;[box(wood,(s*w/2,0,0),(.12,.12,1.45)) for s in(-1,1)];[box(wood,(0,0,q),(w,.1,.09)) for q in(.45,1.3)]
        for k in range(3+LV//2):
            x=-w/2+.25+k*(w-.4)/(2+LV//2)
            if k%3==0:lathe('timber',x,-.1,[(.03,.05),(.03,2.1)],6);lathe('silver',x,-.1,[(.02,2.05),(.08,2.2),(.01,2.5)],6)
            elif k%3==1:add('silver',[(x-.045,-.1,.15),(x+.045,-.1,.15),(x+.04,-.1,1.35),(x,-.1,1.5),(x-.04,-.1,1.35)],[(0,1,2,3,4)]);box('bronze',(x,-.1,.12),(.3,.06,.05))
            else:lathe('timber',x,-.1,[(.03,.05),(.03,1.7)],6);add('silver',[(x,-.12,1.62),(x+.3,-.12,1.78),(x+.34,-.12,1.4),(x+.24,-.12,1.18),(x,-.12,1.36)],[(0,1,2,3,4)])
        x=w/2+.55;lathe('timber',x,0,[(.07,0),(.07,1.2)],8);ball('cloth' if LV>1 else 'thatch',x,0,1.15,.27,.22,.4);LV>2 and (ball('silver',x,-.02,1.2,.3,.25,.36),ball('silver',x,0,1.72,.17,.18,.21));box('timber',(x,0,1.3),(.95,.07,.07))
    at(4.95,-5.0+.4,-.42,arms,1.0)
    # the navy: a ship on a stand
    def ship():
        s=.8+.07*LV;box(wood,(0,0,0),(1.5,.75,.72));fine and box('gild',(0,0,.68),(1.55,.8,.05));V=[];n=9
        for i in range(n):t=i/(n-1);x=(t-.5)*1.7*s;w=.27*s*math.sin(PI*min(1,t*.9+.1))**.6;h=.30*s+.22*s*(2*t-1)**2;V+=[(x,-w,.86+h),(x,0,.82+.04*(2*t-1)**2),(x,w,.86+h)]
        add('timber',V,[f for i in range(n-1) for f in((3*i,3*i+3,3*i+4,3*i+1),(3*i+1,3*i+4,3*i+5,3*i+2))]);add('plank',[(V[3*i][0],V[3*i][1]*.95,V[3*i][2]-.06) for i in range(n)]+[(V[3*i+2][0],V[3*i+2][1]*.95,V[3*i+2][2]-.06) for i in range(n)],[(i,n+i,n+i+1,i+1) for i in range(n-1)])
        for x,h in((0,1.45),(.45,1.05))[:1 if LV<4 else 2]:lathe('timber',x*s,0,[(.025,.95),(.02,.95+h*s)],6);q=.95+h*s*.93;add('cloth',[(x*s-.40*s*h/1.45,-.03,q),(x*s+.40*s*h/1.45,-.03,q),(x*s+.46*s*h/1.45,-.16,q-.42*h*s),(x*s-.46*s*h/1.45,-.16,q-.42*h*s)],[(0,1,2,3)])
        [lathe('timber',(-.5+k*.2)*s,-.33*s,[(.012,.72),(.012,1.15)],4) for k in range(5)]
    at(6.35,2.3,-.22,ship,1.25)
    # named veterans: their shields on the wall, a laurel in the middle
    X=8.8;zv=(3.2,3.6,3.55,3.9,4.0,4.1)[LV-1];y=YB-.3 if LV<4 else YB-.22;n=2+2*(LV//2)
    if LV<3:zv=2.0 if LV==1 else 2.05
    for k in range(n):
        a=(k-(n-1)/2);x=X+a*.62+(.0 if a<0 else 0)+(.32 if a>0 else -.32);w=.25;add('cloth' if k%2 else 'timber',[(x-w,y,zv+.34),(x+w,y,zv+.34),(x+w,y,zv-.02),(x,y,zv-.44),(x-w,y,zv-.02)],[(0,1,2,3,4)]);add(metal if LV>2 else 'iron',[(x-w-.03,y+.02,zv+.38),(x+w+.03,y+.02,zv+.38),(x+w+.03,y+.02,zv-.03),(x,y+.02,zv-.50),(x-w-.03,y+.02,zv-.03)],[(0,1,2,3,4)]);ball('silver',x,y-.04,zv+.05,.07,.05,.07)
        LV>3 and [add('silver',[(x+s*.42-.02,y+.04,zv+.55),(x+s*.42+.02,y+.04,zv+.55),(x-s*.42+.02,y+.04,zv-.5),(x-s*.42-.02,y+.04,zv-.5)],[(0,1,2,3)]) for s in(-1,1)]
    for k in range(18):a=-PI/2+(.35+(k%9)/9*2.35)*(1 if k<9 else -1);x,q=X+.27*math.cos(a),zv+.02+.29*math.sin(a);b=a+(.5 if k<9 else -.5);add('gild',[(x,y-.05,q),(x+.06*math.cos(b)-.02,y-.05,q+.06*math.sin(b)),(x+.14*math.cos(b),y-.05,q+.14*math.sin(b)),(x+.06*math.cos(b)+.025,y-.05,q+.06*math.sin(b)-.02)],[(0,1,2,3)])
    # the dungeon door
    X=11.4 if LV>2 else 11.6;y=YB-.12;dh=2.5
    add('black',[(X-.8,y,0),(X+.8,y,0),(X+.8,y,dh-.5),(X+.5,y,dh),(X-.5,y,dh),(X-.8,y,dh-.5)],[(0,1,2,3,4,5)])
    for q in np.linspace(-.7,.7,7):box('iron',(X+q,y-.09,0),(.06,.06,dh-.1))
    for q in(.7,1.7):box('iron',(X,y-.1,q),(1.6,.07,.08))
    for s in(-1,1):box('trim' if LV>2 else 'beam',(X+s*.95,y-.06,0),(.3,.32,dh))
    box('trim' if LV>2 else 'beam',(X,y-.06,dh),(2.2,.34,.32));box('iron',(X+.42,y-.18,1.05),(.2,.08,.22))
    lights(LV,lit)
    K.build(0)
    co,si=math.cos(EP[2]),math.sin(EP[2])
    for _,h,x,_y,zz,w in pics0:crest(h,EP[0]+x*co+.04*si,EP[1]+x*si-.04*co,zz,w,(si,-co,0),k='s')
    w,d=(2.0,2.4,2.9,3.4,3.7,4.0)[LV-1]-.35,(1.3,1.5,1.9,2.2,2.4,2.6)[LV-1]-.3;picplane(C+'map.png',0,TY,1.008,d,w,(0,0,1),(-1,0,0),alpha=False)
def beast(h,LV,x,y,z,m):
    # what crowns the throne: the house's own creature or sign, bigger with the level
    s=(.42,.5,.62,.72,.82,.95)[LV-1]
    if LV<2:
        for q in(-1,1):horn('bone',x+q*.35,y,z-.1,q*.45,0,.7,.09)
        return
    if h in(0,10):beasthead('bear' if h==0 else 'lion',x,y-.15*s,z-.12*s,1.12*s if h==0 else s,m)
    elif h==11:disc('blaze',x,y-.2,z+.75*s,.62*s,rays=14,rm=m)
    elif h==12:rookbird(x,y-.1,z-.02,.80*s,'iron')
    elif h==13:[crystal(x+q*.55*s,y,z-.05,(.55 if q else .9)*s) for q in(-1,0,1)]
    elif h==14:gauntlet(x,y,z+.1*s,.85*s,m)
    elif h==15:crochead(x,y-.1,z-.30*s,1.75*s,'croc')
    else:ball(m,x,y,z+.4*s,.5*s)
def statue(h,x,y,z,s,m):
    if h in(0,10):guardian('bear' if h==0 else 'lion',x,y,z,s*1.12,m)
    elif h==12:slab(rect(.7*s,.7*s,x,y),z,z+1.5*s,'stone');rookbird(x,y,z+1.42*s,.80*s,'iron')
    elif h==13:slab(rect(.7*s,.7*s,x,y),z,z+.7*s,'stone');[crystal(x+a,y+b,z+.7*s,q*s) for a,b,q in((0,0,1.5),(-.35,.1,.8),(.35,-.05,.95))]
    elif h==14:slab(rect(.8*s,.8*s,x,y),z,z+.9*s,'stone');gauntlet(x,y,z+1.1*s,1.25*s,m)
    elif h==15:crocguard(x,y,z,s*1.22,'croc')
    elif h==11:slab(rect(.7*s,.7*s,x,y),z,z+.9*s,'stone');spike(x,y,z+.9*s,3.4*s,.42*s,'iron');disc('blaze',x,y-.55*s,z+2.4*s,.42*s,rays=12,rm=m)
def adorn(h,LV,W,YB):
    # what only this house would keep in its hall, more of it the higher the castle
    r=np.random.default_rng(40+h);big=(.45,.6,.75,.95,1.1,1.25)[LV-1];feet=[(s*x,y) for s in(-1,1) for x,y in(((4.7,3.6),(4.7,8.6)) if LV>3 else ((4.4,8.9),))]
    if h==10:
        # evergreens and roses in tubs
        EXTRA['leaf']=mat_plain((.055,.13,.03),.9);EXTRA['bloom']=mat_plain((.92,.72,.20),.6)
        for x,y in((-3.3,6.2),(3.3,6.2)) if LV<4 else ((-6.1,2.4),(6.1,2.4),(-6.1,9.2),(6.1,9.2)):
            lathe('timber',x,y,[(.30,0),(.38,.5*big),(.40,.55*big)],12);lathe('beam',x,y,[(.06,.4*big),(.05,1.2*big)],6)
            for k in range(26):a=r.uniform(0,6.3);e=r.uniform(-1.2,1.5);q=.44*big;ball('leaf',x+q*math.cos(a)*math.cos(e),y+q*math.sin(a)*math.cos(e),1.55*big+q*math.sin(e),.17*big,n=7)
            for k in range(14):a=r.uniform(PI,2*PI);e=r.uniform(-1,1.3);q=.60*big;ball('bloom',x+q*math.cos(a)*math.cos(e),y+q*math.sin(a)*math.cos(e),1.55*big+q*math.sin(e),.045*big,n=6)
    elif h==11:
        # melted iron runs down channels beside the carpet, under bars
        EXTRA['melt']=mat_plain((1,.17,.015),.6,0,2.6)
        for q in(-1,1):
            x=q*(1.62+.16*LV);y0,y1=(-13,1.0) if LV>2 else (-6.4,-1.2);n=(3,4,6,8,10,12)[LV-1]
            box('melt',(x,(y0+y1)/2,.02),((.10,.14,.20,.24,.28,.32)[LV-1],y1-y0,.03));[box('iron',(x+k*(.09+.022*LV),(y0+y1)/2,.02),(.05,y1-y0,.07)) for k in(-1,1)]
            for y in np.linspace(y0+.4,y1-.2,n*2):box('iron',(x,y,.06),(.24+.05*LV,.05,.03))
            for y in np.linspace(-6.5,.2,3):light('POINT',(x,y,.35),16*big,(1,.25,.05),.15)
    elif h==12:
        # black candles in clusters, and rooks on perches
        EXTRA['wax']=mat_plain((.035,.03,.035),.35)
        for x,y in feet:
            sx=1 if x>0 else -1
            for k in range(int(5+3*LV)):a=r.uniform(0,6.3);d=r.uniform(.72,1.0)+.02*k if LV>3 else r.uniform(0,.5);z=r.uniform(.14,.62)*(.8+.4*big);px,py=x+d*math.cos(a),y-abs(d*math.sin(a));lathe('wax',px,py,[(.055,0),(.045,z)],7);flames(px,py,z,.055)
            light('POINT',(x,y-1.0,1.0),34*big,(1,.55,.22),.2)
        for x,y in((-3.35,5.9),(3.35,5.9)) if LV<4 else ((-6.2,5.8),(6.2,5.8)):lathe('iron',x,y,[(.3,0),(.05,.12),(.045,1.7*big)],8);box('iron',(x,y,1.7*big),(.8,.06,.06));rookbird(x,y-.02,1.7*big+.02,.34*big,'iron',.05)
    elif h==13:
        # blue crystal breaks up through the floor
        EXTRA['shard']=mat_plain((.10,.40,1),.12,0,1.0)
        for x,y in feet:
            for k in range(int(4+2.2*LV)):a=r.uniform(PI,2*PI) if LV>3 else r.uniform(0,6.3);d=r.uniform(.80,1.15) if LV>3 else r.uniform(0,.45);q=r.uniform(.4,1.25)*big;px,py=x+d*math.cos(a),y+d*math.sin(a);tx,ty=px+.32*q*math.cos(a),py+.32*q*math.sin(a);w=.13*q;lo=[(px+w*math.cos(i*PI/3),py+w*math.sin(i*PI/3),0) for i in range(6)];mi=[(px+(tx-px)*.75+w*1.12*math.cos(i*PI/3),py+(ty-py)*.75+w*1.12*math.sin(i*PI/3),q*.78) for i in range(6)];add('shard',lo+mi+[(tx,ty,q)],[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]+[(6+i,6+(i+1)%6,12) for i in range(6)])
            light('POINT',(x,y-1.3,.9),60*big,(.22,.55,1),.3)
    elif h==14:
        # iron fists on posts, wound with chain
        for x,y in((-3.4,6.0),(3.4,6.0)) if LV<4 else ((-6.2,3.0),(6.2,3.0),(-6.2,8.6),(6.2,8.6)):
            lathe('stone' if LV>2 else 'log',x,y,[(.42*big,0),(.36*big,.12),(.26*big,.2),(.24*big,1.15*big),(.34*big,1.25*big)],8);gauntlet(x,y,1.45*big,.62*big,'bronze' if LV<6 else 'gild',.03)
            for k in range(40):a=k*.62;ball('iron',x+.29*big*math.cos(a),y+.29*big*math.sin(a),.24*big+k*.020*big,.045*big,.045*big,.028*big,6)
    elif h==15:
        # the marsh comes indoors: green pools beside the carpet, with reeds, lily pads and diamonds that glow under the water
        EXTRA['pool']=mat_plain((.02,.20,.13),.04,.25,.16);EXTRA['lily']=mat_plain((.05,.22,.06),.5);EXTRA['reed']=mat_plain((.13,.24,.06),.8);EXTRA['cat']=mat_plain((.16,.08,.03),.9);EXTRA['petal']=mat_plain((.92,.98,.94),.5)
        for q in(-1,1):
            x0=q*(2.0+.12*LV);w=(.7,.8,.95,1.05,1.15,1.25)[LV-1];x=x0+q*w/2;y0,y1=(-12.5,.2) if LV>2 else (-6.6,-1.6)
            box('pool',(x,(y0+y1)/2,.03),(w,y1-y0,.02))
            for a,b,c,d in((x-w/2,(y0+y1)/2,.14,y1-y0+.14),(x+w/2,(y0+y1)/2,.14,y1-y0+.14),(x,y0,w+.14,.14),(x,y1,w+.14,.14)):
                if LV>2:box('trim',(a,b,0),(c,d,.13));LV>4 and box('gild' if LV==6 else 'bronze',(a,b,.13),(c*.5 if c<.2 else c,d*.5 if d<.2 else d,.025))
                else:
                    for k in range(int(max(c,d)/.3)):t=(k+.5)/int(max(c,d)/.3)-.5;ball('rubble',a+(t*c if c>d else r.uniform(-.05,.05)),b+(t*d if d>c else r.uniform(-.05,.05)),.06,r.uniform(.12,.2),r.uniform(.12,.2),.12,n=6)
            for k in range(5+2*LV):
                a,b,c=x+r.uniform(-.36,.36)*w,r.uniform(y0+.3,y1-.3),r.uniform(.11,.2);lathe('lily',a,b,[(c,.055),(c*.98,.065),(.001,.066)],9)
                if k%3==0:[ball('petal',a+.05*math.cos(t),b+.05*math.sin(t),.11,.035,.035,.06,n=5) for t in np.linspace(0,5.2,5)]
            for k in range((0,1,2,3,4,5)[LV-1]):gem(x+r.uniform(-.2,.2)*w,y0+(k+.6)*(y1-y0)/max(1,LV-1),.24+.03*LV,.17+.03*LV);light('POINT',(x,y0+(k+.6)*(y1-y0)/max(1,LV-1)-.5,.5),18*big,(.45,1,.72),.2)
            for y in((y1-.25,y0+4.4) if LV>2 else (y1-.2,)):
                for k in range(int(7+3*LV)):
                    a,b,z=x+r.uniform(-.42,.42)*w,y+r.uniform(-.22,.22),r.uniform(.7,1.3)*(.75+.35*big);t=r.uniform(-.16,.16);lathe('reed',a,b,[(.018,.04),(.014,z*.7)],4);add('reed',[(a-.02,b,.05),(a+.02,b,.05),(a+t+.3*(k%2-.5),b,z*.9)],[(0,1,2)])
                    if k%2:lathe('cat',a,b,[(.012,z*.68),(.045,z*.72),(.045,z*.90),(.012,z*.94)],6)
def lights(LV,k=1):
    light('SPOT',(0,-1.5,9.5 if LV>3 else 7),(500,650,900,1500,2000,2500)[LV-1]*k,(1,.88,.70),.3,(0,8.2,1.8),34);light('AREA',(0,-13,7.5),(300,280,230,190,190,200)[LV-1]*k,(1,.80,.62),7,(0,3,1.5))
    for s in(-1,1):light('AREA',(s*8.5,-9.5,6.5),(230,220,190,170,170,180)[LV-1]*k,(1,.80,.60),4,(s*8.6,3,1.2))
    world((.022,.026,.055),1)
def points():
    # where the taps go, as parts of the picture's width and height
    from bpy_extras.object_utils import world_to_camera_view as wc
    P=dict(crown=(0,9.3,(3.35,.22+2.8+1.0,.44+3.2+1.2,.66+3.8+1.35,.88+4.3+1.5,1.1+5.0+1.75)[LV-1]),armies=(0,1.3,1.75),command=(2.75,-3.5,1.75),heroes=(-1.75,-3.7,2.4),diplomacy=(4.0,6.1,3.55),research=(-7.5,-1.5,1.8),treasury=(-5.35,3.2,2.0),dynasties=(-8.8,10.7,(3.65,4.25,4.45,4.75,4.85,4.95)[LV-1]),advisor=(-10.9,3.0,2.1),governors=(-4.75,-5.7,1.75),bounties=(8.9,-1.5,3.25),officers=(5.1,-4.6,2.5),navy=(6.35,2.3,3.0),veterans=(8.8,10.7,(2.75,2.8,4.15,4.65,4.75,4.85)[LV-1]),prisoners=(11.4,10.8,2.9))
    c=bpy.context.scene.camera;at=lambda p:[round(q,4) for q in(lambda v:(v.x,1-v.y))(wc(bpy.context.scene,c,Vector(p)))]
    R={k:at(p) for k,p in P.items()}
    # the fires, so the game can make them flicker: x, y and how wide each burns
    R['fires']=[at((x,y,z+.45*q))+[round(abs(at((x+q,y,z))[0]-at((x,y,z))[0]),4)] for x,y,z,q in FIRE if q>.2]
    return R
if __name__=='__main__':
    HO,LV,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];PCT=int(sys.argv[4]) if len(sys.argv)>4 else 90;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 28;main();shoot(OUT,*CAM,W=SIZE[0],Hh=SIZE[1],spp=SPP,expo=(.85,.85,.85,.85,.8,.75)[LV-1],pct=PCT)
    import json;bpy.context.view_layer.update();json.dump(points(),open(OUT.replace('.png','.json'),'w'));print('POINTS',points())

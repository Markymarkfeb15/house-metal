# The crowning, in two moments: the crown held over the kneeling leader (a), and the leader crowned before a cheering hall (b).
#   python crowning.py <house> <a|b> <out.png> [pct] [spp]
import re
from scene_kit import *
import throne_room as T
from throne_room import beast,statue,PALETTE
HID=int(sys.argv[1]);ACT=sys.argv[2];OUT=sys.argv[3];PCT=int(sys.argv[4]) if len(sys.argv)>4 else 100;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 40;tint(HID,3.4 if HID==15 else 2.4)
# leader, who crowns them, and two more
CAST={0:('mark','hannah','braxton','reuben'),10:('jeff','alicia','granite','tavian'),11:('tyler','nyra','vorrak','garrick'),12:('kyle','veyra','fenrik','dorian'),13:('austin','ashley','mordren','gerald'),14:('glenn','dale','kai','ollo'),15:('chase','martha','charlie','ava')}
HEAD={11:'opening_lip'}
st_,wd_,win,lit=PALETTE[HID];mix=lambda c:tuple(a*(.35+.65*b) for a,b in zip(c,st_));H.STYLE['stone']=mix((.40,.37,.50));H.STYLE['trim']=tuple(a*(.6+.4*b) for a,b in zip((.74,.68,.72),st_))
for k_ in('timber','beam','plank'):PLAIN[k_]=tuple(a*b for a,b in zip(PLAIN[k_][:3],wd_))+(PLAIN[k_][3],)
EXTRA['blaze']=mat_plain((1,.13,.02),.5,0,1.1);EXTRA['croc']=mat_plain((.020,.12,.058),.40,.45)
if HID==15:EXTRA['gild']=mat_plain((.80,.87,.84),.18,1)
EXTRA['tile']=mat_tile((.34,.30,.34),(.12,.10,.15),1.2,.08);r=np.random.default_rng(6);W=5.6;HT=15
G={'gp':tuple(min(1,v*(4.5 if HID==15 else 2.0)) for v in lin(HOUSE[HID])),'gg':(1,.42,.03),'gw':(.95,.80,.55),'gb':(.04,.10,.75)}
for k,c in G.items():EXTRA[k]=mat_plain(tuple(v**1.35 for v in c),.4,0,1.5)
yard(rect(W+1,14,0,0),0,'tile');box('stone',(0,9.5,0),(2*W+2,1,HT+3));box('cloth',(0,-3,0),(2.4,17,.05))
for s in(-1,1):box('gild',(s*1.22,-3,0),(.12,17,.07));box('stone',(s*(W+.5),-1,0),(1,22,HT+2))
for s in(-1,1):
    for y in(-7,-3,1,5):
        x=s*4.35
        for q in(0,1,2,3,4):a=q*2*PI/5;lathe('stone',x+.3*math.cos(a),y+.3*math.sin(a),[(.22,.6),(.22,10)],8)
        lathe('trim',x,y,[(.75,0),(.75,.4),(.55,.7)],8);lathe('gild',x,y,[(.52,9.9),(.75,10.3),(.8,10.6)],10)
        P=[(x*math.cos(t),y,10.4+4.4*math.sin(t)**.75) for t in np.linspace(0,PI/2,10)]
        for a,b in zip(P,P[1:]):
            V=[]
            for q in(a,b):V+=[(q[0],y-.2,q[2]-.2),(q[0],y+.2,q[2]-.2),(q[0],y+.2,q[2]+.4),(q[0],y-.2,q[2]+.4)]
            add('trim',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
        bigbanner(HID,x-s*.15,y-.35,8.6,1.25,3.0)
for y in np.arange(-11,9.2,1.0):
    for s in(-1,1):
        P=[(s*W*1.05*math.cos(t),10.6+4.9*math.sin(t)**.75) for t in np.linspace(0,PI/2,9)]
        for a,b in zip(P,P[1:]):add('stone',[(a[0],y,a[1]),(a[0],y+1,a[1]),(b[0],y+1,b[1]),(b[0],y,b[1])],[(0,1,2,3)])
# stained glass: a rose window over three tall lights
cy=8.95;cz=7.75
for ring_,n,r0,r1 in((0,12,.95,1.55),(1,16,1.65,2.35),(2,24,2.45,2.95)):
    for k in range(n):
        a=2*PI*k/n+.03;b=2*PI*(k+1)/n-.03;add(['gp','gg','gb','gw'][(k+ring_)%4 if ring_ else k%2],[(r0*math.cos(a),cy,cz+r0*math.sin(a)),(r1*math.cos(a),cy,cz+r1*math.sin(a)),(r1*math.cos(b),cy,cz+r1*math.sin(b)),(r0*math.cos(b),cy,cz+r0*math.sin(b))],[(0,1,2,3)])
for rr in(.9,1.6,2.4,3.05):
    for k in range(40):a=2*PI*k/40;b=2*PI*(k+1)/40;add('iron',[(q*math.cos(t),cy-.05,cz+q*math.sin(t)) for q,t in((rr-.05,a),(rr+.07,a),(rr+.07,b),(rr-.05,b))],[(0,1,2,3)])
# rays of gilded stone round the window, the house's banners beside it, and two great statues that guard the throne
for k in range(16):a=2*PI*(k+.5)/16;p=(math.cos(a),math.sin(a));t=(-p[1],p[0]);add('gild',[(3.2*p[0]+.09*t[0],cy-.02,cz+3.2*p[1]+.09*t[1]),(3.75*p[0],cy-.02,cz+3.75*p[1]),(3.2*p[0]-.09*t[0],cy-.02,cz+3.2*p[1]-.09*t[1])],[(0,1,2)])
for q in(-1,1):
    bigbanner(HID,q*3.75,8.75,10.6,1.35,4.6)
    slab(rect(2.0,1.9,q*2.72,7.3),0,1.15,'trim');slab(rect(2.15,2.05,q*2.72,7.3),1.05,1.2,'gild')
    if HID==11:
        lathe('gild',q*2.72,7.2,[(.7,1.2),(.25,1.5),(.22,2.7),(.95,3.3),(1.05,3.65),(.9,3.6)],14);[flames(q*2.72+u*.38,7.2+v*.3,3.45,.62) for u,v in((0,0),(-1,.4),(1,.4),(0,-1))];light('POINT',(q*2.72,6.6,4.6),420,(1,.45,.15),.4)
    else:statue(HID,q*2.72,7.3,1.2,{0:1.55,10:1.55,12:1.75,13:1.75,14:1.6,15:1.42}[HID],'gild')
    light('SPOT',(q*1.6,2.6,7.5),700,(1,.80,.50),.4,(q*2.72,7.0,3.0),34,.7)
for k in range(4):slab(rect(3.6-.42*k,2.9-.3*k,0,4.4),.24*k,.24*k+.24,'trim')
z=.96;box('cloth',(0,3.6,z),(1.9,2.6,.03));[box('cloth',(0,1.5+.3*k-.02,.24*k+.24),(1.9,.42,.03)) for k in range(3)];[box('cloth',(0,1.49+.3*k,.24*k),(1.9,.03,.25)) for k in range(4)]
for s in(-1,1):
    for q in(0,):
        x,y=s*(1.72+.75*q),(5.5,2.75)[q];lathe('gild',x,y,[(.34,z-.24*(1 if q==0 else 2)),(.07,z),(.06,z+1.9),(.30,z+2.1)],10)
        for k in range(5):a=k*1.256;lathe('bone',x+.2*math.cos(a),y+.2*math.sin(a),[(.045,z+2.1),(.045,z+2.5)],6);flames(x+.2*math.cos(a),y+.2*math.sin(a),z+2.5,.07)
        light('POINT',(x,y-.1,z+2.9),45,(1,.6,.3),.2)
box('stone',(0,6.2,z),(1.9,1.4,.3));box('trim',(0,3.75,z),(1.5,.9,.42));slab([(-.85,6.6),(.85,6.6),(.85,6.85),(-.85,6.85)],z,z+3.2,'timber');box('cloth',(0,6.55,z+.9),(1.3,.08,2.0));beast(HID,4,0,6.72,z+3.2,'gild')
for k in range(260):
    x,y=r.uniform(-3.2,3.2),r.uniform(-3.5,4);zz=r.uniform(1.2,9) if k%2 else (.06 if y<1.4 else 99);a=r.uniform(0,6.3);q=r.uniform(.035,.07)
    if zz>50:continue
    add('cloth' if k%3 else 'gw2',[(x-q*math.cos(a),y-q*math.sin(a),zz),(x,y,zz+q*.5),(x+q*math.cos(a),y+q*math.sin(a),zz+.02),(x,y,zz-q*.6 if zz>1 else zz)],[(0,1,2,3)])
EXTRA['gw2']=mat_plain((.95,.90,.86),.8)
crest(HID,0,cy-.08,cz,1.75,k='s',em=1.4)
def verts(e,pick=None):
    bpy.context.view_layer.update();V=[]
    for m in e.children_recursive:
        if m.type=='MESH' and (pick is None or re.search(pick,m.name)):a=np.empty(len(m.data.vertices)*3);m.data.vertices.foreach_get('co',a);M=np.array(m.matrix_world);V.append(a.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    return np.concatenate(V) if V else np.zeros((0,3))
CROWN=[]
def crown(x,y,z0,R=.275):
    # ten points with gems and a velvet cap; the vertices are kept so the game can lay a glow on it
    k0=R/.275;n=10;EXTRA['crowngold']=mat_plain((1,.62,.16),.2,1);g_='crowngold' if HID==15 else 'gild';lathe(g_,x,y,[(R*.98,z0),(R*1.05,z0+.10*k0),(R*.98,z0+.12*k0)],24,False);lathe(g_,x,y,[(R*.91,z0+.12*k0),(R*.91,z0)],24,False);ball('cloth',x,y,z0+.10*k0,R*.86,None,R*.55);CROWN.append((x,y,z0+.15*k0))
    for k in range(n):a=2*PI*k/n;px,py=x+R*math.cos(a),y+R*math.sin(a);h=(.34 if k%2 else .22)*k0;lathe(g_,px,py,[(.05*k0,z0+.08*k0),(.035*k0,z0+.16*k0),(.005,z0+h)],6);ball(g_,px,py,z0+h,.035*k0);ball('gem' if k%2 else 'ruby',x+R*1.07*math.cos(a),y+R*1.07*math.sin(a),z0+.06*k0,.034*k0)
EXTRA['gem']=mat_plain(G['gp'],.12,0,.6);EXTRA['ruby']=mat_plain((.75,.02,.04),.12,0,.4)
A,B_,C1,C2=CAST[HID];GUESTS=[g for g in('halvard','ragnar','aurelian','selene')]
if ACT=='a':
    # the leader kneels, the second in command holds the crown over them, everybody else is on one knee
    lead=fig(A+'-knee',0,2.45,z,0,1.12);two=fig(B_+'-crown',0,3.62,z+.42,0,1.16);V=verts(two);V=V[V[:,2]>z+.42+1.15];V=V[np.argsort(V[:,1])][:max(40,len(V)//60)];hx,hy,hz=V.mean(0);crown(float(hx),float(hy)-.02,float(hz)-.17,.205)
    for n_,x,y,a in((C1+'-knee',*((-1.35,3.1,38) if HID==15 else (-1.66,.3,146))),(C2+'-knee',1.66,.2,-146),(GUESTS[0]+'-knee',-1.36,-1.9,150),(GUESTS[1]+'-knee',1.36,-1.9,-150)):fig(n_,x,y,z if y>3 else 0,a,1.05)
else:
    # crowned: the leader stands, the crown on their head, and the hall is on its feet
    lead=fig(A+'-crowned',0,2.35,z+.0,0,1.16);V=verts(lead,HEAD.get(HID,'eye|brow|beard'));V=V if len(V) else verts(lead);c0=V.mean(0);al=verts(lead);cx,cyy=float(c0[0]),float(c0[1])+.10*1.16;N=al[np.hypot(al[:,0]-cx,al[:,1]-cyy)<.13];top=float(np.sort(N[:,2])[-max(3,len(N)//200)]);band=al[(np.abs(al[:,2]-(top-.10))<.02)&(np.hypot(al[:,0]-cx,al[:,1]-cyy)<.24)];R_=float(np.quantile(np.hypot(band[:,0]-cx,band[:,1]-cyy),.9)) if len(band) else .16;crown(cx,cyy,top-.10,max(.15,min(.215,R_+.012)))
    fig(B_+'-cheer',-1.25,3.5,z,12,1.08)
    P1,P2=((-1.72,.3,155),(1.55,3.3,-14))[::-1 if HID==15 else 1]
    for n_,x,y,a in((C1+'-cheer',*P1),(C2+'-cheer',1.72,.2,-155),(GUESTS[0]+'-cheer',-1.40,-1.9,158),(GUESTS[1]+'-cheer',1.40,-1.9,-158),(GUESTS[2]+'-cheer',*P2)):fig(n_,x,y,z if y>3 else 0,a,1.05)
K.build(0)
light('SPOT',(0,-1.5,12.5),6200,(1,.88,.66),.25,(0,2.8,1.8),19,.5);light('AREA',(0,8.6,cz),420,(.95,.80,1),4,(0,-2,0));light('AREA',(-2.5,-10,5),640,(1,.84,.72),4,(0,2,1.8))
for s in(-1,1):
    for y in(-5,-1,3):light('AREA',(s*(W-.1),y,8),230,(.75,.78,1),1.6,(0,y-1,0))
world((.05,.04,.09),1);light('SPOT',(0,8.5,cz+.6),5200,(1,.78,.50),1.2,(0,-3,-1.5),46,.8);fog((-5.6,-11,.02),(5.6,8.9,14.5),.0024,(1,.93,.86))
for q in(-1,1):light('SPOT',(q*2.2,7.8,13.5),1500 if ACT=='b' else 700,(1,.90,.70),.3,(q*.4,1.5,1),16,.7)
shoot(OUT,(0,-8.4,3.0),(0,2.6,3.35),44.5,W=1000,Hh=1720,spp=SPP,expo=.60 if ACT=='a' else .68,look='AgX - Punchy',pct=PCT)
from bpy_extras.object_utils import world_to_camera_view as wc
import json
S_=bpy.context.scene;q=wc(S_,S_.camera,Vector(CROWN[0]));json.dump(dict(crown=[round(q.x,4),round(1-q.y,4)]),open(OUT.replace('.png','.json'),'w'));print('DONE',OUT)

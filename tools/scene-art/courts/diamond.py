"""House Diamond original native portrait room, S1 camera and seat exactly retained.
Only independent empty-room background assets; actor cutouts require Diamond rigs."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from s2_rooms import noise,tube,bent,leaf,plate
HOUSE[15]='#234936'
def lighting():
    world((.09,.16,.13),.68)
    light('AREA',(0,-4,5),650,(.83,.94,.86),4,(0,4,1.8))
    light('AREA',(-4,4,4.7),420,(.77,.93,.78),3,(0,4,1.7))
    light('AREA',(4,5,5.6),380,(.66,.83,.97),3,(0,4,1.7))
    light('SPOT',(0,2,8.2),570,(.95,1,.98),.6,(0,4,1),43)
def gem(x,y,z,w,h,depth=.16):
    # Faceted diamond in upright x-z plane. Silver points, icy center, distinct vertices.
    V=[(x-w*.5,y,z),(x-w*.26,y,z+h*.37),(x+w*.26,y,z+h*.37),(x+w*.5,y,z),(x,y,z-h*.63),(x,y-depth,z+.04*h),(x,y+depth,z)]
    for i in range(5):
        add(['facet0','facet1','facet2','facet1','facet0'][i],V,[(i,(i+1)%5,5),(i,6,(i+1)%5)])
def reedbed(x,y,k,n):
    r=np.random.default_rng(k)
    for j in range(n):
        xx=x+r.uniform(-.33,.33);yy=y+r.uniform(-.35,.35);zz=r.uniform(.30,.95)
        a=(xx,yy,-.05);b=(xx+r.uniform(-.08,.08),yy+.04,zz*.55);c=(xx+r.uniform(-.16,.16),yy+.08,zz)
        tube('reed',[a,b,c],[.016,.013,.008],5)
        if j%3==0:ball('cattail',c[0],c[1],c[2]+.045,.028,.029,.12,8)
        else:leaf('reed',b,(c[0]+.18,c[1],c[2]-.1),.035,.006)
def crocodile_arm(s,t):
    # Narrow long armored snout in front, angled jaw, ridge scales, white gemstone teeth and eye.
    q=[.83,1,1.13][t-1];x=s*.80;yy=4.15
    def P(dx,dy,z):
      # yaw a little outward so snout and lower jaw remain legible from the fixed front camera
      angle=s*.37
      return (x+dx*math.cos(angle)-dy*math.sin(angle),yy+dx*math.sin(angle)+dy*math.cos(angle),z)
    tube('croc',[P(0,.48,.85),P(0,.13,1.17),P(0,-.13,1.25),P(0,-.60,1.19),P(0,-.9,1.15)],[.17*q,.24*q,.23*q,.15*q,.115*q],10)
    tube('croc',[P(0,-.04,1.01),P(0,-.49,.96),P(0,-.88,1.035)],[.17*q,.11*q,.10*q],9)
    for side in(-1,1):
      for i in range(5):
        dx=side*(.12-.01*i)*q;dy=-.19-i*.14;z=1.15-.012*i
        tube('silver',[P(dx,dy,z),P(dx,dy-.012,z-.115)],[.037,.005],5)
      u=P(side*.077*q,-.87,1.20);ball('dark',*u,.028,.039,.025,8)
      u=P(side*.15*q,-.10,1.32);gem(*u,.11,.12,.045)
    for i in range(4):
      leaf('scaled',P(0,.33-i*.18,1.28),P(0,.20-i*.18,1.44),.075,.025)
def arcade(s,t,W,ht):
    material='wood' if t==1 else 'stone';cap='wood' if t==1 else 'trim'
    for j in range(t+1):
      x=s*(2.02+j*.44);y=5.42+j*.56
      if t==1:
        box(material,(x,y,0),(.29,.30,ht-.20));box('trim',(x,y,0),(.42,.44,.23));box('wood',(x,y,ht-.36),(.42,.45,.23))
        beam('wood',(x,y,ht-.12),(s*(x*s-.75),y,ht+.34),.21)
      else:
        lathe(material,x,y,[(.27,0),(.28,.12),(.19,.21),(.18,ht-.72),(.29,ht-.44),(.29,ht-.26)],16)
        lathe(cap,x,y,[(.30,0),(.31,.11),(.20,.21)],16)
        if t==3:
          for k in range(6):
            a=k*PI/3;beam('silver',(x+.17*math.cos(a),y+.17*math.sin(a),.30),(x+.17*math.cos(a),y+.17*math.sin(a),ht-.76),.035)
        # rising voussoir arch behind the clear foreground actor positions
        P=[(x+(0-x)*(i/16),y,ht-.26+.65*math.sin(i/16*PI*.5)) for i in range(17)]
        for i in range(16):beam(cap,P[i],P[i+1],.21 if t==2 else .29,.24)
def room(t):
    tint(15,2.6)
    H.STYLE['wood']=(.17,.085,.038);H.STYLE['stone']=[(.27,.24,.17),(.36,.39,.34),(.50,.54,.52)][t-1];H.STYLE['trim']=(.46,.51,.50)
    EXTRA['gold']=mat_plain((.62,.73,.75),.39,.72)
    EXTRA['planks']=noise((.075,.044,.020),(.28,.18,.082),.78,3,(8,.4,2),.2)
    EXTRA['water']=mat_plain((.035,.12,.085),.15,.42,0,trans=.24);EXTRA['wetstone']=noise((.10,.16,.115),(.30,.40,.32),.38,3.1,bump=.1)
    EXTRA['croc']=noise((.018,.055,.035),(.075,.18,.085),.45,5.1,(3,2,2),.26,metal=.12);EXTRA['scaled']=noise((.028,.086,.046),(.25,.38,.22),.46,5.6,metal=.12)
    EXTRA['reed']=noise((.07,.16,.028),(.32,.40,.099),.9,5);EXTRA['cattail']=mat_plain((.20,.10,.035),.82)
    EXTRA['green']=mat_plain((.03,.13,.064),.78);EXTRA['dark']=mat_plain((.018,.035,.023),.59)
    EXTRA['silver']=mat_plain((.69,.83,.84),.24,.74)
    EXTRA['facet0']=mat_plain((.68,.86,.90),.17,.56,.08);EXTRA['facet1']=mat_plain((.33,.57,.62),.22,.64,.08);EXTRA['facet2']=mat_plain((.91,.99,1),.12,.42,.34)
    EXTRA['tile']=mat_tile((.30,.32,.27),(.18,.23,.18),.75,.44)
    EXTRA['sky']=mat_plain((.12,.24,.18),.96,0,.18)
    W=[3.2,4.1,5.1][t-1];ht=[3.65,4.45,5.4][t-1]
    # Real water outside open hall and along each side. Clear central aisle for actors.
    yard(rect(W+4,13,0,4),-.12,'water');box('sky',(0,10,0),(2*W+9,.22,ht+5))
    if t==1:
      for j in range(31):box('planks',(0,-5+j*.49,-.055),(4.02,.47,.095))
      for s in(-1,1):
        box('wood',(s*2.05,1.0,0),(.16,8.5,.15));box('wood',(s*2.9,6.6,0),(1.6,.29,.55))
        for y in [-.4,2.3,5.7]:reedbed(s*2.2,y,int((s+3)*101+y*37),18)
    else:
      yard(rect(2.03,8.2,0,1.0),.01,'tile')
      for s in(-1,1):
        box('wetstone',(s*2.11,1.0,-.015),(.18,10.2,.18))
        box('trim',(s*3.18,1.0,-.015),(.16,10.2,.18))
        for y in [.5,2.7,5.3]:reedbed(s*2.63,y,int((s+3)*101+y*37),12)
        for k in range(5+t*2):
          xx=s*(2.35+.36*(k%2));y=1.4+k*.51
          yard(poly(9,.16,.12,xx,y),.018,'green')
      # stone step paths add height and visually tie the hall to its marsh foundations
      for s in(-1,1):box('stone',(s*2.1,5.6,0),(.4,2.5,.35))
    if t>1:
      for k in range(5+t):
        yy=-1.75+k*.72
        yard([(0,yy-.17),(.18,yy),(0,yy+.17),(-.18,yy)],.023,'green')
      for side in (-1,1):
        beam('wetstone',(side*1.85,-2.5,.027),(side*1.85,3.2,.027),.07,.014)
    for s in(-1,1):arcade(s,t,W,ht)
    # distinct roof structure per growth tier; visible front lintels above actors.
    if t==1:
      for y in [5.42,6.75,7.9]:
        beam('wood',(-W,y,ht-.1),(0,y,ht+.90),.25);beam('wood',(0,y,ht+.90),(W,y,ht-.1),.25)
      beam('wood',(-W,5.35,ht-.26),(W,5.35,ht-.26),.30)
      for j in range(8):beam('wood',(-W,5.35+j*.36,ht-.10),(W,5.35+j*.36,ht-.10),.09)
    else:
      beam('trim',(-W,6.85,ht),(W,6.85,ht),.30,.40)
      for s in(-1,1):
        box('stone',(s*(W-.5),7.2,0),(1.35,.42,ht))
        banner_safe(15,s*1.95,5.67,ht-.55,.82+.17*t,1.18+.15*t)
    # Plinth/seat coordinates are exact S1 standard. Sculpted crocodile arms frame the sitter.
    slab(rect(1.22,1.42,0,4.2),0,.32,'trim');slab(rect(1.08,1.08,0,4.25),.32,.40,'stone')
    x,y,z=SEAT;mat='wood' if t==1 else 'wetstone'
    box(mat,(x,y,z-.30),(1.40,1.10,.40))
    box('cloth',(x,y-.05,z+.10),(1.30,1.04,.14))
    box(mat,(x,y+.48,z),(1.40,.28,2.10))
    for side in (-1,1):box(mat,(x+side*.78,y,z-.17),(.20,1.24,.66))

    for s in(-1,1):crocodile_arm(s,t)
    if t==1:
      for side in (-1,1):banner_safe(15,side*1.60,5.20,3.21,.77,1.08)
      box('wood',(0,5.28,1.05),(1.52,.18,1.60))
      gem(0,4.41,2.34,.40,.45)
    elif t==2:
      box('stone',(0,5.07,1.0),(1.65,.32,1.55));gem(0,4.41,2.36,.55,.62)
      banner_safe(15,0,6.85,ht-.16,1.46,1.26)
    else:
      # Gem-shaped rear aperture, silver facet ribs and blue-white light replacing the old low timber roof.
      plate('trim',0,6.8,3.52,1.54,1.31,.24,4,rot=0)
      gem(0,6.58,3.70,2.35,2.40,.33)
      light('AREA',(0,6.20,3.9),210,(.71,.90,1),1.25,(0,4.1,1.4))
      box('wetstone',(0,5.05,.94),(1.72,.36,1.60))
      gem(0,4.41,2.42,.65,.74)
      for s in(-1,1):
        lathe('silver',s*1.66,4.93,[(.27,0),(.21,.15),(.12,.22),(.17,.78),(.29,.86)],16)
        gem(s*1.66,4.92,1.03,.35,.44,.12)
        lathe('stone',s*2.85,5.4,[(.28,0),(.24,.15),(.18,.18),(.17,1.18),(.35,1.30)],18)
        flames(s*2.85,5.4,1.32,.20)
    # Sculpted mangrove trunks behind open lodge and hall, roots emerging from the water.
    if t<3:
      EXTRA['mangrove']=noise((.055,.049,.026),(.18,.16,.085),.89,5,(4,4,.26),.29)
      EXTRA['canopy']=noise((.042,.10,.040),(.16,.23,.10),.82,6)
      for side in(-1,1):
        for i in range(3+t):
          x=side*(1.25+i*.70); y=8.25+i*.19; z=2.5+.30*(i%3)
          tube('mangrove',[(x,y,-.10),(x+side*.12,y,.72),(x-side*.19,y,z*.70),(x+side*.16,y,z)],[.20,.15,.09,.04],8)
          for j in range(4):
            a=j*PI/2
            tube('mangrove',[(x,y,.69),(x+.25*math.cos(a),y+.25*math.sin(a),.30),(x+.55*math.cos(a),y+.55*math.sin(a),-.10)],[.085,.065,.024],6)
          for j in range(3):
            xx=x+(j-1)*.38;zz=z+.12*(j%2)
            ball('canopy',xx,y,zz,.58,.35,.30,10)
    # Background banks and high reeds emphasize an island marsh, no fake painted silhouettes.
    for s in(-1,1):
      for j in range(4+t):
        x=s*(1.8+j*.52);y=7.65+j*.25;reedbed(x,y,241+j*11+s*23,9)
if __name__=='__main__':main(15,room,lighting)

"""Sableford: the Crown chess court, an original stone king and queen as paired keeps."""
from house_kit import *
import house_kit as H
NAME='Sableford'
GATE=(0,8.9)
GATES=((0,3.8),(0,5.4),(0,6.8))
def pig():H.STYLE.update(stone=(1.25,1.19,1.06),trim=(1.11,1.03,.92),floor=(1.03,.98,.86))
def flagsquare(a,b,y,count):
    # A real two-color chess court, no copied set or board pattern.
    w=2*a/count;d=2*b/count
    for i in range(count):
        for j in range(count):
            box('floor' if (i+j)%2==0 else 'slate',((i+.5)*w-a,(j+.5)*d-b+y,.045),(w-.025,d-.025,.075))
def chesspiece(x,y,r,z,h,queen,rows=2):
    # Both have structurally deliberate chess outlines: circular stone plinth, straight shaft, flared head.
    # Queen's crown is a ring of pointed gold prongs; king has an entirely different wide cross-shaped finial.
    if queen:
        nr=[(1.17,0),(1.17,.045),(1.03,.075),(.85,.10),(.83,.16),(.83,.44),(.79,.60),(.79,.70),(1.02,.73),(1.13,.80),(1.13,.86),(.93,.90)]
    else:
        nr=[(1.25,0),(1.25,.055),(1.10,.078),(.93,.10),(.88,.15),(.88,.43),(.88,.60),(1.08,.65),(1.12,.71),(.93,.76),(.93,.80),(1.18,.84),(1.18,.89),(.89,.91)]
    mat='stone' if not queen else 'slate'
    lathe(mat,x,y,[(r*a,z+h*t) for a,t in nr],36)
    for f,q in ((.115,1.02),(.44,.92 if not queen else .87),(.73,1.10)):
        lathe('trim',x,y,[(q*r,z+h*f),(q*r,z+h*f+.17),(r*.87,z+h*f+.26)],36,False)
    for f in np.linspace(.22,.61,rows):
        for a in(-2.35,-1.55,-.65,.0):
            rr=r*(.88 if not queen else .83)
            window(x+rr*math.cos(a),y+rr*math.sin(a),z+h*f,max(.22,.32*r),max(.55,h*.12),a)
    if queen:
        # Dark head and distinct crown of nine gilded spear-leaf prongs.
        lathe('roof',x,y,[(r*.94,z+h*.89),(r*.81,z+h*.94),(.03,z+h*.99)],28,False)
        for k in range(10):
            a=2*PI*k/10;xx=x+r*1.04*math.cos(a);yy=y+r*1.04*math.sin(a)
            lathe('gold',xx,yy,[(r*.16,z+h*.855),(r*.09,z+h*.97),(r*.19,z+h*1.012),(.025,z+h*1.075)],8,False)
            ball('gold',xx,yy,z+h*1.06,r*.10)
        ball('gold',x,y,z+h*1.035,r*.24)
    else:
        # King chest-shaped manor roof reads light in house color, wide square cross at the peak.
        lathe('roof',x,y,[(r*1.07,z+h*.86),(r*.9,z+h*.93),(r*.52,z+h*.98),(.03,z+h*1.0)],28,False)
        box('gold',(x,y,z+h*.96),(r*.32,r*.28,h*.17))
        box('gold',(x,y,z+h*1.045),(r*1.30,r*.31,h*.045))
        box('trim',(x,y,z+h*.96),(r*.72,r*.72,h*.025))
    for a in(-PI/2,0):window(x+r*.87*math.cos(a),y+r*.87*math.sin(a),z+h*.12,r*.55,h*.16,a,'ember')
def connector(y,w,d,z,h):
    box('stone',(0,y,z),(w,d,h))
    for k in range(max(3,int(w/1.0))):
        x=((k+.5)/max(3,int(w/1.0))-.5)*w
        window(x,y-d/2,z+.6,max(.29,min(.68,w*.10)),h*.68,-PI/2,'glow')
    gable(0,y,w,d,z+h,max(1.1,h*.48),0,.28,'roof','stone')
def small_original(level):
    from house_small import hut,fence
    pig();n=level;a,b=((5.3,3.7),(7.5,5.25),(9.4,6.7))[n-1];P=rect(a,b);yard(P,.02,'grass')
    if n==1:fence(P,1.05,gap=(0,),gate=1.35)
    else:ring_wall(P,0,1.65 if n==2 else 2.5,.65,gap=(0,),gate=1.55)
    flagsquare(a*.80,b*.72,-.5,5 if n==1 else 6)
    r=(.87,1.18,1.65)[n-1];h=(4.4,5.6,8.4)[n-1];gap=(1.7,2.45,3.10)[n-1]
    connector(1.0,gap*2,2.15 if n==1 else 2.7,.12,1.75 if n==1 else 2.7 if n==2 else 3.4)
    chesspiece(-gap,1.0,r,.10,h,False,1 if n==1 else 2)
    chesspiece(gap,1.0,r*.81,.10,h*.68 if n<3 else h*.76,True,1 if n==1 else 2)
    hut(a-1.0,-b+1.0,2.2,1.6,1.35,1,rm='thatch',mat='stone')
    if n>1:lion(-a+1.2,-b+.9,.1,.40 if n==2 else .57,'gild')
    if n==3:arch(0,-b,0,2.2,2.8,1.,3.6,4.0,glow=False)
def castle_original(size):
    pig();s=size;v=lambda *a:a[s-1];a,b=13.6,8.65;P=rect(a,b)
    yard(P,.03,'floor');flagsquare(11.3,7.05,-.55,8)
    ring_wall(P,0,v(2.7,3.55,4.3),.82,gap=(0,),gate=2.3)
    r=v(2.3,3.25,3.85);gap=v(4.3,5.4,6.25);h=v(13.3,20.4,30.0)
    connector(3.0,gap*2-1.2,4.6,.18,v(4.3,6.9,9.6))
    chesspiece(-gap,2.8,r,.10,h,False,rows=v(2,3,4))
    chesspiece(gap,2.8,r*.90,.10,h*.82,True,rows=v(2,3,4))
    arch(0,-8.6,0,2.9,3.7,1.25,5.1,v(4.4,5.0,5.7),glow=False)
    for side in(-1,1):
        lion(side*4.0,-7.0,.12,v(.62,.85,1.0),'gild')
        brazier(side*6.0,-7.0,.14,v(.48,.62,.75))
        if s>1:hall(side*10.4,-3.0,4.9,3.1,.10,v(0,3.7,5.0),v(0,2.55,3.5),ww=.46,wh=1.5)
        if s==3:flag(side*10.5,3.8,8.4,2.6,1.9,.9)

def small(level):
    from house_small import hut,fence,patch
    pig();n=level;a,b=((5.3,3.7),(7.5,5.25),(9.4,6.7))[n-1];P=rect(a,b);yard(P,.02,'grass')
    if n==1:
        fence(P,1.05,gap=(0,),gate=1.4)
        box('stone',(-.65,1.05,.1),(4.05,4.0,3.15))
        pyramid(-.65,1.05,4.05,4.0,3.25,2.45,.22,fin=False,prof=((1,0),(.7,.48),(.32,.86),(.025,1)))
        window(-.65,-.97,.45,.85,1.75,-PI/2)
        box('trim',(-.65,1.05,3.17),(4.4,4.35,.16))
        hut(3.85,1.25,2.3,2.85,1.45,1.0,PI/2,rm='thatch',mat='stone')
        patch(-3.1,-2.2,2.6,1.6);return
    if n==2:
        ring_wall(P,0,1.95,.67,gap=(0,),gate=1.55)
        hall(0,2.8,11.2,3.4,.05,4.35,3.2,ww=.5,wh=1.65)
        hut(-4.7,-1.8,4.3,3.0,2.3,1.4,rm='roof',mat='stone')
        hut(4.6,-1.8,4.2,3.0,2.1,1.45,rm='thatch',mat='stone')
        patch(0,-2.6,2.7,2.4);return
    ring_wall(P,0,2.55,.72,gap=(0,),gate=1.7)
    sqtower(-5.1,3.0,4.5,0,9.25,4.75,head=False,win=True,b=4.7)
    # Only the bases of the future chess towers and a few laid stone tiles.
    for x,r,mat in((-1.4,1.65,'stone'),(5.1,2.35,'slate')):
        lathe(mat,x,-2.8 if x<0 else 2.4,[(r*1.13,.04),(r*1.15,.55),(r,.95),(r,1.55)],28)
    for i in range(4):
        for j in range(2):box('slate' if (i+j)%2 else 'floor',(.15+i*1.25,-2.85+j*1.05,.055),(1.22,1.02,.1))
    arch(0,-b,0,2.35,2.8,1.1,4.0,3.9,glow=False)
def castle(size):
    if size==3:return castle_original(size)
    pig();s=size;a,b=13.6,8.65;P=rect(a,b);yard(P,.03,'floor');flagsquare(11.25,6.9,-.6,8);ring_wall(P,0,2.75 if s==1 else 3.5,.82,gap=(0,),gate=2.3)
    r=2.65 if s==1 else 3.35;h=15.6 if s==1 else 23.4
    x,y=-5.,2.25;hh=13.2 if s==1 else 23.0
    lathe('stone',x,y,[(r*1.22,.1),(r*1.22,.75),(r*.95,1.5),(r*.88,2.25),(r*.88,hh*.65),(r*1.03,hh*.72),(r*1.04,hh)],32)
    for f in(.26,.52):
        for a0 in(-2.3,-1.55,-.5,0):window(x+r*.88*math.cos(a0),y+r*.88*math.sin(a0),hh*f,.55,hh*.16,a0)
    if s==1:
        for a0 in np.linspace(0,2*PI,8,endpoint=False):
            box('beam',(x+r*1.16*math.cos(a0),y+r*1.16*math.sin(a0),hh-.4),(.25,.25,2.7))
        lathe('timber',x,y,[(r*1.18,hh+1.95),(r*1.18,hh+2.21)],32)
    else:
        lathe('roof',x,y,[(r*1.07,hh),(r*.88,hh+1.1),(r*.48,hh+1.7),(.08,hh+1.9)],32,True)
    if s==1:
        # The second tower exists only as a low circular foundation around the
        # old smaller queen statue; the completed king dominates L4.
        drum(5.9,2.5,2.1,.05,4.25,head=None,rows=1,batter=.10,mat='slate')
        for xx in(4.4,7.4):box('beam',(xx,2.5,4.23),(.3,.3,2.35))
        box('beam',(5.9,2.5,6.3),(3.4,.32,.30))
        hall(-.2,3.2,6.9,3.65,.1,4.1,2.7,ww=.5,wh=1.6)
    else:
        # The queen's masonry shaft has reached usable height, but her
        # elaborate open gold crown is not complete: one plain domed cap
        # with a ring of scaffolding will be replaced by L6's chess crown.
        x,y,q,z=5.9,2.7,3.0,.10;hh=13.6
        lathe('slate',x,y,[(q*1.17,z),(q,z+.55),(q*.89,z+1.9),(q*.89,z+hh),(q*1.02,z+hh+.5)],32)
        for f in(.20,.48,.75):
            for a0 in(-2.35,-1.55,-.55,.0):window(x+q*.9*math.cos(a0),y+q*.9*math.sin(a0),z+hh*f,.62,hh*.17,a0)
        dome(x,y,q*.99,z+hh+.5,2.4,8,mat='roof',fin='stone')
        for k in range(8):
            a0=k*PI/4;px=x+q*1.10*math.cos(a0);py=y+q*1.10*math.sin(a0)
            box('beam',(px,py,z+hh-.15),(.22,.22,3.15))
        lathe('timber',x,y,[(q*1.16,z+hh+2.1),(q*1.16,z+hh+2.4)],32,False)
        connector(3.0,9.6,4.35,.12,5.5)
    arch(0,-8.65,0,2.9,3.7,1.2,5.0,4.85,glow=False)
    lion(-4.2,-6.8,.12,.72 if s==1 else .92,'stone')
    box('stone',(5.65,-7,.10),(.95,.95,.60))
    if s==2:hall(-10.55,-3.35,4.9,3.15,.08,3.85,2.7,ww=.45,wh=1.5)

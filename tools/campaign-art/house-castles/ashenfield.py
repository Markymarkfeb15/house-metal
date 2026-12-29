"""Ashenfield: a round Crimson chapel crowned by one immense lance."""
from house_kit import *
import house_kit as H
NAME='Ashenfield'
GATE=(0,8.7)
GATES=((0,4.1),(0,5.8),(0,7.3))
def pigment():H.STYLE.update(stone=(1.23,.94,.72),trim=(1.16,.83,.60),floor=(1.06,.88,.70))
def chapel(x,y,r,z,h,rh,lantern=False):
    # Low rotunda with arched pilasters around the warm chapel windows.
    lathe('stone',x,y,[(r*1.06,z-.1),(r,z+.45),(r,z+h-.55),(r*1.08,z+h-.22),(r*1.08,z+h)],32)
    n=12 if r>3 else 8
    for k,a in enumerate(np.linspace(0,2*PI,n,endpoint=False)):
        if k%2==0 or r>3:
            window(x+r*math.cos(a),y+r*math.sin(a),z+.5,.35 if r<3 else .55,h*.55,a,'glow')
            lathe('trim',x+r*.99*math.cos(a+.20),y+r*.99*math.sin(a+.20),[(.14,z),(.16,z+h-.35),(.22,z+h-.18)],8)
    cone(x,y,r*1.12,z+h,rh,32,finial=False)
    if lantern:lathe('gold',x,y,[(.10,z+h+rh-.1),(.18,z+h+rh+.3),(.03,z+h+rh+.8)],10,False)
def small(level):
    from house_small import fence,hut,hay
    pigment();n=level
    if n==1:
        P=poly(12,5.4,4.0,0,.1);fence(P,1.05,gap=(0,),gate=1.05);yard(P,.02,'grass')
        chapel(-1.7,.9,2.35,0,3.0,2.7,True);hut(2.7,1.45,2.8,2.2,1.8,1.2,rm='thatch')
        box('sand',(0,-2.8,.02),(1.25,1.9,.10));hay(3.5,-1.9,.62);return
    a,b=(7.5,5.5) if n==2 else (9.8,7.0);P=poly(14,a,b,0,0);yard(P,.08);ring_wall(P,0,2.0 if n==2 else 3.1,.68,gap=(0,),gate=1.35 if n==2 else 1.7)
    chapel(0,1.1,3.8 if n==2 else 4.5,0,4.0 if n==2 else 5.1,2.6 if n==2 else 3.1)
    T=6.8 if n==2 else 11.4
    rtower(0,2.8,1.6 if n==2 else 1.85,0,T,rh=4.6 if n==2 else 5.1,fl=n==3,ban=1.8 if n==2 else 2.5)
    hut(5.5 if n==3 else 4.8,-.4,2.6,2.4,2.0,1.6,rm='thatch')
    if n==3:arch(0,-6.9,0,1.9,2.9,1.0,3.2,4.4)
    else:box('beam',(0,-5.55,2.1),(3.1,.35,.34));banner(0,-5.75,2.1,1.1,1.0)
def castle(size):
    pigment();s=size;lv=lambda *v:v[s-1]
    P=poly(16,12.9,8.5,0,.1);yard(P,.12);ring_wall(P,0,lv(3.6,4.3,5.3),.9,gap=(0,),gate=2.3,ban=(0,7,9))
    arch(0,-8.45,0,2.6,3.9,1.3,4.3,lv(5.8,6.5,7.5))
    # Chapel is kept broad and low; the single tower dominates.
    chapel(0,1.0,lv(5.6,6.5,7.2),0,lv(5.6,7.1,8.0),lv(3.0,3.8,4.5))
    for i in(-1,1):
        chapel(i*7.8,1.3,lv(2.4,2.7,3.0),0,lv(3.7,4.2,5.2),lv(1.7,2.2,2.5))
        hall(i*4.8,-3.6,4.5,2.6,0,lv(3.5,4.5,5.3),2.5,rot=i*.35,ww=.44,wh=1.5)
        tent(i*9.3,-4.6,1.2,3.3)
    x,y=0,2.4;z=lv(14.2,21.0,30.3);r=lv(2.6,2.9,3.1)
    lathe('stone',x,y,[(r*1.14,0),(r,2.3),(r,z-1.6),(r*1.09,z-1.2),(r*1.09,z)],40)
    for k in range(lv(2,4,6)):
        zz=z-3.1-k*3.0
        if zz<8:continue
        for a in np.linspace(-PI,.3,7):window(x+r*math.cos(a),y+r*math.sin(a),zz,.52,1.7,a)
        lathe('trim',x,y,[(r*1.02,zz-.55),(r*1.04,zz-.42),(r*1.02,zz-.22)],40,False)
    lathe('stone',x,y,[(r,z),(r*1.12,z+.45),(r*1.12,z+1.1)],40);crenels(x,y,r*1.1,z+1.1,18,.65,.34)
    cone(x,y,r*1.12,z+1.15,lv(6.8,8.2,11.2),36)
    flag(x,y,z+1.15+lv(6.8,8.2,11.2)+.5,2.3,2.0,1.0);banner(x,y-r-.08,z-1.65,1.8,lv(3.2,4.4,6.3),off=.25)
    if s>1:
        # Two lantern-lined ceremonial approaches; no second tower.
        for i in(-1,1):
            for yy in(-5.1,-2.4):brazier(i*2.9,yy,0,.6)
        arcade((-9.6,5.6),(9.6,5.6),0,lv(0,3.0,4.2),8,.8,lit=False)
    if s==3:
        for k in range(8):
            a=math.tau*k/8;spike(x+(r*1.04)*math.cos(a),y+(r*1.04)*math.sin(a),z+1.4,2.6,.27,'trim')
        banner(0,-6.2,7.0,2.0,4.2,off=.15)

# Thornwall's castle between the two halves of the black ship, all six levels: LEVEL=1..6 python thornwall_castle.py out-prefix [snow 0|1] [ppu] [samples]
# Level 6 is `castle` in hall_sites2.py as it was. Below it (HOUSE_CASTLES.md, "The climb") the castle is house_rise.py's thornwall and the ship comes in slowly:
# none at levels 1 and 2, the bow lies on the bank at 3 and leans on the wall at 4, the stern joins it at 5, both bare, and only at 6 the raven, the sail, the gold and the anchor.
# Then: python pack_house_castles.py <dir> Thornwall && python thornwall_flag.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hall_sites as HS
from hall_sites import *
import hall_sites2 as Z,house_rise as R
Y=Z.thornwall;grand=Y.castle
def wreck(q,p,k,n):
    # one half of the ship, bare: q is -1 for the stern, 1 for the bow
    S=[(-17,3.5,10.4,4.2),(-14.5,4.6,9.6,1.8),(-9.5,5.5,8.2,.4),(-3,5.9,7.4,0),(0,5.9,7.3,0)] if q<0 else [(0,5.8,7.3,0),(3,5.7,7.4,0),(9,4.8,8.2,.4),(13.5,3.2,9.6,1.9),(17,1.5,11.4,4.6),(19.2,.18,12.8,8.0)]
    g=np.random.default_rng(3+q)
    with Z.pose(p,6,-q*3.5,0,k):
        Y.hull(S);D=S if q<0 else S[:-1]
        if n>3:yard([(x,-w*.93) for x,w,h,z in D]+[(x,w*.93) for x,w,h,z in D][::-1],6.6,'plank')
        else:
            yard([(x,-w*.80) for x,w,h,z in D]+[(x,w*.80) for x,w,h,z in D][::-1],3.2,'plank');[rod('hullb',(x,-5.2+.25*x,7.2),(x,5.2-.25*x,7.2),.3,6) for x in np.arange(1.5,12,2.6)]
        add('black',[(0,5.5*math.copysign(abs(t)**.55,t),.4+6.6*abs(t)**2.1) for t in np.linspace(-1,1,15)],[tuple(range(15)),tuple(range(14,-1,-1))])
        for t in np.linspace(-1,1,17):y=5.85*np.sign(t)*abs(t)**.55;z=.1+7.2*abs(t)**2.1;rod('hullb' if g.random()>.4 else 'hull',(0,y,z),(-q*(1.0+2.6*g.random()),y*.99,z+.3),.27,4)
        if n>4 and q<0:x0,x1,w,h,z=-16.6,-8.6,8.6,4.4,6.6;box('hullb',((x0+x1)/2,0,z),(x1-x0,w,h));box('plank',((x0+x1)/2,0,z+h),(x1-x0+.4,w+.4,.24));[window(u,-w/2-.02,z+1.2,1.0,1.9,-PI/2,'black') for u in(-15,-12.6,-10.2)]
        if n>4 and q>0:tube('hullb',[(8,0,6.4),(8.5,0,13),(9.0,0,19.0)],[.78,.66,.5],12);rod('hullb',(8.9,-4.4,16.6),(8.9,4.4,17.4),.34,8)
def castle():
    n=LV
    if n==6:grand();return
    R.flag=lambda *a,**k:None  # the game flies its flag from the tallest roof
    with own():
        if n<3:R.thornwall(n);return
        if n==3:
            R.thornwall(3);k=.46;e=9.6;wreck(1,(e+.6*k,-.4,-1.0*k),k,n);Y.bank(1,e,k);rocks(e+8*k,-5.0*k,5*k,1.2*k,10,.5,7,'stone');[rod('beam',(e+x*k,-8.2*k,0),(e+x*k-.3,-4.6*k,5.6*k),.2,6) for x in(4,9,14)];return
        w=14*(.86,.94)[n-4];k=(.62,.70)[n-4];q=.78
        with Z.squeeze(q,.95,5.6,(14,19)[n-4]):
            with at(0,0,0,(.86,.94)[n-4]):R.thornwall(n)
        e=w*q
        if n>4:wreck(-1,(-e+.9*k,-.2,-1.1*k),k,n);Y.bank(-1,e,k)  # the stern comes last
        wreck(1,(e-.9*k,-.2,-1.1*k),k,n);Y.bank(1,e,k)
        for x,y,rx,ry,m,sz,sd in((-e-.4,-5.6*w/14,2.6,1.7,18,.9,4),(e+.4,-5.6*w/14,2.8,1.8,22,1.0,5),(-e-8*k,-5.4*k,6*k,1.4*k,12,.8,6),(e+9*k,-4.6*k,6*k,1.4*k,14,.8,7)) if n>4 else ((e+.4,-5.6*w/14,2.8,1.8,22,1.0,5),(e+9*k,-4.6*k,6*k,1.4*k,14,.8,7)):rocks(x,y,rx,ry,m,sz*w/14,sd,'stone')
Y.castle=castle
if __name__=='__main__':sys.argv[1:1]=['thornwall','castle'];HS.main(vars(Z))

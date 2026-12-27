"""Site-specific native castle architecture, northern 25 sites.
Each recipe specifies a new structural plan, not a geometric transform of
another castle. Coordinates independent of owner and fixed to the site.
"""
import re,math

IDS=(15,20,25,35,37,40,45,50,51,54,57,61,63,64,66,68,72,74,75,76,81,84,85,89,90)
def slug(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def rectangle(x,z):return [(-x,-z),(x,-z),(x,z),(-x,z)]
def octagon(x,z,k=2.4):return [(-x+k,-z),(x-k,-z),(x,-z+k),(x,z-k),(x-k,z),(-x+k,z),(-x,z-k),(-x,-z+k)]
def flag(c,x,z,y):c.flag(x,z,y)
def finish(c,r,p,g,first):
 return c.finish(p,g,r['concept'],turn=r['gateTurn'],firstGate=first)

def thornwall(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.4,-6.4),(12.4,-6.4),(12.4,6.5),(-12.4,6.5)]
 # Three connected, alternating tall narrow roofs along one long curtain.
 c.keep(-4.9,-1.0,11.0,3.9,0,4.4,'gable',3.0,'x',2);flag(c,-4.9,-1,7.4)
 c.stage=2;c.polywalls(p,gate=2,h=2.6);c.gate(0,6.5,3,3.9)
 c.keep(6.3,-1.3,8.4,4.3,0,5.0,'gable',3.2,'x',2)
 for x in (-10.8,10.8):c.squaretower(x,-4.7,2.75,0,6.1,'gable',2.8)
 c.stage=3;c.squaretower(0,-3.7,3.3,0,10.8,'gable',3.6);c.squaretower(10.55,4.8,2.8,0,5.7,'gable',2.5);flag(c,0,-3.7,14.4)
 return finish(c,r,p,[0,6.5],[-4.9,.95])

def kingsrest(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.4,-6.3),(-8.0,-7.45),(1.9,-6.3),(11.8,-5.8),(12.4,6.6),(-12.4,6.6)]
 # Long rising terraces, capped by a terminal tower on the highest western ledge.
 rock=[(-12.6,-6.7),(-8.8,-7.7),(-4.0,-6.6),(-3.1,-2.4),(-9.6,1.5),(-12.1,-.5)]
 c.rockterrace(rock,0,2.25,[(-12,-6.2),(-8.6,-7.1),(-4.6,-6.2),(-3.7,-2.3),(-9.5,.5),(-11.6,-.6)])
 c.keep(-7.9,-3.7,5.4,3.9,2.25,4.1,'gable',2.4,'x',1);flag(c,-7.9,-3.7,8.75)
 c.stage=2;c.rockterrace([(-3.6,-5.4),(4.5,-6.2),(8.4,-2.8),(5.3,1.8),(-3.0,1.2)],0,1.2)
 c.keep(3.3,-2.0,7.5,3.5,1.2,3.8,'gable',2.25,'x',1)
 c.polywalls(p,gate=4,h=2.5,width=.64);c.gate(0,6.6,3,3.5)
 c.wall((-10.8,-2.2),(-4.1,-2.5),1.6,2.25,width=.58)
 c.stage=3;c.squaretower(-9.2,-4.5,3.4,2.25,9.0,'gable',3.0);c.squaretower(9.3,1.1,3.0,0,5.7,'gable',2.0);flag(c,-9.2,-4.5,14.25)
 return finish(c,r,p,[0,6.6],[-7.9,-1.75])

def windmere(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-11.9,-5.5),(-8.9,-6.9),(8.9,-6.9),(11.9,-5.5),(11.9,6.4),(-11.9,6.4)]
 # Gold dome citadel rises from stacked, pale rock temple terraces.
 c.rockterrace([(-9.3,-6.5),(9.3,-6.5),(11,-2.2),(8.8,3.0),(-8.8,3.0),(-11,-2.2)],0,1.35)
 c.box(c.light,0,-2.2,7.6,5.0,1.35,2.0);c.roundtower(0,-2.2,3.15,2.0,5.4,'dome',2.3);flag(c,0,-2.2,9.9)
 c.stage=2;c.keep(-6.9,-1.8,4.2,4.8,1.35,4.3,'flat',levels=2);c.keep(6.9,-1.8,4.2,4.8,1.35,4.3,'flat',levels=2)
 c.polywalls(p,gate=4,h=2.45);c.gate(0,6.4,3,3.8)
 for x in (-10.1,10.1):c.roundtower(x,4.25,1.55,0,4.7,'dome',1.15)
 c.stage=3;c.roundtower(-5.6,-4.0,1.85,5.65,3.6,'dome',1.5);c.roundtower(5.6,-4.0,1.85,5.65,3.6,'dome',1.5);c.box(c.light,0,-2.2,3.6,3.6,9.75,10.15);c.roundtower(0,-2.2,1.45,10.15,2.5,'dome',1.5);flag(c,0,-2.2,14.25)
 return finish(c,r,p,[0,6.4],[0,.97])

def elderwood(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-9.0,-3.5),(-6.7,-8.4),(0,-9.0),(6.7,-8.4),(9.0,-3.5),(9.0,7.1),(5.1,7.1),(5.1,4.2),(-5.1,4.2),(-5.1,7.1),(-9.0,7.1)]
 # Crescent court wraps an open southern plaza with paired moon domes.
 c.keep(0,-5.4,8.0,3.6,0,4.0,'gable',2.5,'x',1);flag(c,0,-5.4,6.5)
 c.stage=2;c.keep(-7.1,0,3.0,9.0,0,4.5,'flat',levels=2);c.keep(7.1,0,3.0,9.0,0,4.5,'flat',levels=2)
 for x in (-7.1,7.1):c.roundtower(x,-5.3,1.65,0,7.0,'dome',1.4)
 c.polywalls(p,gate=7,h=2.4);c.gate(0,4.2,3,3.5)
 c.stage=3;c.roundtower(0,-5.6,2.45,4.0,3.6,'dome',2.0);c.roundtower(-7.1,4.25,1.4,4.5,2.2,'dome',1.25);c.roundtower(7.1,4.25,1.4,4.5,2.2,'dome',1.25);flag(c,0,-5.6,9.8)
 return finish(c,r,p,[0,4.2],[0,-3.6])

def marshgate(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.2,-6.65),(12.2,-6.65),(12.2,6.45),(-12.2,6.45)]
 # Separate mountain masses joined high above an open gap, not a stretched hall.
 for s in (-1,1):
  c.rockterrace([(s*3.5,-5.4),(s*11.9,-6.75),(s*12.2,-1.8),(s*9.5,2.8),(s*4.1,2.1)] if s==1 else list(reversed([(s*3.5,-5.4),(s*11.9,-6.75),(s*12.2,-1.8),(s*9.5,2.8),(s*4.1,2.1)])),0,2.2)
 c.keep(-7.6,-2.0,5.0,4.1,2.2,5.0,'gable',2.2,'z',2);flag(c,-7.6,-2.0,9.4)
 # Both complete halls and connecting gallery belong to the original first-stage
 # mountain-bridge identity. Expansion adds the perimeter, then upper domes.
 c.keep(7.6,-2,5.0,4.1,2.2,5.0,'gable',2.2,'z',2)
 c.box(c.stone,0,-2.6,10.6,2.15,5.7,7.45);c.roof_gable(0,-2.6,2.45,11,7.45,1.25,'x')
 # Stone-paved central forecourt and approach, keeping the lower gap open.
 c.box(c.shade,0,-.2,8.4,4.5,0,.12)
 for iz in range(5):
  for ix in range(8):
   c.box(c.light if (ix*3+iz)%5<2 else c.stone,-3.675+ix*1.05,-2.0+iz*.9,1.015,.865,.12,.18)
 # A shallow stair tucked into each terrace's front face leads to its existing door.
 for x in (-7.6,7.6):
  for k in range(5):
   c.box(c.light if k%2==0 else c.stone,x,2.14-k*.37,1.48,.45,0,.44*(k+1))
 # Real projecting sill and framed lancets on the covered connecting gallery.
 c.box(c.light,0,-1.49,10.2,.14,5.70,5.84)
 for x in (-3.4,-1.7,0,1.7,3.4):
  c.archpanel(x,-1.525,5.95,.34,.21,.63)
 c.stage=2;c.polywalls(p,gate=2,h=2.35);c.gate(0,6.45,3,3.6)
 c.stage=3
 for x in (-7.6,7.6):c.roundtower(x,-3.8,1.5,7.2,3.25,'dome',1.3)
 flag(c,7.6,-3.8,11.75)
 return finish(c,r,p,[0,6.45],[-7.6,.05])

def southwatch(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=octagon(9.2,8.6,1.65)
 c.keep(-1.8,-1.6,6.2,11.3,0,4.4,'gable',3.15,'z',2);flag(c,-1.8,-1.6,7.55)
 c.stage=2;c.polywalls(p,gate=4,h=2.7);c.gate(0,8.6,3,4.2,roof='gable')
 for x in (-6.7,6.7):c.squaretower(x,5.3,2.7,0,6.9,'gable',2.4)
 c.keep(5.0,-3.35,3.2,5.6,0,3.9,'gable',2.1,'z',1)
 c.stage=3;c.squaretower(-4.5,-5.3,3.7,0,10.4,'gable',2.7);c.keep(.0,-2.7,4.5,3.6,4.4,3.5,'gable',2.1,'x',1);flag(c,-4.5,-5.3,13.1)
 return finish(c,r,p,[0,8.6],[-1.8,4.05])

def crowfield(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(9.4,8.7)
 c.keep(0,-3.3,7.9,5.3,0,5.7,'flat',levels=2);flag(c,0,-3.3,6.5)
 c.stage=2;c.keep(-5.8,-.5,3.4,7.1,0,4.7,'gable',2.4,'z',2);c.keep(5.8,-.5,3.4,7.1,0,4.7,'gable',2.4,'z',2)
 c.polywalls(p,gate=2,h=3.0);c.gate(0,8.7,3.2,4.6)
 for x in (-7.9,7.9):
  for z in (-7.1,7.1):c.squaretower(x,z,2.5,0,6.5,'flat')
 c.stage=3;c.keep(0,-3.3,5.65,4.0,5.7,4.8,'flat',levels=2);c.squaretower(-3.1,-4.9,2.4,5.7,6.1,'flat');c.squaretower(3.1,-4.9,2.4,5.7,6.1,'flat');flag(c,0,-3.3,11.3)
 return finish(c,r,p,[0,8.7],[0,-.65])

def pinebarrow(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily'])
 p=[(-4.0,-8.8),(4.0,-8.8),(4.0,-4.5),(9.0,-4.5),(9.0,3.8),(4.1,3.8),(4.1,8.65),(-4.1,8.65),(-4.1,3.8),(-9.0,3.8),(-9.0,-4.5),(-4.0,-4.5)]
 c.keep(0,0,4.5,9.1,0,4.3,'gable',2.0,'z',1);flag(c,0,0,6.3)
 c.stage=2;c.keep(-4.05,-.4,5.6,3.9,0,4.25,'gable',2.0,'x',1);c.keep(4.05,-.4,5.6,3.9,0,4.25,'gable',2.0,'x',1)
 c.polywalls(p,gate=6,h=2.4);c.gate(0,8.65,3,3.6)
 c.stage=3;c.squaretower(0,-1.1,3.65,4.3,5.9,'flat');c.keep(0,-6.25,4.0,3.1,0,3.0,'gable',1.6,'x',1);flag(c,0,-1.1,11.0)
 return finish(c,r,p,[0,8.65],[0,4.55])

def coldwater(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=octagon(8.2,8.4,1.8)
 c.squaretower(-1.8,-3.4,5.4,0,7.0,'gable',3.1);flag(c,-1.8,-3.4,10.1)
 c.stage=2;c.polywalls(p,gate=4,h=2.0);c.gate(0,8.4,3.0,3.2)
 c.keep(4.3,-1.5,3.35,5.7,0,3.4,'gable',1.9,'z',1);c.keep(-4.8,4.8,3.6,2.8,0,2.9,'gable',1.5,'x',1)
 c.stage=3;c.squaretower(-1.8,-3.4,3.55,7.0,5.1,'gable',2.4);c.squaretower(6.3,5.5,2.45,0,5.5,'flat');flag(c,-1.8,-3.4,14.5)
 return finish(c,r,p,[0,8.4],[-1.8,-.7])

def stonebrook(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-9.1,-8.55),(9.2,-8.55),(9.2,-1.0),(1.15,-1.0),(1.15,8.5),(-9.1,8.5)]
 c.keep(-5.9,-.6,4.2,12.2,0,4.0,'gable',2.2,'z',1);flag(c,-5.9,-.6,6.2)
 c.stage=2;c.keep(2.3,-5.55,10.6,3.7,0,4.1,'gable',2.3,'x',1)
 c.polywalls(p,gate=4,h=2.4);c.gate(-3.975,8.5,3,3.4)
 c.stage=3;c.squaretower(-5.8,-5.0,3.6,4.0,5.7,'flat');c.squaretower(7.2,-5.3,2.5,0,6.8,'gable',2.0);flag(c,-5.8,-5.0,10.5)
 return finish(c,r,p,[-3.975,8.5],[-5.9,5.5])

def hearthwick(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.7,-6.25),(12.7,-6.25),(12.7,6.05),(-12.7,6.05)]
 c.rockterrace([(-12.6,-5.8),(-8.1,-7.4),(3.6,-6.4),(11.5,-5.1),(12.2,-.5),(6.1,2.0),(-9,1.1)],0,1.45)
 c.keep(-4.7,-2.1,10.1,4.1,1.45,4.2,'gable',2.55,'x',1);flag(c,-4.7,-2.1,8.2)
 c.stage=2;c.keep(6.4,-2.15,7.0,4.1,1.45,4.1,'gable',2.15,'x',1)
 c.polywalls(p,gate=2,h=2.4);c.gate(0,6.05,3,3.5)
 c.stage=3;c.squaretower(-10.2,-3.4,2.7,1.45,7.4,'flat');c.squaretower(9.9,-3.5,2.7,1.45,6.8,'gable',2.1);flag(c,-10.2,-3.4,9.65)
 return finish(c,r,p,[0,6.05],[-4.7,-.05])

def brackenfield(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(9.2,8.45)
 c.keep(0,-1.4,4.7,10.7,0,4.4,'gable',2.5,'z',1);flag(c,0,-1.4,6.9)
 c.stage=2;c.polywalls(p,gate=2,h=2.4);c.gate(0,8.45,3,3.5)
 # Two independent courtyards divided by a cross-connected long ward.
 c.keep(-6.0,-4.75,3.45,3.9,0,3.55,'gable',1.8,'x',1);c.keep(6.0,-4.75,3.45,3.9,0,3.55,'gable',1.8,'x',1)
 for x in (-3.3,3.3):c.wall((x,-7.65),(x,4.5),1.85,width=.5)
 c.stage=3;c.squaretower(-6.4,5.4,2.6,0,6.1,'flat');c.squaretower(6.4,5.4,2.6,0,6.1,'flat');c.keep(0,-3.9,4.0,3.5,4.4,3.6,'gable',2.0,'x',1);flag(c,0,-3.9,10)
 return finish(c,r,p,[0,8.45],[0,3.95])

def oldmill(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-8.6,-8.0),(8.6,-8.0),(9.2,-3.5),(9.2,6.1),(3.0,6.1),(3.0,8.3),(-3.0,8.3),(-3.0,6.1),(-9.2,6.1),(-9.2,-3.5)]
 c.keep(-4.2,-2.5,5.2,6.7,0,3.8,'gable',2.4,'z',1);flag(c,-4.2,-2.5,6.2)
 c.stage=2;c.keep(4.8,-3.0,4.3,5.3,0,3.4,'gable',1.85,'z',1)
 c.polywalls(p,gate=5,h=2.3);c.box(c.stone,0,6.15,4.5,4.1,0,.5);c.gate(0,8.3,3,3.8,.5,'gable')
 c.stage=3;c.squaretower(-5.6,2.7,3.2,0,9.8,'gable',2.6);c.keep(3.5,3.65,5.2,2.3,0,3.2,'gable',1.5,'x',1);flag(c,-5.6,2.7,12.4)
 return finish(c,r,p,[0,8.3],[-4.2,.85])

def birchhollow(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(12.2,6.5)
 c.keep(-6.7,-1.7,5.7,5.1,0,5.15,'gable',3.0,'z',2);flag(c,-6.7,-1.7,8.15)
 c.stage=2;c.keep(6.7,-1.7,5.7,5.1,0,5.15,'gable',3.0,'z',2)
 c.polywalls(p,gate=2,h=2.35);c.gate(0,6.5,3.0,3.4)
 c.keep(0,-4.2,6.6,2.65,0,3.05,'gable',1.6,'x',1)
 c.stage=3;c.squaretower(-6.7,-2.9,3.3,5.15,4.35,'gable',2.4);c.squaretower(6.7,-2.9,3.3,5.15,4.35,'gable',2.4);flag(c,6.7,-2.9,11.9)
 return finish(c,r,p,[0,6.5],[-6.7,.85])

def wildmere(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily'])
 p=[(-12.1,-6.5),(12.1,-6.5),(12.1,6.5),(6.0,6.5),(6.0,2.6),(-6.0,2.6),(-6.0,6.5),(-12.1,6.5)]
 c.keep(0,-4.2,15.0,3.9,0,4.3,'gable',2.0,'x',1);flag(c,0,-4.2,6.3)
 c.stage=2
 for x in (-8.6,8.6):c.keep(x,0,3.9,8.6,0,3.75,'gable',1.9,'z',1)
 c.polywalls(p,gate=4,h=2.5);c.gate(0,2.6,3,3.5)
 c.stage=3
 for x in (-9.2,9.2):c.squaretower(x,3.6,3.4,0,7.9,'flat')
 c.keep(0,-4.2,5.2,3.0,4.3,4.0,'flat',levels=1);flag(c,0,-4.2,9.1)
 return finish(c,r,p,[0,2.6],[0,-2.25])

def copperhill(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-9.0,-8.5),(1.7,-8.5),(1.7,-5.0),(9.0,-5.0),(9.0,8.6),(-1.3,8.6),(-1.3,5.0),(-9.0,5.0)]
 c.keep(-5.1,-4.3,5.2,5.5,0,4.6,'gable',2.35,'z',2);flag(c,-5.1,-4.3,6.95)
 c.stage=2;c.keep(3.25,-.6,6.8,4.1,0,4.1,'gable',2.4,'x',1)
 c.polywalls(p,gate=4,h=2.4);c.gate(3.85,8.6,3,3.6)
 c.keep(3.3,5.0,5.4,3.1,0,3.3,'gable',1.9,'x',1)
 c.stage=3;c.squaretower(-5.25,-4.4,3.3,4.6,4.3,'flat');c.roundtower(7.15,6.55,1.35,0,7.0,'cone',2.2);flag(c,-5.25,-4.4,9.7)
 return finish(c,r,p,[3.85,8.6],[-5.1,-1.55])

def whitewater(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(12.6,6.35)
 c.keep(0,-1.2,11.7,4.9,0,4.4,'gable',2.3,'x',2);flag(c,0,-1.2,6.7)
 c.stage=2;c.polywalls(p,gate=2,h=2.45);c.gate(0,6.35,3,3.5)
 for x in (-9.5,9.5):c.roundtower(x,-3.65,1.6,0,6.5,'cone',2.25)
 c.keep(-7.4,3.1,4.3,2.45,0,3.15,'gable',1.5,'x',1)
 c.stage=3;c.roundtower(0,-4.25,1.65,0,11.35,'cone',2.75);c.keep(7.5,3.2,4.4,2.55,0,3.2,'gable',1.5,'x',1);flag(c,0,-4.25,14.1)
 return finish(c,r,p,[0,6.35],[0,1.25])

def glenwatch(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(12.4,6.5)
 c.keep(4.4,-2.55,8.5,4.7,0,4.55,'gable',2.6,'x',2);flag(c,4.4,-2.55,7.15)
 c.stage=2;c.polywalls(p,gate=2,h=2.4);c.gate(0,6.5,3,5.0)
 c.keep(-7.0,-.7,5.6,4.6,0,3.55,'gable',2.2,'z',1)
 c.stage=3
 for x in (-3.1,3.1):c.squaretower(x,4.85,2.8,0,8.25,'flat')
 c.squaretower(7.8,-3.3,3.0,4.55,3.0,'gable',1.8);flag(c,-3.1,4.85,9.05)
 return finish(c,r,p,[0,6.5],[4.4,-.2])

def oakford(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=octagon(8.8,8.65,2.0)
 c.keep(-1.0,-2.6,8.0,6.25,0,4.05,'gable',3.25,'x',1);flag(c,-1.0,-2.6,7.3)
 c.stage=2;c.polywalls(p,gate=4,h=2.05,mat=c.wood);c.gate(0,8.65,3,3.15,roof='gable')
 c.keep(-5.8,4.0,3.6,4.55,0,3.3,'gable',2.1,'z',1)
 c.stage=3;c.squaretower(5.9,-4.2,3.6,0,9.15,'gable',2.6);c.keep(4.9,3.55,3.2,3.9,0,3.1,'gable',1.7,'z',1);flag(c,5.9,-4.2,11.75)
 return finish(c,r,p,[0,8.65],[-1.0,.525])

def willowbank(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(8.45,8.6)
 c.roundtower(0,-3.8,3.1,0,7.0,'cone',3.15);flag(c,0,-3.8,10.15)
 c.stage=2;c.polywalls(p,gate=2,h=2.4);c.gate(0,8.6,3,3.55)
 c.keep(-5.5,2.5,3.5,5.7,0,3.6,'gable',2.45,'z',1);c.keep(5.5,-.3,3.5,5.5,0,3.45,'gable',2.25,'z',1)
 c.stage=3;c.roundtower(0,-3.8,1.9,7.0,4.2,'cone',2.95);c.squaretower(6.4,6.45,2.5,0,6.2,'gable',2.0);flag(c,0,-3.8,14.15)
 return finish(c,r,p,[0,8.6],[0,-.7])

def redcliff(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-8.7,-3.9),(-4.2,-3.9),(-4.2,-8.5),(4.2,-8.5),(4.2,-3.9),(8.7,-3.9),(8.7,4.0),(4.2,4.0),(4.2,8.5),(-4.2,8.5),(-4.2,4.0),(-8.7,4.0)]
 c.keep(0,0,5.3,5.0,0,5.25,'gable',2.2,'z',2);flag(c,0,0,7.45)
 c.stage=2
 for x in (-4.85,4.85):c.keep(x,0,5.3,3.85,0,4.05,'gable',2.6,'x',1)
 for z in (-4.85,4.85):c.keep(0,z,3.85,5.25,0,4.05,'gable',2.6,'z',1)
 c.polywalls(p,gate=8,h=2.4);c.gate(0,8.5,3,3.65)
 c.stage=3;c.squaretower(0,0,3.8,5.25,5.3,'gable',2.7);flag(c,0,0,13.25)
 return finish(c,r,p,[0,8.5],[0,2.5])

def thistledown(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily'])
 p=[(-12.2,-6.8),(-5.25,-6.8),(-5.25,-2.8),(5.25,-2.8),(5.25,-6.8),(12.2,-6.8),(12.2,6.8),(5.25,6.8),(5.25,2.8),(-5.25,2.8),(-5.25,6.8),(-12.2,6.8)]
 c.keep(0,0,15.0,3.9,0,3.6,'gable',2.0,'x',1);flag(c,0,0,5.6)
 c.stage=2
 for x in (-8.75,8.75):c.keep(x,0,4.4,10.6,0,4.9,'flat',levels=2)
 c.polywalls(p,gate=8,h=2.2);c.gate(0,2.8,3,3.5)
 c.stage=3
 for x,z in [(-9.4,-4.4),(9.4,4.4),(-9.4,4.4)]:c.squaretower(x,z,2.6,4.9 if abs(x)==9.4 else 0,3.75,'flat')
 flag(c,-9.4,-4.4,9.45)
 return finish(c,r,p,[0,2.8],[0,1.95])

def briarglen(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.2,-6.5),(12.2,-6.5),(12.2,6.4),(3.0,6.4),(3.0,-.6),(-12.2,-.6)]
 c.keep(-4.8,-3.4,11.1,3.9,0,3.85,'gable',2.1,'x',1);flag(c,-4.8,-3.4,5.95)
 c.stage=2;c.keep(8.2,1.1,4.4,7.3,0,4.0,'gable',2.4,'z',1)
 c.polywalls(p,gate=2,h=2.4);c.gate(7.6,6.4,3,3.7)
 c.stage=3;c.roundtower(4.4,4.25,1.55,0,8.7,'cone',2.1,n=8);c.squaretower(-9.5,-3.6,2.6,3.85,3.4,'flat');flag(c,4.4,4.25,10.8)
 return finish(c,r,p,[7.6,6.4],[-4.8,-1.45])

def mistvale(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=[(-12.1,-6.65),(12.1,-6.65),(12.1,3.4),(3.4,3.4),(3.4,7.2),(-3.4,7.2),(-3.4,3.4),(-12.1,3.4)]
 c.keep(0,-3.7,12.2,4.05,0,4.0,'gable',2.4,'x',1);flag(c,0,-3.7,6.4)
 c.stage=2
 for x in (-8.35,8.35):c.keep(x,0,4.25,4.3,0,3.25,'gable',1.8,'z',1)
 c.polywalls(p,gate=4,h=2.4);c.box(c.stone,0,5.0,5.05,4.5,0,.62);c.gate(0,7.2,3.0,4.25,.62)
 c.stage=3
 for x in (-2.65,2.65):c.squaretower(x,4.7,2.6,.62,7.0,'flat')
 c.squaretower(-8.8,-3.8,2.85,0,6.55,'gable',2.1);flag(c,-2.65,4.7,8.42)
 return finish(c,r,p,[0,7.2],[0,-1.675])

def sableford(C,r):
 c=C(r['house'],slug(r['name']),r['conceptFamily']);p=rectangle(9.0,8.45)
 c.squaretower(-4.85,-4.45,5.7,0,5.9,'gable',2.75);flag(c,-4.85,-4.45,8.65)
 c.stage=2;c.squaretower(4.9,3.55,4.4,0,5.0,'gable',2.5)
 c.keep(3.7,-4.5,5.1,3.4,0,3.45,'gable',1.95,'x',1);c.polywalls(p,gate=2,h=2.45);c.gate(0,8.45,3,3.55)
 c.stage=3;c.squaretower(-4.85,-4.45,3.55,5.9,5.3,'flat');c.squaretower(4.9,3.55,2.9,5.0,3.6,'gable',1.8);c.keep(-4.6,3.7,3.5,4.3,0,3.35,'gable',1.85,'z',1);flag(c,-4.85,-4.45,12)
 return finish(c,r,p,[0,8.45],[-4.85,-1.6])

BUILDERS={15:thornwall,20:kingsrest,25:windmere,35:elderwood,37:marshgate,40:southwatch,45:crowfield,50:pinebarrow,51:coldwater,54:stonebrook,57:hearthwick,61:brackenfield,63:oldmill,64:birchhollow,66:wildmere,68:copperhill,72:whitewater,74:glenwatch,75:oakford,76:willowbank,81:redcliff,84:thistledown,85:briarglen,89:mistvale,90:sableford}
def build_north(Castle, rows):
 by={r['i']:r for r in rows}
 return [BUILDERS[i](Castle,by[i])for i in IDS]

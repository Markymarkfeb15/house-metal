// Photographs House Metal's trade caravans: a covered wagon with two horses and an open cart with one, modelled as shapes in space and seen
// from the campaign's own angle (depth is .6 of width), lit from the upper left like the castles and lords.
// Run through bake-caravans.sh. By hand: caravan <wagon|cart> <directions> <steps, 0 = standing> <pixels a metre> <smoothing> <out.raw> [heading or -1] [part] [parts]
// Writes RGBA and a house colour mask, 5 bytes a pixel.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct {float x,y,z;} V;
static inline V v3(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v3(a.x*k,a.y*k,a.z*k);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){return mul(a,1/len(a));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float mx(float a,float b){return a>b?a:b;}
static inline float mn(float a,float b){return a<b?a:b;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float smin(float a,float b,float k){float h=mx(k-fabsf(a-b),0)/k;return mn(a,b)-h*h*k*.25f;}
static float hash(int x,int y){unsigned n=(unsigned)x*374761393u+(unsigned)y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float vn(float x,float y){int i=(int)floorf(x),j=(int)floorf(y);float u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (hash(i,j)*(1-u)+hash(i+1,j)*u)*(1-v)+(hash(i,j+1)*(1-u)+hash(i+1,j+1)*u)*v;}
// Shapes.
static inline float box(V p,V b,float r){V q=v3(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(v3(mx(q.x,0),mx(q.y,0),mx(q.z,0)))+mn(mx(q.x,mx(q.y,q.z)),0)-r;}
static inline float cap(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-(r1+(r2-r1)*h);}
static inline float ell(V p,V r){V q=v3(p.x/r.x,p.y/r.y,p.z/r.z);float k=len(q),g=len(v3(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k<1e-4f?-mn(r.x,mn(r.y,r.z)):k*(k-1)/g;}
static inline float cylY(V p,float r,float h){float a=sqrtf(p.x*p.x+p.z*p.z)-r,b=fabsf(p.y)-h;return mn(mx(a,b),0)+hypotf(mx(a,0),mx(b,0));}
static inline float cylZ(V p,float r,float h){float a=sqrtf(p.x*p.x+p.y*p.y)-r,b=fabsf(p.z)-h;return mn(mx(a,b),0)+hypotf(mx(a,0),mx(b,0));}
static inline V rotY(V p,float a){float c=cosf(a),s=sinf(a);return v3(p.x*c+p.z*s,p.y,-p.x*s+p.z*c);}
static inline V rotZ(V p,float a){float c=cosf(a),s=sinf(a);return v3(p.x*c+p.y*s,-p.x*s+p.y*c,p.z);}
enum{WOOD=1,DARKW,HOUSE,CREAM,IRON,COATA,COATB,COATC,HAIR,HOOF,LEATHER,SKIN,SACK,GOLD,INSIDE,ROPE,GLOW,HAT,BARREL,SOCK,BLANKET,MUZZLE};
static int M;static float D;
static inline void put(float d,int m){if(d<D){D=d;M=m;}}
static float PH=0;static int MOVE=0,KIND=0;
#define TAU 6.2831853f
static void wheel(V p,float r,float turn,float side){ // axle along y
 float R=sqrtf(p.x*p.x+p.z*p.z);if(mx(R-r,fabsf(p.y)-.14f)>D)return;
 float rim=hypotf(mx(fabsf(R-(r-.065f))-.045f,0),mx(fabsf(p.y)-.045f,0))-.018f;put(rim,DARKW);
 put(hypotf(mx(fabsf(R-r+.012f)-.012f,0),mx(fabsf(p.y)-.05f,0))-.010f,IRON);
 float a=atan2f(p.z,p.x)+turn,step=TAU/8;a=a-step*roundf(a/step);V q=v3(R*cosf(a),p.y,R*sinf(a));
 put(cap(q,v3(.06f,0,0),v3(r-.09f,0,0),.040f,.032f),WOOD);
 put(cylY(p,.115f,.085f)-.015f,DARKW);put(cylY(sub(p,v3(0,side*.10f,0)),.055f,.03f)-.01f,IRON);}
static void barrel(V p,float r,float h){float b=r*(1-.22f*(p.z*p.z)/(h*h));float d=mx(sqrtf(p.x*p.x+p.y*p.y)-b,fabsf(p.z)-h)*.9f;if(d>D)return;int m=BARREL;float az=fabsf(p.z);if(fabsf(az-h*.42f)<.028f||fabsf(az-h*.86f)<.026f){d-=.012f;m=IRON;}put(d,m);}
static void sack(V p,float s){float d=ell(p,v3(.24f*s,.20f*s,.19f*s));d=smin(d,len(sub(p,v3(.05f*s,0,.20f*s)))-.055f*s,.10f*s);put(d,SACK);}
// A horse, standing with his feet at z 0 and his chest forward.
static void horse(V p,int coat,float off){
 float bob=MOVE?.022f*cosf(TAU*2*(PH+off)):0;if(ell(sub(p,v3(.25f,0,1.0f)),v3(1.95f,.75f,1.5f))>D+.25f)return;
 V b=sub(p,v3(0,0,bob));
 float d=ell(sub(b,v3(-.02f,0,1.16f)),v3(.80f,.32f,.35f));
 d=smin(d,ell(sub(b,v3(-.60f,0,1.24f)),v3(.40f,.33f,.38f)),.16f);
 d=smin(d,ell(sub(b,v3(.52f,0,1.20f)),v3(.36f,.29f,.38f)),.16f);
 float nod=MOVE?.05f*sinf(TAU*2*(PH+off)+.6f):0;V n0=v3(.66f,0,1.34f),n1=v3(1.12f,0,1.88f+nod),h1=v3(1.52f,0,1.60f+nod*1.4f);
 d=smin(d,cap(b,n0,n1,.27f,.155f),.16f);
 float hd=cap(b,v3(1.12f,0,1.90f+nod),v3(1.36f,0,1.72f+nod*1.2f),.150f,.115f);hd=smin(hd,cap(b,v3(1.34f,0,1.74f+nod*1.2f),h1,.100f,.088f),.08f);d=smin(d,hd,.07f);
 // Four legs in a walk: left hind, left fore, right hind, right fore, a quarter apart.
 for(int k=0;k<4;k++){int fore=k&1,right=k>>1;float y=right?-.17f:.17f,x=fore?.50f:-.66f,ph=TAU*(PH+off+k*.25f),sw=MOVE?.44f*cosf(ph):fore?(right?.05f:-.03f):(right?.10f:-.12f),up=MOVE?mx(0,sinf(-ph)):0,kn=fore?-up*1.0f:up*.75f;
  V hip=v3(x,y,1.02f+bob),knee=add(hip,v3(sinf(sw)*.46f+(fore?0:.05f),0,-cosf(sw)*.46f));float a2=sw+kn*(fore?1:-1)*1.0f;
  if(!fore)a2=sw-up*.9f-(MOVE?0:.10f);float low=.50f+(MOVE?0:bob);V foot=add(knee,v3(sinf(a2)*low,0,-cosf(a2)*low));if(foot.z<.06f)foot.z=.06f;
  if(!MOVE)foot.z=.06f;
  float l=cap(p,hip,knee,fore?.150f:.190f,.080f);l=smin(l,cap(p,knee,add(foot,v3(0,0,.04f)),.078f,.060f),.06f);d=smin(d,l,.10f);
  put(cap(p,add(foot,v3(0,0,.20f)),add(foot,v3(0,0,.07f)),.072f,.082f),SOCK);
  put(cap(p,add(foot,v3(.0f,0,.02f)),add(foot,v3(.035f,0,-.01f)),.080f,.088f),HOOF);}
 put(d,coat);
 put(ell(sub(b,add(h1,v3(.02f,0,-.01f))),v3(.105f,.090f,.092f)),MUZZLE);
 for(int s=-1;s<2;s+=2)put(cap(b,v3(1.07f,s*.075f,1.99f+nod),v3(1.09f,s*.10f,2.15f+nod),.045f,.014f),coat);
 for(int s=-1;s<2;s+=2)put(len(sub(b,v3(1.27f,s*.105f,1.86f+nod*1.1f)))-.026f,HAIR);
 // Mane, forelock and tail.
 {float t=cl(((b.x-.55f)*.52f+(b.z-1.52f)*.56f)/(.52f*.52f+.56f*.56f),0,1);V c=v3(.50f+.52f*t,0,1.55f+(.50f+nod)*t);put(ell(sub(b,c),v3(.13f,.055f,.16f))*.8f,HAIR);put(cap(b,v3(1.10f,0,2.05f+nod),v3(1.26f,0,1.93f+nod),.05f,.03f),HAIR);
  float w=MOVE?.10f*sinf(TAU*(PH+off)):0;put(smin(cap(b,v3(-.96f,0,1.36f),v3(-1.10f,w*.4f,1.10f),.06f,.10f),cap(b,v3(-1.10f,w*.4f,1.10f),v3(-1.12f,w,.62f),.10f,.035f),.08f),HAIR);}
 // Harness: a padded collar, a back strap over a cloth in the house's colours, a bridle.
 {V q=sub(b,v3(.62f,0,1.33f));q=rotY(q,-.62f);float R=hypotf(q.y/.30f,q.z/.40f),t=hypotf((R-1)*.33f,q.x)-.062f;put(t*.85f,LEATHER);put(hypotf((R-1.12f)*.33f,q.x)-.022f,GOLD);
  float body=mn(ell(sub(b,v3(-.02f,0,1.16f)),v3(.80f,.32f,.35f)),smin(ell(sub(b,v3(-.60f,0,1.24f)),v3(.40f,.33f,.38f)),ell(sub(b,v3(-.02f,0,1.16f)),v3(.80f,.32f,.35f)),.16f));
  float cloth=mx(body-.035f,mx(fabsf(b.x+.22f)-.40f,1.08f-b.z));put(cloth,b.z<1.135f||fabsf(b.x+.22f)>.35f?GOLD:BLANKET);
  put(mx(body-.055f,fabsf(b.x+.22f)-.045f),LEATHER);
  put(mx(hd-.014f,fabsf((b.x-1.36f)*.8f-(b.z-1.72f-nod)*.6f)-.022f),LEATHER);put(mx(hd-.014f,fabsf((b.x-1.17f)*.75f-(b.z-1.88f-nod)*.66f)-.020f),LEATHER);
  put(cap(b,v3(.60f,.33f,1.16f),v3(-1.15f,.36f,.98f),.020f,.020f),LEATHER);put(cap(b,v3(.60f,-.33f,1.16f),v3(-1.15f,-.36f,.98f),.020f,.020f),LEATHER);}}
static void driver(V p,int hat){ // sits at the origin, facing forward
 if(len(sub(p,v3(.12f,0,.45f)))-.85f>D)return;
 float d=cap(p,v3(-.02f,0,.12f),v3(.02f,0,.58f),.24f,.17f);put(smin(d,cap(p,v3(-.10f,0,.10f),v3(-.06f,0,.50f),.25f,.17f),.05f),HOUSE);
 for(int s=-1;s<2;s+=2){put(cap(p,v3(.05f,s*.12f,.08f),v3(.46f,s*.14f,.06f),.105f,.085f),SACK);put(cap(p,v3(.46f,s*.14f,.06f),v3(.54f,s*.14f,-.36f),.075f,.065f),LEATHER);
  put(cap(p,v3(.02f,s*.21f,.52f),v3(.20f,s*.27f,.30f),.080f,.068f),HOUSE);put(cap(p,v3(.20f,s*.27f,.30f),v3(.46f,s*.11f,.36f),.066f,.050f),HOUSE);put(len(sub(p,v3(.49f,s*.10f,.37f)))-.055f,SKIN);}
 put(ell(sub(p,v3(.05f,0,.83f)),v3(.125f,.115f,.145f)),SKIN);
 if(hat){float r=hypotf(p.x-.03f,p.y);put(hypotf(mx(r-.25f,0),mx(fabsf(p.z-.89f+.05f*r)-.012f,0))-.014f,HAT);put(smin(ell(sub(p,v3(.03f,0,.93f)),v3(.145f,.14f,.13f)),1e3f,.01f),HAT);put(fabsf(p.z-.925f)<.026f?r-.158f:1e3f,HOUSE);}
 else{put(mx(ell(sub(p,v3(.0f,0,.85f)),v3(.175f,.165f,.20f)),p.x-.10f),HOUSE);put(cap(p,v3(.0f,0,.62f),v3(.02f,0,.66f),.19f,.16f),HOUSE);}}
static float coverIn(V p,float *sag){float bay=.56f,u=p.x/bay,s=fabsf(sinf(u*3.14159f));float a=.86f-.035f*s,b=1.62f-.055f*s;*sag=s;float y=fabsf(p.y)/a,z=mx(p.z-1.18f,0)/b;float k=powf(powf(y,2.5f)+powf(z,2.5f),1/2.5f);return (k-1)*a*.88f;}
static void wagon(V p){
 float off=-1.62f;V w=sub(p,v3(off,0,0)); // the wagon's middle; horses stand ahead
 float roll=MOVE?TAU/8*3*PH:0;
 if(box(sub(w,v3(0,0,1.5f)),v3(2.3f,1.25f,1.6f),0)<D){
  for(int s=-1;s<2;s+=2){wheel(sub(w,v3(-1.02f,s*.93f,.66f)),.66f,roll,s);wheel(sub(w,v3(1.04f,s*.93f,.52f)),.52f,roll,s);}
  put(cylY(sub(w,v3(-1.02f,0,.66f)),.055f,.92f),DARKW);put(cylY(sub(w,v3(1.04f,0,.52f)),.055f,.92f),DARKW);
  put(box(sub(w,v3(0,0,.72f)),v3(1.35f,.10f,.07f),.02f),DARKW);
  // The bed: boards, posts, a bow at each end.
  float zf=.86f,top=1.34f;{V q=w;float flare=(q.z-zf)*.16f;float side=fabsf(fabsf(q.y)-(.70f+flare))-.038f;put(mx(mx(side,fabsf(q.x)-1.56f),mx(zf-.06f-q.z,q.z-top))*.92f,WOOD);
   put(box(sub(q,v3(0,0,zf)),v3(1.56f,.72f,.045f),.01f),WOOD);put(mx(mx(fabsf(fabsf(q.x)-1.54f)-.038f,fabsf(q.y)-.72f-flare),mx(zf-.06f-q.z,q.z-top+.06f)),WOOD);
   put(box(v3(q.x,fabsf(q.y)-.79f,q.z-top),v3(1.62f,.050f,.045f),.015f),DARKW);
   for(int k=-2;k<3;k++)put(cap(v3(q.x-k*.70f,fabsf(q.y),q.z),v3(0,.755f,zf-.10f),v3(0,.83f,top+.02f),.045f,.045f),DARKW);}
  // Cloth over bows, open at both ends, hanging over the front.
  {float sag,o=coverIn(w,&sag),lean=(w.z-1.2f)*.17f;float shell=fabsf(o)-.022f,ends=mx(w.x-1.42f-lean,-w.x-1.50f-lean*.35f);float d=mx(mx(shell,ends),1.24f-w.z)*.86f;
   int band=((int)floorf(w.x/.56f+20.5f))&1;float edge=mn(1.42f+lean-w.x,w.x+1.50f+lean*.35f);put(d,o<-.012f?INSIDE:edge<.085f||w.z<1.36f?CREAM:band?CREAM:HOUSE);
   for(int k=0;k<2;k++){float ex=k?1.42f+lean:-1.50f-lean*.35f;put(hypotf(o,w.x-ex)*.86f-.040f+(w.z<1.24f?1:0),CREAM);}
   put(mx(mx(o+.03f,mx(w.x-.92f,-w.x-1.20f)),1.0f-w.z)*.86f,INSIDE);}
  // What it carries: seen through the back, and lashed to the sides.
  barrel(sub(w,v3(-1.27f,.30f,1.66f)),.25f,.33f);sack(sub(w,v3(-1.30f,-.24f,1.50f)),1.35f);sack(sub(w,v3(-1.22f,-.36f,1.78f)),1.05f);
  put(box(sub(w,v3(-1.80f,0,1.02f)),v3(.20f,.52f,.05f),.02f),DARKW);put(box(sub(w,v3(-1.80f,.20f,1.24f)),v3(.17f,.24f,.17f),.025f),WOOD);put(box(sub(w,v3(-1.80f,.20f,1.24f)),v3(.176f,.035f,.176f),.01f),IRON);sack(sub(w,v3(-1.80f,-.27f,1.23f)),.92f);
  for(int s=-1;s<2;s+=2){V q=sub(w,v3(.06f,s*1.03f,1.06f));V r=v3(q.z,q.y,q.x);barrel(r,.20f,.27f);put(mx(fabsf(hypotf(q.y,q.z)-.225f)-.012f,fabsf(fabsf(q.x)-.10f)-.018f),ROPE);}
  // The pennant and a lantern at the tail.
  put(cap(w,v3(-1.60f,.70f,1.2f),v3(-1.66f,.70f,3.42f),.030f,.024f),DARKW);put(len(sub(w,v3(-1.66f,.70f,3.46f)))-.060f,GOLD);
  {V q=sub(w,v3(-1.66f,.70f,3.16f));float t=-q.x/.92f,wv=.07f*sinf(t*5.2f+(MOVE?TAU*PH:.8f))*t;float tail=t>.72f?(t-.72f)*.62f:0;float d=mx(mx(fabsf(q.y-wv)-.018f,mx(t-1,-t)*.92f),mx(fabsf(q.z+.05f*t)-.215f*(1-.25f*t),tail-fabsf(q.z+.05f*t)));put(d*.8f,fabsf(q.z+.05f*t)>.165f*(1-.25f*t)?GOLD:HOUSE);}
  put(cap(w,v3(-1.60f,-.72f,1.3f),v3(-1.62f,-.72f,2.02f),.026f,.026f),IRON);put(cap(w,v3(-1.62f,-.72f,2.02f),v3(-1.84f,-.72f,2.02f),.022f,.022f),IRON);put(box(sub(w,v3(-1.84f,-.72f,1.86f)),v3(.065f,.065f,.09f),.02f),GLOW);put(box(sub(w,v3(-1.84f,-.72f,1.97f)),v3(.085f,.085f,.025f),.01f),IRON);
  // Footboard and bench.
  put(box(sub(w,v3(1.86f,0,1.42f)),v3(.17f,.62f,.045f),.02f),DARKW);put(box(sub(w,v3(1.72f,0,1.20f)),v3(.04f,.60f,.22f),.01f),WOOD);put(box(rotY(sub(w,v3(2.24f,0,.98f)),.45f),v3(.24f,.60f,.035f),.01f),WOOD);
 }
 driver(sub(w,v3(1.88f,.12f,1.47f)),1);
 put(cap(w,v3(1.1f,0,.62f),v3(4.55f,0,.92f),.050f,.040f),DARKW);put(cap(w,v3(2.42f,-.86f,.90f),v3(2.42f,.86f,.90f),.045f,.045f),DARKW);
 horse(sub(p,v3(2.18f,.50f,0)),COATA,0);horse(sub(p,v3(2.18f,-.50f,0)),COATB,.5f);
 for(int s=-1;s<2;s+=2)put(cap(w,v3(2.36f,.12f+s*.10f,1.84f),v3(5.02f,s*.44f,1.70f),.015f,.015f),LEATHER);}
static void cart(V p){
 V w=sub(p,v3(-1.25f,0,0));float roll=MOVE?TAU/8*3*PH:0;
 if(box(sub(w,v3(.1f,0,1.1f)),v3(1.7f,1.15f,1.25f),0)<D){
  for(int s=-1;s<2;s+=2)wheel(sub(w,v3(-.10f,s*.84f,.66f)),.66f,roll,s);put(cylY(sub(w,v3(-.10f,0,.66f)),.055f,.84f),DARKW);
  float zf=.84f,top=1.20f,flare=(w.z-zf)*.22f;put(mx(mx(fabsf(fabsf(w.y)-(.60f+flare))-.036f,fabsf(w.x)-1.06f),mx(zf-.06f-w.z,w.z-top))*.92f,WOOD);put(box(sub(w,v3(0,0,zf)),v3(1.06f,.62f,.045f),.01f),WOOD);put(mx(mx(fabsf(fabsf(w.x)-1.04f)-.036f,fabsf(w.y)-.62f-flare),mx(zf-.06f-w.z,w.z-top+.04f)),WOOD);
  put(box(v3(w.x,fabsf(w.y)-.69f,w.z-top),v3(1.10f,.045f,.042f),.015f),DARKW);for(int k=-1;k<2;k++)put(cap(v3(w.x-k*.98f,fabsf(w.y),w.z),v3(0,.65f,zf-.08f),v3(0,.73f,top+.03f),.042f,.042f),DARKW);
  // Barrels, a chest of gold, sacks, a rolled cloth in the house's colours.
  barrel(sub(w,v3(-.74f,.30f,1.24f)),.27f,.37f);barrel(sub(w,v3(-.74f,-.29f,1.24f)),.27f,.37f);barrel(sub(w,v3(-.18f,.33f,1.24f)),.26f,.37f);
  {V q=sub(w,v3(-.14f,-.25f,1.14f));put(box(q,v3(.25f,.30f,.24f),.02f),WOOD);put(mx(box(q,v3(.262f,.312f,.252f),.02f),fabsf(fabsf(q.y)-.20f)-.035f),IRON);for(int k=0;k<9;k++){float a=k*2.4f,r=.055f*sqrtf(k);put(ell(sub(q,v3(cosf(a)*r,sinf(a)*r*1.2f,.27f-.008f*k)),v3(.085f,.085f,.05f)),GOLD);}}
  sack(sub(w,v3(.42f,.26f,1.10f)),1.25f);sack(sub(w,v3(.40f,-.26f,1.12f)),1.25f);sack(sub(w,v3(.38f,.02f,1.36f)),1.05f);
  {V q=sub(w,v3(-1.02f,0,1.36f));float R=hypotf(q.x,q.z);float d=mx(R-.15f,fabsf(q.y)-.64f)*.95f;if(d<D)put(d,fabsf(q.y)>.55f||fabsf(q.y)<.05f?CREAM:HOUSE);}
  put(box(sub(w,v3(.88f,0,1.30f)),v3(.17f,.56f,.045f),.02f),DARKW);}
 driver(sub(w,v3(.90f,0,1.35f)),0);
 for(int s=-1;s<2;s+=2){put(cap(w,v3(.9f,s*.52f,.88f),v3(2.95f,s*.42f,1.10f),.045f,.036f),DARKW);put(cap(w,v3(1.38f,s*.10f,1.72f),v3(3.62f,s*.11f,1.70f),.014f,.014f),LEATHER);}
 horse(sub(p,v3(1.12f,0,0)),COATC,0);}
static float map(V p){D=1e3f;M=0;if(KIND)cart(p);else wagon(p);return D;}
static V nrm(V p){const float e=.004f;V a=v3(1,-1,-1),b=v3(-1,-1,1),c=v3(-1,1,-1),d=v3(1,1,1);return norm(add(add(mul(a,map(add(p,mul(a,e)))),mul(b,map(add(p,mul(b,e))))),add(mul(c,map(add(p,mul(c,e)))),mul(d,map(add(p,mul(d,e)))))));}
static int inside(V p){return fabsf(p.x)<4.7f&&fabsf(p.y)<1.5f&&p.z>-.02f&&p.z<3.75f;}
static float march(V o,V d,float far){float t=0;for(int k=0;k<150&&t<far;k++){V p=add(o,mul(d,t));float h=map(p);if(h<.0025f)return t;t+=mx(h*.9f,.003f);}return -1;}
static float shadow(V p,V l){float r=1,t=.05f;for(int k=0;k<130&&t<6;k++){V q=add(p,mul(l,t));if(q.z>3.75f||q.z<-.05f)break;float bx=mx(fabsf(q.x)-4.7f,mx(fabsf(q.y)-1.5f,0));if(bx>.3f){t+=bx*.9f;continue;}float h=map(q);r=mn(r,8*h/t);if(r<.02f)return 0;t+=cl(h*.75f,.018f,.22f);}return cl(r,0,1);}
static float occl(V p,V n){float o=0,w=1;for(int k=1;k<=4;k++){float h=.07f*k*k*.6f+.02f;o+=(h-map(add(p,mul(n,h))))*w;w*=.62f;}return cl(1-1.5f*o,.0f,1);}
static V col(int m,V p,V n,float *mask){*mask=0;V L=v3(p.x+(KIND?1.25f:1.62f),p.y,p.z);float g=vn(L.x*7+L.y*3,L.z*38+L.y*17)*.5f+vn(L.x*2.1f,L.z*9+L.y*7)*.5f;V c;
 switch(m){
  case WOOD:{c=v3(.60f,.375f,.185f);float board=floorf(L.z/.155f+floorf(L.y/.2f)*(fabsf(n.z)>.7f));c=mul(c,.80f+.34f*hash((int)board,7)+.18f*(g-.5f));if(fabsf(n.z)<.7f){float e=L.z/.155f-floorf(L.z/.155f);if(e<.12f)c=mul(c,.52f);}break;}
  case DARKW:c=mul(v3(.40f,.235f,.125f),.86f+.28f*g);break;
  case BARREL:c=mul(v3(.55f,.32f,.15f),.82f+.36f*vn(L.x*13+L.y*13,L.z*1.5f));break;
  case HOUSE:case BLANKET:c=v3(.62f,.62f,.62f);c=mul(c,.95f+.10f*vn(L.x*9,L.z*9+L.y*9));*mask=1;break;
  case CREAM:c=mul(v3(.90f,.83f,.68f),.95f+.10f*vn(L.x*9,L.z*9+L.y*9));break;
  case INSIDE:c=v3(.24f,.17f,.12f);break;
  case IRON:c=v3(.27f,.28f,.31f);break;
  case GOLD:c=v3(.93f,.68f,.22f);break;
  case LEATHER:c=v3(.25f,.145f,.085f);break;
  case ROPE:c=v3(.72f,.60f,.40f);break;
  case SACK:c=mul(v3(.76f,.62f,.42f),.88f+.24f*g);break;
  case SKIN:c=v3(.86f,.62f,.46f);break;
  case HAT:c=v3(.80f,.62f,.31f);break;
  case GLOW:c=v3(1.5f,1.1f,.45f);break;
  case HOOF:c=v3(.17f,.135f,.11f);break;
  case HAIR:c=v3(.15f,.10f,.075f);break;
  case COATA:c=v3(.56f,.325f,.18f);break;
  case COATB:c=v3(.30f,.185f,.125f);break;
  case COATC:{float s=vn(L.x*6+3,L.z*6+L.y*5);c=mul(v3(.50f,.49f,.50f),.80f+.34f*ss(.38f,.62f,s));break;}
  case SOCK:c=v3(.80f,.74f,.65f);break;
  case MUZZLE:c=v3(.24f,.17f,.14f);break;
  default:c=v3(1,0,1);}
 if(m==COATA||m==COATB||m==COATC)c=mul(c,.86f+.22f*ss(.5f,1.45f,p.z));
 return c;}
int main(int n,char**a){
 KIND=!strcmp(a[1],"cart");int dirs=atoi(a[2]),steps=atoi(a[3]);float ppm=atof(a[4]);int S=atoi(a[5]);MOVE=steps>0;int frames=MOVE?steps:1,only=n>7?atoi(a[7]):-1,part=n>8?atoi(a[8]):0,parts=n>9?atoi(a[9]):1;
 float R=KIND?3.55f:5.0f,up=KIND?4.0f:5.0f,dn=KIND?2.5f:3.4f;int W=(int)ceilf(2*R*ppm),H=(int)ceilf((up+dn)*ppm),w=W*S,h=H*S;float *px=malloc(sizeof(float)*w*h*6);int *mt=malloc(sizeof(int)*w*h);float *dep=malloc(sizeof(float)*w*h);unsigned char *out=malloc(W*H*5);
 FILE *f=fopen(a[6],"wb");fprintf(stderr,"%d %d %g %g\n",W,H,R*ppm,up*ppm);
 for(int d=0,job=0;d<dirs;d++)for(int fr=0;fr<frames;fr++,job++){if(only>=0&&d!=only)continue;if(job%parts!=part)continue;PH=(float)fr/frames;float yaw=TAU*d/dirs,cy=cosf(yaw),sy=sinf(yaw);
  // World to the model's own space.
  #define LOC(q) v3((q).x*cy+(q).y*sy,-(q).x*sy+(q).y*cy,(q).z)
  V cam=LOC(v3(0,-.8f,.6f)),rt=LOC(v3(1,0,0)),vu=LOC(v3(0,.6f,.8f)),sun=norm(LOC(v3(-.60f,-.42f,.80f))),cast=norm(LOC(v3(-.62f,.26f,1.15f))),rim=norm(LOC(v3(.55f,.65f,.35f)));
  memset(px,0,sizeof(float)*w*h*6);
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;mt[i]=0;dep[i]=-99;float X=(x+.5f)/S/ppm-R,Y=up-(y+.5f)/S/ppm;
   V o=add(add(mul(rt,X),mul(vu,Y)),mul(cam,9));float t0=-1,t1=18; // clip to the model's box
   {float lo=0,hi=18;V dd=mul(cam,-1);float O[3]={o.x,o.y,o.z},Dd[3]={dd.x,dd.y,dd.z},A[3]={-4.7f,-1.5f,-.02f},B[3]={4.7f,1.5f,3.75f};for(int k=0;k<3;k++){if(fabsf(Dd[k])<1e-6f){if(O[k]<A[k]||O[k]>B[k])hi=-1;continue;}float u=(A[k]-O[k])/Dd[k],v=(B[k]-O[k])/Dd[k];if(u>v){float q=u;u=v;v=q;}lo=mx(lo,u);hi=mn(hi,v);}if(hi>lo){t0=lo;t1=hi;}}
   float *q=px+i*6;V dd=mul(cam,-1);float t=-1;if(t0>=0){V s=add(o,mul(dd,t0));t=march(s,dd,t1-t0);if(t>=0)t+=t0;}
   if(t>=0){V p=add(o,mul(dd,t));map(p);int m=M;V nn=nrm(p);float mk;V c=col(m,p,nn,&mk);float lit=mx(0,dot(nn,sun)),sh=lit>0?shadow(add(p,mul(nn,.012f)),sun):0,ao=occl(p,nn);
    if(m==INSIDE)ao*=.7f;float sky=.5f+.5f*nn.z,rm=mx(0,dot(nn,rim));float key=1.02f*lit*(.16f+.84f*sh);V l=v3(key*1.06f+sky*.40f*ao+.17f*ao+rm*.10f,key*1.0f+sky*.42f*ao+.17f*ao+rm*.11f,key*.90f+sky*.47f*ao+.18f*ao+rm*.14f);
    if(m==GOLD||m==IRON){V r=sub(mul(nn,2*dot(nn,cam)),cam);float sp=powf(mx(0,dot(r,sun)),18)*(.6f*sh);l=add(l,v3(sp,sp,sp));}if(m==GLOW)l=v3(.9f,.9f,.9f);
    q[0]=c.x*l.x;q[1]=c.y*l.y;q[2]=c.z*l.z;q[3]=1;q[4]=mk;mt[i]=m;dep[i]=-t;}
   else{ // the ground: only its shadow
    float gt=(o.z)/cam.z;V p=add(o,mul(dd,gt));float s=1-shadow(add(p,v3(0,0,.01f)),cast);D=1e3f;float c=cl(1-map(add(p,v3(0,0,.05f)))/.42f,0,1);{float r=len(v3(p.x,p.y,0)),e=KIND?1.30f:0;s*=1-ss(3.7f-e,4.85f-e,r);}s=mx(s*.42f,c*c*.40f);q[3]=0;q[5]=s;}}
  // A thin dark line where one thing ends and another begins, so it reads at thirty points wide.
  int r=S>2?S/2:1;float *ln=calloc(w*h,sizeof(float));for(int y=r;y<h-r;y++)for(int x=r;x<w-r;x++){int i=y*w+x;if(!mt[i])continue;float g=0;int nb[4]={i-r,i+r,i-r*w,i+r*w};for(int k=0;k<4;k++){int j=nb[k];if(!mt[j])g=1;else{float dz=dep[i]-dep[j];if(dz<-.16f)g=mx(g,ss(.16f,.42f,-dz));}}ln[i]=g;}
  for(int i=0;i<w*h;i++)if(ln[i]>0){float k=1-.58f*ln[i];px[i*6]*=k;px[i*6+1]*=k;px[i*6+2]*=k;}free(ln);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[6]={0};for(int j=0;j<S;j++)for(int k=0;k<S;k++){float *q=px+((y*S+j)*w+x*S+k)*6;for(int c=0;c<6;c++)s[c]+=q[c];}float A=s[3]/(S*S),sh=s[5]/(S*S),al=A+sh;unsigned char *o=out+(y*W+x)*5;
   for(int c=0;c<3;c++){float v=s[3]>0?s[c]/s[3]:0;v=mx(v,0);v=v/(1+v*.16f)*1.13f;v=powf(cl(v,0,1),.88f);v=v+.10f*(v*v*(3-2*v)-v);float dark[3]={.085f,.125f,.125f};v=al>0?(v*A+dark[c]*sh)/al:0;o[c]=(unsigned char)(cl(v,0,1)*255+.5f);}
   o[3]=(unsigned char)(cl(al,0,1)*255+.5f);o[4]=(unsigned char)(s[3]>0?s[4]/s[3]*255*(A/(al>0?al:1))+.5f:0);}
  fwrite(out,1,W*H*5,f);}
 fclose(f);return 0;}

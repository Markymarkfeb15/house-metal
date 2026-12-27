// A castle built into a crag, drawn as one field of heights with materials, the way the campaign's mountains are painted.
// node crag-castle.mjs out.raw [snow 0..1] [roof r,g,b] [rock r,g,b] [grass r,g,b] [stage 1..3] -> out.raw and out.raw.roof (only the roofs, as grey shade for the owner's color), RGBA raw + size on stdout. Units are campaign map units.
import fs from 'node:fs';
const [out,snowArg='0',roofArg='84,96,122',rockArg='150,152,152',grassArg='112,136,88',stageArg='3']=process.argv.slice(2);
const STAGE=+stageArg; // 1: the lower ward, 2: the middle ward too, 3: the keep on top
const SN=+snowArg,ROOF=roofArg.split(',').map(Number),ROCK=rockArg.split(',').map(Number),GRASS=grassArg.split(',').map(Number);
const K=26,LIFT=.62,U0=-23,U1=23,V0=-27,V1=15,W=(U1-U0)*K,D=(V1-V0)*K; // K samples a unit
const N=256,T=new Float32Array(N*N);{let s=9241;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<N*N;i++)T[i]=r()}
const vn=(x,y)=>{let i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);let a=T[(j&255)*N+(i&255)],b=T[(j&255)*N+(i+1&255)],c=T[(j+1&255)*N+(i&255)],d=T[(j+1&255)*N+(i+1&255)];return (a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v};
const fb=(x,y,o=4)=>{let s=0,a=.5,t=0;for(let k=0;k<o;k++){s+=a*vn(x,y);t+=a;x=x*2.03+7;y=y*2.03+3;a*=.5}return s/t};
const rid=(x,y,o=4)=>{let s=0,a=.5,t=0,w=1;for(let k=0;k<o;k++){let n=1-Math.abs(2*vn(x,y)-1);n*=n*w;w=Math.min(1,n*1.8);s+=a*n;t+=a;x=x*2.07+5;y=y*2.07+9;a*=.5}return s/t};
const S=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const seg=(x,y,a,b)=>{let dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));return [Math.hypot(x-a[0]-dx*t,y-a[1]-dy*t),t]};
// The crag: a main summit behind, two shoulders, ribs running down.
const spine=[[[-22,-9,0],[-15,-13,9],[-9,-15,17],[-4,-18,24],[2,-18,31],[7,-16,22],[12,-15,17],[17,-11,7],[22,-8,0]],[[1,-18,31],[-1,-11,21],[-4,-5,11],[-7,2,2]],[[7,-17,24],[10,-9,13],[12,-1,3]],[[-9,-15,17],[-13,-7,8],[-14,0,1]],[[12,-15,17],[16,-6,5],[17,1,0]]];
function crag(u,v){let wu=u+(fb(u*.23+3,v*.23,3)-.5)*5,wv=v+(fb(u*.23+40,v*.23+9,3)-.5)*5,h=0;for(let l of spine)for(let k=1;k<l.length;k++){let [d,t]=seg(wu,wv,l[k-1],l[k]),c=l[k-1][2]+(l[k][2]-l[k-1][2])*t,r=5+c*.42;let q=c*Math.pow(Math.max(0,1-d/r),1.15);if(q>h)h=q}
 return Math.max(0,h*(1+.34*(rid(u*.14,v*.12,2)-.42))+(rid(u*.26+20,v*.20+8,2)-.4)*Math.min(3,h*.34))}
// Wards: ledges cut into the south face. [center u,v, radius u,v, height]
const wards=[{c:[-1.2,.6],r:[8.6,4.6],h:3.4},{c:[3.4,-4.8],r:[6.4,3.6],h:9.4},{c:[-1.6,-9.6],r:[5.6,3.3],h:16.2}].slice(0,STAGE);
const inward=(w,u,v)=>{let a=(u-w.c[0])/w.r[0],b=(v-w.c[1])/w.r[1];return Math.pow(Math.pow(Math.abs(a),2.6)+Math.pow(Math.abs(b),2.6),1/2.6)};
const towers=[]; // u,v,radius,base,height,kind
const tw=(u,v,r,b,h,k='cone')=>towers.push({u,v,r,b,h,k});
tw(-2.9,5.0,1.15,1,7.6);tw(.7,5.1,1.15,1,7.6);tw(-9.2,1.2,1.35,1.5,8.6);tw(6.9,2.6,1.25,1.5,7.8,'flat');tw(-6.4,4.1,.95,1.2,6.4,'flat');
if(STAGE>1){tw(9.4,-4.2,1.35,7,15.2);tw(5.6,-1.5,1.05,6,13.6,'flat');tw(-.4,-1.9,1.2,5,14.4)}
if(STAGE>2){tw(-6.7,-8.6,1.45,12,23.6);tw(-3.2,-6.3,1.0,12,20.6,'flat');tw(2.6,-6.8,1.15,12,21.6);tw(3.6,-10.6,1.2,14,24.6)}
const halls=[]; // u,v,half w,half d,base,wall top,ridge height, ridge along u?
const hall=(u,v,a,b,z,w,g,along=1)=>halls.push({u,v,a,b,z,w,g,along});
if(STAGE>2)hall(-1.5,-10.6,2.5,1.75,16.2,24.6,2.6);hall(-5.6,.2,1.7,1.1,3.4,5.8,1.4);hall(3.2,1.1,1.5,1.15,3.4,5.5,1.3,0);if(STAGE>1)hall(4.6,-5.6,2.4,1.3,9.4,12.8,1.7);hall(-1.1,2.3,.95,.8,3.4,4.9,1,0);
const path=[[-1.1,14.5],[-1.8,11.4],[.6,9.2],[-1.1,6.6],[-1.1,3.4]];
const M={rock:0,wall:1,roof:2,path:3,floor:4,flat:5};
const H=new Float32Array(W*D),mat=new Uint8Array(W*D),id=new Uint8Array(W*D),base=new Float32Array(W*D);
for(let y=0;y<D;y++)for(let x=0;x<W;x++){let u=U0+(x+.5)/K,v=V0+(y+.5)/K,h=crag(u,v),m=M.rock,o=0,i=y*W+x;
 // ledges: blend the rock to each ward's floor; the outer rim keeps a rough lip
 for(let w of wards){let q=inward(w,u,v)+(fb(u*.5+w.h,v*.5,2)-.5)*.10,f=1-S(1.0,1.20,q);if(f>0){h=h+(w.h-h)*f;if(q<.99)m=M.floor}}
 let pd=1e9;for(let k=1;k<path.length;k++)pd=Math.min(pd,seg(u,v,path[k-1],path[k])[0]);if(pd<.62&&v>4.6){m=M.path;h=Math.max(0,h*.45)}
 base[i]=h;
 // curtain walls round the open (south) side of each ward
 for(let [n,w] of wards.entries()){let q=inward(w,u,v),t=.62/Math.min(...w.r);if(q>1-t&&q<1&&v>w.c[1]-w.r[1]*.55){let a=Math.atan2(v-w.c[1],u-w.c[0]),L=a*(w.r[0]+w.r[1])/2,cren=((L*1.25%1)+1)%1<.55?.55:0,edge=q>1-t*.42;let z=w.h+2.5+(edge?cren:-.35);if(z>h){h=z;m=edge?M.wall:M.flat;o=100+n}}}
 for(let [n,q] of halls.entries()){let a=Math.abs(u-q.u),b=Math.abs(v-q.v);if(a<q.a&&b<q.b){let z=q.w+q.g*(q.along?1-b/q.b:1-a/q.a);if(z>h){h=z;m=M.roof;o=40+n}}else if(a<q.a-.0&&b<q.b){}}
 for(let [n,q] of towers.entries()){let d=Math.hypot(u-q.u,v-q.v);if(d<q.r){let z;if(q.k==='cone'){let f=d/(q.r);z=q.h+q.r*2.5*(1-f)-.1;if(z>h){h=z;m=M.roof;o=1+n}}else if(d<q.r){let a=Math.atan2(v-q.v,u-q.u),cr=((a/6.2832*9%1)+1)%1<.55?.5:0;z=q.h+(d>q.r*.72?cr:-.3);if(z>h){h=z;m=d>q.r*.72?M.wall:M.flat;o=1+n}}}}
 H[i]=h;mat[i]=m;id[i]=o}
// ambient hollow + cast shadow (light from the left and above)
const L=[-.62,-.30,.72],shade=new Float32Array(W*D);
for(let y=0;y<D;y+=1)for(let x=0;x<W;x+=1){let h=H[y*W+x],s=0;for(let k=1;k<=16;k++){let d=k*.42*(1+k*.05),X=Math.round(x-d*K*.90),Y=Math.round(y-d*K*.43);if(X<0||Y<0)break;let o=H[Y*W+X]-h-d*.95;if(o>0)s=Math.max(s,Math.min(1,o/1.1))}shade[y*W+x]=s}
const bw=W,topPad=Math.ceil(34*LIFT*K)+4,bh=D+topPad,px=new Float32Array(bw*bh*4),rf=new Float32Array(bw*bh*2);
const wallCol=(u,hh,o,nx,rockF)=>{ // stone courses, windows
 let c=[204,197,182],row=Math.floor(hh*2.6),j=((u*1.9+(row&1)*.5)%1+1)%1,e=((hh*2.6)%1+1)%1,mort=(e<.13||j<.09)?.86:1,b=.93+.14*T[((row*37+Math.floor(u*1.9+(row&1)*.5)*17)&65535)];
 let rk=S(.25,.85,rockF);return c.map((v,k)=>(v*mort*b)*(1-rk)+ROCK[k]*(.80+.4*vn(u*2.2,hh*2.2))*rk)};
for(let x=0;x<W;x++){let last=bh,u=U0+(x+.5)/K;
 for(let y=D-1;y>=0;y--){let i=y*W+x,h=H[i],m=mat[i],o=id[i],v=V0+(y+.5)/K,top=Math.floor(y-h*LIFT*K)+topPad;if(top>=last)continue;
  let front=y<D-1?H[i+W]:0,jump=h-front,rows=last-top,vert=(m===M.wall||m===M.roof||m===M.flat)&&jump>.35&&(o!==(y<D-1?id[i+W]:0)||m===M.wall);
  let gx=(H[y*W+Math.min(W-1,x+2)]-H[y*W+Math.max(0,x-2)])*K/4,gy=(H[Math.min(D-1,y+2)*W+x]-H[Math.max(0,y-2)*W+x])*K/4,l=Math.hypot(gx,gy,1),li=Math.max(0,(-gx*L[0]-gy*L[1]+L[2])/l),sh=shade[i];
  for(let r=top;r<last;r++){let hh=(y+topPad-r)/(LIFT*K),c,li2=li,a=1,roof=0;
   if(vert&&hh<h-.05){ // a face looking south
    let nx=0,arch=false,win=false,rockF=0;
    if(o>0&&o<40){let q=towers[o-1];nx=Math.max(-1,Math.min(1,(u-q.u)/q.r));let eave=q.k==='cone'?q.h-.1:q.h-.4;if(q.k==='cone'&&hh>eave){roof=1;c=ROOF.map(z=>z*.72)}else{if(Math.abs(u-q.u)>q.r&&q.k==='cone'){continue}
      let foot=q.b+(fb(u*1.3+o,o*3.1,2)-.5)*2.2;rockF=(foot+1.3-hh)/1.6;win=Math.abs(nx)<.16&&(Math.abs(hh-(q.h-1.7))<.42||Math.abs(hh-(q.h-4.4))<.36)&&rockF<0;if(hh>eave-.45&&q.k!=='cone'&&hh<eave-.1)c=[150,143,130]}}
    else if(o>=100){let w=wards[o-100];rockF=(w.h+.2+(fb(u*1.1+o,hh*.4,3)-.5)*2.6-hh)/1.2;if(o===100){arch=Math.abs(u+1.1)<.85&&hh<w.h+1.2;let al=w.h+.45;arch=Math.abs(u+1.1)<.78&&(hh<al||Math.hypot(u+1.1,hh-al)<.78);if(arch)rockF=0}win=!arch&&rockF<0&&((u*.62%1)+1)%1<.10&&Math.abs(hh-w.h-1.15)<.32;nx=(u-w.c[0])/w.r[0]*.7}
    else if(o>=40){let q=halls[o-40];if(!q.along){let g=q.w+q.g*(1-Math.abs(u-q.u)/q.a);rockF=0}else if(hh>q.w-.12){roof=1;c=ROOF.map(z=>z*.72)}let ph=((u-q.u)/.78%1+1.5)%1;win=Math.abs(ph-.5)<.17&&(Math.abs(((hh-q.z)%2.3)-1.3)<.45)&&hh<q.w-.4;if(o===40)win=win||false}
    c=c||wallCol(u,hh,o,nx,rockF);li2=.80-nx*.36;if(arch){let bar=((u+1.1)*4.2%1+1)%1<.2||((hh*3.1)%1+1)%1<.16;c=bar?[96,74,48]:[40,33,28];li2=.95}if(win){c=[52,52,64];li2=.9}
    let ao=S(0,1.4,hh-front);li2*=.72+.28*ao;li2*=1-sh*.30;if(SN&&rockF>.6)c=c.map((z,k)=>z+([232,238,243][k]-z)*SN*.35*vn(u*2,hh*3));
    c=c.map((z,k)=>z*(.34+.80*li2)+(1-li2)*[4,8,22][k]);
   }else{
    let steep=l,n=fb(u*.9,v*.9,3),r2=rid(u*1.1+5,v*1.1,3);
    if(m===M.rock){let g=1-S(1.5,8,h+n*4-2),st=S(1.2,2.4,l);g*=1-st*.8;let R=ROCK.map((z,k)=>z*(.92+.16*n)+(r2-.4)*8);c=R.map((z,k)=>z+(GRASS[k]*(.9+.2*n)-z)*g);let line=SN?1.5:23+n*6,sn=S(line,line+(SN?3:6),h+r2*4)*(1-S(2.6,4.2,l)*.6);c=c.map((z,k)=>z+([242,246,250][k]-z)*sn*(SN?SN:1));a=S(.1,3.6,h+(n-.5)*2.4);if(m===M.rock&&h<2.2)a*=1}
    else if(m===M.floor){c=[178,165,138].map(z=>z*(.88+.22*n));if(SN)c=c.map((z,k)=>z+([236,241,246][k]-z)*SN*.6)}
    else if(m===M.path){c=[190,172,136].map(z=>z*(.86+.26*n));a=S(15,11.5,v)}
    else if(m===M.flat){c=[176,168,152].map(z=>z*(.92+.14*n));if(SN)c=c.map((z,k)=>z+([238,243,247][k]-z)*SN*.7)}
    else if(m===M.wall)c=[214,208,194];
    else{roof=1;let tile=((h*2.4%1)+1)%1<.16?.86:1;c=ROOF.map((z,k)=>z*tile*(.95+.16*n));if(SN)c=c.map((z,k)=>z+([240,244,248][k]-z)*SN*S(.25,.75,n+.18))}
    let q=.40+.84*li2;if(m===M.rock){let lt=Math.max(0,(gx*.56+gy*.52+.645)/l),cool=1-Math.min(1,lt*1.45),sun=(.62+.64*lt)*(1-sh*.22);c=c.map((z,k)=>{z*=sun;z+=([84,98,128][k]-z)*cool*(.32+.10*sh);return z+[18,11,-5][k]*Math.max(0,lt-.5)*1.6})}else{q*=1-sh*.36;c=c.map((z,k)=>z*q+(1-Math.min(1,li2*1.3))*[10,16,34][k])}
   }
   let p=(r*bw+x)*4;px[p]=c[0]*a;px[p+1]=c[1]*a;px[p+2]=c[2]*a;px[p+3]=a;let f=(r*bw+x)*2;rf[f]=roof?(c[0]/ROOF[0]+c[1]/ROOF[1])/2:0;rf[f+1]=roof}
  last=top}}
// contact shadow to the right of the crag is painted by the map; halve twice for smooth edges
const q=2,w2=bw/q|0,h2=bh/q|0,buf=Buffer.alloc(w2*h2*4);for(let y=0;y<h2;y++)for(let x=0;x<w2;x++){let s=[0,0,0,0];for(let j=0;j<q;j++)for(let i=0;i<q;i++){let p=((y*q+j)*bw+x*q+i)*4;for(let k=0;k<4;k++)s[k]+=px[p+k]}let o=(y*w2+x)*4,a=s[3];for(let k=0;k<3;k++)buf[o+k]=a?Math.max(0,Math.min(255,s[k]/a)):0;buf[o+3]=a/(q*q)*255}
const rb=Buffer.alloc(w2*h2*4);for(let y=0;y<h2;y++)for(let x=0;x<w2;x++){let s=0,n=0;for(let j=0;j<q;j++)for(let i=0;i<q;i++){let f=((y*q+j)*bw+x*q+i)*2;s+=rf[f]*rf[f+1];n+=rf[f+1]}let o=(y*w2+x)*4,g=n?Math.max(0,Math.min(255,s/n/1.6*255)):0;rb[o]=rb[o+1]=rb[o+2]=g;rb[o+3]=n/(q*q)*255}
fs.writeFileSync(out,buf);fs.writeFileSync(out+'.roof',rb);console.log(JSON.stringify({w:w2,h:h2,ppu:K/q,ox:-U0,oy:-V0+topPad/K}));

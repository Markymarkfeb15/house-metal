// Native aesthetic family details for two named capital prototypes. Decorative architecture only.
export function familyArchitecture(T,{shape,mats,style,level,roofGeometry}){
 const raven=style==='raven',crimson=style==='crimson';if(!raven&&!crimson)return null;
 const P=raven?{body:[.0822827,.0886556,.1094617],shade:[.0295568,.0343398,.0466651],light:[.184475,.191202,.219526],recess:[.021219,.022174,.031896],roof:[.040915,.025187,.045186],accent:[.191202,.023153,.051269],wood:[.078187,.045186,.054480]}:{body:[.4735315,.3515326,.2541521],shade:[.2541521,.1811642,.1301365],light:[.7083758,.5520114,.3712377],recess:[.0975873,.0561285,.0528606],roof:[.4178851,.0578054,.0481718],accent:[.52,.16,.048],wood:[.205079,.076185,.0561285]};
 const add=(name,c)=>{mats[name]=new T.MeshStandardMaterial({name,color:new T.Color().setRGB(...c),roughness:.93,metalness:0})};
 for(let [name,c] of Object.entries(P))add('family-'+name,c);
 for(let i=0;i<5;i++)add('family-block'+i,P.body.map(v=>v*(.65+i*.14)));
 for(let i=0;i<5;i++)add('family-tile'+i,P.roof.map(v=>v*(.72+i*.15)));
 for(let [a,b] of Object.entries({stone:'body',stoneDark:'shade',plaster:'body',roof:'roof',slate:'roof',roofRed:'roof',trim:'light',gold:'accent',wood:'wood',woodDark:'shade',door:'recess',iron:'shade'})){mats[a].color.copy(mats['family-'+b].color);mats[a].roughness=.93}
 mats.HouseCloth.color.setRGB(.5647115056965487,.5647115056965487,.5647115056965487);mats.HouseCloth.name='HouseBanner';mats.HouseCloth.roughness=.85;
 const plain=(x,y,z,w,h,d,m,rot=0)=>shape(new T.BoxGeometry(Math.max(.001,w),Math.max(.001,h),Math.max(.001,d)),x,y,z,m,rot);
 const cylinder=(x,y,z,r,r0,h,m,n=8)=>shape(new T.CylinderGeometry(r,r0,h,n),x,y,z,m);
 const quad=(pts,m)=>{let v=[...pts[0],...pts[1],...pts[2],...pts[0],...pts[2],...pts[3]],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();g.setAttribute('uv',new T.Float32BufferAttribute(new Array(12).fill(0),2));shape(g,0,0,0,m)};
 const stone=(x,z,w,y,h,rot,openings=[],th=.045)=>{
  const C=Math.cos(rot),S=Math.sin(rot),project=(u,v,d)=>[x+u*C+d*S,v,z-u*S+d*C],rows=Math.max(2,Math.ceil(h/.29)),dy=h/rows,bw=raven?.40:.36;
  for(let i=0;i<rows;i++){let b=y+i*dy+(i?.009:0),t=y+(i+1)*dy-(i===rows-1?0:.009),cuts=[[-w/2,w/2]];
   for(let o of openings){if(t<o.b||b>o.head+o.rise)continue;let half=b<=o.head?o.r:raven?o.r*Math.max(0,1-(b-o.head)/o.rise):o.r*Math.sqrt(Math.max(0,1-((b-o.head)/o.rise)**2));cuts=cuts.flatMap(([a,b])=>[[a,Math.min(b,o.x-half)],[Math.max(a,o.x+half),b]]).filter(([a,b])=>b-a>.045)}
   let l=-w/2-(i%2)*bw*.5;
   for(let j=0;l<w/2;l+=bw,j++)for(let [a,b0] of cuts){let x0=Math.max(a,l),x1=Math.min(b0,l+bw);if(x1-x0<.04)continue;x0+=x0<=-w/2+.001?0:.008;x1-=x1>=w/2-.001?0:.008;if(x1-x0<.025)continue;let q=project((x0+x1)/2,(b+t)/2,-th/2);plain(...q,x1-x0,t-b,th,'family-block'+((i*7+j*3)%5),rot)}
  }
  for(let o of openings){let rim=Math.min(.07,o.r*.35),depth=.062;
   for(let sign of [-1,1]){let q=project(o.x+sign*(o.r+rim*.5),(o.b+o.head)/2,depth-.025);plain(...q,rim,o.head-o.b,.10,'family-light',rot)}
   if(raven){ // Tall, pointed lance-window profile and narrow dark jamb.
    for(let side of [-1,1]){let a=[o.x+side*o.r,o.head],b=[o.x+side*(o.r+rim),o.head],c=[o.x,o.head+o.rise+rim],d=[o.x,o.head+o.rise];quad([a,b,c,d].map(q=>project(...q,depth)),side===1?'family-light':'family-body')}
   }else{for(let j=0;j<9;j++){let a=(j+.04)*Math.PI/9,b=(j+.96)*Math.PI/9;quad([[o.x+o.r*Math.cos(a),o.head+o.rise*Math.sin(a)],[o.x+(o.r+rim)*Math.cos(a),o.head+(o.rise+rim)*Math.sin(a)],[o.x+(o.r+rim)*Math.cos(b),o.head+(o.rise+rim)*Math.sin(b)],[o.x+o.r*Math.cos(b),o.head+o.rise*Math.sin(b)]].map(q=>project(...q,depth)),j%2?'family-light':'family-body')}}
   if(o.door){let q=project(o.x,(o.b+o.head)/2,-th-.011);plain(...q,o.r*1.93,o.head-o.b,.018,'family-wood',rot);for(let j of [-1,0,1]){let q=project(o.x+j*o.r*.49,(o.b+o.head)/2,-th+.003);plain(...q,.012,o.head-o.b,.01,'family-recess',rot)}}
  }
 };
 const box=(x,y,z,w,h,d,m)=>{
  if(!['stone','stoneDark','plaster'].includes(m)||h<.42||w<.29||d<.29){plain(x,y,z,w,h,d,m);return}
  let th=Math.min(.038,w*.11,d*.11);plain(x,y,z,w-2*th,h,d-2*th,'family-recess');
  for(let [px,pz,width,rot] of [[x,z+d/2,w,0],[x,z-d/2,w,Math.PI],[x+w/2,z,d,Math.PI/2],[x-w/2,z,d,-Math.PI/2]])stone(px,pz,width,y-h/2,h,rot,[],th)
 };
 const cyl=(x,y,z,r,r0,h,m,n=8)=>{
  if(!['stone','stoneDark'].includes(m)||h<.72||Math.min(r,r0)<.22){cylinder(x,y,z,r,r0,h,m,n);return}
  const sides=crimson?8:n,th=.019,rows=Math.ceil(h/.27);cylinder(x,y,z,r-th,r0-th,h,'family-recess',sides);
  for(let i=0;i<rows;i++)for(let j=0;j<sides;j++){let a=j*Math.PI*2/sides,b=(j+1)*Math.PI*2/sides,v0=i/rows+(i?.008/h:0),v1=(i+1)/rows-(i===rows-1?0:.008/h),at=(v,t)=>{let rr=r0+(r-r0)*v;return[x+rr*(Math.sin(a)*(1-t)+Math.sin(b)*t),y-h/2+h*v,z+rr*(Math.cos(a)*(1-t)+Math.cos(b)*t)]};quad([at(v0,.007),at(v0,.993),at(v1,.993),at(v1,.007)],'family-block'+((i*11+j*3)%5))}
 };
 const oct=(w,d)=>[[-w*.33,d*.5],[w*.33,d*.5],[w*.5,d*.33],[w*.5,-d*.33],[w*.33,-d*.5],[-w*.33,-d*.5],[-w*.5,-d*.33],[-w*.5,d*.33]];
 const roof=(x,y,z,w,d,h,m)=>{
  if(raven){
   // Long feathered ridgeline and overlapping dark slate courses. Retain the same overall hipped-gable envelope.
   roofGeometry(x,y-.012,z,w,d,h,'family-roof',.82);
   for(let side of [-1,1])for(let row=0;row<5;row++){let a=row/5,b=(row+1)/5,n=Math.max(3,Math.ceil(d/.29)),za=d*.5*(.82+.18*a),zb=d*.5*(.82+.18*b);
    for(let j=0;j<n;j++){let t0=j/n,t1=(j+1)/n-.006,X0=x+side*w*.5*a,X1=x+side*w*.5*b,Y0=y+h*(1-a),Y1=y+h*(1-b),pts=[[X0,Y0,z-za+2*za*t0],[X0,Y0,z-za+2*za*t1],[X1,Y1,z-zb+2*zb*t1],[X1,Y1,z-zb+2*zb*t0]];quad(side===1?pts:pts.reverse(),'family-tile'+((row*7+j)%5))}
   }
   plain(x,y+h+.015,z,.055,.035,d*.82,'family-light');
   for(let side of [-1,1]){plain(x+side*w*.48,y+.028,z,.055,.056,d*.95,'family-light');for(let j=0;j<Math.max(2,Math.floor(d/.42));j++){let zz=z-d*.40+j*d*.80/Math.max(1,Math.floor(d/.42)-1);plain(x+side*w*.47,y+.07,zz,.085,.10,.13,'family-body')}}
  }else{
   // The octagonal precinct motif: chamfered red tile roof, radial facets and stone ring coping.
   let ring=oct(w,d),pts=ring.map(([u,v])=>[x+u,y,z+v]);
   for(let j=0;j<8;j++){let a=ring[j],b=ring[(j+1)%8];for(let row=0;row<5;row++){let t0=row/5,t1=(row+1)/5,ra=1-.89*t0,rb=1-.89*t1,ya=y+h*t0,yb=y+h*t1;let p=[ [x+a[0]*ra,ya,z+a[1]*ra],[x+b[0]*ra,ya,z+b[1]*ra],[x+b[0]*rb,yb,z+b[1]*rb],[x+a[0]*rb,yb,z+a[1]*rb] ];quad(p,'family-tile'+((row*3+j)%5))}
    let dx=b[0]-a[0],dz=b[1]-a[1],len=Math.hypot(dx,dz),rot=Math.atan2(-dz,dx);plain(x+(a[0]+b[0])/2,y+.02,z+(a[1]+b[1])/2,len,.055,.055,'family-light',rot)}
   let g=new T.CylinderGeometry(1,1,.045,8);g.scale(w*.061,1,d*.061);shape(g,x,y+h+.022,z,'family-accent');
  }
 };
 const hall=(x,z,w,d,h,wall,roofmat,doors=1)=>{
  plain(x,.09,z,w+.1,.18,d+.1,'family-shade');plain(x,.15,z,w+.10,.06,d+.10,'family-light');
  let ring=raven?[[-w/2,d/2],[w/2,d/2],[w/2,-d/2],[-w/2,-d/2]]:oct(w,d);
  // Continuous inset backing along all actual rectilinear/diagonal wall faces.
  for(let j=0;j<ring.length;j++){let a=ring[j],b=ring[(j+1)%ring.length],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),rot=Math.atan2(-dz,dx),px=x+(a[0]+b[0])/2,pz=z+(a[1]+b[1])/2,sn=Math.sin(rot),cs=Math.cos(rot);
   plain(px-sn*.05,h*.5+.10,pz-cs*.05,l,h,.05,'family-recess',rot);
   let ops=[];if(j===0){for(let n=0;n<doors;n++){let u=(n-(doors-1)/2)*l*.33,r=Math.min(l*.12,.22),rise=raven?Math.min(h*.27,.34):r;ops.push({x:u,b:.13,head:.1+h*.63-rise,r,rise,door:true})}}
   else if(l>.50){let r=Math.min(.10,l*.14),rise=raven?.17:r;ops.push({x:0,b:.1+h*.56,head:.1+h*.72,r,rise})}
   stone(px,pz,l,.10,h,rot,ops,.045);
   plain(px+sn*.005,h*.87+.1,pz+cs*.005,l,.043,.08,'family-light',rot);
   if(crimson||raven&&j===0)for(let sign of [-1,1]){let u=sign*l*.43,xx=px+u*cs,zz=pz-u*sn;plain(xx,.1+h*.50,zz,.09,h*.94,.085,'family-light',rot);plain(xx,.16,zz,.14,.12,.13,'family-shade',rot)}
  }
  roof(x,h+.08,z,w+.23,d+.20,w*.30*(raven?1.42:1.04),roofmat);
  if(level>=4&&w>1.30){let yy=.10+h*.82,F=z+d/2+.08;plain(x,yy,F,.24,.19,.035,'family-accent');if(raven){let g=new T.ConeGeometry(.055,.18,3);g.rotateZ(-Math.PI*.19);shape(g,x,yy,F+.025,'family-light')}else{let g=new T.CylinderGeometry(.074,.074,.026,8);g.rotateX(Math.PI/2);shape(g,x,yy,F+.026,'family-light')}}
 };
 return {box,cyl,roof,hall};
}

// Restore original roof-eave extents with real connected trim only. No invisible bounding points.
export function restoreFamilyEave(T,root,e,mats,kind){
 root.updateMatrixWorld(true);let b=new T.Box3().setFromObject(root,true);
 for(let sign of [-1,1]){let actual=sign===1?b.max.x:b.min.x,target=sign===1?e.max[0]:e.min[0],gap=sign*(target-actual);if(gap<=.0001)continue;
  let best=null;for(let mesh of root.children){let p=mesh.geometry.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);if(Math.abs(x-actual)>.00015)continue;if(!best||y>best[1])best=[x,y,z]}}
  if(!best)continue;let w=gap+.06,y=Math.max(e.min[1]+.035,Math.min(e.max[1]-.035,best[1])),z=Math.max(e.min[2]+.16,Math.min(e.max[2]-.16,best[2]));let g=new T.BoxGeometry(w,.07,.32);g.translate(target-sign*w/2,y,z);let m=new T.Mesh(g,mats['family-light']);m.name=kind+'-original-eave-coping';root.add(m)
 }
}

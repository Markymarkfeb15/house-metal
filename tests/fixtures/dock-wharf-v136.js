// Original v0.136.0 painter for native, identical-camera regression photos only.
function hmDrawDockWharf(q){
 let p=S.p[q.i],art=realmArt[islandArtHouse(p.owner)]||realmArt[10],z=Math.min(.38,2.05/mapZoom,Math.max(.09,q.span/52)),a=Math.atan2(q.dy/.56,q.dx-q.dy*.34/.56)-Math.PI/2,angle=Math.round(a*16)/16,variant=q.i%3,roof=art.roof,stone=art.stone,trim=art.trim,wood='#94734c';
 ctx.save();ctx.translate(q.x+q.dx*(q.close?2:0),q.y+q.dy*(q.close?2:0));ctx.scale(z,z);
 cachedModel(ctx,'harbor:dock:'+p.owner+':'+variant+':'+q.close+':'+angle,126,126,63,63,g=>campaignSolid(g,({box,face,cone})=>{
   // Stone abutment; plank jetty with a proper T-berth, visible pilings, loading crane and cargo.
   box(0,0,-2,18,8,4,stone);
   for(let y=2;y<=27;y+=6)for(let x of [-4,4])box(x,y,-5,1.7,1.7,8,'#584b3b');
   box(0,12,0,11,29,3,wood);box(0,25,0,variant===1?28:23,6,3,wood);
   for(let y=-1;y<=25;y+=3)box(0,y,3,10.7,.24,.12,'#b09869');
   for(let x of [-9,0,9]){box(x,25,-4,1.9,2,9,trim);box(x,25,5,2.4,2.5,.8,'#d0ba7a')}
   // Timber mast, crossbeam and pulley above two loading crates.
   box(-8,16,3,1.4,1.4,12,trim);box(-3,16,14,11,1.2,1.4,wood);box(2,16,7,.45,.45,7,'#3f362c');box(2,16,5,2.8,2,2.4,'#a4885f');
   for(let [x,y] of [[3,6],[3,10],[-3,18]])box(x,y,3,2.6,2.4,2.3,'#ad8c58');
   // Harbor master's cabin on land, omitted when an existing decorative harbor is next to it.
   if(!q.close){box(-5,-6,0,10,9,7,stone);let X=6,Y=5.4,H=7,R=11.3;
    let f=[[ -5-X,-6-Y,H],[-5+X,-6-Y,H],[-5+X,-6,R],[-5-X,-6,R]];face(f,roof);face(f.slice().reverse(),roof);
    f=[[-5-X,-6,R],[-5+X,-6,R],[-5+X,-6+Y,H],[-5-X,-6+Y,H]];face(f,roof);face(f.slice().reverse(),roof);
    box(-5,-1.4,0,2.7,.45,4.6,trim);
   }
   // A navy house-color pennant and lantern signal identify a working transfer dock.
   box(7,5,1,.8,.8,15,trim);box(7,5,16,1.8,1.8,1.7,'#dbc483');
   let f=[[7,5,14],[14,5,12.9],[14,5,9],[7,5,10]];face(f,colors[p.owner]||roof);face(f.slice().reverse(),colors[p.owner]||roof);
   // A moored transport with a sail furled around the mast: visually distinct from passing fishing boats.
   let side=variant===2?-1:1,X=side*10.5,shape=[[X-2,8,-1],[X+2,8,-1],[X+3,11,0],[X+3,20,0],[X,25,0],[X-3,20,0],[X-3,11,0]];
   face(shape,'#61442c');face(shape.slice().reverse(),'#61442c');
   box(X,15.6,-1,4.7,11,2,'#946e46');box(X,15.6,1,4.1,10,1,'#b79a68');box(X,15.6,2,.7,.7,12,'#735139');box(X+1,15.6,9,2,1.6,5,'#d3c8a6')
  },angle));
 ctx.restore();
}

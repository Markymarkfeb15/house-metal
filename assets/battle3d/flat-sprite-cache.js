/* Optional battle-art cache. Compose ordinary body+face in native sheet pixels, then scale once.
 * A sheet-object identity avoids stale reuse even after an atlas is evicted/reloaded or tinted.
 * 12 MiB of RGBA backing stores; no original sheet is retained by the crop cache. */
(()=>{
  const cap=12*1024*1024,entries=new Map(),ids=new WeakMap();let serial=0,bytes=0,hits=0,misses=0,evictions=0;
  function evict(){const [key,v]=entries.entries().next().value;entries.delete(key);bytes-=v.bytes;v.cv.width=v.cv.height=0;evictions++}
  function get(sheet,at,look){
    const f=sheet?.j?.frames?.[at],h=sheet?.j?.heads?.[look&3]?.[at];if(!f||!h||!sheet.im||!sheet.hd)return null;
    let id=ids.get(sheet);if(!id){id=++serial;ids.set(sheet,id)}const key=id+'|'+at+'|'+(look&3),cached=entries.get(key);
    if(cached){hits++;entries.delete(key);entries.set(key,cached);return cached}misses++;
    const x=-Math.max(f[4],h[4]),y=-Math.max(f[5],h[5]),w=Math.max(f[2]-f[4],h[2]-h[4])-x,H=Math.max(f[3]-f[5],h[3]-h[5])-y,size=w*H*4;
    if(!Number.isSafeInteger(size)||size<=0||size>cap)return null;
    while(bytes+size>cap&&entries.size)evict();let cv;
    try{cv=document.createElement('canvas');cv.width=w;cv.height=H;const g=cv.getContext('2d');if(!g)throw Error('canvas unavailable');
      for(const [q,im] of [[f,sheet.im],[h,sheet.hd]])g.drawImage(im,q[0],q[1],q[2],q[3],-q[4]-x,-q[5]-y,q[2],q[3]);
      const v={cv,x,y,bytes:size};entries.set(key,v);bytes+=size;return v;
    }catch{if(cv)cv.width=cv.height=0;return null}
  }
  globalThis.hmFlatSprites=Object.freeze({get,stats:()=>({bytes,entries:entries.size,hits,misses,evictions,cap}),clear:()=>{while(entries.size)evict()}});
})();

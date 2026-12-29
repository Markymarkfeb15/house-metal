// House Metal: unpacks and colours one sheet of second moves away from the page (battle-moves.js), so a battle never waits for it. Same colouring as rt3dTint.
const pic=async u=>{const r=await fetch(u);if(!r.ok)throw Error(r.status);return createImageBitmap(await r.blob())};
const sheet=(im,mask,color,shine)=>{const W=im.width,H=im.height,cv=new OffscreenCanvas(W,H),g=cv.getContext('2d',{willReadFrequently:true});
 if(mask){g.drawImage(mask,0,0,W,H);const m=g.getImageData(0,0,W,H).data;g.clearRect(0,0,W,H);g.drawImage(im,0,0);const px=g.getImageData(0,0,W,H),d=px.data,n=parseInt(color.slice(1),16),c=[n>>16&255,n>>8&255,n&255].map(v=>Math.max(.16,v/255*shine));
  for(let i=0;i<d.length;i+=4){const k=m[i]/255;if(k<.04||!d[i+3])continue;for(let j=0;j<3;j++)d[i+j]*=1-k+k*c[j]}g.putImageData(px,0,0);mask.close()}else g.drawImage(im,0,0);
 im.close();const out=cv.transferToImageBitmap();cv.width=cv.height=0;return out};
onmessage=async e=>{const {id,url,v,color,shine}=e.data,at=x=>url+x+'?v='+v;
 try{const r=await fetch(at('.json'));if(!r.ok)throw Error(r.status);const j=await r.json(),house=x=>color?pic(at(x)):null,im=sheet(await pic(at('.webp')),await house('-house.webp'),color,shine),hd=j.heads?sheet(await pic(at('-heads.webp')),await house('-heads-house.webp'),color,shine):null;postMessage({id,j,im,hd},[im,...(hd?[hd]:[])])}
 catch{postMessage({id})}};

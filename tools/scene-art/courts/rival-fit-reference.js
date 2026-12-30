function fit(r){
 const d=drawer(),stage=r.querySelector('.rcStage'),head=d.querySelector('.drawerTop'),w=r.clientWidth,h=r.clientHeight;
 if(!w||!h)return;
 r.style.setProperty('--rcTop',(head?.getBoundingClientRect().height||44)+'px');
 const aw=Math.max(w,h*RATIO),ah=aw/RATIO;
 let top=(h-ah)*.42;
 const f=r.querySelector('.rcFoot');r.style.setProperty('--rcFootHeight',(f?.offsetHeight||190)+'px');const a=stage.querySelector('.rcActor[data-slot="0"]');
 if(f&&a){const bottom=(parseFloat(a.style.top)+parseFloat(a.style.height))/100*ah;top=Math.max(h-ah,Math.min(top,h-f.offsetHeight-bottom-5))}
 const left=(w-aw)/2,clip=-left/aw;
 // On the taller phones the portrait is a little wider than the screen.
 // Keep each attendant's existing pose and height, moving only the lateral
 // anchor the few pixels needed to keep their weapon and shoulders visible.
 for(const i of stage.querySelectorAll('.rcActor')){let x=+i.dataset.anchorX,iw=parseFloat(i.style.width)/100;if(i.dataset.side!=='throne')x=Math.max(clip+.008,Math.min(1-clip-iw-.008,x));i.style.left=x*100+'%';const reflection=stage.querySelector('.rcReflection[data-reflect-slot="'+i.dataset.slot+'"]');if(reflection)reflection.style.left=i.style.left}
 stage.style.width=aw+'px';stage.style.height=ah+'px';stage.style.left=left+'px';stage.style.top=top+'px';
}

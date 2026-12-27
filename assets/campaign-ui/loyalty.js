// Tax and loyalty (v0.128.0). The rules are LOYALTY, loyaltyMood and loyaltySeason in index.html; this file is what the player sees of them.
(()=>{
 const pct=n=>(n>0?'+':'−')+Math.round(Math.abs(n)*100)+'%',names=['Low','Normal','High'];
 const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];
 const effect=m=>!m.gold&&!m.recruit?'Pays in full.':pct(m.gold)+' gold, '+pct(m.recruit)+' health for new troops.';
 // What the next season brings at each tax, from the real ledger.
 function offers(){let was=S.tax;try{return names.map((name,k)=>{S.tax=k;return {name,k,net:net()}})}finally{S.tax=was}}
 const trend=['Loyalty rises 4 a season, up to 100','Loyalty settles at 85','Loyalty falls 4 a season'];
 function panel(i=null){let mine=S.p.filter(own),moods=LOYALTY.moods.map(m=>({m,n:mine.filter(p=>loyaltyMood(p)===m).length})),p=i==null?null:S.p[i];
  let here=p&&own(p)?'<div class="loyalHere"><div><strong>'+p.name+' is '+loyaltyMood(p).name.toLowerCase()+'</strong><span>'+loyaltyOf(p)+' of 100</span></div><div class="loyalBar" role="img" aria-label="Loyalty '+loyaltyOf(p)+' of 100"><i style="width:'+loyaltyOf(p)+'%"></i>'+LOYALTY.moods.slice(0,-1).map(m=>'<b style="left:'+m.from+'%"></b>').join('')+'</div><small>'+effect(loyaltyMood(p))+'</small></div>':'';
  return '<section class="taxPanel"><div class="provinceSectionHeading"><span>Taxes</span><small>For all your provinces</small></div><div class="taxChoices" role="radiogroup" aria-label="Taxes">'+offers().map(o=>'<button type="button" role="radio" aria-checked="'+(S.tax===o.k)+'" class="'+(S.tax===o.k?'active':'')+'" data-tax="'+o.k+'" onclick="hmTax.set('+o.k+')"><strong>'+o.name+'</strong><b>'+(o.net>0?'+':o.net<0?'−':'')+Math.abs(o.net).toLocaleString('en-US')+' G</b><small>'+trend[o.k]+'</small></button>').join('')+'</div>'+here+
   '<div class="loyalMoods">'+moods.map(({m,n})=>'<div class="'+(n?'':'none')+'"><strong>'+n+'</strong><span><b>'+m.name+'</b> '+(m.from?m.from+' or more':'under '+LOYALTY.moods[LOYALTY.moods.length-2].from)+'. '+effect(m)+'</span></div>').join('')+'</div><p class="muted">Hunger, sieges and occupation cost loyalty too. A Magistrate or a Peacemaker governor wins it back. Rival houses follow the same rules.</p></section>'}
 function set(k){if(![0,1,2].includes(k)||S.tactical)return;S.tax=k;save();render()}
 // One line for every mood that changed this season, not one for each province.
 function report(before){let down=new Map(),up=new Map(),rank=m=>LOYALTY.moods.indexOf(m);S.p.forEach((p,i)=>{let was=before[i];if(!own(p)||!was)return;let now=loyaltyMood(p);if(now===was)return;let m=rank(now)>rank(was)?down:up;m.set(now,[...(m.get(now)||[]),p.name])});
  const say=(ps,m,again)=>{let few=ps.length>4?ps.length+' of your provinces':list(ps);return few+(ps.length>1?' are ':' is ')+(again&&!m.gold?'content again':'now '+m.name.toLowerCase())+'. '+effect(m)};
  for(let [m,ps] of up)note(say(ps,m,true));for(let [m,ps] of down)note('Loyalty is falling: '+say(ps,m,false))}
 globalThis.hmTax={panel,set,report};globalThis.hmTaxPanel=(i=null)=>panel(i);
 let css=document.createElement('style');css.textContent=`
.taxPanel{margin:12px 0}
.taxChoices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:8px 0}
.taxChoices button{min-height:92px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:3px;padding:9px 5px;text-align:center}
.taxChoices button strong{font:600 16px Georgia,serif}.taxChoices button b{font:600 17px Georgia,serif;color:#ffe3a6}
.taxChoices button small{font:12px/1.3 system-ui;color:#d6cdb6}
.taxChoices button.active{outline:2px solid #e3c277;outline-offset:-2px;background:linear-gradient(#5b4176,#46305f)!important}
.loyalHere{background:#121d25;border-radius:5px;padding:10px 12px;margin:8px 0}
.loyalHere>div:first-child{display:flex;justify-content:space-between;gap:10px;color:#efe4c8;font:15px Georgia,serif}.loyalHere small{color:#cfc6b0;font:13px system-ui}
.loyalBar{position:relative;height:10px;margin:8px 0;border-radius:5px;background:#0a1217;overflow:hidden;border:1px solid #5d5548}
.loyalBar i{display:block;height:100%;background:linear-gradient(90deg,#b8543b,#d9b66c 60%,#8fbf74)}.loyalBar i{background-size:100% 100%}
.loyalBar b{position:absolute;top:0;bottom:0;width:2px;background:#f2e2b8aa}
.loyalMoods{display:grid;gap:1px;margin:8px 0}
.loyalMoods>div{display:flex;align-items:center;gap:12px;padding:7px 4px;border-top:1px solid #8b795126;color:#efe4c8}
.loyalMoods strong{flex:none;width:30px;text-align:center;font:600 20px Georgia,serif;color:#ffe3a6}.loyalMoods span{font:13.5px/1.35 system-ui;color:#cfc6b0}.loyalMoods span b{color:#efe4c8}
.loyalMoods .none strong{color:#7f7a6c}`;
 document.head.append(css);
})();

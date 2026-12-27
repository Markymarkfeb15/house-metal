// The season report (v0.128.0): what touches the player's house comes first, his own work next, and other houses' news is folded away.
// note() hands every line of the season to hmSeasonNews, so a line that reads like last season's is not lost and nothing is cut at 18.
(()=>{
 const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
 const word=s=>new RegExp('(^|[^A-Za-z])'+s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![A-Za-z0-9])');
 const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];
 const seasonNames=['Spring','Summer','Autumn','Winter'];
 let run=null;
 const myNames=()=>{let names=new Set(S.p.filter(own).map(p=>p.name));for(let h of Object.values(S.heroes||{}))if(h?.name&&!(h.house>0))names.add(h.name);
  for(let a of S.armies)if(a.owner===0){names.add(a.name);if(a.commander)names.add(a.commander)}for(let g of governorRecords())if(g.owner===0)names.add(g.name);names.delete(undefined);return names};
 const theirNames=()=>{let names=new Set();for(let a of S.armies)if(a.owner>0){names.add(a.name);if(a.commander)names.add(a.commander)}for(let l of Object.values(S.rivalLords||{}))if(l?.name)names.add(l.name);
  for(let h=1;h<houses.length-1;h++)names.add('House '+houses[h]);names.delete(undefined);return names};
 const begin=()=>{run={lines:[],gold:S.gold,food:S.food,lands:S.p.map((p,i)=>p.owner===0?i:-1).filter(i=>i>=0),mine:myNames(),theirs:theirNames()}};
 const DANGER=/Loyalty is falling|declares war on|threatens|lays siege to|launches an? (assault|invasion)|raided|BRIGAND THREAT|INVASION WARNING|Scouts warn|is assembling forces|has fallen|surrenders|spoiled|forced to retreat|suffered a battle wound|taken prisoner|\bLost\b|claims? the crown|Bounty (expired|cancelled)|slips away|escapes? as|has too little|deserts?|lapsed/;
 // Put every line in one of three lists and join those that say the same thing.
 function sort(lines,extra={}){
  let mine=new Set([...(run?.mine||[]),...myNames()]),theirs=new Set([...(run?.theirs||[]),...theirNames()]);for(let n of mine)theirs.delete(n);
  let my=[...mine].map(word),their=[...theirs].map(word),house=word('House '+houses[0]),had=extra.had||new Set(),out={alert:[],mine:[],realm:[]};
  let wars=[],otherWars=0,trained=new Map(),count=new Map();
  for(let text of lines){let m;
   if(/^Season advanced\./.test(text)||/^Treasury change:/.test(text))continue;
   if(m=text.match(/^House (\S+) declares war on House (\S+)/)){if(m[2]===houses[0])wars.push(m[1]);else{otherWars++;out.realm.push(text)}continue}
   if(m=text.match(/^(.+): (\d+) HP (.+) trained\.$/)){let k=m[1]+'|'+m[3]+'|'+m[2];trained.set(k,(trained.get(k)||0)+1);continue}
   if(count.has(text)){count.get(text).n++;continue}
   let i=S.p.findIndex(p=>word(p.name).test(text)),taken=/ captures /.test(text)&&had.has(i)&&!own(S.p[i]);
   let ours=taken||house.test(text)||/\b[Yy]our\b|\bYou\b/.test(text)||my.some(r=>r.test(text)),foreign=/^Houses \S+ and \S+ /.test(text)||their.some(r=>r.test(text)),where=ours&&!/^Houses \S+ and \S+ agree/.test(text)||!foreign&&!/^(Scouts discover|Story:|The containment|Border clash)/.test(text)?(taken||DANGER.test(text)?'alert':'mine'):'realm';
   // A house at war with yours that gathers men beside your land is news for you.
   if(where==='realm'&&(m=text.match(/^House (\S+) is assembling forces near /))&&i>=0&&neighbors(i).some(j=>own(S.p[j]))&&kingdomAtWar(0,houses.indexOf(m[1]))){where='alert';text=text.replace(/\.$/,', beside your land.')}
   let line={text,n:1,place:where!=='realm'&&i>=0?i:null};count.set(text,line);out[where].push(line)}
  if(wars.length)out.alert.unshift({text:(wars.length===1?'House ':'Houses ')+list(wars)+' declared war on you.',n:1,place:null});
  for(let [k,n] of trained){let [place,what,hp]=k.split('|'),i=S.p.findIndex(p=>p.name===place);out.mine.unshift({text:(n>1?n+' ':'')+(n>1?what:what.replace(/men$/,'man').replace(/^Archers$/,'Archer').replace(/^Battle mages$/,'Battle mage'))+' trained at '+place+', '+hp+' HP'+(n>1?' each':'')+'.',n:1,place:i<0?null:i})}
  out.realm=out.realm.map(x=>typeof x==='string'?x:x.text+(x.n>1?' ('+x.n+' times)':''));
  for(let k of ['alert','mine'])out[k]=out[k].map(x=>({text:x.text+(x.n>1?' ('+x.n+' times)':''),place:x.place}));
  out.wars=otherWars;out.taken=lines.filter(t=>/ captures /.test(t)&&out.realm.includes(t)).length;return out}
 // The end of a season: keep the three lists, and one flat list in the same order for anything that reads S.seasonReport.
 function finish(gold,wagons){let had=new Set(run?.lands||[]),lines=run?run.lines.slice():S.log.slice(0,18),news=sort([...wagons,...lines.filter(x=>!wagons.includes(x))],{had});
  news.gold=S.gold-gold;news.food=S.food-(run?.food??S.food);news.lands=S.p.filter(own).length-(run?.lands.length??0);S.seasonNews=news;run=null;
  return ['Treasury change: '+news.gold+' G',...news.alert.map(x=>x.text),...news.mine.map(x=>x.text),...news.realm]}
 const signed=n=>(n>0?'+':n<0?'−':'')+Math.abs(Math.round(n)).toLocaleString('en-US');
 const row=x=>x.place!=null?'<button type="button" class="newsLine" onclick="hmSeasonNews.show('+x.place+')"><span>'+esc(x.text)+'</span><i aria-hidden="true">›</i><b class="newsHint">Show on the map</b></button>':'<p class="newsLine">'+esc(x.text)+'</p>';
 function markup(){let n=S.seasonNews||{alert:[],mine:[],realm:(S.seasonReport||[]).slice(1),gold:0,food:0,lands:0,wars:0,taken:0},weather=campaignWeatherReport(),fires=beaconReportLines();
  let alerts=[...n.alert,...fires.map(text=>({text,place:null}))],sum=[n.wars?n.wars+(n.wars===1?' war declared':' wars declared'):'',n.taken?n.taken+(n.taken===1?' province taken':' provinces taken'):''].filter(Boolean).join(', ')||n.realm.length+(n.realm.length===1?' event':' events');
  return '<div class="newsSums"><div><small>Gold</small><strong class="'+(n.gold<0?'down':'')+'">'+signed(n.gold)+'</strong><span>'+S.gold.toLocaleString('en-US')+' G</span></div><div><small>Food</small><strong class="'+(n.food<0?'down':'')+'">'+signed(n.food)+'</strong><span>'+S.food.toLocaleString('en-US')+'</span></div><div><small>Provinces</small><strong class="'+(n.lands<0?'down':'')+'">'+signed(n.lands)+'</strong><span>'+S.p.filter(own).length+'</span></div></div>'+
   (alerts.length?'<section class="newsAlert"><h3>Needs your attention</h3>'+alerts.map(row).join('')+'</section>':'')+
   '<section><h3>Your house</h3>'+(n.mine.map(row).join('')||'<p class="newsLine quiet">A quiet season.</p>')+weather.map(text=>'<p class="newsLine quiet">'+esc(text)+'</p>').join('')+'</section>'+
   (n.realm.length?'<details class="newsRealm"><summary>Other houses <span>'+sum+'</span></summary>'+n.realm.map(t=>'<p class="newsLine">'+esc(t)+'</p>').join('')+'</details>':'')}
 function open(){let d=document.getElementById('seasonReport');d.querySelector('h2').textContent=seasonNames[S.turn%4]+', year '+(1+Math.floor(S.turn/4));d.querySelector('.seasonNews').innerHTML=markup();d.showModal();d.querySelector('form button').focus({preventScroll:true});d.scrollTop=0;d.querySelector('.seasonNews').scrollTop=0}
 function show(i){document.getElementById('seasonReport').close();if(!S.p[i])return;closePanel();sel=i;if(mapZoom<3.5)setZoom(3.5);let p=geom.centers[i];if(p)scrollMapTo(p.x,p.y);render()}
 globalThis.hmSeasonNews={begin,note:t=>{run?.lines.push(t)},finish,open,show,sort,stop:()=>{run=null}};
 let css=document.createElement('style');css.textContent=`
#seasonReport{max-height:min(92dvh,900px);padding:0;overflow:hidden}
#seasonReport[open]{display:flex;flex-direction:column}
#seasonReport h2{margin:0;padding:14px 16px 8px}
#seasonReport .seasonNews{flex:1 1 auto;min-height:0;overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:0 16px 8px}
#seasonReport form{flex:none;padding:10px 16px calc(12px + env(safe-area-inset-bottom,0px));border-top:1px solid #8b79513b}
#seasonReport form button{min-height:48px}
.newsSums{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.newsSums>div{background:#121d25;border-top:2px solid #a68b50;border-radius:4px;padding:7px 6px;text-align:center}
.newsSums small,.newsSums span{display:block;font:12px/1.3 system-ui;color:#b9b9ad}
.newsSums strong{display:block;font:600 20px/1.25 Georgia,serif;color:#b9dc9a}.newsSums strong.down{color:#f0a489}
.seasonNews h3{margin:14px 0 4px!important;font:600 16px Georgia,serif}
.newsAlert{margin-top:12px;border:1px solid #c56a4e;border-left-width:4px;border-radius:5px;background:#c56a4e1c;padding:2px 10px 6px}
.newsAlert h3{margin-top:8px!important;color:#ffb89f!important;border:0!important;padding:0!important}
.newsLine{display:block;width:100%;margin:0!important;padding:8px 0;font:15px/1.4 Georgia,serif!important;color:#efe4c8;text-align:left;border:0;border-top:1px solid #8b795126;background:none;box-shadow:none}
.newsLine:first-of-type,.newsAlert h3+.newsLine{border-top:0}
#seasonReport section{border:0!important;background:none!important;box-shadow:none!important;padding:0!important;outline:0}
#seasonReport .newsAlert{border:1px solid #c56a4e!important;border-left-width:4px!important;background:#c56a4e1c!important;padding:2px 10px 6px!important}
#seasonReport button.newsLine{background:none!important;box-shadow:none!important;border-radius:0!important;border:0!important;border-top:1px solid #8b795126!important}
button.newsLine{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:44px}
button.newsLine>span{flex:1}button.newsLine>i{flex:none;font:700 22px/1 Georgia,serif;color:#e0c48d}
.newsHint{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.newsLine.quiet{color:#b9b9ad}
.newsRealm{margin-top:14px;border-top:1px solid #8b79513b}
.newsRealm summary{min-height:44px;display:flex;align-items:center;justify-content:space-between;gap:10px;font:600 15px Georgia,serif;color:#e0c48d;cursor:pointer}
.newsRealm summary span{font:13px system-ui;color:#b9b9ad;text-align:right}
.newsRealm .newsLine{font-size:14px!important;color:#cfc6b0}`;
 document.head.append(css);
})();

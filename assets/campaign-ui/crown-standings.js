// The Crown race is a presentation of the existing campaign victory rules, not a score system.
// No save writes, new state, or victory decisions are made here.
(() => {
  'use strict';
  const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function snapshot(){
    const c=crownStatus(),total=S.p.length,counts=Array(NEUTRAL).fill(0);
    let free=0;
    for(const p of S.p){
      if(p.owner===NEUTRAL)free++;
      else if(Number.isInteger(p.owner)&&p.owner>=0&&p.owner<NEUTRAL)counts[p.owner]++;
    }
    const winner=c.crowned!=null?{h:0,turn:c.crowned}:S.rivalCrowned?{h:S.rivalCrowned.h,turn:S.rivalCrowned.turn}:null;
    const entries=counts.map((held,h)=>{
      const claim=h===0?c.claim:S.rivalCrownClaim?.h===h?S.rivalCrownClaim.turn:null;
      const ready=h===0?c.ready:held>=c.need;
      return {h,name:houses[h],held,claim:claim??null,ready,crowned:winner?.h===h,fallen:held===0};
    }).sort((a,b)=>b.held-a.held||a.h-b.h);
    for(let i=0;i<entries.length;i++)entries[i].rank=i&&entries[i].held===entries[i-1].held?entries[i-1].rank:i+1;
    const top=entries[0]?.held||0,leaders=top?entries.filter(e=>e.held===top):[];
    return {total,need:c.need,share:Math.round(CROWN_SHARE*100),free,entries,leaders,winner,seat:S.p[c.seat]?.name||'Home seat',seatHeld:c.seatHeld,defeated:c.defeated,turn:S.turn,own:entries.find(e=>e.h===0)};
  }
  const houseName=e=>'House '+e.name;
  const pct=(held,total)=>total?Math.round(1000*held/total)/10:0;
  const ranks=v=>'#'+v.rank;
  function stateLabel(e,x){
    if(e.crowned)return 'Crowned';
    if(e.fallen)return 'No provinces';
    if(e.claim!=null&&!e.ready)return 'Claim at risk';
    if(e.claim!=null)return 'Claim active';
    if(e.ready&&!x.winner&&x.defeated==null)return 'Enough for the crown';
    return '';
  }
  function progress(e,x){
    const w=Math.min(100,100*e.held/Math.max(1,x.need));
    return '<div class="crownRaceTrack" role="meter" aria-label="'+esc(houseName(e))+' provinces toward crown" aria-valuemin="0" aria-valuemax="'+x.need+'" aria-valuenow="'+Math.min(e.held,x.need)+'" aria-valuetext="'+e.held+' provinces; '+x.need+' needed"><i style="width:'+w.toFixed(2)+'%;background:'+esc(colors[e.h])+'"></i></div>';
  }
  function ownCard(x){
    const e=x.own,missing=Math.max(0,x.need-e.held);
    const detail=e.crowned?'Your claim has succeeded.':x.defeated!=null?'Your campaign has ended.':x.winner?'The crown is already awarded.':!x.seatHeld?'Reclaim '+x.seat+' before the council can crown you.':e.claim!=null&&!e.ready?'Win back enough provinces before the season ends, or your claim lapses.':e.claim!=null?'Still hold them at the end of the next season and the crown is yours.':e.ready?'At the next season end, the council will convene.':missing+' more '+(missing===1?'province':'provinces')+' for the crown.';
    return '<section class="crownRaceOwn"><div class="crownRaceOwnTop"><span class="crownRaceOwnCrest">'+houseEmblemMarkup(0)+'</span><div><small>Your house</small><b>'+esc(houseName(e))+' · '+ranks(e)+'</b></div><strong>'+e.held+' <small>/ '+x.need+' needed</small></strong></div>'+progress(e,x)+'<div class="crownRaceSeat '+(x.seatHeld?'seatHeld':'seatLost')+'">'+(x.seatHeld?'✓':'!')+' '+esc(x.seat)+(x.seatHeld?' held':' lost')+'</div><p>'+esc(detail)+'</p></section>';
  }
  function outcome(x){
    if(x.winner){
      const name=houses[x.winner.h],turn=seasonName(x.winner.turn);
      return '<div class="crownRaceOutcome"><b>♔ House '+esc(name)+' is crowned</b><small>'+esc(turn)+' · '+(x.winner.h===0?'You won; the campaign continues.':'Your campaign was defeated.')+'</small></div>';
    }
    if(x.defeated!=null)return '<div class="crownRaceOutcome"><b>Your house has fallen</b><small>'+esc(seasonName(x.defeated))+' · The campaign has ended.</small></div>';
    const claimant=x.entries.find(e=>e.claim!=null);
    if(!claimant)return '';
    return '<div class="crownRaceOutcome"><b>'+esc(houseName(claimant))+' claims the crown</b><small>'+esc(seasonName(claimant.claim))+' · '+(claimant.ready?'If it still holds enough at the next season end, it is crowned.':'It has too few provinces now, so its claim will lapse at season end.')+'</small></div>';
  }
  function markup(x=snapshot()){
    let names=x.leaders.map(houseName).join(' · ');
    let leadTitle=x.leaders.length>1?'Joint lead · '+x.leaders.length+' houses':x.leaders.length?names:'No house leads';
    // Early on nearly every house is level: a wall of fifteen names says nothing, the table has them all.
    if(x.leaders.length>4)names=x.leaders.length===x.entries.length?'Every house holds the same number.':'';
    const short=x.leaders.length?Math.max(0,x.need-x.leaders[0].held):0;
    let leadDetail=x.leaders.length?x.leaders[0].held+(x.leaders[0].held===1?' province':' provinces')+(x.leaders.length>1?' each':'')+' · '+(short?short+' short of the crown':'enough for the crown'):'No house holds a province.';
    const rankRows=x.entries.map(e=>{
      const tied=x.entries.filter(v=>v.held===e.held).length>1,state=stateLabel(e,x);
      const marker=e.rank===1&&x.leaders.length?' leadRow':'';
      return '<li class="crownRaceRow'+marker+(e.h===0?' ownRow':'')+'" data-crown-house="'+e.h+'" data-rank="'+e.rank+'" data-held="'+e.held+'" style="--race-house:'+esc(colors[e.h])+'"><span class="crownRaceRank" aria-label="'+(tied?'Tied rank ':'Rank ')+e.rank+'">'+e.rank+(tied?'=':'')+'</span><span class="crownRaceCrest">'+houseEmblemMarkup(e.h)+'</span><div class="crownRaceHouse"><b>'+esc(houseName(e))+(e.h===0?' <i>YOU</i>':'')+'</b>'+progress(e,x)+(state?'<small class="crownRaceRowState">'+esc(state)+'</small>':'')+'</div><div class="crownRaceCount"><b>'+e.held+'</b><small>'+pct(e.held,x.total)+'%</small></div></li>';
    }).join('');
    return '<section class="royalCrownStandings"><button type="button" class="councilBack" onclick="openRealmMenu()">‹ Royal council</button><div class="crownRaceMasthead"><small>Royal council · '+esc(seasonName(x.turn))+'</small><h2>Race for the Crown</h2></div>'+outcome(x)+'<section class="crownRaceLead"><span class="crownRaceSeal" aria-hidden="true">♔</span><div><small>Current lead</small><h3>'+esc(leadTitle)+'</h3>'+(x.leaders.length>1&&names?'<p class="crownRaceTieNames">'+esc(names)+'</p>':'')+'<p>'+esc(leadDetail)+'</p></div></section>'+ownCard(x)+'<div class="crownRaceTableTitle"><span>Realm standings</span><small>Land held · share</small></div><ol class="crownRaceTable">'+rankRows+'</ol><div class="crownRaceRule"><b>'+x.need+' of '+x.total+' provinces needed · '+x.share+'%</b><small>Hold them at two consecutive season ends. You must also hold '+esc(x.seat)+'. Rival houses need only the provinces, and if one is crowned your campaign ends. Claims happen automatically.</small></div><p class="crownRaceFoot">'+(x.free?x.free+' unclaimed '+(x.free===1?'province counts':'provinces count')+' toward the realm’s '+x.total+'. ':'')+'Houses with the same number of provinces share a rank.'+'</p></section>';
  }
  let last=null;
  function refresh(){
    const drawer=document.getElementById('campaignDrawer'),extra=document.getElementById('drawerExtra');
    if(!drawer||drawer.hidden||!extra?.querySelector('.royalCrownStandings')){last=null;return}
    const x=snapshot(),key=JSON.stringify(x);
    if(last!==key){last=key;extra.innerHTML=markup(x)}
  }
  function open(){
    if(S.tactical||marchAnimation||heroJourney)return false;
    closePanel();panelScope='realm';tab='Crown standings';
    const drawer=document.getElementById('campaignDrawer'),extra=document.getElementById('drawerExtra');
    document.getElementById('drawerProvinceNav').hidden=true;document.getElementById('panel').hidden=true;drawer.hidden=false;
    document.getElementById('drawerTitle').textContent='Royal council · Standings';
    const x=snapshot();last=JSON.stringify(x);extra.innerHTML=markup(x);drawer.scrollTop=0;
    return true;
  }
  globalThis.hmCrownStandings={snapshot,markup,open,refresh};
})();

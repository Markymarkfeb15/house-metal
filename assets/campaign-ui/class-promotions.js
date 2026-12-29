// Presentation only. Preview the actual promotion without altering the lord, save or battle rules.
(() => {
  'use strict';
  const escape=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const names=['Strength','Speed','Skill','Defense','Leadership'];
  const meanings=['Damage and armor penetration','Evasion and follow-up attacks (not movement)','Hit chance, critical hits and counters','Health and damage resistance','Army attack, morale and command capacity'];
  const styles={
    Warlord:['Lead a larger, hard-hitting army.',''],
    Paladin:['Combine defense and cavalry leadership.','Commanded cavalry gain 12 percentage points of additional attack multiplier.'],
    Strategist:['Command a larger army with precise, evasive personal combat.',''],
    Archmage:['Boost spellcasting damage and lead battle mages.','Commanded battle mages gain 16 percentage points of additional attack multiplier.'],
    Guardian:['Protect yourself and your army.','Your commanded army gains extra damage resistance beyond the Defense stat bonus.'],
    Champion:['Hit harder and support swordsmen.','Commanded swordsmen gain 12 percentage points of additional attack multiplier.'],
    Pathfinder:['Become evasive and accurate; support archers.','Commanded archers gain 12 percentage points of additional attack multiplier. Speed does not grant more movement.'],
    Assassin:['Focus on personal damage, evasion and accuracy.','']
  };
  function preview(h,cls){
    if(!h||h.officer||!(heroClasses[h.baseClass]||[]).includes(cls)||!styles[cls])return null;
    const base={...h,cls:h.baseClass},promoted={...h,cls};
    const before=heroStats(base),after=heroStats(promoted);
    const stats=names.map((name,i)=>({name,before:before[i],after:after[i],delta:after[i]-before[i],meaning:meanings[i]})).filter(s=>s.delta!==0);
    const types=lead=>Math.min(unitNames.length,Math.max(1,1+Math.floor(lead/3)));
    const [style,extra]=styles[cls];
    return {cls,style,extra,stats,capacity:[armyLimit(base),armyLimit(promoted)],types:[types(before[4]),types(after[4])]};
  }
  const statSummary=p=>p.stats.map(s=>'+'+s.delta+' '+s.name+' ('+s.before+' → '+s.after+')').join(' · ');
  const commandSummary=p=>'Troop capacity '+p.capacity.join(' → ')+' · troop-type slots '+p.types.join(' → ');
  function detail(h,cls){
    const p=preview(h,cls);
    if(!p)return 'This class choice is permanent. Cost: 350 G.';
    return p.style+' '+statSummary(p)+'. '+commandSummary(p)+'. '+(p.extra?p.extra+' ':'')+'Permanent choice. Cost: 350 G.';
  }
  function block(h){
    if(h.level<3)return 'Requires level 3 (currently level '+h.level+').';
    if(S.gold<350)return 'Need '+(350-S.gold)+' more G.';
    if(S.tactical)return 'Finish the current battle first.';
    if(panelScope==='province'&&heroLocation(h.name)!==sel)return 'Requires this lord to be present.';
    return '';
  }
  function card(h,cls,chosen,reason){
    const p=preview(h,cls);if(!p)return '';
    const stats=p.stats.map(s=>'<li><div><b>+'+s.delta+' '+escape(s.name)+'</b><small>'+s.before+' → '+s.after+'</small></div><small>'+escape(s.meaning)+'</small></li>').join('');
    const action='promoteHero('+JSON.stringify(h.name)+','+JSON.stringify(cls)+')';
    return '<article class="hmPromotionCard" data-promotion="'+escape(cls)+'"><div class="hmPromotionHeading"><strong>'+escape(cls)+'</strong><small>'+(chosen?'Chosen':'350 G')+'</small></div><p>'+escape(p.style)+'</p><ul>'+stats+'</ul>'+(p.extra?'<p class="hmPromotionPerk">'+escape(p.extra)+'</p>':'')+'<div class="hmPromotionCommand">'+escape(commandSummary(p))+'</div>'+(chosen?'':'<button type="button" data-help="'+escape(detail(h,cls))+'" '+(reason?'disabled ':'')+'onclick="'+escape(action)+'">Promote to '+escape(cls)+' · 350 G</button>')+'</article>';
  }
  function markup(h,fold=false){
    if(!h||h.officer)return '';
    const opts=heroClasses[h.baseClass]||[];if(!opts.length)return '';
    const chosen=h.cls!==h.baseClass;
    const reason=chosen?'':block(h);
    const cards=(chosen?[h.cls]:opts).map(cls=>card(h,cls,chosen,reason)).join('');
    if(!cards)return '';
    const content='<div class="hmPromotionChoices"><p class="hmPromotionRule">'+(chosen?'Permanent class bonuses already earned.':'Choose one permanent promotion at level 3 · 350 G. Your weapon, specialty, mastery and experience remain yours.')+'</p>'+cards+(reason?'<p class="hmPromotionReason">'+escape(reason)+'</p>':'')+'</div>';
    return fold?'<details class="provinceFold hmPromotionFold"><summary>'+(chosen?'Promoted class: '+escape(h.cls):'Advanced class')+'</summary>'+content+'</details>':'<h4>'+(chosen?'Promoted class: '+escape(h.cls):'Class promotion')+'</h4>'+content;
  }
  function officerDetail(h,next){
    const current=officerRankInfo(h);
    return 'Troop capacity '+current.regiments+' → '+next.regiments+' · troop-type slots '+current.cap+' → '+next.cap+' · army attack +'+Math.round(current.attack*100)+'% → +'+Math.round(next.attack*100)+'% · personal HP +'+current.hp+' → +'+next.hp+' · Upkeep rises to '+next.pay+' G per season. No promotion fee.';
  }
  globalThis.hmPromotions={preview,detail,markup,officerDetail};
})();

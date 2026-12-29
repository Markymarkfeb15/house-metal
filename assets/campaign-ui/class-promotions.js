// Presentation only. Preview the actual promotion without altering the lord, save or battle rules.
(() => {
  'use strict';
  const escape=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const names=['Strength','Speed','Skill','Defense','Leadership'];
  const meanings=['More damage, and it cuts through armor','Walks and strikes faster in battle','Harder blows, truer shots and spells, better in duels','More health, and hits on the lord and the army hurt less','Stronger army attack, and room for more troops'];
  const styles={
    Warlord:['Lead a larger, hard-hitting army.',''],
    Paladin:['Combine defense and cavalry leadership.','Cavalry in this army: +12% attack.'],
    Strategist:['Lead a larger army and fight with precision.',''],
    Archmage:['Hit hard with spells and lead battle mages.','Battle mages in this army: +16% attack.'],
    Guardian:['Protect yourself and your army.','The whole army takes about a tenth less damage, on top of the Defense.'],
    Champion:['Hit harder and support swordsmen.','Swordsmen in this army: +12% attack.'],
    Pathfinder:['Move and strike fast, and lead archers.','Archers in this army: +12% attack.'],
    Assassin:['Fight best alone: strong, quick and accurate.','']
  };
  function preview(h,cls){
    if(!h||h.officer||!(heroClasses[h.baseClass]||[]).includes(cls)||!styles[cls])return null;
    const base={...h,cls:h.baseClass},promoted={...h,cls};
    const before=heroStats(base),after=heroStats(promoted);
    const stats=names.map((name,i)=>({name,before:before[i],after:after[i],delta:after[i]-before[i],meaning:meanings[i]})).filter(s=>s.delta!==0);
    const types=lead=>Math.min(unitNames.length,Math.max(1,1+Math.floor(lead/3)));
    const [style,extra]=styles[cls];
    return {cls,style,extra,stats,capacity:[armyLimit(base),armyLimit(promoted)],types:[types(before[4]),types(after[4])],officers:[officerLeadershipLimit(before[4]),officerLeadershipLimit(after[4])]};
  }
  const statSummary=p=>p.stats.map(s=>'+'+s.delta+' '+s.name+' ('+s.before+' → '+s.after+')').join(' · ');
  const step=(label,[a,b])=>a===b?'':label+' '+a+' → '+b;
  // Only what this promotion changes: a class with no Leadership leaves the army as it is.
  const commandSummary=p=>{const t=[step('troops',p.capacity),step('troop types',p.types),step('officers',p.officers)].filter(Boolean);return t.length?'Army: '+t.join(' · '):'The army stays the same size'};
  function detail(h,cls){
    const p=preview(h,cls);
    if(!p)return 'The choice is permanent. Cost: 350 G.';
    return p.style+' '+statSummary(p)+'. '+commandSummary(p)+'. '+(p.extra?p.extra+' ':'')+'The choice is permanent. Cost: 350 G.';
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
    const content='<div class="hmPromotionChoices"><p class="hmPromotionRule">'+(chosen?'These bonuses are already counted in the numbers above.':'Pick one from level 3 on, for 350 G. The choice is permanent. Weapon, specialty, mastery and experience stay.')+'</p>'+cards+(reason?'<p class="hmPromotionReason">'+escape(reason)+'</p>':'')+'</div>';
    return fold?'<details class="provinceFold hmPromotionFold"><summary>'+(chosen?'Promoted class: '+escape(h.cls):'Advanced class')+'</summary>'+content+'</details>':'<h4>'+(chosen?'Promoted class: '+escape(h.cls):'Class promotion')+'</h4>'+content;
  }
  function officerDetail(h,next){
    const current=officerRankInfo(h);
    return 'Troops '+current.regiments+' → '+next.regiments+' · troop types '+current.cap+' → '+next.cap+' · army attack +'+(current.attack?Math.round(current.attack*100)+'% → +':'')+Math.round(next.attack*100)+'% · own health +'+(next.hp-current.hp)+' HP. Upkeep rises from '+current.pay+' to '+next.pay+' G per season. No promotion fee.';
  }
  globalThis.hmPromotions={meaning:meanings,preview,detail,markup,officerDetail};
})();

// Outstanding decisions only, derived from the current campaign, never from the chronicle.
// A count is an actionable matter (a person, prisoner, available seat or research slot),
// not the number of buttons, news reports or individual points the person can spend.
(() => {
  'use strict';
  const labels={Command:'Council decision',Governors:'Governors',Heroes:'Heroes & family',Officers:'Officers',Prisoners:'Prisoners',Research:'Research'};
  const order=Object.keys(labels);
  const canTrain=h=>disciplinePoints(h)>0&&Object.keys(commandDisciplines).some(k=>disciplineRank(h,k)<3)&&!recoveryLeft(h.name);
  const canTalent=h=>talentPoints(h)>0&&Object.keys(heroTalents).some(k=>!h.talents.includes(k));
  function pending(){
    const groups=Object.fromEntries(order.map(k=>[k,[]]));
    // The crown remains quiet when the campaign is in a modal battle or executing orders.
    if(!S||S.defeated!=null||S.tactical||marchAnimation||heroJourney)return groups;
    const add=(key,name,detail,id,kind)=>groups[key].push({name,detail,id,kind});
    if(S.depth?.council)add('Command','War council','A decision awaits your word',null,'council');
    const nobles=governorRecords().filter(g=>g.owner===0);
    const candidates=nobles.filter(g=>g.status==='candidate');
    // A candidate needs a vacant territory; merely owning an occupied seat is not enough.
    const freeSeats=candidates.length?territoryGroups.filter(t=>t.members.some(i=>governorAssignmentReady(i,0))&&!governorOccupiedTerritory(t.seat,0)).length:0;
    const appointments=Math.min(candidates.length,freeSeats);
    if(appointments)for(const g of candidates.slice(0,appointments))add('Governors',g.name,'Appoint local noble',g.id,'governor');
    for(const g of nobles){
      const choices=[];
      if(g.statPoints>0)choices.push('Administrative stats');
      if(g.level>=3&&g.mastery==null)choices.push('Mastery path');
      if(choices.length){
        const existing=groups.Governors.find(x=>x.id===g.id);
        if(existing)existing.detail+=' · '+choices.join(' · ');
        else add('Governors',g.name,choices.join(' · '),g.id,'governor');
      }
    }
    for(const h of Object.values(S.heroes||{})){
      const choices=[];
      if(!h.officer&&statPoints(h)>0)choices.push('Stat points');
      if(canTrain(h))choices.push('Command skills');
      if(canTalent(h))choices.push('Talent');
      if(!h.officer&&h.level>=3&&!h.masteryPath&&lordSpecialties[h.name]&&!recoveryLeft(h.name))choices.push('Mastery path');
      if(!h.officer&&h.level>=3&&h.cls===h.baseClass&&heroClasses[h.baseClass]?.length&&S.gold>=350)choices.push('Class promotion');
      if(choices.length)add('Heroes',h.name,choices.join(' · '),h.name,'hero');
      if(h.officer&&!h.mercenary){
        const officerChoices=[];
        if(statPoints(h)>0)officerChoices.push('Stat points');
        if(h.officerMerit&&!officerPromotionBlock(h))officerChoices.push('Promotion');
        if(officerChoices.length)add('Officers',h.name,officerChoices.join(' · '),h.name,'officer');
      }
    }
    const capacity=S.officerCandidates?.length?Math.max(0,officerCapacity()-officerUsed()):0;
    if(capacity&&S.officerCandidates?.length&&S.p.some((p,i)=>officerAcademy(i)&&!occupiedProvince(p)&&!siegeAt(i))){
      for(const q of S.officerCandidates.slice(0,capacity))add('Officers',q.name,'Commission candidate',q.id,'candidate');
    }
    for(const q of prisonersOf(0))if(q.kind==='lord'||q.job!=='work')add('Prisoners',q.name||'Prisoner','Decide what becomes of captive',q.id,'prisoner');
    for(const q of prisonersFrom(0))if(S.gold>=prisonerRansom(q)||q.kind==='lord'&&prisonersOf(0).some(v=>v.kind==='lord'&&v.house===q.by))add('Prisoners',q.name||'Captured troop','Rescue or ransom available',q.id,'prisoner');
    // Starting a first project is optional guidance, not a new notification. Once research
    // has completed we flag an empty slot only if an unfinished project really can be bought.
    if(S.research?.length&&researchSlotFree()&&techs.some((_,i)=>researchAvailable(i)))add('Research','Next project','Completed research · vacant project slot',null,'research');
    return groups;
  }
  const sum=g=>Object.values(g).reduce((n,a)=>n+a.length,0);
  const badgeText=n=>n>99?'99+':String(n);
  function pill(n,css='royalActionPill'){
    const el=document.createElement('span');el.className=css;el.textContent=badgeText(n);el.setAttribute('aria-hidden','true');return el;
  }
  function titleFor(items){
    if(!items.length)return '';
    return items.slice(0,2).map(x=>x.name+': '+x.detail).join('; ')+(items.length>2?' · +'+(items.length-2)+' more':'');
  }
  function openGroup(key){
    if(key==='Governors'){governorView='all';governorPickerId=null;governorPickerSeat=null}
    if(key==='Command'&&S.depth?.council){closePanel();showWarCouncil();return}
    openRoyalPanel(key);
    document.getElementById('campaignDrawer').scrollTop=0;
  }
  function menuKey(el){
    const handler=el.getAttribute('onclick')||'';
    const m=handler.match(/openRoyalPanel\('([^']+)'\)/);
    return m?m[1]:handler==='openPrisoners()'?'Prisoners':null;
  }
  function paintMenu(menu,groups,n){
    let section=menu.querySelector('.royalActionInbox');
    const signature=JSON.stringify(groups);
    if(section?.dataset.signature!==signature){
      section?.remove();
      if(n){
        section=document.createElement('section');section.className='royalActionInbox';section.dataset.signature=signature;
        section.setAttribute('aria-label','Council actions awaiting you');
        const headline=document.createElement('div');headline.className='royalActionInboxHead';
        const seal=document.createElement('span');seal.className='royalActionSeal';seal.textContent='!';seal.setAttribute('aria-hidden','true');
        const words=document.createElement('div'),over=document.createElement('small'),h=document.createElement('strong');
        over.textContent='Council business';h.textContent=n+' '+(n===1?'matter':'matters')+' awaiting you';words.append(over,h);headline.append(seal,words);
        const list=document.createElement('div');list.className='royalActionRows';
        for(const key of order){
          const items=groups[key];if(!items.length)continue;
          const row=document.createElement('button');row.type='button';row.className='royalActionRow';row.dataset.royalAction=key;
          const text=document.createElement('span'),name=document.createElement('b'),detail=document.createElement('small'),arrow=document.createElement('span');
          name.textContent=labels[key];detail.textContent=titleFor(items);arrow.className='royalChevron';arrow.textContent='›';arrow.setAttribute('aria-hidden','true');
          text.append(name,detail);row.append(text,pill(items.length),arrow);row.addEventListener('click',()=>openGroup(key));list.append(row);
        }
        section.append(headline,list);menu.querySelector('.royalMasthead').after(section);
        // The menu keeps its scroll from last time; with something waiting it opens at the top, where that stands.
        document.getElementById('campaignDrawer').scrollTop=0;
      }
    }
    for(const tile of menu.querySelectorAll('.royalTile')){
      const items=groups[menuKey(tile)]||[],n=items.length;
      if(tile.querySelector('.royalActionPill')?.textContent!==badgeText(n)){
        tile.querySelector('.royalActionPill')?.remove();
        if(n)tile.append(pill(n));
      }
      tile.classList.toggle('royalTilePending',!!n);
      if(n)tile.setAttribute('data-action-count',String(n));else tile.removeAttribute('data-action-count');
    }
  }
  function paintPanel(groups){
    const panel=document.getElementById('panel');if(panel.hidden||panelScope!=='realm'||document.getElementById('campaignDrawer').hidden)return;
    const items=groups[tab]||[];
    // An explicit summary tells the player which characters/actions to look for even when
    // their cards live farther down a long panel. No existing panel controls are replaced.
    panel.querySelector('.royalActionPanelNote')?.remove();
    if(items.length){
      const note=document.createElement('div');note.className='royalActionPanelNote';
      const label=document.createElement('strong'),detail=document.createElement('div');label.textContent=items.length+' pending '+(items.length===1?'matter':'matters');detail.textContent=titleFor(items);
      note.append(pill(items.length),label,detail);
      const tabs=panel.querySelector('.tabs');if(tabs)tabs.after(note);else panel.prepend(note);
    }
    // Mark the actual records, not only the category. Existing buttons and order stay intact.
    for(const el of panel.querySelectorAll('.royalActionRecordNote'))el.remove();
    const call=(name,id)=>{
      const prefix=name+'('+(typeof id==='string'?"'"+id+"'":String(id));
      return [...panel.querySelectorAll('button[onclick]')].find(b=>{const h=b.getAttribute('onclick');return h===prefix+')'||h.startsWith(prefix+',')});
    };
    for(const item of items){
      let card=null;
      if(item.kind==='hero')card=document.getElementById('hero-'+item.id);
      if(item.kind==='governor')card=call('governorOpenPicker',item.id)?.closest('.governorCard');
      if(item.kind==='officer')card=(call('assignStatPoint',item.id)||call('promoteOfficer',item.id))?.closest('.heroCard');
      if(item.kind==='candidate')card=call('acceptOfficerCandidate',item.id)?.closest('.officerCandidateRow');
      if(item.kind==='prisoner')card=(call('prisonerAction',item.id)||call('payRansom',item.id))?.closest('.prisonRow,.prisonCard');
      if(!card)continue;
      const note=document.createElement('small');note.className='royalActionRecordNote';note.textContent='• '+item.detail;
      const head=card.querySelector('.heroHead,.governorHead')||card.querySelector(':scope > div:first-of-type');
      if(head)head.after(note);else card.prepend(note);
    }
    for(const b of panel.querySelectorAll(':scope > .tabs button')){
      const n=groups[menuKey(b)]?.length||0;b.querySelector('.royalActionPill')?.remove();
      if(n)b.append(pill(n));
    }
  }
  function refresh(){
    const crown=document.getElementById('realmMenu');if(!crown)return;
    const groups=pending(),n=sum(groups);
    let seal=crown.querySelector('.royalActionBadge');
    if(n){
      if(!seal){seal=pill(n,'royalActionBadge');crown.append(seal)}
      seal.textContent=badgeText(n);crown.setAttribute('aria-label','Open realm council · '+n+' pending '+(n===1?'matter':'matters'));
      crown.title=n+' council '+(n===1?'matter':'matters')+' awaiting you';
    }else{seal?.remove();crown.setAttribute('aria-label','Open realm council');crown.removeAttribute('title')}
    const menu=document.querySelector('#drawerExtra .royalCouncilMenu');
    if(menu&&!document.getElementById('campaignDrawer').hidden)paintMenu(menu,groups,n);
    paintPanel(groups);
  }
  globalThis.hmRoyalActions={pending,refresh};
})();

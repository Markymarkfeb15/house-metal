// Settlement presentation only. The active part is never written to a save.
let hmSettlementChoice='Build';
// True once the player picked a tab here: from then on nothing may switch it away from under him.
let hmSettlementPicked=false;
const HM_SETTLEMENT_PARTS=['Build','Recruit','Gear','Defend','Land'];
function hmSettlementFresh(){hmSettlementChoice='Build';hmSettlementPicked=false}
function hmSettlementActive(p=S.p[sel]){return own(p)||['Defend','Land'].includes(hmSettlementChoice)?hmSettlementChoice:'Defend'}
function hmSettlementShow(part,reset=true){
 let p=S.p[sel],active=own(p)||['Defend','Land'].includes(part)?part:'Defend';
 if(!HM_SETTLEMENT_PARTS.includes(part))return;
 hmSettlementChoice=part;
 let drawer=document.getElementById('campaignDrawer'),root=drawer.querySelector('.settlementParts');
 if(!root)return;
 for(let b of root.querySelectorAll('[data-settlement-tab]')){let yes=b.dataset.settlementTab===active;b.classList.toggle('active',yes);b.setAttribute('aria-selected',String(yes))}
 for(let section of root.querySelectorAll('[data-settlement-part]'))section.hidden=section.dataset.settlementPart!==active;
 if(reset)drawer.scrollTop=0;
}
// Master Orrin points at something on another tab. He may open that tab once, while the advisor is on; after the player picked a tab
// himself he only points at the tab's button. Returns what to point at.
function hmSettlementReveal(el){let part=el?.closest('[data-settlement-part]');if(!part?.hidden)return el;if(!advisorState().on)return null;
 if(hmSettlementPicked)return document.querySelector('[data-settlement-tab="'+part.dataset.settlementPart+'"]');hmSettlementShow(part.dataset.settlementPart,false);return el}
function hmSettlementAfterRender(){
 let d=document.getElementById('campaignDrawer'),top=d.querySelector('.drawerTop');d.style.setProperty('--settlement-top',top?.offsetHeight+'px');
}
function hmSettlementToggleRecruit(el){
 let row=el.closest('.recruitmentRow'),detail=row.querySelector('.settlementRecruitDetail');if(!detail)return;
 detail.hidden=!detail.hidden;el.setAttribute('aria-expanded',String(!detail.hidden));
}
function hmSettlementSummary(p){
 let money=income(p)-upkeep(p),jobs=p.jobs.map(j=>buildings[j.i][0]).concat(hmDockJob(p)?['Dock']:[]),training=p.training.map(j=>troopName(recruitOrderRegiment(j))),work=[jobs.length?'Build '+jobs[0]+(jobs.length>1?' +'+(jobs.length-1):''):'',training.length?'Train '+training[0]+(training.length>1?' +'+(training.length-1):''):''].filter(Boolean).join(' · ')||'Nothing queued';
 return '<div class="settlementQuick provinceMetrics">'+[['Net income',(money>=0?'+':'')+money+' G'],['Food',food(p)],['Garrison',campaignRosterText(p)],['Work',work]].map(([k,v])=>'<div><small>'+k+'</small><strong>'+v+'</strong></div>').join('')+'</div>';
}
function hmSettlementBuild(p){
 let icons=['♜','♧','◇','⚔','⚒','♞','✦','♟'],rows=buildings.map((b,i)=>({b,i})).filter(q=>villageBuildingAllowed(p,q.i)).map(q=>({...q,v:buildingUpgradeInfo(p,q.i)}));
 rows.sort((a,b)=>a.i===0?-1:b.i===0?1:Number(!!a.v.blockers.length)-Number(!!b.v.blockers.length)||a.i-b.i);
 return '<div class="provinceSectionHeading"><span>Construction</span><small>'+hmConstructionCount(p)+'/'+capacity(p)+' active · '+slots(p)+'/'+buildingSlotLimit(p)+' slots</small></div><div class="provinceGuardNote">Construction: '+capacity(p)+' concurrent project'+(capacity(p)===1?'':'s')+(territoryCastleLevel(p)>1?' · −'+(territoryCastleLevel(p)-1)+' seasons on new non-castle upgrades (min 1)':'')+'</div>'+hmDockBuildRow(p)+p.jobs.map(j=>'<div class="provinceQueue">'+buildings[j.i][0]+'<span>'+j.left+' seasons left</span></div>').join('')+'<div class="provinceBuildings">'+rows.map(({b,i,v})=>{let level=v.level,name=level?nextBuildingName(p,i,level):b[0],canChoose=v.doctrine&&own(p)&&!p.jobs.some(j=>j.i===3);return '<div class="provinceBuilding upgradeBuilding"><span class="buildingGlyph">'+icons[i]+'</span><div class="buildingCopy"><strong>'+name+'</strong><small>'+(level?'Level '+level:'Not built')+' · '+(i===0?'Guard '+standingGarrison(p)+(level<6?' → '+castleGuardLevels[level+1]:''):b[2])+'</small>'+(i===4&&level?'<button type="button" class="settlementGearLink" onclick="hmSettlementShow(\'Gear\')">Troop gear ›</button>':'')+(i===4&&provinceArmorySource(p)?'<small class="provinceLandSource">'+provinceArmorySource(p)+'</small>':'')+buildingRequirementsMarkup(p,i)+(canChoose?doctrineChoices(p):i===3&&p.branch?doctrineSummary(p):'')+'</div><button class="buildAction" '+(v.blockers.length?'disabled':'')+' onclick="build('+i+')" aria-label="'+(level?'Upgrade ':'Build ')+name+'">'+(v.complete?'Max level':v.job?'Building':v.doctrine?'Choose path':v.cost.toLocaleString('en-US')+' G')+'</button></div>'}).join('')+'</div>';
}
function hmSettlementRecruitRow(p,i){
 let requirement=troopRecruitmentRequirement(i),ready=troopRecruitmentReady(p,i),label=campaignRecruitLabel(p,i),source=provinceTrainingSource(p,i),spec=recruitRegimentSpec(p,i);
 return '<div class="recruitmentRow"><div class="recruitmentIdentity"><button type="button" class="legionCard recruitOffer settlementRecruitToggle" aria-expanded="false" onclick="hmSettlementToggleRecruit(this)"><img draggable="false" alt="" src="'+legionPortrait(i,p.owner)+'"><span><strong>'+unitNames[i]+'</strong><small>'+campaignHP(spec.maxHp)+' max HP · '+unitCosts[i]+' G</small></span><span class="settlementChevron" aria-hidden="true">⌄</span></button>'+(!ready?'<small class="recruitmentRequirement">'+requirement+' required</small>':'')+'</div><div class="recruitCounts"><button data-recruit="1" '+(recruitManyAllowed(p,i,1)?'':'disabled')+' onclick="recruit('+i+')" aria-label="'+label+' for '+unitCosts[i]+' gold">1<small>'+unitCosts[i]+' G</small></button>'+[2,3].map(n=>'<button data-recruit="'+n+'" '+(recruitManyAllowed(p,i,n)?'':'disabled')+' onclick="recruit('+i+','+n+')" aria-label="Recruit '+n+' '+unitNames[i]+' for '+unitCosts[i]*n+' gold">'+n+'<small>'+unitCosts[i]*n+' G</small></button>').join('')+'</div><div class="settlementRecruitDetail" hidden><small>'+troopRoles[i]+'</small><small class="recruitmentRequirement '+(ready?'met':'')+'">'+requirement+(ready?' available':' required')+'</small>'+(source?'<small class="provinceLandSource">'+source+'</small>':'')+'</div></div>';
}
function hmSettlementRecruit(p){
 let a=currentArmy(),capital=isCapital(sel),html=capital?'<h3>Recruit troops</h3><div class="recruitmentRoster">'+unitNames.map((_,i)=>hmSettlementRecruitRow(p,i)).join('')+specialRecruitRow(p)+'</div><h3>Training queue</h3>'+(p.training.map(j=>'<div class="line">1 '+troopName(recruitOrderRegiment(j))+' · '+campaignHP(recruitOrderRegiment(j).maxHp)+' HP<strong>'+j.left+' season(s)</strong></div>').join('')||'<p class="muted">No troops training.</p>'):'<button class="settlementCastleLink" onclick="openTerritoryProvince('+territoryOf(sel).seat+')">Go to territory castle</button><p class="muted">Recruitment is handled at '+S.p[territoryOf(sel).seat].name+'. Villages support local militia and can host field armies.</p>';
 html+='<h3>Settlement garrison · '+campaignRosterText(p)+'</h3><div class="campaignRosterList">'+campaignRosterCards(p)+'</div><h3>Field armies</h3>'+(armiesAt(sel).map(x=>'<div class="line"><div class="heroHead">'+(x.owner===0?portrait(x.commander):'')+'<div><strong>'+x.name+'</strong><br>'+campaignRosterText(x)+' · '+mpText(x)+'/'+maxMP(x.owner)+' movement '+rivalIntentText(x)+'</div></div><button '+(x.owner!==0?'disabled':'')+' onclick="selectArmy('+x.id+')">'+(x.owner!==0?'Enemy':'Manage')+'</button></div>').join('')||'<p>No field armies stationed in this province.</p>');
 html+='<h3>Raise an army</h3><div class="tabs">'+(localCommanders().map(g=>'<button '+(forceWeight(p)>0?'':'disabled')+' onclick="createArmy(\''+g+'\')">'+g+'</button>').join('')||'<small>No available commanders in this province.</small>')+'</div>';
 if(capital)html+='<details class="provinceFold" '+(provinceFoldOpen('military')?'open':'')+' ontoggle="rememberProvinceFold(this,\'military\')"><summary>Military doctrine <span>'+(p.branch||'Not chosen')+'</span></summary>'+(p.b[3]===1&&!p.branch&&!p.jobs.some(j=>j.i===3)?doctrineChoices(p):doctrineSummary(p))+'</details>';
 return html+troopTransferPanel(sel)+officerCommissionPanel(sel)+mercenaryPanel(sel);
}
// A gear tab is shown on friendly land, but only an owned Armory can host the existing controls.
function hmSettlementGear(p){
 let panel=troopGearPanel(p);if(panel)return panel;
 let site=S.p.findIndex(q=>own(q)&&q.b[4]>0);
 return '<h3>Troop gear</h3><p class="muted">Make or change troop gear at a friendly Armory.</p>'+(site>=0?'<button class="settlementGearNav" onclick="openTerritoryProvince('+site+');hmSettlementShow(\'Gear\')">Open '+bountyEsc(S.p[site].name)+' Armory</button>':isCapital(sel)?'<button class="settlementGearNav" onclick="hmSettlementShow(\'Build\')">Build an Armory</button>':'<button class="settlementGearNav" onclick="openTerritoryProvince('+territoryOf(sel).seat+');hmSettlementShow(\'Build\')">Go to territory castle</button>');
}
function hmSettlementDefend(p){
 let status=occupiedProvince(p)?'<div class="provinceNotice">Under occupation · '+(p.occupiedUntil-S.turn)+' seasons<br>Garrison '+campaignRosterText(p)+' · '+campaignStandingText(p)+' · Recruitment suspended</div>':'';
 return castleWorksPanel(sel)+oilPanel(sel)+towerPanel(p)+status+'<div class="provinceGuardNote">'+(isCapital(sel)?'Castle guard':'Village militia')+': '+campaignRosterText(p)+' · '+campaignStandingText(p)+'. Replenishes each season outside siege.</div>'+campaignProvinceWeather(sel);
}
function hmSettlementLand(p){
 const format=n=>Number(n).toLocaleString('en-US');
 return (own(p)&&typeof hmTaxPanel==='function'?hmTaxPanel(sel):'')+territoryPanel(p)+provinceLandBadgeRow(sel)+provinceLandSourceNote(p)+'<details class="provinceFold" '+(provinceFoldOpen('focus')?'open':'')+' ontoggle="rememberProvinceFold(this,\'focus\')"><summary>Province focus <span>'+(p.specialization||'None')+'</span></summary><div class="provinceField"><select id="provinceFocus">'+Object.entries(specializations).filter(([k])=>isCapital(sel)||!['Military','Magic','Fortress'].includes(k)).map(([k,v])=>'<option value="'+k+'" '+(p.specialization===k?'selected':'')+'>'+k+' · '+v+'</option>').join('')+'</select><button '+(!own(p)||S.gold<250?'disabled':'')+' aria-label="Change Province focus for 250 gold" onclick="specializeProvince(document.getElementById(\'provinceFocus\').value)">250 G</button></div></details>'+governorProvincePanel(sel)+'<details class="provinceFold" '+(provinceFoldOpen('details')?'open':'')+' ontoggle="rememberProvinceFold(this,\'details\')"><summary>Province details <span>'+p.resource+'</span></summary><div class="provinceMetrics">'+[['Population',format(p.pop)],['Prosperity',p.prosperity+'%'],['Income',income(p)+' G'],['Upkeep',upkeep(p)+' G']].map(([k,v])=>'<div><small>'+k+'</small><strong>'+v+'</strong></div>').join('')+'</div><p class="muted">Terrain: '+p.terrain+' · Climate: '+climateAt(sel)+' · Resource: '+p.resource+'</p></details>'+bountyProvinceMarkup(sel)+outlawIntel(sel);
}
function hmSettlementContent(p){
 let active=hmSettlementActive(p),parts=own(p)?HM_SETTLEMENT_PARTS:HM_SETTLEMENT_PARTS.slice(3),builders={Build:hmSettlementBuild,Recruit:hmSettlementRecruit,Gear:hmSettlementGear,Defend:hmSettlementDefend,Land:hmSettlementLand};
 return '<div class="settlementParts">'+hmSettlementSummary(p)+'<div class="settlementTabs" role="tablist" aria-label="Settlement parts">'+parts.map(t=>'<button type="button" role="tab" data-settlement-tab="'+t+'" aria-selected="'+(t===active)+'" aria-controls="settlement-'+t+'" class="'+(t===active?'active':'')+'" onclick="hmSettlementPicked=true;hmSettlementShow(\''+t+'\')">'+t+'</button>').join('')+'</div>'+parts.map(t=>'<section role="tabpanel" aria-label="'+t+'" id="settlement-'+t+'" data-settlement-part="'+t+'" '+(t===active?'':'hidden')+'>'+builders[t](p)+'</section>').join('')+'</div>';
}

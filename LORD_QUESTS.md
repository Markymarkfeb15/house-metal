# House Metal — Lord quests (backlog #7, implemented v0.104.51; levels changed v0.104.52)

Every one of the 24 named lords has three personal quests (A, B and C), all active at once. Each quest has three steps. Finishing a quest gives the lord a **title** and **one small permanent boost**. A lord can finish all three quests, collect three titles and keep all three boosts.


Since v0.130.0 (LORD_POWERS.md) hits, last blows, marks and defeated lords count in real-time battles. Where the tables below say a tile, a round or "next to", the game now says metres and seconds; the lord's card has the exact words.

## Rules (decided by Mark, 2026-12-20)

- **Several quests per lord:** all three quests are in the game for every lord.
- **Steps open by level:** step 1 at lord level 2, step 2 at level 4, step 3 at level 6 (changed from 3, 6 and 9 in v0.104.52). A step counts nothing until its level is reached, and steps go in order.
- **AI lords take part:** rival lords follow the same quests. When one earns a title, the player sees a message such as "Vorrak Ironskull of House Char is now known as the Skullbreaker".
- **All houses at once.** No special handling for existing campaigns: quests simply start counting after the update.

## How progress is counted

- **Commanded battles** count exactly: kills, counterattacks, critical hits, pins, marks, stuns, heals, damage taken, whether the lord moved, how many regiments were lost, and so on. This applies to the player's lords and to the rival lord commanding the enemy army.
- **Auto-resolved battles** record no detail. Rival lords fight each other this way, and the player can auto-resolve too. An auto-resolved win gives partial credit to a battle step: about a quarter of a step that needs a count, or a third of a single-battle step. Steps about winning (including winning streaks) count exactly.
- **Seasons, land and captures** count exactly for everyone: holding the home territory, keeping an army on the coast or a border, capturing castles and territory seats, unifying a territory.
- "Kill N soldiers" counts soldiers. "Destroy N regiments" counts whole regiments.
- The **home territory** is the territory the lord's house holds most of when the quest starts (for the player, the starting capital's territory).
- Each lord's profile (Royal Council → Heroes) shows the three quests, the current step with progress, the level that opens a locked step, and the reward. A lord with more than one title can choose which one is shown.

## Changes from the first draft

Some steps and boosts were adjusted so they work for every lord whatever mastery path is chosen, and use only things the game records:

- **Mastery-path effects replaced:** Tavian B step 2 (Skewer) became "hit 2 enemies with one attack"; Veyra B no longer needs Poison Tip (pins and bow kills; boost +3 critical chance); Fenrik C step 1 (Feast) became "destroy 10 regiments" and the boost became a 5% heal for each regiment he destroys; Ollo A step 2 (knockback) became "destroy 5 regiments". The boosts for Ashley B, Mordren B and C, Gerald B, Kai B, Garrick B and Granite B now work without the matching path.
- **Things the game does not record replaced:** Kyle B spy missions became supply raids; Garrick C "withdraw safely" became "survive a lost battle"; Dorian A "earn 100 G from commanders" became "defeat a lord of higher level"; Gerald C officer promotions became wins with officers fighting beside him; Fenrik B "ambush" became "defeat a lord in a forest province"; Jeff B "sea crossing" became wins in coastal provinces.
- **Place names:** steps say "home territory" instead of Metalhold, Stonehold or Flintspire, because a lord's home differs between campaigns. Tyler's Charhold step stays specific. Granite C is now "Keeper of the Hold".
- **Boosts reworded or moved:** Granite C (gate health) became 5% less damage when defending; Tavian C (garrison morale) became 4% less damage for regiments next to him; Vorrak C (gate damage) became +10% against enemies on walls, towers and gates; Gerald C (officer XP) became +5% damage for officers' regiments next to him; Glenn C is +5% Greatsword damage; Dale B is +5% damage after moving.

## Pacing note

The versions below (v0.104.51–55) were built on a separate branch; all of it entered the game in v0.104.68.

Since v0.104.53, level n needs 25 + 15n XP (was 40n), so level 6 needs 350 XP in total. A player lord earns roughly 40 XP per won battle, so steps open after about 1, 4 and 9 wins. Rival lords earn battle XP by the same formula but fight rarely: in a 60-season test run most rival lords fought 2–5 battles and were at levels 2–3, and 3 titles were earned in total. Since v0.104.55, AI armies march to the front and fight hostile AI armies they stand next to at the end of each season. In a 60-season test run with an idle player, rival lords had fought a median of about 16 battles, most were at levels 5–7, and 15 titles had been earned (about level 4 after 30 seasons, level 5 after 45).

---

## House Metal

### Mark

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Bull of Metalhold | Win a battle with 3 or more infantry regiments on your side | Take a province held by brigands or unclaimed lands | Defeat an enemy lord | the Bull | Warlord bonus can reach 15% (was 12%) |
| B | Shield of the Realm | Defend a castle against a siege | Hold every province of the home territory for 8 seasons in a row | Win a battle while outnumbered | Lord Protector | Regiments in his battles lose 10% less morale |
| C | Axe and Crown | Defeat 3 enemy lords with the Minotaur Greataxe | Capture another house's territory seat | Unify a territory by conquest | the Conqueror | +5% damage against lords |

### Hannah

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Lost Grimoire | Finish a research project | Win a battle without losing a regiment | Defend a castle against a siege | Royal Battlemage | Battleweaver ward on allies lasts one more turn |
| B | Storm over the Field | Hit 3 enemies with one attack | Win 5 battles | Defeat an enemy mage or archer lord | Stormbringer | +5% magic damage |
| C | The Quiet Blade | Finish 5 regiments with follow-up attacks | Win a supply raid | Defeat an enemy lord with the Twin Daggers | the Quiet Blade | +5% follow-up chance with the Twin Daggers |

### Reuben

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Into the Deep | Win 3 battles in a row | End a season with his army in a mountain province | Win 5 battles in a row | Deepdelver | A defeat halves Momentum instead of clearing it |
| B | The Soul Eater | Restore 60 health with Soul Drain | Survive a battle below 20% health | Defeat an enemy lord with Soul Drain | the Soul Eater | Soul Drain heals 55% of damage (was 50%) |
| C | Breaker of Gates | Lead 5 attacks | Kill 40 soldiers from the flank or rear | Capture a castle | Gatebreaker | +5% damage when his army is the attacker |

### Braxton

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Thornwall | Kill 30 soldiers with counterattacks | Survive 5 attacks in one battle | Defeat an enemy lord with a counterattack | the Thornwall | Thorns counterattack bonus is 25% (was 20%) |
| B | Lordslayer | Damage enemy lords in 5 battles | Defeat 2 enemy lords | Defeat an enemy lord of higher level | Lordslayer | Bonus against lords is 15% (was 10%) |
| C | Warden of the March | Keep his army in a border province for 4 seasons in a row | Win 3 defensive battles | Defeat brigands in battle | Warden of the March | Takes 5% less damage when defending |

## House Stone

### Jeff

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The King's Guard | Fight a battle with an Elite regiment on your side | Win a battle with 2 Elite regiments | Defend a castle against a siege | Captain of the Royal Guard | Royal Guard bonus starts at 15 veteran XP (was 20) |
| B | Lion of the Isle | Hold every province of the home territory for 6 seasons in a row | Win 3 battles in coastal provinces | Capture another house's territory seat | the Lion | +5% attack in battles on his own house’s land |
| C | Master of Arms | Land 10 critical hits with the Longsword | Hit armored enemies 10 times with the Morningstar | Defeat an enemy lord in a battle where he used both weapons | Master of Arms | +5 critical chance |

### Alicia

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Far Shot | Kill 40 soldiers from 3 or more tiles away | Win a battle in which no enemy reaches her | Defeat an enemy lord with an arrow | the Far Shot | +5% damage from 3 or more tiles away |
| B | The Duelist | Land 5 critical hits with the Rapier | Win a battle after fighting with the Rapier | Defeat an enemy lord in melee | the Duelist | +5 critical chance with the Rapier |
| C | Warden of the Shore | Keep her army in a coastal province for 4 seasons in a row | Defeat an attack on a coastal province | Win 3 battles in coastal provinces | Warden of the Shore | Allied bowmen next to her deal 5% more damage |

### Granite

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Unbreakable | Absorb 200 damage in battle | Survive a battle while 3 enemies stood next to him | Win a battle outnumbered 2 to 1 | the Unbreakable | Harden blocks 18% of damage (was 15%) |
| B | Mountain-shaker | Hit 3 enemies with one attack | Kill 30 soldiers with Boulder Throw | Defeat a giant or ogre lord | Mountain-shaker | +5% damage with Boulder Throw |
| C | Keeper of the Hold | Defend a castle against a siege | Hold the home territory seat for 10 seasons in a row | Defend a castle without losing a regiment | Keeper of the Hold | Takes 5% less damage when defending |

### Tavian Stoneward

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Hold the Line | Receive 10 attacks while braced | Win a defensive battle in a mountain province | Defeat an enemy lord who advanced on him | the Stoneward | Iron Guard blocks 18% of frontal damage (was 15%) |
| B | Spear of Stone | Kill 40 advancing soldiers | Hit 2 enemies with one attack 5 times | Defeat an enemy lord with a counterattack | Spear of Stone | +5% counterattack damage |
| C | Lord of the Marches | Keep his army in a border province for 6 seasons in a row | Defeat brigands in 3 battles | Win a battle without losing a regiment | Lord of the Marches | Allied regiments next to him take 4% less damage |

## House Char

### Tyler

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Hold the Pass | Win a battle lasting 8 or more rounds | Hold every province of the home territory for 4 seasons in a row | Win a battle while outnumbered | the Unbroken | Warborn counts from the first round |
| B | The Chainlord | Pull 5 enemies with the Chainblade | Stun 5 enemies with the Spiked Mace | Defeat an enemy lord he pulled in the same battle | the Chainlord | +5% Chainblade damage |
| C | Ash and Iron | Hold Charhold, the old Char seat | Unify a territory by conquest | Capture another house's territory seat | Lord of Ash and Iron | +5% damage when his army is the attacker |

### Vorrak Ironskull

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Skullbreaker | Kill 60 armored or shielded soldiers | Destroy 3 braced or shield-wall regiments | Defeat a shield-bearing lord | the Skullbreaker | Skullcrusher bonus is 18% (was 15%) |
| B | The Headsman | Finish 6 regiments that were below 30% strength | Defeat 2 enemy lords | Win a battle without losing a regiment | the Headsman | +5% damage against regiments below 30% strength |
| C | The Ram | Strike a castle gate | Capture 3 castles | Capture another house's territory seat | the Ram | +10% damage against enemies on walls, towers and gates |

### Nyra

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Blood Moon | Restore 80 health with lifesteal | Survive a battle below 10% health | Defeat an enemy mage or archer lord | Blood Moon | Bloodwarden lifesteal is 18% (was 15%) |
| B | The Reaper | Kill 25 soldiers with bleeding or curses | Destroy 3 regiments in one battle | Defeat an enemy lord with the Crimson Scythe | the Reaper | +5% damage against regiments below 30% strength |
| C | High Priestess | Finish a research project | Curse 10 enemies with the Blood Magic Staff | Win 5 battles in a row | High Priestess of Char | Blood curse lasts one more turn |

### Garrick

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Death Declines | Survive a fatal blow with Deathless and win | Do it a second time | Do it a third time | the Deathless | Deathless leaves him at 10% health (was 1) |
| B | Shield of Char | Win 3 defensive battles | Defend a castle against a siege | Win a battle without losing a regiment | Shield of Char | Allied regiments next to him take 4% less damage |
| C | The Rearguard | Survive a lost battle | Win 2 defensive battles in a row | Win a battle while outnumbered | the Rearguard | +5% damage when outnumbered |

## House Ashborne

### Kyle

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Raven | Mark 20 enemies | Let allies destroy 10 marked regiments | See a marked enemy lord defeated | the Raven | Raven's Mark adds 18% damage (was 15%) |
| B | Spymaster | Win 3 supply raids | Mark an enemy lord | Capture 2 provinces | Spymaster | Enemies have 2 less hit chance against him |
| C | King of the Southeast | Hold every province of the home territory for 8 seasons in a row | Defeat an attack on a coastal province | Unify a territory by conquest | King of the Southeast | +5% damage when defending |

### Fenrik Nightveil

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Wolf | Reach full Feral Rage 3 times | Destroy 3 regiments in one battle | Defeat an enemy lord at full Feral Rage | the Wolf | Feral Rage can reach 30% (was 25%) |
| B | Nightstalker | Win 3 battles in forest provinces | Win 3 supply raids | Defeat an enemy lord in a forest province | Nightstalker | +5% damage while standing in forest |
| C | The Devourer | Destroy 10 regiments | Win 5 battles | Defeat a giant or ogre lord | the Devourer | Heals 5% of his health whenever he destroys a regiment |

### Dorian Blackknife

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Bounty Hunter | Complete 3 bounties | Defeat 2 enemy lords | Defeat an enemy lord of higher level | the Blackknife | +5% damage against lords |
| B | The Riposte | Kill 40 soldiers with counterattacks | Counter 5 attacks by enemy lords | Defeat an enemy lord with a counterattack | the Riposte | Counterattack bonus is 13% (was 10%) |
| C | The Free Blade | Win battles in 4 different territories | Win 3 supply raids | Capture a castle | the Free Blade | +5% damage in battles on enemy land |

### Veyra Sable

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Needle | Pin 10 enemies | Pin an enemy lord | Defeat a lord she pinned in the same battle | the Needle | Allies deal 5% more damage to enemies she has pinned |
| B | The Viper | Pin 2 enemies in one battle | Kill 60 soldiers with her bow | Defeat an enemy lord with an arrow | the Viper | +3 critical chance with her bow |
| C | Warden of the Ports | Defeat 3 attacks on coastal provinces | Win a battle in which no enemy reaches her | Hold every coastal province of the house's home territory for 6 seasons in a row | Warden of the Ports | +5% bow damage when defending |

## House Vein

### Austin Lindsay

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Fight Dirty | Kill 40 soldiers with Cheap Shot | Stagger 5 enemies with the Sling | Defeat an enemy lord with Cheap Shot | the Sly | Cheap Shot bonus is 18% (was 15%) |
| B | Lord of Flintspire | Hold every province of the home territory for 8 seasons in a row | Win a defensive battle | Unify a territory by conquest | Lord of Flintspire | +5% damage when defending |
| C | Knife in the Dark | Kill 40 soldiers from the flank or rear | Defeat an enemy lord from the flank or rear | Win 3 supply raids | Knife in the Dark | +5% damage from the flank or rear |

### Ashley Lindsay

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Ironbane | Kill 60 armored soldiers with the Crossbow | Destroy a spear or mace regiment | Defeat an armored lord | Ironbane | Armor Piercer ignores 18% of resistance (was 15%) |
| B | The Still Bolt | Kill 40 soldiers in rounds she did not move | Win a battle in which she never moves | Defeat an enemy lord without moving that round | the Still Bolt | +5% damage when she has not moved this round |
| C | Side by Side | Fight 5 battles beside Austin | Survive a lost battle beside Austin | Win beside Austin in a battle where an enemy lord falls | Bolt of Vein | +5% damage while next to Austin |

### Mordren Hollow

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Still One | Win a battle without moving | Kill 60 soldiers in rounds he did not move | Defeat an enemy lord without moving that round | the Still One | Grave Stillness gives 12% (was 10%) |
| B | The Revenant | Destroy 3 regiments that hit him first | Survive a lost battle | Defeat a lord who beat him earlier in the campaign | the Revenant | +5% damage against enemies who have hit him |
| C | The Gravekeeper | Win 3 battles without losing a regiment | Win a defensive battle | Win a battle while outnumbered | the Gravekeeper | Allied regiments next to him take 3% less damage |

### Gerald Whitlock

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Last Lesson | Fight a battle with an Elite regiment on your side | Win 5 battles with an Elite regiment on your side | Win a battle in which one of your regiments defeats an enemy lord | Master-at-Arms | Mentor bonus is +35% veteran XP (was +25%) |
| B | The Old Guard | Win 5 battles | Survive 10 battles | Win a battle while outnumbered | the Old Guard | Takes 2% less damage for each ally next to him (up to 2) |
| C | Teacher of Captains | Win 3 battles with an officer fighting beside him | Win a battle with 2 officers fighting beside him | Win 10 battles with an officer fighting beside him | Teacher of Captains | Officers' regiments next to him deal 5% more damage |

## House Shade

### Glenn Pearce

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Champion of the Pit | Destroy a regiment with his first attack of a battle | Win a battle with Dale and Kai both fighting | Defeat an enemy lord with his fists | Champion | Iron Chin blocks 18% of melee damage (was 15%) |
| B | The Iron Jaw | Take 150 melee damage and stay standing | Win a battle outnumbered 2 to 1 | Defeat an enemy lord who hit him in that battle | the Iron Jaw | +5% damage after being hit in melee |
| C | Bladefist | Hit 3 enemies with one Greatsword sweep | Kill 60 soldiers with the Greatsword | Defeat an enemy lord with the Greatsword | Bladefist | +5% Greatsword damage |

### Dale Pearce

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | Heart of Shade | Fight 3 battles beside both brothers | Win 3 battles beside both brothers with no brother falling | Win beside both brothers while outnumbered | Heart of Shade | Family Glue blocks 10% of damage (was 8%) |
| B | The Lancer | Kill 40 soldiers after moving that round | Ride down 3 archer or mage regiments | Defeat an enemy mage or archer lord | the Lancer | +5% damage when he moved before attacking |
| C | Rider of the Shore | Keep his army in a coastal province for 4 seasons in a row | Defeat an attack on a coastal province | Win 3 defensive battles | Rider of the Shore | +5% damage when defending a coastal province |

### Kai Pearce

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Prodigy | Reach level 5 | Win 10 battles | Defeat an enemy lord of higher level | the Prodigy | Quick Learner gives 30% more XP (was 25%) |
| B | Tag Team | Kill 40 soldiers a brother hit that round | Defeat an enemy lord a brother hit that round | Win 3 battles beside both brothers | Tag Team Champion | +5% damage against enemies a brother hit this round |
| C | The Fight Halls | Fight a battle with an Elite regiment on your side | Win battles in 3 different territories | Defeat an enemy lord in melee | Champion of the Halls | +5% follow-up chance |

### Ollo Stonejaw

| | Quest | Step 1 (level 2) | Step 2 (level 4) | Step 3 (level 6) | Title | Boost |
| --- | --- | --- | --- | --- | --- | --- |
| A | The Earthquake | Hit 3 enemies with one slam | Destroy 5 regiments | Defeat a giant or stone lord | the Earthquake | Earthquake Slam splashes 18% (was 15%) |
| B | The Crusher | Destroy 5 regiments smaller than his own | Destroy 3 regiments in one battle | Win a battle outnumbered 2 to 1 | the Crusher | +5% damage against smaller regiments |
| C | Gatekeeper of Shade | Defend a castle against a siege | Hold the home territory seat for 6 seasons in a row | Win a defensive battle without losing a regiment | Gatekeeper of Shade | +5% damage when defending a castle |

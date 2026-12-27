# House Metal: real-time battles plan

> **Changed since (v0.129.0, 27 Dec 2026):** Mark took out battle plans, jobs, the lord's abilities, stances and formations. Tickets 21 and 22 below are history. See "The battle screen" in README.md.

> **This series is finished** (all 30 tickets are in main as v0.106.37). New work is in [HOUSE_ART.md](HOUSE_ART.md).

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do ticket N", read "### Rules for every ticket" and then "### Ticket N" in this file, and follow both exactly. Do one ticket per pull request, in order, and only the ticket you were given. This file is the plan and is kept on `main`; the work itself happens on the `real-time` branch.
>
> Written by Claude (project manager) and kept the same as the shared plan document. Last updated 23 Dec 2026: Mark asked for battlefield art like Age of Empires II, so ticket 20b (Claude's) was added after ticket 20. Mark approved this 30-ticket plan on 22 Dec. Two lanes: ChatGPT does tickets 1, 3, 4, 5, 11 to 14, 16, 17, 19, 20, 22, 24, 25, 27 and 29; the other tickets are Claude's, so ChatGPT should not start them.

## Goal

House Metal moves to small armies of single soldiers: each regiment becomes one soldier with his own stats, level and armor, a lord leads 3 to 5 of them at first, and a huge battle is about 20 against 20. In battle every soldier and lord is his own unit on open ground, as in Age of Empires II. It is built as 30 tickets in 7 stages, with a first playable real-time battle after ticket 15.

What Mark asked for, in his words: “I want no grid. I want to be able to click on a unit and decide who they’re attacking. I want it to look like how AOE fights look.”

What that means in the game:

- **Small armies.** A lord starts able to lead 3 soldiers, the second in command 4, and the house’s great lord 5. Higher Leadership adds 1 soldier for every 2 points, up to 20. A huge battle is about 20 against 20.
- **A soldier costs what a regiment did.** Recruiting, pay and food per soldier match today’s per regiment, so the economy stays about the same.
- **Soldiers have stats and levels, like lords.** Each soldier has Strength, Speed, Skill and Defense, gains experience and levels up, and gets stronger with each level. Lords keep their levels too.
- **The armory is armor.** Each Armory upgrade raises your soldiers’ Defense.
- **Leadership still shapes the army.** Higher Leadership unlocks more troop types under one lord, and mixed armies keep their combined-arms bonuses.
- **Every soldier and lord is his own unit in battle.** No grid: they stand anywhere on one open battlefield and walk around trees, rocks and each other. No tiles, no turns.
- **Select and command.** Tap a soldier to select him, double-tap to select all his kind, or drag a box around a group. Tap an enemy to attack, or open ground to move. Commands work while the battle runs or while it is paused.
- **The tilted overhead look.** The camera looks down at an angle, as in the screenshot Mark sent. With 40 men instead of hundreds, each one can be drawn bigger and in more detail.
- **Built for the iPhone first.** Large tap targets, pause one tap away, pinch to zoom and drag to look around.

## What stays from battle plans and what changes

The Dec 21 rebuild already made every regiment one saved fighter with its own type, health and experience. This plan keeps that and calls each one a soldier, one for one, so an old save’s regiments become the same number of soldiers at the same cost. What’s new on the campaign map is soldier stats, levels, armor from the armory, and smaller army limits.

| Part of the game today | After this plan |
| --- | --- |
| A regiment: one saved fighter with health out of 100 and experience | One soldier: the same saved object, plus Strength, Speed, Skill, Defense and a level. |
| Recruiting, pay and food per regiment | The same per soldier, so the economy stays about the same. |
| A lord leads 4 regiments plus 1 for every 2 Leadership | A lord leads 3 soldiers, the second in command 4, the great lord 5, plus 1 for every 2 Leadership, up to 20. Officers keep 1, 2 and 3. |
| Leadership unlocks troop types; combined-arms bonuses | Stay as they are. |
| Armory: lord equipment and troop strength | Each Armory level also adds Defense to your soldiers. |
| Lord stats and levels | Stay; soldiers now use the same stat rules in battle. |
| Combat rules (weapon matchups, flanks, support, morale, lord traits) | Stay, applied per soldier and per hit, with his own stats. Flanks are judged by the angle of the attack; support by nearby friends. |
| Enemy planner (assault, guard, screen, reserve) | Stays and drives each enemy soldier and lord in real time. |
| Steward’s plan and jobs | Stay, but only as the starting orders and what a soldier does when you leave him alone. |
| Lord’s limited orders | Become lord abilities with a cooldown: Rally, Charge, Hold fast and Sound the retreat. You command as often as you like. |
| Siege engines in a siege | Become units on the field: catapults, scorpions and rams. |
| Watch mode, banners, recap | Become pause and speed for the live battle; banners and the recap stay. |
| Auto-resolve through the simulator | Stays, running the real-time battle instantly in the background. |
| 10 by 8 tile grid, turns, move and attack per turn | Removed when real time becomes the default. Grid battles keep working until then, one grid unit per soldier as today. |

Naval battles are resolved on the campaign map today, so they are not part of this plan.

## Choices Mark made

Mark chose single soldiers on the campaign map and in battle, small armies (3, 4 and 5 soldiers to start, about 20 against 20 at most), soldier stats and levels, armor from the armory, and the same economy (Dec 22). He then chose my pick on each of the three choices below (Dec 22), and the plan is written that way. It also assumes you can command any soldier at any time, idle soldiers fight on their own, and field battles go real time first while sieges and special battles follow in tickets 23 and 24.

1. **Who is second in command.** My pick: you name one of your lords with a button on his page and can change it between seasons; rival houses use their strongest lord. The other choice is that your heir is always second in command.
2. **How armory upgrades reach soldiers.** My pick: your best Armory sets the armor of all your soldiers at once, so an upgrade helps everyone straight away. The other choice is that soldiers have to visit a castle with that Armory to get the new armor, which is more to manage.
3. **Catapults.** My pick: siege engines fight only in sieges, where the game has them today. The other choice lets you recruit catapults and scorpions and bring them into field battles, as in your screenshot. That adds one ticket.

## Stages

The work runs in seven stages on a new `real-time` branch. Real-time battles sit behind a setting that stays off until the last ticket, and today’s grid battles keep working the whole time, so the game never breaks halfway.

1. **Stage 0, setup (ticket 1).** The branch, a version flag on new battles, the “Real-time battles” setting and a test.
2. **Stage 1, soldiers on the campaign map (tickets 2 to 6).** Regiments become soldiers with stats and levels, the armory raises their Defense, army limits by rank and Leadership, recruiting and soldier screens, then the AI, garrisons and the economy checked at the new sizes.
3. **Stage 2, the engine (tickets 7 to 10).** Soldiers on an open battlefield measured in metres, a clock that moves everything ten times a second, walking and surrounding without overlapping, combat using each soldier’s stats, and the AI for both armies. Nothing is drawn yet; the tests run whole battles without a screen.
4. **Stage 3, play it (tickets 11 to 15).** The tilted overhead battlefield, detailed soldier sprites that face the way they walk, the camera, selecting and commanding, then a real battle from the campaign. **First playable real-time battle after ticket 15**, for field battles with the setting on.
5. **Stage 4, make it look like Age of Empires (tickets 16 to 20).** Swings, hits, falls and bodies, arrows and stones in flight, siege engines as units, sound and the army bar, and terrain you can see and use.
6. **Stage 5, the rest of the game in real time (tickets 21 to 25).** Lord abilities, formations and stances, sieges with walls and gates, special battles such as raids and brigand warlords, and deployment without a grid.
7. **Stage 6, finish and switch over (tickets 26 to 30).** Auto-resolve on the real-time engine, Master Orrin’s new lessons, battle balance, cleanup, then real time becomes the default.

**How we split it.** ChatGPT reads the queue file on main and does its tickets in order, and I take the core changes, the engine, the AI, siege engines and balance, because those have to agree with each other exactly. Once ticket 2 is in, ChatGPT works through the campaign tickets 3 to 5 while I build the engine in tickets 7 to 10. ChatGPT’s tickets are 1, 3, 4, 5, 11 to 14, 16, 17, 19, 20, 22, 24, 25, 27 and 29. Mine are 2, 6 to 10, 15, 18, 21, 23, 26, 28 and 30. Each ticket is one pull request into `real-time`, merged once its checks pass and it matches its ticket. The last step, `real-time` into `main`, waits for your word.

**Size.** 30 tickets, compared with 27 for battle plans. Five change the campaign map; the rest build the battles. With at most about 40 men on a field, the engine and drawing are simpler than they would be with hundreds, but they are still larger than any battle plans ticket, so I expect this series to take longer than that one did. That is my judgement, not a measurement.

## Tickets

Thirty tickets, each one pull request into `real-time`. ChatGPT reads “Rules for every ticket” first, then its ticket; the queue file on main says which one is ready.

| # | Ticket | Who | Needs | Size |
| --- | --- | --- | --- | --- |
| 1 | Setup: branch, flag, setting, test | ChatGPT | none | small |
| 2 | Regiments become soldiers with stats and levels | Claude | 1 | large |
| 3 | The armory raises soldiers’ Defense | ChatGPT | 2 | medium |
| 4 | Army limits by rank and Leadership | ChatGPT | 3 | medium |
| 5 | Recruiting and soldier screens | ChatGPT | 4 | medium |
| 6 | AI, garrisons and the economy at the new sizes | Claude | 5 | medium |
| 7 | Soldiers on an open field | Claude | 2 | large |
| 8 | Walking and surrounding | Claude | 7 | medium |
| 9 | Fighting with soldier stats | Claude | 8 | large |
| 10 | Armies that think | Claude | 9 | large |
| 11 | The tilted overhead battlefield | ChatGPT | 5, 7 | large |
| 12 | Detailed soldier sprites that face and step | ChatGPT | 11 | large |
| 13 | Camera | ChatGPT | 11 | medium |
| 14 | Select soldiers, tap to attack | ChatGPT | 8, 13 | large |
| 15 | A real battle from start to finish (first playable) | Claude | 6, 10, 12, 14 | large |
| 16 | Swings, hits, falls and bodies | ChatGPT | 9, 12 | medium |
| 17 | Arrows, bolts and stones in flight | ChatGPT | 9, 11 | medium |
| 18 | Siege engines as units | Claude | 15 | large |
| 19 | Sound and the army bar | ChatGPT | 15 | medium |
| 20 | Terrain you can see and use | ChatGPT | 8, 11 | large |
| 21 | Lord abilities | Claude | 15 | medium |
| 22 | Formations and stances | ChatGPT | 10, 14 | medium |
| 23 | Sieges in real time | Claude | 18, 20 | large |
| 24 | Raids, missions and special battles | ChatGPT | 23 | medium |
| 25 | Deployment and the plan without a grid | ChatGPT | 15 | medium |
| 26 | Auto-resolve on the real-time engine | Claude | 15 | medium |
| 27 | Master Orrin’s lessons for real time | ChatGPT | 21, 25 | medium |
| 28 | Battle balance | Claude | 24, 26 | large |
| 29 | Cleanup: starting armies and old code | ChatGPT | 6 | medium |
| 30 | Real time becomes the default | Claude | all | small |

### Rules for every ticket (read first)

```text
READ THIS FIRST, FOR EVERY TICKET.
REPO: github.com/Markymarkfeb15/house-metal
GAME: House Metal, a medieval fantasy strategy game for phones and browsers. The whole game is one file, index.html (about 2.3 MB). Code is compact, often a whole function on one line, so find things with grep, for example: grep -n "function startTactical(" index.html. Art is in assets/art. Tests are in tests/check.mjs (Playwright): npm install, npx playwright install chromium, then npm run check (or ONLY="real-time" npm run check for matching checks). GitHub Actions runs the full check on every pull request.
TERMS: S is the saved game. S.armies are armies and S.p are provinces. Every army and garrison holds a list of saved fighters (a.regiments, p.regiments, each {id, type, hp, maxHp, xp}). From ticket 2 on, each of these is ONE SOLDIER, one for one, and also has a level and stats; the lists keep their names in code so existing helpers keep working, and the player sees "soldiers". Lords are S.heroes with stats [Strength, Speed, Skill, Defense, Leadership] (heroStats) and levels. A battle in progress is S.tactical, written t; t.units are today's grid battle units, one per soldier or lord. runBattleSim(t) plays a battle without a screen for auto-resolve. finishTactical(victory, withdraw) ends a battle and pays out.
PROJECT: "Real-time battles", like Age of Empires II, with small armies. A lord leads 3 to 5 soldiers at first and up to 20 with high Leadership, so a huge battle is about 20 against 20. Soldiers have stats and levels like lords, and the armory raises their Defense. In battle every soldier and lord is his own unit on an open battlefield measured in metres; everything moves at once; the player selects soldiers (tap one, double-tap for his kind, or drag a box) and taps an enemy to attack or open ground to move. The camera looks down at an angle. Built in 30 tickets, one pull request each.
THE BATTLE WORLD (tickets 7 on; add fields when a ticket says, never rename):
 t.rt = {v:1, tick, seed, rngState, W:100, H:75 (metres, x to the right, y away from the camera), paused, speed, units:[], shots:[], events:[], obstacles:[], zones:[]}
 unit = one soldier, lord or engine: {id (the soldier's saved id, or 'hero-'+name), side, armyId, kind ('soldier','hero','engine'), type, level, stats ([Strength, Speed, Skill, Defense]), hp, maxHp, xp, resolve, x, y, r (radius in metres), face (radians), vx, vy, state ('idle','move','attack','flee','dead'), order (null or {kind:'move'|'attack'|'hold', x, y, targetId}), targetId, cd (seconds to next attack), job, stance, anim}
 shot = {kind ('arrow','bolt','stone'), fromId, toId, x0, y0, x1, y1, t0, t1 (ticks), splash (metres)}
 event = {tick, kind ('hit','miss','death','rout','rally','charge','order','ability','levelup'), ids, amount}. The engine adds events; drawing, sound and the recap read them.
 obstacle = {kind ('tree','bush','rock','wall','gate','tower'), x, y, r or w and h, hp}. zone = {kind ('forest','hill','river','ford','road','mud'), points:[[x,y],...]}
 One tick is 0.1 seconds. rtStep(w) advances the world one tick. rtRun(w, maxTicks) runs ticks without a screen.
RULES:
- Do only the ticket you were given.
- Branch from the latest real-time branch and open a pull request into real-time. Never push to main, never merge, never change repository settings.
- Keep the existing code style. No new libraries, no build step, canvas 2D only, and don't reformat lines you don't need to change.
- The battle engine must be repeatable: rtStep never reads Date, performance.now, Math.random, the screen or the DOM. Random numbers come only from rtRand(w). The same seed and the same orders give the same battle. Drawing code only reads the world and never changes it.
- A battle without t.rtVersion runs on today's grid code. Grid battles must keep working until ticket 30.
- The game must stay playable and every check must pass after each ticket.
- Old saves must load and play on. A battle already in progress in an old save stays on the grid.
- Don't change prices, income or pay except as your ticket says. A soldier costs, eats and is paid what a regiment did.
- Phones first: tap targets at least 44 points, nothing that needs hover or a right click.
- Bump the patch version by one in all three places: the house-metal-version meta tag, the "V..." text in class badge2, and const version near the end of index.html.
- Add a short line for the ticket to backlog row 18 in DEVELOPMENT_BACKLOG.md, and list any new check in README.md.
- npm run check must pass. In the pull request, say what you changed, how you tested it and what you were unsure about. Then comment on pull request 59 naming your pull request, for example "Ticket 3 is ready: PR 70", and reply with the pull request link.
```

### Ticket 1 · Setup: branch, flag, setting and test (ChatGPT, small)

```text
TICKET 1 of 30: Setup (small). No gameplay change.
BRANCH: create real-time from main and push it. Then create rt-01-setup from real-time and open your pull request into real-time.
DO:
1. Add a setting "Real-time battles (new)", off by default, saved in localStorage as hm-realtime, with a toggle button in the map options menu (#mapOptions) next to the difficulty button. Add rtEnabled() that returns true when it is on.
2. In battleSetup(t), for new battles only, set t.rtVersion=1 when rtEnabled() is true. Nothing reads it yet, so the battle still plays on the grid. A battle already in progress in an old save must not get the flag. Add rtBattle(t) that returns true when t.rtVersion>=1.
3. Add rtRand(w), a seeded generator that keeps its state in w.rngState and returns a number from 0 up to 1, and rtNewWorld(seed), which returns {v:1,tick:0,seed,rngState:seed,W:100,H:75,paused:false,speed:1,units:[],shots:[],events:[],obstacles:[],zones:[]}.
4. In tests/check.mjs add a check named 'real-time setup': with the setting off a new battle has no rtVersion; with it on, rtVersion===1 and rtBattle(t)===true; rtRand gives the same 20 numbers twice from one seed and different numbers from another seed. Keep it under 30 seconds.
5. Version 0.106.0 becomes 0.106.1 in all three places.
6. DEVELOPMENT_BACKLOG.md: add row 18 to the Open backlog table: "18 | In progress (requested by Mark 2026-12-22) | Small armies of single soldiers and real-time battles like Age of Empires II: soldiers with stats, levels and armory armor; lords lead 3 to 5 at first, up to 20; in battle every soldier and lord is his own unit on open ground. Built in 30 tickets on the real-time branch (plan in REALTIME_BATTLES.md), real-time battles behind a setting until ticket 30. v0.106.1: setup."
7. README.md: one line for the new check.
DONE WHEN:
- npm run check passes, including the new check.
- With the setting off, nothing in the game changes.
- The diff only touches index.html, tests/check.mjs, README.md and DEVELOPMENT_BACKLOG.md.
```

### Ticket 2 · Regiments become soldiers with stats and levels (Claude, large)

```text
TICKET 2 of 30: Regiments become soldiers with stats and levels (large). The core change.
BRANCH: rt-02-soldiers.
DO:
1. Every saved fighter is one soldier. Recruits keep today's maxHp, including the building, doctrine, culture and governor bonuses that make them tougher, so costs and bonuses don't change and no save conversion is needed. (Done this way in PR 69.)
2. SOLDIER_BASE_STATS by type, as [Strength, Speed, Skill, Defense]: swordsmen 5,4,5,5; spearmen 4,4,4,6; archers 3,4,6,3; cavalry 6,8,4,5; battle mages 2,4,8,2; axemen 6,4,4,4; macemen 6,3,4,5. Ticket 6 tunes them.
3. Levels: soldierLevel(xp) on the same kind of experience curve lords use, up to level 10. Each level adds 1 to the two main stats of the type (SOLDIER_GROWTH). soldierStats(type, xp, armor) = base + growth x (level - 1), plus armor on Defense (soldierArmor(owner) returns 0 until ticket 3). Keep r.xp as today; level and stats are worked out from type and XP, not saved.
4. Grid battles, runBattleSim and auto-resolve use each soldier's stats through the rules lords already use (statCombatValues and statCombatRules): Strength raises damage, Skill raises accuracy and ranged damage, Speed raises movement and initiative, Defense cuts damage taken. Levels replace the old veterancy bonus, so experience isn't counted twice.
5. The battle result says when a soldier levels up, for example "A swordsman reached level 3".
6. Check 'soldier stats': base stats per type; experience gives the right level; stats grow with level; a level 5 swordsman beats a level 1 swordsman in most of 20 seeded grid duels; every old-save fixture loads with as many soldiers as it had regiments; 20 seasons as Metal keep income and upkeep within 2% of before.
DONE WHEN:
- The check and every existing check pass.
```

### Ticket 3 · The armory raises soldiers' Defense (ChatGPT, medium)

```text
TICKET 3 of 30: The armory raises soldiers' Defense (medium). Needs ticket 2 merged.
BRANCH: rt-03-armory.
DO:
1. ARMORY_DEFENSE = [0,1,2,3,4,5,6] by Armory level (building index 4, p.b[4]). The best Armory your house owns sets the armor of all your soldiers, so an upgrade helps everyone at once. Rival houses get the same from their own armories.
2. Fill soldierArmor(owner) (ticket 2 left it returning 0) and use it in battle: veteranArmor(xp, type) is called from damage() for the defender, so pass the defender's house armor through to soldierArmorFactor(type, xp, armor), and show it in soldierStatText. The Grand Arsenal keeps its effect.
3. The Armory's description says it also raises soldiers' Defense, and the soldier card shows it, for example "Defense 7 (armor +2, Armory II)".
4. Check 'soldier armor': upgrading an Armory from II to III raises every soldier's Defense by 1 the same season, and a rival house's soldiers use its own armory.
DONE WHEN:
- The check passes.
```

### Ticket 4 · Army limits by rank and Leadership (ChatGPT, medium)

```text
TICKET 4 of 30: Army limits by rank and Leadership (medium). Needs ticket 3 merged.
BRANCH: rt-04-limits.
DO:
1. armyLimit replaces lordRegimentCap: the house's great lord (the ruling lord) leads 5 soldiers, the second in command 4, and every other lord 3, plus 1 for every 2 Leadership, never more than 20. Officers keep 1, 2 and 3 by rank.
2. Second in command: a "Make second in command" button on a lord's page. One lord holds it at a time, and the player can change it between seasons. Rival houses give it to their strongest other lord.
3. Leadership troop-type slots (commandSlots) and combined-arms bonuses stay as they are.
4. An army over its new limit after loading an old save keeps its soldiers but can't take more until it is under the limit; a notice explains this once.
5. Check 'army limits': a plain lord with Leadership 4 leads 5 and not 6; a second in command with Leadership 0 leads 4; the great lord with Leadership 40 leads 20, not 25; changing the second in command moves the bonus.
DONE WHEN:
- The check passes.
```

### Ticket 5 · Recruiting and soldier screens (ChatGPT, medium)

```text
TICKET 5 of 30: Recruiting and soldier screens (medium). Needs ticket 4 merged.
BRANCH: rt-05-screens.
DO:
1. The recruit screen recruits single soldiers, with buttons for 1, 2 and 3, at today's regiment price and time each. Building requirements stay as today.
2. A soldier card shows his type, level, experience to the next level, Strength, Speed, Skill and Defense (with armor), and health.
3. The army card (campaignRegimentCard) lists its soldiers by card, with "3 / 5 soldiers" against the limit.
4. Player text says soldier instead of regiment everywhere.
5. Check 'soldier screens': recruiting 1 swordsman costs today's regiment price and adds one soldier; his card shows level 1 and his stats; no player-facing text says regiment.
DONE WHEN:
- The check passes.
```

### Ticket 6 · AI, garrisons and the economy at the new sizes (Claude, medium)

```text
TICKET 6 of 30: AI, garrisons and the economy at the new sizes (medium). Needs ticket 5 merged.
BRANCH: rt-06-economy.
DO:
1. AI lords obey the new limits and recruit to fill them; AI strength and thresholds work at the new sizes.
2. Garrisons, brigand bands and mercenary companies are sized so a field battle rarely goes above about 20 against 20.
3. Tune SOLDIER_BASE_STATS and SOLDIER_GROWTH so every troop type has a job and levels matter without one veteran beating five recruits.
4. Gold, food and army strength over 60 seasons stay inside today's bands; the long AI campaign check passes.
5. Check 'soldier economy': across a seeded 60-season Hard campaign no field battle has more than 25 on a side, and the gold economy check passes.
DONE WHEN:
- Every check passes.
```

### Ticket 7 · Soldiers on an open field (Claude, large)

```text
TICKET 7 of 30: Soldiers on an open field (large). Needs ticket 2 merged. No visible change.
BRANCH: rt-07-world.
DO:
1. rtWorldFrom(t) builds t.rt from a battle at the end of deployment, on a field 100 by 75 metres. Every soldier becomes one unit with his own id, type, level, stats, hp, maxHp and xp. Each lord becomes one hero unit with his own stats.
2. Units stand where they were deployed, mapped to metres (tile x 10 by 9.4 metres), with a small seeded jitter, facing the enemy. Radius: infantry 0.8 m, cavalry 1.3 m, heroes 1 m.
3. rtSoldiersBack(w) writes each soldier's health and experience back to his saved self, removes the dead, and marks the routed.
4. RT_STATS by type, scaled by each unit's Speed: walk speed in metres a second (cavalry fastest), turn rate, sight (30 m), attack range (melee = touching, archers 30 m, mages 20 m) and attack interval.
5. rtStep(w) counts down cooldowns and moves units by their velocity, nothing else yet. rtRun(w, maxTicks).
6. t.rt is saved with the game and reloads to the same tick.
7. rtPreview(t), used by tests and tickets 11 to 14 only, builds the world from a battle in deployment without starting it.
8. Check 'real-time world': one unit per soldier and lord; world and back leaves every soldier unchanged; 600 ticks of rtRun give the same world twice.
DONE WHEN:
- The check passes, with the setting off nothing changes, and rtStep reads nothing outside w.
```

### Ticket 8 · Walking and surrounding (Claude, medium)

```text
TICKET 8 of 30: Walking and surrounding (medium). Needs ticket 7 merged.
BRANCH: rt-08-walking.
DO:
1. rtOrder(w, unitIds, order) for move, attack (targetId) and hold. A move for several units keeps the selection's shape around the target point.
2. Steering: units turn at their turn rate, speed up and slow down smoothly, keep apart from neighbours and slide around friends instead of stopping dead.
3. Surrounding: units sent at one enemy spread to free places around him instead of queueing. When there's no free place left, they take the nearest enemy next to him.
4. Obstacles and zones: units walk around trees, bushes and rocks; forest and mud slow them (forest x0.6, mud x0.7, road x1.15); rivers can be crossed only at fords. Paths are a straight line when clear, otherwise a few waypoints, with no tile grid.
5. Check 'real-time walking': 20 units ordered across a field with a wood all arrive within 2 m of their places and never overlap by more than 0.3 m; 6 soldiers sent at one enemy end up around him on at least three sides.
DONE WHEN:
- The check passes and two runs with the same seed match exactly.
```

### Ticket 9 · Fighting with soldier stats (Claude, large)

```text
TICKET 9 of 30: Fighting with soldier stats (large). Needs ticket 8 merged.
BRANCH: rt-09-fighting.
DO:
1. A unit with a target walks into range and attacks once per attack interval. Melee needs touching. Archers and mages fire a shot (w.shots) that lands after its flight time and can miss a target that moved; Skill raises the chance to hit.
2. Damage per hit uses the unit's stats (Strength for damage, Defense against it) and today's rules: weapon matchups, lord traits and lord weapons, terrain bonuses, combined-arms support (friends within 6 m instead of the next tile), screens, a charge bonus for cavalry that ran at least 15 m before contact, and flank or rear by the angle between the attacker and the target's facing (rear over 120 degrees, flank 60 to 120).
3. Soldiers earn experience for hits and kills during the battle, and a level-up shows as an event.
4. Morale: each unit's resolve drops when friends nearby fall and when it is flanked, and rises near its lord. A broken unit runs for its own edge and leaves the field; it can rally if nobody chases it.
5. A soldier at 0 health dies and his body stays on the field. A lord at 0 is wounded and out, as today.
6. The battle ends when one side has nobody left on the field or a side retreats. rtOutcome(w) returns the winner. A 10 against 10 battle lasts about 45 to 120 seconds at 1x.
7. Every number above lives in one table, RT_TUNING, for ticket 28.
8. Check 'real-time fighting': in twenty seeded pairs of armies the stronger army wins about as often as runBattleSim does on the grid (within 3 battles in 20); 4 spearmen beat 3 knights head on; 3 knights beat 4 archers; a level 5 soldier beats a level 1 soldier of the same type in most duels.
DONE WHEN:
- The check passes.
```

### Ticket 10 · Armies that think (Claude, large)

```text
TICKET 10 of 30: Armies that think (large). Needs ticket 9 merged.
BRANCH: rt-10-ai.
DO:
1. A soldier with no order attacks the nearest enemy he can see, as in Age of Empires. Archers keep their distance and step back from melee when they can.
2. Enemy army: tacticalTeamPlan's roles (assault, guard, screen, escort, reserve, command) become real-time goals for each enemy unit, refreshed every 2 seconds: assault picks a target with tacticalTeamTargetScore, guards stay near what they guard, reserves wait for their round (round x 8 seconds) or a trigger, and cavalry go for archers and flanks.
3. Player's army: at the start each soldier follows his battle plan job (the chosen plan and bpDefaultJob) until the player orders him. Ordered soldiers follow the order, then go back to fighting whatever is near.
4. The battle plans sanity rules keep working: archers don't walk into melee, weak soldiers don't charge alone, guards don't wander.
5. Check 'real-time AI': fifty seeded battles with no player orders all end within 240 simulated seconds, and no unit stands still for more than 30 seconds while an enemy is in sight.
DONE WHEN:
- The check passes and the battle plans enemy record check still passes on the grid.
```

### Ticket 11 · The tilted overhead battlefield (ChatGPT, large)

```text
TICKET 11 of 30: The tilted overhead battlefield (large). Needs tickets 5 and 7 merged.
BRANCH: rt-11-field.
DO:
1. When a real-time world is shown (rtPreview for now, a live battle from ticket 15), the tactical dialog hides #battleGrid and shows a canvas #rtField that fills the battle viewport and is sharp on retina screens (devicePixelRatio).
2. The camera looks down at an angle, as in Age of Empires II: rtToScreen(x, y, cam) squashes depth (screen y = world y x 0.6), draws height upward, and doesn't rotate the field. Everything is drawn back to front, so nearer soldiers, trees and bushes cover what is behind them.
3. Ground: one continuous field of grass with patches of dirt and shade in the province's terrain colours (reuse the palettes in landscapeBattleArt), painted once to an offscreen canvas. Trees and bushes from w.obstacles are drawn as standing sprites in the back-to-front order. No grid lines and no tile edges.
4. Units for now: today's sprite for the type and house (battleSprite, heroBattleSprite, officer art), scaled so a soldier stands about 1.8 m tall, with a soft shadow at his feet and a small health bar. Ticket 12 replaces the sprites.
5. A draw loop on requestAnimationFrame runs rtStep at 10 ticks a second times w.speed and draws positions blended between the last two ticks, so movement is smooth at 60 frames a second. The loop stops when the dialog closes or the battle ends.
6. Check 'real-time drawing': open a battle with rtPreview; the canvas shows, the grid is hidden, a screenshot is saved to tests/out/rt-field.png, 50 units draw at more than 55 frames a second in the check's timing run, and no errors are logged.
DONE WHEN:
- The check passes, and with the setting off the grid looks exactly as before.
```

### Ticket 12 · Detailed soldier sprites that face and step (ChatGPT, large)

```text
TICKET 12 of 30: Detailed soldier sprites that face and step (large). Needs ticket 11 merged.
BRANCH: rt-12-sprites.
DO:
1. With at most about 40 men on the field, soldiers can be drawn large and detailed. At battle start, build sprite frames once for each troop type and house from today's figure painters (premiumBattleFigure, regimentSprite), drawn at twice their screen size for retina and cached in an atlas canvas. Armor from the armory shows: plainer kit at armor 0, more plate at higher armor.
2. Four facings: right, left (mirrored), toward the camera and away from it. Add front and back poses to the painter for the last two.
3. Frames for each facing: standing, walking (4), attacking (3), falling (3) and dead (1). Horses' legs move when cavalry walk.
4. Each unit is drawn with the frame for its state and the facing nearest its face angle; a small level badge shows on selected soldiers.
5. Lords keep their own art (heroBattleSprite and the officer and rival lord art), drawn larger than soldiers, with a walking bob.
6. Check 'real-time sprites': the atlas builds for every troop type and every playable house in under 1.5 seconds, and a screenshot is saved to tests/out/rt-sprites.png.
DONE WHEN:
- The check passes and the drawing check from ticket 11 still holds 55 frames a second with 50 units.
```

### Ticket 13 · Camera (ChatGPT, medium)

```text
TICKET 13 of 30: Camera (medium). Needs ticket 11 merged.
BRANCH: rt-13-camera.
DO:
1. One-finger drag on empty ground pans. Two-finger pinch zooms from 0.6x to 3x. The mouse wheel zooms on a computer. The view can't leave the field.
2. Buttons: Fit (shows the whole field) and Follow lord (keeps the lord in view until you pan).
3. The battle opens zoomed so your army fills a phone screen, in portrait and in landscape.
4. A small minimap in a corner shows both armies as dots and the view as a box. Tapping it moves the view.
5. Check 'real-time camera': a simulated pinch and drag change zoom and position within the limits, and Fit shows every unit.
DONE WHEN:
- The check passes, and dragging to pan never selects or commands anyone.
```

### Ticket 14 · Select soldiers, tap to attack (ChatGPT, large)

```text
TICKET 14 of 30: Select soldiers, tap to attack (large). Needs tickets 8 and 13 merged.
BRANCH: rt-14-commands.
DO:
1. Tap one of your soldiers and just he is selected, outlined in your house colour as in Age of Empires. Double-tap selects every soldier of his type in view. Tap your lord and only he is selected.
2. Box select: on a phone, press the Box button and drag; on a computer, drag on empty ground. Every one of your soldiers and lords inside the box is selected.
3. With a selection: tap an enemy to attack him (a red flash on him; the selection goes for him and surrounds him). Tap open ground to move there (a flag marker). A Hold button stops them and holds. A tap snaps to the nearest unit within 24 screen points.
4. Buttons: Select all, Select type (cycles infantry, archers, cavalry, mages) and Deselect.
5. Pause, 1x and 2x speed buttons (keep the choice with bpStoredSpeed). Orders given while paused show as markers and start when play resumes.
6. Check 'real-time commands': tapping a soldier's screen position selects only him; tapping an enemy makes him target that enemy within 50 ticks; a box selects every soldier inside it; pause, move order, resume, and they move there.
DONE WHEN:
- The check passes.
```

### Ticket 15 · A real battle from start to finish, the first playable version (Claude, large)

```text
TICKET 15 of 30: A real battle from start to finish (large). First playable version.
BRANCH: rt-15-battle.
DO:
1. Begin battle on a real-time field battle builds the world (rtWorldFrom) and starts the live battle. Deployment stays as today until ticket 25.
2. When the battle ends, rtSoldiersBack writes every soldier's health and experience back, removes the dead, and finishTactical runs, so armies, levels, gold, bounties and the recap work as today. Retreat works during the battle.
3. Saving and reloading during a battle continues the same battle, paused.
4. Sieges, raids and special battles still use the grid even with the setting on, until tickets 23 and 24.
5. Events older than 30 seconds are trimmed, apart from what the recap needs.
6. Check 'real-time battle flow': with the setting on, a field battle starts, plays to the end with the AI and one player attack order, pays out with each surviving soldier's health and experience saved, and a reload during the battle resumes at the same tick.
DONE WHEN:
- The check passes, and a field battle can be played on an iPhone-sized screen from start to finish.
```

### Ticket 16 · Swings, hits, falls and bodies (ChatGPT, medium)

```text
TICKET 16 of 30: Swings, hits, falls and bodies (medium). Needs tickets 9 and 12 merged.
BRANCH: rt-16-motion.
DO:
1. A lunge toward the target when a melee hit lands, a white flash on the unit that is hit, and the falling frames when he dies.
2. Bodies stay on the ground where soldiers fell, drawn under the living.
3. Cavalry raise puffs of dust behind them when they run.
4. A small splash of blood on hits, with a "Blood" switch in the battle View menu to turn it off.
5. A short "Level up" flash over a soldier who levels up in battle.
6. Drawing code only, driven by the world's state and events. Check 'real-time motion': a screenshot in the middle of a fight saved to tests/out/rt-fight.png and no errors.
DONE WHEN:
- The check passes.
```

### Ticket 17 · Arrows, bolts and stones in flight (ChatGPT, medium)

```text
TICKET 17 of 30: Arrows, bolts and stones in flight (medium). Needs tickets 9 and 11 merged.
BRANCH: rt-17-shots.
DO:
1. Arrows from w.shots fly in an arc with a small shadow on the ground, and stick in the ground where they miss.
2. Mage bolts glow and burst on impact.
3. Catapult stones (kind 'stone', from ticket 18) arc high and throw up a burst of dirt where they land; scorpion bolts fly flat and fast.
4. Drawing code only. Check 'real-time shots': a screenshot of archers firing saved to tests/out/rt-volley.png and no errors.
DONE WHEN:
- The check passes.
```

### Ticket 18 · Siege engines as units (Claude, large)

```text
TICKET 18 of 30: Siege engines as units (large). Needs ticket 15 merged.
BRANCH: rt-18-engines.
DO:
1. When a battle has siege engines (t.engines, from the army's siege), they enter the field as engine units: catapults and rams, half each, rounding toward rams. Engines move and turn slowly and are weak in melee, so soldiers can attack and wreck them.
2. Catapult: throws a stone up to 50 m, not closer than 12 m, hitting enemies within 3 m of where it lands. Ram: only attacks gates and walls, and takes little damage from arrows. Scorpion (for ticket 23): a bolt up to 40 m that hits every enemy in a short line.
3. Engines are drawn from painted sprites in the same back-to-front order as soldiers, with a firing motion.
4. Selecting and ordering work for engines as for soldiers.
5. Check 'real-time engines': a catapult hits two soldiers standing together, never fires inside 12 m, and a ram ignores soldiers and goes for a gate.
DONE WHEN:
- The check passes.
```

### Ticket 19 · Sound and the army bar (ChatGPT, medium)

```text
TICKET 19 of 30: Sound and the army bar (medium). Needs ticket 15 merged.
BRANCH: rt-19-bar.
DO:
1. Clash, arrow and horn sounds from the world's events through playWarSound, with at most a few at once.
2. A bar with a small card for each of your soldiers and lords: type, level and health. Tap a card to select him; double-tap to centre the view on him. This is the easy way to select on a phone.
3. A strength bar for each side (bpSideStrength).
4. The battle plans key-moment banners (bpMoment) show as short notices at the top and don't pause the battle unless the pause setting says so.
5. Check 'real-time bar': the bar lists every living soldier and lord, and tapping a card selects him.
DONE WHEN:
- The check passes.
```

### Ticket 20 · Terrain you can see and use (ChatGPT, large)

```text
TICKET 20 of 30: Terrain you can see and use (large). Needs tickets 8 and 11 merged.
BRANCH: rt-20-terrain.
DO:
1. Build w.obstacles and w.zones from the province's terrain and the battle layout: woods (trees and bushes as obstacles inside a forest zone), hills, a river with one or two fords, roads and rocks. Mountain fields have more rocks; forest provinces more woods.
2. What you see must match what units walk around. Use ticket 20b's painting for everything you add (ground, woods, rocks, water): add layout and rules, no new art of your own. Ticket 20b already builds the woods, hills, river (shallow water for now) and props from the grid's map as scenery in `w.decor`; make the trees, rocks and buildings that should block into `w.obstacles`, and make deep river tiles blocking except at fords, only together with AI routing that passes the 'real-time AI' check (20b found that solid trees and a blocking river leave soldiers stuck and battles unfinished).
3. Rules, kept in RT_TUNING: archers on a hill get +20% range and damage; units in a wood take 30% less arrow damage; a ford halves speed.
4. Check 'real-time terrain': for every province terrain type, a march order across the field arrives (rtRun), and a screenshot per terrain type is saved in tests/out/.
DONE WHEN:
- The check passes.
```

### Ticket 20b · Battlefield art like Age of Empires II (Claude, large)

Added Dec 23 at Mark's request ("What about what the maps look like ... Battlefields"; "Yes, plan it"). Ticket 20 keeps the layout and the terrain rules; this ticket owns how the battlefield looks.

```text
TICKET 20b of 30: Battlefield art like Age of Empires II (large). Needs tickets 11, 16 and 18 merged. Claude's.
BRANCH: rt-20b-art.
DO (in this order; each part can merge on its own):
1. Ground: rtGroundCanvas paints the field in layers: a base of grass with darker and lighter patches, worn dirt paths and edges where grass meets dirt or sand. Each province terrain has its own palette: plains (green), steppe (dry gold-green), forest floor (dark green with leaf litter), mountain (rocky grey-brown with scree), snow (white-blue with grass showing through). No grid lines, no tile edges, no repeating stamp visible at the default zoom.
2. Woods and props: woods are dense clusters of three or four tree kinds (oak, pine, birch, dead tree) at mixed sizes; a tree or bush in front of a soldier turns see-through so he stays visible. Scattered rocks, bushes, flowers and fallen logs. Trees, rocks and logs are obstacles units walk around; flowers and grass tufts are paint only.
3. Places: the battle's place sets its props. An outlaw camp has tents, a campfire with smoke and a wooden palisade with a gap; farmland has crop fields, fences and haystacks; a village has huts and a well. Props are obstacles where they would block a person.
4. Depth: soft shadows all falling the same way, shading on hills, a slightly darker far edge, and water with moving ripples and shorelines.
5. Everything is painted once to offscreen canvases (moving water and smoke are drawn per frame), so 50 units still draw at more than 55 frames a second.
6. Check 'real-time battlefield art': for each province terrain and for an outlaw camp, farmland and a village, a screenshot is saved to tests/out/rt-art-*.png; the ground colours differ by terrain; an outlaw camp has tents and a palisade; a soldier standing behind a tree is still visible; drawing leaves the world unchanged; the frame-rate check still passes.
DONE WHEN:
- The check passes, and the battlefield in the screenshots reads as painted ground with woods and props, not a flat field.
```

### Ticket 21 · Lord abilities (Claude, medium)

```text
TICKET 21 of 30: Lord abilities (medium). Needs ticket 15 merged.
BRANCH: rt-21-abilities.
DO:
1. The battle plans lord orders become four abilities on round buttons, each with a cooldown: Rally (fleeing soldiers near the lord come back and gain resolve), Charge (the selected soldiers run at their target with the charge bonus), Hold fast (the selected soldiers take less damage and stay put for 15 seconds) and Sound the retreat (the whole army leaves, with the same result as Retreat).
2. Higher Leadership shortens the cooldowns (bpLordLeadership).
3. Lord trait moments (bpScanTraits) fire on real-time events.
4. Check 'real-time abilities': each ability's effect and cooldown, and Leadership 1 against 5 changes the cooldown.
DONE WHEN:
- The check passes.
```

### Ticket 22 · Formations and stances (ChatGPT, medium)

```text
TICKET 22 of 30: Formations and stances (medium). Needs tickets 10 and 14 merged.
BRANCH: rt-22-stances.
DO:
1. Stance buttons for the selection, as in Age of Empires: Aggressive (chases anything in sight), Defensive (fights near where it stands, the default) and Stand ground (never moves; archers keep shooting).
2. Formation buttons for a selection: Line, Box and Staggered (spread out against arrows and stones). A group move keeps the formation.
3. Today's formations (line, column, shield) keep their effects.
4. Check 'real-time stances': soldiers on Stand ground don't move when melee attacks them, and a selection in Line moved across the field arrives in a line.
DONE WHEN:
- The check passes.
```

### Ticket 23 · Sieges in real time (Claude, large)

```text
TICKET 23 of 30: Sieges in real time (large). Needs tickets 18 and 20 merged.
BRANCH: rt-23-sieges.
DO:
1. Castle walls become long obstacles, with the gates (t.gates health) as gate obstacles. Towers shoot, using towerBattleRound's damage per second; scorpions on towers where the castle level allows.
2. Rams, macemen and catapults batter gates and walls (today's bonuses). A fallen gate opens. Defenders behind walls get today's wall bonus.
3. Siege battles move to real time when the setting is on.
4. Check 'real-time siege': attackers with engines breach a gate and the battle ends; without engines and with few macemen, the defenders hold.
DONE WHEN:
- The check passes.
```

### Ticket 24 · Raids, missions and special battles (ChatGPT, medium)

```text
TICKET 24 of 30: Raids, missions and special battles (medium). Needs ticket 23 merged.
BRANCH: rt-24-special.
DO:
1. Move raids (raidPlan), supply missions (t.mission kind 'supply'), brigand warlords, bounty fights and lord challenges to real time, each with the same win condition and rewards as on the grid. Read how each one is set up today first.
2. Check 'real-time special battles': each kind starts and ends in real time with the setting on, and pays the same as on the grid in a seeded run.
DONE WHEN:
- The check passes.
```

### Ticket 25 · Deployment and the plan without a grid (ChatGPT, medium)

```text
TICKET 25 of 30: Deployment and the plan without a grid (medium). Needs ticket 15 merged.
BRANCH: rt-25-deploy.
DO:
1. In a real-time battle, deployment uses the same canvas: drag a soldier, or a box-selected group, anywhere inside your deployment zone (a shaded band), pick a battle plan and jobs as today (bpRenderPlanPanel), and press Begin.
2. Job targets point at places and enemies, not tiles. The steward's plan button still fills everything in.
3. Check 'real-time deployment': dragging moves soldiers inside the zone and never outside, and Begin starts the battle from those positions.
DONE WHEN:
- The check passes.
```

### Ticket 26 · Auto-resolve on the real-time engine (Claude, medium)

```text
TICKET 26 of 30: Auto-resolve on the real-time engine (medium). Needs ticket 15 merged.
BRANCH: rt-26-auto.
DO:
1. runBattleSim and every auto-resolve path use rtRun with the steward's plan whenever the battle would be real time, so auto-resolve and a battle you watch follow the same rules and the same soldiers die or level up.
2. A 20 against 20 battle resolves in under 200 ms on the check's slow run. (Built Dec 24 as v0.106.28: 200 ms isn't reachable while every tick is played with the enemy's full plan; it takes about 450 ms on the check's run, and auto-resolve allows 3 seconds for a real-time battle before the old formula decides it.)
3. Check 'real-time auto-resolve': the result matches the same seeded battle played live with no orders.
DONE WHEN:
- The check passes.
```

### Ticket 27 · Master Orrin's lessons for real time (ChatGPT, medium)

```text
TICKET 27 of 30: Master Orrin's lessons for real time (medium). Needs tickets 21 and 25 merged.
BRANCH: rt-27-lessons.
DO:
1. Rewrite the battle lessons (bpTutorialBattle and its steps) for single soldiers and real time: recruit a soldier, read his stats, select one soldier, box-select a group, attack an enemy, pause and give orders, use a lord ability, use terrain.
2. The lesson pointer points at a soldier's position on the canvas.
3. Check 'real-time lessons': the tutorial runs through every lesson.
DONE WHEN:
- The check passes.
```

### Ticket 28 · Battle balance (Claude, large)

```text
TICKET 28 of 30: Battle balance (large). Needs tickets 24 and 26 merged.
BRANCH: rt-28-balance.
DO:
1. Tune RT_TUNING, soldier stats and growth so a 10 against 10 battle lasts about 45 to 120 seconds at 1x, the stronger army wins about as often as before, every troop type has a job, levels and armor matter, and AI campaigns stay inside the long AI campaign check.
2. Speed: 50 units with effects on stay above 55 frames a second in a run with the CPU slowed 4x.
3. Checks 'real-time balance' (100 seeded battles) and 'real-time speed'.
DONE WHEN:
- Both checks pass.
```

### Ticket 29 · Cleanup: starting armies and old code (ChatGPT, medium)

```text
TICKET 29 of 30: Cleanup (medium). Needs ticket 6 merged; it can run any time after that.
BRANCH: rt-29-cleanup.
DO:
1. Starting armies are built directly as soldiers within the new limits, with levels and stats.
2. Remove the old soldier-count helpers and old-save code that battle plans left behind and nothing calls any more; ticket 2's converter is the one place old saves are upgraded.
3. Every old-save fixture must still load and play.
4. Check: the existing old-save checks pass, and a grep in the check finds no callers of the removed helpers.
DONE WHEN:
- Every check passes.
```

### Ticket 30 · Real time becomes the default (Claude, small)

```text
TICKET 30 of 30: Real time becomes the default (small). Needs every other ticket merged.
BRANCH: rt-30-default.
DO:
1. The Real-time battles setting is on by default for new and loaded games. A "Classic grid battles" choice stays in the map options for one release. Grid battles already in progress finish on the grid.
2. README and backlog row 18 say Implemented.
3. Then one pull request from real-time into main, which waits for Mark's word.
DONE WHEN:
- Every check passes with real time on by default.
```

## Risks

The biggest risk is balance: with 3 to 20 soldiers a side, every soldier’s stats, level and armor matter a lot, so tickets 6 and 28 tune them against seeded battles and 60-season campaigns, and real-time battles stay off by default until ticket 30.

| Risk | What we do about it |
| --- | --- |
| One strong veteran or one stat type dominates small battles | Tickets 6 and 28 tune stats, growth and armor so a veteran is worth more than a recruit but not five of them. |
| The economy drifts with smaller armies | A soldier costs, eats and is paid what a regiment did, and tickets 2 and 6 check gold, food and strength over 60 seasons. |
| Old saves have armies over the new limits | They keep their soldiers but can’t add more until under the limit, with a one-time notice (ticket 4). |
| Our soldier art only faces sideways | Ticket 12 adds front and back poses and walking, fighting and falling frames from today’s figure painters, drawn large. They will look simpler than Age of Empires II’s hand-drawn soldiers. |
| Small soldiers are hard to tap on an iPhone | With about 40 on a field they can be drawn bigger; taps snap to the nearest unit within 24 points, plus the Box button, Select all, Select type, the army bar, and pause. |
| Battles play differently every time, which breaks tests and auto-resolve | The engine runs on a fixed clock with its own seeded dice, so the same seed and orders always give the same battle. |
| ChatGPT and I edit the same index.html at the same time | One shared world shape fixed in the rules, separate new functions per ticket, and each ticket waits for the ones it needs. |
| Sieges and special battles are the most work | They stay on the grid until tickets 23 and 24, so the first playable battle doesn’t wait for them. |

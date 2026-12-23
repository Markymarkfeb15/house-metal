# house-metal

The game is `index.html`. Its pictures are separate `.webp` files in `assets/art/`, named after their contents; add new art there rather than embedding it in the page.

## Battle plans and regiments

Every regiment is a persistent fighter with its own type, current/max health and experience. Regiments keep their identity when assigned, transferred or healed; a destroyed regiment is removed. Older saves migrate to the regiment-only roster, including battles already in progress.

For a new battle, the steward suggests a plan. Pick another plan if you wish, select individual regiments to assign their jobs, targets and fallback rules, and begin. Your army fights the plan automatically; watch at 1×, 2× or 4×, pause on key moments, or give a limited number of lord orders. Skip to end plays the same simulation faster; Take direct command is still available. The recap shows the turning point, every regiment’s result, health lost and dealt, and orders used. Master Orrin teaches this flow through six battle lessons.

## Safety check

`tests/check.mjs` plays the game in a headless browser and checks the things that have broken before:

- version numbers match, and no plain browser pop-ups are used
- every picture file the game names in `assets/art/` exists, none is unused, and no large picture is embedded in `index.html` again
- the game loads with no errors and asks for no missing file
- a new campaign starts correctly for every playable house
- several seasons run cleanly as Metal and as Shade, with AI officers inside their limits
- a battle: deployment, weapon cards, group selection, enemy turn and withdrawing
- battle plans: new battles have plan and fighter version flags, while an in-progress old battle keeps its plan/manual controls and migrates to fighter health
- real-time setup: the new map setting defaults off, versions only new battles when enabled, and the world RNG is seeded and repeatable; all battles still use the grid
- soldier stats: every regiment is one soldier with Strength, Speed, Skill and Defense by type and a level from his experience; levels replace the old veteran bonus in battle damage, a level 5 swordsman out-hits, out-lasts and out-duels a level 1, and the battle result names soldiers who level up
- soldier armor: the highest completed Armory supplies every soldier of its own house immediately, affects battle damage and appears in the soldier card; Grand Arsenal still stacks.
- soldier economy: a level 10 swordsman beats one recruit and loses to five; at most 25 a side take the field however many come; over a seeded 60-season Hard campaign every rival army stays within its lord's limit, every garrison and outlaw camp within its limit, and field-battle defenders go past 25 in under 1% of province-seasons
- real-time world: with the setting on, a battle's soldiers and lords become one unit each on a 100 by 75 metre field with their own stats and level, facing the enemy; building it twice gives the same world, 600 engine ticks repeat exactly, world and back leaves every soldier unchanged, and the world survives a reload
- real-time walking: 20 soldiers ordered across a field with a wood reach their places within 2 m without overlapping more than 0.3 m or walking through trees, a group move keeps its shape, forest, mud and road change speed, a river is crossed at the ford, 6 soldiers sent at one enemy surround him on at least three sides and extra soldiers take his neighbours, hold stops a walker, and two runs with the same seed match exactly
- real-time fighting: in twenty seeded pairs the stronger army wins about as often in real time as on the grid (within 3), 4 spearmen beat 3 knights, 3 knights beat 4 archers, a level 5 swordsman beats a level 1 in most duels, 10 against 10 lasts 45 to 120 seconds, flank, rear and charge follow angle and run distance, a soldier breaks and runs when his friend falls, and the same battle played twice matches exactly
- real-time AI: fifty seeded battles with no player orders all end within 240 seconds with nobody idle for 30 seconds while an enemy is in sight and no archer walking in to melee; enemy units take roles from the team plan and the player's from their plan jobs; a player's order is kept until done; a guard keeps his ground; a badly hurt soldier alone does not charge
- real-time drawing: with the setting off the grid shows as before; with a real-time world the canvas replaces the grid at the screen's pixel ratio, the camera squashes depth and draws height upward, the draw loop moves the battle on, a screenshot is saved to tests/out/rt-field.png, and 50 units draw at more than 55 frames a second
- real-time battle flow: with the setting on, every battle except a raid or a walled castle plays real-time (objectives such as relief or capture are won by beating the army until they return in ticket 24); a battle shows the grid while you deploy, then Begin battle starts the live battle (the grid's end-turn button and plan loop step aside); a player attack order takes; a reload mid-battle resumes the same battle at the same tick, paused; played to the end with the AI, every surviving soldier comes back to the army with his health and experience, the fallen are removed and a victory pays out; retreating mid-battle keeps the wounds taken
- real-time sprites: once today's troop art loads, sprite atlases for all 7 troop types of every playable house build in under 1.5 seconds; every frame of every facing is drawn; soldiers step, strike and lie dead, look different from the side, the front and the back, and show their armor; the frame follows the soldier's state and the facing follows the way he faces; screenshot tests/out/rt-sprites.png
- real-time motion: landed melee attacks lunge, hits flash white, fallen soldiers stay below the living, running cavalry raise dust, Blood can be switched off in View, and level-ups flash; drawing leaves the battle world unchanged; screenshot `tests/out/rt-fight.png`.
- real-time camera: the battle opens on your whole army in portrait and landscape; a one-finger drag pans and never taps; a pinch and the wheel zoom between 0.6x and 3x of the opening view; the view never leaves the field; Fit shows every unit; Follow lord keeps him in view until you pan; tapping the minimap moves the view
- real-time commands: tapping near a soldier selects him alone; tapping an enemy orders the selection to attack him with a red marker; tapping ground moves them, and while paused the flag waits; Select all, Select type, Deselect and Hold work; a double-tap selects every soldier of that type on screen; Box and a mouse drag on empty ground box-select without panning, and a right-drag pans; Pause, 1x and 2x control the battle and 2x is remembered; an ordered soldier goes for his target
- army limits: great lord, second in command and other lords lead 5/4/3 plus Leadership up to 20; changing the appointment moves the bonus, rival rank is automatic, and over-limit saved rosters are retained.
- soldier screens: the recruit row offers 1, 2 or 3 soldiers at today's price and training time each, never more than the free training slots; a soldier's card shows his type, level, experience to the next level, Strength, Speed, Skill and Defense with armor, and health; the army card counts soldiers against the limit; no player-facing text says regiment
- regiment battles: deployed persistent regiment IDs and health survive withdrawal (including routed fighters); destroyed regiments are removed, temporary combined fighters split back into their originals, converted pre-fighter battles still finish, and ten paired seeded field battles keep the average loss-share difference below ten percentage points per side (isolating the ticket 3 combat rules)
- single-fighter combat rules: wounded persistent regiment attack, independent veterancy, health-weighted attack and threat estimates; twenty paired seeded battles using the real turns check battle length and reduced stronger-army advantage
- regiments add up: helper operations, 20 seasons of armies and garrisons, unique IDs, old save conversion and a save/reload round trip keep regiments and health intact without saved parallel headcounts
- regiment-only save schema 2: import all five old fixtures and play a season; migrate an in-progress battle to fighter health, preserving the round, positions and damage, finish it and reload; verify that existing regiment IDs and marching transfers survive migration with stale legacy fields removed; run 20 seasons without tracking parallel headcounts
- regiment-first campaign screens: army, province, recruit, garrison, assignment, transfer and officer panels show real regiment IDs, health bars, health totals, ranks and recruitment HP/prices; soldier wording is rejected in the army, province and recruit panels; eight 430×900 screenshots in tests/out. Orrin follows the same campaign lesson controls and pointers.
- battle plan data: every new battle gets the steward's plan, which picks the right plan for defensive, field, castle, cavalry and hold battles; broken plans are repaired; the plan survives a reload during deployment
- battle plan screen: during deployment you can pick each plan, give a regiment a ground target or another regiment to guard, see the arrows on the map, reset to the steward's plan, and find it all again after a reload; old battles show none of it
- enemy AI unchanged: twelve set battles replay the enemy's moves, strikes and positions exactly as recorded in tests/fixtures/battle-ai-baseline.json, and the planner can plan for the player's side without seeing brigands hidden in a forest
- battle plan roles: a 'take' job becomes the planner's assault on that square, a reserve waits in place until its round and then takes its plan's job, fallback rules pull a regiment back (once in the log) and 'hold to the last' never does, and the lord commands
- recruiting and pay by regiment: three orders (including a Stables bonus) produce three full-health regiments, legacy queued orders still train, rival orders use the same helpers, and wounds reduce upkeep and rations in proportion to current regiment health
- lord regiment cap and whole-regiment movement: limits follow Leadership and officer rank; assignment, reserves, and queued transfers retain each regiment’s identity, health and XP.
- regiment seasonal healing: supplied friendly field and stationed regiments heal 20 HP (40 at castles), capped at max health; no healing while besieged, hostile or unsupplied; destroyed IDs stay gone, and defeated player and rival lords with no survivors get one half-health house regiment.
- army strength from regiments: 40 army-power comparisons across a seeded 20-season campaign have a mean deviation at most 1% and individual deviation at most 5% from the pooled reference; verify exact individual XP strength and most-wounded-first auto-resolve and garrison losses.
- regiment auto-resolve entry points: campaign capture creates new local defenders, and field auto-resolve preserves surviving regiment IDs while removing the weakest regiment.
- AI regiment decisions: wounded readiness, full-health recruits, whole-regiment officer transfers, and brigand camp fighters preserve persistent identities and health.
- regiment recruitment bonuses: resources, doctrine, culture, province focus, buildings, governors and territory modifiers size new regiments; live and forecast garrison refills match, and rival full orders use the same HP ceiling.
- battle health labels and forecast / battle health result report / battle health alternate result paths: 430×900 screenshots and regression checks for one figure/health bar, compact rounded HP, health forecasts and end-of-battle regiment/health totals.
- battle plans, your army acts on its own: ten set plan battles play to the end with the player's army run by its plan, never two units on a square and never a hidden brigand aimed at, castle gates battered, sanity-rule and exposed-move counts printed, and a reload in the middle of the player's phase carries on
- battle plans, watch mode: a plan battle plays itself from Begin at 4x to the battle report, Skip to end gives the same result, Take direct command brings back the manual controls, and a battle paused and reloaded opens paused and plays on
- battle plans, key moments: every banner (reserves, your lord, a broken or lost regiment, first enemy loss, objectives, the enemy commander) is raised in a set-up battle and logged once, the pause setting (all, big ones, never) is remembered, a watched battle stops on a banner and Continue plays on, Skip logs moments without banners, every text is under 70 characters, and two banners are saved as 430x900 screenshots in tests/out
- battle plans, lord's orders: a starting lord has 2 orders, Leadership 12 gives 3 and 20 gives 4, a battle with no lord has 1; Send in the reserve, Rally (after the lord has acted), Change plan (jobs set by hand stay), Charge (no fallback, everyone at the enemy commander for two rounds) and Sound the retreat (a withdrawal with no confirm) each do what they say and are logged; no orders once the budget is spent or the lord falls; orders work from a banner; the budget survives a reload; four 430x900 screenshots of a whole battle go to tests/out
- battle plans, battle recap: the turning point is the round where the share of health swung most, with its moment; a seeded plan battle skipped to the end records health each round and a result for every regiment, and opens the recap (turning point, regiments with Details, health lost and dealt, regiments lost, orders used) over the result screen, with two 430x900 screenshots in tests/out
- battle plans, fast battle simulator: runBattleSim plays five set plan battles to the same winner, round and health for every unit as Skip to end, gives the same result twice, leaves S exactly as it was, and prints its time for small, medium and large armies
- battle plans, auto-resolve uses the simulator: an assault and a field battle auto-resolved with the steward's plan end exactly as the same battle fought and skipped to the end (winner, rounds, every unit's health, the army's regiments and the province's owner), through the normal finish code, with the recap and its steward line; over the time limit the old formula decides it
- battle plan balance: 30 seeded set-ups (field battles, assaults, castle assaults and defences; even and uneven; with and without cavalry and archers) play every plan and the steward's plan through the simulator; fails if silly moves pass 2 a battle, an army with twice the strength wins under 80% of the time, one plan is best everywhere, or the best plan beats the steward in half the set-ups or fewer
- battle plans, lord trait moments: with the records that earn each trait, your lord's grudge shows its banner once and he charges the old enemy (Hold back spends an order to stop him), a rival lord's grudge sends him at Mark, your and a rival's upper hand each shake the other line once, and sworn comrades are logged once and kept close by the planner
- every research option changes the number it promises, and every building level changes something in play (including Stables and Mage tower recruit sizes and the extra Barracks training slots), and rival houses build and use them too
- no building is raised above its castle (Stables and Mage towers need a level 2 castle), and castles reach level 6
- second castles: founded at seat level 4 (another at 6), work as full castles up to the seat's level, cost 15% more, and rival houses found them too
- troop reserves keep their experience and cost half pay
- lords and officers cannot exceed their regiment caps
- gold balance: 16 seasons of economy play and of maximum recruiting keep the treasury and income in the range set by the v0.104.57 and v0.104.79 rebalances (it fails if market income, troop pay or research income drift back)
- research and castle prices: Trade guilds +10%, Royal mint +15%, castles cost 500 / 750 / 1,000 / 1,250 / 1,500 / 1,750 G
- treasury breakdown: the gold and food ledgers add up to the season's change, include mercenary pay, record spoiled food, and show in Chronicle & treasury
- granaries: food above 300 + 150 per Farm level spoils at season end; mercenaries eat double rations; a tournament costs 150 food
- late-game spending: higher-tier gear, drill grounds, Great Works (Grand Arsenal, Royal Roads), mercenary companies and the Grand Tournament charge the right gold and apply their effects
- AI spending: rival houses build markets and, alongside the conquest doctrine, save for one late-game goal at a time (Great Work, hosting a Grand Tournament, lord gear) while spending the rest on regiments; they also hire mercenaries and drill. A house due to host invites you a season ahead; your lords can enter even at war (pacts only with houses at peace)
- armies sharing a province stack into one banner when zoomed out, and the list picks the right army
- a rival house that holds 60% of the realm for two season ends is crowned, and the campaign is lost
- the rival houses spend all their gold, fight to conquer, and stop sparing weak houses or a small player (except on Easy)
- ending a season no longer waits for the landscape to be repainted
- a long AI campaign safety check plays 60 seasons and reloads the late-game save
- the AI rerolls its dice each season on Normal and Hard (reloading changes its moves) and stays predictable on Easy
- the research tree: prerequisites, two projects with Grand council, every tech's effect, and AI houses researching on their own
- Arcane studies makes your battle mages 25% stronger and faster to train, and leaves enemy mages alone
- personal lord quests: every named lord has three quests, steps wait for levels 2, 4 and 6, battles and captures count, rival lords progress from AI battles, and a finished quest shows its title and applies its boost
- lord traits: battle wounds, repeated defeats or victories against one foe, and battles beside another lord give Scarred, Old wounds, Grudge, Upper hand and Sworn comrade; each changes tactical damage and auto-resolve strength by the amount it promises, only against the right foe, for rival lords too, and shows on lord profiles and rival cards
- wizard advisor: campaign lessons complete from real actions, turning him off and on keeps campaign and battle lesson progress, and warnings appear. The first battle opens the plan lesson rather than forcing direct command.
- wizard advisor pointing walk-through: a new player finishes every campaign and six battle lessons by tapping only where Orrin points; the check requires real plan selection, a regiment job, Begin in watch mode, a speed change, an order and reading the recap.
- wizard counsel and season forecast: his forecast names exactly the provinces the AI then attacks without changing the campaign
- the campaign can be won and lost: holding 60% of the realm and the home seat for a full season crowns you once (and play continues), losing the share or the seat lapses the claim, and a house with no provinces falls and cannot end the season
- saves from older versions (in `tests/fixtures`) load with every province owner and lord intact

Run it before pushing a change:

```
npm install
npx playwright install chromium
npm run check
```

The full suite takes several minutes and ends with "All checks passed" or a list of what failed. It also runs automatically on GitHub after every push (see the Actions tab). Options: `SEASONS=20 npm run check` for longer runs, `ONLY=battle npm run check` to run matching checks only, `CHROME_PATH=/path/to/chrome` to use an installed Chrome.

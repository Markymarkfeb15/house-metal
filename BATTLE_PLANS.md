# House Metal battle plans: build plan and tickets

> **This series is finished** (all 27 tickets merged into main as v0.106.0). New work is in [REALTIME_BATTLES.md](REALTIME_BATTLES.md).

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when Mark says "do ticket N", read "### Rules for every ticket" and then "### Ticket N" in the ChatGPT tickets section of this file, and follow both exactly. Do one ticket per pull request, in order, and only the ticket you were given. This file is the plan and is kept on `main`; the work itself happens on the `battle-plans` branch.
>
> Written by Claude (project manager) and kept the same as the shared plan document. Last updated 21 Dec 2026: Mark chose the full rebuild, so soldier counts leave the code (tickets 2 to 13). Two lanes: ChatGPT does tickets 2 to 13 in order; tickets 14 to 21 are Claude's, so ChatGPT should not start them.


## Overview

Battle plans turn House Metal’s tactical battles into a plan you make and a fight you watch, and every regiment becomes one fighter with health, like your lord. It’s built as 27 small tickets in 8 stages. The first playable version is ready after ticket 21, and the full feature after ticket 27. My estimate is 10 to 14 weeks of work in total, which is my judgement and not a measurement.

**The concept, in four beats:**

1. **Plan.** On the deployment screen you place regiments as today, then pick an army plan (Hold the line, Advance in formation, Flank and concentrate, Storm charge, Screen and hold cover). You can give any regiment its own job (take that hill, guard the archers, sweep the left, wait in reserve until round 3) and a fallback rule (pull back at half strength, or hold to the last). One button fills in your steward’s plan if you don’t want to bother.
2. **Watch.** The battle plays itself at 1×, 2× or 4× speed, or you skip to the end. It pauses with a banner at key moments, such as the enemy reserve arriving or your lord being wounded.
3. **Steer.** Your lord has 2 orders per battle, more with high Leadership: send in the reserve, rally a breaking regiment, change the plan, charge, or sound the retreat.
4. **Recap.** A short screen shows the turning point, which regiments did their job, and what your plan saved you compared with the steward’s.

**What makes it work, and the ideas I’d add:**

- **The engine mostly exists.** The enemy already fights from a plan: each regiment gets a role (assault, guard, screen, escort, reserve, command) from `tacticalTeamPlan`. The work is letting that same planner drive your side from the jobs you chose.
- **Your plan must visibly matter.** Arrows and job badges stay on the map while you watch, the battle log says when a regiment carries out or abandons its job, and the recap scores each job. If you can’t see why you won, the plan feels pointless.
- **Against feeling powerless:** pause is always one tap away, banners stop the fight when something big happens, and a “Take direct command” button switches the rest of that battle back to today’s manual play. I’d keep that button at least until the feature has been played a lot.
- **Against silly AI:** the tickets add sanity rules for your side (archers don’t walk into melee, guards don’t leave their post, weak regiments don’t charge alone) and a test that counts silly moves over many seeded battles.
- **Auto-resolve becomes the same battle.** Later, auto-resolve runs the real battle instantly with the steward’s plan, so the only difference between auto-resolve and fighting is your plan. That’s what gives you a reason to plan.

**What all needs to be done:**

- Stage 0: set up the branch, version and a test for battle plans.
- Stage R: soldier counts leave the game; every army becomes a list of regiments, each one fighter with health, and old saves convert. Stage 1: the plan data and the plan screen.
- Stage 2: the planner working for your side, then driving it.
- Stage 3: watch mode with speed, skip and key-moment banners.
- Stage 4: the lord’s orders (first playable version).
- Stage 5: the recap, a fast battle simulator, and auto-resolve on top of it.
- Stage 6: balance testing, lord trait moments, and Master Orrin’s battle lessons.

The lord traits from PR 33 are included, because this work is built on that branch. Old saves keep working: when one loads, its armies are split into regiments, and a battle already in progress is converted too.

## How we work

You hand ChatGPT one ticket at a time, in order, and bring me each pull request it opens before the next ticket starts. Each ticket builds on the one before, and they all edit the same `index.html`, so running two at once would make them clash.

The same tickets are in the repo as `BATTLE_PLANS.md` on `main`, so you can tell ChatGPT “do ticket N” instead of pasting. I keep this doc and that file the same.

**Branches:**

- `lord-traits` is the PR 33 branch (lord traits, v0.104.80). Battle plans are built on it.
- `battle-plans` is the shared branch for this feature. Ticket 1 creates it from `lord-traits`.
- Each ticket works on its own branch made from the latest `battle-plans`, named like `bp-02-plan-data`, and opens a pull request into `battle-plans`, never into `main`.
- When all tickets are in, and after PR 33 has merged, one last pull request takes `battle-plans` into `main`. That one is yours to merge.

**Each round:**

1. You paste the next ticket into ChatGPT (each one stands alone and needs nothing else).
2. ChatGPT opens a pull request into `battle-plans` and replies with its link.
3. You send me the link.
4. I review it, as below, and come back with either “ready to merge” or a short fix-up ticket for ChatGPT.
5. You merge it into `battle-plans`, or tell me to, then hand over the next ticket.

**How I review each pull request:**

- I read the whole change against the ticket’s “Done when” list, line by line.
- I check it didn’t touch anything outside the ticket, above all the campaign economy, save loading, `main`, or the lines of code it had no reason to change.
- I check that old saves still load and that a battle started before the change still plays by its old rules.
- I read the result of the GitHub safety check (the full `npm run check`, which runs on every pull request). A pull request with a failing check is never ready.
- I check the numbers each ticket asks ChatGPT to report, such as seeded battles before and after, and I try battles in a browser where I can reach the branch’s page.
- I tell you plainly what I checked, what I couldn’t, and anything that worries me even if it passes.

I’m the project manager here: I keep this plan up to date, adjust later tickets when a pull request teaches us something, and flag decisions that are yours to make.

## Stages and tickets

The 27 tickets run in two lanes, and within a lane each ticket needs the one before it merged. Size is how much one ChatGPT session takes on: S is small, M medium, L the most one session should carry.

| # | Stage | Ticket | What you get | Size | Core? |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 Setup | Branch, version and test scaffolding | `battle-plans` branch, v0.104.81, a “battle plans” test, new battles marked as plan battles | S | No |
| 2 | R Regiments | Regiments beside the numbers, and old saves | Every army and garrison gets regiments, kept in step with today’s counts; old saves convert | M | Yes |
| 3 | R Regiments | Battles fight with regiments | One battle figure per regiment, the same one battle after battle, wounds carried home | M | Yes |
| 4 | R Regiments | Single-fighter combat rules | A wounded regiment hits a bit softer instead of in proportion; no more snowball | M | Yes |
| 5 | R Regiments | Recruiting, training and pay by regiment | One recruit order makes one regiment; pay and food per regiment, gold balance unchanged | M | Yes |
| 6 | R Regiments | Limits and moving regiments | Lords lead 4 regiments plus 1 per 2 Leadership; transfers, reserves and mercenaries move whole regiments | M | Yes |
| 7 | R Regiments | Healing between battles | Wounded regiments heal each season in friendly land; destroyed ones are gone | M | Yes |
| 8 | R Regiments | Strength, auto-resolve, AI odds, traits | Army strength and auto-resolve worked out from regiments, matched to today’s numbers | M | Yes |
| 9 | R Regiments | Rival houses, officers and brigands | The AI recruits, fights and recovers in regiments | M | Yes |
| 10 | R Regiments | Research and building bonuses | Bonuses that add soldiers today make bigger regiments | M | Yes |
| 11 | R Regiments | Take the soldier numbers out | Soldier counts deleted from the code; saves and battles in progress convert | L | Yes |
| 12 | R Regiments | Campaign screens show regiments | Army, province, recruiting and lord screens show regiments and health | L | No |
| 13 | R Regiments | Battle screens and reports show health | Battle labels, forecasts, logs and result screens speak of health and regiments | M | No |
| 14 | 1 Plan | Plan data and the steward’s plan | The plan, job and fallback tables, saved with the battle; the steward picks a sensible plan | M | No |
| 15 | 1 Plan | Plan screen | Pick a plan, give jobs and targets, see arrows and badges on the map during deployment | L | No |
| 16 | 2 AI | Planner works for either side | The enemy’s planner can plan for your side too; the enemy behaves exactly as before | M | Yes |
| 17 | 2 AI | Your plan drives the planner | Your jobs, targets and fallback rules become roles the planner follows | M | Yes |
| 18 | 2 AI | Your army acts on its own | Your regiments, lord and officers move and fight by the plan each round, with sanity rules | L | Yes |
| 19 | 3 Watch | Watch mode | The battle plays itself: play, pause, 1×/2×/4×, skip, take direct command | M | Yes |
| 20 | 3 Watch | Key-moment banners | The battle pauses with a banner when something big happens; clear log lines for jobs | M | No |
| 21 | 4 Orders | Lord’s orders | 2 to 4 orders per battle: reserve, rally, change plan, charge, retreat. **First playable version.** | M | Yes |
| 22 | 5 Recap | Battle recap | Turning point, a score for each job, health lost | M | No |
| 23 | 5 Recap | Fast battle simulator | The same battle run with no animation, fast enough to use for auto-resolve | L | Yes |
| 24 | 5 Recap | Auto-resolve uses the simulator | Your auto-resolved battles are the real battle with the steward’s plan | M | Yes |
| 25 | 6 Polish | Balance and silly-move test | Plans compared over many seeded battles; tuning; a test that fails on silly AI | M | Yes |
| 26 | 6 Polish | Lord trait moments | Grudge, Sworn comrade and Upper hand play out as moments you watch | M | No |
| 27 | 6 Polish | Master Orrin and the docs | His battle lessons teach the plan flow; README and backlog updated | S | No |

**Who does what (agreed Dec 21):**

- **ChatGPT:** the regiment rebuild, tickets 2 to 13, in order.
- **Claude:** tickets 14 and 15 straight away, then 16 to 21 once ChatGPT’s ticket 4 is merged, because ticket 16 records the enemy’s moves on the new combat rules.
- **Tickets 22 to 27 (agreed Dec 22):** Claude does 22 and 23 straight away, 24 once ChatGPT’s ticket 8 is merged (both change auto-resolve), and 25 last, once everything else is merged. ChatGPT does 26 after its ticket 13, then 27 after ticket 24 (Orrin’s lessons cover the recap and auto-resolve).
- **Ticket 26 moved to Claude (Mark, Dec 22):** Claude takes ticket 26 now, since it doesn't depend on ticket 11. ChatGPT's remaining tickets are 11, 12 and 27.
- Both lanes merge into `battle-plans`. Where our pull requests clash, mostly on the version number and the backlog line, Claude fixes it on Claude’s side.

“Core” tickets change the battle loop, the AI or how armies are stored. ChatGPT can do them from the ticket, but they are the ones most likely to need a fix-up round, and I review them most closely. Tickets 1, 12, 13, 14, 20, 22 and 27 are the most self-contained.

## Regiments as single fighters

Soldier counts leave the game entirely, as you chose on Dec 21: every army and garrison becomes a list of regiments, each one fighter with health out of 100, like your lord. It is built in 12 steps so the game keeps working after each one: first regiments sit beside today’s numbers, then each system moves onto regiments, then the numbers are deleted.

**How it works (my proposal):**

- **One recruit order makes one regiment,** at today’s price and training time. Today’s bonuses that add soldiers to an order (Barracks, Stables, Mage tower, horses, crystal, culture, doctrine) make a bigger regiment instead, with more than 100 health.
- **In battle** each regiment is one figure with a health bar. At 0 health it is destroyed. It keeps its name, level and wounds from one battle to the next.
- **Wounds:** a wounded regiment hits a bit softer, not in proportion. It does full damage at full health and about 60% when nearly dead. This removes the snowball from the battle diagnosis, where the bigger side wins by ever more each round.
- **Morale and breaking:** losing health still costs morale, and a regiment that breaks runs off as today.
- **Healing:** wounded regiments regain 20 health a season in friendly land, 40 in a province with a castle, for free. A destroyed regiment is gone and has to be recruited again.
- **Pay and food:** per regiment, set to what its soldiers cost today, so the gold balance stays where it is now.
- **Limits:** a lord leads 4 regiments plus 1 per 2 Leadership points (today it’s 150 soldiers plus 25 per point). Lieutenants lead 1 regiment, captains 2 and generals 3.
- **Veterancy:** each regiment has its own level, instead of one level per troop type in an army.
- **Strength, auto-resolve and AI odds:** worked out from regiments, and matched to today’s numbers within 2%, so the rival houses judge battles as they do now. The lord traits still multiply it.
- **Rival houses and brigands** recruit, fight and recover in regiments too.
- **Old saves:** when a save loads, each army’s soldiers are split into regiments of today’s standard size (40 swordsmen, 45 spearmen, 35 archers, 35 cavalry, 25 battle mages, 40 axemen, 35 macemen). A battle in progress is converted too.

| System that uses soldier counts today | After the rebuild | Ticket |
| --- | --- | --- |
| Battles (`squads`, `damage`, gold per kill, XP) | One figure per regiment, health 0 to 100, the softer wound rule | 3, 4 |
| Recruiting and training (`recruit`, `recruitAmount`, the training queue) | One order makes one regiment, same price | 5 |
| Pay and food (`upkeep`, rations, reserves) | Per regiment, same totals as today | 5 |
| Lord and officer limits (`lordSoldierCap`, officer ranks of 40, 65 and 100) | Counted in regiments | 6 |
| Transfers, reserves, mercenaries, merging armies, officers | Move whole regiments | 6 |
| Refilling and recovery after a defeat | Healing each season; a lord left with nothing gets one regiment at half health | 7 |
| Strength (`armyPower`), auto-resolve, AI odds (`autoOdds`), garrisons (`defenseCount`), lord traits | Worked out from regiments, matched to today | 8 |
| Rival houses’ spending and army sizes, AI officers, brigand camps and hosts | Counted in regiments | 9 |
| Research and building effects that add soldiers | Make bigger regiments | 10 |
| About 240 places that read `armySize` and about 70 that read garrison totals | Replaced, and the soldier numbers deleted | 11 |
| Screens and text (about 220 places say soldiers or troops) | Regiments and health | 12, 13 |
| Safety checks that count soldiers | Rewritten to count regiments, keeping what each protects | 11 |

**What it costs, plainly:** 12 tickets, about 6 to 8 weeks on top of the 4 to 6 weeks for battle plans, so about 10 to 14 weeks in all. Every campaign system changes, and after each step the gold balance, the rival houses and old saves have to be checked again. Tickets 5, 8, 9 and 11 are the most likely to need fix-up rounds. Ticket 11 is the point of no return: before it, the old numbers still run beside the regiments; after it, going back means undoing the whole stage.

The regiment stage comes before the plan stages, so the AI and the balance work in later tickets are tuned on the final rules.

## ChatGPT tickets

Every ticket goes with the rules block just below. When you tell ChatGPT “do ticket N”, it reads both in `BATTLE_PLANS.md`. To paste instead, copy the rules block first, then the ticket. Hand ChatGPT its tickets in order, one at a time; tickets 14 to 21 are Claude’s.

### Rules for every ticket (read first)

```text
READ THIS FIRST, FOR EVERY TICKET.
REPO: github.com/Markymarkfeb15/house-metal
GAME: House Metal, a medieval fantasy strategy game for phones and browsers. The whole game is one file, index.html (about 2.2 MB). Code is compact, often a whole function on one line, so find things with grep, for example: grep -n "function enemyTurn(" index.html. Art is in assets/art. Tests are in tests/check.mjs (Playwright): npm install, npx playwright install chromium, then npm run check (or ONLY="battle plans" npm run check for matching checks). GitHub Actions runs the full check on every pull request.
TERMS: S is the saved game. S.armies are armies and S.p are provinces. Before this project, a.units[k] and p.units[k] counted soldiers of each troop type (unitNames: Swordsmen, Spearmen, Archers, Cavalry, Battle mages, Axemen, Macemen) and armySize(a) was an army's total. Tickets 2 to 11 replace them with a.regiments and p.regiments, lists of regiments, each one fighter with health out of 100. Read the current code to see which systems have already moved. A battle in progress is S.tactical, written t. t.units are battle units {id, side (0 = player, 1 = enemy), type, n, max, x, y, moved, acted, routed, waiting, hero (lord name), officerArmyId, resolve (morale)}. A lord is one battle unit whose n is its health.
PROJECT: "Battle plans". Soldier counts leave the game and every regiment becomes one fighter with health, like the lord. The player sets a plan and jobs before battle, the battle plays itself, and the lord gives a few orders. It is built in 27 tickets, one pull request each, in order.
RULES:
- Do only the ticket you were given.
- Branch from the latest battle-plans branch and open a pull request into battle-plans. Never push to main, never merge, never change repository settings.
- Keep the existing code style. No new libraries, no build step, and don't reformat lines you don't need to change.
- The game must stay playable and every check must pass after each ticket, even halfway through the rebuild.
- Old saves must load and play on. A battle already in progress in an old save keeps its old rules unless the ticket says how to convert it.
- Don't change prices, income or pay unless the ticket says so.
- Bump the patch version by one in all three places: the house-metal-version meta tag, the "V..." text in class badge2, and const version near the end of index.html.
- Add a short line for the ticket to backlog row 16 in DEVELOPMENT_BACKLOG.md, and list any new check in README.md.
- npm run check must pass. In the pull request, say what you changed, how you tested it and what you were unsure about. Then reply with the pull request link.
```

### Ticket 1 · Setup: branch, version and test scaffolding (small)

```text
TICKET 1 of 27: Setup (small). No gameplay change.
BRANCH: this ticket creates the shared branch. Create battle-plans from the existing branch lord-traits (the branch of pull request #33) and push it. Then create bp-01-setup from battle-plans and open your pull request from bp-01-setup into battle-plans.
DO:
1. In battleSetup(t), next to where it already sets t.lordWeaponVersion=1 for new battles, also set t.planVersion=1 and t.fighterVersion=0. A battle already in progress in an old save must have neither flag. Nothing reads them yet.
2. Add two helpers: bpPlanBattle(t) returns true when t.planVersion>=1; bpFighterBattle(t) returns true when t.fighterVersion>=1.
3. In tests/check.mjs add a check named 'battle plans'. It starts a new campaign as house 0 and starts a tactical battle the same way the existing 'tactical battle flow' check does, and expects t.planVersion===1 and bpPlanBattle(t)===true. Then it makes a copy of t, deletes planVersion from the copy, and expects bpPlanBattle(copy)===false. Keep it under 30 seconds.
4. Version 0.104.80 becomes 0.104.81 in all three places.
5. DEVELOPMENT_BACKLOG.md: add row 16 to the Open backlog table: "16 | In progress (requested by Mark 2026-12-21) | Battle plans and regiments as single fighters: soldier counts leave the game and every regiment is one fighter with health; you set a plan and jobs before battle, the battle plays itself, and your lord gives a few orders. Built in 27 tickets on the battle-plans branch (plan in BATTLE_PLANS.md). v0.104.81: setup."
6. README.md: add one line about the new check to the safety check list.
DONE WHEN:
- npm run check passes, including the new check and the version check.
- The diff only touches index.html (the two flags and two helpers), tests/check.mjs, README.md and DEVELOPMENT_BACKLOG.md.
```
### Ticket 2 · Regiments beside the numbers, and old saves (medium, core)

```text
TICKET 2 of 27: Regiments beside the numbers, the regiment helpers, and old saves (medium). No gameplay change yet.
BRANCH: bp-02-regiments from battle-plans.
IDEA: the rebuild takes soldier counts out of the game in safe steps. This ticket adds regiments next to today's counts and keeps the two in step. Tickets 3 to 10 move each system onto regiments, and ticket 11 deletes the counts.
DO:
1. A regiment is {id, type, hp, maxHp, xp}. id is 'r' plus S.regimentSerial after adding 1 to it (start at 0 if missing). A standard regiment has maxHp 100 and stands for unitSize[type] of today's soldiers (40 Swordsmen, 45 Spearmen, 35 Archers, 35 Cavalry, 25 Battle mages, 40 Axemen, 35 Macemen). Add regimentSoldiers(r) = r.hp*unitSize[r.type]/100; it is only for keeping step with the counts and goes away in ticket 11.
2. Store regiments as a.regiments on armies and p.regiments on provinces (the garrison).
3. Regiment helpers, which every later ticket uses to change regiments: regimentsOf(holder), regimentAdd(holder,type,maxHp,hp,xp), regimentRemove(holder,id), regimentDamage(holder,id,amount), regimentHeal(holder,id,amount), regimentMove(from,to,id). Each one also changes holder.units by the soldiers it adds or removes, so the old code keeps seeing the right totals.
4. ensureRegiments(holder) catches code that still changes holder.units directly. It makes the regiments match the units type by type and never changes units:
   - No list yet: split each count into standard regiments at full health; the last one gets the remainder.
   - Count higher than the regiments of that type: heal that type's most wounded regiments first, then add new ones.
   - Count lower: take health from that type's most wounded regiment first, removing any that reach 0.
   - Break ties by id, so the result is always the same, and skip a holder quickly when its totals already match.
5. Veterancy is kept today per army and troop type (veteranValue(a,i)). Give each new regiment that value as xp; keep both in step for now.
6. Call ensureRegiments for every army and province after a save loads (after the existing migrations), at the end of every season, and just before a battle is built (find those places with grep -n "squads(" index.html).
DONE WHEN:
- A new check 'regiments add up' runs 20 seasons as house 0 (using hm.seasons like the other checks). After every season, for every army and province: the regiments' soldiers per type match units per type (to within 1 soldier per regiment), no regiment has hp<=0 or hp>maxHp, and every id is unique.
- The existing 'old save loads' checks also expect every army and province to have regiments that add up, with unit totals unchanged from the file.
- Saving and loading again gives the same regiments.
- All checks pass. The long AI campaign check is no more than 10% slower; put both timings in the pull request.
```
### Ticket 3 · Battles fight with regiments (medium, core)

```text
TICKET 3 of 27: Battles fight with regiments (medium).
BRANCH: bp-03-battle-regiments from battle-plans.
BACKGROUND: today squads(counts,side) splits soldier counts into battle units of about 30 at the start of every battle, and afterwards the survivors are added back up per type (tally, settleSources, officerSettleSources, officerSettlePrimary). Ticket 2 added regiments and the regiment helpers.
DO:
1. In battleSetup, set t.fighterVersion=1 for new battles (ticket 1 set it to 0).
2. Add regimentSquads(holder,side): one battle unit per regiment, with n=hp, max=maxHp, type, u.regimentId and u.regimentHolder (the army id, or 'p' plus the province index). Lay them out the way squads does; the scenario code arranges them afterwards.
3. Where a new battle builds t.units from an army or a garrison (startTactical, resolveField, resolveDefense, officerPrepareBattle, and any other squads call with an army or province behind it), use regimentSquads when bpFighterBattle(t) is true. Keep squads for raid guards (raidGuardPlan) and anything with no army or province behind it.
4. Damage is now health. In fighter battles, a hit on a regiment takes health on its own scale: where damage() works in soldiers, convert with 100/unitSize[v.type], so a regiment loses the same share of itself per hit as today. Lords are unchanged. Morale loss, routing, gold per kill (DEV-029) and kill XP use the same share, so they pay what they pay today.
5. After a fighter battle, write each battle unit's remaining n into its regiment with the helpers (destroyed: regimentRemove; routed: it keeps its n). Do this in place of the per-type tally for those armies and provinces.
6. If a side has more regiments of one type than the field places (squads caps a type at 12 units), merge that type's smallest regiments for this battle only and log it.
DONE WHEN:
- A new check starts a battle, notes each player regiment's id and hp, lowers n on two of its battle units, withdraws, and expects those two regiments to keep their ids with the lower hp.
- Over 10 seeded battles, the share of each side lost differs from the old rules by under 10% on average; put the numbers in the pull request.
- A battle without fighterVersion still finishes without errors.
- The 'tactical battle flow', 'lord traits' and 'personal lord quests' checks pass, and all others.
```
### Ticket 4 · Single-fighter combat rules (medium, core)

```text
TICKET 4 of 27: Single-fighter combat rules (medium). Only battles where bpFighterBattle(t) is true change.
BRANCH: bp-04-fighter-rules from battle-plans.
GOAL: a regiment fights like one fighter. Its damage comes from its type, level and full size, and gets a little weaker when it is wounded, instead of shrinking in proportion to its health. This ends the snowball where the bigger side wins by more every round.
BACKGROUND: damage(t,u,v) starts from a base proportional to the attacker's soldiers (about n*0.36 times the culture's troop power) and then applies many multipliers: terrain, flank, facing, formation, weapon triangle, morale, lords, traits, weather and more. Lords (u.hero) have their own base. Ticket 3 made regiments fight as battle units with n=hp and max=maxHp.
DO:
1. In damage(), for regiments in fighter battles, the base uses the regiment's full size, unitSize[u.type]*u.max/100, times woundFactor, where woundFactor = FIGHTER_WOUND_FLOOR + (1-FIGHTER_WOUND_FLOOR)*u.n/u.max and FIGHTER_WOUND_FLOOR=0.6. Multiply by FIGHTER_DAMAGE_SCALE (start at 1). Leave every other multiplier and the lords exactly as they are.
2. Veterancy in fighter battles comes from the regiment's own xp, not the army's value for that troop type.
3. Wherever the AI, the forecast or the threat helpers estimate a unit's strength from n (look in tacticalPower and the forecast and threat code), use the same rule in fighter battles, so estimates match damage().
4. Keep morale as it is: health lost still costs morale, and a regiment that breaks still routs.
5. Tune FIGHTER_DAMAGE_SCALE so the average battle length stays within 20% of before. Measure it with a test that plays 20 seeded battles with the old rule and the new one: each round, call playerOfficerAutoAction(t,u) for every ready player unit, then await enemyTurn(), until the battle ends or 30 rounds pass. Record rounds, winner and the share of health lost per side.
DONE WHEN:
- The pull request shows the 20-battle numbers before and after: average rounds within 20%, and the stronger army still winning more often, by a smaller margin.
- A check compares damage() for the same attacker and target with and without fighterVersion, and shows the old formula is used without it.
- All existing battle checks pass.
```
### Ticket 5 · Recruiting, training and pay by regiment (medium, core)

```text
TICKET 5 of 27: Recruiting, training and pay by regiment (medium). The gold balance must stay inside today's bands.
BRANCH: bp-05-recruit-pay from battle-plans.
BACKGROUND: recruit(i) charges unitCosts[i] and adds {i, n: recruitAmount(p,i), left} to p.training; when training ends the soldiers join the garrison. upkeep(p) charges pay per soldier (unitPay) and food is charged per soldier too. Ticket 2 added the regiment helpers.
DO:
1. One recruit order makes one regiment. Its maxHp = round(100*recruitAmount(p,i)/unitSize[i]), so today's bonuses that add soldiers make a bigger regiment. Price unitCosts[i] and training time stay the same. The training queue holds the regiment-to-be; when training ends, regimentAdd puts it in the garrison at full health.
2. Pay: work out upkeep from regiments. A regiment costs regimentPay(r) = unitSize[type]*unitPay[type]*.65*r.hp/100 a season, today's pay for the soldiers it actually has, so a wounded regiment costs less until it heals (Mark chose this on Dec 22); reserves stay at half pay as today. Food the same way, from today's food per soldier, also by current health.
3. Rival houses recruit through the same code; make sure they also get one regiment per order.
DONE WHEN:
- Recruiting 3 orders of one type in one province makes 3 regiments with the right maxHp, including one with a building bonus.
- The gold balance and treasury breakdown checks pass without changing their bands.
- The granaries and rations, troop reserves, mercenary companies and AI spends like the player checks pass, and all others.
```
### Ticket 6 · Limits and moving regiments (medium, core)

```text
TICKET 6 of 27: Lord and officer limits, and moving regiments (medium).
BRANCH: bp-06-limits-moves from battle-plans.
BACKGROUND: today a lord leads at most lordSoldierCap(h) = 150 + 25 per Leadership point soldiers; officers lead 40, 65 or 100 soldiers (officerRanks) with 1, 2 or 3 troop types. Troops move between armies and garrisons in many places.
DO:
1. Limits count regiments. A lord leads up to 4 regiments plus 1 per 2 Leadership points (Leadership is heroStats(h)[4]): add lordRegimentCap(h) and use it wherever lordSoldierCap is used. Lieutenants lead 1 regiment, captains 2 and generals 3, keeping today's troop type limits. An army already over its new limit keeps its regiments but can't take more.
2. Every place where troops move from one holder to another moves whole regiments through regimentMove, with their id, health and xp: garrison to army, army to army, merging armies, attaching officers, the season transfer queue, sending troops to reserve and back, hiring mercenary companies (they arrive as regiments), and anything else you find. Where a screen asks for a number of soldiers to move, let the player pick regiments instead (a simple list with checkboxes is fine; ticket 12 polishes screens).
3. AI officers fill their armies with whole regiments (aiOfficerFill).
DONE WHEN:
- Checks: a lord at the limit can't take another regiment; moving a regiment keeps its id, hp and xp; a transfer arrives with the same regiments.
- The 'lord soldier cap' check is rewritten to regiments; the troop reserves, mercenary companies and second castles checks pass, and all others.
```
### Ticket 7 · Healing between battles (medium, core)

```text
TICKET 7 of 27: Healing between battles (medium).
BRANCH: bp-07-healing from battle-plans.
DO:
1. At the end of every season, each wounded regiment in friendly land with supply heals HEAL_PER_SEASON = 20 health, or 40 in a province with a castle, up to its maxHp, for free. No healing while besieged, in hostile land or with no supply.
2. A destroyed regiment is gone; the only way to replace it is to recruit a new one.
3. Recovery after a serious defeat: today a lord with fewer than 20 soldiers regains a small retinue up to 20 (DEV-015). It becomes: a lord left with no regiments gets one regiment of the house's usual troop type at half health, on the same conditions as today. The same for rival lords.
4. Remove any code that refilled armies by adding soldiers each season, or route it through the helpers if it still has a job.
DONE WHEN:
- Checks: a wounded regiment heals 20 a season, or 40 by a castle, and stops at maxHp; a besieged one doesn't heal; a lord with nothing left gets one half-health regiment.
- The gold balance check passes without changing its bands, and all others.
```

### Ticket 8 · Strength, auto-resolve, AI odds and lord traits (medium, core)

```text
TICKET 8 of 27: Strength, auto-resolve, AI odds and lord traits from regiments (medium).
BRANCH: bp-08-strength from battle-plans.
BACKGROUND: armyPower(a,vs) multiplies, for each troop type, soldiers times cultureUnitPower times veterancy, then morale, xp, supply, heroAttack, officer power, site power, elite bonus, combined arms (combinedArms(a.units)), discipline and arsenal; lordTraitPower (lord traits, PR 33) adds to it. Garrison strength uses defenseUnits and defenseCount. Auto-resolve and the AI's odds (autoOdds and the auto paths in resolveField, resolveDefense and moveArmy) compare these and then cut soldier counts by a share.
DO:
1. armyStrength(holder): the sum over regiments of cultureUnitPower x unitSize[type]*maxHp/100 x (hp/maxHp) x veterancy from the regiment's xp. Rewrite armyPower(a,vs) on top of it, keeping every other factor and lordTraitPower exactly as they are.
2. Garrison strength: defenseUnits and defenseCount, and every formula that reads a garrison's soldiers, work from garrison regiments.
3. combinedArms counts regiments of each type instead of soldiers, with the same thresholds scaled by unitSize.
4. Auto-resolve and its AI versions apply losses as health to regiments: spread the losing share over the side's regiments, and remove regiments that reach 0, the most wounded first, instead of cutting counts.
DONE WHEN:
- For 40 armies sampled from a 20-season campaign, armyPower from regiments is within 2% of the old value; put the numbers in the pull request.
- Over the long AI campaign check, the number of provinces changing hands is within 15% of before.
- The AI dice reroll, wizard counsel and season forecast, long AI campaign and lord traits checks pass, and all others.
```
### Ticket 9 · Rival houses, officers and brigands by regiment (medium, core)

```text
TICKET 9 of 27: Rival houses, AI officers and brigands by regiment (medium).
BRANCH: bp-09-ai-regiments from battle-plans.
BACKGROUND: the rival houses spend by the conquest doctrine (backlog item 15): each army can grow to 180 + 9 per province soldiers, they fill armies nearest the enemy first, and they hire and drill. AI officers, rival lord recovery, brigand camps and outlaw hosts use soldier thresholds (for example a camp needs p.army>=18, a host grows to 80-120).
DO:
1. Find every place where the AI decides by soldier counts: spending targets, army size limits, which army to fill, invasion strength, officer creation and fill, rival lord recovery, border clashes, brigand camps, raids and outlaw hosts (grep for armySize, p.army, defenseCount and .units in the AI and outlaw code).
2. Change each one to regiments or armyStrength, converting thresholds with today's standard sizes (for example 180 + 9 per province soldiers becomes about 4.5 + 0.2 per province regiments, rounded). brigandSetup builds the brigands' battle units from the camp's regiments.
3. List every threshold you changed in the pull request, old and new.
DONE WHEN:
- The AI spends like the player, AI houses spend over 24 seasons, long AI campaign and campaign victory and defeat checks pass, and all others.
- The table of thresholds is in the pull request.
```
### Ticket 10 · Research and building bonuses (medium, core)

```text
TICKET 10 of 27: Research, building and culture bonuses as bigger regiments (medium).
BRANCH: bp-10-bonuses from battle-plans.
BACKGROUND: many effects add soldiers to a recruit order (buildingRecruitBonus, Stables, Mage tower, horse and crystal resources, culture bonuses, doctrine, specialisation, Barracks training slots), and some research gives soldiers. Ticket 5 already turns a bigger recruit order into a regiment with more maxHp. The check 'every research and building level has an effect' probes these numbers.
DO:
1. Go through every effect that is measured in soldiers and make it work on regiments: bonuses to a recruit order give a bigger regiment through ticket 5's rule; anything else in soldiers (for example a garrison bonus) becomes regiments or health.
2. Update the probes in 'every research and building level has an effect' and 'Arcane studies strengthens battle mages' so they read regiments, keeping what they protect.
3. Make sure the rival houses get the same effects.
DONE WHEN:
- Those two checks pass reading regiments, and all others.
- The pull request lists each effect, old and new.
```
### Ticket 11 · Take the soldier numbers out (large, core)

```text
TICKET 11 of 27: Take the soldier numbers out of the code (large). After this ticket there are no soldier counts anywhere.
BRANCH: bp-11-remove-counts from battle-plans.
BACKGROUND: tickets 2 to 10 moved every system onto regiments while a.units and p.units were kept in step. Some code may still read them.
DO:
1. Find every remaining read or write of soldier counts: .units on armies and provinces, armySize, defenseCount, p.army where it is a soldier total, tally, squads for armies, and similar. Replace each with regiment helpers: regimentCount(holder), armyStrength(holder), totalHealth(holder).
2. Delete a.units, p.units, the soldier totals, regimentSoldiers and the syncing in ensureRegiments. Keep unitSize only where the regiment rules use it.
3. Save migration (raise the save schema number): a save that still has units gets regiments by ticket 2's split, then units are deleted. A battle in progress in such a save is converted: each battle unit becomes a regiment battle unit with max = round(100*u.max/unitSize[u.type]) and n scaled the same way, and t.fighterVersion=1.
4. Rewrite every check that counts soldiers to count regiments or health, keeping what each check protects. List each one in the pull request.
DONE WHEN:
- Searching for the old names finds nothing left; list the searches in the pull request.
- Every save in tests/fixtures loads and plays a season; a save with a battle in progress (make one in the test) finishes that battle.
- All checks pass, and the long AI campaign check is no more than 10% slower.
```
### Ticket 12 · Campaign screens show regiments (large)

```text
TICKET 12 of 27: Campaign screens show regiments (large). Words and display only: no numbers or rules change.
BRANCH: bp-12-campaign-screens from battle-plans.
GOAL: no campaign screen mentions soldiers any more. Armies and garrisons show as regiments, each with a health bar. Use regimentsOf(holder).
DO:
1. Find every piece of player-facing campaign text about soldiers or troops: grep -n -i "soldier" index.html and grep -n -i "troops" index.html (about 220 places, many of them battle text, which ticket 13 handles).
2. Army panel and army cards: list the regiments (troop type art or icon, type name, a health bar, hp/maxHp, level), with the army's regiment count and total health.
3. Province and garrison panels: show garrison regiments the same way.
4. Recruit screen: "Recruit 1 Swordsmen regiment (100 health)" with its real maxHp, at the same price.
5. Lord profile and officer screens: limits in regiments.
6. Picking regiments to move (from ticket 6): make it look like the rest of the game.
7. Notices, the chronicle, reports, mercenaries, tournaments, transfers and brigand warnings: say regiments and health, for example "Hannah's army, 6 regiments" or "lost 1 regiment".
8. Master Orrin's campaign lessons: change the wording the same way. Keep the lessons' steps and what he points at exactly as they are.
DONE WHEN:
- A new check opens an army panel, a province panel and the recruit screen and fails if the word "soldier" appears in them.
- All checks pass, including 'wizard advisor' and 'wizard advisor pointing walk-through'.
- The pull request lists every screen changed, with screenshots at 430x900.
```
### Ticket 13 · Battle screens and reports show health (medium)

```text
TICKET 13 of 27: Battle screens and reports show health (medium). Words and display only.
BRANCH: bp-13-battle-screens from battle-plans.
DO:
1. Battle selection panel (battleSelectionPanel), roster buttons (battleRosterButton), unit labels on the grid, forecast and clash cards, and battle log lines: "n / max soldiers" becomes "n / max health", and losses read as health lost or regiments destroyed.
2. On the battle grid, every regiment shows as one figure with a health bar, like the lords. Reuse the lords' health bar style. If a tile shows several soldier figures for one regiment today, show one figure, using the regiment's existing art.
3. Result and report screens (showBattleReport, finishField, finishDefense, the raid result text in finishSupplyRaid): show regiments and health, for example "Your regiments: 7, now 6".
4. Gold from kills (DEV-029) is described per regiment or health; the amounts don't change.
DONE WHEN:
- A new check opens a battle, selects a regiment and opens a forecast, and finds no "soldier" in the battle dialog; another ends a battle and finds none on the result screen.
- The 'tactical battle flow' check and all others pass.
- Screenshots at 430x900 of the selection panel, the grid and the result screen are in the pull request.
```

### Ticket 14 · Plan data and the steward's plan (medium) — Claude

```text
TICKET 14 of 27: Plan data and the steward's plan (medium). Data and helpers only, no screen, no change to how battles play.
BRANCH: bp-14-plan-data from battle-plans.
BACKGROUND: the enemy AI already plans battles in tacticalTeamPlan(t). It gives each enemy regiment a role (keys of tacticalRoleNames: front, flank, support, guard, assault, screen, escort, reserve, command) and has a style taken from the enemy lord's personality ('Stalwart', 'Cunning', 'Reckless', 'Aggressive', 'Veteran', 'Ambitious'). Mission objectives are in t.mission (kind, points).
DO:
1. const BATTLE_PLANS, a list of {id, name, text, style, defaults}, where defaults gives a job for each troop type (index as unitNames):
   - hold, "Hold the line", style Stalwart: melee line, ranged support, cavalry reserve until round 3.
   - advance, "Advance in formation", style Veteran: melee line, ranged support, cavalry flank.
   - flank, "Flank and concentrate", style Cunning: cavalry and half the melee flank, the rest line, ranged support.
   - storm, "Storm charge", style Reckless: everyone line, fallback "last" by default.
   - screen, "Screen and hold cover", style Stalwart: spearmen guard the nearest archers, others line, ranged support.
   text is one line under 60 characters.
2. const REGIMENT_JOBS, a list of {id, name, role, target, types}: line ("Advance with the line", front, no target), flank ("Sweep a flank", flank, optional tile), hold ("Hold this ground", guard, tile), take ("Take this ground", assault, tile), guardUnit ("Guard a regiment", screen, friendly unit), support ("Shoot in support", support, no target, Archers and Battle mages only), reserve ("Wait in reserve", reserve, a round from 2 to 5), guardLord ("Guard the lord", escort, the lord).
3. const FALLBACK_RULES: half ("Pull back at half health"), broken ("Pull back when morale breaks", the default), last ("Hold to the last").
4. t.playerPlan = {planId, jobs:{[unitId]:{job, target, round, byHand}}, fallback:{[unitId]:ruleId}}. A target is {x,y} or {id}.
5. stewardPlan(t) returns a full playerPlan, always the same for the same battle (no Math.random; use t.seed for ties): hold for defensive battles and hold, keep or survive missions; screen when the enemy has cavalry and you have archers; flank when you have cavalry and more strength than the enemy; advance otherwise. Then each regiment gets its plan default, one regiment guards each mission point in t.mission.points where the mission is about ground, and every regiment gets the plan's default fallback.
6. validatePlayerPlan(t) drops jobs of units that are gone, tile targets off the map or on water or wall, and friendly targets that are gone, and replaces jobs that don't fit a unit's type with the plan default. Call it whenever the plan is read.
7. In battleSetup, for plan battles, set t.playerPlan=stewardPlan(t) after the units are placed.
DONE WHEN:
- The 'battle plans' check tests stewardPlan on six set-ups: a defensive battle, a field battle, a castle assault, an army with cavalry and one without, and a hold mission, each with the expected plan id.
- validatePlayerPlan removes the job of a unit set to n=0 and a target placed on water.
- Saving and reloading during deployment keeps the same t.playerPlan.
- All checks pass, and battles play exactly as before.
```
### Ticket 15 · Plan screen (large) — Claude

```text
TICKET 15 of 27: Plan screen (large). Screen only; how a battle plays doesn't change yet.
BRANCH: bp-15-plan-screen from battle-plans.
BACKGROUND: during deployment (t.deploying) the player taps a regiment, then a tile, to place it (deploymentTap, battleTileAction, commitBattleTile), and Begin calls beginEngagement(). The battle dialog is <dialog id="tactical"> and is drawn by renderTactical(t); the selected regiment shows in battleSelectionPanel. Ticket 14 added BATTLE_PLANS, REGIMENT_JOBS, FALLBACK_RULES, t.playerPlan, stewardPlan and validatePlayerPlan.
DO:
1. Plan bar, shown during deployment in plan battles only: one chip per plan with the chosen one highlighted, and the plan's one-line text. Picking a plan gives its default job to every regiment whose job wasn't set by hand.
2. Selected regiment during deployment: the selection panel shows its job (only jobs that fit its type), its target, its fallback rule, and the reserve round where it applies. Changing them sets byHand.
3. Targets: for a job that needs a tile, a Set target button; the next tap on a tile sets it (battleTileAction returns 'Set target' in that mode). For a job that needs a friendly regiment, the next tap on a friendly regiment sets it. A second tap on the button cancels.
4. Map overlay: an arrow from each regiment to its target and a small job badge in a corner of its tile, in a layer over #battleGrid that follows the zoom (toggleTacticalZoom). Show it while deploying and keep it drawable later for watch mode.
5. A "Steward's plan" button resets everything to stewardPlan(t).
6. Save t.playerPlan with save() after each change. Begin works as today.
7. Phone first: it must fit a 430x900 screen (the test viewport) without covering the battlefield. Use the battle console's existing style.
KEEP: battles without planVersion show none of this.
DONE WHEN:
- A check picks each plan, gives one regiment a 'take' job with a tile and another a 'guardUnit' job with a friendly regiment, reloads the save during deployment, and finds the same plan and arrows.
- The 'tactical battle flow' check and all others pass.
- Screenshots at 430x900 of the plan bar, the job panel and the arrows are in the pull request.
```
### Ticket 16 · The planner works for either side (medium, core) — Claude

```text
TICKET 16 of 27: The planner works for either side (medium). A refactor: the enemy must behave exactly as before.
BRANCH: bp-16-planner-sides from battle-plans.
WHERE: tacticalTeamPlan, tacticalGoal, tacticalThreatRisk, tacticalRoleBias, tacticalTeamTargetScore, tacticalChooseActionForWeapon, tacticalChooseAction, tacticalInitiative, tacticalEnemyRally, tacticalEnemyBrace, tacticalAIScore, tacticalFocus, battleUnitCommand, enemyThreatMap, and the helpers they call that assume the enemy is side 1 (search inside them for side===1 and side===0).
DO:
1. FIRST, before changing anything: add a recording helper that plays 12 seeded battles (the player side does nothing each round; call enemyTurn() until the battle ends or 15 rounds pass) and records every enemy unit's chosen tile and target each round. Commit it and save the record as tests/fixtures/battle-ai-baseline.json.
2. Add a side argument, default 1, so that allies are that side's units and foes the other side's. Replace the hard-coded side numbers with the acting side and the other side. enemyThreatMap(t,0) inside the plan becomes the foes' side.
3. For side 0, battleUnitCommand returns the player's lord in this battle (the unit whose hero is the army's commander), or null.
4. Hidden brigands (brigandHidden) must stay hidden from side 0: the planner's focus and targets must never pick them.
5. In tacticalAIScore, the parts that only apply when u.side===1 (ranged units staying near allies, wounded units pulling back, mission points) apply to the acting side. Leave the brigand-only parts as they are.
6. plan.style comes from battleRivalPersonality(t) for side 1. For side 0 it comes from a new argument (ticket 17 passes the plan's style); the default is 'Veteran'.
7. Don't call any of this for side 0 in play yet.
DONE WHEN:
- A new check 'enemy AI unchanged' replays the 12 seeded battles and matches tests/fixtures/battle-ai-baseline.json exactly.
- tacticalTeamPlan(t,0) returns a role for every player unit without errors.
- All other checks pass.
```
### Ticket 17 · Your plan drives the planner (medium, core) — Claude

```text
TICKET 17 of 27: Your plan drives the planner (medium). Roles only; nothing acts for the player yet.
BRANCH: bp-17-plan-roles from battle-plans.
BACKGROUND: ticket 16 made tacticalTeamPlan(t,side,style) work for side 0. Ticket 14 added t.playerPlan, BATTLE_PLANS, REGIMENT_JOBS (each job names a planner role) and FALLBACK_RULES.
DO:
1. playerTeamPlan(t): call tacticalTeamPlan(t,0,style of the chosen plan), then set each player unit's role and goal from its job in t.playerPlan (REGIMENT_JOBS role and target). The lord gets 'command' unless given a job. Officers' regiments follow their jobs too.
2. Reserve: a unit with a reserve job whose round is later than t.round gets role 'reserve' with no goal and stays where it is: it neither moves nor attacks unless an enemy is next to it. From that round on it takes its plan default job.
3. Fallback: when a unit's health falls under half (rule half) or its morale under the level the game treats as shaken (rule broken; find the threshold the game uses), its role becomes 'fallback', with the goal the nearest tile of the player's deployment zone or the nearest friendly cover tile outside enemy reach. Add a 'fallback' branch to tacticalRoleBias that rewards moving toward that goal and away from threat and only attacks when it can't move. Rule last never falls back. Log it once: "Spearmen pull back, as ordered."
4. Add 'fallback' to tacticalRoleNames ("Pull back").
DONE WHEN:
- The 'battle plans' check confirms: a 'take' job gives role assault with that tile as goal; a reserve-until-round-3 unit has role reserve in round 2 and its default role in round 3; a unit at 40% health with rule half becomes fallback, and one with rule last doesn't.
- The 'enemy AI unchanged' check still matches, and all checks pass.
```
### Ticket 18 · Your army acts on its own (large, core) — Claude

```text
TICKET 18 of 27: Your army acts on its own (large).
BRANCH: bp-18-player-phase from battle-plans.
BACKGROUND: enemyTurn() runs a round: first friendly officers act through playerOfficerAutoAction, then each enemy unit acts from tacticalTeamPlan (rally, choose action, animateBattleMove, choose target, animateBattleStrike, or brace), keeping progress in t.enemyPhase so a reload mid-phase carries on; then the round-end code runs. Ticket 17 added playerTeamPlan(t).
DO:
1. playerPlanPhase(t): the same steps as the enemy part of enemyTurn, for side 0, using playerTeamPlan(t), the side-0 versions of the planner functions, and the plan's style. Order units by tacticalInitiative. Keep progress in t.planPhase={round, done:[]} and save after each unit, like t.enemyPhase.
2. In plan battles, a round is: playerPlanPhase, then the enemy phase, then the existing round-end code. Officers' regiments act in the player phase by their jobs; playerOfficerAutoAction is not used in plan battles.
3. Sanity rules for side 0 only, as score penalties in the side-0 path:
   - ranged units never end a move next to an enemy melee unit when a safe reachable tile exists;
   - a unit with a hold or guard job doesn't move more than 1 tile from its target unless it attacks from there;
   - a unit under 35% health doesn't attack into 2 or more adjacent enemies;
   - no unit stops on the enemy reserve's entry tile (waiting units' reserveEntry) in the round before it arrives;
   - cavalry don't charge braced spearmen.
4. Count, in t.planStats, each time a sanity rule changed a choice, and each time a player unit ends its move next to 2 or more enemies with no ally next to it.
5. Add bpAutoRound(), which runs one whole round, for tests. In plan battles the End turn button runs a whole round. Battles without planVersion play exactly as today.
DONE WHEN:
- A check plays 10 seeded plan battles to the end with bpAutoRound (at most 30 rounds each) without errors and without two units on one tile; each ends in victory, defeat or the mission's end; hidden brigands are never targeted before they are revealed; the silly-move counts are printed.
- Reloading in the middle of the player phase carries on correctly.
- The 'enemy AI unchanged' and 'tactical battle flow' checks pass, and all others.
```
### Ticket 19 · Watch mode (medium, core) — Claude

```text
TICKET 19 of 27: Watch mode (medium).
BRANCH: bp-19-watch-mode from battle-plans.
BACKGROUND: ticket 18 added playerPlanPhase and bpAutoRound. Delays come from battleDelay(ms) and the animations in animateBattleMove and animateBattleStrike; lockBattle marks animation in progress.
DO:
1. After Begin in a plan battle, rounds run one after another on their own until the battle ends, the player pauses, or something pauses it (ticket 20 adds banners).
2. Controls in the battle console while watching: Pause/Play; speed 1x, 2x and 4x (a battleSpeed multiplier: battleDelay waits ms/battleSpeed and the move and strike animations shorten by the same factor); Skip to end (no animation and no waiting, drawing once at the end, with a safety stop at 40 rounds that ends the battle by the mission's own rules); Withdraw (as today); and Take direct command (sets t.planMode='manual' for the rest of this battle and brings back today's manual turn controls).
3. Hide the manual action buttons (move, attack, rally, brace, special, End turn) while watching.
4. Stay responsive: yield between units; closing the dialog or withdrawing stops the loop. A save reloaded during a plan battle opens paused.
5. Remember the last speed on the device in localStorage, as the other device preferences do.
DONE WHEN:
- A check starts a plan battle at 4x and lets it play to the end with no input, then finds the battle report.
- A check uses Skip and gets the same winner and survivors as letting the same seeded battle play.
- A check pauses, reloads and resumes.
- 'tactical battle flow' passes for battles in direct command, and 'wizard advisor' and 'wizard advisor pointing walk-through' pass (if a battle lesson needs manual controls, start that battle in direct command).
```
### Ticket 20 · Key-moment banners and battle log lines (medium) — Claude

```text
TICKET 20 of 27: Key-moment banners and battle log lines (medium).
BRANCH: bp-20-banners from battle-plans.
BACKGROUND: ticket 19 made plan battles play themselves with pause, speed and skip.
DO:
1. Detect these moments in plan battles and pause with a banner (a title, one line, and Continue; ticket 21 adds order buttons to it):
   - the enemy reserve arrives; your reserve's round arrives;
   - your lord falls under half health; your lord is struck down;
   - one of your regiments breaks (routs) or is destroyed; the first enemy regiment is destroyed;
   - an objective changes hands (see objectiveControl);
   - the enemy commander falls.
   These go in the log only, with no pause: a fallback rule triggers; the enemy changes plan (t.enemyPlanSummary changes).
2. Each moment shows at most once per battle for each unit.
3. A setting "Pause on key moments": all, big ones (the default: reserves, your lord, the enemy commander, objectives) or never. Remember it on the device.
4. Log lines when a regiment carries out its job, for example "Spearmen hold the hill.", "Cavalry sweep the left flank.", "Archers fall back to cover." Write all the texts yourself: short, plain words with a medieval flavour, under 70 characters each, listed together in one constant so they're easy to edit.
5. Skip to end shows no banners but writes them to the log.
DONE WHEN:
- Checks trigger each banner in seeded or set-up battles, and Skip logs them without pausing.
- Screenshots at 430x900 of two banners are in the pull request, with the full list of texts.
- All checks pass.
```

### Ticket 21 · Lord's orders, the first playable version (medium, core) — Claude

```text
TICKET 21 of 27: Lord's orders (medium). This makes the first playable version.
BRANCH: bp-21-lord-orders from battle-plans.
BACKGROUND: plan battles play themselves (tickets 18 to 20). A lord's stats come from heroStats(h); index 4 is Leadership, and statCombatValues(t,u) gives them for a lord in battle. rallyRegiments(t,u) is the existing manual rally.
DO:
1. Order budget per battle: 2, plus a bonus from the lord's Leadership. First read the Leadership values the game's lords actually have at the start and at high levels, then choose thresholds so a starting lord has 2 orders and the best lords 4. A battle with no lord of yours has 1 order. Show "Orders 2/2" beside the lord's portrait in the watch controls.
2. Five orders, each costing 1, as buttons in the watch controls and on banners, usable when paused or playing:
   - Send in the reserve: every regiment with a reserve job takes its plan default job now.
   - Rally: rallyRegiments(t,lord) around the lord, even if the lord has already acted this round.
   - Change plan: pick another plan; jobs set by hand stay, the rest take the new plan's defaults.
   - Charge: for this round and the next, fallback rules are off and every regiment attacks the enemy commander or the plan's focus.
   - Sound the retreat: ends the battle as a withdrawal (finishTactical(false,true)) without the confirm dialog.
3. Save the budget and the orders used in t, and log each one ("Mark sends in the reserve.").
4. When your lord is struck down or captured, no more orders can be given.
DONE WHEN:
- Checks use each order and confirm its effect; confirm the budget for a low-Leadership and a high-Leadership lord; and confirm the budget survives a reload.
- All checks pass.
- The pull request describes how a whole battle now plays, start to finish, with screenshots at 430x900.
```
### Ticket 22 · Battle recap (medium) — Claude

```text
TICKET 22 of 27: Battle recap (medium).
BRANCH: bp-22-recap from battle-plans.
DO:
1. During a plan battle, record in t.recap: each side's total health at the end of every round, the key moments from ticket 20 with their round, the orders used, and for each player regiment its job and what became of it.
2. When a plan battle ends, show a recap card before the existing result screen, on one phone screen:
   - the turning point: the round where the health balance swung most, with the moment that happened then;
   - each regiment's job and how it went: done, held, broke, destroyed, or pulled back as ordered (the full list behind a Details toggle);
   - health lost and dealt by each side, regiments destroyed, and orders used.
3. Leave room for one more line, "The steward's plan was expected to cost N health", which ticket 24 fills in.
DONE WHEN:
- A check plays a seeded plan battle and checks the recap data: the turning point round, and a result for every regiment.
- Screenshots at 430x900 of the recap, closed and with Details open, are in the pull request.
- All checks pass.
```
### Ticket 23 · Fast battle simulator (large, core) — Claude

```text
TICKET 23 of 27: Fast battle simulator (large).
BRANCH: bp-23-simulator from battle-plans.
GOAL: run a whole plan battle instantly in code, by the same rules, with no animation and no screen, for auto-resolve (ticket 24) and balance tests (ticket 25).
DO:
1. runBattleSim(t,{maxRounds:40}) takes a prepared battle (after battleSetup, with the plan from t.playerPlan or the steward's) and runs playerPlanPhase and the enemy phase with instant moves and strikes: no animateBattleMove or animateBattleStrike, no renderTactical, no save, no sound, no delays. It returns {winner, rounds, health per regimentId for each side, health lost per side, moments}.
2. Work on a deep copy of t. Many battle functions read S.tactical (canAttack, battleTerrain and others), so point S.tactical at the copy inside try/finally and put everything back afterwards, including globals such as selectedUnit.
3. Same seed and plan give the same result, and the same result as watching that battle or using Skip from ticket 19.
4. Measure time per battle in the headless browser for small (4 against 3 regiments), medium (8 against 8) and large (14 against 14) armies, and put the numbers in the pull request. The target is under 300 ms for medium. If it's slower, find the hot spots (battleMoveSearch and reachable, damage, enemyThreatMap) and cache their results within a unit's turn or a round.
DONE WHEN:
- Checks show the sim is deterministic, matches a watched battle for 5 seeds, and leaves S exactly as it was (compare JSON.stringify(S) before and after).
- The timing numbers are in the pull request.
- All checks pass.
```
### Ticket 24 · Auto-resolve uses the simulator (medium, core) — Claude

```text
TICKET 24 of 27: Auto-resolve uses the simulator (medium).
BRANCH: bp-24-auto-resolve from battle-plans.
BACKGROUND: auto-resolve is a formula on armyPower (rebuilt from regiments in ticket 8) in resolveField('auto'), resolveDefense('auto') and the province assault path in moveArmy. Lord traits add to armyPower through lordTraitPower.
DO:
1. When the player picks Auto-resolve for a battle of their own (attacking a province, a field battle, defending), build the battle as a fought one, give it the steward's plan, run runBattleSim, and apply the result through the same finish code a fought battle uses (finishTactical, finishField, finishDefense), so wounds, captures, quests, trait records and the report all work as in a fought battle.
2. Keep the formula for battles between rival houses, battles of independent officers, and the AI's odds (autoOdds, armyPower).
3. If a sim takes longer than 600 ms, use the formula for that battle and log it.
4. Gold: a fought battle keeps its gold from kills (DEV-029); auto-resolve still gets none, as today.
5. Show the recap from ticket 22 for auto-resolved battles too, with the steward's line filled in. In fought plan battles, fill in "The steward's plan was expected to cost N health" by running the sim with the steward's plan on a copy before the battle starts.
DONE WHEN:
- For the same seed, auto-resolve and a skipped plan battle with the steward's plan give the same result.
- The campaign checks with AI battles are unchanged, and the long AI campaign check is no more than 10% slower (both timings in the pull request).
- All checks pass.
```
### Ticket 25 · Balance and silly-move test (medium, core) — Claude

```text
TICKET 25 of 27: Balance and silly-move test (medium).
BRANCH: bp-25-balance from battle-plans.
DO:
1. A check 'battle plan balance' builds 30 seeded set-ups: field battles, province assaults, castle assaults and defences; even and uneven sizes; with and without cavalry and archers. For each it runs every plan and the steward's plan with runBattleSim, and reports win rate, health lost and rounds, plus the silly-move counts from t.planStats.
2. Targets:
   - in most set-ups, the best plan for that set-up loses less health than the steward's;
   - no single plan is best everywhere;
   - fewer than 1 silly move per battle on average;
   - an army with twice the enemy's strength (armyPower) wins over 90% of the time.
3. Tune only the constants in BATTLE_PLANS and REGIMENT_JOBS, the sanity rule penalties from ticket 18, and FIGHTER_WOUND_FLOOR and FIGHTER_DAMAGE_SCALE from ticket 4. Don't change other combat rules.
4. Remove ticket 8's temporary strength guard: balancedArmyStrength, and the pooled-XP rounding in strengthRegiments, so armyPower uses each regiment's own health and veterancy. Report the long AI campaign check's province changes and largest house before and after (ticket 9 left them at 388 and 47).
5. Make the check fail if silly moves rise above 2 per battle, or an army with twice the strength wins under 80% of the time.
DONE WHEN:
- The before and after table is in the pull request.
- The new check and all others pass, within the 30-minute limit of the GitHub check.
```
### Ticket 26 · Lord trait moments (medium) — Claude

```text
TICKET 26 of 27: Lord trait moments (medium).
BRANCH: bp-26-trait-moments from battle-plans.
BACKGROUND: lord traits (Scarred, Old wounds, Grudge, Upper hand, Sworn comrade) come from each lord's record; see traitBattleMods, LORD_TRAIT_NEED and LORD_TRAIT_FX. Today they only change damage by a percentage. Keep those percentages exactly as they are.
DO:
1. Grudge: if the lord the grudge is against is in the battle, your lord charges that rival once, leaving the plan for that lord only, with a banner ("Mark sees an old enemy across the field."). Spending an order holds your lord back instead.
2. Sworn comrade: the two lords' regiments try to stay within 2 tiles of each other (a small bias in the planner).
3. Upper hand: the first time that foe's regiments take damage from your lord's side, they lose extra morale once, with a log line.
4. Rival lords get the same moments against you.
5. Write the banner and log texts in the same style as ticket 20's texts.
DONE WHEN:
- A check for each trait sets up the record that earns it and confirms the moment happens once, for your lord and for a rival lord.
- The 'lord traits' check still passes, and all others.
```
### Ticket 27 · Master Orrin and the docs (small) — ChatGPT

```text
TICKET 27 of 27: Master Orrin and the docs (small).
BRANCH: bp-27-orrin-docs from battle-plans.
BACKGROUND: Master Orrin is the wizard advisor. He has six battle lessons (search for battleLessons) that point at what to tap. Mark still reviews his texts (backlog item 1), so keep them easy to find and edit.
DO:
1. Rewrite the battle lessons for the new flow: pick a plan, give one regiment a job, begin, change the speed, give an order, read the recap. Keep the campaign lessons, already reworded for regiments in ticket 12.
2. Update the 'wizard advisor' and 'wizard advisor pointing walk-through' checks where the battle lesson steps changed, so a new player can still finish every lesson by tapping only where he points.
3. README.md: a short section on battle plans and regiments, and every new check in the safety check list.
4. DEVELOPMENT_BACKLOG.md: mark row 16 implemented, with the version.
DONE WHEN:
- All checks pass.
- The pull request lists the old and new text of every battle lesson, for Mark to review.
```

## Risks and open questions

**Decisions that are yours:**

- [x] Regiments as fighters: full rebuild, with soldier counts taken out of the code (you chose this on Dec 21).
- [ ] Keep the “Take direct command” button for good, or remove it once battle plans feel right. I’d keep it at least until ticket 25.
- [ ] ChatGPT needs access to the repo that lets it push branches and open pull requests. Ticket 1 is the test of that.

**Risks I’m watching:**

- **One big file.** All the game is in `index.html`, about 2.2 MB on long lines. If ChatGPT rewrites or reformats large parts of it, I’ll send the pull request back, because that hides real changes and breaks other work.
- **The gold balance.** Pay, food and healing all change in tickets 5 and 7. The gold balance check must pass without moving its bands; if it can’t, I’ll bring you the numbers before anything is loosened.
- **The rival houses.** Tickets 8 and 9 change how the AI judges and builds armies. Ticket 8 has to match today’s strength numbers within 2%, and the long AI campaign check catches drift.
- **Old saves.** Saves convert twice: regiments are added in ticket 2, and the numbers are deleted in ticket 11. Every fixture save is loaded and played at both steps.
- **The point of no return.** Ticket 11 deletes the soldier numbers. Before it, a mistake can be fixed in place; after it, going back means undoing the whole regiment stage.
- **The enemy must not change by accident.** Ticket 16 records the enemy’s moves before the refactor and checks them after. Any difference is a stop.
- **Feeling powerless and silly AI**, the two risks from the battle diagnosis. Tickets 18, 19, 20 and 25 each carry a guard against them, and the silly-move test makes the second one a number I can track.
- **Simulator speed on phones.** If ticket 23 can’t run a medium battle in under 300 ms, auto-resolve falls back to the formula and we decide whether that’s good enough.
- **Master Orrin’s battle lessons** could break between tickets 19 and 27. Direct command keeps them working until ticket 27 rewrites them.
- **PR 33 and `main`.** Everything is built on the lord traits branch. If `main` moves on before the end, I’ll write a ticket to bring `battle-plans` up to date before the final pull request.
- **Art.** Each regiment shows as one figure using its existing art, and the plan and job badges are simple marks for now. If you want painted icons, that’s an extra ticket at the end.
- **Multiplayer.** I checked: the `multiplayer` folder is a separate server for rooms and turns and has no battle or army code, so these tickets don’t touch it.

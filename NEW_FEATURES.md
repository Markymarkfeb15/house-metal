# House Metal: prisoners and six new features

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do feature ticket N", read "Rules for every ticket", "Shared data" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This plan is kept on `main`; the work happens on the `new-features` branch.
>
> Written by Claude (project manager), 25 Dec 2026, from Mark's message that day about the six ideas he was shown: "I like all 6 and obviously people need to be able to take prisoners".

## What Mark asked for

1. **Prisoners** (his own idea): people can be taken prisoner. The rules below are Claude's proposal.
2. **Weather and night battles:** rain, snow, mist, dusk and night with torches.
3. **House Frost and House Raven swap places**, in new campaigns only.
4. **Lord duels:** the view moves in close when two lords meet.
5. **Battle goals:** hold a bridge, rescue an ally, break out.
6. **Ladders and siege towers.**
7. **Trade wagons** that bring gold along your roads and can be raided.

His standing rules hold: no grid, every soldier and lord is his own unit, tap an enemy to attack, small armies, the same economy, and campaign screens say "troops", never "soldier".

## The split

Seven tickets each. Claude takes what changes the battle engine; ChatGPT takes models, the campaign features that stand on their own, and the screens that show the new rules.

| # | Ticket | Who | Size | Needs | Batch |
| --- | --- | --- | --- | --- | --- |
| 1 | Prisoners: taking, holding and what becomes of them | Claude | Large | Nothing | 1 |
| 2 | House Frost and House Raven swap places | ChatGPT | Medium | Nothing | 1 |
| 3 | Weather and night in battle | Claude | Large | Nothing | 1 |
| 4 | Models: the prisoner, torches and a watch fire | ChatGPT | Medium | Nothing | 1 |
| 5 | Weather and time of day on the campaign screens | ChatGPT | Medium | 3 | 2 |
| 6 | Lord duels up close | Claude | Large | 1 | 2 |
| 7 | Trade wagons | ChatGPT | Large | Nothing | 2 |
| 8 | Battle goals: bridge, rescue, break out | Claude | Large | 1 | 2 |
| 9 | Battle goals: signs, marks and words | ChatGPT | Medium | 8 | 2 |
| 10 | Models: ladder and siege tower | ChatGPT | Large | Nothing | 3 |
| 11 | Climbing the walls | Claude | Large | 10 | 3 |
| 12 | Building ladders and towers during a siege | ChatGPT | Medium | Nothing | 3 |
| 13 | Balance, speed and old saves with everything on | Claude | Medium | All | 3 |
| 14 | Pictures of the new models in the game (baking and drawing) | Claude | Medium | 4, 10 | 1 and 3 |

Batch 1 is prisoners, weather and night, and the swap. Batch 2 is duels, goals and wagons. Batch 3 is ladders and towers. Each batch goes into `main` only when Mark says yes to it.

**ChatGPT's order:** 2, 4, 7, 10, 12, then 5 and 9 once Claude's tickets 3 and 8 are merged.

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Code is compact, often a whole function on one line, so find things with grep, for example `grep -n "function advance(" index.html`. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `new-features` and open a pull request into `new-features`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given.
- **Don't change the version number** in this series. Claude sets it when he merges, so our pull requests don't clash.
- Keep the code style. No new libraries, no build step, and don't reformat lines you don't need to change.
- Old saves must load and play on. New saved data gets a default when it is missing.
- The battle engine must be repeatable: `rtStep` and what it calls never read the clock, `Math.random`, the screen or the page. Random numbers there come only from `rtRand(w)`. On the campaign use `kingdomRoll(a,b)`, which gives the same answer for the same season.
- Phones first: tap targets at least 44 px, nothing that needs hover or a right click. Look at every new screen at 430 by 900.
- Campaign screens say "troops", never "soldier" or "regiment".
- Add one check to `tests/check.mjs` for your ticket, named as the ticket says, and one line about it in README.md.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with a picture of anything new on screen.
- Then comment on pull request 59 naming it, for example "Feature ticket 2 is ready: PR 145".

## Shared data

Names other tickets rely on. Add fields if you must, never rename.

- `S` is the saved game, `S.p` the provinces (`owner`, `terrain`, `b` = building levels, castle is `b[0]`, market `b[2]`), `S.armies` the armies (`id`, `owner`, `loc`, `commander`, `lordId`, `regiments`, `mp`). House 0 is always the player; `NEUTRAL` is nobody's and outlaws' land. `S.gold` is the player's gold and `S.rivalTreasury[h]` a rival's.
- `S.prisoners` (ticket 1): `[{id, kind:'lord'|'troop', by, house, name, lordId, hero, type, hp, maxHp, xp, special, i, turn, until, job}]`. `by` is the house that holds him, `house` the one he fights for, `i` the province where he is kept.
- `S.wagons` (ticket 7): `[{id, owner, path:[province, ...], at, gold, born}]`. `at` is his place in `path`.
- `t` is a battle (`S.tactical`), `t.rt` the real-time world `w`. `w.weather` is `'clear'|'rain'|'snow'|'mist'` and `w.light` is `'day'|'dusk'|'night'` (ticket 3); both are missing in a battle that began before ticket 3, which means clear and day.
- `t.ladders` and `t.siegeTowers` (tickets 11 and 12): how many the attacker brings, 0 when missing. A siege (`S.sieges`) keeps them as `z.ladders` and `z.siegeTowers`, beside `z.engines`.

## Ticket 1 (Claude): prisoners

How it plays:

**Taking them**
- A soldier who has broken and is running yields when an enemy catches him: he drops his weapon and kneels. So does one beaten below a quarter of his health, with no friend near and two enemies on him.
- A lord who falls is taken when his side loses the battle. If his army sounds the retreat while others still stand, they carry him off and he is only wounded, as today.
- Whoever wins the field keeps the enemies who yielded and gets his own back. Outlaws keep nobody; you can take outlaws.

**Holding them**
- Prisoners go to the nearest castle of the house that took them. A castle holds three troops for each of its levels; lords always find a place. Prisoners eat.
- If that castle falls, everyone in it goes free. A prisoner may slip away; a stronger castle makes that rarer. No lord is held longer than six seasons.

**What the captor can do**
- A lord: ask a ransom, exchange him for one of yours, or set him free, which brings a truce with his house.
- Troops: ransom them, take them into your ranks, put them to work for gold each season, or set them free.
- Nobody is put to death.

**Rivals do the same.** They hold your lords and troops, ask a ransom, take troops into their ranks, exchange, and take each other's lords.

Old saves: lords already held stay held, and the auto-resolve plays by the same rules.

Checks: 'prisoners in battle', 'prisoners on the campaign'.

## Ticket 2 (ChatGPT): House Frost and House Raven swap places

Branch `nf-02-frost-south`. Since v0.113.0 the snow is in the south and the north is golden, so House Frost (house 3) starts in the wrong place. In **new campaigns only**, Frost starts in the snow and Raven (house 2) in the golden north.

Today, with `startLayoutVersion` 7 (`NAMED_ISLAND_LAYOUT`):

| House | Provinces | Seat | Where |
| --- | --- | --- | --- |
| Frost (3) | 15 to 19 | 15 Thornwall | north, y 136 to 169 |
| Raven (2) | 192 to 196 | 194 Redwater | south, in the snow, y 834 to 935 |

1. Add `FROST_SOUTH_LAYOUT=8` beside the other layout numbers (search `NAMED_ISLAND_LAYOUT=7`), with `frostSouthLayout(layout)`, true from 8 on. `fresh()` makes new campaigns with layout 8. Every existing save keeps its own `startLayoutVersion` and must not change.
2. From layout 8 on, `initialCoreProvince` gives 15 to 19 to Raven and `expansionProvince` gives 192 to 196 to Frost, through `actualHouseId(house, chosen)` as the code does today. The two homelands swap owners only: names, terrain, resources, buildings and starting troops stay with the land, so neither house gets stronger or weaker by more than the land already differs. Both seats stay capitals.
3. Find every other place that ties house 2 or 3 to a province or a region and make it follow the layout: the lords' first homes, the region words in `dynasties[...]` near `eastStoneLayout(S.startLayoutVersion)` ("Southwest island crescent" is Raven's), the Dynasties screen, the story lines, and any art picked by province instead of owner. The earlier moves (Stone and Raven, Char, Dragon, Vein and Shade) show the way.
4. Neither house is playable today; leave that so.
5. Check 'frost in the south': for every playable house, a new campaign has layout 8, Frost owns exactly 192 to 196 and Raven exactly 15 to 19 at the start, each with four lords whose homes lie in their own land and at least one army there; both seats are capitals; the climate at Frost's seat is `tundra` (`climateAt(194)`); five seasons run cleanly; and every save in `tests/fixtures` loads with every province owner unchanged. A check that says something else about the start layout on purpose may be updated; say which.
6. Pictures: the whole map in a new campaign, and Frost's castle in the snow close up.

## Ticket 3 (Claude): weather and night in battle

- The weather comes from the season and the land, as the old grid battle already worked out (`fieldWeather`). The time of day comes with the battle; a march can also be timed to fall at night.
- **Rain:** arrows fly less far and hit less often, and horses lose speed. **Snow:** everyone walks slower, horses most. **Mist:** nobody sees or shoots far. **Dusk:** looks only. **Night:** short sight and poor shooting, except near a fire or a torch; each lord and every fourth man carries one.
- The rules are the same for both sides, in auto-resolve too, and are kept in one table.
- It is drawn on the field: falling rain and rings on water, snow, drifting mist, long evening light, moonlight with warm pools round the torches. It must keep 55 frames a second in the speed check.

Check: 'weather and night'.

## Ticket 4 (ChatGPT): models for the prisoner, torches and a watch fire

Branch `nf-04-prisoner-model`. Models only: don't touch `index.html`, the picture sheets or the version. The character follows "Model spec" and the rules under it in HOUSE_ART.md (same skeleton, clips `Idle` and `Walk`, house colour in materials whose names start with `House`); the props follow its ticket 12 (no skeleton, origin on the ground, y up, metres).

| File in `assets/battle3d/models/` | What | Notes |
| --- | --- | --- |
| `troops/captive.glb` | a beaten soldier of any house | Bare head, tousled hair, torn padded coat over a shirt, one sleeve ripped, empty scabbard, no weapon and no shield, rope round both wrists held in front of him. The coat is `HouseCloth`. In `Walk` he trudges with his head down and his hands together in front. |
| `troops/captive-woman.glb` | the same, a woman | same clothes, longer hair |
| `scenery/torch.glb` | a torch stuck in the ground | 1.6 m tall, iron basket, burning rag. The flame is a solid shape with a glowing (emissive) material named `Flame` |
| `scenery/torch-hand.glb` | a torch to hold | 0.7 m long, origin where the hand grips it, pointing up y, `Flame` as above |
| `scenery/brazier.glb` | a watch fire in an iron bowl on three legs | 1.3 m tall, logs and `Flame` |
| `scenery/dropped-arms.glb` | a sword, a shield and a helmet lying on the grass | 1.4 m wide, flat, shield in `HouseShield` |

- Claude gives the captive his kneeling pose with `moves.js`, so the clothes must bend at the hips and knees without tearing: check him with `node tools/battle-art/look.mjs all /tmp/look captive` and by folding both legs under him in your own tool.
- The rope must stay on the wrists when the arms move: bind each half to its own hand.
- `node tools/battle-art/check-model.mjs` passes for both captives. Props: at most 8,000 triangles and 300 KB each.
- Update `assets/battle3d/README.md` with the sources.
- Pictures: both captives from the front, side and behind and at 64 pixels tall, and the four props beside a swordsman.

## Ticket 5 (ChatGPT): weather and time of day on the campaign screens

Branch `nf-05-weather-screens`. Ticket 3 is merged into `new-features`: battles now have weather and a time of day. This ticket shows them on the campaign screens. It changes no rule.

**What is there already** (search `index.html` for these names)
- `battleSky({target, terrain, field?, defensive?})` gives `{weather:'clear'|'rain'|'snow'|'mist', light:'day'|'dusk'|'night'}` for a battle in that province this season. It is worked out from the season and the land, so the same province gives the same answer all season. Never change how it is worked out.
- `skyCard(id, t)` writes the plain line on the attack card (`#invasion`), the field battle card (`#fieldPrompt`) and the defense card (`#defensePrompt`), with the button to attack at night. The words come from `RT_SKY_TEXT`.

**Build**
1. **Signs.** Seven small painted signs, drawn by code or as one picture sheet of at most 60 KB: sun, rain, snow, mist, evening sun, moon with a torch, and a sign for "no effect". Put the right one or two in front of the line in `skyCard`, 28 px high, in the style of the other small signs on the campaign screens. The words stay, so nobody has to know the signs. The night button gets the moon.
2. **Province card.** The card of a province next to one of your armies shows the same signs with one short line, for example "Rain this season". Use `battleSky`. Nothing is shown for clear weather by day.
3. **Season report.** One line at most a season, only when it matters: rain, snow or mist in a province that you or an enemy you are at war with could attack from where the armies stand now. Say where and what it does, for example "Snow at Greycliff: everyone there is slower." Take the most threatened of your own provinces first.
4. **On the map.** Slow rain, snow or mist over the provinces that have it, from zoom 1.8 on, drawn over the land and under castles, armies, lords, names and routes. Soft edges, no hard province outline. At most 12 provinces in view at once, those nearest the middle of the screen. It moves only while the map is standing still and in view, at most 12 frames a second, and stops during a battle. It is off with the Detail switch (`toggleMapDetail`), and with reduced motion it stands still.
5. Campaign screens say "troops", never "soldiers".

**Rules**
- Don't change `RT_SKY`, `battleSky`, `fieldWeather` or anything whose name starts with `rt`.
- No save data. Everything is worked out when it is shown.
- The map speed checks must still pass unchanged.

**Check 'weather on the campaign':** the signs match `battleSky` for 40 provinces over 4 seasons on all three cards; the province card shows a line only when there is weather, evening or night; the report has at most one such line a season and never one for a province out of reach; with the Detail switch off nothing is drawn; with reduced motion two pictures a second apart are the same; drawing it adds at most 4 ms to a map frame; no figure, castle or name is covered.

**Pictures:** the attack card in rain, the defense card at night, and the map at zoom 2 and 4 with rain, snow and mist, all at 430 by 900.

## Ticket 6 (Claude): lord duels up close

When two lords reach each other, the first one to strike opens a duel: the rest keep fighting around them but leave the two alone, the view glides in close, both lords show a name and a health bar at the top, and they trade blows, parries and heavy strokes shown with ChatGPT's figures. A tap outside, or the Skip button, gives the camera back at once. It ends when one falls, yields or is dragged off by his men. "Duel view" can be switched off in View. Auto-resolve plays the same duel without a picture.

Check: 'lord duels'.

## Ticket 7 (ChatGPT): trade wagons

Branch `nf-07-wagons`. Wagons bring gold from your market towns to your capital along the roads. Rivals and outlaws can raid them, and you can raid theirs.

**Rules**
1. `S.wagons` as in "Shared data", `S.nextWagon` for ids. Missing in an old save: start with an empty list.
2. **Setting out.** At the end of a season (`wagonSeason()`, called from `advance()` right after `navySeason()`), every living house, the player included, may send one wagon, if it has fewer than 3 on the road and its last left at least 2 seasons ago. It leaves from one of its own provinces with a Market (`b[2]>0`) that is not its capital, is not under siege and has a way to the capital through its own provinces along roads or tracks (the drawn routes, `mergedRoadGeometry()`; no sea). Take the town whose last wagon left longest ago. A house whose market towns all lie on its capital sends none.
3. **Worth.** `wagonGold(from, steps) = min(120, 30 + 15*market level + 8*steps)` G. The 'gold balance' and 'long AI campaign' checks must still pass unchanged; if they don't, lower these numbers, not the checks.
4. **On the road.** A wagon moves 2 provinces a season. In the capital it pays its gold into `S.gold` or `S.rivalTreasury[owner]` and is gone. The treasury screen shows it as its own line, "Trade wagons". If a province ahead changes owner, it looks for a new way; with none, it waits.
5. **Raiding by the player.** An army of yours with at least 1 movement left, in the wagon's province or next to it, can raid a wagon of a house you are at war with. It costs 1 movement and gives you the gold. If a rival army stands in that province, the wagon is guarded: the raid is then a normal field battle against that army (`resolveField`), and the gold is yours if you win. You can't raid a house you have peace, a pact or an alliance with; the card offers to go to the Diplomacy screen instead. Never declare war by itself.
6. **Raiding by rivals.** In `enemySeason`, an army that has not moved, stands in or next to a hostile wagon's province and is not needed at a siege takes it with the chance `kingdomProfiles[h].raid * 0.5` (use `kingdomRoll`), but not when an army of the owner stands in that province. Outlaw strongholds next to a road take an unguarded wagon with a chance of 1 in 5.
7. **Escort.** An army in the same province guards the wagon. The wagon's card says so.
8. Tell the player in the season report when a wagon arrives, is sent by a new town or is lost, and who took it. At most three such lines a season.

**On the map**
9. Draw each wagon on its road between its province and the next, standing still between seasons and rolling for a moment when it moves. `wagonArt` already paints a small wagon and `roadCurve(i,j,t)` gives points on the road. Paint a better one, seen from the map's angle: a covered wagon with one horse, canvas in the owner's colour, a coin sign for the player's own. Show them from zoom 1.8 on, never over a castle or a lord. Remove `drawCivilianLife`'s wagons, so every wagon on the map is a real one.
10. A tap on a wagon opens a card: whose it is, from where to where, its gold, how many seasons are left, whether it is guarded, and the Raid button when you can. Tap target 44 px.
11. The Chronicle & treasury screen lists your wagons on the road, each with a Locate button.

**Check 'trade wagons':** a new campaign sends its first wagon by season 3 once a market stands in a second town; it arrives after the right number of seasons and pays exactly once; a raid by the player moves the gold once and costs 1 movement; a guarded one starts a field battle; a house at peace can't be raided; a rival takes an unguarded wagon in a set-up case and never a guarded one; a lost road makes it wait; an old save from `tests/fixtures` loads and plays 5 seasons; no wagon is drawn off its road.

## Ticket 8 (Claude): battle goals

The game already picks a goal for some battles ("capture", "relief", "breakthrough"), but in real time only supply and commander goals work today. This makes three of them real:

- **Hold the bridge:** at a river, whoever holds the bridge for long enough wins.
- **Rescue:** someone of yours is held in the enemy's camp on the field: a lord or troops they took earlier, if they have any, or else a local ally. Reach the camp, free them, and they fight beside you.
- **Break out:** you are surrounded and outnumbered; get your lord and half your men off the far edge.

The enemy gets orders that fit: he holds the bridge or takes it back, guards the camp, or closes the way out. Beating the whole enemy army still wins.

Check: 'battle goals'.

## Ticket 9 (ChatGPT): battle goals, signs and words

Branch `nf-09-goal-signs`. Ticket 8 is on `new-features`: some battles now have a goal. This ticket makes the goals, and the other new things in battle, easy to see and to learn. It changes no rule.

**What is there already** (search `index.html` for these names)
- `t.rt.quest` is the goal of the battle, or missing. `{kind:'bridge', x, y, rx, ry, held:[you, enemy], by}`, `{kind:'rescue', x, y, freed, who}` and `{kind:'out', zone:{x,y,w,h}, need, out, lordOut}`, in metres on the field. The seconds and distances are in `RT_QUEST`.
- `rtDrawQuest(g, t, cam)` draws a plain dashed ring or strip, `questText(t)` writes the objective line, `questWords(t, e)` the banners, `t.questText` the line in the battle report, `rtQuestFocus()` moves the view to the goal. `rtToScreen(x, y, cam, height)` turns metres into screen points.
- `w.duel` is a lord duel, with its panel `#rtDuel`; `u.yielded` is a soldier who gave himself up; `battleSky` and `RT_SKY_TEXT` are the weather.

**Build**
1. **Signs on the field**, in `rtDrawQuest`, all standing upright over the spot like the "+3 G" signs, 26 px high whatever the zoom:
   - bridge: a pole with a banner in the colour of whoever holds it now (`by`), plain cloth when nobody or both do, and round its foot the ring that is there, filled once for you and once for the enemy (two half rings, yours left);
   - rescue: a small key over the camp, and the ring that fills while your troops free the captives;
   - break out: three arrows along the strip that point off the field, brighter one after another; with reduced motion all are lit;
   - each sign fades to half when a figure stands behind it.
2. **Arrow at the edge.** When the goal is out of view, a small arrow with the same sign at the edge of the field points to it. A tap on it does what `rtQuestFocus` does. Tap target 44 px. Never under the minimap, the Pause button, the duel panel or the gold line.
3. **The objective line.** The text at the top is too long on a phone. Give it a heading of two or three words ("Hold the bridge"), a small meter for each side in the bridge goal, "2 of 4 through" for breaking out, and "or beat their whole army" in small print once. The "Show me where" button stays, smaller, on the same line. At 430 px wide the whole block takes at most 84 px.
4. **Before the battle.** During the setup phase the same block is there, and the sign is on the field.
5. **The battle report.** A small sign in front of the goal's line and in front of the prisoners' line.
6. **Lessons from Master Orrin** (the `lessons` list, and `lessonsFor` or whatever chooses them): four short ones, each shown once, the first time the thing happens: prisoners ("They kneel, they are yours if you hold the field"), weather and night, a duel (what Press, Steady and Guard do) and a battle goal. Two sentences each at most. They wait until the battle is paused or over, and never cover the field during a fight. An old save gets them too.
7. Battle words say "troops", never "men". Change the words I left in this series that say otherwise.

**Rules:** don't change `RT_QUEST`, `RT_DUEL`, `RT_SKY`, `PRISON` or how anything is decided. Drawing the signs adds at most 0.3 ms a frame in the 'real-time speed' check.

**Check 'goal signs':** for each goal the sign is drawn where the goal is, at three zooms, at the same height; the bridge banner's colour follows `by`; the arrow shows only when the goal is out of view and a tap brings it into view; the block is at most 84 px high at 430 and at 390 px wide; each lesson comes once and never while the fight runs; an old save gets them.

**Pictures:** each goal at 430 by 900, the arrow at the edge, the report, and the four lessons.

## Ticket 10 (ChatGPT): models for the ladder and the siege tower

Branch `nf-10-siege-models`. Models only, as in ticket 4. They stand against ChatGPT's own `scenery/wall.glb` (5 m tall, 2 m thick), so try them there.

| File in `assets/battle3d/models/scenery/` | What | Notes |
| --- | --- | --- |
| `ladder.glb` | a scaling ladder standing against a wall | 6 m long, 0.7 m wide, rough poles, lashed rungs, two iron hooks at the top. Leans at 70 degrees with its foot at the origin and its head toward +z, so that it rests on a wall 5 m tall |
| `ladder-carried.glb` | the same ladder lying flat | origin at its middle, 1 m above the ground, along z, as two men carry it |
| `siege-tower.glb` | a siege tower on four wheels | 7.5 m tall, 3.2 m square, front toward +z. Rough planks, wet hides nailed on the front and the sides in patches, an inside stair seen from behind, a fighting deck with a low wall on top, a banner in `HouseCloth`. A drawbridge at 5 m on the front. Clips: `Idle`, `Walk` (wheels turning, a slight sway) and `Attack` (the drawbridge falls forward onto a wall, 1 second, and stays down) |
| `siege-tower-broken.glb` | the same tower wrecked | leaning, half burnt, wheels off, at most 4 m tall |
| `wall-walk.glb` | a piece of wall seen with its walkway | the same size and stone as `wall.glb`, repeats without a seam, with a flat walk 1.4 m wide behind the battlements where a man can stand at 4 m, and a wooden stair on the inside of one version named `wall-walk-stair.glb` |

- Triangles: ladders 6,000, tower 40,000, wall pieces 15,000. Size: 300 KB, 1.2 MB, 700 KB.
- The game sees them from about 37 degrees above and from five sides, so the back and the top matter as much as the front.
- `field-siege` pieces are photographed as in `tools/battle-art/still-sets.mjs`; Claude does that.
- Pictures: each from the front, the side, behind and at the game's angle, and the tower with its bridge down on `wall.glb` with a swordsman on the bridge.

## Ticket 11 (Claude): climbing the walls

Men carry ladders to the wall and climb them one at a time; a siege tower rolls up slowly, drops its bridge and lets them over two at a time. Defenders on foot run to that spot to throw them back and can push a ladder over. Oil and arrows hit climbers hardest. Taking the wall lets the attackers open a gate from the inside. Rivals bring ladders and towers too.

Check: 'climbing the walls'.

## Ticket 12 (ChatGPT): building ladders and towers during a siege

Branch `nf-12-siege-works`. The campaign side only; the battle uses it from ticket 11 on.

1. A siege (`S.sieges`, see `siegeAction` and `beginSiege`) can build **ladders** for 60 G each, at most 4, ready next season, and **siege towers** for 220 G each, at most 2, ready after 2 seasons. A forest province next to the camp or under it makes both a fifth cheaper. Keep what is finished in `z.ladders` and `z.siegeTowers`, and what is being built in `z.works:[{kind:'ladder'|'tower', left}]`, counted down in `siegeSeason`.
2. The siege card shows a small row for each: a painted picture, how many stand ready, how many are being built and for how long, the price, and a Build button of at least 44 px that is grey with the reason when you can't.
3. `startTactical` copies them into the battle: `ladders:armySiege(a)?.ladders||0, siegeTowers:armySiege(a)?.siegeTowers||0`. A battle without a siege brings none. After an assault that fails, half of each are left, rounded down. If the siege is lifted, they are gone.
4. **Rivals** build them too, in `rivalSiegeSeason`: one ladder a season while their treasury holds 400 G or more, and a tower in the third season of a siege with 900 G or more, at the same price and within the same limits. When such a siege turns into an assault on the player (`S.defenseQueue.push` there), put `ladders` and `siegeTowers` on that entry, and `resolveDefense` copies them into the battle.
5. The defender's card (`showDefense`) says what the attackers bring, for example "They bring 3 ladders and a siege tower."
6. Prices, times and limits stand in one table, `SIEGE_WORKS`.
7. **Check 'siege works':** prices, limits and times; the forest price; they reach `S.tactical`; half are left after a failed assault; a lifted siege loses them; a rival siege builds within its treasury; an old save with a siege under way loads and builds.

## Ticket 13 (Claude): balance, speed and old saves

A long rival campaign with everything on, battle length and odds, frames a second on a slowed machine, and every old save. Also Mark's phone notes, if he has any by then.

## Ticket 14 (Claude): the new models in the game

Bake and draw ChatGPT's models from tickets 4 and 10 as soon as each is merged. Until then the game uses simple stand-ins.

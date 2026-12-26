# House Metal: named veterans and signal beacons

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do veteran ticket N", read "How it plays", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. The work happens on the `veterans` branch.
>
> Written by Claude (project manager), 26 Dec 2026. Mark that morning: "I love the named veterans and signal fires idea".

## How it plays

These are Claude's defaults. Mark can change any of them.

### Named veterans

- **A troop who survives three battles earns a name**, for example "Garrick Wallbreaker" or "Hilda the Unbroken". The name fits the face (each troop type has one woman among its four faces) and the way he earned it: storming a castle, holding one, a night fight, coming out almost dead, or the place.
- **What counts:** every battle fought to its end with the troop on the field, won or lost, by his own lord, an officer or the garrison, played or auto-resolved. A battle that was called off counts for nobody. Drilling and sieges without a fight don't count.
- **What it brings:** 10% more maximum health, once. He heals into it like any wound.
- **He stays the same man:** name and count belong to the one troop, like his face, level and wounds. They go with him from garrison to army to reserve, into captivity and back, and into the save.
- **Rivals too**, by the same rule. A captured veteran keeps his name, and if he joins you he brings it.
- **Outlaws and hired companies** earn no names.
- Old campaigns load as they are. Everybody starts counting from now.

### Signal beacons

- **Where:** on a hilltop in every province of a house that borders on land it doesn't hold, and at every castle. The hill belongs to the land; nothing is built, bought or saved.
- **What lights one:** an army that crosses the border. That is an army that lays siege, an attack that waits for your defense, or a raid. Outlaw bands count as armies. The fire burns as long as the enemy is in the province; after a raid it burns for that season.
- **The alarm runs from hill to hill:** the beacons between the invaded province and the capital light one after the other.
- **Rivals have them too:** when you cross their border, their fires light.
- **It only warns.** Beacons add no troops, no gold and no other bonus.

## The split

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | The rules for named veterans: counting, names, the bonus, rivals, prisoners, saves | Claude | Large | Nothing |
| 2 | Models: three beacons on their hills | ChatGPT | Medium | Nothing |
| 3 | Veterans in battle: the name over his head, his fall, the report | Claude | Medium | 1 |
| 4 | Veterans on the campaign screens and Master Orrin's lesson | ChatGPT | Large | 1 |
| 5 | Beacons on the map: places, what lights them, the fire and the chain | Claude | Large | Nothing; 2 for the final pictures |
| 6 | The alarm on screen: the strip that says where, the beacon's card, Master Orrin's lesson, README | ChatGPT | Medium | 5 |
| 7 | Balance, speed, pictures and tests | Claude | Medium | All |

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `veterans` and open a pull request into `veterans`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. **Don't change the version number.** The model ticket doesn't touch `index.html`.
- Original work only. Campaign screens say "troops", never "soldier". Plain ASCII quotes in code, and no libraries.
- "Veteran" is already the word for an experience rank (Recruit, Seasoned, Veteran, Elite). On screen call these men **"named veterans"**, never only "veterans".
- Phones first: tap targets at least 44 px, small files. Look at every new screen at 430 by 900.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with pictures.
- Then comment on pull request 59 naming it, for example "Veteran ticket 2 is ready: PR 180".

## Ticket 2 (ChatGPT): three beacons

Branch `vet-02-beacons`.

1. `assets/battle3d/models/scenery/beacon-timber.glb`, `beacon-stone.glb`, `beacon-cairn.glb`, each on its own small grassy or rocky hilltop, 6 to 7 m across and 7 to 9 m to the top of the woodpile:
   - `timber`: a log platform on four braced legs with a ladder and a tall stack of firewood, for plains and woods;
   - `stone`: a low round stone tower with an open iron fire basket on top, piled with wood, for hills and castles;
   - `cairn`: a stepped cairn of rough stones with a fire bowl, half in snow, for mountains and the cold south.
2. Unlit. The game draws the flames, the glow and the smoke itself. Give each an empty node named `Fire` at the middle of the woodpile's top, and write its height and offset in the README.
3. Prop rules as in ticket 12 of HOUSE_ART.md: no skeleton, origin on the ground, y up, metres, Meshopt, at most 10,000 triangles and 300 KB each. One small pennant in a `House...` material, so that you can see whose it is.
4. The map pictures in one sheet, `assets/battle3d/still/campaign-beacons.webp` with its mask and `.json`: `timber-0`, `timber-1`, `stone-0`, `stone-1`, `cairn-0`, `cairn-1` (two facings, as in `campaign-specialties`). Add the set to `tools/battle-art/still-sets.mjs`, run the maker for `still/index.js`, and keep the sheet and mask under 160 KB together.
5. **Outlines first:** at 28 pixels wide it must read as a beacon, not as a watchtower or a house: the woodpile is the biggest thing on it.
6. A check for the three models and the sheet, and `assets/battle3d/README.md`. Pictures: the three side by side, large, and at 28 pixels on grass, snow and rock.

Don't draw them in the game: ticket 5 does.

## Ticket 4 (ChatGPT): named veterans on the campaign screens

Branch `vet-04-screens` from the latest `veterans`. The rules are there; use these and don't write numbers into any text yourself (they come from `VETERAN`):

- `r.vet` is there when a troop has a name: `{name, turn, i}` (the season and the province where he earned it). `r.fights` is his count of battles, absent for none.
- `troopFights(r)` gives the count; `VETERAN.fights` is what he needs; `VETERAN.health` is the bonus.
- `veteranStory(r)` gives one sentence, for example "Earned his name at Crowfield in autumn of year 3." without a pronoun guess: use it as it is.
- `namedVeterans(0)` gives `[{r, holder, where}]` for all of yours, the longest serving first.

1. **Troop cards** (`campaignRegimentCard`, and the short rows of `campaignRosterInline`): the name on top in gold with a small laurel, the troop type under it. A troop without a name shows its battles in the full card: "1 of 3 battles for a name".
2. **Where troops are picked** (Choose troops, reserves, transfers): the name shows there too, so you don't leave a named veteran behind by mistake.
3. **A roll of named veterans** in Royal council, beside Prisoners: every one with face or portrait, name, type, level, health, battles, where he is and `veteranStory`. A tap goes to his army or castle. An empty roll says how a troop earns a name.
4. **Prisoners:** a named one is listed by his name (`q.vet`).
5. **Master Orrin** explains it once, when your first troop earns a name, in two short sentences.
6. A check for the cards, the roll and the lesson.

## Ticket 6 (ChatGPT): the alarm on screen

Branch `vet-06-alarm` from the latest `veterans`, when the queue says so. Use:

- `beaconAlarms(0)` gives `[{i, by, army, kind}]` for your lands: province number, the house that crossed (or `NEUTRAL` for outlaws), the army's number or `null`, and `siege`, `attack` or `raid`.
- `beaconWords(alarm)` gives one sentence, for example "House Crimson lays siege to Crowfield."
- `showBeacon(i)` moves the map there and plays the chain of fires.
- `openBeacon(i)` is called when a beacon is tapped; Claude leaves a plain card there for you to finish.

1. **A strip on the campaign map** when at least one of your fires burns: a small flame, `beaconWords` of the newest, "and 2 more" if there are more, and a button "Show me" that calls `showBeacon`. It closes with a tap, stays closed for the same alarms, and comes back when a new one lights. It never covers the buttons at the top or the bottom.
2. **The beacon's card:** whose it is, burning or not and why, and one line on what a beacon does.
3. **The season report** names the provinces whose fires were lit.
4. **Master Orrin** explains the fires once, the first time one of yours burns, in two short sentences.
5. A section in `README.md` for both features.
6. A check for the strip, the card and the lesson.

## Tickets 1, 3, 5 and 7 (Claude)

1. Counting in every battle that ends, rival battles that are only reckoned included; names drawn from the troop's own number so that they never change; no two alike in one house at the same time.
3. The name stands over his head in battle, gold for yours and in the house's colour for a rival's; the battle text and the report call him by it; his fall is told.
5. One clear hilltop for each province, chosen once. Unlit beacons are quiet; fires show at every zoom. The living layer moves the flames, and a still flame is drawn for those who switched movement off.
7. Mirror battles with and without named veterans, long campaigns with rivals only, and the time a map frame takes.

## Merging

Claude reviews each pull request against its ticket and merges it into `veterans` when the checks pass. `veterans` goes into main only on Mark's word.

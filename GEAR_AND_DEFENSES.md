# House Metal: troop gear and castle defenses

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do gear ticket N", read "How it plays", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This plan is kept on `main`; the work happens on the `gear-defenses` branch.
>
> Written by Claude (project manager), 25 Dec 2026, from Mark's pick that evening: "I like 1 and 2" (troop gear, castle defenses).

## How it plays: troop gear

Today the Armory only adds Defense. Now it also makes gear that changes how a troop type fights.

- Every troop type has **two pieces of gear to choose from and carries one**. The choice holds for the whole house, like the Armory's Defense: every troop of that type has it, new ones too.
- The best Armory in the house decides **how many troop types may have gear**: one at Armory I, two at II, and so on; Armory VI covers all seven. So a house has to choose whom it arms. If the Armory is lost, the types armed last put their gear away until it is back.
- A piece costs **twice what one troop of that type costs** and is ready next season. Changing a type to its other piece costs the same again. A type can hand its gear in for nothing, which frees the place for another type.
- Rivals do it too, by the same rules, and pick by their own temper. The attack card says what the enemy carries.
- Outlaws have no gear. Special units get the rule of their type's gear and keep their own look.

| Type | First piece (A) | Second piece (B) |
| --- | --- | --- |
| Swordsman | **Tower shields:** arrows and bolts do half damage to them; they walk a little slower | **Greatswords:** hit a fifth harder; without a shield arrows hurt them more |
| Spearman | **Barbed spears:** the wound bleeds for four seconds | **Long pikes:** reach farther, so they strike first and over a friend's shoulder |
| Archer | **Fire arrows:** set whoever they hit on fire, and rams and siege towers too; not in rain or snow | **Bodkin arrows:** hit a little harder and go through half of the target's armor |
| Cavalry | **War lances:** the first blow after a gallop hits much harder | **Horse armor:** a third less damage from arrows and spears; a little slower |
| Battle mage | **Storm staffs:** the bolt leaps on to a second enemy close by | **Ward stones:** friends close by take less from arrows and magic |
| Axeman | **Throwing axes:** throws an axe on the way in, and again every few seconds | **Great axes:** the swing also hits a second enemy beside the first |
| Maceman | **Breaching hammers:** break gates twice as fast, and every blow staggers for a moment | **Flanged maces:** every blow dents armor, so the man they hit takes more from everyone |

## How it plays: castle defenses

A castle can build works that buy its defenders time. They stay with the castle, whoever takes it.

- **Spiked ditch** (castle level 2): a ditch full of stakes along the whole front. Attackers cross it slowly and the stakes wound them, horses twice as much. A ram or a siege tower stops at the edge until its crew has filled a crossing, about eight seconds.
- **Moat** (castle level 3): deep water in place of the ditch. Attackers wade through it very slowly, and there they can't hide from arrows. The bank behind it is soft, so ladders take longer to set up and are pushed over sooner. Filling a crossing for a ram or a siege tower takes about twenty seconds. In snow the moat is frozen and stops nobody.
- **Second gate** (castle level 3): behind every gate stands an iron one. When the first gate falls, or is opened from the inside, the second still has to be broken.
- A castle has either the ditch or the moat, not both. Where a crossing has been filled, everyone walks over it.
- The same rules hold for the player's castles, for rivals' castles and for auto-resolve.

All numbers are a starting point; Claude balances them in ticket 8.

## The split

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | Gear: the rules, in battle and on the campaign, rivals, old saves | Claude | Large | Nothing |
| 2 | Models: the fourteen pieces of gear on your seven troop models | ChatGPT | Large | Nothing |
| 3 | The Armory's gear screen, and gear on the troop cards | ChatGPT | Medium | 1 |
| 4 | Gear in the pictures: figures, fire arrows, thrown axes, lightning | Claude | Large | 1, 2 |
| 5 | Ditch, moat and second gate in battle | Claude | Large | Nothing |
| 6 | Building the defenses on the campaign, prices, rivals | ChatGPT | Medium | Nothing |
| 7 | Models: stakes, moat edge, crossings, the second gate | ChatGPT | Medium | Nothing |
| 8 | The defenses in the pictures; balance of everything; auto-resolve | Claude | Large | 5, 6, 7 |

Until the models are merged the game draws simple stand-ins.

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Code is compact, often a whole function on one line, so find things with grep. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `gear-defenses` and open a pull request into `gear-defenses`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. **Don't change the version number.**
- Keep the code style. No new libraries, no build step, and don't reformat lines you don't need to change.
- Old saves must load and play on. New saved data gets a default when it is missing.
- The battle engine must be repeatable: `rtStep` and what it calls never read the clock, `Math.random`, the screen or the page. On the campaign use `kingdomRoll(a,b)`.
- Phones first: tap targets at least 44 px, nothing that needs hover or a right click. Look at every new screen at 430 by 900.
- Campaign screens say "troops", never "soldier" or "regiment".
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with a picture of anything new.
- Then comment on pull request 59 naming it, for example "Gear ticket 2 is ready: PR 155".

## Ticket 2 (ChatGPT): the gear on your seven troop models

Branch `gear-02-models`. Add the gear to your own models in `assets/battle3d/models/troops/`: `swordsman`, `spearman`, `archer`, `cavalry`, `mage`, `axeman` and `maceman`. Models only: don't touch `index.html`, the picture sheets or the version.

1. **Which parts show** follows from the start of a node's name, as with `Tier0`, `Tier1` and `Tier2`:
   - `GearA ...` shows only with the type's first piece, `GearB ...` only with its second.
   - `NoGearA ...` is hidden when the first piece is carried, `NoGearB ...` when the second is, `NoGear ...` with either. Rename today's weapon or shield parts this way where a piece replaces them, for example `NoGearB Arming sword polished blade`.
   - Everything else stays as it is. **Without gear the model must look exactly as it does today.** Gear has no armor tiers of its own.
2. The pieces, on the same hand or arm as the part they replace, so that every battle move still works:

| Model | `GearA` | `GearB` |
| --- | --- | --- |
| `swordsman` | tower shield: a tall curved rectangle from shin to chin, about 1.25 by 0.65 m, iron rim, house colour on its face | a two-handed greatsword, 1.5 m, broad blade; no shield |
| `spearman` | the same spear with a broad barbed head, two hooks each side, a red cloth tied below it | a pike 3.2 m long with a narrow steel point; the round shield stays |
| `archer` | a brazier-pot hung at the belt with a small flame (`Flame`, as in `brazier.glb`), arrowheads wrapped in cloth in the quiver | long steel-headed arrows with white feathers in a bigger quiver, an iron bracer |
| `cavalry` | a heavier lance with a wide steel head, a round hand guard and a house pennant | plate on the horse's head and neck and a padded skirt over chest and rump, house colour on the skirt |
| `mage` | a staff head of two copper prongs with a pale blue spark between them (`Flame` material, blue) | a ring of standing rune stones hung from the shoulders and a flat round stone on the staff |
| `axeman` | two small throwing axes in the belt and one on his back; the big axe stays | a longer axe with two broad blades |
| `maceman` | a long two-handed hammer with a square iron head and a spike; no shield | a mace with six big bright flanges, and a heavier shield rim |

3. Readable when small: each piece has to be told apart from the plain troop by outline at 64 pixels tall, seen from about 37 degrees above. Make new parts about 15 percent larger than life, and bright steel, not black.
4. At most 20,000 triangles and 600 KB more in each file. Everything together must still pass `node tools/battle-art/check-model.mjs <file>`; if a limit there is in the way, raise it for troops only and say so.
5. Let the checker also test that each of the seven has at least one `GearA`, one `GearB` and that hiding all gear leaves a weapon.
6. Pictures in the pull request: every type plain, with A and with B, in a row, large at the game's angle and once at 64 pixels tall.
7. Update `assets/battle3d/README.md`.

## Ticket 3 (ChatGPT): the Armory's gear screen

Branch `gear-03-screen`. **Wait until ticket 1 is merged**; the queue will say so. The rules are all there, so this ticket only shows them and never works anything out for itself:

- `TROOP_GEAR[type]` holds the two pieces `{key,name,text}`; `gearSlots(h)` how many types may have gear, `gearOf(h,type)` the piece they carry now or null, `gearComing(h,type)` what is being made, `gearCost(type)`, `gearOrderBlock(type,key,h)` the reason it can't be ordered or `''`, `buyGear(type,key)` for the player's button, and `dropGear(type)` to hand the gear in (free, the place goes to another type).

1. A section **Troop gear** on the settlement screen of every castle or village of yours with an Armory, below the defenses. A line on top: "Armory III · gear for 3 troop types · 2 chosen". One row for each of the seven types that the player has or can recruit first, the others below; each row with the troop's portrait and its two pieces side by side as cards: a painted picture of your own, the name, the rule in the words of `text`, the price, and a button of at least 44 px (Make, Change, In use, Ready next season), and a small Hand in button on a type that has gear, grey with the reason when it can't be pressed.
2. The troop cards (`campaignRegimentCard`, `soldierCardStats`) name the gear in one short line.
3. A lesson for Master Orrin when the first Armory is finished, in the style of his others.
4. **Check 'gear screen':** the section, the buttons and their reasons, what a press costs and changes, the words, and the size of the buttons at 430 by 900.

## Ticket 6 (ChatGPT): building the defenses on the campaign

Branch `gear-06-castle-works`. The campaign side only; the battle uses it from ticket 5 on. It works like your siege works (`SIEGE_WORKS`, `siegeWorksMarkup`), but for the castle's owner.

1. One table, `CASTLE_WORKS`: `ditch` 180 G, 1 season, castle level 2; `moat` 450 G, 2 seasons, castle level 3, and 330 G if the castle already has the ditch, which it replaces; `inner` (second gate) 320 G, 2 seasons, castle level 3. Only a castle (`isCapital(i)`) with `p.b[0]` at that level.
2. Kept on the castle as `p.works={ditch:true,...}` and what is being built as `p.workDue={kind,left,by}`, one at a time. Count it down once a season in a function `castleWorksSeason()` called in `advance()` next to `oilSeason()`. While the castle is besieged nothing new can be ordered and building stands still. If the castle changes hands, finished works stay and an unfinished one is lost. An old save has none.
3. `castleWorkLoad(p)` returns `{ditch,moat,innerGate}` as booleans, never ditch and moat together. `startTactical` and `resolveDefense` spread it into the battle exactly where they set `oil`; an open settlement, a raid and an army met on the march bring none.
4. A row for each work on the settlement screen, right after the boiling oil (`oilPanel`): a painted picture of your own, the name, what it does in one short sentence from "How it plays", price and time, and a Build button of at least 44 px that is grey with the reason when it can't be pressed. A finished work says so. The moat's row says that it freezes in snow.
5. The attack card (`showInvasion`), the siege card (`siegeControls`) and the defense card (`showDefense`) name the works, in the way `oilWarning` does, for example "The castle has a moat and a second gate."
6. **Rivals** build them, at the same prices and times: one at a time for each house, when its treasury holds 1,100 G or more, first at a castle that borders a house it is at war with, otherwise at its capital; which one it builds first follows from `kingdomRoll`. Not more than one new work for each house every six seasons. (900 G and four seasons at first; in 60 seasons that put works on 37 castles, now on about 30.)
7. Battles between rivals are worked out by strength, so there the works count as a factor on the defenders: `castleWorksFactor(i)`: ditch 1.05, moat 1.1, second gate 1.08, multiplied. Use it where `towerAutoFactor(i)` is used.
8. **Check 'castle works':** prices, levels and times; the moat replaces the ditch; nothing under siege; what a new owner keeps; they reach `S.tactical` for both sides; rivals within their treasury; old saves; the words on the three cards; button sizes at 430 by 900.

## Ticket 7 (ChatGPT): models for the defenses

Branch `gear-07-defense-models`. Models only, in `assets/battle3d/models/scenery/`. Prop rules as in ticket 12 of HOUSE_ART.md: no skeleton, origin on the ground, y up, metres, original work, Meshopt. Same stone, wood and iron as your `wall.glb`, `gate-closed.glb` and `oil-cauldron.glb`; try them together. +z is the side the attackers come from.

| File | What | Notes |
| --- | --- | --- |
| `ditch-stakes.glb` | a piece of ditch 2 m long (along x) and 3 m wide (along z) | two rows of thick sharpened stakes, 1.1 to 1.5 m, leaning toward +z, pale cut points, a few broken; low earth lips at both edges. No ground plate: the game paints the ditch itself. Repeats along x without a visible seam; a second, different version `ditch-stakes-b.glb` |
| `moat-edge.glb` | the stone edge of a moat, 2 m long (along x), 0.7 m wide, at most 0.4 m high | rough blocks, some moss, a tuft of reeds; repeats along x; a second version `moat-edge-b.glb` |
| `crossing.glb` | a crossing thrown over ditch or moat | 4.4 m wide (along x), 4.6 m long (along z), 0.35 m high: bundles of brushwood and earth with rough planks on top, ragged ends |
| `crossing-half.glb` | the same half finished | bundles thrown in, a few planks, reaching 2 m from the +z side |
| `gate-inner-closed.glb` | the second gate | the same width and place as `gate-closed.glb`: a heavy iron portcullis in a low stone frame, 3.6 m tall, light showing through the bars |
| `gate-inner-broken.glb` | the same, broken in | bars bent and torn, half fallen inward |

- Triangles at most: stakes 6,000, edges 3,000, crossings 8,000, gates 15,000. Size at most: 200 KB, 120 KB, 250 KB, 400 KB.
- The game sees them from about 37 degrees above and turned by 90 degrees either way (the wall runs up and down the screen), so the top, the back and both sides matter as much as the front.
- No water and no snow: the game draws those.
- Update `assets/battle3d/README.md`, and add the files to the check that measures ladders, the siege tower and the oil models, with the limits above.
- Pictures: each from the front, the side, behind and at the game's angle; six pieces of ditch in a row before `wall.glb` and `gate-closed.glb` with a swordsman in it; the same with the moat's edge; and both second gates behind `gate-broken.glb`.

## Tickets 1, 4, 5 and 8 (Claude)

1. `TROOP_GEAR` and `GEAR_STORE`, the house's choices in `S.gear`, `unit.gear` in battle (`rtGear`), what each piece does, rivals, the attack card's line, checks.
4. The picture maker shows and hides the gear nodes; a sheet for every piece at armor tiers 1 and 2; burning arrows, burning men, thrown axes, a leaping spark, blood from a barbed wound.
5. `t.ditch`, `t.moat` and `t.innerGate` become a belt before the wall and a second life for each gate; crossings; both sides' armies know how to deal with them; words on the screen; checks.
8. Painted ditch, water and ice with ticket 7's pieces; balance of gear and defenses with many simulated battles; auto-resolve and speed.

## Merging

Claude reviews each pull request against its ticket and merges it into `gear-defenses` when the checks pass. `gear-defenses` goes into main only on Mark's word.

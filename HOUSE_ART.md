# House Metal: art, animation and special units plan

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do ticket N", read "Rules for every ticket", "Model spec" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This file is the plan and is kept on `main`; the work itself happens on the `house-art` branch.
>
> Written by Claude (project manager), 24 Dec 2026, from Mark's request that day: better campaign map art, ChatGPT's characters in the game, better maps and visuals in battle, walking, attacking and dying for every character, and a special unit with its own art for every house, with the work split about evenly. Mark left the split to Claude.

## Goal

- **Battles look like Age of Empires II.** Every lord and soldier on the battlefield is a real 3D character seen from the tilted overhead view, and walks, attacks and falls in the direction he faces.
- **ChatGPT's 60 lords fight in battle**, not only walk on the campaign map.
- **Every house has a special unit** with its own model and its own strength in battle.
- **The battlefield and the campaign map** look richer: ground, light, trees, buildings, castles, mountains and sea.

## How the characters get into battle

Age of Empires II made its soldiers in 3D and then took pictures of them from every side. We do the same.

1. ChatGPT makes a 3D model (`.glb`) with the shared skeleton. It needs only `Idle` and `Walk`.
2. `tools/battle-art/moves.js` (Claude, ticket 1) gives any figure with that skeleton its battle moves: slash, thrust, shoot, cast, punch, being hit and falling. This already works on ChatGPT's lords.
3. The picture maker (ticket 1) photographs each figure in five directions (the other three are mirrored) and packs the pictures into one small `.webp` sheet with a `.json` beside it.
4. The game downloads only the sheets a battle needs. No 3D runs during a battle, so an iPhone keeps its speed.

House colours are added in the game, so one soldier model serves all 15 houses.

## The split

Eight tickets each. ChatGPT makes the models and buildings; Claude makes the moves, puts everything in the game, writes the special units' rules, and paints the ground and the map.

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | Battle moves and the picture maker | Claude | Large | Nothing |
| 2 | Six foot soldiers in 3D | ChatGPT | Large | Nothing |
| 3 | ChatGPT's 60 lords in battle | Claude | Large | 1 |
| 4 | Cavalry in 3D | ChatGPT | Large | 2 |
| 5 | 3D soldiers in battle, in house colours | Claude | Medium | 2, then 4 |
| 6 | Special units, houses 0 to 4 | ChatGPT | Large | 4 |
| 7 | Special unit rules, recruiting and rival use | Claude | Large | 3 |
| 8 | Special units, houses 5 to 9 | ChatGPT | Large | 6 |
| 9 | Battlefield ground, water and light | Claude | Large | 3 |
| 10 | Special units, houses 10 to 14 | ChatGPT | Large | 8 |
| 11 | Battle effects: sparks, dust, spells, blood and bodies | Claude | Medium | 9 |
| 12 | Battlefield scenery: trees, buildings, castle pieces, siege engines | ChatGPT | Large | 10 |
| 13 | Campaign land, mountains, forests and sea | Claude | Large | 11 |
| 14 | Campaign castles and towns for every house | ChatGPT | Large | 12 |
| 15 | Campaign figures: lords who fight and fall, marching armies, speed on phones | Claude | Medium | 13 |
| 16 | Brigands, officers and outlaw chiefs in 3D | ChatGPT | Medium | 14 |

**What Mark sees first:** ticket 3, ChatGPT's lords walking, swinging and falling in battle.

## The house special units

The names come from the game's own house traditions. A special soldier is an elite soldier of a type the game already has, so weapon matchups, plans and saves keep working. The rule in the last column is Claude's ticket 7. Mark can change any of these.

| House | Special unit | Fights as | What the model shows | What he does in battle |
| --- | --- | --- | --- | --- |
| 0 Metal | Iron Guard | Axeman | Heavy dark iron plate, horned great helm, tall iron shield, broad axe, purple tabard and short fur collar | Takes a quarter less damage from the front |
| 1 Crimson | Crimson Knights | Cavalry | Barded warhorse, crested helm, long lance with a red pennant, red caparison | The first hit after a gallop does much more damage |
| 2 Raven | Blackfeather Marksmen | Archer | Black feathered cloak, beaked half-mask, tall dark bow, big quiver | Shoots farther than any other archer |
| 3 Frost | Frost Shieldguard | Spearman | Fur mantle, round-topped tower shield rimmed with pale steel, ice-blue cloth, long spear | Friends beside him take less damage from arrows |
| 4 Thorn | Briar Longbows | Archer | Green hood, antler clasp, leaf-edged cloak, longbow taller than he is | His arrows slow whoever they hit |
| 5 Sun | Golden Cataphracts | Cavalry | Horse and rider both in gilded scale armor, sun-disc helm, heavy two-handed lance | Far tougher, and arrows do half damage |
| 6 Dragon | Ember Archmages | Battle mage | Long magenta robe with scaled shoulder plates, brass dragon-head staff with a glowing ember | His fire burns everyone near the target |
| 7 Moon | Moonweavers | Battle mage | Pale silver-blue robe, crescent headpiece, staff topped with a crescent moon, long trailing sleeves | Friends near them slowly recover health |
| 8 Wolf | Wolf Berserkers | Axeman | Wolf pelt with the head as a hood, bare arms with war paint, an axe in each hand | Attacks faster the more he is hurt |
| 9 Crown | Royal Blades | Swordsman | Polished silver plate, white and grey surcoat, winged helm, ornate longsword and kite shield | Friends near him don't lose their nerve |
| 10 Stone | Stoneward Archers | Archer | Green and grey, stone-studded pauldrons, wide-brimmed helm, thick recurve bow, a standing shield on his back | Shoots faster once he has stood his ground |
| 11 Char | Cinder Mauls | Maceman | Black chainmail, red standard on his back, two-handed maul with a glowing ember head | Breaks armor, and breaks gates twice as fast |
| 12 Ashborne | Shadowblades | Swordsman | Hooded, black and burnt orange, face wrapped, two curved short blades | Enemies can't pick him out from afar until he strikes, and his first strike is deadly |
| 13 Vein | Copperhand Crossbows | Archer | Blue-grey coat with copper gauntlets and plates, heavy copper crossbow, gem at the collar | Slow, very strong bolts that go through armor |
| 14 Shade | Iron Fist Brawlers | Maceman | Olive wraps, iron gauntlets, bare head and shaved sides, broad fighting stance, no weapon | Every third punch stuns |

## Model spec

Every character model follows this, so moves, pictures and house colours work without hand fixing.

- **File:** `.glb`, Meshopt compressed like the campaign lords, at most 2.5 MB and 90,000 triangles (a horse with rider 4 MB and 140,000), textures at most 1024 px.
- **Skeleton:** the same bones, names and resting pose as `assets/campaign3d/mark.glb` (Hips, Spine02, Spine01, Spine, neck, Head, LeftShoulder, LeftArm, LeftForeArm, LeftHand, RightShoulder, RightArm, RightForeArm, RightHand, LeftUpLeg, LeftLeg, LeftFoot, LeftToeBase and the right leg). Building on the rig you used for the lords is the easy way.
- **Moves:** clips named exactly `Idle` and `Walk`, looping. No attack or death clips; `moves.js` adds them. Horses are the exception (ticket 4).
- **Size and direction:** metres, feet on the ground at y = 0, facing +z. A foot soldier is 1.75 to 1.85 m to the crown.
- **Weapons:** fixed to `RightHand`; a bow is held in `RightHand` too, as your lords do. A shield is fixed to `LeftForeArm` or `LeftHand`. A second weapon is fixed to `LeftHand`.
- **House colour:** every part that takes the house colour uses a material whose name starts with `House` (for example `HouseCloth`, `HouseShield`), painted in light neutral greys with its folds and shading. The game tints exactly those materials. Aim for a quarter to a third of the figure seen from above: tabard, shoulders, cloak, shield face, plume.
- **Readable when small.** On a phone a soldier is 45 to 90 pixels tall, seen from about 37 degrees above. Use a clear outline, a weapon about 15 percent larger than life, and light and dark areas that contrast. Avoid near-black armor (it reads as a hole), thin straps and noisy texture.
- **Licence:** only your own work or CC0 sources. List every source in `assets/battle3d/README.md`. No likeness of a real person and nothing copied from another game.

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Find things with grep. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name'` runs some of them).
- Branch from the latest `house-art` branch and open a pull request into `house-art`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. A model ticket doesn't touch `index.html`, saves, rules or the version.
- Models go in `assets/battle3d/models/<group>/<name>.glb`, with the names the ticket gives.
- Put a picture in the pull request: every new model in a row from the front, the side and behind, at the game's camera angle, and once more at 64 pixels tall.
- Claude's tickets bump the version in its three places. Your model tickets don't.
- `npm run check` must pass. Say in the pull request what you made, how you tested it and what you were unsure about.
- Then comment on pull request 59 naming it, for example "Art ticket 2 is ready: PR 116".

## Ticket 1 (Claude): battle moves and the picture maker

`tools/battle-art/moves.js` holds the moves. `tools/battle-art/bake.mjs` photographs a list of models and writes sheets and their `.json` to `assets/battle3d/sheets/`. `tools/battle-art/check-model.mjs` reads a `.glb` and says in plain words what breaks the model spec.

Done when: all 60 lords bake with no errors, and the model check runs in `npm run check` over every file in `assets/battle3d/models/`.

## Ticket 2 (ChatGPT): six foot soldiers in 3D

Branch `art-02-foot`. Make one model for each foot soldier type, in `assets/battle3d/models/troops/`:

| File | Soldier | Look |
| --- | --- | --- |
| `swordsman.glb` | Swordsman | Mail and tabard, nasal helm, arming sword, heater shield |
| `spearman.glb` | Spearman | Kettle hat, padded coat, spear a head taller than he is, round shield |
| `archer.glb` | Archer | Hood or cap, leather jerkin, bow, quiver on his back, no shield |
| `mage.glb` | Battle mage | Long robe, deep hood, staff with a pale crystal |
| `axeman.glb` | Axeman | Broad shoulders, open helm, bearded two-handed axe, no shield |
| `maceman.glb` | Maceman | Closed helm, heavy mail, flanged mace, small round shield |

1. Follow the model spec. Each must be told apart from the others by outline alone.
2. Armor grows with the Armory. Put the parts that change in nodes whose names start with `Tier0`, `Tier1` and `Tier2` (for example `Tier1 Breastplate`). Only one tier is shown at a time: 0 is cloth and leather, 1 adds mail and a helm, 2 adds plate. Everything else stays visible in every tier. The mage's tiers may be plain, trimmed and rune-lit robes.
3. Add the six to `assets/battle3d/README.md` with their sources.

Done when: all six load with three.js, play `Idle` and `Walk` with their feet on the ground, show one tier at a time, tint in two different house colours, and the pictures are in the pull request.

## Ticket 3 (Claude): ChatGPT's 60 lords in battle

Every named lord with a campaign model is drawn from his own sheet in battle: standing, walking, attacking in his weapon's style, being hit, falling and lying still, in eight directions. Lords without a model, and phones that couldn't load a sheet, keep today's art. Adds a check that every lord's sheet loads and that a battle draws the right frames.

## Ticket 4 (ChatGPT): cavalry in 3D

Branch `art-04-cavalry`. `assets/battle3d/models/troops/cavalry.glb`: a horse with a rider in one file.

1. The rider uses the shared skeleton, seated, with the same three armor tiers, a lance fixed to `RightHand` and a shield on the left arm. The horse has its own bones, all with names starting `Horse`.
2. Because a horse can't use `moves.js`, author all the clips: `Idle`, `Walk` (a canter), `Attack` (lance down, thrust, recover; 0.8 to 1 second), `Hit` (about 0.4 seconds) and `Death` (horse and rider go down and lie still on the last frame; 1.2 to 1.6 seconds).
3. Horse height 1.6 m at the shoulder. The saddle cloth takes the house colour.
4. Keep the horse in a form you can reuse: tickets 6 and 8 dress it as two special units.
5. Match your six foot soldiers (ticket 2, merged): the same proportions, materials and three armors, so he looks like one of them on a horse. Put the clips on one timeline each for horse and rider together. In `Attack` the lance point should be farthest forward about three fifths of the way through, because that is when the game lands the blow.

Done when: all five clips play cleanly with hooves on the ground and the last frame of `Death` lies flat.

## Ticket 5 (Claude): 3D soldiers in battle, in house colours

Soldiers are drawn from ticket 2's and 4's models, tinted for each house, with armor that follows the Armory. The old flat soldier art stays as the fallback.

## Tickets 6, 8 and 10 (ChatGPT): the special units

Branches `art-06-special-a`, `art-08-special-b` and `art-10-special-c`. Five models each, in `assets/battle3d/models/special/`, following the table "The house special units" and the model spec:

- **Ticket 6:** `metal.glb`, `crimson.glb`, `raven.glb`, `frost.glb`, `thorn.glb`
- **Ticket 8:** `sun.glb`, `dragon.glb`, `moon.glb`, `wolf.glb`, `crown.glb`
- **Ticket 10:** `stone.glb`, `char.glb`, `ashborne.glb`, `vein.glb`, `shade.glb`

1. A special unit belongs to one house, so paint it in that house's own colours (the `colors` table in `index.html`) and leave out `House` materials and armor tiers.
2. It must stand out from the ordinary soldier of its type at 64 pixels tall: a bolder outline, a special weapon, and one bright accent.
3. The two horsemen reuse ticket 4's horse and its five clips.

Done when: each model passes `node tools/battle-art/check-model.mjs <file>`, and the pictures show each one beside the ordinary soldier of its type.

A note from the first two model tickets, both merged without a fix: keep browns, leather and horse coats quiet, because the picture maker makes colours richer.

## Ticket 7 (Claude): special unit rules, recruiting and rival use

A house recruits its own special unit at a castle, at a higher price and with a limit in each army. Each has the rule in the table. Rivals recruit and use theirs. Old saves load unchanged. Auto-resolve and the balance check cover them. Master Orrin and the README explain them.

## Ticket 9 (Claude): battlefield ground, water and light

Sharper painted ground with real texture for each climate and season, blended edges in place of soft blobs, hills with visible slopes, better water and shores, and one light direction for ground, scenery and figures. Must hold the speed check.

## Ticket 11 (Claude): battle effects

Sparks on steel, dust from feet and hooves, spell light, fire, arrows that stick, blood that fits the ground, and bodies that stay.

## Ticket 12 (ChatGPT): battlefield scenery

Branch `art-12-scenery`. Models in `assets/battle3d/models/scenery/`, no skeleton, origin on the ground at the centre, y up, in metres. The model checker is for people, so skip it here.

| Files | What | Size |
| --- | --- | --- |
| `tree-oak-1` to `tree-oak-4` | broadleaf trees, each a different outline | 6 to 9 m tall |
| `tree-pine-1` to `tree-pine-3` | pines | 7 to 11 m tall |
| `tree-dead-1`, `tree-dead-2` | bare trees | 5 to 7 m tall |
| `bush-1`, `bush-2` | bushes | 1 to 1.6 m tall |
| `rock-1` to `rock-4` | grey boulders, one flat, one tall, two groups | 0.8 to 2.5 m wide |
| `tent`, `campfire`, `stake-fence` | outlaw camp; the fence is 3 m long and repeats | tent 3 m wide |
| `farmhouse`, `haystack`, `well`, `cairn`, `broken-wall` | places on the field | farmhouse 7 m wide |
| `wall`, `gate-closed`, `gate-broken`, `tower` | castle wall 2 m wide that repeats without a seam, 5 m tall; gates 4 m wide; round tower 8 m tall | as said |
| `catapult`, `ram`, `scorpion` | siege engines with the clips `Idle`, `Walk` (wheels turning) and `Attack` | catapult 4 m long |

- Leaves of trees and bushes use a material whose name starts with `Leaf`, in a middle green. The game turns it to autumn or snow colours. Flags and tent stripes use `House` materials.
- At most 12,000 triangles and 400 KB each; farmhouse, castle parts and engines 30,000 and 900 KB.
- Leaves as solid clumps, not flat cards with see-through edges.

Done when: all load, sit flat on the ground at y = 0, and one picture at 37 degrees shows them beside one of your foot soldiers.

## Ticket 13 (Claude): campaign land, mountains, forests and sea

Mountains without the blocky edges, fuller forests, farmland and seasons, soft coastlines with surf, deeper sea, and light that ties the map together, at every zoom.

## Ticket 14 (ChatGPT): campaign castles and towns for every house

Branch `art-14-castles`. Models in `assets/battle3d/models/castles/`, no skeleton, origin on the ground at the centre, y up, gate toward +z, in metres. Claude photographs them once at the campaign map's angle and puts them in.

**Castles, one per house, 16 files.** Each stands in a square of 30 by 26 m, at most 26 m tall.

| File | House | Building style |
| --- | --- | --- |
| `castle-metal` | Metal | iron citadel, square towers with battlements, blue-grey stone |
| `castle-crimson` | Crimson | tall red spires, warm sandstone |
| `castle-raven` | Raven | narrow black keeps with steep roofs, a rookery on top |
| `castle-frost` | Frost | long gabled halls in pale stone, blue slate roofs |
| `castle-thorn` | Thorn | timber hold on a stone foot, green shingles, growing ivy |
| `castle-sun` | Sun | golden domes, honey-coloured walls |
| `castle-dragon` | Dragon | ember towers with brass caps, a brazier on the highest |
| `castle-moon` | Moon | white sanctuary with silver domes and arches |
| `castle-wolf` | Wolf | timber longhouses inside a palisade, carved gable ends |
| `castle-crown` | Crown | royal palace, pale ashlar, corner turrets, a great gatehouse |
| `castle-stone` | Stone | ivory coastal bastion, low thick round towers, green roofs |
| `castle-char` | Char | black basalt with dark red pointed roofs |
| `castle-ashborne` | Ashborne | charcoal shadow keep, burnt-orange roofs |
| `castle-vein` | Vein | slate hall with copper roofs and a mine wheel |
| `castle-shade` | Shade | olive stone keep with a bronze gate |
| `castle-free` | no house | plain wooden motte and palisade |

- Every castle grows. Put its parts in three groups named `Stage1`, `Stage2` and `Stage3`. `Stage1` is a keep, a gate and a low wall. `Stage2` adds full walls and corner towers. `Stage3` adds the great towers and banners. Claude shows 1, then 1 and 2, then all three.
- Paint each in its own house's colours. Only banners and flags use a `House` material, because a captured castle flies its new owner's flag.

**Towns, 21 files:** `town-<style>-<size>`, with the styles `battlement`, `spire`, `steep`, `gabled`, `timber`, `dome` and `coast`, and the sizes `1` (4 to 5 houses), `2` (8 to 10 houses and a chapel or market) and `3` (14 to 16 houses, a market square and a low wall). Size 1 fits in 14 by 12 m, 2 in 20 by 17 m, 3 in 26 by 22 m. Roofs use a material that starts with `House`, in light neutral grey, so the owner's colour shows from far away.

- At most 60,000 triangles and 1.5 MB for a castle, 40,000 and 900 KB for a town.
- On a phone a castle is about 60 to 120 pixels wide. Big plain shapes, thick battlements, roofs that contrast with the walls. No ground plate and no trees; the map has its own.

Done when: all load, sit flat at y = 0, and pictures at 37 degrees show all 16 castles at stage 3, one castle at each stage, and the 21 towns, once large and once at 90 pixels.

## Ticket 15 (Claude): campaign figures and speed

Figures on the campaign map walk along the painted roads, a little slower than before (Mark's ask, 24 Dec; built early, with the first pull request). Lords on the campaign map use the attack and fall moves when an army attacks or is beaten, armies on the march look alive, and a final speed pass covers map and battle on a phone.

## Ticket 16 (ChatGPT): brigands, officers and outlaw chiefs in 3D

Branch `art-16-outlaws`. The people who still have no model, in `assets/battle3d/models/outlaws/`, to the model spec above, with your existing rig.

- **Five outlaw chiefs**, bigger than their men (1.9 m), each with his own weapon, painted in fixed colours with no `House` materials: `chief-northern` (bear fur, two-handed axe), `chief-woodland` (green rags, antlers, longbow), `chief-coastal` (sea coat, headscarf, cutlass and hook), `chief-mountain` (mining leathers, iron maul), `chief-lowland` (stolen knight's armor that doesn't match, longsword).
- **Seven brigands**, patched leather, hoods and odd pieces of armor, no two alike: `brigand-sword`, `brigand-spear`, `brigand-bow`, `brigand-rider` (your cavalry horse and its five clips, a rough blanket, no barding), `brigand-hedgemage`, `brigand-axe`, `brigand-mace`. Hoods and sashes use a `House` material, because each region's outlaws wear their own colour.
- **Two officers** who serve any house: `officer-man` and `officer-woman`, half armor, short cloak, open helmet or bare head, with `House` materials on the cloak and tabard. Each carries six weapons, one mesh for each, named `WeaponSword`, `WeaponSpear`, `WeaponBow`, `WeaponStaff`, `WeaponAxe` and `WeaponMace`, all fixed to `RightHand`. Claude shows one at a time. No likeness of a real person.

Done when: each passes `node tools/battle-art/check-model.mjs <file>`, and pictures show each beside one of your ordinary soldiers.

## Ticket 17 (ChatGPT): every lord with his second weapon

**Why:** since v0.131.0 a lord can change weapon in the middle of a battle. His figure still shows the first one. Your 24 lords stay exactly as they are; this ticket makes only what they hold.

**Branch:** `art-17-second-weapons`, from `second-weapon-figures`. Pull request into `second-weapon-figures`, never into main.

**What to make:** one small `.glb` for each of the 24 lords below, in `assets/battle3d/models/arms/`, and his line in `arms.json` there. No bodies, no skeletons, no clips. Claude's picture maker puts it into the hands of today's figure, so the face, armor, cloak and house colors can't change.

1. The file holds only nodes named `RightHand`, `LeftHand` or `LeftForeArm`, without a parent, moved, turned or scaled by nothing. Everything under one of them is fixed to that bone of the lord, in that bone's own space, just like the weapon he has now. Start from the node of his present weapon in his own `.glb` (Mark's is `Mark_Axe_GripMounted` under `RightHand`): the same place, direction and size put the new grip into his closed fist.
2. In `arms.json`, `hide` lists the names of the nodes in his own `.glb` that go away: every part of the first weapon, and his shield where the table says so. Hands stay. Where the first weapon and the hands are one mesh (look at Hannah, Nyra, Veyra, Alicia and Ashley), hide that mesh and put matching closed hands in your file, with names that start with `Gauntlet hand` (the picture maker then knows they are not part of the weapon).
3. `style` in `arms.json` says how he fights and is filled in. Change it only if another one of `slash`, `chop` (both hands on a haft), `thrust`, `shoot`, `cast` and `punch` clearly looks better, and say so.
4. The painted picture in the last column shows this lord with this weapon. Match its shape, metal and colors, and the look of the figure he is on: same materials, same amount of detail. Use fixed colors, no `House*` material. About 15 percent larger than life, light enough to read on dark ground.
5. A long weapon ends within 1.6 m of the hand.
6. A scythe or another weapon whose tip lies far off its haft gets `"haft"` in `arms.json`: the name of the haft's mesh, so he holds it by the haft and not along the blade (added by Claude for Nyra).

**Limits:** at most 150 KB and 8,000 triangles a file (Mark, Vorrak, Granite and Ollo may use 12,000), Meshopt compressed, no picture textures. The finished battle picture of each lord has to stay under 700 KB, which these limits keep; Claude makes those pictures.

| Lord | File | Second weapon | Goes on | Painted example |
| --- | --- | --- | --- | --- |
| Mark | `lord-0-mark.glb` | Greatsword: a long, broad greatsword, two hands on the hilt | RightHand | `assets/art/1b7d1eb1f865f6f8.webp` |
| Hannah | `lord-0-hannah.glb` | Twin Daggers: a slim curved dagger in each hand | RightHand, LeftHand | `assets/art/c2216c3c163d3bd2.webp` |
| Reuben | `lord-0-reuben.glb` | Soul Drain: no weapon: a ball of dark violet fire floating just above his open palm | LeftHand or RightHand | `assets/art/506fa13c6ec711b8.webp` |
| Braxton | `lord-0-braxton.glb` | Flail: a short haft, a few chain links and a spiked ball; his shield is gone | RightHand | `assets/art/2766c202149f96a1.webp` |
| Jeff | `lord-10-jeff.glb` | Morningstar: a spiked ball on a stout haft | RightHand | `assets/art/b4bc34e6a58a31bb.webp` |
| Alicia | `lord-10-alicia.glb` | Rapier: a long thin blade with a swept hilt; no bow in her hand | RightHand | `assets/art/11b536f2f2e3dfde.webp` |
| Granite | `lord-10-granite.glb` | Boulder Throw: a rough boulder, about as wide as his chest | RightHand | `assets/art/985931581d74f63d.webp` |
| Tavian Stoneward | `lord-10-tavian-stoneward.glb` | Bardiche: a tall pole with a long curved axe blade | RightHand | `assets/art/bef2a6ae3ccadab4.webp` |
| Tyler | `lord-11-tyler.glb` | Chainblade: a whip of linked blade pieces, hanging in a loose curve | RightHand | `assets/art/aeabbc0dc229e18f.webp` |
| Vorrak Ironskull | `lord-11-vorrak-ironskull.glb` | Giant Cleaver: a huge butcher's cleaver on a long haft | RightHand | `assets/art/aa6c88b43e0b0519.webp` |
| Nyra | `lord-11-nyra.glb` | Crimson Scythe: a tall dark scythe with a red blade | RightHand | `assets/art/0937cf2206232f13.webp` |
| Garrick | `lord-11-garrick.glb` | Tower Shield: a tall curved shield from chin to shin with the sun on it, and a short plain sword | LeftForeArm, RightHand | `assets/art/77206314466ba8f4.webp` |
| Kyle | `lord-12-kyle.glb` | Shortbow: a short recurved bow; no daggers | RightHand | `assets/art/3423cf81423f1537.webp` |
| Fenrik Nightveil | `lord-12-fenrik-nightveil.glb` | Twin Daggers: a broad dagger in each hand | RightHand, LeftHand | `assets/art/c728fd1db217aea0.webp` |
| Dorian Blackknife | `lord-12-dorian-blackknife.glb` | Dagger: one long dagger | RightHand | `assets/art/d4f2ddaa16d2fc83.webp` |
| Veyra Sable | `lord-12-veyra-sable.glb` | Short Sword: a short straight sword; no bow in her hand | RightHand | `assets/art/c8a8d6aac86fc392.webp` |
| Austin Lindsay | `lord-13-austin-lindsay.glb` | Sling: a leather sling with a stone in its pouch, about 60 cm long | RightHand | `assets/art/2c69c1bd3c1287c7.webp` |
| Ashley Lindsay | `lord-13-ashley-lindsay.glb` | Dagger: one slim dagger; no crossbow in her hand | RightHand | `assets/art/fef4a40876aba424.webp` |
| Mordren Hollow | `lord-13-mordren-hollow.glb` | Grave Staff: a gnarled staff with a cold blue light at the top | RightHand | `assets/art/ceb22980cad780ee.webp` |
| Gerald Whitlock | `lord-13-gerald-whitlock.glb` | Halberd: a halberd: pole, axe blade, spike | RightHand | `assets/art/dbdc07721f3c9146.webp` |
| Glenn Pearce | `lord-14-glenn-pearce.glb` | Greatsword: a plain, heavy greatsword | RightHand | `assets/art/cb0fb7363722cd6e.webp` |
| Dale Pearce | `lord-14-dale-pearce.glb` | Shield: a large kite shield with his house's sign; no lance | LeftForeArm | `assets/art/2814fff045721d39.webp` |
| Kai Pearce | `lord-14-kai-pearce.glb` | Shortsword: a short sword | RightHand | `assets/art/90b5228c1877a5f5.webp` |
| Ollo Stonejaw | `lord-14-ollo-stonejaw.glb` | Boulder Throw: a rough boulder, wider than Granite's | RightHand | `assets/art/d4a99528039f3006.webp` |

**Look at each one before you call it done:** `node tools/battle-art/look.mjs all /tmp/look lord-0-mark` shows him with both weapons, standing, walking, attacking, hit and falling (`npm install --no-save three@0.188.0 esbuild playwright` once). The weapon sits in the fist, nothing of the old one is left, nothing floats, and it doesn't go through his head or the ground when he stands.

**Check:** `ONLY="battle figure sheets" npm run check` reads every file and says in plain words what is wrong.

**Send with the pull request:** one picture for every six lords, today's figure beside the new one, from the `look.mjs` pictures. One pull request for all 24 is fine. If you'd like Claude to look early, open it after the first six: Mark, Hannah, Reuben, Alicia, Granite and Garrick. They cover every kind. Then comment on pull request 59, for example "Art ticket 17 is ready: PR 210".

## Merging

Claude reviews each ChatGPT pull request against its ticket and merges it into `house-art` when the checks pass. `house-art` goes into main only on Mark's word.

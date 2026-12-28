# House Metal: better-looking battles

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY.**

> Written by Claude (project manager), 28 Dec 2026. Mark that day: "Let's also make goals to improve visuals of the tactical battles." Shown seven goals with pictures, Mark said: "Let's start working on the battle goals". All seven are built, in this order. Main waits for Mark's own yes.

## The seven goals

1. **Fights you can read:** the view follows closer, fighters stand apart, a gold or red ring shows whose they are, health bars show only when they tell something.
2. **Land to the edge:** woods, farms and rivers go on past the field, where there was blank green.
3. **Bigger sieges:** the wall and the town run past the screen, and siege engines look like dark timber.
4. **Sun and moonlight:** real shadows, golden evenings, brighter nights.
5. **Hills and richer ground:** stony banks and thicker grass in place of grey smudges.
6. **Marks of battle:** the ground gets trampled, arrows and broken gear stay.
7. **More swings and falls:** troops have one of each today.

The look stays Mark's words from the start: "I want it to look like how AOE fights look", seen from above at a tilt, no grid, tap to attack. Battle orders, formations and stances stay out.

## The split

| # | Ticket | Who | Needs |
| --- | --- | --- | --- |
| L1 | Fights you can read | Claude (built) | Nothing |
| L2 | Land to the edge, castle wall and town included | Claude (built) | Nothing |
| L3 | Models: the four siege engines in dark timber and iron | ChatGPT (done, PR 221) | Nothing |
| L4 | Moves: a second swing, a second fall and a block for every fighting style | ChatGPT (done, PR 222) | Nothing |
| L5 | Models: more houses for the town behind the wall | ChatGPT (done, PR 223) | Nothing |
| L6 | Models: hedges, banks, ferns, reeds and broken gear for the field | ChatGPT (done, PR 224) | Nothing |
| L7 | Putting L3 and L5 into the sieges | Claude (built) | Nothing |
| L8 | Sun and moonlight | Claude (built) | Nothing |
| L9 | Hills, grass, trampled ground and what a fight leaves | Claude (built) | Nothing |
| L10 | The new moves in battle: baking the pictures, choosing between them | Claude | L4 (done), and the crash fix: half as many pictures again for each figure need the memory first |

## Rules for every ticket

- Branch from the latest `battle-looks` and open a pull request into `battle-looks`. Never push to main, never merge, never change repository settings, never change the version number.
- One ticket, one pull request. These four tickets don't touch `index.html`, the battle rules, saves or anything else under `assets/battle3d/` than what the ticket names. Claude bakes the pictures.
- The model spec and scenery rules of [HOUSE_ART.md](HOUSE_ART.md) hold: Meshopt, metres, y up, origin on the ground at the centre, material names that start with `House` take the owner's color. Original work only, sources listed in `assets/battle3d/README.md`.
- Made for a phone: seen from about 37 degrees above, a man is 45 to 90 pixels tall. Big clear shapes, light and dark that contrast, no near-black, no fine noise. Look at every model at that size before you call it done.
- Nothing may slow a battle. Keep to the triangle and file limits.
- `npm run check` passes. Add the new files to `tools/battle-art/check-model.mjs` with their limits.
- Then comment on pull request 59, for example "Battle ticket L3 is ready: PR 220".

## Ticket L3 (ChatGPT): siege engines in dark timber and iron

Branch `looks-03-engines`. Change `catapult.glb`, `ram.glb`, `scorpion.glb` and `siege-tower.glb` (and `siege-tower-broken.glb` to match) in `assets/battle3d/models/scenery/`.

**Today** they are pale pink boxes, all one color, and read as cardboard.

- Weathered oak, dark and warm (about `#5c4129` to `#8a6440`), beam by beam: every beam its own shade, end grain lighter, planks with gaps between them. Iron bands, bolts, axle caps and chains in a cool mid grey with a light upper edge. Rope in a light straw color. Wet hides in red brown on the tower's front and on the ram's roof.
- One part in `HouseCloth` on each, large enough to see from above: a pennant on the catapult, a strip of cloth along the ram's roof ridge, a banner down the tower's side, a shield on the scorpion.
- Better outlines: the catapult's arm with a heavy bucket and a counterweight; the ram's log with an iron head that sticks out under a pitched roof; the scorpion's two bow arms and a long bolt; the tower with three floors, ladder rungs showing at the back and wheels as tall as a man's hip.
- **Keep** the names of nodes and clips (`Idle`, `Walk`, `Attack`), their lengths, the size on the ground and the height, and where the tower's bridge meets the wall. The game's code goes by them.
- At most 30,000 triangles and 500 KB each.
- Pictures: each engine before and after, at the game's angle, large and at 90 pixels tall, on grass.

## Ticket L4 (ChatGPT): a second swing, a second fall and a block

Branch `looks-04-moves`. In `tools/battle-art/moves.js` only, plus the rider clips named below.

**Today** every fighter has one attack, one flinch and one fall, so ten swordsmen swing like one.

1. New entries in `MOVES`, written like the ones there (directions in the figure's own space, six key times, the same field names):
   - `slash2`: a backhand cut from his left shoulder down to his right hip. `chop2`: a level sweep from the right with both hands on the haft. `thrust2`: a stab from over the shoulder, downward. `punch2`: an uppercut with the left. `cast2`: the staff's foot struck on the ground, the free hand pushed out. `shoot2`: not needed.
   - `block`: shield up in front of the face, or the weapon held across for those without one, knees bent. Two key times are enough: 0 going up, 1 held.
   - `fallFront`: the knees go, he drops onto them and then onto his face, arms under him. `fallTurn`: struck round by the blow, he turns half about and lands on his side.
2. The blow itself must land at time .62, as in the first attack: the game's rules strike there.
3. `battleRig(...).pose(move,t)` must take every new name. The flat-foot rule and `finish(p,T,down)` test for `fallBack`: let them treat all three falls alike. Export a table `SECOND = {slash:'slash2', chop:'chop2', thrust:'thrust2', punch:'punch2', cast:'cast2'}`.
4. Cavalry has its own clips in the model. Add `Attack2` (a cut to the other side of the horse) and `Death2` (the rider falls off to the side, the horse stays down where `Death` leaves it) to `assets/battle3d/models/troops/cavalry.glb`, the same length as `Attack` and `Death`. Nothing else in that file may change.
5. No limb through the body, no weapon through the ground, the shield never through the chest. Check a swordsman, a spearman, an axeman, a maceman, a mage, one robed lord, one broad lord (Granite) and one small lord.
6. Pictures: one film strip for each new move and figure, six pictures in a row from the side and from the front, with today's move above it. `tools/battle-art/look.mjs` renders figures in a pose; extend its views if that helps.

Don't bake sheets: they are large, and Claude does it once for all of them.

## Ticket L5 (ChatGPT): the town behind the wall

Branch `looks-05-town`. New static models in `assets/battle3d/models/scenery/`. The town now runs past the screen, and every house in it is the same `farmhouse`.

| File | What | Size on the ground |
| --- | --- | --- |
| `town-house-1` | a narrow two-floor timber house, the upper floor leaning out over the street, steep tiled roof, chimney | 5 by 6 m, 8 m tall |
| `town-house-2` | a long low house with a thatched roof and a lean-to | 8 by 5 m, 5 m tall |
| `town-house-3` | a stone house with a slate roof and an outside stair | 6 by 6 m, 7 m tall |
| `town-smithy` | open front, brick forge with a big chimney, anvil and a pile of iron | 7 by 6 m, 6 m tall |
| `town-chapel` | a small stone chapel with a bell gable | 6 by 9 m, 10 m tall |
| `town-cart` | a loaded handcart with sacks and barrels beside it | 3 m |

- Roofs matter most, because that's what is seen: give each its own color (clay red, warm thatch, blue grey slate) and rows of tiles large enough to read at 60 pixels wide. Roofs that take snow use a material whose name starts with `Roof`, so the game can whiten them.
- At most 14,000 triangles and 350 KB each, the cart 6,000 and 150 KB.
- Pictures: all six in one street beside today's farmhouse and one of your foot soldiers, at the game's angle, large and at phone size.

## Ticket L6 (ChatGPT): things that make a field

Branch `looks-06-field`. New static models in `assets/battle3d/models/scenery/`.

| Files | What | Size |
| --- | --- | --- |
| `bank-1` to `bank-3` | a low grassy bank with stones showing along its front edge, for the foot of a hill; the ends run out flat so that they join in a row | 4 m long, 0.8 m tall |
| `hedge-1`, `hedge-2` | a field hedge, straight and with a gap | 4 m long, 1.2 m tall |
| `rail-fence` | a split-rail fence that repeats | 4 m long, 1 m tall |
| `fern-1`, `fern-2`, `reeds-1`, `log-1`, `stump-1` | ferns, reeds for the river's edge, a mossy fallen log, a stump | 0.6 to 3 m |
| `debris-shield`, `debris-spear`, `debris-helmet`, `debris-arrows` | what a fight leaves: a split shield (its face in `HouseShield`), a broken spear, a dented helmet, five arrows standing in the ground | 0.6 to 1.6 m |

- Leaves use materials whose names start with `Leaf`, grass on the banks `Grass`, so the game can turn them to snow, autumn or ash.
- The debris lies among fighters: low, flat and quiet, never brighter than a man.
- At most 5,000 triangles and 120 KB each.
- Pictures: all of them at the game's angle on grass and on snow, large and at phone size, with a foot soldier for scale.

## What Claude built in L1 and L2

- `assets/battle3d/battle-looks.js` (`hmLooks`): where each fighter is shown, the rings, the level sign. A drawing step only: `apart()` moves the figures for the length of one picture and puts them back, and a tap goes by where they are shown.
- `assets/battle3d/battle-land.js` (`hmLand`): the country past the edge. The ground's own painter paints it a few rows at a time, and trees, farms, wall and town go into the kept picture of the ground, so a still view costs nothing more.
- `rtBlitGround` stretches the kept picture while the view glides to another zoom instead of painting it again for every frame.

## What Claude built in L7, L8 and L9

- `assets/battle3d/battle-light.js` (`hmLight`): every fighter's shadow is his own figure laid flat, painted once for each pose and kept. Shadows of trees, houses and towers go into the kept picture of the ground. Down and to the right by day, longer in the evening, fainter by moonlight; rain, mist and snowfall keep the round soft ones. At night a light burns in every third house.
- `assets/battle3d/battle-marks.js` (`hmMarks`): ground trodden to earth, arrows that stay, gear beside the fallen, holes from stones. Each is painted into the kept picture of the ground once. Nothing of it is saved.
- `assets/battle3d/battle-land.js`: stones and bushes along the foot of the hills, tufts of longer grass.
- The four siege engines are ChatGPT's models of L3 (PR 221), with the hides toned from bright red to brown and baked onto the `engine-*` sheets.
- The town's houses, the banks, hedges, ferns, reeds and dropped gear are on the sheets `field-town`, `field-nature` and `field-debris`. In their masks blue marks a roof that takes snow. Tall houses stand only where they hide nobody.

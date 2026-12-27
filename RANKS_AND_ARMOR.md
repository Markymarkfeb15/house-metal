# House Metal: ranks you can see, and named troops in armor of their own

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do rank ticket N", read "How it plays", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. The work happens on the `ranks` branch.
>
> Written by Claude (project manager), 26 Dec 2026. Mark that day: "I like the idea of rankings somewhere visible on the troops. This kind of goes with names, but I want a visible change to their armor and for them to get a different portrait once named."

## How it plays

These are Claude's defaults. Mark can change any of them.

### Ranks

A badge that changes at every level, at the left end of the health bar in battle and beside the name on the campaign screens:

| Level | Rank | Badge |
| --- | --- | --- |
| 1, 2 | Recruit | one or two iron studs |
| 3, 4, 5 | Seasoned | one, two or three bronze chevrons |
| 6, 7, 8 | Hardened | one, two or three silver chevrons |
| 9, 10 | Elite | a gold crown, then a crown over a gold bar |

"Hardened" replaces the old word "Veteran" for the third rank, so that only a *named* troop is called a veteran. Ranks show what a level already gives. They add nothing to it.

### Named troops

> **Changed on 26 Dec, 2:09 PM:** Mark saw the first swordsmen and wrote: "I love all of it except the gold shoulders. Maybe like and improved helmet and sword?" So the golden shoulders go, everywhere. A finer helmet and a finer weapon take their place (tickets 8 to 10).

- **Armor:** from the day he earns his name a troop wears a finer helmet, carries a finer weapon, and has a gilded collar with a laurel on the chest and a short cape in the house's colour with a gold hem. His shoulders stay those of his armor. It goes over whatever he wears: every armor level, both pieces of gear, all four faces. He still reads as a swordsman, an archer and so on.
- **Portrait:** a painted picture of his own face, head and shoulders, in his finer helmet and his house's colour, in the style of the troop cards. Troops without a name keep the picture of their type.
- **Rivals' named troops** get the same in their own colours. Outlaws and hired companies earn no names.
- **Old campaigns:** whoever already has a name shows the new armor and portrait at once. Nothing new is saved.
- No new bonus. The 10% health stays what a name brings.

## The split

All ten tickets are done; Mark said "Merge v0.125.0" on 26 Dec. Tickets 8 to 10 changed 2, 3 and 5, see below.

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | Ranks: rules, badge, the badge in battle; the portrait helper | Claude | Medium | Nothing |
| 2 | The named troops' armor on the seven troop models | ChatGPT | Large | Nothing |
| 3 | The same on the fifteen house units | ChatGPT | Large | 2 |
| 4 | Pictures of the armor for battles, close-ups and the victory scene, and drawing them | Claude | Large | 2, 3 |
| 5 | The portraits, painted: 28 faces of ordinary troops, 15 of house units | ChatGPT | Large | 1; the look of the armor from 2 |
| 6 | Ranks and portraits on the campaign and battle screens, Master Orrin's lesson, README | Claude | Large | 1 |
| 7 | Speed, old saves, pictures and tests | Claude | Medium | All |

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `ranks` and open a pull request into `ranks`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. **Don't change the version number.** The model tickets don't touch `index.html`.
- Original work only. Campaign screens say "troops", never "soldier". Say "named veterans" for the men with names, never only "veterans". Plain ASCII quotes in code, and no libraries.
- Phones first: tap targets at least 44 px, small files. Look at every new screen at 430 by 900.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with pictures.
- Then comment on pull request 59 naming it, for example "Rank ticket 2 is ready: PR 180".

## Ticket 2 (ChatGPT): the armor of a named troop, on the seven troop models

Branch `rank-02-troop-armor`. **Start with the swordsman and open the pull request as a draft as soon as he is done**, with his pictures, and say so on pull request 59. Claude shows Mark an early picture from it. Then do the other six in the same pull request.

In each of `swordsman`, `spearman`, `archer`, `cavalry`, `mage`, `axeman` and `maceman` (`assets/battle3d/models/troops/`):

1. **Add parts, change none.** Every new part has the word `Vet` in its name, right after the tier: `Tier1 Vet gilded pauldron L`. With the `Vet` parts hidden the model must look exactly as it does today. `showVet(o, true)` in `tools/battle-art/moves.js` shows them, and `VET=1 node tools/battle-art/look.mjs close /tmp/out troop-swordsman` takes pictures of them; add `LOOK=0` to `LOOK=3` for the four heads.
2. **Each part covers what it replaces.** The game lays these parts over the picture of the ordinary troop, so nothing of today's figure may have to disappear: a gilded pauldron sits outside today's pauldron.
3. **What he wears, by tier:**
   - *Shoulders*, the most important part because the game looks down from about 37 degrees: broad plates a little larger than today's. Tier 0 boiled leather with a thick brass rim and studs; tier 1 steel with a wide gold rim and a gold ridge; tier 2 gilded all over with a darker engraved edge.
   - *Collar and chest:* a gorget below the chin with a gold edge, and one plain laurel wreath in gold on the breast, about 14 cm across.
   - *Cape:* `HouseCape` cloth from both shoulders to the back of the knee, with a hem of pale gold 5 cm wide in a material that isn't `House...`. It follows the spine and may not cut through the legs in `Walk`, or through the quiver: the archer's hangs over the cape.
   - *Forearms and belt:* gilded bracers, a gold buckle.
   - The mage wears a stiff gilded mantle in place of plates. The rider gets the same as the men on foot, a shorter cape that lies on the horse's back, and a gold fringe on the saddle cloth.
4. **Nothing above the chin.** The four heads are separate pictures, and the same ones are used for named troops. Collar and shoulders stay clear of beards, braids and hoods.
5. Gear: the parts must fit under `GearA` and `GearB` (tower shield, great sword and the rest) as well as without gear.
6. **Outlines first:** at 64 pixels tall from about 37 degrees a named troop must be told from an ordinary one at a glance, in purple, red, white and black.
7. For the portraits the collar, the shoulders and the laurel are seen from the front at about 200 pixels: clean edges, no gaps and no floating pieces.
8. At most 6,000 more triangles and 220 KB more in each file. The checker tests that every tier has `Vet` shoulders, a cape and a collar, and that hiding `Vet` gives back today's model.
9. Pictures: for each type an ordinary and a named one side by side, tier 0, 1 and 2, front, back and at 64 pixels.

## Ticket 3 (ChatGPT): the same on the fifteen house units

Branch `rank-03-unit-armor`, after ticket 2 is merged. The files in `assets/battle3d/models/special/`. These have no tiers and no `House...` materials, so the parts are named `Vet ...` alone and the cape takes the unit's own fixed accent colour with the gold hem. Keep what makes each unit itself (the Iron Guard's fur, the Stoneward's back shield over the cape, the Shadowblade's orange sash): for a unit that already has a cape or great shoulders, gild their edges with parts laid over them. The same rules, at most 4,000 triangles and 150 KB more in each. Pictures as in ticket 2.

## Ticket 5 (ChatGPT): painted portraits of the named troops

Branch `rank-05-portraits` from the latest `ranks`. **Do the four swordsmen first, open the pull request as a draft and say so on pull request 59**, then the rest in the same one.

The cards on the campaign screens are painted, and the 3D figures are too plain beside them. So the portraits are painted too, the way you illustrated the 36 rival lords.

1. **Who:** each troop type has four faces, 0 to 3, the same ones he wears in battle. `assets/battle3d/previews/rank-05-guide.webp` shows all 28, without a helmet and in plate (`FACES=1 OUT=/tmp/faces node tools/battle-art/still.mjs faces` makes them larger). Keep what makes each one himself: skin, hair, beard, scar, age, man or woman, hood, hat or helmet. A player who knows the figure must know the portrait.
2. **What:** head and shoulders, turned a little to his right, eyes open and visible, in the armor of ticket 2: gilded shoulders, the gorget, the laurel on the breast, the cape over the shoulders. A light helmet of his type is fine as long as the face stays in full view. A hint of what he is: the bow's end over the archer's shoulder, the mage's glowing crystal, the horse's ear or the lance for the rider. Weathered and proud, never grim caricatures.
3. **Style:** the same as the troop cards (`fantasyTroopModels`) and the lords' portraits: painted, firm light from the upper left, dark outline, no text, no frame, no background.
4. **The house's colour:** paint the cloth (cape, hood, sash) in neutral light grey and give a mask that is white exactly there. The game lays the colour of any of the sixteen houses over it. No emblem.
5. **Files:** one sheet for each type, `assets/battle3d/still/veteran-swordsman.webp` (then `-spearman`, `-archer`, `-cavalry`, `-mage`, `-axeman`, `-maceman`), four squares of 256 pixels side by side on a transparent ground, with `-mask.webp` in the same size (red channel white where the cloth is) and a `.json` like the other sheets there: `{"v":1,"ppm":256,"w":1024,"h":256,"pics":{"0":[0,0,256,256,128,256],"1":[256,0,256,256,128,256],...}}`. Face in the upper half, shoulders cut by the lower edge. At most 110 KB for a sheet with its mask.
6. **The fifteen house units** on `veteran-special.webp`, four in a row, pictures named by key (`metal`, `crimson`, `raven`, `frost`, `thorn`, `sun`, `dragon`, `moon`, `wolf`, `crown`, `stone`, `char`, `ashborne`, `vein`, `shade`), in their own fixed colours with gilded edges; the mask is black. At most 260 KB together.
7. Run `node tools/battle-art/still.mjs campaign-beacons` afterwards, or write `still/index.js` the same way, so that the game knows the new sheets. The code that shows them (`veteranFace`) is already there.
8. A check: every sheet has its pictures, a transparent ground, a mask that isn't empty and the right size. Pictures in the pull request: all of them at 256 and at 58 pixels, in purple, red and white, beside the guide.
9. If you can't paint pictures in your workspace, say so on pull request 59 at once and go on with ticket 3. Claude then uses the 3D ones.

## Tickets 8, 9 and 10 (ChatGPT): a finer helmet and a finer weapon in place of the golden shoulders

These replace every line about gilded shoulders in tickets 2, 3 and 5. What Mark loved stays as it is: the cape and its hem, the collar, the laurel, the bracers and the buckle.

### Ticket 8: the swordsman first

Branch `rank-08-helmet-sword` from the latest `ranks`. **Only `swordsman.glb`. Mark sees him before any other type is made.**

1. **Take out** the six `Vet gilded pauldron` parts. The ordinary shoulders of each tier show again.
2. **The helmet.** For each tier and each of the four faces, parts named `Tier1 Look2 Vet helmet ...` (tier, face, then `Vet`). While a troop is named, the picture maker shows these and **hides everything else named `Tier1 Look2 ...`**, so this helmet may have a shape of its own and needn't cover the old one. Face, hair, beard and braid (`Look2 ...` without a tier) stay.
   - Bright polished steel, clearly a master's work: a raised comb from brow to neck, a gold brow band about 2 cm wide, thin gold edges on the cheek pieces. Gold is a trim here, never the surface; that is what Mark didn't like on the shoulders.
   - **A crest of horsehair in the house's colour** (`HouseCrest`) along the comb, from the brow to the nape, about 9 cm tall and 5 cm thick, falling a little behind the neck. From 37 degrees above, this is what tells him apart, so it must not look like the small plume one of today's faces has.
   - Tier 0 an open steel cap with a short crest, tier 1 a nasal helmet with cheek pieces, tier 2 the grandest: a taller crest, engraved bowl, gold-edged neck guard.
   - The face stays in full view from the front: eyes, nose, beard, moustache, braid. He must still be the same man or woman.
3. **The sword.** Parts named `NoGearB Vet ...` for the arming sword and `GearB Vet ...` for the great sword, on the same bone as today's. The game lays them over today's picture, so **the finer sword must cover the old one from every side**: the blade about 25% longer and 35% wider, very bright, with a gold-inlaid fuller and a true point; a wide gold crossguard with curled tips; a round gold pommel with a stone in the house's colour (`HouseStone`) and a short tassel of the same. It has to look better than both of today's swords, and the great sword must still look like the bigger one.
4. **With gear A** (the tower shield) he carries the finer arming sword. Nothing changes on the shields.
5. Outlines first: at 64 pixels from 37 degrees, front and back, a named man is told from an ordinary one at a glance, in purple, red, white and black, at every tier.
6. Hiding `Vet` still gives back exactly today's model. The limits of ticket 2 hold for all `Vet` parts together (6,000 triangles, 220 KB); update the checker to ask for the helmet and the weapon in place of the shoulders **for the swordsman only** until ticket 10.
7. Pictures as in ticket 2, with all four faces at tiers 0, 1 and 2.

### Ticket 9: the four painted swordsmen

Branch `rank-09-swordsman-portraits`, only `veteran-swordsman.webp`, its mask and its `.json`. The same four people, the same paint. Plain steel shoulders of tier 2 in place of the golden ones; the finer helmet of ticket 8 with its house-coloured crest (light grey in the picture, white in the mask); the hilt of the finer sword at the lower edge or over the shoulder. Cape, collar and laurel stay.

### Ticket 10: everyone else

Mark saw the swordsmen on 26 Dec and said "Yes, do the rest". The swordsman (tickets 8 and 9, as merged) is the pattern: the same steel, the same thin gold, the same crest in the house's colour, plain shoulders. Every part of tickets 8 and 9 about names, covering, faces and limits holds here too. Take out every gilded shoulder and every gold mantle.

**10a. The other six troop types**, branch `rank-10-types`. One draft, the types added as they are done:

| Type | Helmet, for each tier and face | Weapon, laid over today's from every side |
| --- | --- | --- |
| Spearman | The broad-brimmed kettle hat stays a kettle hat: polished, a gold rim, a crest across the bowl from front to back | A longer leaf-shaped blade with gold inlay, a gold socket, a tassel in the house's colour below it, gold bands on the shaft. Gear pieces the same way |
| Archer | A light open steel cap over the hood or hair, gold band, a short crest; a hood stays a hood under the cap | A finer bow: longer recurved limbs in dark polished wood, gold tips and gold wraps at the grip; gold bands on the quiver, fletching in the house's colour |
| Rider | The swordsman's helmet with a longer horsehair tail | A finer lance: a bright leaf blade, gold ferrule, a small pennon in the house's colour. The horse gets a gold-edged brow plate if it stays within the limits |
| Mage | No helmet: a gold circlet with a stone in the house's colour, over the hood, on the hat's band or on the hair | A finer staff: a larger, brighter crystal in a gold claw setting, gold rings on the shaft |
| Axeman | The swordsman's helmet, heavier: a brow guard, the crest lower and broader | A larger bearded blade with a gold-inlaid edge line, a gold cap, a tassel |
| Maceman | His closed helmet stays closed: a gold cross on the face plate, a tall crest | A larger flanged head, gold between the flanges, a gold pommel |

For both pieces of gear of each type: where the gear is the weapon, that one gets the finer version (`GearA Vet ...` or `GearB Vet ...`); where it is a shield or armor, nothing changes on it.

**10b. Portraits of the six**, branch `rank-10-portraits`, as in ticket 9.

**10c. The fifteen house units**, branch `rank-10-units`, after 10a, and their painted portraits in the same pull request. Their heads are part of the figure, so here **the finer helmet must cover the old one** as the weapon does. Each keeps what makes it itself: horns, wings, wolf's head, sun disc, feather crest, hood or mask stay and are made finer (gold edges, a brow band, a crest only where there is room). The unit's own weapon gets gold and is a little larger. No gilded shoulders; the Sun's own golden armor stays, with its bronze cape.

## Tickets 1, 4, 6 and 7 (Claude)

1. The badge is drawn from one set of shapes for the screens and for the battle, painted once for each size and then copied, so that fifty men cost nothing you can measure.
4. The picture maker photographs each figure with and without the `Vet` parts and keeps only what differs. The game lays that over the body, under the head. One small extra picture for each named man, none for the others.
6. The badge beside the level and the portrait on every card, short row and picker, in the roll, with the prisoners, on the battle's own cards and in the report; the rank named once, not "Lv 4" and "Level 4" twice; Master Orrin's lesson the first time a troop becomes Seasoned; the section in README.md.
7. Battle speed with fifty troops, all of them named, against the version before; campaigns saved before this version; pictures before and after.

## Merging

Claude reviews each pull request against its ticket and merges it into `ranks` when the checks pass. `ranks` goes into main only on Mark's word, after `veterans` (v0.124.0).

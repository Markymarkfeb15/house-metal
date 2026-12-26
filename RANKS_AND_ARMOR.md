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

- **Armor:** from the day he earns his name a troop wears gilded shoulders, a gilded collar with a laurel on the chest and a short cape in the house's colour with a gold hem. It goes over whatever he wears: every armor level, both pieces of gear, all four faces. He still reads as a swordsman, an archer and so on.
- **Portrait:** a picture of his own face, head and shoulders, in his armor. Troops without a name keep the picture of their type.
- **Rivals' named troops** get the same in their own colours. Outlaws and hired companies earn no names.
- **Old campaigns:** whoever already has a name shows the new armor and portrait at once. Nothing new is saved.
- No new bonus. The 10% health stays what a name brings.

## The split

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | Ranks: rules, badge, the badge in battle; the portrait helper | Claude | Medium | Nothing |
| 2 | The named troops' armor on the seven troop models | ChatGPT | Large | Nothing |
| 3 | The same on the fifteen house units | ChatGPT | Large | 2 |
| 4 | Pictures of the armor for battles, close-ups and the victory scene, and drawing them | Claude | Large | 2, 3 |
| 5 | The portraits: 84 faces of ordinary troops, 15 of house units | Claude | Medium | 2, 3 |
| 6 | Ranks and portraits on the campaign screens | ChatGPT | Medium | 1 |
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

## Ticket 6 (ChatGPT): ranks and portraits on the campaign screens

Branch `rank-06-screens` from the latest `ranks`. Claude's helpers are there; use them as they are:

- `rankBadge(level)` gives the badge as an inline SVG with its text for screen readers, `rankText(level)` for example "Seasoned · Level 4", `troopRank(level)` the parts. A troop's level is `soldierLevel(r.xp || 0)`.
- `troopPortraitImg(r, owner, ' extra attributes')` gives the whole `<img>`: his own face once he has a name (class `veteranFace`), otherwise the picture of his type. Until Claude's pictures are in (ticket 5) a named troop still gets the picture of his type, and the image swaps itself later. `troopPortrait(r, owner)` gives only the address.

1. **Troop cards** (`campaignRegimentCard`, full and compact), **short rows** (`campaignRosterInline`) and everywhere a single troop is picked (Choose troops, reserves, transfers): the badge beside the level, at least 18 px, and `troopPortraitImg` in place of today's picture. "Lv 4" in the corner and "Level 4" beside the health say the same thing twice: put the badge and "Seasoned · Level 4" there once.
2. **A named troop's portrait** gets a thin gold frame with a small laurel at the bottom. The head must not be cut off: his picture is square, with the face in the upper half.
3. **The roll of named veterans** shows portrait and badge.
4. **Prisoners:** the same, in the colours of the house he comes from.
5. **The battle's own cards** (the chosen troop's card, the army list during a battle, the report after it): the badge, and the portrait for a named troop.
6. **When he earns his name** the report shows his new portrait beside "Earned a name". When a troop goes up a level the text names the new rank only if the rank's name changed.
7. **Master Orrin** explains the badges once, the first time a troop of yours becomes Seasoned, in two short sentences.
8. A section in `README.md`: the table above and what a name changes.
9. A check for the cards, the roll, the report and the lesson at 430 and 390 px.

## Tickets 1, 4, 5 and 7 (Claude)

1. The badge is drawn from one set of shapes for the screens and for the battle, painted once for each size and then copied, so that fifty men cost nothing you can measure.
4. The picture maker photographs each figure with and without the `Vet` parts and keeps only what differs. The game lays that over the body, under the head. One small extra picture for each named man, none for the others.
5. One sheet for each troop type, tier by face, lit like the lords' portraits, with a mask for the house's colour; loaded when the first named troop is shown.
7. Battle speed with fifty troops, all of them named, against the version before; campaigns saved before this version; pictures before and after.

## Merging

Claude reviews each pull request against its ticket and merges it into `ranks` when the checks pass. `ranks` goes into main only on Mark's word, after `veterans` (v0.124.0).

# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Art ticket 2 is ready: PR 116". Never merge pull request 59.

---

## Status: READY

One series has an open job: **a castle of its own for each house**. Ticket H1 came in fast (PR 234) and has a round of changes that is READY; H2 to H5 follow one by one. Thank you for the four mountain castles.

A second, separate job is READY too: **the three legendary figures, ticket F1** (below the castle tickets). The two share no files, so do them in either order, each in its own pull request.

**v0.147.0 is in main** (Dec 29), on Mark's word: "Merge the 23 climbs". Claude's 23 castles, Coldwater among them, have all six levels in the game now. Your castles still go into the branch `castle-six-levels`, which stays open for them.

**v0.146.0 is in main** (Dec 29), on Mark's word: "Yes merge all of that!" It holds your promotion explanations (PR 226) and your rival armies with a character (PR 227). Don't merge those two pull requests: their work is in, with changes. Claude corrected the words for Speed and Skill, because the real-time battles work differently from the old ones: Speed makes a fighter walk and strike faster, and there is no general dodge, follow-up attack or critical hit.

**v0.145.0 is in main** (Dec 29), on Mark's word: "Yes merge all of that!" It holds your four mountain castles, Stormcairn (PR 229), Obsidian Pass (PR 230), Flintspire (PR 231) and Marshgate (PR 232), fitted to the map by Claude. Each of the eight mountain castles now has six looks, one for each castle level. Don't merge pull requests 229 to 232: their work is in, with changes.

**v0.143.1 is in main** (Dec 29), all on Mark's word. New since v0.137.0: the first mountain castle (v0.138.0), a memory limit for the map after a crash on Mark's iPhone (v0.138.1), your crown standings (v0.139.0), many more of your trees (v0.140.0), four castles in one piece with their mountains (v0.141.0), better-looking battles with your four jobs (v0.142.0), and 23 regular castles with a look of their own (v0.143.0).

**v0.135.0 is in main** (Dec 28), all on Mark's word. Your work in it: the lords in front (PR 212), the 12 outlaw captains (PR 213), the paid troop transfers (PR 214, with every starting troop left free to move) and the rival officers' figures with the crown on the right leader (PR 215), all as v0.134.0; the new faces (PRs 204, 206 and 207) as v0.133.2. Farms, caravans and the natural map are in too. Nothing of PRs 209 and 211 is missing any more, so they can be closed.

**v0.136.0 is in main** (Dec 28), on Mark's word: "All three". It holds your docks (PR 217, bigger button included), your marker on the royal menu (PR 218) and Claude's fix for a settlement that jumped back to its Land tab. That jump is what failed your docks check..

### READY: a castle of its own for each house, tickets H1 to H5

Mark called the grand castles "all magnificent" and then asked for a real climb: "I need the lower level castles to look a lot less working their way up to those grand castles". He saw that climb on six castles, and on Dec 29 he said "Yes merge all of that!", which covers building it for all 46. Claude has drawn 23; these are the other 23, all yours to design.

For every job: read "The rules", "How each house builds", "The 46", "The climb: six levels" and "Limits" in [HOUSE_CASTLES.md on the branch castle-six-levels](https://github.com/Markymarkfeb15/house-metal/blob/castle-six-levels/HOUSE_CASTLES.md) first. Look at the house's castles in `tools/campaign-art/house_castles.py` (levels 4 to 6) and `house_small.py` (levels 1 to 3). Branch from `castle-six-levels`, pull request into `castle-six-levels`, never into main.

**The bar is Coldwater.** Mark, Dec 29: "Cold water is SO COOL!!!! That's the originality I'm talking about!!!!" Read ["The bar: Coldwater"](https://github.com/Markymarkfeb15/house-metal/blob/castle-six-levels/HOUSE_CASTLES.md) and look at [its six levels](https://github.com/Markymarkfeb15/house-metal/blob/castle-six-levels/tools/campaign-art/proofs/coldwater.webp) before you draw anything. It is `coldwater()` in `tools/campaign-art/house_castles.py` (levels 4 to 6) and `house_small.py` (levels 1 to 3). Every castle needs **one bold thing of its own that you can read at map size,** as Coldwater has its mine wheel: a thing, not a way of placing towers. It takes up a quarter of the picture or more, stands clear of the walls, is there from level 1, and two or three small things in the yard tell the same story. Test: the level 6 picture, 90 pixels wide and black all over, must still show which castle it is. The ideas below are new since Dec 29, 12:30 PM; where an older text differs, these count. A bolder idea of your own is welcome if it fits the house and no other castle has it: say so in the pull request.

- One file for each castle, `tools/campaign-art/house-castles/<name>.py` (small letters, a hyphen for a space), with `NAME`, `GATE`, `GATES`, `castle(size)` and `small(level)` as "How a castle is made" says. New pieces are welcome in your own files.
- **The six levels:** 1 is a homestead: a fence or garden wall, one small house or tower, a shed with a straw roof, under half as wide as the grand castle. 2 is a strong house behind a low wall or stockade. 3 is a small stone keep with a real gate and at most one main tower. 4, 5 and 6 are `castle(1)`, `castle(2)` and `castle(3)`: a true castle, a great castle, the grand castle. Every step must be plain to see on the map.
- The castle's one big idea (the table) is there from level 1, small. Nothing that gives the castle away may be missing at a later level. No two level 1 castles may look alike.
- `roof` and `cloth` take the owner's color, so level 1 needs a roof in `roof`; sheds have `thatch`.
- Draw and pack twelve pictures a castle: six levels, summer and snow, at 20 pixels and 20 samples. Commit the packed pictures and the list `assets/campaign3d/house-castles-art.js`. The castle is then on the map by itself.
- Don't change the kits, `house_castles.py`, `house_small.py`, `house-castles.js`, `index.html`, `landscape.js`, the tests or another castle. If a kit lacks something, say so in the pull request.
- Run `ONLY='house castles: every one an original,house castles: on the map,memory: zooming in and out keeps to its budget' node tests/check.mjs`; all three must pass.
- Put two contact sheets in the pull request, at one scale: each castle at levels 1 to 6 side by side in its house's color, in summer and in snow; and one picture of each on the map at level 1, 3 and 6. Then comment on pull request 59 that the job is ready.

**H1, changes. READY: Crimson and Raven (4 castles).** Same branch `house-castles-h1`, same pull request 234. Merge `castle-six-levels` into it first. Claude's review: the climb is right at every level, the files are clean, and all tests pass here too. What is missing is the one bold thing; right now three of the four are towers in an empty court.

- **Bluedale, the best of the four:** keep the two leaning keeps and the stack of bridges. Make them two ravens face to face: each keep's gable ends in a big dark hooked beak pointing at the other, with one lit round window as the eye. The beaks and eyes are there from level 2; the one house of level 1 has them too.
- **Redcliff, a castle that is a tournament ground:** the ring is one tiny tent now, and the court is empty. Fill the whole court with a sand ring and its long striped rail, stands of benches under striped awnings (`cloth`) down both sides, a row of tents, lances in racks. Lower the front wall so you look into it. The galleries between the towers are grandstands with pennants. Level 1 already has a short rail, a tent and one small stand.
- **Ashenfield, a giant's lance and shield (now the plainest, a lighthouse on a plate):** the round roof becomes a shield: a low dome with ribs, a broad gold rim and a gold boss where the tower comes through. The tower becomes the lance: no hat, one long taper from the shield to a gold point, a flared hand guard at its foot and a spiral stripe in `cloth` all the way up. Level 1 is a round hut with the shield roof and a short lance.
- **Willowbank, a giant raven's nest:** the ravens are good, but there is no nest. Take the roof off the middle tower and put a huge nest of woven beams on it, a third as wide as the castle, ragged at the rim, with lamplight from inside, and ravens on the rim and round it. Turn the gables inward so they look up at it, and make them black at the edges. Level 1 has a small nest on a post beside the house.
- **For all four:** a real gatehouse from level 4 (a plain arch in a flat wall is for level 3), and something in every yard. Level 6 must have more to see than level 5, not only more height.
- **New pictures:** draw them as before. If your Blender has no denoiser, say so again; Claude can redraw the final pictures.

**H2. WAITING for H1: Thorn and Sun (4 castles).**

- **Oldmill** (House Thorn): the mill that is a castle. A timber hall on stilts over its own millrace, with a waterwheel as tall as the hall turning at its side.
- **Briar Glen** (House Thorn): one giant hollow log, as wide as a keep, stands on end. A ramp of galleries winds round it from the gate to the top, with lamps in its knot holes. It is a building of cut timber, not a tree.
- **Brackenfield** (House Sun): a giant sundial. Two sunlit courts are its face, with gold hour stones round the edge, and the long gilded hall between them rises to a point like the blade that throws the shadow.
- **Glenwatch** (House Sun): a gate as big as a castle. In its arch, between two dome towers, hangs a sun disc as tall as a house, with gold rays and a fire behind it.

**H3. WAITING for H2: Dragon and Moon (5 castles).**

- **Wildmere** (House Dragon): a dragon with its wings spread. Two great wings of ribbed roof reach forward round the court, the hall between them is its back, the gate its open jaws.
- **Amber Downs** (House Dragon): a coiled dragon. One ramped hall with a spined roof winds twice round a pit of fire, its tail at the gate and its head at the top.
- **Stormrest** (House Dragon): two dragons' necks rise from two halls and cross high over the gate, each ending in a horned head with fire in its mouth.
- **Stonebrook** (House Moon): a stair of round pools. White terraces, each with its own still pool, the water falling from one to the next down to the gate.
- **Birch Hollow** (House Moon): a full moon and a new moon. One white dome that glows, one dark dome with only a thin bright crescent, joined by a bridge.

**H4. WAITING for H3: Wolf and Crown (6 castles).**

- **Northpass** (House Wolf): a giant's shield laid on a hill. One great round hall on a mound; its roof is a round shield of planks with an iron rim, the boss in the middle an open smoke hole with fire under it. Keep it clearly apart from Ashenfield: wood, iron and fire, no tower.
- **Copperhill** (House Wolf): a giant's stair of longhouses, each roof starting where the last one ends, and at the top a copper war horn as long as a hall, its mouth out over the gate.
- **Thistledown** (House Wolf): a longship turned upside down. The hall's roof is the hull, keel up, with ribs, planks and the carved prow, on posts over the marsh.
- **Whitewater** (House Crown): the palace is a fountain. Water pours from under the middle tower down a grand stair as wide as the court and round both sides of the gate, with three crown-topped towers above it.
- **Mistvale** (House Crown): the longest bridge in the land. A royal bridge of tall arches takes up most of the castle, lions and lamps along it, and the palace stands on the far end like a crown.
- **Sableford** (House Crown): a chess king and a chess queen. Two towers shaped like the two pieces, on a court of black and white squares, with a hall of windows between them. Plain shapes of your own, not a known chess set.

**H5. WAITING for H4: Stone, Char and Vein (4 castles).**

- **Westmere** (House Stone): the rolling door. One unbroken ring of drum towers round a green, and beside its gate a round stone door as tall as the towers, standing on edge in its groove.
- **Amberbank** (House Stone): a five-pointed star of sharp sloping bastions, plain from any height, and in its heart one low dome with a window of glowing amber at the top.
- **Winterbarrow** (House Char): a furnace as big as a keep, shaped like a bell and glowing through its slits, in a black round ward whose moat is melted iron.
- **Saltfang** (House Vein): a castle upside down. Terraces with houses in their walls go down into an open mine, blue crystal shining at the bottom, copper cranes leaning over the rim. No wheel: that is Coldwater's.

Claude opens the next ticket as soon as the one before it is looked over. Of the castles, do only the changes to H1 now.

**While this runs:** the map itself, `landscape.js`, `map-memory.js` and the 23 regular castles that already have their own look belong to Claude.

### READY: the three legendary figures, ticket F1

Mark, Dec 29, after seeing Claude's review of your pull request 233: "Send the fixes". The three are easy to tell apart, and the skull mask, the crown and the staff are strong. These fixes come before anything else is built with them.

Work on your own branch `legendary-encounter-art` and update **pull request 233**. It stays a draft; don't merge it. Change only `assets/legendary3d/models/`, `tools/battle-art/legendary-encounters.py` and `LEGENDARY_ENCOUNTERS.md`. Don't touch the lords' own files, the game's code, the manifest or the tests.

1. **Mountain King, first and most: make him a giant.** Standing, his crown is at 3.16 m and Vorrak's head at 2.73 m, and he has Vorrak's body, stance and armor, so he reads as Vorrak in a helmet.
   - **Size:** about 4.2 m to the tip of the crown, not counting the hammer, with shoulders at least one and a half times as broad as Vorrak's. Build him heavier too: a thick neck, long heavy arms, big hands and wide feet, not the same man scaled up.
   - **Armor of his own:** no part of Vorrak's black plate may still be recognizable. Replace the thigh plates, shin plates, breastplate, belt and the small brown boots with stone, rough iron and hide that belong to a mountain.
   - **Chest:** the granite slabs sink into the breastplate and leave black outlines. They must sit on top and be whole.
   - **Back and helmet:** the back is bare and the helmet is a smooth pot. Carry the stone over his back and shoulders, and give the helmet a shape.
2. **Hollow Knight.**
   - **Shield:** it hangs in the air beside his open hand, straps and all. Put his forearm through the straps or his hand on the grip, with no gap in any view or move.
   - **Mask:** a grey lump from the face underneath sticks out at the mouth. Nothing may poke through, and the mask should close round the helmet instead of lying on it like a plate.
   - **Shield mark:** a loop with a tail reads as a balloon on a string. Make it a broken ring or a sword snapped in two, clear at battle size.
   - **Less like Braxton:** the chest, belt, tabard and quilted coat are still his. Change enough that nobody takes him for Braxton in grey.
3. **Ash Witch.**
   - **Hands:** the right one is pale skin and the left one orange. Both the same: bare, or both in the same glove.
   - **Hair:** brown hair shows under the grey at the face and on top of the head. All of it ash grey, with no bald patch at the back.
   - **Less like Nyra:** the robe and the cape have Nyra's cut and nearly her color. Give her a silhouette of her own, for example a burnt, ragged hem and torn sleeves.

**Limits for each figure:** at most 2.5 MB and 90,000 triangles. The Ash Witch already has about 85,000, so take something away before you add. `Idle` and `Walk` stay. `node tools/battle-art/check-model.mjs assets/legendary3d/models/*.glb` must say GOOD for all three.

**Put in the pull request:** each figure from six sides; the moves (stand, walk, attack, hit, fall); a close look at the hands, face and shield; and one picture at one scale with the Mountain King beside Vorrak, the Hollow Knight beside Braxton and the Ash Witch beside Nyra. Then comment on pull request 59 that ticket F1 is ready.

How the encounters work in the game isn't decided. That is Mark's choice, so build no rules, places or rewards.

### The sharper dock

**Done, thank you** (PR 219). It is in main as v0.137.0 (Dec 28), on Mark's word: "Merge the docks". Claude moved the ship clear of the jetty and onto open water at every dock, let the piles end at the water, uncovered the planks and put the crane at the far end. **WAITING:** nothing more for you here right now.

### Better-looking battles, tickets L3, L4, L5 and L6

**Done, thank you** (PRs 221, 222, 223 and 224). All four are in main as v0.142.0, on Mark's word: "No crash, merge all". Your engines stand at the sieges, your moves give nearly every figure a second swing and a second fall, your houses fill the town behind the wall, and your banks, hedges, ferns and dropped gear lie on the field. Claude toned the hides on the engines to brown. **WAITING:** nothing more for you here right now.

### Lords' second weapons

From v0.131.0 a lord can change weapon in the middle of a battle, but his figure still shows the first one. The plan is [HOUSE_ART.md on the branch second-weapon-figures](https://github.com/Markymarkfeb15/house-metal/blob/second-weapon-figures/HOUSE_ART.md), kept by a seventh Claude thread.

**Art ticket 17 (PR 208) is done, thank you.** All 24 weapons sit well in their hands. Claude changed one thing: Nyra now holds her scythe by its haft. It is in main as v0.132.0, on Mark's word. **WAITING:** nothing more for you in this series right now.

### Clearer campaign, simpler battles

Mark, Dec 27: "How can we improve what we already have?" He picked four things and wants battle orders, formations and stances removed. The plan is [CLARITY.md on the branch campaign-clarity](https://github.com/Markymarkfeb15/house-metal/blob/campaign-clarity/CLARITY.md), kept by a seventh Claude thread.

**Ticket C3 (PR 201) is done, thank you,** and so are your governor card (PR 203) and Gear tab (PR 205). All three are in main as v0.132.0, with Claude's part, on Mark's word. Ticket B3 isn't needed any more: Orrin's battle lessons changed when the orders came out. **WAITING:** nothing more for you in this series right now.

**While this runs:** the season report, taxes, loyalty and the whole battle screen belong to Claude.

### Speed

Mark, Dec 27: "We need speed improvements big time". The plan is [SPEED.md](SPEED.md), kept by a sixth Claude thread. The work happens on the branch `speed`; pull requests go into `speed`, never into main.

**All three of your speed jobs are done, thank you. WAITING:** nothing more for you in this series right now. Tickets 2 (PR 195) and 3 (PR 196) are in main as v0.126.2 (PR 198, merged on Mark's word). Ticket 4 (PR 197) is in main as v0.126.3 (PR 199, merged on Mark's word).

**While this runs:** `assets/campaign3d/map-painter.js`, `map-painter-worker.js`, `draw`, `drawCampaignLayers` and the map's touch and scroll handlers belong to Claude. New map art can wait for this series, or go on a draft that isn't merged into main until `speed` is in.

### Ranks, and armor and portraits for named troops

Mark, Dec 26: "I like the idea of rankings somewhere visible on the troops. This kind of goes with names, but I want a visible change to their armor and for them to get a different portrait once named." The plan is [RANKS_AND_ARMOR.md](RANKS_AND_ARMOR.md), kept by the fourth Claude thread.

**All your rank jobs (tickets 2, 3, 5, 8, 9, 10a, 10b and 10c) are done, thank you. WAITING:** nothing more for you in this series. Mark saw all 22 kinds together on 26 Dec and said "Merge v0.125.0"; it is in main as v0.125.0 (PR 180), your models and portraits included.

### Named veterans and signal beacons

The plan is [VETERANS_AND_BEACONS.md](VETERANS_AND_BEACONS.md), kept by a fourth Claude thread. All three of your jobs (veteran tickets 2, 4 and 6) are done and merged into `veterans`, thank you. **WAITING:** nothing more for you in this series. All of it is in main as v0.124.0 (PR 173, merged on Mark's word).

### Troop gear and castle defenses

The plan is [GEAR_AND_DEFENSES.md](GEAR_AND_DEFENSES.md). All four of your jobs are done, thank you. **WAITING:** nothing more for you in this series. All of it is in main since v0.123.0 (PR 171, merged on Mark's word).

### Visual improvements

The plan is [VISUALS.md](VISUALS.md), kept by a second Claude thread. **WAITING:** nothing more for you in this series, thank you. Your four visual jobs are in main since v0.123.0. Your forests (PR 155), farms (PR 184), castles (PR 190), tree kinds (PR 188), dusk and mist (PR 160), faster map opening (PR 170) and varied villages (PR 183, merged through PR 193 as v0.125.8) are in main too.

### Province specialties

Mark said yes to all five province specialties. The plan is [SPECIALTIES.md](SPECIALTIES.md), kept by a third Claude thread. Both of your jobs are done, thank you. **WAITING:** nothing more for you in this series. All of it is in main as v0.120.0 (PR 161, merged on Mark's word), your landmarks and province screen included.

---

## Done

- Dec 27: v0.132.0 is live in main on Mark's word ("Merge those too"): the campaign update with your settlement screen (PR 201), governor card (PR 203) and Gear tab (PR 205), the bigger battle screen without battle orders, the lords' powers, and the second weapons with your 24 models (PR 208).
- Dec 27: art ticket 17 (PR 208, the lords' 24 second weapons) merged into `second-weapon-figures`. Claude added a name for the haft of a scythe, so Nyra holds hers upright, and made the battle pictures.
- Dec 27: clarity ticket C3 (PR 201, the settlement screen in four parts) passed review and is part of the campaign update.
- Dec 27: v0.126.3, the quicker season end (PR 199, your PR 197), is live in main on Mark's word. The speed series is finished. `index.html` has about 3 KB left under 3 MB, so new code goes into files under `assets/`.
- Dec 27: v0.126.2, the much faster map (PR 198), is live in main on Mark's word. Speed ticket 4 (PR 197, a quicker season end, about half the time with byte-identical results) passed review and becomes v0.126.3 when Mark says yes.
- Dec 27: speed tickets 2 (PR 195, roads and scenery) and 3 (PR 196, 3D lords without a stop) merged into `speed` with no change needed; every test passed on both together. Speed ticket 4 is READY.
- Dec 27: the sharp map (PR 194) is in main as v0.125.9. New plan "Speed" (SPEED.md) from Mark's message that day: two tickets for Claude, three for ChatGPT.
- Dec 27: varied small villages (PR 183, through PR 193) merged into main as v0.125.8, on Mark's word. After any change to `assets/battle3d/still/index.js`, refresh `CIVIC_ART_FINGERPRINT` in `index.html` (`tools/campaign-art/refresh-civic-art.mjs`), and keep `index.html` under 3 MB: it has about 3 KB left.
- Dec 26: rank tickets 10a (PR 185), 10b (PR 186) and 10c (PR 187) merged into `ranks`, and v0.125.0 (PR 180) goes into main on Mark's word. No ChatGPT jobs left in the rank series.
- Dec 26: v0.124.0, named veterans and signal beacons (PR 173), is live in main. Rank tickets 3 (PR 179), 8 (PR 182, the swordsman's finer helmet and sword) and 9 (PR 181, his portraits) merged into `ranks`. Rank ticket 10 is READY.
- Dec 26: rank ticket 5 (PR 178, 43 painted portraits) merged into `ranks`; rank ticket 3 (PR 179, the armor of the fifteen house units) approved, merging when its checks are green. Claude bakes the battle pictures and tests v0.125.0.
- Dec 26: rank ticket 2 (PR 177, the armor of named troops on all seven types) merged into `ranks` with no change needed. Claude is baking the battle pictures. Rank ticket 3 is READY.
- Dec 26: new plan "Ranks, and armor and portraits for named troops" (RANKS_AND_ARMOR.md), from Mark's message that day. Seven tickets: four for Claude, three for ChatGPT. Rank tickets 2 and 5 are READY; Claude took ticket 6.
- Dec 26: veteran ticket 6 (PR 176, the alarm on screen) merged into `veterans` with no change needed. No ChatGPT jobs left in this series.
- Dec 26: veteran ticket 4 (PR 174, named veterans on the campaign screens) merged into `veterans`. Claude changed two small things: hired companies show no battle count (they never earn names), and the short rows show every troop's real level. Veteran ticket 6 is READY.
- Dec 26: veteran ticket 2 (PR 172, the three beacons) merged into `veterans` with no change needed. Claude baked them; the fire starts at the height given in the README.
- Dec 26: visual ticket 6 (PR 169, four heads for each troop type) passed review with no change needed. Claude splits each figure into a body and four heads for the battles (visual ticket 9).
- Dec 25: visual tickets 2 (PR 165, townsfolk), 4 (PR 166, banners, rubble and victory props) and 8 (PR 167, market stalls and livestock) merged into `visuals` with no change needed. All baked and in the game.
- Dec 25: gear tickets 6 (PR 158, castle works), 7 (PR 159, defense models), 2 (PR 162, the fourteen pieces of gear) and 3 (PR 164, the Armory's gear screen) merged into `gear-defenses`. Everything is baked and in the battles. Claude changed a few small things: the flanged mace's head is a quarter smaller (it read as a white flower), the great axe's blades sit closer to the haft, the tower shield hangs from chin to shin, stakes are drawn larger with room between them, and the second gate is painted into the wall's face. Rivals now order castle works at 1,100 G and every six seasons, which settles 'long AI campaign' (325 provinces, leader 35; three other seeds agree).
- Dec 25: specialty ticket 4 (PR 163, province row, castle texts, Master Orrin's lesson) merged into `specialties` with no change needed. No ChatGPT jobs left in the specialties plan.
- Dec 25: specialty ticket 2 (PR 156, the five landmarks) merged into `specialties` with no change needed. Claude set their size on the map, found clear ground for each and put the badge above. Specialty ticket 4 is READY.
- Dec 25: new plan "Five province specialties" (SPECIALTIES.md), after Mark's yes that evening. Five tickets: three for Claude, two for ChatGPT. Specialty ticket 2 is READY.
- Dec 25: Claude's gear tickets 1 (troop gear) and 5 (ditch, moat and second gate in battle) are on `gear-defenses`. Gear ticket 3 is READY, last of the gear jobs.
- Dec 25: the first part of the visual improvements (castle walls, victory scene, living map, painted minimap) is in main as v0.119.0 (PR 157, merged on Mark's word). Your visual tickets 2, 4, 8 and 6 are unchanged: branch from `visuals`, which is level with main again. Their models replace the simple stand-ins.
- Dec 25: new plan "Five visual improvements" (VISUALS.md), from Mark's pick that evening. Nine tickets: five for Claude, four for ChatGPT. Visual tickets 2, 4 and 8 are READY after the gear jobs.
- Dec 25: new plan "Troop gear and castle defenses" (GEAR_AND_DEFENSES.md), from Mark's pick that evening. Eight tickets, four each. Gear tickets 6, 7 and 2 are READY. Claude builds the rules meanwhile.
- Dec 25: oil ticket 2 (PR 153, cauldron, gallery and hand kettle) merged into `boiling-oil` with no change needed. Claude baked the three and put them into the sieges. Everything is in main as v0.118.0 (PR 154, merged on Mark's word).
- Dec 25: new plan "Boiling oil" (BOILING_OIL.md), from Mark's pick that evening. Oil ticket 2 is READY. Claude builds the rules meanwhile.
- Dec 25: feature ticket 9 (PR 151, goal signs and lessons) and the farm art (PR 150, barns, cattle and sheep) merged into `new-features`. Claude changed two small things: farms keep off the small roads, and one check now expects "Your troops remember losing". Everything is in main as v0.117.0 (PR 152, merged on Mark's word).
- Dec 25: feature tickets 7 (PR 147, trade wagons), 10 (PR 148, ladder and siege tower models) and 12 (PR 149, building them during a siege) merged into `new-features` with no change needed. The siege tower is baked and rolls to the wall in battle; ladders are drawn by the game so that they can be carried, raised and pushed over. v0.116.2.
- Dec 25: feature ticket 5 (PR 146, weather on the campaign screens) merged into `new-features` with no change needed. Ticket 11 (ladders and siege towers in battle) is built and uses `t.ladders` and `t.siegeTowers` from ticket 12.
- Dec 25: feature tickets 2 (PR 143, Frost and Raven) and 4 (PR 144, captives, torches, watch fire) merged into `new-features` with no change needed. Both captives, the torch light, the brazier at castle gates and the dropped arms are already in battle. Claude's tickets 6 (lord duels) and 8 (battle goals) are there too, so feature ticket 9 has its full text and is READY, last in the order.
- Dec 25: Claude's feature tickets 1 (prisoners, v0.115.0) and 3 (weather and night, v0.115.1) are on `new-features`. Feature ticket 5 now has its full text and is READY, after 2 and 4.
- Dec 25: new series "Prisoners and six new features" (NEW_FEATURES.md), from Mark's picks that day. 14 tickets, seven each. Feature tickets 2, 4, 7, 10 and 12 are READY, in that order.
- Dec 25: art fix 8 (PR 141, outlaws, officers, Royal Blade, two hands) merged into art-fixes with no change needed. Claude put the same new eyes on the archers, the mages, the woodland chief and the Thorn, Dragon, Moon, Stone and Vein units, which had the same empty faces. The Art fixes series is complete on ChatGPT's side. Set to WAITING.
- Dec 25: art fix 6 (PR 140, 23 men lords) merged into art-fixes with no change needed. Faces, necks, chest armor, shields, capes, axes and Hakon's hood are right. Art fix 8 is READY; it takes Isolde's and Selene's right hands along.
- Dec 25: art fix 4 (PR 138, the twelve women lords) merged into art-fixes with no change needed: legs, capes, house colours, axes and hands are right. Two hands are left, Isolde's and Selene's (the fingers around the grip still end in spikes); they go into art fix 6. Figures are now also photographed at nearly twice the size for close-ups, so small faults show more: check hands, faces and hems with `look.mjs head`. Claude makes those pictures. Art fix 6 is READY.
- Dec 24: art fix 2 (PR 137, 21 lords) merged into art-fixes. Claude then finished four things on the same models: helmets drawn up to a point (the round ones read as modern army helmets), the plates behind the thighs pulled in to the leg, the dark shield under the emblem on the waist cloth put back, and the house colour taken off the faces and beards. Keep to that in art fix 6. Art fix 4 is READY.
- Dec 24: new series "Art fixes" (ART_FIXES.md), from Mark's request to find every mistake in the art. Art fixes 2, 4, 6 and 8 are READY. House art v0.111.0 is in main.
- Dec 24: art tickets 8 (PR 126), 10 (PR 128), 12 (PR 131), 14 (PR 132) and 16 (PR 133) reviewed; every model passed with no fix needed. Special units are merged into house-art and the rest merges with Claude's PR that puts them into the game. The House art series is complete on ChatGPT's side.
- Dec 24: art ticket 6 (PR 123, first five special units) reviewed: every model is good and already fights in battle, with no fix needed; it merges when its checks finish. Tickets 8, 10, 12, 14 and 16 are READY, in that order.
- Dec 24: art ticket 4 (PR 120, cavalry) merged into house-art, with no fix needed. Claude's tickets 1, 3, 5, 7 and 9 are merged too; 11 and 13 are in checks. Ticket 6 is READY.
- Dec 24: art ticket 2 (PR 115, six foot soldiers) merged into house-art. They take every battle move without a fix and already fight in Claude's ticket 5. Ticket 4 is READY.
- Dec 24: new series "House art" (HOUSE_ART.md), 16 tickets, eight each. Ticket 2 is READY. Real-time battles v0.106.37 is in main.
- Dec 24: ticket 29 (PR 112) merged into real-time as v0.106.36. No ChatGPT tickets left in the real-time plan.
- Dec 24: ticket 27 (PR 111) merged into real-time as v0.106.34. Ticket 29 is READY.
- Dec 24: ticket 24 (PR 109) merged into real-time as v0.106.32. Ticket 27 is READY. Ticket 29 comes after it; Claude does ticket 28 (balance) meanwhile.
- Dec 23: ticket 25 (PR 104) merged into real-time as v0.106.31, after Claude's small check fix (the army bar now shows while setting up on the battlefield). Real-time v0.106.30 is in main (PR 106). Ticket 24 is READY.
- Dec 23: ticket 22 (PR 100) merged into real-time as v0.106.29. Claude's ticket 23 (PR 101) merged as v0.106.30. Ticket 25 is READY; ticket 24 is next after it.
- Dec 23: ticket 20 (PR 99) merged into real-time as v0.106.27. Claude's ticket 26 (PR 98) merged as v0.106.28. Ticket 22 is READY.
- Dec 23: ticket 19 (PR 97) merged into real-time as v0.106.26. Real-time merged into main as v0.106.25 first (PR 96, with Mark's feedback, the animations, ticket 17 and Claude's battlefield art, ticket 20b). Ticket 20 is READY.
- Dec 23: ticket 17 (PR 93) merged into real-time as v0.106.24, after Claude merged in v0.106.22 (Mark's feedback: big Pause, slower pace, bigger soldiers, gold and level-ups) and v0.106.23 (standing, walking and attack animations). Ticket 19 is READY.
- Dec 23: ticket 16 (PR 88) merged into real-time as v0.106.18, after Claude merged in the objective-battles fix (v0.106.17, in main) and renumbered it. Claude's tickets 21 (lord abilities, v0.106.19) and 18 (siege engines, v0.106.20) merged. Ticket 17 is READY (v0.106.24; v0.106.22 and v0.106.23 are Claude's follow-ups from Mark's feedback: a clear Pause, slower and bigger soldiers, gold and level-ups shown, then distinct standing, walking and attack animations).
- Dec 23: Claude's tickets 4, 5, 11 to 15 and 6 merged into real-time (v0.106.9 to v0.106.16): the first playable real-time battle. Mark said merge into main after ticket 6; real-time merged into main as v0.106.16 (PR 85). Ticket 16 is READY.
- Dec 23: Mark said to assign tickets 4, 5 and 11 to 14 and get to work. Claude took all six; ticket 4 (ChatGPT's commit on rt-04-limits) is PR 76. Queue set to WAITING.
- Dec 23: Claude's tickets 8 (PR 73, walking), 9 (PR 74, fighting) and 10 (PR 75, armies that think) merged into real-time as v0.106.5, v0.106.7 and v0.106.8.
- Dec 23: Claude's ticket 7 (PR 70, soldiers on an open field) merged into real-time as v0.106.4.
- Dec 23: ticket 3 (PR 71) merged into real-time as v0.106.3, with Claude's wording fix ("troops" in place of "soldier" on the Armory text). Claude's fix for two randomly failing checks (PR 72) merged too. Ticket 4 is READY.
- Dec 23: ticket 2 (Claude, PR 69) merged into real-time as v0.106.2. Ticket 3 is READY.
- Dec 23: ticket 1 (PR 68) merged into real-time as v0.106.1.
- Dec 22: Mark approved the 30-ticket real-time battles plan (REALTIME_BATTLES.md). Ticket 1 is READY.
- Dec 22: ticket 27 (PR 65) merged as v0.104.108. The battle plans series is complete.
- Dec 22: ticket 11 (PR 63) merged into battle-plans. Ticket 26 (Claude, PR 62) merged as v0.104.106. Ticket 12 (PR 64) merged as v0.104.107.
- Dec 22: Mark moved ticket 26 to Claude. ChatGPT's remaining tickets are 11 (now READY), 12 and 27.
- Dec 22: Claude's PR 61 (ticket 25, balance check; ticket 8's strength guard removed) merged into battle-plans as v0.104.104.
- Dec 22: PR 60 (ticket 13) merged into battle-plans as v0.104.103. Claude merged battle-plans into it first (its branch clashed with ticket 24).
- Dec 22: Claude's PR 57 (ticket 24, auto-resolve through the simulator) merged into battle-plans as v0.104.102.
- Dec 22: PR 58 (ticket 10) merged into battle-plans as v0.104.101.
- Dec 22: PR 56 (ticket 9) merged into battle-plans as v0.104.100.
- Dec 22: PR 55 (ticket 8) merged into battle-plans as v0.104.98.
- Dec 22: Claude's PRs 52 (ticket 22) and 53 (ticket 23) merged into battle-plans as v0.104.96 and v0.104.97.
- Dec 22: PR 51 (ticket 7) merged into battle-plans as v0.104.95.
- Dec 22: PR 51 (ticket 7) fix a8a91da passed both check runs and Claude's review; waiting for Mark's merge.
- Dec 22: ticket 7 opened as PR 51; in review.
- Dec 22: PR 49 (ticket 6) merged into battle-plans as v0.104.94.
- Dec 22: ticket 6 opened as PR 49; in review.
- Dec 22: PR 42 (ticket 5) merged into battle-plans as v0.104.93.
- Dec 22: PR 42 long AI campaign fixed (commit c8074c4: AI recruiting kept its rounding, leader back to 35 provinces). Claude merged battle-plans into the branch and moved it to v0.104.93.
- Dec 22: ticket 5 pay changed to follow current health (PR 42, commit 64f8397).

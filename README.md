# house-metal

The game is `index.html`. Its pictures are separate `.webp` files in `assets/art/`, named after their contents; add new art there rather than embedding it in the page.



## Lords on the campaign map

The 60 named lords look the same at every zoom. From 350% up they are live 3D models; further out, and while a model loads, the map draws small pictures made from those same models by `tools/battle-art/map-lords.mjs` (details in `assets/campaign3d/README.md`). Officers and outlaw leaders keep their drawn figures at every zoom. The green bars in the number plate under your armies are the moves they have left this season; the gold diamond on its left edge marks an army led by a lord.


### Buildings round the next twelve castles (v0.162.0)

Oakford, Breakwater, Barleydale, Northgale, Ashenbank, Redwater, Gloamwatch, Vesperhold, Marshgate, Pearlstrand, Glenwatch and Copperhill have buildings and a layout of their own now, like the first 15 castles: barracks, armory, stables and mage tower at six levels, by the rule in `HOUSE_HALLS.md` ("The climb"). Castles cut into a mountain can have a place of their own too (`hmCragPlace` in `house-places.js`). What each level costs and does is unchanged. The stored roads, land and opening pictures are made again for the new layouts. The drawings are in `tools/campaign-art/hall_sites3.py` (level 6) and `hall_climb2.py` (levels 1 to 5).

### Faster opening settlements and horizontal swipes (v0.161.0)

The campaign painter measures the fixed map surface once for each one-finger drag or glide, then predicts the same viewport geometry from the existing compositor translation. Resize, scroll and camera changes invalidate the measurement; the sharpness, overhang, saved campaign, and finger-to-map correspondence are unchanged. Across six equivalent simulated mobile horizontal flicks at 320% and 800%, native rectangle reads fell from 1,283 to 92, with identical drag and glide destinations.

On an eligible fresh 3× phone, the first settlement/flag sheet is also ready-made at the exact native pixel transform. Each of the eight common phone widths and seven playable houses has its own state proof; duplicate art is stored once (one roughly 22–27 KB lossless image for Chromium or 28–36 KB compressed native RGBA for iPhone/WebKit). Only the static over-sheet is replaced: the roads, rivers, borders, ground and moving armies remain native. The browser checks the source/version, exact state and viewport, file digest, and actual decoded canvas pixels before showing it. Missing, slow, unsupported or changed data falls back to native settlement painting with at most a short grace. Rebuild these generated art files with `node tools/campaign-art/bake-startup-scene-overviews.mjs` followed by `node tools/campaign-art/bake-startup-scene-webkit.mjs` after changes to opening art or the game's source mark.

The pinned v0.161 starter manifest explicitly declares the unchanged v0.160 landscape and scene cache compatible; all other version, source, state and placement mismatches retain the existing safe fallback.

### Faster first map, close-up scenery and optional artwork (v0.160.0)

A fresh Spring Y1 campaign can show its full lossless native landscape using a single content-addressed image shared by all seven houses. The game checks the release, source mark, native state signature, dimensions and digest before showing it; missing, altered, slow or incompatible art uses the ordinary worker. The opening scene and its saved cache still follow the existing painter, and a finished worker image is never replaced by an incomplete one. The bake command is `CHROME_PATH=/path/to/chromium node tools/campaign-art/bake-startup-overviews.mjs`; rebuild after a release/art or game-source change and verify the seven native hashes. The art cache never writes a campaign save.

Mountain surfaces and forest placements reuse exact, compressed, season/state-verified geometry for a close view; idle preparation stays off the opening map's critical path. Invalid or changed geometry falls back to the native layout. See `tools/campaign-art/bake-land-geometry.mjs` for regeneration and the matching source fingerprint checks.

Battle drawing modules and royal theater scripts/styles are fetched when their controls are used, not on campaign startup. Core battle rules, movement, shared atlases and portraits are unchanged and remain available. If optional art is unavailable, conventional controls continue to work and the player can retry. Native mobile checks exercise delayed and missing art, direct scene entry and saved tactical battles.

### House Diamond campaign completion (v0.159.0)

A fresh Diamond campaign gives each of its four lords a different 35-point starting stat budget: Chase is a swift ranged commander, Martha a heavy hammer bearer, Charlie a skilled spellcaster, and Ava a durable chimera. Their normal five-victory relics work: Jade Crescent, Diamondheart, Stormfang and The Emerald Flame. The Marsh Wardens culture favors spearmen and archers (+5% specialist power and the existing recruitment bonus), crystal income and markets; rival Diamond uses the same culture. Chase’s boomerang visibly spins out and returns without a second damage event, Martha throws rocks, Charlie’s ranged spell is visibly lightning, and Ava retains the previously approved dragon fire. No custom mastery or exclusive troop rules are added here. Tests exercise the actual phone chooser, recruitment and construction, first-season progression, legal frontier attacks, real-time battle, all eight weapon switches, five-victory relic rewards and save/reload.

### Opening the game and moving the map (v0.158.0)

The roads, sea lanes, the water's edge and the dry places of the towns are the same in every campaign, so they come ready made (`assets/campaign3d/baked-roads-data.js`) instead of being worked out on every visit. When the land, a castle's place, the ground its buildings take up or the way roads are laid changes, the game works them out itself and `speed: the baked roads are the ones the game works out` asks for a new file: `node tools/campaign-art/bake-roads.mjs`. The picture of the land and the scene the map opens with are kept between visits. Both are fetched while the game's script is still being read, so the next visit opens on the finished map. After a new version, or a little later in the same season, the earlier map stands in until the new one is painted.

One finger now moves the finished pictures themselves, as the pinch does, and the map's place on the page is set once, where it comes to rest. Lifted in full swing the map glides on; a touch stops it, and it does not glide where the phone asks for less motion. The faster the map moves, the sooner the strip ahead of it is begun.

### Buildings that start small (v0.157.0)

Levels 1 to 5 of the barracks, armory, stables and mage tower round the first 15 castles are drawn anew, summer and winter, by the castles' own rule: tents, sheds and small houses at levels 1 and 2, the big piece going up at 3 and 4, nearly there at 5, and only level 6 has it all. Metalhold's bear is a shed first, then a headless body in scaffolding with its head on the ground, then a cold bear beside a dry river. Streets, stalls and Coldwater's railway climb the same way. Level 6 is unchanged, and so is what each level costs and does. The rule is in `HOUSE_HALLS.md` ("The climb"), the drawings in `tools/campaign-art/hall_climb.py`.

### Castles that start small (v0.156.0)

Levels 1 to 5 of Claude's 23 house castles and of the mountain castles Pearlstrand and Marshgate are drawn anew, summer and winter, so only level 6 looks like the finished castle. Levels 1 and 2 are a humble home with no sign of the castle's big piece, that piece goes up through levels 3 and 4 in scaffolding, and at level 5 it stands bare and lower. Each castle has a start of its own, from Metalhold's smith's cottage to Oakford's saw pit. Level 6 is unchanged, and so is what each level costs and does. The rule and the plan for each castle are in `HOUSE_CASTLES.md`.

### Ava's dragon fire (v0.155.0)

Ava has a second weapon, like every other named lord: her dragon head breathes green fire. It reaches 12 meters, hits a little softer than her claws and also burns up to three enemies beside its target for a quarter of the damage. You choose it like any second weapon: tap it with Ava selected, or on her page. A rival's Ava may use it too. The jet and the flames are drawn by `assets/battle3d/dragon-fire.js` (`hmDragonFire`) from the shot in `w.shots`, so nothing new is saved. Her moves, a second swing and fall for her claws among them, are written in `tools/battle-art/creature.js`. Check: `Diamond native weapons on both tactical sides`.

### The crowning (v0.154.0)

When your claim to the crown is won, the game shows it before the window that has always told it. Your leader kneels before the realm, then stands crowned under a great window of colored glass, between the two giant beasts of the house. There is a scene for each of the seven houses you can play. A tap goes straight to the crown, and "Watch the crowning again" sits in the window under it. A leader who is captured or healing can't be crowned in the hall, so the window tells it alone. Code: `assets/scenes/crowning.js`; the pictures are drawn by `tools/scene-art/crowning.py`.

House Diamond's page in Meet the houses now shows Chase, Martha, Charlie and Ava in front of Diamondhold, like the other six houses.

### Zooming in and out (v0.154.1)

After a pinch the finished picture stays, larger or smaller, until the new one is ready. Before, the whole map was put together at once 0.1 seconds after letting go, which stopped the next pinch. Now the part on the screen is painted first and the room around it afterwards, while the map lies still. While two fingers move, all painting rests, in the painter as well; a picture for a zoom that has passed is dropped. Every picture file a scene needs is opened at once, and the lords get their new size one at a time. The finished map is the same as before: `speed: after a pinch the screen is painted first` in `tests/check.mjs`. How it works is in `assets/campaign3d/map-painter.js` (`hmPaperZoomed`, `hmPaperStays`, `hmPaperGrow`) and `map-painter-worker.js` (`mapPaperPause`).

### Moving the map (v0.153.1)

Swiping on across the map paints only the strip that comes into view and joins it to the finished picture; before, every step past the edge painted the whole picture again. The strip is begun before the finger gets there, rivers, trees and mountains outside it are left out, and nothing is redrawn between one swipe and the next. Lords hold their pose until the map lies still. The map looks as it did: `speed: swiping on paints only the new strip` in `tests/check.mjs` compares the joined picture with a full repaint. How it works is in `assets/campaign3d/map-painter.js` (`hmPaperAhead`, `hmPaperShift`, `hmPaperMerge`).

### A place of its own round 15 castles (v0.150.0)

The barracks, armory, stables, mage tower and market of the first 15 castles are drawn anew for their house, each castle in a layout of its own: melted iron runs from a giant bear's jaws at Metalhold, a wrecked ship squeezes Thornwall from both sides, a volcano smokes inside Charhold's border. Streets tie some of the buildings to the castle. Every building climbs six levels, humble at level 1, and each level adds something you can see; in winter they wear snow. What the buildings cost and do is unchanged, and a castle that isn't in the list keeps the buildings it had. `assets/campaign3d/house-places.js` holds the plots and streets, `house-halls.js` draws them, and `tools/campaign-art/hall_*.py` make the pictures in Blender. `HOUSE_HALLS.md` tells how to add a castle. (Mark, Dec 29: "I don't want every castle to be the same. I want them to be different and each have positional spice.")

### Small fixes from playing (v0.149.1)

A siege button that can't be used now is grey and says why, and the Siege button on the map scrolls to the siege. The top bar no longer crowds small phones, and the four ways to attack stand two by two. When a province without a lord is attacked, the news says that the defense settled itself.

### Meet the houses (v0.149.0)

The list of houses for a new game has one new button at its top. It opens a full picture of each house you can play: its great hall, its leader and its lords, side by side to swipe through. Tap a lord to read who they are and what they are good at. The buttons under the picture are the list's own, so choosing a house, the difficulty and the way back work as they always have, and the list itself stays as it was (`assets/scenes/choose-house.js`, pictures from `tools/scene-art/choose_house.py`).

### Your throne room (v0.148.0)

The royal council's menu has one new button, with a glimpse of your hall. It opens the throne room: a hall you swipe through, with your leader on the throne and your lords about the room. A lord who is captured or healing leaves an empty place. All 15 of the menu's entries have a place in the hall and press the menu's own buttons, with the same counts; leaving the hall leads back to the menu, which stays as it was. The hall grows with your capital's castle, from a smoky hut at level 1 to a golden great hall at level 6, and each of the six houses you can play builds in its own stone, under its own beast or sign (`assets/scenes/throne-room.js`, pictures from `tools/scene-art/`). Plans for the other scenes: `SCENE_SCREENS.md`.

### Every castle an original (v0.143.0)

The first 23 of the 46 regular castles are drawn anew, each in the building style of its house: iron citadels for House Metal, long pale halls for Frost, golden domes for Sun, longhouses behind a stockade for Wolf, and so on for all 15 houses. No two are alike. Each has three sizes by castle level (1, 2 and 3, 4 and up; a house's seat starts at the second), summer and winter pictures, and roofs and banners in the owner's color. The brown yard is gone, and the streets start at the castle's own gate. `assets/campaign3d/house-castles.js` draws them, `house-castles-art.js` lists the pictures, and `tools/campaign-art/house_kit.py`, `house_castles.py` and `pack_house_castles.py` make them in Blender. A castle that isn't in the list keeps the look it had. `HOUSE_CASTLES.md` has the styles, the rules and the plan for the other 23. (Mark, Dec 28: "I want all castles to be originals and to try and match the style of the house they belong to!!")

### Docks, a crown that counts what waits for you, and tabs that stay put (v0.136.0)

The crown button carries a count of what waits for a decision: an open war council, a noble without a seat, points to spend, a promotion, a captive, a free research slot. The royal menu lists them at the top, and each line opens the right page (`assets/campaign-ui/royal-actions.js`; it reads the campaign and never changes it). A settlement's tab stays where the player put it: Master Orrin's tips and lessons point at another tab instead of switching to it. ChatGPT's PR 218, and a fix of Claude's.

A dock can be built at any settlement with a sea lane: 250 gold, one season, no building slot. A crossing between two places of the same house then takes 1 movement instead of 2, or half a movement with a dock on both shores; enemy shores, blockades and every other rule of the sea stay as they were. Rival houses don't build docks yet, but use the ones they take (`assets/campaign3d/docks.js`). ChatGPT's PR 217. Since v0.137.0 the dock is drawn as a small harbor: whole planks on piles that stop at the water, a crane at the far end, a harbor house in the owner's colors and a moored ship, about half as large again up close. The ship lies on the side of the jetty with open water (`hmDockBerth`). ChatGPT's PR 219, with changes by Claude.

### Campaign castle courtyards (PR 190, v0.125.2)
Every campaign castle uses original, province-seeded decorative courtyard architecture: level-one territorial castles have alternate 3–6-building arrangements, starting seats have house-specific compounds, and levels 2–3 and 4+ have distinct upgraded layouts. A few variants include small decorative towers. Original wall progression, scale, location, collision reservation, ownership color, gameplay and tactical keep art stay unchanged; captured or upgraded castles choose the correct current owner and stage without a new save field. New atlases are tightly packed and loaded through a bounded campaign-only source cache.

### Lords in front, troops free to travel, and leaders you know by sight (v0.134.0)

Lords on both sides start a battle just ahead of their line, and your lord's card comes first. In 384 test battles played hands off this costs the player about 2 wins in 100. Any troop you trained or started with can be sent out of a settlement or join a lord, even if that leaves the place empty; only guards that a settlement raises for free later stay put (`localGuard` on the troop). Troops in campaigns saved before this carry no mark, so all of them can travel. Each of the 12 outlaw captains (`chief-person-00` to `-11`, by portrait) and each of the 32 rival officer faces (`officer-identity-G-weapon`, four heads to a group) has a battle figure like the portrait. When a rival officer leads an army without a lord, the crown, the name and the leader button now point at the officer. ChatGPT's PRs 212 to 215, with Claude's changes to 214 (starting troops stay free).

### Faces of their own (v0.133.2)

Named veterans, house elites and lieutenants no longer share a few portraits. Each job has new painted veteran faces, spread so two veterans of one house look alike only when the faces run out, and no two veterans of a house share a last name until the list does. All 15 house elites show their own full figure. Each of the 32 lieutenants is one whole painting, with armor fitted to the neck and cloth in the house color. Lieutenants already serving in a saved campaign keep their names and faces. The new veterans' shoulder plates are steel (`tools/battle-art/steel-shoulders.py`).

### Evolving castle districts and expanded campaign (v0.125.7)
Completed Barracks, Armories, Stables and Mage Towers add six distinct native architectural tiers, matched to every house's castle stonework, roof forms and heraldry. All 54 original territorial and royal seats have four full-sized exterior assembly sites (216 possible finished districts), each joined to an actual castle wall by a paved, double-sided low masonry corridor. Armories have working-yard details and a donkey, stables grow into two-horse paddocks, barracks have training yards, and mage towers grow balconies and an ornate crystal crown. Construction in progress does not prematurely change the picture.

The campaign now has 2.5× spatial room at the same detailed miniature size, with additional smooth widening at 18 constrained areas and local prepared mountain shelves. Province identities, adjacency, sea links, strategic sites, canonical climates, movement-point costs, economics, castle walls and tactical battle art/rules are unchanged. Fit-view names and markers remain readable; true routes and existing decorative scenery reflow around the maximum native footprints. Extra visible farm stamps use the expanded decorative space only; productive farm levels, food and income are unchanged. Newly founded optional secondary castles outside the preplanned 54 seats retain native compact districts until separately planned. Existing older campaigns are not migrated to the new visual coordinate layout. The four district building chains are unchanged; no extra Watch building chain or combat bonus is introduced. See `tools/campaign-art/CIVIC-DISTRICTS.md` and `tools/campaign-art/WORLD-EXPANSION.md` for the native source, placement and exact browser checks.

### Regional campaign tree species (PR 188, v0.125.3)
Broad layered oaks, tall narrow pines, copper and yellow-green maples, and dense cool cedars give the existing forest distributions distinct silhouettes. A deterministic maple variant replaces some existing oak choices while retaining every tree placement, size, road/water clearance, the fuller-forest density, and Ashborne bare and white trees. Seasonal colors and existing map cache budgets are preserved.

### Varied small villages (PR 183, v0.125.8)
Small villages have three, four, five or six houses or a split group, in all seven building styles. The layout belongs to the place, so it stays the same when the owner changes. Larger towns, village levels, income and saves are unchanged.

### A painter for the map (v0.126.2)

The map used to draw everything again for every tap, drag, march step and drift of weather, and to paint the whole landscape on the page's own thread at each step of detail. `assets/campaign3d/map-painter.js` keeps finished pictures instead: the land (painted by `map-painter-worker.js`, which runs this same game script up to its start-up line), the scene (roads, borders, villages, castles; painted in slices between frames) and, for every frame, only the live part (weather, highlights, names, armies, ships). The pictures reach a little past the screen, so a drag moves a finished map. What each picture depends on is in `hmPaperLandKey` and `hmPaperSceneKey`; the check `speed: the painters read nothing unannounced` fails when a painter starts to read anything else of the campaign. Without a worker, or with `?map=older` in the address, the older drawing takes over. In checks and tools, `await hmPaperSettle()` waits until everything is painted.

Road and scenery geometry use exact polygon edge bands, conservative distance bounds and stable route search. `ONLY="speed: road and scenery geometry" npm run check` verifies unchanged v0.125.9 road/scenery/sea fingerprints for a new game and every historical save, and bounds the actual geometry work.

Season planning reuses exact calculations only while their campaign inputs are unchanged: a read-only planning view is discarded before marching, fighting or recruiting, and the initialized lord roster is looked up live for that season. `ONLY="speed: exact season replay,speed: end season" npm run check` compares the complete saved state of every one of 24 seasons for Metal, Stone and Char against v0.125.9, counts work, and checks a real End season tap and same-turn invalidation.

### Sharp at every zoom (v0.125.9)
Since the campaign world grew, names and armies were blurry between about 280% and 450%. The sharp close layer now starts by the size of the land on screen instead of the zoom number: names, armies and castles from about 265%, the land itself from about 320%.


### The race for the crown (v0.139.0)

"Claim to the crown" in the royal menu opens the standings: who leads, the player's own house with what it still needs, and all fifteen houses ranked by the provinces they hold, with ties, claims and crownings. It shows the real rules (`crownStatus`, `crownNeed`) and changes nothing (`assets/campaign-ui/crown-standings.js`). ChatGPT's PR 220, laid out again by Claude.

### Lighter lords (v0.147.2)

Zooming in on Jeff closed the page on an iPhone. The lords near him came in as full 3D models of up to 26 MB each, every picture was held twice, and none was let go. Their pictures are now taken in at the size they can show, held once, and given back when nobody has seen the lord for nine seconds; new lords wait until the land around them is painted. They look the same. The check "memory: zooming in on a lord keeps to its budget" measures it.

### Braxton's shield (v0.147.1)

Mark, Dec 29: "Merge the shield fix". In battle Braxton's shield hung in the air beside the left hand. The battle rig took the shield's two arm loops for part of the board and kept the whole thing clear of the arm; now loops count as straps and the board comes close (`shieldFrame` in `tools/battle-art/moves.js`). Only Braxton's battle pictures changed.

### The climb of the 23 castles (v0.147.0)

Mark, Dec 29: "I need the lower level castles to look a lot less working their way up to those grand castles", then on Coldwater "That's the originality I'm talking about!!!!" and "Merge the 23 climbs". Each of the 23 castles with a look of its own now has a picture for every castle level, summer and snow: a fenced homestead at level 1, a strong house at 2, a small keep at 3, and at 4, 5 and 6 its three castle sizes, so only level 6 is the grand one. The castle's one idea (mine wheel, water, ship, longhouse) is there from level 1. The new models are in `tools/campaign-art/house_small.py`, the map takes the picture by level in `assets/campaign3d/house-castles.js`, and streets, taps, flag and name follow each level's gate and size. HOUSE_CASTLES.md has the rules, the limits and "The bar: Coldwater".

### Promotions that explain themselves, and rival armies with a character (v0.146.0)

Before a lord spends 350 G on a class, and before an officer is promoted, the card, its press-and-hold help and the question all show what it gives: every stat before and after, the extra troops, troop types and officers, and the class's own bonus (`assets/campaign-ui/class-promotions.js`, which only reads the real rules). The stat words follow the real-time battles: Speed quickens steps and blows. ChatGPT's PR 226, corrected by Claude.

Rival houses recruit more of their own kind of troops (`rivalRecruitmentTraditions`, 80% house and 20% lord), and lean up to eight points toward a counter when an enemy army stands next door. Starting armies, costs and limits are as before. ChatGPT's PR 227.

### Four more mountain castles (v0.145.0)

Stormcairn, Obsidian Pass, Flintspire and Marshgate stand in their own mountains, each with six looks from thatched homes behind a fence to the grand castle of level 6. ChatGPT designed them (`tools/campaign-art/cliff-castles/`); Claude redrew the levels, gave Marshgate its shore gate, causeway and medieval hall, and fitted all four to the map. `cliff_wild.py` writes their rock as nature left it. Behind them the great mountain breaks into buttresses and gullies (`hmCragWild`), and steep faces everywhere are drawn as cracked rock instead of flat bands. Where a province is narrow, as at Obsidian Pass, some of the four halls stand in front of the castle. Paths that go round the rock are curved.

### Six levels for the mountain castles (v0.144.0)

Mark, Dec 28 and 29: "I also want levels two and five" and "I need the lower level castles to look a lot less working their way up to those grand castles". Bluecross, Hearthwick, Marrowkeep and Pearlstrand have a picture for each castle level: a fenced yard at level 1, a low wall at 2, a small castle at 3, and from 4 to 6 the three looks they had before. `cliff_castle.py` takes the level; the low levels are built from `court`, `hut`, `lookout` and `palisade` in `cliff_kit.py`. The empty ledges above a small castle are broken rock (`WILD`), the same at every level, so the mountain never jumps when a castle grows. Province borders and trees behind a crag stay behind it, like the roads.

### A castle waits for its picture (v0.143.1)
When a castle was upgraded or captured while its picture file was closed to save memory, the older castle showed for about half a second. The map now keeps the last scene until every picture that was there before is back (`stillMissed` in `index.html`, `job.held` in `map-painter.js`). The check `memory: a castle that changes waits for its picture to open again` does this with all 23 castles that have a look of their own.

### A budget for the map's pictures (v0.138.1)
An iPhone closes a page that holds too much memory, and zooming in and out reached that. `assets/campaign3d/map-memory.js` now says how many bytes each keeper of painted pictures may hold (`HM_MEMORY`), on the page and in the map's painter. Rules for new art:
- A canvas that is no longer shown is emptied at once with `hmEmpty` (width and height 0). Safari counts it until it sweeps, and it sweeps late.
- A picture file that small pictures are cut from is a guest: `stillSheet` files close by themselves when nothing was cut from them for a few seconds (`asleep`) and open again when `stillPic` needs them. The last scene stays on the screen until no picture in the new one is missing (`stillMissed`, `hmSheetsWaking`).
- The painter works on one sheet, not on a stack of layers as big as the map, and keeps only a small stock of trees, rocks and stamps after each picture.
- After a battle its close-up figures go, and its other figures shrink to their budget.

The check `memory: zooming in and out keeps to its budget` counts every canvas and picture through six rounds of zooming at an iPhone's sharpness: about 300 MB now, 678 MB in v0.138.0. Saves, prices and rules are unchanged.

### ChatGPT's trees on the natural land (v0.140.0)

Mark, Dec 28: "I want every tree in the map to back to our trees chat designed." Every tree on the map is drawn by `reliefTree` again (oak, pine, maple, cedar and the others of PR 188), with the kinds, sizes, groves and spots the map had up to v0.134.0 (`woodlandTrees`, `scatterTreeArt`). On the natural land `hmWoods` only lifts them onto the slopes and leaves out those a crest hides. The Blender castles have no modelled trees. Tree pictures have a store of their own (`treeModels`) with a budget in `HM_MEMORY`.

Mark, Dec 28: "That's great on the trees but increase the amounts!" The trees of the first planting stay where they are and `hmThickenWoods` plants more between them: about 32,700 on the whole map instead of 7,300, forests most of all (about 340 in a forest province instead of 80). `HM_THICK` says how much land each new tree gets, for each terrain. Measured over the same zooming, all pictures on the page and in the painter take about 290 MB, the same as with the budget of v0.138.1 alone and 756 MB in v0.138.0. A deep forest takes up to a second longer to sharpen on the test machine.

### The Gate of the mountain at Bluecross (v0.138.0)

A castle carved into its cliff: a glowing gate between two stone guardians, wards above it and the keep on the summit. Castle level 1 has the gate and a first ward, level 2 adds the guardians, both wings and a keep, and level 4 the high keep with its spire. It has winter pictures, roofs and banners in the owner's color, and answers taps up to the spire. The four halls stand beside it on flat ground. `HM_CRAG` in `landscape.js` holds one line for each such castle. The pictures are modelled and lit in Blender: `tools/campaign-art/cliff_kit.py` (the pieces), `cliff_castle.py` (the designs), `cliff_pack.py` and `cliff_all.sh`. Hearthwick has the waterfall castle, Marrowkeep the climbing citadel and Pearlstrand the beacon lighthouse. At most two large castle pictures are kept; from far away a small pair does. `MOUNTAIN_CASTLES.md` is the plan for the others.

Since v0.141.0 castle and mountain are one piece (Mark, Dec 28: "I feel like the castles and the mountains should be one piece"). The pictures hold only the castle and the shadow it throws; the rock under it is the map's own mountain. `HM_CRAG_ROCK` has the shape of each castle's rock, written by the same Blender model, and `hmCragRise` raises the map's heights in that shape. `hmCragHills` gives each of these castles a mountain of its own behind it, with room left for farms, halls and roads; a river goes under the rock. A mountain castle keeps one size at every zoom, so it always fits its rock.

### Natural landscape (v0.135.0)

The campaign map's land is painted anew: ridged mountain ranges with valleys, real woods, rivers that widen toward the sea, winding roads and softer ground. `assets/campaign3d/landscape.js` does all of it; `?land=old` still shows the earlier painting for comparison. Roads join the same towns in the same places, and movement, food, gold and saves are unchanged. A winding road keeps to its own river bank instead of crossing twice (`hmFewestFords`). Bluecross has a castle built into its mountain (next section). Northwest of Metalhold stands one great mountain, with paths and a river on its shoulders (`HM_GREAT`).

### Trade caravans (v0.133.1)

Trade wagons are covered wagons with two horses and a driver, and a loaded cart behind where the road has room. They wear their house's colors, turn with the road in 24 directions and roll along it at the end of a season. Routes, gold, raids and taps are unchanged. The pictures come from `tools/campaign-art/bake-caravans.sh`; `assets/campaign3d/caravans.js` draws them, and `CARAVAN.size` sets how large.

### Farms of one size, natural boulders (v0.133.0)
Every farm on the campaign map covers the same ground, at every zoom and in every season; only the barn, crops and animals differ. `assets/campaign3d/farms.js` finds each farm a spot with room for the whole yard, away from roads, water, borders, castles, landmarks and other farms, and settles all of a province's spots at once so that building farms never moves one. The old flat fields (brown with green rows) are gone: vineyards and orchards beside the villages and out on the land. A forest or mountain province shows one farm in the new style once farms are built there. The two-sided gray wedges are now small groups of boulders, worked out as height maps with light, lichen and snow. Nothing in the rules changed; the farms are pictures only. `ONLY="every farm is the same size and stands clear" npm run check` measures it for the first season, for no farm buildings and for all of them.

### A map that notices lost pictures (v0.127.2)

A phone short of memory can empty pictures the map keeps. On an iPhone that turned the sea green and took the snow and gold off the land. The map now looks at its kept pictures before it paints, starts its painter afresh when one is empty, and only shows or stores a land picture whose open water is blue. Your campaign was never affected.

### Individual castle architecture and matching living districts (v0.127.1)
Each of the 54 established castle sites has its own original native three-dimensional architecture, with three cumulative visual construction stages at the existing core scale: long line fortresses, H-plan wings, courtyard rings, stepped rock citadels, prominent gatehouses and towers. The structure belongs to its place; capture changes the existing heraldry, not the actual architecture. Roof and stone styles are matched to each geographic house, with natural slate faceting for rocky seats. Every neutral starting castle has a complete fenced or walled settlement with several buildings and grows into its individual developed shape; Marshgate begins with its finished crossing and paired halls.

The four civic building types retain their six completed construction tiers and are 27.5% larger than the pre-redesign hall scale (15% smaller than the initial enlarged design). All 54 established seats have matching local native civic architecture: 24 reusable or individual motif sets reflect the actual site castle stonework, roof shapes, carved arches and timber, with seven genuinely matched shared neutral families. Native forms and site placement remain stable on capture; current owner heraldry still tints the buildings. Shared walled streets connect selected halls to one another and to actual native entrances; selected sites have a long-side stable or supported rooftop mage tower. Villages and farm art grow only within real land/road/neighbor clearance; figures and trees are more readable. A compact fit-view atlas preserves each native silhouette without fetching every full-size stage sheet at startup; even while the detailed sheet loads, the same site-specific castle remains visible, then sharpens to the original full native resolution. Captions follow the current completed halls instead of the maximum potential campus. Actual dry province geometry, strategic movement, economy, construction and tactical keeps are unchanged; optional later-founded castles continue their original compact art fallback. See `tools/campaign-art/SITE-CASTLES.md` for the measured native source and verification.

## Faster repeat campaign openings

The detailed overview keeps one disposable, lossless pair of terrain layers on the device (maximum 10 MiB). Ownership colours, castles, lords and living details are still painted fresh. Playing a season while zoomed in prepares that season's overview in idle time without moving the visible map; reopening the same campaign can reuse it. Changed land, buildings, map preferences or game code invalidate the picture. A first visit, rapidly closed page, unavailable storage or unreadable picture still draws the full map normally. A verified warm picture already decoding gets only a brief bounded asynchronous idle grace before a full repaint; real user input cancels that grace. No campaign save is changed. The native phone-sized regression plays a season at 483% zoom and checks that the reopened terrain pixels match an independent fresh render.

## Real-time battle speed (v0.125.6)

The battlefield has a compact tap-friendly speed gauge beside Pause/Resume: ½×, 1×, 2× and 3×. Mark's previous tactical 1× pace is now exactly ½×; new normal speed is twice the old normal speed (2× and 3× are four and six times the old normal speed). Only the wall-clock playback rate changes: the same fixed 0.1-second simulation ticks, combat, AI, objectives, health, rewards and rules are unchanged. The chosen speed is remembered separately from classic grid watch speed; an old in-progress battle keeps its original effective rate and reopens paused. Choosing a rate resumes playback, as before. The minimap stays uncovered, and deployment and classic-grid battles keep their own controls. Actual mobile-viewport tests compare exact combat state at equal ticks for all four rates, pause/reload, and touch targets. Ordinary troop bodies and faces are combined at native atlas resolution in a bounded, optional 12 MiB raster cache to reduce repeated draw calls; mirrored, glowing and named veteran details retain their original drawing behavior, and the game still renders normally if the helper is unavailable.

## Attack orders before the battle (v0.127.0)

While you set up a real-time battle, tap one of yours (or Box a group, Select all, Select type), then tap an enemy: that is who they attack first. Lords can be given a target too. **Show enemy** brings the other army into view without losing your selection, an arrow runs from everyone who has an order to his enemy, and a number on the enemy says how many are coming when it is more than one. Another enemy changes the order, the same one again undoes it, and **Undo** takes back the selected ones' orders or all of them. Dragging to a new place keeps the order.

Begin turns them into ordinary attack orders, so you can still change them during the battle. Whoever has no order picks an enemy on his own, and so does everyone whose enemy has fallen or run. A troop who can't get at his enemy yet (a shut gate between them, an enemy he can't see, an enemy in a duel with somebody else) also fights on his own and goes for him as soon as he can. Siege engines pick their own targets. The orders are in the save and count in auto-resolve. The code is `assets/battle3d/attack-orders.js`; the order is `u.aim` on the fighter. Check: `ONLY="attack orders before" npm run check`.

## Tougher bounty targets (v0.126.1)

A bounty you accept is a harder fight. While it is active, its target and everyone who fights beside them have more health, and hit harder by the same share: 10% at the lowest danger (Routine), then 15, 20, 25 and 30% (Legendary). The danger level is the one you accepted, and the card shows the share before and after. It counts in every battle against you where the target takes part, fought or auto-resolved. It exists only in battle: wounds, the danger rating, bounty pay and battle gold stay as they were, and it ends when the bounty is paid, abandoned or runs out. Conquerors who are wanted without you choosing them get nothing extra. The numbers are `BOUNTY_EDGE` in `index.html`; `bountyToughen` adds the strength when a battle is set up and `bountySoften` takes it off before the result is settled.

## The season report (v0.128.0)

The report after End season starts with what the season changed (gold, food, provinces), then **Needs your attention**: wars declared on you in one line, attacks, sieges, raids, lost provinces, falling loyalty and signal fires. **Your house** lists everything else of yours, with troops trained counted together, and other houses' news is folded into one line. A tap on a line with an arrow shows the place on the map. The code is `assets/campaign-ui/season-report.js`: `note()` hands it every line of the season, so nothing is cut off and a line that reads like last season's is kept. `S.seasonNews` holds the three lists and `S.seasonReport` the same lines in one flat list.

## Taxes and loyalty (v0.128.0)

Every province has a loyalty from 0 to 100, and its mood counts: **Devoted** (90 or more) gives 5% more gold and 5% more health for troops trained there, **Content** (60) pays in full, **Restless** (35) gives 10% less gold and 5% less health, **Angry** (below 35) 25% and 10% less. The rules are `LOYALTY`, `loyaltyMood` and `loyaltyDrift` in `index.html`, the same for every house.

- **Tax** is one choice for all your provinces. Normal lets loyalty settle at 85. High brings a fifth more and costs 4 loyalty a season. Low brings a fifth less, lifts loyalty by 4 a season up to 100, and prosperity grows a little faster. High tax is worth it for a few seasons: with the opening five provinces it is ahead of Normal for about 20 seasons and behind after that.
- Hunger costs 5 a season, occupation 4 and a siege 3. Governors who add loyalty now earn their keep. A conquered province starts at 55, so it is restless for a few seasons.
- Rival houses always take the normal tax.
- **Campaigns begun earlier** start with every province at 75 or more, once (`S.loyaltyRules`).
- The tax panel (`hmTaxPanel()` in `assets/campaign-ui/loyalty.js`) shows next season's gold for each choice.

In winter, armies get 10 less supply where the snow lies, in the south (`LAND_ZONE.snow`). House Frost doesn't.

## Named veterans and signal fires

Named veterans earn a permanent name by surviving battles, keep it with their experience and wounds, and gain extra maximum health once. Signal fires warn when an enemy crosses the border, including raids, sieges and outlaw incursions. The campaign alarm strip names the newest alarm and counts additional alarms; Show me centres the map on its chain, and dismissing it keeps the same alarms quiet until another lights. Tap a beacon for its owner and current warning, or see the provinces with lit fires in the season report. Orrin explains signal fires on the first alarm. Beacons change no troops, gold or combat bonuses.

## Ranks, and what a name changes

Every troop carries a badge for its level, at the left end of its health bar in battle and beside its level on the campaign screens:

| Level | Rank | Badge |
| --- | --- | --- |
| 1, 2 | Recruit | one or two iron studs |
| 3, 4, 5 | Seasoned | one, two or three bronze chevrons |
| 6, 7, 8 | Hardened | one, two or three silver chevrons |
| 9, 10 | Elite | a gold crown, then a crown over a gold bar |

Ranks show what a level already gives and add nothing to it. A troop who earns a name also gets a finer helmet with a crest in the colour of its house, a finer weapon, a gilded collar, a laurel on the breast and a cape in the same colour, over any armor and gear, and a portrait of its own face on every card. Rival houses' named troops get the same in their colours. Campaigns saved before this show it at once.

## Province specialties and focus

Each territory has one land specialty. Its map badge and the Settlement badge open the same card, showing the exact bonus, who receives it, and whether it works or why not. Working iron mines and horse pastures explain their castle's recruitment and Armory effects right on the relevant cards and in hold-to-explain help. The paid Province focus is separate and stacks with these bonuses. Orrin points out the first working specialty you own once, including on existing saves.

## Battles and regiments

Every regiment is a persistent fighter with its own type, current/max health and experience. Regiments keep their identity when assigned, transferred or healed; a destroyed regiment is removed. Older saves migrate to the regiment-only roster, including battles already in progress.

Your army fights sensibly by itself, by the same rules as the enemy's: foot troops take the nearest good target, cavalry goes round the side, archers and mages keep their distance, and the lord stays with his men. You can take anyone over at any time: tap or box them, then tap the ground or an enemy. Skip to end plays the same battle faster, and auto-resolve gives the same result as a battle you leave alone. The recap shows the turning point and every regiment's result.

## The battle screen (v0.129.0)

The field fills the phone: a thin bar with the time, the menu and Retreat above it, your troops and one row of buttons under it. The view follows the fight; a drag, a pinch or a tap on the small map gives it to you, and **Follow** gives it back. The menu holds sound, the whole field, duels, blood, key moments, the weather and who beats whom. The code is `assets/battle3d/battle-screen.js` (`hmView`).

The enemy's leader wears a crown and his name over his head and has a crown on the small map. A button at the bottom of the field names him, shows him, and sends the troops you selected at him; without a leader it says so (`assets/battle3d/battle-leaders.js`, `hmLeaders`; check `enemy leader`). Outlaw captains, rival lords and a mission's commander count as leaders, by the same rule the enemy's planner uses (`battleUnitCommand`).

Mark took battle orders out on 27 December 2026: battle plans, jobs and fallback rules, the lord's Rally, Charge and Hold fast, stances and formations, for rivals too. Also gone is the "Classic grid battles" choice. What stays: attack orders before the battle, tap to move and attack, duels and their styles, boiling oil and Retreat. `battleOrdersMigration()` cleans a save with a battle under way. The old grid engine is still in the file for its own checks (`globalThis.hmGridBattles`) and nothing in the game reaches it.

## Better-looking battles

From Mark's pick of 28 Dec 2026, seven goals in all (plan in BATTLE_LOOKS.md). Drawing only: no rule, save or result depends on these files.

- **Fights you can read** (`assets/battle3d/battle-looks.js`, `hmLooks`; check `battle looks: fights you can read`): Follow stands closer (`F.min` in `battle-screen.js`) and keeps to the fight it is on. Fighters in a press are shown up to about two metres apart: `apart()` moves them for the length of one picture and puts them back, and taps go by where they are shown. A gold ring marks yours, red the enemy's, white whoever you picked. A health bar shows only over someone hurt or picked, and a level is a gold chevron.
- **Land to the edge** (`assets/battle3d/battle-land.js`, `hmLand`; check `battle looks: land to the edge`): woods, farms, rocks and a winding river go on past the field, and at a siege the wall, its towers and the town. The field's own painter paints that ground a few rows at a time, and all that stands on it goes into the kept picture of the ground, so a still view costs nothing more. While the view glides to another zoom the kept picture is stretched instead of painted again (`rtBlitGround`).
- **Bigger sieges:** the wall and the town come from the file above. The four siege engines are ChatGPT's dark oak models, baked with `still.mjs`.
- **Sun and moonlight** (`assets/battle3d/battle-light.js`, `hmLight`; check `battle looks: sun, shadows and night`): fighters, trees, houses and towers throw their own shadows, long in the evening. A fighter's is painted once for each pose, the rest lie in the kept picture of the ground. Colours of the day are the sheet `#rtTint`, those of the night `RT_GLOOM`.
- **Hills and marks of battle** (`battle-land.js` for stones and tufts, `assets/battle3d/battle-marks.js`, `hmMarks`, for the rest; check `battle looks: marks of battle`): trodden earth, arrows, dropped gear and holes from stones, painted into the kept picture of the ground once each and never saved.
- **More swings and falls** (`assets/battle3d/battle-moves.js`, `hmMoves`; check `battle looks: second swings and falls`): each fighter has a second swing, a second fall and a block, on small sheets in `assets/battle3d/second` (`SECOND=1 node tools/battle-art/bake.mjs`, add `MISSING=1` for new figures only). They come in during a battle, the commonest fighters first, and share the ordinary sheets' memory limit, so a battle holds no more than before. A worker (`battle-moves-worker.js`) unpacks and colours them, so the fight never waits. The choice is drawing only: a blow keeps its swing from wind-up to end, and close-ups keep the first moves.

## Lords' powers in battle (v0.130.0)

Every lord's specialty and masteries work in real-time battles, for your lords and for rivals', with one rule each in metres and seconds (`assets/battle3d/lord-powers.js`, `hmPowers`; check `lord powers`). The name of a power rises over the lord who uses it, and small signs show who is pinned, marked, cursed, staggered or wounded. Lords' quests count hits, last blows and marks in these battles again. What did nothing before, the rules and the balance runs are in [LORD_POWERS.md](LORD_POWERS.md).

Since v0.131.0 a lord can fight with his second weapon: select him by himself and tap it on the field, or choose on his page what he carries (`assets/battle3d/second-weapons.js`, `hmArms`; check `second weapons`). Rivals' lords choose theirs. Since v0.132.0 his figure holds the weapon he fights with (HOUSE_ART.md, ticket 17).

## Max health by troop type

A plain new troop starts at the max health of his type, the one table `TROOP_HEALTH` in `index.html`: cavalry 140, macemen 125, axemen 115, swordsmen 110, spearmen 105, battle mages 95, archers 85. Buildings, horses, crystal, doctrines, house culture and territory bonuses still add their share on top, and special units multiply it.

- **On the campaign** a troop at that health is one whole troop (`recruitHealth`, `weightFromHealth`, `regimentWeight`), so prices, pay, food, army strength, auto-resolve odds and what rivals raise did not change with the numbers. Healing stays 20 health a season, 40 at a castle.
- **In battle** the same blow takes the same health off a type whatever his most is (`bpHealth`, `battleBlow`), so more health lasts longer. How hard a troop hits does not follow his type's health. To keep the frail types worth their price, archers and battle mages hit harder in real-time battles (`RT_TUNING.shotScale` by type: .85 and .9, was .7 for both).
- **Saves** remember the table they were written with (`S.troopHealth`; none means the old 100 for everyone). When the table changes, `troopHealthMigration` moves every troop to the new numbers on load and keeps the share of his health he has left: armies, garrisons, reserves, marching troops, training, prisoners and a battle under way.
- **A new campaign** starts with nobody hurt (`wholeOpeningTroops`). The scenario's budgets leave part-health troops, so at the end of setting up, every side gets as many full troops as its health was worth, at least one for every land and army that had any, and each house one more in every army and every land. The part-health troops used to heal into at least that many within a few seasons, which also ate the starting income (Metal's fell from 280 to 93 G in six seasons). All houses start with 19 to 25 troops; unclaimed lands together have as much health as before.
- **The guard of a land just taken** is whole troops too, at least one (`raiseLocalGuard`), not a few hurt ones. Campaigns begun earlier are left as they are: their hurt troops heal at the usual pace.

## Prisoners

A soldier who is caught running, or beaten below a quarter of his health with no friend near and two enemies on him, yields (`rtYield`): he kneels, out of the fight, and whoever wins the field keeps him. A lord who falls is taken when his side loses, unless his army retreats. `S.prisoners` holds everyone, for every house; the numbers are in `PRISON`. The captor can ransom, exchange or free a lord (freeing brings a truce) and ransom, enlist, work or free troops. If the castle they are kept in falls, they go free. Outlaws keep nobody. The kneeling figure is the sheet `captive` (move `kneel` in `tools/battle-art/moves.js`).

## Weather and night

`battleSky` gives every battle its weather (from the season and the land, `fieldWeather`) and its light: about 15% of battles are fought at night and 25% in the evening; rivals come at night a little more often. The attack and field battle cards name both (`skyCard`) and let the player attack at night instead. The rules are one table, `RT_SKY`, for both sides and for auto-resolve: rain shortens and spoils bows and slows horses, snow slows everyone, mist ends sight and shooting at 18 m, night at 16 m except at whoever stands near a torch or a fire. Every lord and every fourth soldier carries a torch. A world without `w.weather` and `w.light` (an older battle) is a clear day. It is drawn by `rtDrawGloom` (mist and darkness, painted small and stretched), `rtDrawTorch` and `rtDrawFalling` (rain and snow, still with reduced motion).

## Lord duels

When two lords strike each other a duel opens (`rtDuelStart`): everyone else leaves the two alone, and `rtDuelBlow` lets them trade blows, parries and heavy strokes. Press, Steady or Guard follows a lord's wounds until the player picks one for his own lord. It ends when one falls, when his own troops pull a badly hurt lord out, when the player calls his lord away, or after 30 seconds. The same two lords duel once a battle. All numbers are in `RT_DUEL`. Lords are marked with `u.lord` when the battle begins, so an older battle has no duels. The close view (`rtDuelCamera`) glides in and back; a tap on the field or Skip view leaves it at once, and the View menu switches it off.

## Battle goals

Some battles without a castle have a goal besides beating the enemy army (`battleQuest`, kept as `t.quest`, in the world as `w.quest`, numbers in `RT_QUEST`). **Bridge:** on a river, whoever stands on the bridge alone for 40 seconds in all wins. **Rescue:** if the enemy holds your lord or troops they are kept in his camp on the field, otherwise now and then a local fighter; reach the camp when no guard is near and they fight beside you. **Break out:** outnumbered in a field battle, you start ringed in, and your lord and half your troops off the far edge win. `rtQuestOrder` tells both sides' idle troops what to do about it. `w.dir` is the edge your army came from: runners make for their own edge.

## Ladders and siege towers

An army that brings ladders (up to 4) or siege towers (up to 2) to a walled castle can go over the wall while the gates are shut (`RT_CLIMB` holds every number).

- A foot soldier carries each ladder to a place beside the gates and sets it up in 2.5 seconds. If he falls, another picks it up. Two climb at a time, one behind the other, 3 seconds each.
- A siege tower rolls to the wall and lowers its bridge. Two go over at a time, arrows do half the damage to them, and it can't be pushed over. If it is wrecked, whoever is inside falls.
- Defenders on foot run to the spot. While none of the attackers is at the top or inside there, they push the ladder: 6 seconds for one of them, slower with someone on it, faster with more hands. The climbers fall, and the third time the ladder breaks.
- Whoever gets in fights, or lifts the bar of a gate in 5 seconds when no defender is near.
- Tap a place or an enemy inside and your foot go over by themselves, then carry out the order. Riders can't climb, and archers only carry a ladder when nobody else is left.
- The same rules hold for the enemy at your wall and for auto-resolve.

## Boiling oil

A castle with walls (level 2 or more) can pour boiling oil (`RT_OIL` holds the battle numbers, `OIL_STORE` the campaign ones; the plan is BOILING_OIL.md).

- A cauldron hangs over every gate and is worked by the castle's people, like the towers. It tips by itself when two or more attackers, a ram or a lord stand below it. The spot is marked for 1.4 seconds first, everyone there is scalded, and the ground stays hot for a few seconds. Then it heats again.
- A defender at the head of a ladder empties a kettle on the climbers, unless one of them has reached the top. A siege tower is covered in wet hides, so oil does nothing to whoever is inside. While the attackers have ladders, the last pour is kept for them.
- In your own castle, tap a cauldron to tip it at once.
- A castle always gets one pour back for nothing. More cost 40 G each on the settlement screen, up to the castle's level and at most 4, ready next season, also under siege. Every pour in a battle comes out of that store.
- Rivals buy oil when you besiege their castle or stand beside it at war. The attack card and the siege card say how much they have.
- The same rules hold for auto-resolve.

## Troop gear

The Armory makes gear that changes how a troop type fights (`TROOP_GEAR` and `GEAR_STORE` on the campaign, `RT_GEAR` in battle; the plan is GEAR_AND_DEFENSES.md).

- Every troop type has two pieces and carries one of them, for the whole house: tower shields or greatswords, barbed spears or long pikes, fire or bodkin arrows, war lances or horse armor, storm staffs or ward stones, throwing or great axes, breaching hammers or flanged maces.
- The best Armory says how many types may have gear, one for each level and all seven at VI. If it is lost, the types armed last put theirs away until it is back.
- A piece costs twice what that troop costs and is ready next season. Handing gear in is free and frees the place.
- Rivals arm the type they have most of, one that likes to attack leaning to the first piece of a pair. The attack and defense cards say what the enemy carries. Outlaws have none.
- Each piece shows in battle, on the march and in the victory scene (sheets `troop-<name>-a-1` to `-b-2`: a for the first piece of a pair, b for the second, then the armor tier). In the models a node called `GearA ...` or `GearB ...` shows only with its piece, and `NoGear...` parts make room for one.
- Tower shields and horse armor also take 15% off ordinary blows (`RT_GEAR.blow`): with every troop type's own max health they gave no edge over 48 mirror battles, now about a tenth and a sixteenth.
- In a mirror battle a side with one piece for three of its eight troops ends with about a tenth more health than the other.

## Castle defenses

- A **spiked ditch** or a **moat** along the whole front (`RT_BELT`): attackers cross slowly, stakes wound them for each metre (horses twice as much), and in the water they can't hide from arrows. Behind a moat the bank is soft, so ladders take longer to set up and are pushed over sooner. A ram or a siege tower stops at the edge until its crew has filled a crossing, sooner with troops beside it; then everyone can use it. In snow the moat is frozen and stops nobody.
- A **second gate** takes the place of the first when that falls or is opened from the inside, nearly as strong, and gives the attackers a little more time.
- Built on the settlement screen (`CASTLE_WORKS`), one at a time and not during a siege: the ditch 180 G and one season (castle level 2), the moat 450 G and two seasons (level 3, 330 G in place of a ditch), the second gate 320 G and two seasons (level 3). Finished works stay when the castle changes hands. Rivals order one when they hold 1,100 G, at most every six seasons, at a castle on a hostile border first; between rivals the works count as a small factor for the defenders.
- The pictures come from the models `ditch-stakes`, `moat-edge`, `crossing` and `gate-inner-*` (still sheet `field-belt`); the second gate is painted into the wall's face once the first has fallen.
- In sixty mixed sieges of a level 3 castle the attackers won 39 without them, 31 against a ditch and 26 against a moat.

## Castle walls, victory scene, living map and minimap

From Mark's pick of 25 Dec 2026, "I like all of those" (plan in VISUALS.md). These change only what is drawn: no rule, save or battle result depends on them.

- **Castle walls** stand 4.1 m tall in a real-time siege (`RT_WALL`), with a stone or timber face, a shadow, the owner's banners and a flag over each gate. A gate cracks at 66% health, breaks open at 33% and falls in rubble when it goes. The face is painted once and again only when a gate's stage changes. Ladders, siege towers and the oil use the same height.
- **Victory scene**: a won battle, siege or auto-resolved attack opens its report with your lord and up to twelve of the troops who lived, cheering at dusk under your banner on that land (`victoryShow`). A defeat keeps the plain report. The cheering pictures are in `assets/battle3d/cheer` and are downloaded only when a scene needs them.
- **Four faces for each ordinary troop** (visual tickets 6 and 9): the picture maker photographs the body once and each head by itself (`<id>-heads.webp`), cut where a shield or arm is in front of it, and the game lays one head over the body (`rt3dPut`). Which one comes from the man's number in the roster (`troopLook`), so he keeps his face for the whole campaign and nothing is added to the save. Every type has a woman among its four.
- **Fuller forests and rocks** (ChatGPT's terrain pass, PR 155): trees are painted crowns and boughs in many shapes, woods close up into groves, small stands grow between them (`scatterTreeArt`), and mountains, ridges and the volcano share one stone painting (`landscapeStoneColor`). The new trees are only paint: they keep clear of roads, water, towns, stalls and beacons, and the save doesn't know them.
- **Campaign light and valley mist** (PR 160, v0.125.4): the existing Day, Dawn and Dusk controls choose stationary map-space lighting, with warm dawn, restrained dusky amber, soft northwest-to-southeast penumbrae and a faint land-clipped river-valley haze at dawn in Detail view. The dusk wash preserves ownership colours and fades at the open-sea padding; one bounded cached painting is reused. No weather rules, movement, battle results or saves change.
- **Living map**: from 170% zoom, townsfolk and shepherds walk the roads, flocks and gulls fly, banners wave, mills turn and chimneys smoke, on a layer of its own above the map (`#mapLifeCanvas`, 18 pictures a second). It rests during battles, behind any window, while your fingers move the map, after two quiet minutes, on a hidden page and when the phone asks for less motion. **Living map: On/Off** in the map options turns it off and is remembered on that device.
- **Markets and animals** (ChatGPT's models from visual tickets 2, 4 and 8): from 500% zoom a town or castle with a Market Square has one stall for each level, three at most, on dry ground clear of roads, borders and landmarks (`marketPlaces`), with people at it; the cattle and sheep of the painted farms graze. Nothing on the living layer covers a specialty's badge.
- **Farm variety** (PR 184, v0.125.1): twenty native miniature holdings, including original and companion layouts with bare tilled soil, maize, wheat, gardens, cattle, goats and sheep. Barns vary in shape and mixed holdings use separate fenced plots; regional art is seeded and livestock graze only where present. Farm locations, gameplay, production and saves do not change.
- **Props**: the house's great standard, a heap of the beaten side's shields, a drum and a horn stand in the victory scene (`still/victory`); banners of cloth and heaps of rubble are at the castle walls (`still/siege-rubble`). Until a picture has loaded the game paints a simple one.
- **Battle minimap**: a small painting of the real field, made once per battle, with gold dots for you and red for the enemy.

## Campaign land

New campaigns (layout 8) place House Frost at snowbound Redwater and House Raven at golden Thornwall; their territories swap owners without moving land, changing the starting troop budget, or altering existing saves.

Mountains, the western ridge and the volcano are painted point by point by `reliefPicture` from the game's own heights, with ribs, light from the upper left and soft shadows, then kept (`RELIEF`, at most about 72 MB). `drawGroundRoll` lays gentle hills over the land, `drawSwell` and `drawSurf` paint the sea, and woods carry three times the trees. Land neighbours without a road are joined by a small dashed track (`tracks` in `mergedRoadGeometry`), which marching figures follow. Tracks are looks only: `roadHas` is still false and nothing in the rules changes.

## House special units

Every house has its own special unit (`HOUSE_SPECIAL`), an elite troop of a type the game already has with one rule of its own: Metal's Iron Guard, Crimson's Crimson Knights, Raven's Blackfeather Marksmen and so on. A castle with Barracks II trains them for twice the price and one season longer. They have a quarter more health (Golden Cataphracts half as much again), one more in every stat, and cost half as much again in pay. A house can have two, and two more for each castle town; a lord can lead three. Rivals train theirs under the same limits. In battle they carry a gold star. The saved troop only gains `special`, the house's fixed number, so old saves load unchanged. Per gold they are no stronger than ordinary troops: six beat six of the same type, three lose to six.

## 3D figures in battle

Lords in a real-time battle are ChatGPT's 3D models, photographed ahead of time from five directions into one sheet each (`assets/battle3d/sheets/`), so nothing 3D runs during a battle. The soldiers have one model a type, the rider with his own clips for walk, attack, hit and death, in three armors (cloth, mail, plate), in grey with a mask sheet beside it (`-house.webp`); the game lays the house's colour over the mask. `tools/battle-art/moves.js` holds the attack, flinch and fall moves for any model with the shared skeleton. After adding or changing a model, or a move, make the sheets again:

```sh
npm install --no-save three@0.188.0 esbuild playwright
node tools/battle-art/bake.mjs            # everything, or name ids: node tools/battle-art/bake.mjs lord-0-mark
CLOSE=1 node tools/battle-art/bake.mjs    # the same, nearly twice as sharp, for zooming in (assets/battle3d/close/); fetched only when a player zooms in
```

`node tools/battle-art/check-model.mjs <file.glb>` tells you whether a new model follows the spec in HOUSE_ART.md.

## Safety check

GitHub runs the list as four jobs side by side (`PART=1/4` to `PART=4/4`); every check still runs.

`tests/check.mjs` plays the game in a headless browser and checks the things that have broken before:

- version numbers match, and no plain browser pop-ups are used
- every picture file the game names in `assets/art/` exists, none is unused, and no large picture is embedded in `index.html` again
- the game loads with no errors and asks for no missing file
- a new campaign starts correctly for every playable house
- several seasons run cleanly as Metal and as Shade, with AI officers inside their limits
- a battle: deployment, weapon cards, group selection, enemy turn and withdrawing
- battle plans: an old battle in progress migrates to fighter health
- real-time setup: every new battle is a real-time battle, a grid battle saved half-way opens again as a real-time battle in its set-up, and the world RNG is seeded and repeatable. Checks written for the old grid set `hmGridBattles`.
- battle screen: at 430x873 and 390x664 the field takes about three quarters of the phone, every button is a 44px target, and in a field battle and a castle assault those who fight hand to hand stay in view.
- battle saved with orders: a save from v0.127.0 with plans, jobs, stances and formations loads clean and fights to the end.
- soldier stats: every regiment is one soldier with Strength, Speed, Skill and Defense by type and a level from his experience; levels replace the old veteran bonus in battle damage, a level 5 swordsman out-hits, out-lasts and out-duels a level 1, and the battle result names soldiers who level up
- soldier armor: the highest completed Armory supplies every soldier of its own house immediately, affects battle damage and appears in the soldier card; Grand Arsenal still stacks.
- soldier economy: a level 10 swordsman beats one recruit and loses to five; at most 25 a side take the field however many come; over a seeded 60-season Hard campaign every rival army stays within its lord's limit, every garrison and outlaw camp within its limit
- real-time world: with the setting on, a battle's soldiers and lords become one unit each on a 100 by 75 metre field with their own stats and level, facing the enemy; building it twice gives the same world, 600 engine ticks repeat exactly, world and back leaves every soldier unchanged, and the world survives a reload
- real-time walking: 20 soldiers ordered across a field with a wood reach their places within 2 m without overlapping more than 0.3 m or walking through trees, a group move keeps its shape, forest, mud and road change speed, a river is crossed at the ford, 6 soldiers sent at one enemy surround him on at least three sides and extra soldiers take his neighbours, hold stops a walker, and two runs with the same seed match exactly
- real-time fighting: in twenty seeded pairs the stronger army wins about as often in real time as on the grid (within 3), 4 spearmen beat 3 knights, 3 knights beat 4 archers, a level 5 swordsman beats a level 1 in most duels, 10 against 10 lasts 45 to 120 seconds, flank, rear and charge follow angle and run distance, a soldier breaks and runs when his friend falls, and the same battle played twice matches exactly
- real-time AI: fifty seeded battles with no player orders all end within 240 seconds with nobody idle for 30 seconds while an enemy is in sight and no archer walking in to melee; enemy units take roles from the team plan and the player's from their plan jobs; a player's order is kept until done; a guard keeps his ground; a badly hurt soldier alone does not charge
- real-time drawing: with the setting off the grid shows as before; with a real-time world the canvas replaces the grid at the screen's pixel ratio, the camera squashes depth and draws height upward, the draw loop moves the battle on, a screenshot is saved to tests/out/rt-field.png, and 50 units draw at more than 55 frames a second
- real-time battle flow: with the setting on, every battle except a raid or a walled castle plays real-time (objectives such as relief or capture are won by beating the army until they return in ticket 24, and the objective line says "Defeat the enemy army"); a battle shows the grid while you deploy, then Begin battle starts the live battle (the grid's end-turn button and plan loop step aside); a player attack order takes; a reload mid-battle resumes the same battle at the same tick, paused; played to the end with the AI, every surviving soldier comes back to the army with his health and experience, the fallen are removed and a victory pays out; retreating mid-battle keeps the wounds taken
- real-time engines: a catapult's stone hits two soldiers standing together; a catapult never fires inside 12 m and backs away to fire; a ram ignores soldiers, walks to the gate and batters it; arrows hardly hurt a ram; a swordsman wrecks a catapult and a lone engine doesn't keep the battle going; a scorpion bolt hits two soldiers in line; engines take move orders; 3 engines at a walled castle enter as 2 rams and a catapult, and none join a field battle; screenshot tests/out/rt-engines.png
- real-time sprites: once today's troop art loads, sprite atlases for all 7 troop types of every playable house build in under 1.5 seconds; every frame of every facing is drawn; soldiers step, strike and lie dead, look different from the side, the front and the back, and show their armor; the frame follows the soldier's state and the facing follows the way he faces; screenshot tests/out/rt-sprites.png
- real-time motion: landed melee attacks lunge, hits flash white, fallen soldiers stay below the living, running cavalry raise dust, Blood can be switched off in View, and level-ups flash; drawing leaves the battle world unchanged; screenshot `tests/out/rt-fight.png`.
- real-time feedback: a battle opens at 1x even when the grid was set to 2x and runs at a slower pace; soldiers are drawn larger; a big Pause on the battlefield pauses and turns to Resume; hurting an enemy pays battle gold, shows +N G over him and in the battlefield's bar with your level-ups; screenshot `tests/out/rt-feedback.png`
- real-time animation: a standing soldier breathes on the stand frame; a walking one cycles all four step frames with a bob, faster when faster; a fighter shows a guard between blows, a wind-up before one, then the strike and follow-through; lords breathe, bob and lean into blows; drawing leaves the world unchanged; screenshot `tests/out/rt-animation.png`
- real-time shots: arrows arc with ground shadows and missed arrows remain embedded; mage bolts glow and burst, stones arc high with dirt bursts, and scorpion bolts stay flat; drawing leaves the world unchanged; screenshot `tests/out/rt-volley.png`.
- real-time battlefield art: for plains, forest and river battles the field is built the same way twice, has trees, rocks and props with matching solid collision footprints that never stand on a soldier, woods of at least three tree kinds, a deep river with slowing fords, nothing standing where plan jobs aim, an outlaw camp with tents and a palisade, a soldier behind a tree shows through it, snowy ground is lighter than other ground, river water moves, and drawing leaves the world unchanged; screenshots `tests/out/rt-art-*.png`
- real-time terrain: foot and cavalry march across all four province terrain types, routing around solid scenery and crossing deep rivers only at fords; hill archers gain 20% range and damage, woods cut arrow damage 30%, and fords halve speed; screenshots `tests/out/rt-terrain-*.png`.
- real-time lessons: Master Orrin guides actual recruitment and troop stats, canvas deployment, selection, attack orders, box selection, pause, attack, terrain, special objectives and battle report. His pointer follows real canvas figures and progress survives reloads.
- real-time special battles: new raids, supply missions, brigand warlords, bounty fights and rival-lord challenges use the continuous engine and the original reward settlement; supply claims require combat and a regular soldier, raids require a return to deployment and preserve off-field reserves.
- real-time deployment: drag one soldier or a box-selected group inside the shaded setup band, reject blocked or out-of-zone drops, set a job to a place or enemy, reload setup and Begin from the exact positions; defenders stay inside walls and attackers stay outside, and live/automatic plans agree.
- attack orders before the battle: real taps on the field at iPhone size give, change and undo targets for one troop, a group and a lord; the orders outlast a drag and a reload, Begin carries them out, auto-resolve fights the same battle, a troop returns to his job when his enemy falls, and at a castle he waits for an open gate;
- real-time bar: living soldiers and lords have selectable 44px-plus cards with level and health; double-tap centres the camera, both strength bars follow living health, existing sound cues are limited, and key-moment notices respect the pause setting; screenshot `tests/out/rt-bar.png`.
- real-time siege: a walled castle is fought in real time with a solid wall and the grid's gates; rams and catapults breach a gate and the attackers win, without engines and with one maceman the castle holds, macemen batter harder, defenders inside get cover, level 4 towers shoot bolts, and drawing leaves the world unchanged; screenshot `tests/out/rt-siege.png`.
- new campaign native troops and cleanup: all six fresh houses build individual level-one troop rosters directly within command limits, without the old-save converter, everybody at the full health of his type and no house far ahead in numbers; verifies removed helpers have no references. Existing old-save checks still load and play each historical fixture.
- real-time balance: 100 seeded 10 against 10 battles end, most in 45 to 120 seconds, the stronger army wins at least 7 in 10 uneven ones, every troop type lands blows (archers and battle mages from range), and level 6 veterans and the best Armory each win clearly more of 20 mirror battles; a battle where both sides hold back far apart still ends, because the enemy attacks after 45 quiet seconds.
- real-time speed: 50 soldiers fighting on the canvas with arrows, spells, bodies and water keep 55 frames a second, and each frame's work stays under 18 ms, on a machine slowed to a quarter of a reference computer's speed (the slowdown is 4x on a reference-speed checking machine and less on slower ones, measured by a fixed benchmark).
- real-time auto-resolve: a seeded battle auto-resolved on a copy and the same battle played live with no orders end on the same tick with the same winner, health, experience and levels; the auto-resolve button keeps the real-time result; two 20 against 20 battles resolve within auto-resolve's time limit.
- real-time camera: the battle opens on your whole army in portrait and landscape; a one-finger drag pans and never taps; a pinch and the wheel zoom between 0.6x and 3x of the opening view; the view never leaves the field; Fit shows every unit; Follow lord keeps him in view until you pan; tapping the minimap moves the view
- real-time commands: tapping near a soldier selects him alone; tapping an enemy orders the selection to attack him with a red marker; tapping ground moves them, and while paused the flag waits; Select all, Select type, Deselect and Hold work; a double-tap selects every soldier of that type on screen; Box and a mouse drag on empty ground box-select without panning, and a right-drag pans; Pause, 1x and 2x control the battle and 2x is remembered; an ordered soldier goes for his target
- prisoners in battle: a runner who is caught yields, and so does one beaten and alone; never a lord, and never to outlaws; after whole battles the winner holds exactly those who knelt, a fallen lord on the losing side is taken, and a retreat carries him off
- prisoners on the campaign: castle room, ransom, exchange, enlisting, work, truce, freed when the castle falls, rivals settling among themselves, six seasons at most, and the captured commanders of old saves
- weather and night: how often each comes, every rule in the table on one archer and his target, the choice to attack at night on the card, torches for both sides, auto-resolve in the same night, the same seed gives the same battle, and light and dark where they belong on screen
- weather on the campaign: painted signs on attack, field, defense and nearby province cards; one reachable weather warning per season and a bounded, soft, motion-aware overlay beneath routes and map figures.
- lord duels: how a duel begins and ends, nobody else joins in, Press against Guard, lords pulled out by their own troops, calling your lord away, the close view in and out, and older battles without them
- battle goals: how often each is chosen, holding the bridge for both sides, a rescue with your own captured lord, breaking out, the report, and runners making for the edge they came from
- climbing the walls: ladders and siege towers for both sides, pushing them down, opening a gate from the inside, orders to go inside, and a battle saved in the middle of a climb;
- boiling oil: the store and its orders, rivals, a cauldron over each gate with its warning, hot ground, kettles on ladders, dry siege towers, a tap to pour, a battle saved while it tips, and what is used is gone afterwards;
- troop gear: orders, places and prices, rivals, the warning before a battle, each of the fourteen pieces on its own, and a whole battle with all of them, saved in the middle
- castle defenses: where ditch and moat lie, what the stakes cost, a ram that waits for its crossing, ice, the second gate, and whole sieges for you and against you
- castle works: castle defense upgrade orders, level gates, gold and seasonal costs, siege pause, capture persistence, rival priority and cooldown, and battle forecast/defense factors.
- siege works: campaign ladder and siege tower orders, abstract gold prices, forest discount, seasonal completion, queue limits, siege casualties and rival defense forecasts; old sieges load with empty works.
- battle figure sheets: every one of the 60 lords has a sheet with 115 pictures (standing, walking, attacking, hit, falling, in five directions), each inside its sheet and under 700 KB; the index matches the files; every new 3D model follows the spec
- ladder and siege tower models: six original decorative 3D scene props validate the two ladder poses, animated tower and wreck, repeatable wall walks with and without an interior stair, and their own size/triangle limits
- campaign barn and livestock farms: original seasonal barn, fenced cattle and sheep stills replace crop-only farm squares; land/road/settlement clearance, mobile map layering and cached 12-site drawing budget are checked
- prisoner and watch fire models: two unarmed captives share the usual rig with skinned torn coats, separately attached wrist ornaments and a slow march; the ground torch, hand torch, brazier and dropped arms obey their own model budgets, glowing or tinting as specified
- battle figures in a battle: lords on both sides use their own figure and only theirs are downloaded; they turn through eight directions, walk in eight steps, strike when the engine strikes, flinch, fall and lie still; drawing never changes the battle, and the old art stands in if a sheet can't load; every soldier, riders included, has a 3D figure in his house's colour and his armor's model
- campaign walks follow the roads: a march over three provinces walks along the painted roads at a slower, even pace, costs the same as before, and still finds a way where there is no road or a sea lane
- house special units: one for each house, price, limits, pay, training and saves, rivals, and every battle rule one by one
- battle effects: sparks, embers, craters, arrows standing in men, dust, stun and slow marks, and blood that spreads under the fallen (only with Blood on); drawing them never changes the battle
- campaign land: mountains painted once with soft feet and kept within a set amount of memory, a road or a track between every pair of land neighbours, tiles without seams, and full woods
- campaign figures: troops walk behind a marching lord, a fight on the map shows blows and a fall and then ends, and the saved campaign is untouched
- still pictures: castles, towns, battle scenery, siege engines, outlaws and officers all have their pictures, castles grow with their level, banners follow the owner and snow whitens the trees
- army limits: great lord, second in command and other lords lead 5/4/3 plus Leadership up to 20; changing the appointment moves the bonus, rival rank is automatic, and over-limit saved rosters are retained.
- soldier screens: the recruit row offers 1, 2 or 3 soldiers at today's price and training time each, never more than the free training slots; a soldier's card shows his type, level, experience to the next level, Strength, Speed, Skill and Defense with armor, and health; the army card counts soldiers against the limit; no player-facing text says regiment
- regiment battles: deployed persistent regiment IDs and health survive withdrawal (including routed fighters); destroyed regiments are removed, temporary combined fighters split back into their originals, converted pre-fighter battles still finish, and ten paired seeded field battles keep the average loss-share difference below ten percentage points per side (isolating the ticket 3 combat rules)
- single-fighter combat rules: wounded persistent regiment attack, independent veterancy, health-weighted attack and threat estimates; twenty paired seeded battles using the real turns check battle length and reduced stronger-army advantage
- regiments add up: helper operations, 20 seasons of armies and garrisons, unique IDs, old save conversion and a save/reload round trip keep regiments and health intact without saved parallel headcounts
- regiment-only save schema 2: import all five old fixtures and play a season; migrate an in-progress battle to fighter health, preserving the round, positions and damage, finish it and reload; verify that existing regiment IDs and marching transfers survive migration with stale legacy fields removed; run 20 seasons without tracking parallel headcounts
- regiment-first campaign screens: army, province, recruit, garrison, assignment, transfer and officer panels show real regiment IDs, health bars, health totals, ranks and recruitment HP/prices; soldier wording is rejected in the army, province and recruit panels; eight 430×900 screenshots in tests/out. Orrin follows the same campaign lesson controls and pointers.
- enemy AI unchanged: twelve set battles replay the enemy's moves, strikes and positions exactly as recorded in tests/fixtures/battle-ai-baseline.json, and the planner can plan for the player's side without seeing brigands hidden in a forest
- recruiting and pay by regiment: three orders (including a Stables bonus) produce three full-health regiments, legacy queued orders still train, rival orders use the same helpers, and wounds reduce upkeep and rations in proportion to current regiment health
- lord regiment cap and whole-regiment movement: limits follow Leadership and officer rank; assignment, reserves, and queued transfers retain each regiment’s identity, health and XP.
- troops are raised whole: the guard of a land just taken and every trained troop start at full health, for every house; wounds in a save stay
- max health by troop type: seven different numbers, shown on the recruit cards, same pay and food as before for a whole troop, rivals too; a blow takes the same health whatever the most is; the troop rows keep text clear of the portrait at 360, 393 and 430 wide and show whole health; an old save with a real-time battle under way, a troop in training and a prisoner moves to the new numbers once and keeps wounds, lords and pay
- drag troops between garrison and army: real touches on a 393-wide phone; holding a troop or pulling him sideways picks him up, a swipe still scrolls, the page follows at the edges, a full army shows its notice, and the mouse, Assign and Return work
- regiment seasonal healing: supplied friendly field and stationed regiments heal 20 HP (40 at castles), capped at max health; no healing while besieged, hostile or unsupplied; destroyed IDs stay gone, and defeated player and rival lords with no survivors get one half-health house regiment.
- army strength from regiments: 40 army-power comparisons across a seeded 20-season campaign have a mean deviation at most 1% and individual deviation at most 5% from the pooled reference; verify exact individual XP strength and most-wounded-first auto-resolve and garrison losses.
- regiment auto-resolve entry points: campaign capture creates new local defenders, and field auto-resolve preserves surviving regiment IDs while removing the weakest regiment.
- AI regiment decisions: wounded readiness, full-health recruits, whole-regiment officer transfers, and brigand camp fighters preserve persistent identities and health.
- regiment recruitment bonuses: resources, doctrine, culture, province focus, buildings, governors and territory modifiers size new regiments; live and forecast garrison refills match, and rival full orders use the same HP ceiling.
- battle health labels and forecast / battle health result report / battle health alternate result paths: 430×900 screenshots and regression checks for one figure/health bar, compact rounded HP, health forecasts and end-of-battle regiment/health totals.
- battle plans, your army acts on its own: ten set plan battles play to the end with the player's army run by its plan, never two units on a square and never a hidden brigand aimed at, castle gates battered, sanity-rule and exposed-move counts printed, and a reload in the middle of the player's phase carries on
- battle plans, watch mode: a plan battle plays itself from Begin at 4x to the battle report, Skip to end gives the same result, Take direct command brings back the manual controls, and a battle paused and reloaded opens paused and plays on
- battle plans, key moments: every banner (reserves, your lord, a broken or lost regiment, first enemy loss, objectives, the enemy commander) is raised in a set-up battle and logged once, the pause setting (all, big ones, never) is remembered, a watched battle stops on a banner and Continue plays on, Skip logs moments without banners, every text is under 70 characters, and two banners are saved as 430x900 screenshots in tests/out
- battle plans, battle recap: the turning point is the round where the share of health swung most, with its moment; a seeded plan battle skipped to the end records health each round and a result for every regiment, and opens the recap (turning point, regiments with Details, health lost and dealt, regiments lost, orders used) over the result screen, with two 430x900 screenshots in tests/out
- battle plans, fast battle simulator: runBattleSim plays five set plan battles to the same winner, round and health for every unit as Skip to end, gives the same result twice, leaves S exactly as it was, and prints its time for small, medium and large armies
- battle plans, auto-resolve uses the simulator: an assault and a field battle auto-resolved with the steward's plan end exactly as the same battle fought and skipped to the end (winner, rounds, every unit's health, the army's regiments and the province's owner), through the normal finish code, with the recap and its steward line; over the time limit the old formula decides it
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
- rival campaigns on average: over eight seeded 60-season Hard campaigns at least 300 provinces change hands, the largest house ends with at least 32, and field-battle defenders go past 25 in under 1% of province-seasons. One campaign alone swings from 20 to 41 provinces by chance, so the limits are held against the average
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

- Trade wagons: markets dispatch gold-bearing wagons along friendly roads to the capital; guard, locate or raid them from the campaign map and track arrivals in the treasury.

- Battle goals: upright zoom-independent signs, compact objective meters, edge navigation and one-time Orrin lessons make new battle mechanics readable on phones.

- Gear screen: at any friendly completed Armory, make, change, or hand in one house-wide gear choice per troop type. The troop cards name active gear; Master Orrin explains the first completed Armory. Run `ONLY='gear screen' npm run check`.

### Settlement management (Clarity C3)
Province management separates construction, recruitment, troop gear, defenses and land information into sticky Build, Recruit, Gear, Defend and Land tabs. The part stays selected while browsing provinces; a fresh castle opens Build. Recruit cards expand for detail; these are presentation changes only, with no new save fields, costs or rules.

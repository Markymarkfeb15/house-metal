# Battle 3D source models

## Ticket 14: campaign castles and towns

37 original static Meshopt GLBs in `models/castles/`: 16 faction/free castles and seven town styles × three sizes. Combined 6,085,812 bytes and 286,952 scene triangles, no textures, skeletons, animated clips, ground plates or trees. Original procedural architecture and original materials, no external assets. All models ground-centred Y up, entrance toward +Z. Each of 16 castles has cumulative exact `Stage1`, `Stage2`, `Stage3` groups: keep/gate/low wall, then full walls and corner towers, then great towers and capture banners. Fixed architectural palettes matching each house; only `HouseBanner*` neutral materials are tinted by current owner. All within 30 × 26m footprint and <=26m height, maximum 337,072 bytes / 24,072 triangles. Distinct faction silhouettes shown both large and 90px.

Town styles `battlement`, `spire`, `steep`, `gabled`, `timber`, `dome`, `coast` in sizes 1,2,3. Named house groups: 5, 8 plus chapel, 14 plus market square and low wall respectively; all stay inside 14 × 12m, 20 × 17m, 26 × 22m limits. Neutral grey `HouseRoof*` materials can take new owner color; walls are fixed style colors. Max 248,216 bytes and 8,136 triangles. Actual Three.js loads all 37, validation confirms size/ground, progressive castle stages, town counts and tinting. No external geometry. The model checker now validates this static architecture category without mistakenly requiring humanoid animation; it enforces static mesh budgets, stages and tint groups, and negative samples with missing Stage2 or HouseRoof are rejected. Existing character/scenery checks unchanged. No game rendering/logic changes or physical iPhone test.

![First eight castles including expansion stages, large and 90px](previews/ticket-14-castles-first8.webp)

![Remaining eight castles including expansion stages, large and 90px](previews/ticket-14-castles-last8.webp)

![All 21 towns, large](previews/ticket-14-towns.webp)

![All 21 towns at 90px in two owner tints](previews/ticket-14-towns-90px.webp)

House Art ticket 2 provides the six ordinary foot troops. These are source GLBs for the battle-art baker, not a live battlefield renderer. Each uses metres, +Z forward, the existing Mark rig, native looping `Idle` and `Walk`, and neutral `House*` materials. Choose one `Tier0`, `Tier1` or `Tier2` node group at runtime (cloth/leather, mail/helm, plate; mage plain/trim/rune). Keep the inactive alternatives hidden; glTF does not store runtime visibility. All equipment shown is fictional in-game visual artwork.

| Model | Bytes | Scene triangles (all tiers/instances) | Description |
| --- | ---: | ---: | --- |
| `models/troops/swordsman.glb` | 375472 | 38044 | Nasal helm, mail/tabard, sword and heater shield |
| `models/troops/spearman.glb` | 379264 | 38964 | Kettle hat, quilted coat, spear and round shield |
| `models/troops/archer.glb` | 445432 | 32336 | Hood, leather armor, bow and back quiver |
| `models/troops/mage.glb` | 366288 | 25680 | Deep hood, robe and pale crystal staff |
| `models/troops/axeman.glb` | 463648 | 35272 | Broad shoulders, open helm and bearded axe |
| `models/troops/maceman.glb` | 511964 | 38976 | Closed helm, heavy mail, mace and small round shield |

## Sources and licence

All six figures use newly authored procedural anatomy (generic fictional, not based on any real person), clothing, armory variants, ornaments and equipment geometry and original neutral materials. No third-party game art, source portrait or facial texture, old Mark mesh, external textures or raster textures are included. The only reused source is the existing project-owned `assets/campaign3d/mark.glb` skeleton and Idle/Walk animation keyframes, with a small per-clip vertical grounding adjustment. Its CC0-derived reference sources are listed in `assets/campaign3d/README.md`: [Vibe Assets character](https://vibeassets.io/a/9h7odik5fl) and [Vibe Assets rig](https://vibeassets.io/a/zpepqtthci). Each of the six is Meshopt-compressed, contains the 24 shared joints with matching names/rest transforms, and is under 2 MB and 45,000 triangles including inactive armor tiers. No additional external models or textures were used.

## Ticket 16: outlaw chiefs, brigands and officers

All fourteen original generic fantasy character models are under `models/outlaws/`. Five chiefs have distinct fixed regional colors, never House materials, and approximately 1.9m crown height. Seven brigands wear ragged, mismatched leathers/armor; their neutral `House*` hood/sash materials accept regional colors. Officers wear half armor with House-tinted short cloak and tabard.

| Model | Bytes | Scene triangles | Description |
| --- | ---: | ---: | --- |
| `chief-northern.glb` | 520728 | 31144 | Northern chief: fur mantle, long visual axe |
| `chief-woodland.glb` | 398848 | 24124 | Woodland chief: ragged green hood, antlers, longbow |
| `chief-coastal.glb` | 318468 | 19668 | Coastal chief: sea coat, headscarf, cutlass and hook |
| `chief-mountain.glb` | 290688 | 16788 | Mountain chief: mining leathers and maul |
| `chief-lowland.glb` | 293072 | 27130 | Lowland chief: mismatched reclaimed knight armor and longsword |
| `brigand-sword.glb` | 275820 | 24386 | Brigand swordsman: patchwork leathers |
| `brigand-spear.glb` | 276300 | 24098 | Brigand spearman: patched hood and scavenged plates |
| `brigand-bow.glb` | 321844 | 20464 | Brigand archer: leather repairs and salvaged shoulder plate |
| `brigand-rider.glb` | 733820 | 69422 | Mounted brigand: rough blanket, horse without barding |
| `brigand-hedgemage.glb` | 348860 | 22958 | Hedgemage: patched robes, salvage plate, crystal staff |
| `brigand-axe.glb` | 315872 | 18716 | Brigand axeman: asymmetrical reclaimed plates, brown leather |
| `brigand-mace.glb` | 331940 | 19540 | Brigand maceman: ragged mantle and salvaged armor |
| `officer-man.glb` | 329076 | 21574 | Male officer: fitted open helm, short cloak, half armor |
| `officer-woman.glb` | 333620 | 22106 | Female officer: bare head, short cloak, half armor |

All visible geometry and materials are original fantasy art derived from the earlier generic infantry/cavalry and elite models. The only external-source component reused is the previously attributed CC0-derived shared Mark rig/locomotion (sources above); no photographs, real-person likenesses, game art or other external textures/models. All fourteen are Meshopt-compressed with no raster textures. Foot characters retain the exact shared 24-joint local rest transforms and native looping Idle/Walk; the mounted brigand reuses the original horse, 42-joint combined skeleton and five native cavalry clips.

Both officers have exactly six individual, single-primitive mesh nodes directly under RightHand: `WeaponSword`, `WeaponSpear`, `WeaponBow`, `WeaponStaff`, `WeaponAxe`, `WeaponMace`. glTF cannot persist runtime visibility, so the renderer/baker **must hide five and show the active one before drawing**. The mounted brigand has no plate barding. All equipment is fictional visual artwork.

Official model checker passed for all fourteen. Actual Three.js GLTFLoader/MeshoptDecoder loaded each, checked clip grounding and rig rest transforms, and rendered front/profile/rear plus native motion and approximately 64px comparisons with ordinary figures. Two regional/house tint variants and all six individual officer visuals were rendered; chiefs keep fixed colors. Source-model delivery only: gameplay, sheet baking and physical iPhone testing are outside this ticket.

![Northern and Lowland chiefs, sword/spear brigands and mounted brigand](previews/ticket-16-northern-lowland-rider.webp)

![Mountain and Coastal chiefs, axe/mace brigands](previews/ticket-16-mountain-coastal.webp)

![Woodland chief, bow/hedgemage brigands and officers](previews/ticket-16-woodland-officers.webp)

![Both officers with six mutually exclusive visual variants](previews/ticket-16-officer-variants.webp)

## Verification

Actual Three.js GLTFLoader + MeshoptDecoder in Chromium rendered all six, each with three exclusive armor tiers, two different house tints, Idle and Walk; no page errors. Native clip sole contacts were sampled on each model with millimetre-scale ground clearance (approx. 2–5 mm; no ground-plane compensation at render time). Crown-to-sole heights are 1.75–1.81 m. The scene triangle count above includes all tiers and repeated mesh instances; inactive alternatives are not drawn at runtime. No physical iPhone benchmark; attack, hit and death moves, baked sheets and game integration are separate tickets.

![Front, side, rear and approximate 64-pixel scale](previews/ticket-02-lineup.webp)

![Three armor tiers and two house tints](previews/ticket-02-tiers.webp)

## Ticket 12: battlefield scenery

Thirty original Meshopt-compressed source GLBs under `models/scenery/`, 1,969,564 bytes total, 136,668 scene triangles across all files; no raster textures, skeletons or ground plates. All use metres, Y up, ground-centred origin and sit at y=0 within quantization tolerance. Newly authored procedural scenery geometry and original materials, no external assets. Existing ordinary foot soldier used only for comparison is the previously attributed rigged model, not incorporated in scenery GLBs.

- **Nature (15):** `tree-oak-1`–`4`, `tree-pine-1`–`3`, `tree-dead-1`–`2`, `bush-1`–`2`, `rock-1`–`4`. Distinct silhouettes, solid leaf geometry (no flat alpha cards), mid-green `Leaf*` tint materials with seasonal autumn/winter proof, rooted trunks. Oaks 6.30–8.85m, pines 7.65–10.75m, dead trees 5.75–6.45m, bushes 1.08–1.48m, rocks 1.05–2.50m wide. Largest 95,164 bytes / 11,500 triangles.
- **Places (8):** `tent`, `campfire`, `stake-fence`, `farmhouse`, `haystack`, `well`, `cairn`, `broken-wall`. 3m tent with neutral `HouseStripe*` tint materials, 3m fence end profiles match to 0.1mm and repeat seamlessly, 7m farmhouse. Ground contacts within 0.1mm. Largest farmhouse 188,864 bytes / 21,214 triangles.
- **Castle/animated props (7):** `wall` seamless 2m-wide, 5m high; `gate-closed` and `gate-broken` 4m wide; `tower` 8m; `catapult`, `ram`, `scorpion` stylized nonfunctional fictional visual props with native `Idle`, `Walk` (wheel movement), `Attack` (decorative visual movement only, no functional mechanisms or projectile physics). Catapult 4m length. All tested upright ground contact and sampled animation object transforms; three repeating wall segments measured 6m with continuous core/footing; largest tower 392,908 bytes / 5,864 triangles. No engineering or functional equipment model.

Actual Three.js GLTFLoader/MeshoptDecoder render/load of each file passed; dimensions, ground, polygon and byte budget, materials, seam repeat and 41 sampled animated prop poses per clip verified, zero browser errors. The three proof sheets below show every asset at the game’s 37° view with a real ordinary foot soldier for scale. No runtime, world, version changes or actual physical iPhone performance measurement.

![Nature scenery](previews/ticket-12-nature.webp)

![Camp and field places](previews/ticket-12-places.webp)

![Castle pieces and decorative siege props](previews/ticket-12-castle-engines.webp)

## Ticket 4: cavalry

`models/troops/cavalry.glb` (827,364 bytes, 82,486 triangles counting all tiers, no raster textures): original stylized bay horse, original tack, fitted seated generic infantry rider, existing foot soldier armor vocabulary and three runtime-selectable tiers. The lance/shield are fictional visual props in the usual hand/forearm slots. HouseCloth, HouseShield and HouseSaddleCloth are neutral tint targets. Horse shoulder height 1.603m; 18 original `Horse*` bones and the existing 24 shared rider joints, with exact rider rest transforms. The only reused external-source component is the already-attributed CC0-derived project skeleton (`assets/campaign3d/mark.glb`, Vibe Assets sources above); no Mark portrait, renderable geometry, textures, game art or old animation clips are used. All equine/rider artwork and all five combined animations are original. The reusable horse/rider source generator is preserved for the special cavalry models in tickets 6/8.

Native synchronized clips: `Idle` 1.8667s, `Walk` 0.92s canter (both looping), `Attack` 0.90s (maximum visible lance extension at 60%), `Hit` 0.40s, `Death` 1.50s (all 42 bones hold the same final pose from 90% through the end). Actual Three.js load/tier/two-colour renders and 73 canter samples verified at least one supporting hoof within 5.71–6.00mm of the ground; every hoof lifts during the gait. Other upright clips support at ~3mm; final fallen horse/rider clear the ground in all armor tiers. Model checker passes. No physical iPhone benchmark, no sheet or gameplay integration changes.

![Cavalry front, side, rear, 64-pixel proof, tiers, canter, attack and settled death pose](previews/ticket-04-cavalry.webp)

## Ticket 10: final five house-specific elite units

| Model | Role / fixed house accent | Bytes | Scene triangles |
| --- | --- | ---: | ---: |
| `models/special/stone.glb` | Stoneward Archer: stone-studded pauldrons, brimmed helm, thick bow and back shield, #416b47 | 376512 | 22858 |
| `models/special/char.glb` | Cinder Maul: dark mail, red back standard, glowing ember maul and two-hand pose, #611d31 | 445792 | 30776 |
| `models/special/ashborne.glb` | Shadowblade: charcoal hood, layered wrapped face, orange sash and two short curved blades, #b95a20 | 410680 | 33142 |
| `models/special/vein.glb` | Copperhand: blue-grey coat, copper plates, collar gem, nonfunctional fantasy crossbow visual, #4a6378 | 408464 | 28026 |
| `models/special/shade.glb` | Iron Fist Brawler: olive wraps, iron gauntlets, bare shaved-sides head, no held weapon, #6e7034 | 326388 | 23104 |

All original generic fantasy artwork based on the previously authored ordinary troop sculpts and matching original additions. Fixed colors, no `House*` material or `Tier*` node, no raster textures, Meshopt compressed. Same CC0-derived shared project rig and previous Vibe Assets attribution; no old Mark renderable geometry, portrait or real-person likeness, no other game art or external geometry. All decorative props are fictional visual geometry, not physical mechanisms. Stone back shield follows Spine01; hold props on RightHand, second blade on LeftHand. Char and Shade retain exact shared local rest transforms and original locomotion, with authored arm rotations for two-handed carry and forward unarmed guard respectively.

Official model checker and actual WebGL animation verification passed. Dense samples per clip keep soles near the floor; Crown-to-sole heights 1.75–1.85m. Char support hand stays within 0.881mm of its visual grip through 127 sampled phases. Ashborne exact native Idle/Walk, 98 poses with no visual blade/body intersection. Stone and Vein 516 sampled poses each with no conservative prop/torso overlap. Shade has an animated unarmed guard. Three-angle and 64px comparisons; no browser errors. No gameplay/baking/integration changes or physical iPhone testing.

![Stoneward and Copperhand compared to ordinary troops](previews/ticket-10-stone-vein.webp)

![Cinder Maul and Iron Fist compared to ordinary troops](previews/ticket-10-char-shade.webp)

![Ashborne Shadowblade and ordinary swordsman](previews/ticket-10-ashborne.webp)

## Ticket 6: first five house-specific elite units

| Model | Role / fixed house accent | Bytes | Scene triangles |
| --- | --- | ---: | ---: |
| `models/special/metal.glb` | Iron Guard: dark iron, horned helm, fur collar, axe and tall shield, #64457e | 763048 | 75172 |
| `models/special/crimson.glb` | Crimson Knight: crested rider, barded horse, red caparison and pennant, #ad443e | 965408 | 100142 |
| `models/special/raven.glb` | Blackfeather Marksman: beaked half-mask, feather cloak, tall bow, quiver, #792a40 | 376128 | 23993 |
| `models/special/frost.glb` | Frost Shieldguard: fur mantle, round-topped tower shield, long spear, #288b91 | 723428 | 79548 |
| `models/special/thorn.glb` | Briar Longbow: green hood, antler clasp, leaf cloak and taller longbow, #4e8a3e | 366908 | 23760 |

Each is a single elite costume with fixed palette, no `House*` materials or `Tier*` armor nodes, Meshopt compression and no raster textures. Original generic fantasy figures derived from the matching previously authored ordinary troop sculpts (tickets 2/4). New clothing/armor, shields, bows, cloaks, heraldry and other fictional visual details are original art. The shared CC0-derived Mark rig and native movement sources retain the attributions listed above; no real-person likeness or old Mark visible geometry, no other game art or external models. Crimson reuses the exact original ticket 4 horse and rider skeleton and all five native clips (all decoded animation values/times unchanged), with added original fitted barding, red caparison, crested helmet and pennant. Foot elites retain the shared rig and grounded `Idle`/`Walk`.

Official model checker and actual Three.js load/animation tests passed; dense foot sole samples remain near ground, 1.75–1.84m crown height, and Crimson support hooves remain 5.71–6mm in canter. The native Crimson Attack reaches max visible extension at 60%; 81 Death samples clear the floor, with final 42 bone matrices held identical between 90% and end. Distinct mobile-scale silhouettes compared beside ordinary soldiers in screenshots; no browser errors. No game integration/baking or physical iPhone test in this model-only ticket.

![Iron Guard and Frost Shieldguard compared to ordinary troops](previews/ticket-06-metal-frost.webp)

![Blackfeather Marksman and Briar Longbow compared to ordinary archers](previews/ticket-06-raven-thorn.webp)

![Crimson Knight and ordinary cavalry comparison with native motion](previews/ticket-06-crimson.webp)

## Ticket 8: second five house-specific elite units

| Model | Role / fixed house accent | Bytes | Scene triangles |
| --- | --- | ---: | ---: |
| `models/special/sun.glb` | Golden Cataphract: gilded scale armor on horse and rider, sun-disc helm, heavy two-handed lance, #b78825 | 1045564 | 97826 |
| `models/special/dragon.glb` | Ember Archmage: magenta robe, gilt scale pauldrons, symbolic flame/ember finial (no dragon creature), #a34b79 | 479084 | 37062 |
| `models/special/moon.glb` | Moonweaver: pale silver-blue robe, crescent headpiece and staff, draped sleeves, #686caa | 414068 | 28592 |
| `models/special/wolf.glb` | Wolf Berserker: wolf pelt hood, bare painted arms, two axes, #9a603b | 655740 | 60574 |
| `models/special/crown.glb` | Royal Blade: silver armor, winged helm, white-grey surcoat, ornate sword and kite shield, #68747b | 428048 | 37976 |

Original generic fantasy artwork based on the previously authored ordinary troops (tickets 2/4) and original additions. Fixed colors, no `House*` material or `Tier*` node, no raster textures, all Meshopt. Shared CC0-derived project skeleton and motion attribution remains the same Vibe Assets character/rig above; no old Mark portrait, geometry or real-person likeness, no additional external models or game art. Horse and full native five clip timelines are reused from ticket 4, with only six rider-arm rotation channels adapted for the visual two-handed grip; all other 36 channels per clip, native time arrays, rest transforms and final held pose remain identical. Foot units preserve exact shared joints and grounded native Idle/Walk. New costume and equipment geometry is original and fictional visual art.

All five pass official model checker and actual Three.js load/animation verification. Foot soles near ground with dense 127–258 phase checks; crowns 1.75–1.81m. Sun has 281 sampled clear-ground poses, no shaft/horse intersections in visual tests, matched two-hand contact in normal clips, Attack visible maximum forward at 60%; 42 held final pose matrices identical at 90%/100% Death. Pictures include 37° views and ordinary comparisons near 64px. No gameplay/asset baking/integration changes or physical iPhone test.

![Golden Cataphract beside ordinary cavalry and native motion](previews/ticket-08-sun.webp)

![Ember Archmage and Moonweaver beside ordinary mages](previews/ticket-08-dragon-moon.webp)

![Wolf Berserker and Royal Blade beside ordinary troops](previews/ticket-08-wolf-crown.webp)

### Feature ticket 4 — captives and watch fire props
Original procedural fantasy game art, no third-party mesh or texture apart from the established CC0-derived shared skeleton (the same original infantry rig and sources listed under Art ticket 2). `models/troops/captive.glb` and `captive-woman.glb` use original generic faces/cloth, longer female hair, a skinned torn `HouseCloth` padded coat, a ripped sleeve, an empty scabbard, two independently hand-attached decorative wrist loops, and slower bowed-head native Idle/Walk. No weapon, shield or armor tiers. `models/scenery/torch.glb` (1.6 m), `torch-hand.glb` (0.7 m, grip-centered), `brazier.glb` (1.3 m) and `dropped-arms.glb` (1.4 m wide) use original nonfunctional decorative art, solid emissive `Flame` and neutral `HouseShield` as appropriate; no skeleton, textures or simulation. Native models only; baking and drawing remain in Feature ticket 14.

### Feature ticket 10 — decorative siege scenery
Six original procedural nonfunctional fantasy game visuals, no third-party mesh/texture or skeleton: `models/scenery/ladder.glb` and `ladder-carried.glb` share the same 6 m by 0.7 m decorative silhouette in upright and horizontal poses; `siege-tower.glb` has a 7.5 m tall, 3.2 m square resting silhouette with worn planks and irregular hides, a visible rear stair, `HouseCloth` banner and native visual Idle, Walk and one-second Attack plate animation (the final frame holds the bridge down). `siege-tower-broken.glb` is a static charred wreck. `wall-walk.glb` and `wall-walk-stair.glb` use the original wall's limestone colours, exact 2 m-wide modular repeat and 5 m height; the 2 m-deep visual interior extension provides a clear 1.4 m walk at y=4, with the stair variant extending behind. Existing wall.glb remains unchanged. All meshes are Meshopt-compressed; no real-world engineering or functional mechanisms. Native models only; baking and gameplay remain in Claude's Feature tickets 11/14.

### Campaign barn and livestock refresh
Original procedural game art: three compact static `models/scenery/farmstead-{green,autumn,snow}.glb` miniatures, weathered timber gabled barn, fenced grassy/snowy paddock, three cattle, three sheep, a small worn yard and watering trough. No external mesh/texture, paid tools, or live map 3D. The existing still maker bakes two upright directions per seasonal model into `still/campaign-farms.webp` and its companion mask/metadata. Projected stamps fit the existing farm sites, redraw only on existing landscape/season/cache events, remain below the roads' actual footprints and castle/lord markers. Existing distinctive orchard and vineyard art is unchanged.

### Oil ticket 2 — decorative virtual castle props
The three original Meshopt game-art models in `models/scenery/` are `oil-cauldron.glb` (blackened iron silhouette, weathered timber, solid stylized Flame detail, separate dark amber Oil disc, native Idle and one-second Attack visual pose), `gate-gallery.glb` (open timber platform aligned to the existing closed gate in game space), and `oil-kettle.glb` (small iron vessel, hoop and wood grip with grip-centered origin and separate Oil disc). Palette follows the existing gate, wall and brazier art. Original procedural decorative meshes only, no imported textures, skeletons, functional engineering, smoke, streams or puddles. Gameplay and the actual picture baking are separate tickets.

### Gear ticket 7 - decorative defensive scenery
Eight original static Meshopt game-art props in `models/scenery/`: `ditch-stakes{,-b}.glb`, `moat-edge{,-b}.glb`, `crossing.glb`, `crossing-half.glb`, `gate-inner-closed.glb` and `gate-inner-broken.glb`. Original procedural silhouettes only; weathered timber/cutwood, low earth lips, mossy limestone and iron match the existing wall, outer gate and oil cauldron palette. Both repeating scenery pairs share exact 2 m game-space width; crossings and inner gates match the ticket's visual scale and origin. All are static, with no skeleton, imported textures, real functional engineering, ground plate for ditch, water or snow. Game physics, rendering, water/ice and baking remain separate.


### Gear ticket 2 — native troop model variants

Seven ordinary troop GLBs (`models/troops/{swordsman,spearman,archer,cavalry,mage,axeman,maceman}.glb`) carry fourteen original decorative fantasy-game gear variants on the existing character rigs. The picture maker selects `GearA …` or `GearB …`, and hides the displaced pieces marked `NoGearA …`, `NoGearB …` or `NoGear …` as appropriate; plain mode shows the original model, weapon, and armor tiers. New gear carries no armor tier of its own. All original model animations remain required. This ticket changes native models only; no picture-sheet or gameplay changes.

The troop-only checker uses the actual pre-gear source model budgets (commit 8402e7d), counting all mesh instances in all tiers and gear variants together: at most 20,000 additional triangles and 600,000 additional bytes per model. The original general character and texture limits still apply; other model groups are unchanged. It also checks visible nonempty A/B mesh geometry and the original hand-attached weapon in plain mode at each of the three tiers. Run `ONLY='troop gear models,battle figure sheets' npm run check` or `node tools/battle-art/check-model.mjs assets/battle3d/models/troops/*.glb`.

## Cheering pictures (victory scene)

`CHEER=1 node tools/battle-art/bake.mjs` paints every troop, special troop and lord cheering from the front into `assets/battle3d/cheer` (the `cheer` move in `tools/battle-art/moves.js`, two directions, one small sheet a figure) and lists them as the `cheer` book in `index.js`. The game loads only the figures a victory scene shows.


### Visual ticket 2 — six native civilian walkers

`models/folk/{farmer,goodwife,pedlar,shepherd,friar,miller}.glb` are original medieval civilian figures with a straw hat and rounded hay fork, headscarf and basket, hood and travel pack, sheepskin and crook, brown habit with clasped hands, and cap with flour sack. No armor, weapons, imported visible meshes, raster textures or scene ground plate. The shared 24-joint humanoid rest hierarchy and original troop Idle (1.8667 s) and Walk (1.3333 s) timing are retained on the farmer, goodwife, pedlar and shepherd. The friar and miller retain the established slower captive Idle (2.1653 s) and Walk (1.96 s) timeline; the two load-carrying arms on the farmer and goodwife are posed to support their implements while walking. Light neutral `HouseCloth*` materials permit the existing picture maker's tint mask and quiet earth colours; other costume materials remain fixed. Meshopt compressed, each at most 12,000 triangles and 300,000 bytes inclusive. Only the new `folk` group has those limits. Original shared CC0-derived project rig attribution remains as documented above. Native source art only; Claude's living-map ticket owns the picture sheets and campaign drawing.

Run `ONLY='townsfolk models,battle figure sheets' npm run check` or `node tools/battle-art/check-model.mjs assets/battle3d/models/folk/*.glb`.

### Visual ticket 4 — decorative victory and wall scenery

Seven original Meshopt, metre-scale Y-up models in `models/scenery/`: a ground-planted `victory-standard.glb` with pale border and twin tails, a blank swallow-tailed `wall-banner.glb`, the decorative `captured-arms.glb` heap, `war-drum.glb` and `war-horn.glb` on stands, and two fallen wall-stone clusters `rubble-1.glb` and `rubble-2.glb`. Original project wall palette and original procedural decorative meshes only, no imported assets or functional mechanisms. The standard's single seamless two-second `Idle` waves the cloth without a skeleton; all other props are static. The standard/wall cloth, captured shields/cloth and drum rim have the appropriate House tint materials; neither banner carries a painted emblem, leaving a clear field for the game's crest. Other parts retain their own palettes. Individual triangle/byte ceilings match VISUALS ticket 4 and are enforced only for these exact files. Ground-centred origin, no skeletons, no added game logic or picture sheets.

Run `ONLY='victory prop models' npm run check` or `node tools/battle-art/check-model.mjs assets/battle3d/models/scenery/{victory-standard,captured-arms,war-drum,war-horn,wall-banner,rubble-1,rubble-2}.glb`.

### Visual ticket 8 — market stalls and animated farm livestock

Three original static Meshopt market stalls in `models/scenery/market-stall-{1,2,3}.glb`, 2.2 m wide and ground-centred Y-up: bread and cheese, pots, and cloth/wool. Worn timber counters, striped HouseCloth awnings and fixed goods, no skeleton or imported scenery. Each is limited to 6,000 triangles and 150,000 bytes; the checker applies these limits only to the three new source models.

`../campaign-life/livestock.webp` and `livestock.json` are compact animated paddock delta patches from the original six `still/campaign-farms` pictures (three seasons × two views); no changes to the farm images or meshes. The new standalone source is `../../tools/battle-art/bake-livestock.py`: it runs the existing still baker in an isolated temporary directory with native farm views, then crops only the original paddock interior and feathers the edges. Run `TOOLS_PATH=<node_modules> CHROME_PATH=<chromium> LANES=1 python tools/battle-art/bake-livestock.py` from the repository root (Pillow/numpy and the existing Three.js/esbuild/Playwright renderer dependencies). The atlas, JSON and source together fit under 120 KB.

Alignment: `variants[season-view].base` equals the exact six-entry original picture bounds and origin. `dest=[dx,dy,100,104]` is crop-local, view 0 at (210,140), view 1 at (232,64). Draw the original farm normally at left,top with map-space W,H. For a frame with non-null `src=[atlasX,atlasY,100,104]`, draw that source crop at `left+dx*W/pic.w, top+dy*H/pic.h, 100*W/pic.w, 104*H/pic.h`; null means no overlay. The loop is standing 1360 ms, lowering 680 ms, grazing 1360 ms, rising 680 ms (4080 ms total). The original picture origin and footprint remain unchanged. A cow lowers its head and a sheep turns and grazes, while feet and all other visible scenery remain in place. The existing game drawing/visibility rules and picture-sheet integration are separate Visual ticket 3; no runtime edits here.

Run `ONLY='market and livestock models,campaign barn and livestock farms' npm run check`.
### Specialty ticket 2 - province landmarks
Five original procedural decorative Meshopt models in `models/scenery/`: `province-iron.glb` (mine mouth and timber headframe), `province-farmland.glb` (tithe barn, windmill, stacked sheaves and loaded hay cart), `province-horses.glb` (round pen, three horses and stable), `province-trade.glb` (merchant hall and awnings) and `province-mountain.glb` (lookout on a rocky crag). Each is ground-centered, static, at most 8 m across and uses one neutral HouseBanner or HouseAwning material for the existing owner-mask system. No external models, textures, paid tools or skeletons. The existing still maker bakes two facings per landmark in `still/campaign-specialties.webp`, mask and metadata. Ordinary farm art is unchanged. Rendering and placement belong to Specialty ticket 3.

## Townsfolk pictures (living map)

`FOLK=1 node tools/battle-art/bake.mjs` paints the six civilians of `models/folk`, standing and walking in five directions, into `assets/battle3d/folk` (the `folk` book in `index.js`). `HouseCloth` takes one of six earth colours in the game.

### Visual ticket 6 — four native heads per ordinary troop

All seven ordinary post-gear troop GLBs now offer four complete heads at each of the existing three armor tiers: `Look0` is the exact original, and `Look1`, `Look2`, `Look3` are original alternate faces, hair and headwear. Each troop type includes a woman as an alternate; faces and silhouettes vary visibly with hair, beard, skin tone and fitted tier headgear. The original head and headwear names gain `Look0`, after `TierN` where present. New head parts follow the same original Head bone (and neck where applicable), with original body, gear, rig, armor tiers, native clips and held visual gear props preserved. No Gear node has a Look tag. For the later head/body sheet split, include all Look-tagged rigid neck and scarf meshes under the neck bone with their selected head; do not bake them into the fixed body. Mage hoods remain distinct, including pushed-back hood and wide hat alternatives.

The strict source-model checker verifies a separate complete head and appropriate tier headwear for all twelve tier/look combinations per model, retains all existing gear/rig/texture checks, and counts all added geometry and bytes against the exact post-gear base 15abf6a (at most 6,000 triangles and 250,000 bytes per model). Original plain and both gear variants with Look0 were compared at all three tiers; native art proof includes large and actual 64-pixel views. This ticket changes native source models only: the picture maker's Look selection and game head-picture integration are Claude's separate Visual ticket 9.

In the picture sheets every ordinary troop has one body and four heads: `<id>.webp` shows him without a head, `<id>-heads.webp` holds the heads (with `<id>-heads-house.webp` for the house's colour), and `heads[look][picture]` in the `.json` is `[x, y, width, height, anchor x, anchor y]`, or 0 where nothing of the head shows. A head is already cut where a shield, arm or horse stands in front of it, so it always goes on top of the body.

Run `ONLY='troop head models,troop gear models,battle figure sheets' npm run check`.

### Veteran ticket 2 — unlit campaign signal beacons

Three original, purely decorative medieval-game hilltop models in `models/scenery/`: `beacon-timber.glb` (four braced wooden legs, platform, small ladder and tall crossed firewood), `beacon-stone.glb` (round dressed stone tower, open iron basket and wood stack), and `beacon-cairn.glb` (rough stepped stones, snow drifts, broad bowl and wood stack). All are grounded, metre-scale Y-up, approximately 6.326 × 6.154 m across, static, Meshopt-compressed, and unlit. The small blank `HousePennant` is the only owner-tinted material. The original procedural game artwork uses no external meshes or textures and contains no flames, smoke, lighting effect or functional engineering.

The empty scene-root `Fire` is at the centre of the woodpile's top, in model-space metres (x, y, z), measured from the ground-centred origin:

| Beacon | Fire x | Fire height y | Fire z | Native sprite-local Fire point, facing 0 / facing 1 (pixels) |
|---|---:|---:|---:|---|
| timber | +0.070 | 7.699 | 0 | (121.37, 30.74) / (125.37, 31.48) |
| stone | +0.050 | 7.960 | 0 | (120.69, 31.84) / (124.69, 30.94) |
| cairn | -0.050 | 7.905 | 0 | (117.31, 30.55) / (120.31, 29.46) |

`still/campaign-beacons.webp`, its companion mask, metadata and the regenerated still registry contain the six native views, two upright facings (-24°, +24°) per model at 37 px/m. To place a game flame with the existing picture anchor `ox,oy`, project the Fire marker with `X = ox + ppm*(cos(a)*x + sin(a)*z)`, `Y = oy + ppm*(0.6*(-sin(a)*x + cos(a)*z) - 0.8*y)`, where `a` is that facing's angle. These are local to the trimmed crop, not atlas coordinates. For a normal scaled still, apply its existing `k` scale and origin convention. The game owns visibility, placement, the animation and the alarm in Veteran ticket 5.

Source: `TOOLS_PATH=<node_modules> node tools/battle-art/make-beacons.mjs`, then `TOOLS_PATH=<node_modules> CHROME_PATH=<chromium> LANES=1 node tools/battle-art/still.mjs campaign-beacons`. The scoped checker enforces three static props, grounded 6–7 m hilltops, 7–9 m empty Fire markers at the woodpile's exact top, <=10,000 triangles and <=300 KB per model, one owner tint, no flame mesh or emissive effects. Combined native still/mask must be <160 KB.

Run `ONLY='campaign beacon models and stills' npm run check` or `node tools/battle-art/check-model.mjs assets/battle3d/models/scenery/beacon-{timber,stone,cairn}.glb`.

### Battle looks L3: weathered dark oak siege-engine artwork

The five existing original fictional game props (`catapult`, `ram`, `scorpion`, `siege-tower`, `siege-tower-broken`) now use individually varied warm oak beams, a quiet original procedural 128×128 brushed-oak texture, cool grey iron ornament and highlights, straw-colored decorative wraps, and red-brown hide patches. Each has a visible neutral `HouseCloth` color field; new detail is attached beneath the existing named display nodes. All original node names/transforms, original clip channels and compressed animation bytes remain unchanged, including `DrawbridgeVisual` and its end pose; original ground-centered dimensions are retained. The wreck remains static. These are original nonfunctional stylized fantasy game-art designs, using only the existing original House Metal props and newly created art; no third-party mesh or texture sources. All five are Meshopt-compressed, under 30,000 triangles and 500,000 bytes each. Claude retains the game-picture bake and runtime integration.

### Battle looks L4 — alternate moves

Original, game-only keyframe artwork in `tools/battle-art/moves.js`: five alternate attacks and a block, a face-first fall and a turning side fall. `SECOND` maps the existing fighting styles to their alternate clips; all alternate swings retain the .62 strike beat. The alternate casting posture places the staff foot on the ground through the same shared-bone rig, and fallen figures retain their visual weapons and shield with floor clearance. Existing attacks, poses and carry code are unchanged. The new pose checks are offline picture-making only. No battle sheets are regenerated here.

Cavalry adds `Attack2` (other-side rider strike, .9 seconds) and `Death2` (rider falls beside horse, 1.5 seconds). Original GLB geometry, material, skins, old animation channels and BIN data are preserved exactly; horse animation channels in the two new clips are reused without modification. Eight new Meshopt-compressed rider tracks increase the file by 17,440 bytes, from 1,500,216 to 1,517,656. The checker verifies the exact original metadata and BIN hash as well as the unchanged horse tracks and new rider durations. Original procedural animation art, no external source.

### Battle looks L5: the town behind the wall

Six original Meshopt-compressed, static, ground-centred medieval town models: `town-house-1` is a narrow two-floor jettied timber house with a tall clay-tile roof and brick chimney (5×6×8 m); `town-house-2` a low, long golden-thatch hall with lean-to (8×5×5 m); `town-house-3` a staggered ashlar stone house with blue-grey slate and outside stone stair (6×6×7 m); `town-smithy` an open-front workshop with brick hearth, chimney, decorative anvil and plain iron stock (7×6×6 m); `town-chapel` a long stone nave with slate, tall bell gable and arched windows (6×9×10 m); and `town-cart` a small loaded handcart with linen sacks and two barrels (about 3 m long). Roof meshes use `Roof`-prefixed clay, thatch, slate or brown tile materials for the existing snow tint. Architectural details are original procedural geometry and materials, no external models, textures, photo likenesses or game art. No rigs or animation, all six within their per-file budgets. Claude retains all picture baking and world integration.
### Battle looks L6: low field scenery and decorative debris

Fifteen original static Meshopt scenery models: three four-metre grassy banks with smoothly shaped tops, partly embedded stone toes and matching flattened ends; straight and gap hedges, repeating four-metre split-rail fence; two distinct tapered-leaflet ferns, river reeds, a mossy fallen log and ringed stump; and four quiet decorative fictional battle remains (split shield with neutral `HouseShield`, broken spear silhouette, dented helmet prop, five standing arrow-like silhouettes). All leaves use `Leaf` and grassy slopes/moss use `Grass` prefixes for seasonal art. These are original procedural game meshes and surface colors, no copied models, textures, functional weapon mechanisms, skeletons or animations. Each is grounded and below 5,000 triangles and 120,000 bytes. New image sheets and runtime remain Claude's integration work.

# A castle for every house

Mark, Dec 28: the mountain castles were "MUCH more extravagant than other castles", so "Close the gap". Then, about the first three designs: "I like the water fortress the best, but obviously I want all castles to be originals and to try and match the style of the house they belong to!!"

On the first castle of each house he said: "Those are all magnificent." So all 46 are built in these styles.

Kept by Claude. Dec 28, 9:42 PM: "Merge the 23", and Claude's 23 are in the game since v0.143.0. Dec 29, 12:35 PM: "Merge the 23 climbs", and they have all six levels since v0.147.0. ChatGPT's 23 are in since v0.152.0.

## The rules

1. Every castle is an original. No two share a plan, an outline or a big idea, also inside one house.
2. Each house builds in its own way (table below): its shapes, stone, roofs, defenses and setting. Not every house has a moat.
3. As grand as the mountain castles: same stone, light, windows and scale, from the same kit.
4. A castle keeps the shape its builders gave it. When it changes hands, its roofs, banners and flags take the new owner's color (`roof` and `cloth` are the only parts that do).
5. Free castles are built in the style of the house nearest to them.
6. It climbs through six levels, from a homestead to the grand castle ("The climb" below).
7. Winter: every castle also has a snow picture, used in winter and where the snow never melts.
8. No modelled trees. Nothing copied from a known film, game or real castle. Campaign screens say "troops".

There are 54 castle places. Eight are mountain castles (MOUNTAIN_CASTLES.md). These are the other 46.

## How each house builds

| House | Walls and stone | Roofs | What gives it away |
|---|---|---|---|
| Metal | square, blue-grey, strapped with iron | steep square caps | moat, spiked battlements, stone bears |
| Crimson | round, sandstone | tall round spires | jousting field, tents, pennants |
| Raven | narrow, near black | very steep, like folded wings | rookery, ravens, high bridges |
| Frost | pale, almost white | long, steep, stepped gables | frozen moat, shields on the wall, icicles |
| Thorn | timber on an old stone foot | broad caps over open galleries | briar walls, antlers, rope bridges, ivy |
| Sun | honey stone on terraces | gilded domes | arcades, great stairs, sun discs, fires |
| Dragon | red stone in curves | ridged roofs with bronze spines | horns, teeth, a fire on top |
| Moon | white, round, arcades | ribbed domes, slim tips | crescents, still water |
| Wolf | logs, timber, rough stone foot | huge longhouse roofs | stockade, crossed gables, bonfire, horns |
| Crown | pale ashlar, the same on both sides | mansards and steep caps | court with fountain, gold crown, gold lions |
| Stone | ivory, low, thick, round, sloping foot | low domes | rings inside rings, stone lions |
| Char | black, buttressed | narrow blades | forge light, melted iron, chimneys, red suns |
| Ashborne | charcoal, blank outside | thin tall spires | flying arches, few lights, hidden ways in |
| Vein | blue slate | copper-ribbed domes | mine wheel, rails and carts, blue crystal |
| Shade | olive, blocky, bronze straps | flat tops, one low hall | arena, bronze fist, one lone tower |

## The 46

"Today" is what ChatGPT's castle there is known for. Keep that seed, so nothing distinct is lost.

| Castle | House style | Today | The big idea | Who |
|---|---|---|---|---|
| Metalhold | Metal | H of two wings | the water fortress, bears at the bridge | Claude, drawn |
| Oakford | Metal | timber court, watchtower | an iron foundry fort: one square tower over a court of hammers | Claude, drawn |
| Ashenbank | Metal | three halls behind one gate | three iron gatehouses in a row, one behind the other | Claude, drawn |
| Highmere | Crimson | tall round keep | a crowd of red spires round one huge keep | Claude, drawn |
| Redcliff | Crimson | four gabled wings | a castle that is a tournament ground: four round towers at the corners, the high galleries between them are grandstands under striped awnings, and the sand ring with its rail fills the whole court | ChatGPT |
| Ashenfield | Crimson | one high spire | a giant's lance and shield: the round chapel's roof is the shield, ribbed, with a gold rim and boss, and the tower through its middle is the lance, one long taper with a flared hand guard, a spiral stripe and a gold point | ChatGPT |
| Thornwall | Raven | long wall, three towers | folded-wing keeps and the rookery, squeezed between the two halves of the black ship (drawn in `hall_sites2.py`, see HOUSE_HALLS.md) | Claude, drawn |
| Willowbank | Raven | round keep in a court | a giant raven's nest: a ring of black gables turned inward, and on the tower in the middle a huge nest of woven beams, a third as wide as the castle, with lamplight inside and ravens round it | ChatGPT |
| Bluedale | Raven | H with one round tower | two ravens face to face: two leaning keeps whose gables end in dark hooked beaks, with a stack of bridges between them | ChatGPT |
| Redwater | Frost | long line of pale halls | five stepped halls shoulder to shoulder | Claude, drawn |
| Stormhaven | Frost | towers along a line | a sea wall of seven pale towers, tallest in the middle | Claude, drawn |
| Breakwater | Frost | two sea bastions | a ship's bow of white stone in a frozen basin | Claude, drawn |
| Kingsrest | Thorn | climbing terraces | lofts and rope bridges inside a briar wall | Claude, drawn |
| Oldmill | Thorn | river gatehouse | the mill that is a castle: a timber hall on stilts over its own millrace, with a waterwheel as tall as the hall turning at its side | ChatGPT |
| Briar Glen | Thorn | L with a gate tower | one giant hollow log, as wide as a keep, stands on end: a ramp of galleries winds round it from the gate to the top, lamps in its knot holes | ChatGPT |
| Windmere | Sun | stepped citadel | golden domes on rising terraces | Claude, drawn |
| Brackenfield | Sun | two courts and a hall | a giant sundial: two sunlit courts are its face, with gold hour stones round the edge, and the long gilded hall between them rises to a point like the blade that throws the shadow | ChatGPT |
| Glenwatch | Sun | monumental gate | a gate as big as a castle, and in its arch between the two dome towers hangs a sun disc as tall as a house, gold rays and a fire behind it | ChatGPT |
| Gullwatch | Dragon | twin wing courts | a spined back curling up to a burning tower | Claude, drawn |
| Wildmere | Dragon | broad U | a dragon with its wings spread: two great wings of ribbed roof reach forward round the court, the hall between them is its back, the gate its open jaws | ChatGPT |
| Amber Downs | Dragon | square court, offset keep | a coiled dragon: one ramped hall with a spined roof winds twice round a pit of fire, tail at the gate, head at the top | ChatGPT |
| Stormrest | Dragon | two crossing halls | two dragons' necks rise from the two halls and cross high over the gate, each ending in a horned head with fire in its mouth | ChatGPT |
| Elderwood | Moon | horseshoe court | a white crescent round a still pool | Claude, drawn |
| Stonebrook | Moon | L round a court | a stair of round pools: white terraces, each with its own still pool, the water falling from one to the next down to the gate | ChatGPT |
| Birch Hollow | Moon | twin keeps | a full moon and a new moon: one white dome that glows, one dark dome with only a thin bright crescent, joined by a bridge | ChatGPT |
| Southwatch | Wolf | great timber hall | the giant longhouse and its bonfire | Claude, drawn |
| Northpass | Wolf | ring and twin gate | a giant's shield laid on a hill: one great round hall on a mound, its roof a round shield of planks with an iron rim, the boss in the middle an open smoke hole with fire under it | ChatGPT |
| Copperhill | Wolf | zigzag blocks | a giant's stair of longhouses, each roof starting where the last one ends, and at the top a copper war horn as long as a hall, its mouth out over the gate | ChatGPT |
| Thistledown | Wolf | long cross hall | a longship turned upside down: the hall's roof is the hull, keel up, with ribs, planks and the carved prow, on posts over the marsh | ChatGPT |
| Crowfield | Crown | four-square palace | the palace with the golden crown | Claude, drawn |
| Whitewater | Crown | three slim towers | the palace is a fountain: water pours from under the middle tower down a grand stair as wide as the court and round both sides of the gate, three crown-topped towers above it | ChatGPT |
| Mistvale | Crown | raised entry road | the longest bridge in the land: a royal bridge of tall arches takes up most of the castle, lions and lamps along it, and the palace stands on the far end like a crown | ChatGPT |
| Sableford | Crown | two unequal towers | a chess king and a chess queen: two towers shaped like the two pieces, on a court of black and white squares, a hall of windows between them | ChatGPT |
| Stonehold | Stone | rock terraces | rings of thick round towers, two lions | Claude, drawn |
| Westmere | Stone | open court | the rolling door: one unbroken ring of drum towers round a green, and beside its gate a round stone door as tall as the towers, standing on edge in its groove | ChatGPT |
| Amberbank | Stone | arched hall | a five-pointed star: five sharp sloping bastions, plain from any height, and in the heart one low dome with a window of glowing amber at its top | ChatGPT |
| Charhold | Char | black hall, lookouts | the burning forge | Claude, drawn |
| Winterbarrow | Char | round ward, narrow keep | a furnace as big as a keep, shaped like a bell and glowing through its slits, in a black round ward whose moat is melted iron | ChatGPT |
| Ashenhold | Ashborne | asymmetric tall towers | thin towers behind blank walls | Claude, drawn |
| Northgale | Ashborne | three unequal towers | three hooded towers, their roofs bent like cowls | Claude, drawn |
| Gloamwatch | Ashborne | two offset towers | a castle in two halves, joined only by one high arch | Claude, drawn |
| Coldwater | Vein | one tall keep | the mine wheel and the crystal dome | Claude, drawn |
| Saltfang | Vein | low sea wall | a castle upside down: terraces with houses in their walls go down into an open mine, blue crystal shining at the bottom, copper cranes leaning over the rim; no wheel, that is Coldwater's | ChatGPT |
| Vesperhold | Shade | flat wings, one turret | the arena and the bronze fist | Claude, drawn |
| Pinebarrow | Shade | cross plan | four training yards round one square tower with outside stairs | Claude, drawn |
| Barleydale | Shade | broad gate ward | a wide low gate like clenched knuckles, a wrestling ring on its roof | Claude, drawn |

Claude 23, ChatGPT 23. Claude also fits every castle to the map (streets, name, lords, taps, winter, far zoom) and tests the whole set.

## The bar: Coldwater

Mark, Dec 29, on the pictures: "Cold water is SO COOL!!!! That's the originality I'm talking about!!!!" So every castle is measured against Coldwater. ![Coldwater, levels 1 to 6](tools/campaign-art/proofs/coldwater.webp) It is drawn in `coldwater()` in `tools/campaign-art/house_castles.py` (level 6) and `house_rise.py` (levels 1 to 5); its pictures in the game are `assets/battle3d/still/castle-campaign-seat-coldwater-*`.

Why it works, and what every castle needs:

1. **One bold thing that no other castle has,** and that you could name in three words: the mine wheel. It is a thing, not a way of placing towers. "Four towers and a court" is not an idea.
2. **You see it on the map,** at arm's length on a phone, at level 6. It takes up a quarter of the picture or more, stands clear of the walls and has a shape of its own against the sky.
3. **It tells what the house does there.** Shaft, wheel, rails, carts and crystal belong together. Two or three small things in the yard carry the same story.
4. **One spot of color or light that belongs to it:** the blue crystal.
5. **It is uneven.** Wheel on one side, dome on the other. Only a castle whose idea is a mirror image is the same on both sides.
6. **It is earned.** Levels 1 and 2 give no sign of it, at 3 and 4 it goes up, and only level 6 has it whole ("The climb" below).

Test it before you hand it in: make the level 6 picture 90 pixels wide and black all over. Can you still tell which castle it is?

## The climb: six levels

Mark, Dec 29: "I need the lower level castles to look a lot less working their way up to those grand castles". Dec 30, on ChatGPT's second four: "I like the final products but I still think lower levels just like exactly like the final castle. Either add cooler stuff to the level 6 castles or remove stuff from the lower levels". So level 6 stays as it is, and the lower levels lose what makes it. **A lower level is not the grand castle made small. It is another building, that later becomes it.**

| Level | What stands there | The big piece |
|---|---|---|
| 1, a homestead | one plain house and a shed with a straw roof, a fence. The house has the house style's stone and roof, and nothing else of it. | no sign of it, no small copy either |
| 2, a strong house | two or three houses in another arrangement, a stockade or low wall | no sign of it. A stack of timber or cut stone is allowed |
| 3, a small keep | one plain stone keep, a wall, a real gate | the first of it is laid: a foundation, an axle block, the lowest ring. No more than a quarter of its height |
| 4, a true castle | the wall is whole, the gatehouse stands, halls begin | half up and plainly unfinished: bare frame, scaffold, a crane, no roof on it |
| 5, a great castle | most of the halls and towers | it stands, but bare and lower than at 6: without its finish, its gold, its light and its crown |
| 6, the grand castle | everything | whole, and with all that goes with it. The only level that looks like this |

How to keep to it:

- **Other outlines, not other sizes.** Scale two levels to the same width and black them in: you must still see which is which. `python tools/campaign-art/level_outline.py <name>` measures it for the summer pictures and says what is too alike: at most 70, 72, 75, 80 and 88 percent of level 6's outline for levels 1 to 5, and at most 85 percent of the level before. The numbers are a floor. The eye decides: cover the names, show level 1 or 2 to somebody who knows only level 6, and they should not be able to say which castle it is.
- **The plan changes too.** Not the same hall in the same spot with the same wall round it. The house of level 1 can become the stable or the kitchen of level 4, or go.
- **No two castles take the same road.** Not every level 4 is a scaffold round a stump: a wheel gets its rim, an arch grows from both ends, a ramp is dug, a hull is planked.
- **What was built stays, unless it is replaced by something better.** From level 3 on, what gives the castle away is never missing at a later level.
- From each level to the next the picture grows by at least 8 percent, better 20. Level 1 covers less than 30 percent of what level 6 covers, and is less than 62 percent as wide (the check "house castles: every one an original" measures these).
- A gate for every level: the street comes up to it.
- No two level 1 castles look alike: another house shape, another yard, another work going on in it.

**Write the six lines first.** For each castle put one line a level in the pull request before you draw, as below: what stands there, and how much of the big piece.

### Where it stands (Jan 1)

- **ChatGPT's 23** keep to the rule. They are in the game since v0.152.0, each in a file of its own in `tools/campaign-art/house-castles/`; levels 1 to 5 are written there by hand, and `proofs/house-castles-h*/REVISION.md` tells what stands at each level.
- **Claude's 23** are redrawn for the rule at levels 1 to 5, summer and winter (Mark, Dec 31, on the Coldwater sample: "Redraw the 23."); level 6 is as it was. Crowfield kept to the rule already and is unchanged. Of the mountain castles Pearlstrand (no light before level 3, a bare tower without its lantern at 5) and Marshgate (the great hall is a building site at 4, flat towers at 5) are redrawn. In the game since v0.156.0, on Mark's word: "Merge everything then work on speed" (Jan 1).

| Castle | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Metalhold | smith's cottage | log blockhouse | square keep, a dry ditch | outer wall whole, citadel in stumps, moat dug | all square and bare, water in the moat |
| Oakford | saw pit | carter's yard | walled hall, the tower's first courses | the tower in scaffolding | bare tower, cold chimneys |
| Ashenbank | toll house | roadside inn | one stone gate | a second gate half built, a third begun | three low gates, no roofs |
| Highmere | horse farm | squire's manor in a hedge | hall, a round wall begun | the round keep in decks | flat tops, no spires |
| Thornwall | crooked black cottage | long hipped house | one plain tower, the ship's bow on the bank | narrow keeps with bare rafters, the bow at the wall | low keeps, both halves of the ship bare |
| Redwater | turf house by a frozen pond | hall and boat yard | one tall hall, walls of the next | five halls at five stages | five plain gables |
| Stormhaven | hut on stilts | fishing quay | the gate tower on the shore | the bow grows from the left | seven flat towers, no ice |
| Breakwater | stone beehives on the ice | hall and smoke houses | a small hull on the slip | the great hull with its ribs | hull and bare towers, no sails |
| Kingsrest | steep cabin, archery butt | hunting lodge in a hedge | hall on a mound, one platform | platforms on legs, hall in rafters | low lofts, no bridges |
| Windmere | vineyard farm | villa round a court | hall on a terrace, a drum begun | the dome's timber frame | a plain stone dome |
| Gullwatch | goatherds' round huts | walled farm with a kiln | round tower and hall | the back in rafters | the back without spines, no fire |
| Elderwood | cottage and herb garden | small priory | cloister, a pool dug | half the crescent, free piers | low cone, no domes |
| Southwatch | turf dugout | winter camp | first timber hall | the giant hall's skeleton | the hall without its carving |
| Stonehold | quarryman's cottage | strong farmhouse | one fat round tower | inner ring in stumps, a builders' ramp | flat drums, no domes |
| Charhold | charcoal burners | casting shed | small forge hall | forge hall in rafters | the hall without its blades, no lava |
| Ashenhold | hermit's cell | house with blank walls | dark chapel, a tower begun | flying arches on their centring | flat thin towers |
| Northgale | sheepfold | wool farm | one plain tower | the frame of the first hood | three bare towers |
| Gloamwatch | peat cutter's house | farm | one half, a rope bridge | the arch on its timbers | both halves, a plank bridge |
| Coldwater | slate cottage | two houses, a palisade | keep, a shaft with a windlass | half the headframe, the wheel on the ground | wheel up, no dome, no crystal |
| Vesperhold | wrestlers' barn | bunkhouses, drill yard | a sand pit with benches | the ring half round | the ring without its banners and fist |
| Pinebarrow | log cabin | log fort | drill ground, the tower's foot | tower and first turns of the stair | bare tower, half the stair |
| Barleydale | farm in the barley | windmill | gate block, knuckles begun | four knuckles at four heights | flat knuckles, no ring |

Levels 1 to 5 are in `tools/campaign-art/house_rise.py`, with the gate of levels 1 to 3 (`gate(...)`) beside each (Thornwall's ship comes from `thornwall_castle.py`); level 6 is in `house_castles.py`; 4 and 5 are made a little smaller on the ground. What stands on a building site (cranes, scaffolds, bare rafters, stumps, ramps) is in `site_kit.py`, for the mountain castles too. In a file of its own a castle can draw each level as it likes, as long as `castle(1)`, `castle(2)` and `castle(3)` give levels 4, 5 and 6. The game takes the picture by castle level. A house's seat shows its own level too, so Metalhold starts as level 1.

## Limits

- Ground: at most 14.8 units to each side and 9.6 to front and back (11.9 by 11.8 where the place is square); the gate is in the middle of the front. Highmere, Southwatch and Crowfield have their halls on the right, so they have a side door there.
- Height: 25 to 45 units at the full size.
- Pictures: 16 pixels a unit, one file for each level and season with its color mask, so only the one on show is opened. At most 110 KB a picture and 4 MB opened. The packer also makes half-size copies for the middle zooms and one small sheet for the far map.
- The map keeps to the budgets in `assets/campaign3d/map-memory.js`, and "memory: zooming in and out keeps to its budget" must pass. Measured on Dec 28 on a computer with the first 23 castles: 246 MB at the most, the limit is 380; zooming takes as long as before.
- Code goes in a file of its own, never in `index.html`.

## How a castle is made

`python -m pip install bpy numpy pillow` in its own environment. The pieces are in `tools/campaign-art/house_kit.py` (it builds on `cliff_kit.py`), and the pieces for small castles (fence, hut, tent, loft, wheel, wrestling ring, posts for low walls) in `house_small.py`. The first 23 castles are in `house_castles.py` (level 6) and `house_rise.py` (levels 1 to 5; Crowfield's lower levels are in `house_small.py` and `house_castles.py`). Later ones have a file each, `house-castles/<name>.py`, with

- `NAME='Redcliff'`
- `GATE=(0,9.5)`: where the street meets the gate at full size, in units to the right and to the front
- `GATES=((0,5),(0,6.5),(0,8))`: the same for levels 1, 2 and 3, on one line
- `castle(size)`: the castle in its sizes 1, 2 and 3, which become levels 4, 5 and 6
- `small(level)`: levels 1, 2 and 3

1. `python house_castles.py metalhold /tmp/r/metalhold-6 6 0 20 20 > /tmp/r/metalhold-6.log` draws level 6 in summer; `... /tmp/r/metalhold-6-snow 6 1 20 20 > /tmp/r/metalhold-6-snow.log` the same in snow. It writes the picture and `-roof.png` (what takes the owner's color); the packer needs the `.log`. Use 10 pixels and 6 samples for a quick look.
2. `python pack_house_castles.py /tmp/r Metalhold` packs all twelve pictures and rewrites the list `assets/campaign3d/house-castles-art.js`. It says if a picture is too big.
3. `assets/campaign3d/house-castles.js` puts it on the map: street, shadow, name, flag, taps, and which size of picture each zoom uses. A castle that isn't in the list keeps ChatGPT's castle from before.

# The buildings round every castle, in the style of its house

Mark, Dec 28, about the 15 new castles: "Those are all magnificent. Should we make upgrades to the buildings around them?"

Kept by Claude. **Nothing here is approved for main.** Mark sees Metalhold's first. The other houses wait for his word on it, and going into main waits for his own yes.

## What stands round a castle

| Building | In the game | What tells it apart, in every house |
|---|---|---|
| Barracks | trains infantry, levels 1 to 6 | a drill yard with straw fighters, weapon racks, a big shield over crossed swords |
| Armory | troop strength and gear, levels 1 to 6 | open forge mouths full of fire, tall smoking stacks, an anvil |
| Stables | trains cavalry, levels 1 to 6 | horses in a paddock, stalls, hay |
| Mage tower | trains mages, levels 1 to 6 | a slim tower with a great blue crystal, blue windows |
| Market | tax income, one stall a level, three at most | a striped canopy over fruit, bread and cheese, or cloth and arms |

Until now they looked the same in every season, and one house's differed from another's mostly in stone and roof. Work under way and sieges don't change them, and that stays so. Farms, signal fires, specialties and docks belong to the province, not to the castle, and stay as they are.

## The rules

1. The castle stays the main thing. A building's roof stays below the castle's inner walls: about 16 castle units at level 6, the mage tower about 19.
2. Each kind can be told apart at a glance from its own mark in the table above, in every house and at every level.
3. A building is in the style of the house that built the castle, like the castle itself. When the castle changes hands, its roofs, banners and canopies take the new owner's color (`roof` and `cloth`).
4. Every level shows: more and richer things, not only a bigger house.
5. Winter: each has a snow picture, used in winter and where the snow never melts. Metalhold is such a place.
6. No house is another one in a new color. Shapes, walls, roofs, yards and stacks differ.
7. Nothing copied from a known film, game or real building. No modelled trees. Campaign screens say "troops".

## Limits

- Ground, to each side and to front and back of the middle: barracks 5.6 by 6.0, armory 6.2 by 4.8, stables 6.0 by 4.7, mage tower 3.7 by 2.95, market 3.1 by 2.5. The front is -y.
- Pictures: 16 pixels a unit. One small file for each building, level and season, so only the one on show is opened: `castle-campaign-hall-<house>-<building>-<level>` and `_snow` after it; the market has one for its three stalls.
- The map keeps to `assets/campaign3d/map-memory.js`, and "memory: zooming in and out keeps to its budget" must pass together with the new castles.
- Code is in `assets/campaign3d/house-halls.js`. A house without its sheets keeps the older buildings, so houses can go in one at a time.

## How each house builds

| House | Barracks | Armory | Stables | Mage tower |
|---|---|---|---|---|
| Metal | walled yard, corner towers, stone bears | great square furnace, trip hammer | iron fence, gold horse vane, iron war horse | iron-strapped tower, crystal in iron claws |
| Crimson | round tilt yard with lances and tents | round forge under a tall red cone | ring stable round a riding circle | slim red spire, crystal under an open crown |
| Raven | narrow hall with folded-wing roofs, raven perches | tall black gables, stacks like chimneys in fog | long narrow stalls, black horses | leaning tower, crystal in a cage of feathers |
| Frost | stepped gables, a wall of round shields | pale hall, blue-white fire, icicles | long low hall, shaggy white horses | white tower with an ice crown |
| Thorn | timber lofts, archery butts | forge under an old roof, antlers, charcoal heaps | open timber barn behind hedges | tower of galleries with ivy, crystal in branches |
| Sun | arcaded court, sun disc | domed forge, mirrors of bronze | arcaded stalls round a pool | domed tower, crystal in a sun |
| Dragon | curved ridge with spines, teeth at the gate | forge in a dragon's mouth | ribbed roof, horned gate | tower with claws round a burning crystal |
| Moon | round white court, crescents | white dome with a round fire | half-ring stable by still water | tall white tower, crystal in a crescent |
| Wolf | log longhouse, stockade, fire pit | smithy under a turf-high roof | longhouse with horse-head gables | log tower with a round roof and runes |
| Crown | court with a colonnade and gold lions | palace forge with twin stacks | royal mews with a clock turret | tower under a gold crown |
| Stone | thick round hall, sloping foot | domed kiln forge | round stone barn | squat ringed tower |
| Char | black hall, blades on the roof | the biggest fire of all, melted iron in channels | black stalls, red light | black blade tower, crystal over embers |
| Ashborne | blank wall, hidden yard, flying arches | closed forge, thin line of fire | cloister stalls | thin tower with high arches |
| Vein | slate hall, copper ribs, a mine cart rail | ore crusher and copper stack | pit-pony barn with a hoist | copper dome on a crystal vein |
| Shade | sunk fighting ring, bronze straps | flat-topped forge, bronze shields | low heavy barn | blunt square tower, bronze fist holding the crystal |

## How a building is made

`python -m pip install bpy numpy pillow` in its own environment. The pieces are in `tools/campaign-art/hall_kit.py`, on top of the castles' `house_kit.py`; the buildings are in `house_halls.py`. `python house_halls.py metal barracks 6 /tmp/x` writes the picture and `-roof.png`, the parts in the owner's color. `pack_halls.py` cuts the pictures into a sheet; `refresh-civic-art.mjs` lists it for the game.

# Castles built into the mountain

Mark, Dec 27: "I also told chat it would be cool to have some castles built INTO the mountain." Dec 28, about Bluecross: "I want that castle to be visually awesome. It's a super cool part of the game." He picked the **Gate of the mountain** for Bluecross. It sets the style for the others.

Kept by the landscape thread (Claude). Nothing goes into main without Mark's word, and each castle is shown to him in pictures first.

## The style

- A castle carved into its cliff and climbing it, never a normal castle standing beside a rock. Castle and mountain are one piece (Mark, Dec 28: "I feel like the castles and the mountains should be one piece"): the only rock is the map's own.
- One big idea you can name from far away (a glowing gate, a waterfall, a black wall across a pass). It has to read on an iPhone at 300% zoom.
- Pale warm stone, tall towers with flared roofs, lit windows, real light from the upper left, no rock of its own.
- Roofs, banners and shields carry the owner's color. Snow never does.
- Six looks, one for each castle level. Mark, Dec 29: "I need the lower level castles to look a lot less working their way up to those grand castles." Level 1 is a few thatched homes behind a fence, 2 a low wall and a hall, 3 a small castle, 4 a solid one, 5 nearly there, and only 6 is grand. A lower level shows no small copy of the big piece ("The climb" in HOUSE_CASTLES.md): Pearlstrand has no light before level 3, and Marshgate's great hall is a building site at 4. All eight castles have them (`cliff_castle.py` and `cliff-castles/`, third argument is the level).
- Memory: keep to `HM_MEMORY` in `assets/campaign3d/map-memory.js`. An open picture costs width x height x 4 bytes.
- No modelled trees: every tree on the map is one of ChatGPT's (`reliefTree`), Mark, Dec 28.
- Nothing copied from a known film, game or real castle.

## The castles

| Seat | House at the start | The big idea | Who models it |
|---|---|---|---|
| Bluecross | free | **Gate of the mountain:** a glowing gate between two stone guardians, the keep on the summit. Built as v0.138.0. | Claude |
| Hearthwick | free | **Waterfall castle:** two castles on twin crags joined by a bridge, a waterfall between them. Built as v0.141.0 (design B). | Claude |
| Marrowkeep | house 13 | **Climbing citadel:** walled courts winding up the cliff to a tall keep. Built as v0.141.0 (design A). | Claude |
| Pearlstrand | free, snow | **Beacon of the south:** sea cliff wards around one huge lighthouse tower. Built as v0.141.0 (design D). | Claude |
| Stormcairn | free | **Needle towers:** slim towers on separate rock needles, joined by high bridges. Fitted for v0.145.0. | ChatGPT, levels by Claude |
| Obsidian Pass | house 11 | **The black wall:** a great dark wall and gate closing the pass between two cliffs. Fitted for v0.145.0. | ChatGPT, levels by Claude |
| Flintspire | free, snow | **One spire:** a whole castle carved out of a single giant rock tooth, windows all the way up. Fitted for v0.145.0. | ChatGPT, levels by Claude |
| Marshgate | house 7 | **The crescent:** halls and towers in a half circle cut into the cliff, around a deep court with a lake, a gate on its shore and a causeway to the great hall. Fitted for v0.145.0. | ChatGPT, levels and hall by Claude |

Kingsrest and Windmere are mountain provinces too, but no mountain stands behind their castles, so they keep the castles they have.

Claude also keeps the kit, fits every castle to the map (ground, roads, halls, taps, labels), and reviews and tests all of them.

## How a castle is made

1. `python -m pip install bpy numpy pillow` in its own environment (Blender 5 as a Python package).
2. Model it with the pieces in `tools/campaign-art/cliff_kit.py`: towers, walls, halls, keeps, gatehouses, bridges, stairs. New pieces are welcome in the castle's own file.
3. The rock is a height function `f(x, y)`, the same at every stage, with a terrace under every court (see `cliff_castle.py`). In the picture it only hides what stands behind it and takes the castle's shadow. In the game the map's own mountain is raised in that shape, so rock, light and snow run on into the ridge without a seam. So no wall, stair or tower may hang in the air where `f` has no rock under it, and nothing that looks like rock belongs in the castle's own meshes.
4. One file for each castle: `tools/campaign-art/cliff-castles/<seat>.py`, taking `out-prefix stage snow ppu samples` like `cliff_castle.py`. The gate stands at 0,0,0 and the cliff rises behind it. With an `out-prefix` that ends in `.json` it writes only the rock's shape (`land(f, X)`), for `HM_CRAG_ROCK`.
5. `cliff_pack.py` cuts each picture and its roof layer. Names: `assets/campaign3d/cliff-<seat>-1.webp` to `-6`, each with `-snow`, and each with `-roof`. The packer also writes a small pair (`-far`, `-far-roof`) for the zoomed-out map.
6. Size: at most 850 x 1200 pixels a picture and 1.6 MB for all of a castle's files. Bluecross stays the largest.
7. Send the line for `HM_CRAG.seats` in `landscape.js` with the pull request: pic, w, h, ox, oy, ppu, size, gate, flag, top, wide and roof (the packer prints the roof's corner).

ChatGPT's pull requests hold only the castle's own file, its pictures and its rock's `.json`, with a contact sheet of the three stages in summer and winter. They don't change `landscape.js`, `index.html` or the tests, so they never collide with the map work.

## Order

Claude: Hearthwick, Marrowkeep, Pearlstrand. ChatGPT: Stormcairn, Obsidian Pass, Flintspire, Marshgate. Mark sees pictures of each castle on the map before it goes into main.

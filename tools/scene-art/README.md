# Scene art: rooms and places drawn from the game's own lords, castles and crests

These scripts draw the big still pictures behind the scene screens (the throne room first). They run in a Python with Blender's `bpy`
(5.x from pip), `numpy`, `pillow` and `scikit-image`. Nothing here runs in the game.

| File | What it does |
| --- | --- |
| `scene_kit.py` | The shared kit: house colors, stone, wood, cloth, banners, crests, fires, lights and `shoot()`. It builds on `tools/campaign-art/house_kit.py`, so rooms match the castles. |
| `beasts.py` | Carved bear, lion, rook and iron fist, as heads for a throne or statues beside it. |
| `pose-figures.mjs` | Stands the game's own lords and people in a pose and writes them as plain `.glb` files Blender can read. |
| `throne_room.py <house> <level> <out.png>` | One empty throne room, and a `.json` with where each tap goes. |
| `throne_lords.py <house> <folder>` | The four lords for that hall, each on a clear ground, seen by the same camera. |
| `pack_throne.py <work folder> [house ...]` | Packs both into `assets/scenes/` and writes the places into `throne-room.js`. |
| `choose_house.py <house> <out.png>` | A house's lords before their own castle. |

Set `SCENE_WORK` to a work folder. It needs `crests/<house>-s.png` (the house crests), `map.png` (the campaign map, for the war table) and `figures/` from `pose-figures.mjs`.

## Rules for a scene screen

- The scene is an extra place, opened by one new button on a screen that already works and stays as it is. Its buttons press that screen's own buttons, so the two never disagree, and leaving it leads back there.
- People are pictures of their own, so somebody who is captured or healing is simply not there.
- One picture is about 2,000 by 1,200 pixels and under 420 KB. It opens with the screen and is let go when the screen closes.
- Every tap is at least 44 by 44 pixels on a 390-pixel screen.
- If the picture does not load, the scene closes and the plain screen shows.

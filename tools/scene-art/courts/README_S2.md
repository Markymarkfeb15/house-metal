# S2: Six further native rival portrait courts

Native 1080 × 1900 art uses the accepted S1 camera, real seating and the game's actual lord poses. Each court has three visibly growing tiers and independently removable lord layers. Original nine court/hall definitions and gameplay controls remain unchanged.

| House | Court concept |
| --- | --- |
| Crimson | Tournament lists, gold lance pillars and a rearing iron charger's saddle throne |
| Raven | Open night tower, perches, flying flocks, carved corvids and feather throne |
| Thorn | Living bark vault, irregular interwoven roots, moss, leaves and flowers |
| Sun | Angled polished mirrors and focused sunlight on a gold sun-ray throne |
| Dragon | Ancient fossil rib vault, horned open-jawed dragon skull throne |
| Moon | White marble ring colonnade, luminous moon and real reflective water with authentic actor reflections |

Use the exact same canonical crest and pose export process as S1. New houses have IDs 1, 2, 4, 5, 6 and 7; see `s2_rooms.py` for exact figure names. Render four independent poses for each house (`blender -b -t 7 --python tools/scene-art/courts/s2_rooms.py -- <id> lords "$SCENE_WORK/out" 24`), then three native room tiers (`... -- <id> <1|2|3> "$SCENE_WORK/out/court-<id>-<tier>.png" 20`). Use `SCENE_NO_OIDN=1` for Blender without OIDN; packer applies small sample-noise removal.

`python tools/scene-art/courts/pack_courts_s2.py "$SCENE_WORK/out"` packs only S2 images and merges native court metadata (each picture below 180 KB). Reused hall crops and S1 native art remain unchanged. Moon's reflected layers reuse the authentic current pose and disappear when its subject is captured, healing or absent; no new commands or identities.

`ONLY='rival courts,throne room,visuals: the sea stays blue when a phone empties kept pictures' node tests/check.mjs` runs actual new campaign tests (not user saves). Four viewport sizes, all 14 living rival houses, all native tiers and town levels, original full saved-action comparisons and mobility/image-release tests remain, plus six new court trade parity tests. Generate per-house proof sheets using `python tools/scene-art/courts/proof_portrait_s2.py`.

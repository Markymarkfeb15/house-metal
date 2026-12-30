# H2: actual construction stages, revised Dec 30

Approved level 6 remains byte-identical in both seasons, both resolutions and owner masks. The two L6 far atlases and their masks are also preserved, along with original L6 metadata. This is a lower-level rebuild only.

| Castle | 1: Homestead | 2: Strong house | 3: Foundation | 4: Unfinished work | 5: Nearly complete |
|---|---|---|---|---|---|
| Oldmill | Small timber cottage, straw barn, natural stream and stepping stones | Farmhouse, elevated grain loft, plank channel and cart | Timber keep, stone race and low axle plinth, shaft and loose spokes | Bare wheel rim and spokes, exposed stilted hall trusses, scaffold and crane | Full working wheel and one roofed mill hall; no mill tower or corner towers |
| Briar Glen | Round hut, shed, saw bench and logs | Round hut alongside longhouse; felled log on sled | Square blockhouse, low first ring of timber staves | Open ragged trunk at roughly half height, props/ladders/crane and blockhouse; no spiral or lamps | Three-quarter-height trunk with one spiral and low lamps; simple side lodging |
| Brackenfield | Honey-stone farm, shady porch, straw shed and beehives | Offset villa and court, arcade and well | Single domed keep and first half pavement ring, three plain markers | Flat hall and bare timber blade ribs; ungilded hour markers | Plain stone blade with gilded edge, one dome; second dome unfinished |
| Glenwatch | Roof terrace house, outside stair, straw shed and goat pen | Broad low hall, one small dome and awning | High single dome tower, plain gate and low foot of second tower | One roofed tower and one open tower; arch halves, open keystone gap and timber falsework | Completed arch holds one plain bronze disc, no rays/fire/third tower |

The final native packed WebP summer silhouettes, measured by the original `python tools/campaign-art/level_outline.py oldmill briar-glen brackenfield glenwatch`:

| Castle | Overlap with L6 (1–5) | Overlap with preceding level (2–6) |
|---|---|---|
| Oldmill | 58, 71, 67, 71, 84 | 77, 80, 85, 82, 84 |
| Briar Glen | 51, 45, 62, 62, 71 | 74, 64, 82, 79, 71 |
| Brackenfield | 55, 60, 70, 64, 83 | 74, 77, 84, 76, 83 |
| Glenwatch | 52, 62, 69, 62, 70 | 78, 83, 78, 80, 70 |

All limits passed. `summer.webp` and `winter.webp` show both seasons in the native campaign owner tint at a constant scale; `silhouettes.webp` uses exact 165px same-width, bottom-aligned masks and prints the stock measurement. `map-proof.webp` is actual game output at 600%.

Repository native Blender geometry, materials, lighting, camera and color mask are unchanged. The system Blender 4.3.2 build did not expose OpenImageDenoise; for the forty replacement native images the local render used Cycles at 20 pixels/unit and 64 samples with denoising disabled, then the existing WebP packer. No approved level-6 art was rendered or overwritten. `pack_h2_revisions.py` repacks only levels 1–5 and preserves level 6 explicitly.

## Verified final game tests

- Original memory zoom test: PASS, 97/196/262/250/231/268/232 MB after rounds, page peak 233 MB.
- Original castle originality test: PASS, 31 castles and 372 pictures, 19.9 MB in all, max 3.2 MB opened per picture.
- Original castle-on-map test: PASS, all 31 castles in six levels and both seasons, two owner colors, three zooms, taps/names/streets/lord placements.
- 24 actual native map proof screenshots, each six levels at the same 600% camera and owner for the four seats: PASS.
- Native game tests totaled 85 seconds; map-proof captures 63 seconds. Physical Safari not tested.

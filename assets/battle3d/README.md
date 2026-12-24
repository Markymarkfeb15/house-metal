# Battle 3D source models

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

## Verification

Actual Three.js GLTFLoader + MeshoptDecoder in Chromium rendered all six, each with three exclusive armor tiers, two different house tints, Idle and Walk; no page errors. Native clip sole contacts were sampled on each model with millimetre-scale ground clearance (approx. 2–5 mm; no ground-plane compensation at render time). Crown-to-sole heights are 1.75–1.81 m. The scene triangle count above includes all tiers and repeated mesh instances; inactive alternatives are not drawn at runtime. No physical iPhone benchmark; attack, hit and death moves, baked sheets and game integration are separate tickets.

![Front, side, rear and approximate 64-pixel scale](previews/ticket-02-lineup.webp)

![Three armor tiers and two house tints](previews/ticket-02-tiers.webp)

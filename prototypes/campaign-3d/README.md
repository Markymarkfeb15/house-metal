# Campaign 3D renderer study — draft, not production

Mark rejected both the existing low-poly canvas figurines and the high-detail static cutout experiment. The target is the feel of a Shogun 2 campaign: real-world proportions, articulated movement, a shared pitched camera, grounded feet, directional cast shadows on uneven terrain and readable heraldry, not a sprite floating above a flat map.

This isolated experiment leaves the production `index.html` and saves untouched. No version change. The two custom meshes are **technical placeholders**, not approved final Mark/Vorrak art. The optional realistic examples are CC0 reference meshes, not character likenesses or proposed replacements. They prove the runtime can load more detailed skinned assets and retarget shared animation clips.

## Run locally
```
npm install
npm run build
python3 -m http.server 8000
```
Open localhost:8000. Rotate/zoom the camera, pause walking (idle motion remains) and inspect the figures. Optional: `npm run references` downloads the public-domain test models listed below; the Realistic references button enables them.

`npx playwright install chromium` then `npm run check` (or set CHROME_PATH). The test exercises a 430×900 canvas, two different 3D poses and exports the custom mesh as glTF with Idle and Walk clips; if optional reference models exist, tests shared skeletons/retargeted animations too. This does not verify actual iPhone frame rate or quality of final assets.

## Production gate before putting this in the game
1. Agree on actual terrain projection, textured relief, lighting direction and shadow distance against a normal-zoom iPhone shot. Test the scene with genuinely modeled, textured mesh characters and shared scene lighting.
2. Author individual approved rigged and textured GLBs (PBR color, normals, roughness); preserve faces, house colors, weapons, creature proportions and named identities. Use appropriate rigs for dwarf, giant, werewolf, gargoyle, and other unique forms. The first two custom rigs here are NOT final art; do not convert the whole roster to these placeholders.
3. Integrate a real campaign scene layer using existing province positions, roads, castle/map identity, selection, drag, zoom and movement. Retain fallback for WebGL failure, respect reduced motion and visibility/fog; no save format change. Banners must never hide faces; shadows must agree with scenery. Keep tactical combat unchanged.
4. Test actual iPhone at normal and max zoom, old campaigns, 60-season simulation, map interactions, memory, loading, and 30fps target with actual crowd/LOD. Only then replace the production figurines. Coordinate with Claude before touching campaign map code.

## References (CC0, downloaded only on request)
- [Medieval guard captain](https://vibeassets.io/a/9h7odik5fl) — CC0, 24-joint skinned mesh.
- [Realistic Gothic plate knight](https://vibeassets.io/a/lvj49vzlzd) — CC0, 24-joint skinned mesh.
- [Rig-compatible walk clip](https://vibeassets.io/a/zpepqtthci) — CC0, only the Walk quaternion tracks used. No released character art or models are derived from Shogun 2.
- Three.js MIT license, installed by npm. No downloaded binaries or runtime bundle are checked into the game repo.

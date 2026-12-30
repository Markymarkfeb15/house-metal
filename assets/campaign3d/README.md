# Detailed, animated campaign lords

This implementation replaces the campaign figurine rendering of all 60 named
starting lords across the 15 canonical houses at every zoom. From 350% up they are the live models; further out,
and wherever a live model is not ready, they are small pictures of the same models (see below). The world map, flags, select/drag
hit regions, fog of war, pathfinding, saves, other lords, and tactical battles
still belong to the existing game. Unavailable WebGL uses the small
pictures too; the Map Settings **3D lords off** control restores the old
figures at all zoom levels. The preference is separate from campaign saves.

Each GLB has its own fully skinned body, gear, Idle and Walk clips, character
materials and House Metal details. The existing map march and free-lord travel
positions drive real skeletal animation, with foot-ground correction. A single
lazy WebGL renderer provides local map lighting and cast shadows, then composites
at the existing ground anchor. It caches small renders and loads visible
figures sequentially. Canonical house ID and full lord name identify each asset. Idle animation is throttled at close zoom and stops under
load, in battles, in a hidden tab, or with reduced motion enabled. The existing
canvas remains the interaction surface; no second canvas captures taps.

Approved proportions: Mark 2.23m overall including horns, 2.026m crown-to-sole;
Braxton 1.721m (approximately one foot shorter than Mark's crown), Hannah 1.86m,
Reuben 1.56m (dwarf). The models are adapted from CC0 reference assets with
original character-specific armor, facial sculpts, materials, and geometry.
References: [Vibe Assets character](https://vibeassets.io/a/9h7odik5fl),
[Vibe Assets rig](https://vibeassets.io/a/zpepqtthci), and CC0 mint.gg
Elf Mage / Realistic Young Woman references. No source photographs are shipped.

Small pictures (v0.124.2): `tools/battle-art/map-lords.mjs` renders each lord with this same renderer and packs
`map-lords.webp` (standing, identical to the live model), `map-lords-far.webp` (crisper, thin dark edge, for the
zoomed-out map) and `map-lords-walk.webp` (four steps left, four right). They replace the old figures below 350%,
while a model loads, and for lords beyond the six live models. No model is loaded below 350%. Run the script again
after any change to a lord's GLB, the manifest or the renderer's camera and light.

The mobile GLBs retain Meshopt compression, textures and native animations.
The original four Metal and four Char assets are unchanged; the other 52
entries complete the named starting roster.
The small manifest.js is separate from the lazy WebGL bundle. Add a row only
with its real verified GLB, keyed canonical house ID + exact full name; new
assets live under models/<house>/<lord>.glb, and Metal's four paths are unchanged.
Use height (full rest bounding-box meters, including gear) or the verified
source-to-mobile scaleFactor. Actual named 3D player and rival lords receive the
same close-zoom meter-to-map scale; rival hit envelopes grow with their actual
model, while legacy figures, flags, labels and officers retain their old scale. Bump the manifest query version for new rows.

A viewport admits at most six unique models. Global LRU bounds are six models
and 48 MiB of estimated GPU geometry/decoded textures, plus 48 stamped canvases
and 8 MiB of pixels. Textures are taken in at 512 pixels at most (a lord is lit at
384), one at a time, and the decoded pictures are dropped once they are on the GPU.
Lords nobody has seen for 9 seconds (HM_MEMORY.lordRest) are let go, all of them in a
battle, and a new lord waits until the map around him is painted. Only one additional load may be in flight. Pans replace the
queue, obsolete completed loads are disposed, and crowded views keep the small
pictures instead of thrashing. Eviction disposes geometry, material, texture,
skeleton, ImageBitmap and frame resources; 3D-off releases residents and queued
loads. Estimates are not process RSS or a physical iPhone benchmark. Three.js (MIT) and meshoptimizer (MIT) are bundled locally
with their licenses; no CDN, paid service, or runtime build dependency.

To rebuild the renderer from its source (in a temporary build directory or
with no-save dev dependencies):
```sh
npm install --no-save three@0.188.0 esbuild@0.28.2
npx esbuild assets/campaign3d/renderer.source.js --bundle --format=esm --minify --legal-comments=inline --outfile=assets/campaign3d/renderer.js
```

Safety checks: `ONLY='campaign 3D canonical manifest,campaign 3D Metal and Char lazy residency,animated campaign House Metal lords' npm run check`.
The check uses the actual game entry point and verifies loading, grounded
animation, all four appearances, retained hit markers, and the fallback switch
without mutating the campaign state. Physical iPhone performance remains a
release-review gate; desktop Chromium at a phone-sized viewport is not a
physical-device benchmark.

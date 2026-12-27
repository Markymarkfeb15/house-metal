# Individual campaign castle sites

This is campaign-only art for the 54 established geographic castle sites, not tactical geometry or a new game rule. Every source model has three cumulative Stage1/2/3 native meshes with unique architecture, exact original house materials (plus four natural slate facets where relevant), decorative heraldry and measured real entrance coordinates. Capital stage II and regular stage I are selected by the existing gameplay visual stage formula; stage III represents the existing highest castle tier. Capture retains the place's native model and uses the existing owner tint. Original generic 82 castle variants and tactical keeps remain untouched for the existing fallback and other uses.

The 54-site design guide in `site-castle-designs.json` specifies actual house, terrain, campus orientation, safe footprint and individual architectural concept. Generate the original structural source with Python + NumPy:

```sh
python tools/campaign-art/make-site-castles.py
node tools/battle-art/still.mjs castle-campaign-site-
python tools/campaign-art/make-site-castle-overview.py
```

The bake uses the existing Three.js/esbuild/Playwright native art tools, an available Chromium browser (set CHROME_PATH if required), and 13 pixels per native world unit. Its source recipe registers only the three native stages. The measured exact source geometry, projected hull, original material provenance, stage gate and model SHA256 are written to `site-castle-structures.json`. No stretched or tapered prototype sheet is shipped. At fit zoom the 162 exact native stages are downsampled to a single compact 4ppm atlas (one color/mask pair), keeping the identical resized silhouette and owner tint. Local zoom at 270% reuses each full original 13ppm native sheet. The fit atlas avoids requesting dozens of full-resolution site sources on first opening.

Existing district roles remain fixed geographic anchors and native scale ×1.5. Some stable roof/courtyard configurations are long-side or rooftop variants, with real six-tier geometry in the native special civic source and baked pictures. Shared walled walks use actual native gate positions and draw only for completed roles. The original defensive tower and optional secondary castle behavior stay separate.

`attach-site-castles.mjs` attaches the measured art identity and stage gates to the actual existing fixed site plan. It retains the larger conservative castle reservation and optionally accepts a recorded, error-free native all-owner sweep from the real rendered geometry to replace only decorative role/street reservations. The final road arrival points are small real-geometry corrections within the castle's safe core, independently validated against every native role and route. After art/geometry changes refresh the existing content-addressed art fingerprint with `node tools/campaign-art/refresh-civic-art.mjs`. The optional native maintenance commands (same browser tooling as `npm run check`) are:
```sh
node tools/campaign-art/attach-site-castles.mjs tools/campaign-art/site-castle-structures.json
node tools/campaign-art/refresh-civic-art.mjs
READABILITY_PROOF=/tmp/site-sweep node tests/campus-final-plan-sweep.mjs
node tools/campaign-art/attach-site-castles.mjs tools/campaign-art/site-castle-structures.json /tmp/site-sweep-sweep.json
node tools/campaign-art/refresh-civic-art.mjs
READABILITY_PROOF=/tmp/site-road-origins.json node tests/campus-road-origin-plan.mjs
node tools/campaign-art/attach-site-castles.mjs tools/campaign-art/site-castle-structures.json /tmp/site-sweep-sweep.json /tmp/site-road-origins.json
node tools/campaign-art/refresh-civic-art.mjs
```
Both measurement commands use an actual fresh local game in a separate browser context. Re-run the normal strict native checks after regenerating; no maintenance sweep substitutes for the normal route, capture and gameplay guards.

The normal browser checks verify native unique silhouette/owner tint/stages, grounded land and water clearance, every site/owner/tier/zoom, built-role combinations, actual route reflow, capture, tap behavior, territorial tower, actual paid construction and exact current-season cached overview. The model and atlas source/native decoder caches remain bounded; the static overview cache remains disposable and separate from saves.

### New-art road/scenery reference with released Speed2

The connected civic streets, 33 small decorative road-origin adjustments and larger surrounding map art intentionally change the old road/scenery geometry fingerprints, while canonical province/turn routes and gameplay remain unchanged. The historical `tests/fixtures/speed02-v1259-road-hashes.json` remains untouched. The separate `speed02-campus-art-road-hashes.json` was measured with the **original pre-speed native algorithms**, same new art/terrain/reservation data, fresh campaign and all six original recorded save fixtures. Reference source/tree, geometry data and test harness content hashes are recorded in that fixture. The released optimized implementation was then checked independently against all 21 output hashes; all matched byte-for-byte, with the original polygon-edge (<12%) and distance-work (<50%) limits unchanged (worst observed 4.994% and 26.289%). The existing Speed4 fixture also matched all 72 complete per-season save hashes unchanged.

### Castle-local civic motif rollout (v0.126.4)

All 54 established castles retain their unique geographic native structural source. Their four civic roles use the original six tier progressions, at the exact approved ×1.275 exterior scale (15% smaller than the earlier ×1.5 prototype). The site recipe, house material source, seven shared neutral architecture families and selected specialty form are explicit in `civic-site-motif-assignments.json`; `attach-site-motif.py` creates only local/shared native art references and copies validated independent role atlases/models, without altering existing role anchors or gameplay. Twenty-four native donor sets, 36 local atlases/1,440 baked native views and 110 required new native role source models cover every site without redundant per-site binary copies. The native still registry is generated; the default castle source LRU remains bounded at 36 MB, and fit-view avoids requesting full civic atlases. The local original architecture remains on capture while owner masks tint heraldry. `site-motif-sources/` contains portable exact native family recipes, including the initial approved prototypes. Use the native all-site assignment/owner/fallback, independent geometry/visibility/touch, true capture and speed/startup checks before publishing.

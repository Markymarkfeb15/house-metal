# Geographic civic motif geometry: six families and Charhold
Reusable native House Metal civic building source. Uses original role geometry,
palette and measured bounds already present in the game. No paid tools,
external textures or gameplay effects. Creates isolated scratch directories;
no original game asset is overwritten.

Requirements: Python 3, Node, Three.js and meshoptimizer 0.22.0, plus native
baker dependencies (esbuild, Playwright, Chromium). From the repo root:

    REPO="$PWD"
    SRC="$REPO/tools/campaign-art/site-motif-sources/geographic-families"
    OUT="/tmp/house-metal-civic-families"
    DEPS="/absolute/path/to/node_modules"
    python "$SRC/prepare.py" --repo "$REPO" --out "$OUT" --node-modules "$DEPS"

Optional positional arguments select one or more family names. The script
generates recipes and palette scripts from shared templates, copies current
native baker/checker source, canonical castle palette GLB and exact prior
bounds. Each independent family lives in "$OUT/civic-family-FAMILY".

| Family | Original style | Sites | Special forms |
|---|---|---|---|
| free-rock | free | Oldmill, Copperhill, Mistvale, Bluecross, Stormcairn, Pearlstrand | both |
| free-timber | free | Oakford, Westmere, Barleydale | both |
| free-ceremonial | free | Brackenfield, Wildmere, Amberbank, Amber Downs | both |
| moon-elderwood | moon | Elderwood | none |
| moon-marshgate | moon | Marshgate | none |
| crown-crowfield | crown | Crowfield | none |
| free-charred | free | Charhold | both |

Generate a prepared isolated family:

    cd "$OUT/civic-family-free-rock"  # change family
    node tools/campaign-art/make-civic-halls.mjs
    python tools/campaign-art/color-civic-halls.py
    # For all three free families only:
    node tools/campaign-art/make-civic-special.mjs
    python tools/campaign-art/color-civic-special.py
    MESHOPT_PACKAGE="$DEPS/meshoptimizer/index.module.js" node tools/campaign-art/compress-civic-halls.mjs assets/battle3d/models/scenery assets/battle3d/models/scenery
    node tools/battle-art/check-model.mjs assets/battle3d/models/scenery/civic-hall-*.glb
    TOOLS_PATH="$DEPS" PLAYWRIGHT_PATH="/absolute/path/to/playwright" CHROME_PATH="/absolute/path/to/chromium" LANES=1 node tools/battle-art/still.mjs castle-campaign-civic-halls-free castle-campaign-civic-special-free

For Moon and Crown, use their house suffix and omit special generation/filter.
The existing native 24 ppm baker controls both views, six tiers, tints and
camera. Generated hall/special bounds JSON is actual per-tier native geometry;
tier VI extents remain exact. Isolated still index is not the master registry.

Charhold: after free-timber is fully generated and validated:

    python "$SRC/charhold-palette.py" --repo "$REPO" --out "$OUT"

This applies actual Charhold canonical Recess material to the compressed timber
roof materials, verifying the mesh binary stays exact. Prepare the Charhold
isolated tools, node_modules symlink and measured bounds by copying from
free-timber. Copy native Charhold castle GLB for palette reference if desired.
Re-bake the two free family atlas filters as above. Charhold is distinct.

Install validated native files under site/family IDs selected by the integration
planner. Retain canonical donor art, exact per-tier geometry and owner masks.
Rebuild production still registry and civic fingerprints; run the native map
geometry, routes, visibility, touch and ownership tests before release.

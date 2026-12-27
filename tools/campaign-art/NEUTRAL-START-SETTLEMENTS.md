# Neutral starting settlements
All 38 established neutral castles have distinct native Stage I enclosures,
service homes and weathered soil courtyards. The first-stage entrance is placed
at the existing future stone gateway position. Original mature architecture
is retained exactly: selected grounded annex/gateway groups move to the earlier
stage, while subsequent visible stone walls, gatehouses and keeps continue to
grow. New small houses are fitted to actual free space in the existing native
site outline; no new geography, routes, economy or defenses are added.
Compact Redcliff has low native corner yards within its prior convex reserve
and an earlier short guard tower completely enclosed by its final donjon.

Source: neutral-start-settlements.py, imported by make-site-castles.py. It
wraps only neutral geometry groups, uses each already-authored site layout,
and measures deterministic seeded old free variant alpha at the native 13ppm.
It does not change any royal/southern/northern recipe code, only neutral rows.

From game repo root, using existing native donor models/images, Python,
NumPy/Pillow, Node and meshoptimizer 0.22.0:

    python tools/campaign-art/generate-neutral-stage1.py
    MESHOPT_PACKAGE="/absolute/path/to/meshoptimizer/index.module.js" node tools/campaign-art/compress-neutral-castles.mjs assets/battle3d/models/castles assets/battle3d/models/castles > /tmp/neutral-compression.json
    python tools/campaign-art/finalize-neutral-stage1.py /tmp/neutral-compression.json
    node tools/battle-art/check-model.mjs assets/battle3d/models/castles/castle-campaign-site-*-free.glb

Native bake uses existing 13ppm stage picture recipe, no changed art camera:

    TOOLS_PATH="/absolute/path/to/node_modules" PLAYWRIGHT_PATH="/absolute/path/to/playwright" CHROME_PATH="/absolute/path/to/chromium" LANES=2 node tools/battle-art/still.mjs castle-campaign-site-

For isolated build from a source folder containing only these 38 neutral
models, the above filter renders 114 pictures. After baking, run the exact native coverage and complete-building check:

    python tools/campaign-art/check-neutral-stage1.py --write --report /tmp/neutral-coverage.json

Rebuild merged regular still
registry, compact overview atlas and civic content fingerprints afterward.
The lossless compression script compares each decoded accessor byte stream
against its original, with no quantization or simplification. Original
neutral mature triangle positions, normals/materials and developed native
projected/ground/overhead hulls have been independently verified unchanged
except for actual additional decorative geometry contained inside those
existing maximum hulls. No real device performance assertion.

# Exact initial local civic motif artwork sources
The first approved local prototypes were Stonehold (Stone pale layered
ashlar, green domes/towers), Southwatch (Wolf timber and terracotta), and
Windmere (Sun ceremonial gold arcades). This folder adds only Stone's four
exact native recipe scripts and a verified isolated preparation tool. The
Southwatch/Windmere four recipe files are already included byte-for-byte
in the sibling geographic-families source folder; do not duplicate them.

From the game repository root, prepare both isolated source directories:

    REPO="$PWD"
    SRC="$REPO/tools/campaign-art/site-motif-sources/initial-motifs"
    OUT="/tmp/house-metal-initial-motifs"
    DEPS="/absolute/path/to/node_modules"
    python "$SRC/prepare.py" --repo "$REPO" --out "$OUT" --node-modules "$DEPS"

The tool verifies every source recipe, canonical palette donor and exact
original envelope by SHA-256 against the approved prototype inputs; it
fails if any differ. For both prepared directories, run:

    cd "$OUT/civic-initial-stone"  # or civic-initial-sun-wolf
    node tools/campaign-art/make-civic-halls.mjs
    node tools/campaign-art/make-civic-special.mjs
    python tools/campaign-art/color-civic-halls.py
    python tools/campaign-art/color-civic-special.py
    python tools/campaign-art/measure-compact-civic-halls.py
    MESHOPT_PACKAGE="$DEPS/meshoptimizer/index.module.js" node tools/campaign-art/compress-civic-halls.mjs assets/battle3d/models/scenery assets/battle3d/models/scenery
    node tools/battle-art/check-model.mjs assets/battle3d/models/scenery/civic-hall-*.glb

This generates 6 distinct Stone native models (normal four and both
special forms), 4 Wolf normal models and 5 Sun models (normal four and
rooftop mage). Retain the original Sun long-stable model for the 24-image
special atlas; copy that unchanged canonical file AFTER compression and
checking the Sun-Wolf isolated artwork:

    cp "$REPO/assets/battle3d/models/scenery/civic-hall-sun-stables-long.glb" "$OUT/civic-initial-sun-wolf/assets/battle3d/models/scenery/"

Run the existing native baker (24px/m, two actual physical views, all
six exclusive tiers) in each isolated directory with your Playwright
and Chromium paths:

    TOOLS_PATH="$DEPS" PLAYWRIGHT_PATH="/absolute/path/to/playwright" CHROME_PATH="/absolute/path/to/chromium" LANES=2 node tools/battle-art/still.mjs castle-campaign-civic-halls-stone castle-campaign-civic-compact-stone castle-campaign-civic-special-stone

For Sun-Wolf, specify the filters castle-campaign-civic-halls-sun,
castle-campaign-civic-compact-sun, castle-campaign-civic-special-sun,
castle-campaign-civic-halls-wolf, and castle-campaign-civic-compact-wolf.
The source uses the exact prior native physical role envelopes and
materials. Existing canonical original source and dependencies remain
in the repo; no raw GLBs or generated masters are duplicated here.
Production install uses the already-reviewed site-specific IDs, not the
isolated index.js; rebuild registry and civic fingerprints and rerun
native map checks after installing any regenerated files.

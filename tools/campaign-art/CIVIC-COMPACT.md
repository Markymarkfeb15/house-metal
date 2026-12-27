# Native compact civic courtyards
Campaign-only layers from unchanged original 82 campaign castle models. Native
measurement reads actual normalized Three.js positions, identifies appended
decorative Stage children, verifies plinth fit and splits to four cells.
Selected weak-visibility cells are moved only to measured clear courtyard land
inside existing structural bounds, avoiding gate approaches, real structure and
other original decor. The refinement input records exact weak-cell decisions
from actual native donor visibility experiments.

Rebuild from the repo root (Three.js, esbuild, Playwright/Chromium, Python/Pillow/NumPy):
```sh
node tools/campaign-art/measure-civic-compact.mjs
cp assets/battle3d/civic-compact-layouts.json /tmp/civic-original-slot-layouts.json
node tools/battle-art/still.mjs castle-campaign-civic-
node tools/campaign-art/refine-civic-compact-cells.mjs tools/campaign-art/civic-compact-refinement-input.json
node tools/battle-art/still.mjs castle-campaign-civic-
# If screen refinement input is present, apply the second recorded old-decor visibility pass:
CIVIC_AVOID_OLD_SCREEN=1 node tools/campaign-art/refine-civic-compact-cells.mjs tools/campaign-art/civic-compact-screen-refinement-input.json
node tools/battle-art/still.mjs castle-campaign-civic-
node tools/campaign-art/check-civic-compact-cells.mjs /tmp/civic-original-slot-layouts.json
python tools/campaign-art/check-civic-compact.py assets/battle3d/still
python tools/campaign-art/assign-civic-compact.py .
python tools/campaign-art/check-civic-compact-visibility.py .
```
The native view predicate is opt-in: base hides selected ornamental mesh nodes;
old decoration layer contains actual selected-node pixels from the complete
native scene; foreground occluder is the structural depth plane clipped to the
cell screen volume. Empty transparent layers are intentional. Runtime assignment
chooses actual donor variant and stable uniform scale/facing across all ranks.
Native alpha check defaults to all intact original decor drawn on top (conservative); set CIVIC_ACTUAL_SORT=1 to match actual mixed depth ordering if needed. No change to canonical/old campaign castle geometry, tactical assets, gameplay,
walls, routes, economies, building states or saved data.

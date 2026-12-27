# Rebuilding campaign castle courtyards

Only the `castle-campaign-{start,capital,upgrade}-*.glb` models and the matching campaign still atlases are rewritten by these recipes. Do not overwrite the canonical `castle-*.glb` source or tactical `keep-*` atlases. The generators preserve original house materials and stages and add static decorative geometry; gameplay and save state remain untouched.

From the repository root, with Python 3, NumPy (2.3.5 was used), and the native still baker dependencies (Three.js 0.160.1, esbuild, Playwright with Chromium) available in TOOLS_PATH:

```sh
work="$(mktemp -d)"
python tools/campaign-art/make-level-one-castles.py
python tools/campaign-art/make-capital-castles.py "$work"
node tools/campaign-art/measure-castle-height.mjs "$work"
python tools/campaign-art/make-upgraded-castles.py "$work"
node tools/battle-art/check-model.mjs assets/battle3d/models/castles/castle-campaign-*.glb
node tools/battle-art/still.mjs castle-campaign-
ONLY='campaign castle courtyard layouts,still pictures' npm run check
```

The height-map measurement uses only existing canonical stage meshes; the upgrade generator uses it to keep ornamental buildings off the walls, other buildings, and gate approaches. The native baker registers only the visible campaign stages (1 for territorial starts, 2 for house capitals, 2 and 3 for upgraded territory castles); its registry is regenerated from actual sheets on disk.

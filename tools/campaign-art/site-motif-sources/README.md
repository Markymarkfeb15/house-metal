# Shared civic motif source

These five decorative native families preserve the original role state, six completed tiers, exact native physical envelope and original owner-mask material. They are rebuilt from the existing canonical `make-civic-halls.mjs` and `make-civic-special.mjs`, never duplicate their role geometry. `civic-hero-family.mjs` supplies palace-derived stone/roof/arch architecture. `make-site-motif-families.py` generates into a separate folder and uses the original canonical GLBs and bounding metadata from the repository; no repository or gameplay file is rewritten.

| Motif | Original house source | Additional special form | Sites |
|---|---|---|---|
| free-linear | free | stables-long | Hearthwick, Whitewater, Ashenbank, Stormhaven, Breakwater, Saltfang, Northgale |
| free-round | free | magetower-rooftop | Northpass, Willowbank, Winterbarrow |
| char-ridge | char | stables-long | Obsidian Pass |
| frost-linear | frost | none | Redwater |
| thorn-terrace | thorn | none | Kingsrest |

Install the existing native art dependencies (Three 0.160.1, meshoptimizer 0.22.0, esbuild, Playwright); point `--deps` to its node_modules and supply the Chromium/Playwright paths used by the project baker if needed.

```sh
CHROME_PATH=/path/to/chromium PLAYWRIGHT_PATH=/path/to/playwright \
python tools/campaign-art/site-motif-sources/make-site-motif-families.py \
  --repo . --deps /path/to/node_modules --out /tmp/civic-family-art --family all
```

Each family subfolder contains its canonical-house filenames for native models and complete native atlas sheets, separate originals, measured family bounding metadata, and bake files. Publish only the family's changed GLBs (four standard roles plus listed special role) and the applicable complete atlas files under the site's motif-specific names. The other special role is retained byte-exact only as the unchanged native bake input. Run the project registry refresh once after integrating the motif-specific atlas IDs. `--skip-bake` builds/checks only native GLB assets; `--prepare-only` prepares source without generation. Model compression is lossless, and the original HouseBanner material is explicitly copied to retain capture tint.

## Earlier approved prototypes (Metalhold, Thornwall, Highmere)

The separate `rebuild-pilot-motifs.py` runner preserves the original approved source shapes and palettes: Metalhold uses the dedicated native granite source `make-metalhold-hero-halls.mjs`; Thornwall and Highmere together use the original `civic-hero-family-v1.mjs` renderer and exact canonical role-source transformations. The Raven long stable is included. These source-only files do not include model outputs.

```sh
CHROME_PATH=/path/to/chromium PLAYWRIGHT_PATH=/path/to/playwright \
python tools/campaign-art/site-motif-sources/rebuild-pilot-motifs.py \
 --repo . --deps /path/to/node_modules --out /tmp/civic-pilot-art --pilot all
```

All native output uses the original house filenames in the isolated output. Integrate the corresponding reviewed site-specific motif IDs and registry, not every site of that house.

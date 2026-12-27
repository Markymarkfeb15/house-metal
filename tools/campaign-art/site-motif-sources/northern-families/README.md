Native civic motifs: five stable geographic families, 17 sites. No gameplay code or runtime changes.
Run from repository root using ordinary native-art prerequisites (Three.js, meshoptimizer 0.22, esbuild, Playwright and Chromium). Copy these three source scripts into tools/campaign-art temporarily (or invoke by absolute path with node_modules resolution) and execute from repo root.
Full source is based on make-civic-halls.mjs and prior native civic-hall-bounds.json, retaining exact independent role geometry. Special source based on make-civic-special.mjs and civic-special-bounds.json. Color source reads canonical castle-house native GLB, unchanged owner-neutral architecture and HouseBanner tint.
For each row, set CIVIC_SITE, CIVIC_SITE_HOUSE, CIVIC_SITE_FAMILY and run:
   node tools/campaign-art/make-civic-site-motif.mjs
   python tools/campaign-art/color-civic-site-motif.py
   node tools/campaign-art/check-civic-site-motif.mjs
   Special: set SPECIAL_ALL=1 and CIVIC_SPECIAL_ROLE, run make-civic-site-special.mjs, color-civic-site-motif.py and check-civic-site-motif.mjs; copy the complementary unchanged original civic-hall-<house>-<role>.glb to the site ID for complete special atlas.
Rows:
 neutral-winged free winged-masonry stables-long (Pinebarrow, Stonebrook, Redcliff, Thistledown, Briar Glen, Bluedale, Stormrest)
 neutral-tall free tall-watch magetower-rooftop (Coldwater, Birch Hollow, Glenwatch, Sableford, Ashenfield, Gloamwatch, Flintspire)
 gullwatch dragon dragon-wing (Gullwatch)
 marrowkeep vein mountain-courts magetower-rooftop (Marrowkeep)
 vesperhold shade shadow-H (Vesperhold)
Use native still-sets registration patch and native still.mjs prefix castle-campaign-civic-site-<site>, ppm24, width768, views all six levels, -24/66 degrees. Compression: run existing compress-civic-halls.mjs in a temporary folder with only the 23 newly generated uncompressed GLBs; verify lossless output and copy back. Complementary three original GLBs already compressed; leave their bytes unchanged. Normalize free special center rounding to exact original civic-special-bounds metadata (min & max matched independently). Output generated filenames civic-hall-site-<site>-<role>.glb and matching native site sheets.
Parent installation pack aliases to canonical per-house filenames inside isolated family folders, then installed with unique shared or site-local family IDs. Do not copy complete generated still index over combined repository registry; regenerate it from all merged atlas files.

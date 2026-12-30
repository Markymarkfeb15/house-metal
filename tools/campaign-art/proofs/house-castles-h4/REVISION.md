# H4: Wolf and Crown, genuine six-stage climbs

Local transfer only. Based on combined H2 `115c73be32f2b22e499a57231127d08d15a70499`. No remote branch or release changes. Six new seat source files, 6×6×2 seasonal images with full and half widths/masks. Regenerate shared far atlas after importing any later seat batches.

The grand L6 art and near metadata were brought forward from Mark's approved H4 archive, without rerendering. All 48 near L6 image/mask bytes and all six L6 source function bodies, foot points, gates, flag locations and tap bounds are unchanged. The 31 existing seat near records are unchanged.

| Castle | 1: homestead | 2: strong house | 3: small keep | 4: true castle | 5: great castle | 6: grand castle |
|---|---|---|---|---|---|---|
| Northpass | Offset round thatched home, shed, fence | Three plain longhouse buildings, timber stockade | Plain square battlemented keep beside low circular footing | Mound and open shield rafters with no roof skin or fire | Bare iron boss, partially clad roof | Approved grand shield hall and hearth |
| Copperhill | Timber cottage and straw-roof shed | Longhouse compound | Plain keep, low footing and timber horn saddle | Two terraced halls with open horn hoop frame | Bare copper horn and third wing under construction | Approved grand horn and all three great halls |
| Thistledown | Marsh fishing house on piers, shed | Two homes, boardwalk and mooring posts | Plain stone keep, keel and supporting rib sockets on slipway | Raised hall with open clinker hull ribs | Mostly planked vessel with plain endpost | Approved grand carved longship hall |
| Whitewater | Plain ashlar house with porch, crops and shed | Asymmetric ordinary manor compound | Plain keep beside dry stair foundation | Gate, dry partial cascade stair and low unfinished masonry hall | Water running, two bare source towers | Approved grand crowned cascade |
| Mistvale | Simple bridgekeeper house, shed and plot | Asymmetric ashlar villa | Stone keep and three low pier foundations | Partial viaduct with two arches and exposed scaffolding | Long unadorned viaduct and plain palace keep | Approved full crowned viaduct |
| Sableford | Compact square house and shed | Plain three-house court | Keep and very low chess tower plinths | One half-height shaft and second low tower base | Two bare and shorter masonry shafts | Approved grand king-and-queen chess towers |

Native summer and winter renders, all individual building geometry, no scaling down of L6. The proof sheets display each level at a fixed scale within its castle, use the native owner tint mask, and do not redraw the art. `silhouettes.webp` depicts equal-width black outlines.

Native map proof: actual mobile campaign screenshots at 600% zoom from fresh test campaigns, levels 1, 3 and 6; no user saves involved. Proof collage crops the screenshots to focus on castle placement and terrain, not fabricated visuals.

```
castle          same outline as level 6: 1  2  3  4  5   | as the level before: 2  3  4  5  6
northpass        70  70  63  71  87   |  83  75  71  81  87 
copperhill       67  68  67  69  83   |  81  83  78  81  83 
thistledown      68  66  74  65  83   |  85  76  75  79  83 
whitewater       66  68  67  61  76   |  83  82  77  79  76 
mistvale         69  72  63  69  79   |  81  83  74  83  79 
sableford        62  70  69  63  77   |  84  83  83  80  77 
```

Map QA identified two geometry issues on the first detailed run. Northpass L5 unfinished shield rise was raised by 0.45 native units, increasing lord clearance to 10.176 (minimum >10). Mistvale L5 gained a plain uncrowned crossing gate, extending the center-upper tap band to [-1.5,13.0], covering the required central tap at x=0. L6 was not touched.

Final native regression, unmodified stock tests, all three PASS (123 seconds):
- Memory zoom: page peak 231 MB; 246 MB combined final (177 page, 68 painter).
- Originality: 37 castles, 444 unique pictures, 23.1 MiB total, 3.2 MiB max opened.
- Real native map: 37 castles at all six levels, summer and winter, owners' colors, three zooms; taps, names, streets and lords fit.
- Actual campaign proof: 18 screenshots at 600% zoom, with final three Thistledown screenshots recaptured after its last pack. Two additional L5 screenshots confirm the corrected map placement. No user save was touched.

Physical iPhone not tested, and this package is local only. Repack the shared far atlas after merging the independent H3/H5 assets.

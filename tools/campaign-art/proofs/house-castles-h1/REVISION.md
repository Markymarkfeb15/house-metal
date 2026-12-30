# H1 construction stages (Crimson/Raven)

The approved grand L6 buildings have not been rebuilt or resized. Their 32 full/half/seasonal owner-mask/image blobs plus four shared L6 atlas blobs are byte-for-byte identical to the approved branch. The L6 gate, flag, side and image positions are retained. L1–5 instead follow the design in HOUSE_CASTLES.md as standalone lower-level construction.

- Redcliff: farmhouse and horse paddock → manor/stable yard → round keep with sand and timber rail → two unbalanced rear towers and initial gallery → arena with four towers and one awning → approved grand two-gallery arena.
- Ashenfield: chapel and bell post → chapel/priest house L-shaped yard → flat round drum and ribs → plain shield roof, lance stump/scaffold → bare two-thirds-length lance and gilded shield trim → approved striped and gilded lance.
- Willowbank: steep black cottage and straw shed → two upright gabled homes → common square watchtower → bare tower with first two nest rings → half nest and surrounding six gables → approved complete lit nest.
- Bluedale: upright black cottage/shed → two upright houses connected by low passage → first leaning foot and square keep → two unroofed leaning towers and bare bridge/crane → roofed twin towers with iron beak ribs, dark eyes and two bridges → approved fully sculpted ravens.

40 Blender-native seasonal images at 20 px/unit and 64 Cycles samples, with the original material/owner masks, camera and lighting. Only Denoise was omitted locally (system Blender 4.3 lacks OIDN). Packed with original native packer via scoped wrapper preserving L6. Stock tests unchanged.

| Castle | vs L6 (1–5) | vs previous (2–6) |
|--|--|--|
| Redcliff | 41, 44, 49, 55, 70 | 84, 83, 72, 68, 70 |
| Ashenfield | 57, 65, 74, 73, 87 | 79, 69, 79, 82, 87 |
| Willowbank | 39, 39, 55, 56, 69 | 84, 65, 84, 81, 69 |
| Bluedale | 46, 51, 56, 64, 77 | 75, 77, 71, 81, 77 |

All four pass the stock equal-width `level_outline.py` thresholds. All three stock checks pass in 87s: 27 castles/324 distinct pictures, 17.5 MB total, 3.2 MB max opened; six levels/two seasons/owner colors/three zooms; taps, names, streets and lords; peak memory round 295 MB, page peak 243 MB. Separately, 24 actual phone-size native map screenshots at 600% pass in 70s (fresh synthetic campaign, no user saves; physical iPhone Safari not tested). The summer/winter sheets use a common scale and the game's owner color blend; the silhouettes have equal widths. The prior L6 detail sheet remains a record of accepted earlier grand-castle refinement; no grand castle was modified here.

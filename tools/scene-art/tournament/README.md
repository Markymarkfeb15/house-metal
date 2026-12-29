# S3 — the lists, recorded grand tournament
The Court's existing hosting, invitation and bracket remain the source of truth; the scene only displays the recorded field, pairings, winners and champion. Replay does not re-run the tournament or touch saves. The historical bracket is displayed even if a participant has since been wounded, captured or otherwise moved. The hosting site's present castle level selects the lists' growth tier (1–2, 3–4, 5–6); the game does not store an historic castle level.
 
## Native art
All 60 mounted and champion poses come from the game's actual canonical battle rigs, with the native horse, armored tack, canonical house colors and projected actual hand/body anchors. The normal identities, heads and armor are retained. Fifteen seat backgrounds use the actual existing campaign castle models. The lists are rendered in three tiers of geometry; spectator figures come from the existing game folk. Background, stands, castle and atlases are separate bounded stills. At most two active rider atlases (one champion atlas on the result); the old scene image sources are released at each transition/close. Same origin and no added runtime libraries.
 
Rebuild using Node, esbuild, three, Playwright, Chromium and system Blender, e.g.
 
```sh
export SCENE_WORK=/tmp/s3work TOOLS_PATH=/path/to/node/dependencies CHROME_PATH=/path/to/chromium
node --expose-gc tools/scene-art/tournament/pose-joust.mjs stuff lords
mkdir -p "$SCENE_WORK/out"
for tier in 1 2 3; do
  for layer in ground stands; do
    blender -b -t 3 --python-exit-code 1 --python tools/scene-art/tournament/venue.py -- "$tier" "$layer" "$SCENE_WORK/out" 20
  done
done
for mode in houses:0:5 houses:5:10 houses:10:15 castles props; do
  blender -b -t 3 --python-exit-code 1 --python tools/scene-art/tournament/actors.py -- "$mode" "$SCENE_WORK/out" 12
done
python tools/scene-art/tournament/pack.py
ONLY='grand tournament,grand tournament scene,throne room' node tests/check.mjs
```
 
Physical iPhone performance and Safari remain unverified; the live regression uses actual game entry points in Chromium's 430×873, 390×844 and 375×667 mobile contexts with DPR2, edge-to-edge native picture, floating names and controls, real tap controls and the browser's reduced-motion media query.

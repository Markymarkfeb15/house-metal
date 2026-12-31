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
# The four scoped review refinements use the same lists camera and native folk.
for part in laurel fair victory; do
  blender -b -t 3 --python-exit-code 1 --python tools/scene-art/tournament/refinements.py -- "$part" "$SCENE_WORK/out" 20
done
python tools/scene-art/tournament/pack-refinements.py
ONLY='grand tournament,grand tournament scene,throne room' node tests/check.mjs
```

Physical iPhone performance and Safari remain unverified; the live regression uses actual game entry points in Chromium's 430×873, 390×844 and 375×667 mobile contexts with DPR2, edge-to-edge native picture, floating names and controls, real tap controls and the browser's reduced-motion media query.

The review refinements do not re-pose the riders or re-render the existing venue: a localized mount-leg alpha/contrast finish preserves their original opaque bodies, and a contact shadow and dust layer tracks each existing projected ground anchor. The original accepted tree can be re-finished once with `pack-refinements.py --packed-base 75fa97c2b00b94bf3edb964de6f4286222c1654b` if the raw mounted PNGs are unavailable. The fair tents, cargo cart, trees and the two-step victory dais with twelve native folk are separate transparent render layers behind/in front of the unchanged lists as appropriate. Projected tent roof panels use actual attending-house colors; the face of the winner's step uses the actual host color and crest. The new physical laurel consists of two curved branches and pointed folded leaves, open at the top, rendered from just above. All new image sources use the existing scene lifecycle and are released on close.

## House Diamond and current game reconciliation
The accepted 15-house art is kept byte-for-byte. The current 16th playable house uses four additional canonical native actor records and three separate WebP atlases, plus the native Diamondhold backdrop. Chase, Charlie and Martha use the original mounted rig and exact hand anchors. Ava is the native chimera running the lists herself, with a lion-head laurel anchor and no fictional human hands, horse, or lance. Her match still uses the original recorded tournament rules, field, and winner.

The Diamond-only rebuild never rewrites older atlas files:
```sh
node --expose-gc tools/scene-art/tournament/pose-joust.mjs diamond
blender -b -t 3 --python-exit-code 1 --python tools/scene-art/tournament/actors.py -- houses:15:16 "$SCENE_WORK/out" 12
blender -b -t 3 --python-exit-code 1 --python tools/scene-art/tournament/actors.py -- diamond-castle "$SCENE_WORK/out" 20
python tools/scene-art/tournament/pack-diamond.py
```
Royal Council now has a direct **Court** tile, with the former Research → Court route kept. The regression exercises both real tap paths on phone layouts and a fresh Diamond campaign, all 15 recorded matches, actual house art and unchanged replay saves. Physical Safari remains unverified.

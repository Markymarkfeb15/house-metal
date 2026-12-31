# House Diamond • native portrait court assets
This package contains independent production-format scene art, not a committed or playable change. The proposed asset ID 15 is provisional until House Diamond gameplay integration confirms it. The actual S1 and S2 court camera (43° perspective, 1080×1900 output, shiftY −.235), native stone/cloth tooling, lighting workflow, model pose baking and S2 viewport fit are used, with original House Diamond marsh court geometry. House Diamond crocodile crest texture derives from native polygon design. No other houses are modified.

## Scene growth
- Castle levels 1–2: low timber marsh lodge, raised narrow seat, carved crocodile arms, banner pair, boardwalk and reeds/mangroves.
- Levels 3–4: limestone masonry and arched hall, stone floor/inlaid diamond path, reflective side channels, central banner, sculpted crocodile throne.
- Levels 5–6: larger stone atrium, giant geometrically faceted diamond panel, silver ribbing, jewel sconces, paired banners. These additions are new geometry, not a resized room.

## Actual actor layers
The four approved, separately delivered House Diamond campaign GLBs were consumed unchanged by the original S1 scene pose baker. Chase uses the native sit pose, Martha/Charlie native stand pose, Ava her own quadruped idle (no humanoid retargeting). Native sit/stand placement kept; Ava retains her quadruped geometry and has separate alternate seating-area placement to clear the portrait. The layers are transparent and independently removable. The proof composites show Chase, Martha, Charlie; Ava shown as an alternate attendant. The game chooses availability and roles; no rules or identity data added. Exact actor crop and right-side placement metadata in diamond-actors.json. Native court artwork and all seven individual WebPs respect S1/S2 180,000-byte picture limit.

## Reproduction / integration
Pin S1 scene kit and pose templates to PR236 final head 0278d086bdcd6f2c34f3ffec2a7bd7ed84078f7b. The local S2 materials/room helper source is from the previously saved S2 native candidate archive. Copy existing approved source GLBs into work/models/{chase,martha,charlie,ava}.glb and verify logs/input-sha256.txt. Native pose export requires existing Three, esbuild and Chromium dependencies (TOOLS_PATH, CHROME_PATH). Set SCENE_WORK to absolute work path, SCENE_NO_OIDN=1 only if OIDN unavailable. Run:
```
node tools/scene-art/pose-diamond.mjs chase=lord-15-chase:sit martha=lord-15-martha:stand charlie=lord-15-charlie:stand ava=lord-15-ava:carry
for tier in 1 2 3; do blender -b -t 6 --python tools/scene-art/courts/diamond.py -- "$tier" "$PWD/work/court-diamond-$tier.png" 18; done
blender -b -t 5 --python tools/scene-art/courts/diamond-actors.py -- "$PWD/work"
python tools/scene-art/courts/pack_diamond.py
node tools/scene-art/courts/proof_diamond.cjs
python tools/scene-art/courts/contact_sheet.py
```
Actual room and pose-layer renders are native Blender output; the proof uses the exact S2 fit function and stylesheet in an isolated Chromium document. It is not a live game, controls are illustrative, and physical iPhone and full integrated campaign behavior remain unverified. Integrator should confirm loaded faction/court IDs, merge only Diamond asset entries and actor metadata into the game's native court manifest, and run full game regression tests. No existing game files, remote branches or user saves have been modified.

## Final revision: corrected native actors
This revision replaces only the first three actor cutouts and native crop metadata, consuming the final campaign GLBs:
Chase v3, e26eda2771d032cf25fc2988f36fadc5a00faeae4e772457d7a55c747a7f70dd
Martha v4, b480340d989e9434c49597a27bf715a2e039e8d30f8ef585b65008d74da4fea1
Charlie v8, d06d05143a74932ee1338113b0078f2c9ec3b7080891fb1dde237c1a406dfca2
Ava v4 unchanged, f0bdf41ff701ca37e1003464e5c296af494b76858d46e9f52b86d5462ef86f96.
All three backgrounds and Ava actor WebP match prior approved package byte-for-byte. Camera and room design preserved. All seven WebPs under 180KB, all alpha actor images preserve transparency. Twelve standalone screen layouts (430×873,390×844,375×667; three tiers plus Ava alternate) and 36 actor placements tested with original S2 fit function/CSS: zero horizontal clipping or footer overlap. Updated actual pose proof is standalone, not live game. Physical iPhone unverified. Actual source model files supplied separately; logs/revised-input-sha256.txt captures their hashes and posed snapshots. Source script rebake-final.sh reconstructs the three revised layers after copying exact input GLBs; registry integration belongs with actual S1/S2 court runtime, not current cef234ca art-only base.

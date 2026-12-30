# Rival court portrait scenes (S1)

The three court sources use a shared 1080 × 1900 portrait camera and actual named lord poses from the game's rig exporter. The shifted camera keeps the seat and attendant anchors aligned, with room for the diplomacy overlay. The Wolf roof is backed with a solid ridge and gable. Each native tier has its own empty room, so captured or absent lords can actually disappear.

1. Use the game's own heraldic crests (the canonical shield returned by `houseHeraldryImage(h,true,true)`) in `$SCENE_WORK/crests/{3,8,9}-s.png`.
2. Use `pose-figures.mjs` with the same figure IDs as the game and names from `common.py`: for example `halvard=lord-3-halvard:sit sigrid=lord-3-sigrid:stand`. The first lord sits, the other three stand.
3. For each `frost.py`, `wolf.py`, `crown.py`, render `-- lords "$SCENE_WORK/out" 24` and each tier `-- <1|2|3> "$SCENE_WORK/out/court-<3|8|9>-<tier>.png" 24` using Blender in background mode. Use `SCENE_NO_OIDN=1` on system builds that lack OIDN; the packer removes single-pixel sample noise.
4. `python tools/scene-art/courts/pack_courts.py "$SCENE_WORK/out"` packs the portraits and the six unchanged throne-room originals' derived crops. Every portrait file is capped at 180 KB. `--reuse-only` refreshes those six houses' crops from current throne-room assets and metadata.
5. `ONLY='rival courts' node tests/check.mjs` (fresh local test campaigns only) verifies actual mobile audience entry, source actions, no save mutations while viewing, all native level mappings and phone geometry. `python tools/scene-art/courts/proof_portrait.py` assembles the native screenshot comparison sheets at CSS phone size.

The six houses awaiting S2 remain in Diplomacy without audience buttons. The game never shows a substitute or placeholder reception for them.

# House Diamond playable throne room

This is the seven-house native Royal Council's own extra place. House 15
now opens an actual six-level marsh hall instead of showing only the plain
council. The ordinary council remains, every tag routes to the very same
existing button, and closed rooms remove the hall and actor images.

The same camera, dimension ratios, global seat offsets and clickable places
as the six established playable houses are retained. The six Diamond
pictures are separate physical Cycles scenes, not cropped or recolored
copies. Level 1 is a rough timber marsh lodge with a raised boardwalk and
reeds. Level 2 adds a strong-house platform, carved croc arms, railings and
water recesses. Level 3 replaces the log shell with cut masonry and a
silver-edged water aisle; level 4 adds vaults and column strakes; level 5
adds guardian crocodile sculptures and jeweled pillars; level 6 adds the
full faceted white diamond crown, silver ribs, separate flanking reed pools
and jewel sconces. The hunter green, silver/diamond white and native
crocodile device match the live House Diamond identity. The approved
portrait court's crocodilian ornament, facets and marsh-water materials
informed these new rooms, which are playable landscape-format scenes.

The four transparent layers are actual game model poses, generated from the
exact released `assets/campaign3d/models/diamond/` files. Chase is seated,
Martha and Charlie use native stand poses, and Ava uses her own quadruped
idle rather than a humanoid rig. They occupy distinct positions; Ava
has her own left aisle and Charlie is clear of the Command tag.
Captured/healing actors are hidden by the established game logic.

## Reproducible native pipeline

Use Blender 4.3+ / 5.x with numpy, Python with numpy/Pillow, and free Node
dependencies already used by the scene tools (playwright, three, esbuild).
```sh
export SCENE_WORK=/absolute/work/folder
export CHROME_PATH=/absolute/path/to/chromium
node tools/scene-art/diamond-throne-inputs.mjs
node tools/scene-art/pose-diamond-throne.mjs chase=lord-15-chase:sit martha=lord-15-martha:stand charlie=lord-15-charlie:stand ava=lord-15-ava:carry
for n in 1 2 3 4 5 6; do
  blender -b -t 4 --python tools/scene-art/throne_diamond.py -- room "$n" "$SCENE_WORK/h15-$n.png" 90 24
done
blender -b -t 3 --python tools/scene-art/throne_diamond.py -- actors "$SCENE_WORK/lords" 32
python tools/scene-art/pack_diamond_throne.py
```

The release images were rendered with the locally available Blender 4.3.2.
It did not ship OIDN, so set `SCENE_NO_OIDN=1` for the native Cycles render
and `OIDN_DENOISE=/path/to/oidnDenoise` for the packing command. The official
open-source Intel Open Image Denoise 2.5.1 CPU utility denoised the RGB hall
images (LDR, sRGB, high quality). Transparent actor alpha is not denoised or
changed. The separate packer changes only the 16 House Diamond images and
the House 15 actor entry in the existing room registry. All other hall
images, native seats, castle and campaign state are untouched.

When combined with the direct Royal Council Court tile, the established
hall has a sixteenth real place in the central foreground aisle. It routes to
the existing command's own Court button, so a new tournament screen is
discoverable without changing the tournament economy, mechanics or Research
tab path.

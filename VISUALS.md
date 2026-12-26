# House Metal: five visual improvements

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do visual ticket N", read "What Mark picked", "Who touches what", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This plan is kept on `main`; the work happens on the `visuals` branch.
>
> Written by Claude (project manager), 25 Dec 2026, from Mark's pick that evening: "I like all of those."

## What Mark picked

1. **Taller castle walls:** real height and shadow, house banners, and cracks as they take damage.
2. **Troops that look different:** varied faces, hair and helmets, so an army stops looking like copies of one man.
3. **Victory scene:** the lord and his troops cheer under their banner, in place of today's text box.
4. **Living map:** townsfolk on the roads, birds overhead and banners moving in the wind.
5. **Painted battle minimap:** real terrain in place of the colored blocks.

With ChatGPT, Mark also asked for smoking chimneys, turning windmills, moving livestock and people at markets. That is the same thing as number 4, so it is built once, in tickets 2, 3 and 8.

## The split

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | The painted battle minimap | Claude | Small | Nothing |
| 2 | Models: six townsfolk for the roads and markets | ChatGPT | Medium | Nothing |
| 3 | The living map: walkers, birds, waving banners, windmills, smoke, livestock | Claude | Large | 2 and 8 for the final pictures |
| 4 | Models: banners, rubble and the things in the victory scene | ChatGPT | Medium | Nothing |
| 5 | Castle walls with height, shadow, banners and cracks | Claude | Large | Nothing; 4 for the final pictures |
| 6 | Models: four different heads for each of your seven troop types | ChatGPT | Large | Gear ticket 2 merged |
| 7 | The victory scene | Claude | Large | Nothing; 4 for the final pictures |
| 8 | Markets and livestock: stalls and the animated animals | ChatGPT | Small | Nothing |
| 9 | The different heads in battle | Claude | Medium | 6 |

Until a model is merged the game draws a simple stand-in.

## Who touches what

- **Claude only, until this series is in main:** `drawLivingSettlement`, `drawTerritoryFlag`, `drawCampaignLayers`, `rtDrawWallPiece`, `rtDrawWallShadow`, `rtDrawSiegeStill`, `rtDrawMinimap`, `showBattleReport`, and everything new named `mapLife...` or `victory...`.
- **The gear series** (GEAR_AND_DEFENSES.md) goes on by itself on `gear-defenses` and comes first in your queue. The two branches are joined later by Claude.
- **Natural terrain and atmosphere** are ChatGPT's own passes, agreed between Mark and ChatGPT. They are not part of this series. Show each one as its own draft pull request into `main` with before and after pictures and the time a map frame takes before and after, so Mark can judge it by itself. Keep to the functions you named on pull request 59. Nothing merges without Mark's word.
- **Province specialties and their landmarks** are a series of their own since Dec 25, with their own plan, thread and section in the queue. They own the rules, the badge on the map and the landmarks.

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `visuals` and open a pull request into `visuals`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. **Don't change the version number.** The model tickets don't touch `index.html`.
- Original work only. Nothing from other games.
- Phones first: small files, and nothing that slows the map or a battle.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with pictures.
- Then comment on pull request 59 naming it, for example "Visual ticket 2 is ready: PR 160".

## Ticket 2 (ChatGPT): six townsfolk

Branch `vis-02-townsfolk`. New files in `assets/battle3d/models/folk/`. Same skeleton, size and clips (`Idle`, `Walk`) as `captive.glb` and your troops, so the picture maker takes them without a change.

| File | Who | He or she carries |
| --- | --- | --- |
| `farmer.glb` | a man in a straw hat and rolled sleeves | a hay fork on the shoulder |
| `goodwife.glb` | a woman in a long skirt, apron and headscarf | a basket on the arm |
| `pedlar.glb` | an old man with a grey beard and a hood | a tall pack on his back and a stick |
| `shepherd.glb` | a young man in a sheepskin | a crook |
| `friar.glb` | a stout man in a brown habit with a rope belt | nothing, hands together |
| `miller.glb` | a broad woman with a cap | a flour sack over the shoulder |

- They are seen very small, so each needs an outline of its own from above: a hat, a pack, a sack, a crook. Make those parts about a quarter larger than life.
- One piece of clothing on each (skirt, tunic, hood) uses a material that starts with `HouseCloth`, light and neutral. The game tints it in quiet earth colours so that a crowd isn't uniform.
- At most 12,000 triangles and 300 KB each. No weapon and no armor.
- The checker (`tools/battle-art/check-model.mjs`) accepts the folder `folk` with these limits. Update `assets/battle3d/README.md`.
- Pictures: all six side by side at the game's angle, large, and once at 24 pixels tall.

## Ticket 4 (ChatGPT): banners, rubble and the victory scene's things

Branch `vis-04-victory-props`. In `assets/battle3d/models/scenery/`. Prop rules as in ticket 12 of HOUSE_ART.md: no skeleton, origin on the ground, y up, metres, Meshopt, original work. `House...` materials take the owner's colour.

| File | What | At most |
| --- | --- | --- |
| `victory-standard.glb` | a great war banner on a pole 4.6 m tall with a gilded spearhead and a crossbar; the cloth 1.7 by 2.6 m, House cloth with a pale border and two tails, planted in a few stones. Clip `Idle`, 2 seconds and seamless: the cloth waves | 9,000 triangles, 250 KB |
| `captured-arms.glb` | a heap of the beaten side's things, 2.4 m wide: four shields (House enamel), two broken banners (House cloth), swords, spears and helmets | 14,000 triangles, 350 KB |
| `war-drum.glb` | a big drum on a wooden stand, 1.2 m, with a House-coloured rim | 5,000 triangles, 120 KB |
| `war-horn.glb` | a long curved horn on a tripod | 4,000 triangles, 100 KB |
| `wall-banner.glb` | a long banner that hangs flat on a castle wall: an iron bar with two brackets, House cloth 1.1 by 2.8 m with a pale border and a swallow tail | 2,500 triangles, 80 KB |
| `rubble-1.glb`, `rubble-2.glb` | fallen wall stones, 1.6 and 2.4 m across, at most 0.7 m high, the same stone as `wall.glb` | 4,000 triangles, 120 KB |

No emblem on the cloth: the game paints the house's own on it. Leave a clear plain field for it, about two thirds of the cloth's width. Pictures: each from the front, the side and the game's angle.

## Ticket 6 (ChatGPT): four heads for each troop type

Branch `vis-06-heads`. **Wait until gear ticket 2 is merged**, because it changes the same seven files; the queue will say so.

1. In each of `swordsman`, `spearman`, `archer`, `cavalry`, `mage`, `axeman` and `maceman` (`assets/battle3d/models/troops/`) put the word `Look0` in front of the name of every part of today's head and headgear: face, eyes, brows, ears, hair, hood, helmet. If the name starts with a tier, it goes right after it: `Tier1 Look0 nasal conical helmet shell`. With only `Look0` shown, the model must look exactly as it does today.
2. Add `Look1`, `Look2` and `Look3` the same way, each a complete head on the same bone and at the same size:
   - **Faces and hair:** skin from fair to dark, hair from blond to red, brown, black and grey, a full beard, a moustache, a long braid, a bald head, a scar. In every type at least one of the four is a woman.
   - **Headgear by tier:** Tier 0 cloth and leather (cap, hood pushed back, headband, bare head), Tier 1 iron (kettle hat, round helmet with nose guard, mail hood), Tier 2 steel (helmet with cheek plates, visor pushed up, a crest or feather in the House colour). The higher the tier, the more metal, so the armor stays readable.
   - The mages keep hoods, but one is pushed back and one is a wide hat.
3. Outlines first: the four must be told apart at 64 pixels tall from about 37 degrees above.
4. At most 6,000 more triangles and 250 KB more in each file. The checker also tests that every tier has all four looks and that each look alone gives a whole head.
5. Pictures: for each type the four looks at tier 0, 1 and 2, large and at 64 pixels.

## Ticket 8 (ChatGPT): markets and livestock

Branch `vis-08-markets`.

1. `assets/battle3d/models/scenery/market-stall-1.glb`, `-2`, `-3`: small stalls 2.2 m wide with a striped House-cloth awning and goods (bread and cheese; pots; cloth and wool). At most 6,000 triangles and 150 KB each. Prop rules as above.
2. Your animated livestock: `assets/campaign-life/livestock.webp` with its `.json` (frames, their places on the farm picture, the time of each) and its source, at most 120 KB. Say in the README how the frames line up with `campaign-farms`. Don't draw them in the game: ticket 3 does.

## Tickets 1, 3, 5, 7 and 9 (Claude)

1. The minimap is a small copy of the painted field itself (ground, river, bridge, woods, castle), made once for each battle, with the armies as clear dots and the view as a frame.
3. Walkers follow the painted roads between towns, a few at a time and only near the view; flocks cross the land and gulls the coast; every banner on the map waves; windmills turn; chimneys smoke; animals graze. It stops in a battle, when the page is hidden and for those who asked their phone for less movement, and it may not cost more than a few milliseconds a frame.
5. The wall shows its outer face, courses of stone, a deep shadow and battlements with a front and a top; banners of the owner hang on it; the wall by a gate and the gate itself crack and crumble as they are battered.
7. After a victory: the field at dusk, the lord with raised weapon among the troops that lived, standard, captured arms and the enemy's colours, with the report below it. A new move, `cheer`, for every figure.
9. Head pictures are kept apart from the bodies, so four looks cost little to download. Each man keeps his face for the whole campaign. Done: `showLook` in `moves.js`, the `heads` part of `bake()` in `page.src.js`, `troopLook` and `rt3dPut` in the game.

## Merging

Claude reviews each pull request against its ticket and merges it into `visuals` when the checks pass. `visuals` goes into main only on Mark's word.

# Scene screens: five plain menus become places

Mark, Dec 29, on five concept pictures: "PERFECT!!! All of these are AMAZING". Earlier that day: "I want this much love and detail in every aspect of the game!!" and "remember there will need to be levels to all of this."

| Screen | Today | Becomes | Built by |
| --- | --- | --- | --- |
| Throne room | the royal council menu | a button in that menu opens the player's own hall, which grows with the capital's castle, level 1 to 6 | Claude (branch `throne-room`) |
| Choose your house | a list of six cards | each house's four lords before their castle, swipe between them | Claude |
| Rival rulers | the Diplomacy list | each rival's ruler receives you in a court of their own | ChatGPT, S1 and S2 |
| The crowning | a victory window | your leader is crowned before the realm | Claude |
| Grand tournament | a results table | you watch the jousts, round by round | ChatGPT, S3 |

**The menus stay.** Mark, after the first throne room pictures: "I also still want the council menu". So every scene is an extra place to visit. The screen that is there today keeps working exactly as it does, with **one new button** that opens the scene, and leaving the scene leads back to it.

**Nothing goes into main until Mark has seen that screen and says so.** Each screen has a branch and a pull request of its own.

## How a scene screen works

Read `assets/scenes/throne-room.js` and `.css` first, then `tools/scene-art/README.md`. The rules in that README hold for every screen. In short:

- One new button on the screen that is there today opens the scene, with a small glimpse of it (`.throneDoor`). Nothing else on that screen changes.
- The scene's buttons **press that screen's own buttons**. It never changes a rule, a price or the save.
- Its way out, and the drawer's ✕, lead back to that screen.
- People are pictures of their own on a clear ground, so somebody who is captured, healing or beaten is not there.
- Its own files in `assets/scenes/`. `index.html` gets the two tags at its end and nothing else: it is within 60 KB of its limit.
- One picture at a time in memory, under 420 KB on disk and 2,000 pixels wide, let go when the screen closes. Every tap at least 44 by 44 on a 390-pixel screen. No sideways scroll of the page. `prefers-reduced-motion` respected.
- If a picture fails to load, the scene closes and today's screen shows.
- Plain words. Say "troops", never "soldiers".
- The people are the game's own lords (`tools/scene-art/pose-figures.mjs`), never new faces.

**The bar is Coldwater, and Mark's word is bold.** Every place needs one thing of its own you would remember. Two rulers in the same room with the colors swapped is not done.

## S1: the courts of the rival rulers, the screen and three courts

Concept: `tools/scene-art/concepts/rival-court.webp`; the script behind it is `concepts/rival-court.py`.

Diplomacy stays the list it is, with one new button, "Visit the courts". It opens on the ruler you like: the realm's other rulers are there to visit. Swipe from court to court (or tap a crest in a row, only houses that still hold land). Each court shows:

- **the ruler on their throne** and two of their lords beside them. A lord who is captured or healing is missing. If the ruler is away or taken, the second lord speaks for the house, standing beside the empty throne.
- **one spoken line** that fits how things stand: at war, neutral, a pact with its seasons left, trade, alliance, beaten back, stronger or weaker than you. Write five or so for each ruler in that ruler's own voice, and pick by the real numbers. Never a promise the game doesn't keep.
- **what the list shows today** for that house: relation, trade, pact seasons, and everything `kingdomHouseIntel(h)` says.
- **the same actions with the same prices**, pressing the list's own buttons (`diplomacyAction`), confirmation of war included. While you are at war, only peace.
- The mood of the light follows the relation: warm in an alliance, cold when neutral, red and hard at war. One tint over the picture is enough.

Courts to draw for S1: **Frost** (Halvard), **Wolf** (Ragnar) and **Crown** (Aurelian). For Metal, Stone, Char, Ashborne, Vein and Shade as rivals, use the throne room pictures that are already there: `hall-<house>-<level>.webp` at the level of their capital's castle, with `lord-<house>-<slot>.webp`.

- **Frost:** the ice throne of the concept, blades of ice behind it, breath in the air.
- **Wolf:** a longhouse round a fire pit, the throne built of a ship's prow and wolf pelts, wolves lying at the ruler's feet.
- **Crown:** a white rotunda under an open sky, a throne beneath a hanging crown as wide as the room.

Each court has **three looks by the level of that house's capital castle**: levels 1 and 2 humble, 3 and 4 strong, 5 and 6 grand. Same room, same idea, much less of everything at first.

Branch `rival-courts-s1` from `throne-room`, pull request into `throne-room`. Files: `assets/scenes/rival-courts.js`, `.css`, `court-<house>-<1|2|3>.webp`, `ruler-<house>-<slot>.webp`, and one script per court in `tools/scene-art/courts/`. Add a check "rival courts" to `tests/check.mjs`: every living house has a court, each action does exactly what the list's button does (compare the save), captured rulers are missing, taps are 44 by 44 and uncovered at 390 and 430, and the pictures are let go on closing.

## S2: six more courts

After S1 is accepted. Same rules, branch `rival-courts-s2` from `rival-courts-s1`.

- **Crimson** (Edric): a tournament hall, lances for pillars, the throne a jousting saddle on a rearing iron horse.
- **Raven** (Morran): a tower room open to the night with no ceiling, hundreds of ravens on the beams, a black feather throne.
- **Thorn** (Brennan): inside a living tree, a throne grown from roots and roses, light through leaves.
- **Sun** (Cassian): a court of mirrors that throws one sunbeam onto a gold throne.
- **Dragon** (Emmerich): the hall is built inside a dragon's ribs, and the throne is its skull.
- **Moon** (Selene): a white floor flooded ankle deep so the whole hall is mirrored, under a glowing moon.

## S3: the grand tournament

Concept: `tools/scene-art/concepts/joust.webp`; the script behind it is `concepts/joust.py`.

When a tournament has been held (yours, or a rival's that your lords entered), you can watch it. The result is already decided by `runTournament` and kept in `S.tournament.last` (field, rounds, champion): **show exactly that, never decide anything.**

- **The lists:** the tilt runs toward you between two full stands in the colors of the houses that came, with the host's castle behind.
- **Each joust:** two real riders in their house's colors charge, meet, and the loser falls or breaks a lance. About four seconds. Names, houses and crests above. Tap to skip one, a button to skip to the final, a button to skip it all.
- **Only what matters by default:** the jousts of your own lords, both semi-finals and the final. "Watch every joust" shows the rest.
- **The end:** the champion raises the Champion's Laurel before the royal box, with what they won, as the panel says today.
- **Levels:** a host castle of level 1 or 2 gets a field with ropes and a few benches, 3 and 4 wooden stands, 5 and 6 the great lists of the concept.
- Stills that move: the ground, the stands, each rider and each lance are separate pictures that slide, scale and tilt. No new 3D in the page. At most 25 MB decoded at once and a steady 50 frames a second in the phone check.
- The panel and its results table stay as they are. The scene opens after "Host tournament", or from a "Watch it again" button on the last result, and closing it lands on the panel.

Branch `grand-tournament-s3` from `throne-room`, pull request into `throne-room`. It can be done before or after S2. Add a check "grand tournament": the shown winners match `S.tournament.last` joust by joust, skipping works at every point, the save is untouched, memory is let go.

## What to put in each pull request

Pictures at 430 by 873 of every court or scene at every level, on one sheet each, and the time and memory you measured. Then comment on pull request 59 that it is ready.

# House Metal: boiling oil

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do oil ticket N", read "How it plays", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This plan is kept on `main`; the work happens on the `boiling-oil` branch.
>
> Written by Claude (project manager), 25 Dec 2026, from Mark's message that evening: "Build boiling oil".

## How it plays

- A castle with walls (level 2 or more) keeps boiling oil. A cauldron hangs over every gate. It pours on whoever stands below: soldiers, lords and the ram.
- The defenders on the wall can also carry a kettle to a ladder and empty it on the men climbing. A siege tower is covered in wet hides, so oil does nothing to the men inside. That is what a tower's higher price buys.
- Everyone can see it coming: the oil smokes when it is hot, and the cauldron tips for a moment before it pours. The ground stays burning hot for a few seconds, so men pull back from it.
- A castle has only a few pours, and the cauldron needs time to heat again.
- The same rules hold for the player's castles, for rivals' castles and for auto-resolve.

## The split

| # | Ticket | Who | Size |
| --- | --- | --- | --- |
| 1 | The rules in battle, on the campaign screens and for rivals; balance; old saves | Claude | Large |
| 2 | Models: the cauldron, the gallery over the gate and the hand kettle | ChatGPT | Medium |
| 3 | Pictures of the models in the game (baking and drawing) | Claude | Small |

Ticket 2 needs nothing from ticket 1. Until it is merged the game draws simple stand-ins.

## Rules for every ticket

- Branch from the latest `boiling-oil` and open a pull request into `boiling-oil`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. Don't change the version number.
- Keep the code style. No new libraries, no build step, and don't reformat lines you don't need to change.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with a picture of anything new.
- Then comment on pull request 59 naming it, for example "Oil ticket 2 is ready: PR 153".

## Ticket 2 (ChatGPT): models for the cauldron, the gallery and the hand kettle

Branch `oil-02-models`. Models only: don't touch `index.html`, the picture sheets or the version. The props follow the prop rules of ticket 12 in HOUSE_ART.md: no skeleton, origin on the ground, y up, metres, original work, Meshopt. They belong with your own `scenery/gate-closed.glb`, `wall.glb` and `brazier.glb`, so use the same stone, wood and iron, and try them together.

| File in `assets/battle3d/models/scenery/` | What | Notes |
| --- | --- | --- |
| `oil-cauldron.glb` | an iron cauldron in a heavy timber frame, over a small fire bowl | The cauldron is 1.1 m wide, the whole thing at most 2 m wide, 1.4 m deep and 1.9 m tall. Front (the side it pours to) toward +z. The oil is a separate disc in the pot with a material named `Oil`: dark amber, slightly glowing. The fire uses `Flame`, as in `brazier.glb`. Clips: `Idle` (still, or a very slight sway) and `Attack` (the pot tips forward about 110 degrees round its two side pins in 1 second and stays there; the oil disc is gone once it has tipped) |
| `gate-gallery.glb` | a timber gallery that sits on top of `gate-closed.glb` | As wide as the gate piece, 1.8 m deep, sticking out 0.7 m in front of the gate, with a plank floor, a low plank wall in front with a gap in the middle for pouring, two posts and brackets under it, and no roof, so that the cauldron can be seen from above. Its origin is at the ground under the middle of the gate, so it fits when both stand at the same place |
| `oil-kettle.glb` | a small iron kettle that one man carries | 0.45 m wide, 0.5 m tall, with a hoop handle and a wooden grip; origin at the grip, hanging down. The same `Oil` disc |

- Triangles at most: cauldron 12,000, gallery 10,000, kettle 4,000. Size at most: 300 KB, 300 KB, 120 KB.
- The game sees them from about 37 degrees above and turned by 90 degrees either way (the wall runs up and down the screen), so the top, the back and both sides matter as much as the front.
- No smoke, no stream of oil and no puddle: the game draws those.
- Update `assets/battle3d/README.md` with the sources, and add the three files to the check that measures ladders and the siege tower, with the limits above.
- Pictures: each from the front, the side, behind and at the game's angle; the gallery on the closed gate with the cauldron on it, upright and tipped, with a swordsman below; and the kettle beside a swordsman.

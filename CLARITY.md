# House Metal: clearer campaign, simpler battles

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY.**

> Written by Claude (project manager), 27 Dec 2026. Mark that day: "How can we improve what we already have?", then "I want to remove battle orders all together. 1 3 and 4 look great. 5 is great. Work on all 4 of those.", and on formations and stances: "Remove those too".

## What Mark picked

| Update | Branch | What |
| --- | --- | --- |
| One, v0.128.0 | `campaign-clarity`, from main | The season report puts the player's news first. Tax and loyalty become a real choice. Recruiting and building are one tap away on the settlement screen. Winter supply losses move to the snowy south. |
| Two | `battle-screen`, from `attack-orders` | The battlefield fills the phone and the view follows the fight. Battle plans, soldier jobs, fallback rules, Rally, Charge, Hold fast, stances and formations are removed for both sides. Tapping to select, move and attack stays, with the attack orders before a battle, Box and type selection, lord duels, oil and Retreat. |

Each update goes into main only on Mark's own word.

## The split

| # | Ticket | Who | Needs |
| --- | --- | --- | --- |
| C1 | Season report, battle report | Claude | Nothing |
| C2 | Tax and loyalty, rivals and old saves included | Claude | Nothing |
| C3 | The settlement screen in four parts | ChatGPT | Nothing |
| C4 | Winter supply in the snowy south | Claude | Nothing |
| B1 | The battle screen | Claude | `attack-orders` |
| B2 | Taking out the battle orders | Claude | `attack-orders` |
| B3 | Orrin's battle lessons and the help texts, rewritten for battles without orders | ChatGPT | B1 and B2 |

## Rules for every ticket

- One ticket, one pull request, into the branch the ticket names, never into main.
- `index.html` is about 3 KB under its 3 MB limit. New code and new CSS go into a file under `assets/`, loaded beside `assets/battle3d/still/index.js`. Move code out of `index.html` when you replace it.
- Mark plays on an iPhone, full screen from the Home Screen: test at 430 x 873 and at 390 x 664. Tap targets are at least 44 px. Nothing may need sideways scrolling.
- The campaign says "troops", never "soldier". Plain words, no em-dashes.
- Every check passes (`npm run check`). Add one for the ticket. Never skip or loosen a check to get it green.

## Ticket C3: the settlement screen in four parts (ChatGPT)

**Today:** the settlement screen is one page, 6,170 px long at Mark's screen size. That is seven and a half screens. "Recruit troops" starts five screens down.

**Branch:** `clarity-03-settlement`, from `campaign-clarity`. Pull request into `campaign-clarity`.

**What to build**

1. Under the province's name, a row of four buttons that stays in view while the page scrolls: **Build**, **Recruit**, **Defend**, **Land**. One is active, and only its part shows.
2. A short summary stays above the row on every part: net income, food, garrison and what is being built or trained, each on one line at most.
3. What goes where:
   - **Build:** the construction queue and the building cards. Show a building that can be started now before one that can't, and keep the castle first.
   - **Recruit:** the recruit cards, the training queue, the settlement garrison, field armies, Raise an army, military doctrine, troop gear, troop transfers, officer commissions and mercenaries, in that order. In a village, the first thing is the button to the territory castle.
   - **Defend:** castle works (ditch, moat, second gate), boiling oil, watchtowers, the guard note, and weather.
   - **Land:** the tax panel (call `hmTaxPanel()` when it exists; Claude builds it in C2), territory and specialty, province focus, governor, province details without the old "Faction tax" list, bounty and outlaw notes.
4. A recruit card is short: portrait, name, health, cost, the count buttons, and a missing requirement in one line. The rest opens with a tap on the card. All seven troop types should fit in about two screens.
5. The game remembers the last part you used while you step from province to province. Opening a castle fresh starts on Build. Nothing is stored in the save.
6. Everything that points into this screen still works and opens the right part first: Master Orrin's lessons and counsel (`openCastle`, `buttonFor`, `castleOpen` and their selectors), "Go to territory castle", the province arrows, hold-to-explain help.
7. A rival's or an unclaimed province shows Defend and Land only.

**Don't change** prices, rules, what each button does, or the season report and tax code.

**Check to add:** `settlement parts`: at both sizes, every part opens in one tap, Recruit's first card and Build's first card are on screen without scrolling, no part is wider than the screen, the row stays in view after scrolling, Orrin's build and recruit lessons still point at a visible button, and a real tap on each of Build, Recruit and End season works.

**Send with the pull request:** a picture of each part at 430 x 873, and the length of each part in screens.

## Ticket B3: battle lessons and help without orders (ChatGPT)

Waits for B1 and B2. The full text comes when they are in `battle-screen`.

# House Metal: five province specialties

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the jobs it marks READY.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do specialty ticket N", read "How it plays", "Rules for every ticket" and then "Ticket N" in this file, and follow them exactly. One ticket per pull request. This plan is kept on `main`; the work happens on the `specialties` branch.
>
> Written by Claude (project manager), 25 Dec 2026. Mark that evening: "Yes, build all five".

## How it plays

The map has 54 territories, each with one castle. **Every territory has exactly one special province**, so 54 of the 232 provinces are special. Each of the 15 houses starts with one. Whoever holds the province has the bonus, you and the rivals alike.

| Specialty | Where | What it gives |
| --- | --- | --- |
| **Iron mines** (11) | hills and ore country | Foot troops trained in this territory have 15% more health, and its Armory costs a quarter less |
| **Fertile farmland** (11) | open plains and river valleys | Its farms grow twice the food, and grain sales bring 45 G a season |
| **Horse pastures** (11) | open plains | Cavalry trained in this territory has 20% more health and is ready a season sooner |
| **Trade hub** (11) | ports and crossroads | 40% more income from this province, and its trade wagons carry half as much again |
| **Mountain stronghold** (10) | every castle that stands on a mountain | Troops defending the castle take 15% less damage, and sieges against it go a quarter slower |

These are the numbers after Claude's first balance runs (iron, farmland and horses were too weak next to a trade hub).

- **When it works:** a house holds the province, it isn't occupied, and it isn't besieged (a stronghold works in a siege, of course). Iron and horses also need the territory's castle in the same hands and joined to the province. If not, the card says why.
- **Outlaws and free towns** get nothing from it.
- **It never changes hands with a click.** It belongs to the land. Nothing is bought and nothing is stored in the save, so old campaigns have them at once.

### How it sits with what is there already

A player should meet one thing, not three:

- **Resource** (grain, iron, horses, crystal, timber) stays a small detail in "Province details". Iron, farmland and horses stand where the resource is already the same, so the two never disagree.
- **Province focus** (the paid choice: Commerce, Agriculture and so on) stays as it is and adds up with the specialty. It is always called "focus" on screen, never "specialization" or "specialty".
- **Specialty** is the new word, used only for these five.

### The badge

- Every special province has a round badge on the map with a picture of its own, and a landmark beside it.
- A tap on the badge opens a small card: name, exact benefit, who gets it, working or not and why.
- The tap area is at least 44 px. A tap on the badge never selects or moves an army. An army or lord standing nearer to the finger wins, and while you are giving a march order only the badge itself counts, so orders aren't lost.
- The province screen shows the same.

### Where they are

| Specialty | Provinces |
| --- | --- |
| Iron mines | Ironvale, Whitecliff, Riverhold, Pinebarrow, Blackwater, Sandreach, Ashenbank, Blackbank, Bramblebank, Bronzebank, Greenhaven Reach |
| Fertile farmland | Crowfield, Northmere, Bluefield, Cedarfield, Breakwater, Mistral Vale, Frostmere, Cinderfell, Blacktide, Ember Strait, Stormgate |
| Horse pastures | Frostgate, Emberfall, Southfen, Alderdale, Amberdale, Ashendale, Barleydale, Beechdale, Tidecross, Amber Downs, Vesperhold |
| Trade hub | Greenhaven, Wildmere, High Fen, Glenwatch, Willowbank, Redcliff, Sableford, Ashenfield, Beechcross, Westhook, Ravenrest |
| Mountain stronghold | Kingsrest, Windmere, Marshgate, Hearthwick, Bluecross, Stormcairn, Obsidian Pass, Pearlstrand, Marrowkeep, Flintspire |

## The split

| # | Ticket | Who | Size | Needs |
| --- | --- | --- | --- | --- |
| 1 | The rules: which province has what, all five bonuses for every house, old saves | Claude | Large | Nothing |
| 2 | Landmarks: five models and their map pictures | ChatGPT | Medium, four are made | Nothing |
| 3 | The badge on the map, the card it opens, and placing the landmarks | Claude | Large | 1; 2 for the final pictures |
| 4 | The province screen, the recruit and building cards, Master Orrin's lesson, README | ChatGPT | Medium | 1 and 3 |
| 5 | Rivals want them too; balance of all five; pictures and tests | Claude | Large | 1 |

## Who touches what

- **Claude:** everything named `specialty...`, `mapTap`, and one new call in `drawCampaignLayers` and in `drawProvinceScenery`.
- **ChatGPT:** the texts and rows named in ticket 4, and the new files of ticket 2.
- `drawLivingSettlement`, `drawTerritoryFlag` and the rest of the list in VISUALS.md stay with the visuals series. The gear series (GEAR_AND_DEFENSES.md) goes on by itself. Claude joins the branches later.

## Rules for every ticket

- The game is one file, `index.html`, with no build step. Tests are in `tests/check.mjs` (`npm install`, `npx playwright install chromium`, `npm run check`; `ONLY='name,name' npm run check` runs some of them).
- Branch from the latest `specialties` and open a pull request into `specialties`. Never push to main, never merge, never change repository settings.
- Do only the ticket you were given. **Don't change the version number.** The model ticket doesn't touch `index.html`.
- Original work only. Campaign screens say "troops", never "soldier". Plain ASCII quotes in code, and no libraries.
- Phones first: tap targets at least 44 px, small files. Look at every new screen at 430 by 900.
- `npm run check` must pass. In the pull request say what you changed, how you tested it and what you were unsure about, with pictures.
- Then comment on pull request 59 naming it, for example "Specialty ticket 2 is ready: PR 160".

## Ticket 2 (ChatGPT): the landmarks

Branch `spec-02-landmarks`. You already have four models: iron, horses, trade and mountain. Publish them here and add the fifth.

1. `assets/battle3d/models/scenery/province-iron.glb`, `province-horses.glb`, `province-trade.glb`, `province-mountain.glb` and new: `province-farmland.glb`, a great tithe barn with a windmill, stacked sheaves and a loaded hay cart. It has to look different from the ordinary farms, which many provinces have.
2. Prop rules as in ticket 12 of HOUSE_ART.md: no skeleton, origin on the ground, y up, metres, Meshopt, at most 14,000 triangles and 350 KB each. `House...` materials take the owner's colour; give each landmark one banner or awning in it, so that you can see whose it is.
3. The map pictures in one sheet, `assets/battle3d/still/campaign-specialties.webp` with its mask and `.json`: `iron-0`, `iron-1`, `farmland-0`, `farmland-1`, `horses-0`, `horses-1`, `trade-0`, `trade-1`, `mountain-0`, `mountain-1` (two facings). All five about the same width on the map, at most 8 m across. Add the set to `tools/battle-art/still-sets.mjs`, run the maker for `still/index.js`, and keep the sheet and mask under 200 KB together.
4. **Outlines first:** at 40 pixels wide the five must be told apart without colour: a mine mouth with a headframe, a windmill beside a long barn, a round horse pen with a stable, a market hall with a crane or awnings, a watchtower on a crag.
5. Update `assets/battle3d/README.md`. Pictures in the pull request: the five side by side, large, and at 40 pixels wide on grass, snow and rock.

Don't draw them in the game: ticket 3 does.

## Ticket 4 (ChatGPT): the province screen

Branch `spec-04-province-screen` from the latest `specialties`. The rules and the badge are there; use these and don't write the numbers into any text yourself (they come from `SPECIALTY_RULES`):

- `specialtyOf(i)` gives `iron`, `farmland`, `horses`, `trade`, `mountain` or an empty text for province `i`; `SPECIALTIES[key].name` is its name on screen.
- `specialtyStatus(i)` gives `{works, why}`; `specialtyGives(i)` gives the sentences for the card.
- `specialtyIcon(key, works)` gives the badge as SVG; `openSpecialty(i)` opens the card.
- `specialtySource(p, 'iron')` and `specialtySource(p, 'horses')` give the number of the working province behind a castle, or `null`.
- `recruitDuration(p, k)` and `governorBuildCost(p, 4)` already hold the bonus.

1. **Settlement screen:** one row under the province's name for a special province: its badge, its name, "Working" or "Not working" with the reason, and a tap opens the same card as on the map. Ordinary provinces show nothing.
2. **At the castle that gets the bonus:** one line naming the source, for example "Iron from Ironvale: foot troops +15% health". The recruit cards already show the higher health and the shorter time; the Armory's price is already lower. Say why in the small text, and in the text you get when you hold the button.
3. **Words:** everywhere on screen the paid choice is "Province focus", never "specialization".
4. **Master Orrin** explains specialties once, the first time you own one that works, in two short sentences, and points at the badge.
5. A section in `README.md`.
6. A check in `tests/check.mjs` for the rows, the words and the lesson.

## Tickets 1, 3 and 5 (Claude)

1. The table of places is fixed and tested: one in every territory, one for each house at the start, the right kind of land, and the same in old campaigns.
3. Badge, card, tap rules and landmarks, with a simple stand-in until ticket 2 is merged.
5. Rivals march for a special province sooner than for an ordinary one, most of all for the kind their troops like. Long campaigns with and without specialties are compared, so that no kind is always the best and none is useless.

## Merging

Claude reviews each pull request against its ticket and merges it into `specialties` when the checks pass. `specialties` goes into main only on Mark's word.

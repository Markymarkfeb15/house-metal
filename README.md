# house-metal
## Safety check

`tests/check.mjs` plays the game in a headless browser and checks the things that have broken before:

- version numbers match, and no plain browser pop-ups are used
- the game loads with no errors
- a new campaign starts correctly for every playable house
- several seasons run cleanly as Metal and as Shade, with AI officers inside their limits
- a battle: deployment, weapon cards, group selection, enemy turn and withdrawing
- troop reserves keep their experience and cost half pay
- armies sharing a province stack into one banner when zoomed out, and the list picks the right army
- the AI rerolls its dice each season on Normal and Hard (reloading changes its moves) and stays predictable on Easy
- the research tree: prerequisites, two projects with Grand council, every tech's effect, and AI houses researching on their own
- Arcane studies makes your battle mages 25% stronger and faster to train, and leaves enemy mages alone
- the wizard advisor: lessons complete from real actions, turning him off and on keeps progress, warnings appear, a new player can finish every lesson by tapping only where he points, and his season forecast names exactly the provinces the AI then attacks without changing the campaign
- saves from older versions (in `tests/fixtures`) load with every province owner and lord intact

Run it before pushing a change:

```
npm install
npx playwright install chromium
npm run check
```

It takes about two minutes and ends with "All checks passed" or a list of what failed. It also runs automatically on GitHub after every push (see the Actions tab). Options: `SEASONS=20 npm run check` for longer runs, `ONLY=battle npm run check` to run matching checks only, `CHROME_PATH=/path/to/chrome` to use an installed Chrome.

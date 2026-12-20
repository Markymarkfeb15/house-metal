# house-metal
## Safety check

`tests/check.mjs` plays the game in a headless browser and checks the things that have broken before:

- version numbers match, and no plain browser pop-ups are used
- the game loads with no errors
- a new campaign starts correctly for every playable house
- several seasons run cleanly as Metal and as Shade, with AI officers inside their limits
- a battle: deployment, weapon cards, group selection, enemy turn and withdrawing
- troop reserves keep their experience and cost half pay
- lords cannot lead more than 150 + 25 soldiers per Leadership point
- gold balance: 16 seasons of economy play and of maximum recruiting keep the treasury in the range set by the v0.104.50 rebalance (it fails if market income or troop pay drift back)
- granaries: food above 300 + 150 per Farm level spoils at season end; mercenaries eat double rations; a tournament costs 150 food
- late-game spending: higher-tier gear, drill grounds, Great Works (Grand Arsenal, Royal Roads), mercenary companies and the Grand Tournament charge the right gold and apply their effects
- the wizard advisor: lessons complete from real actions, turning him off and on keeps progress, warnings appear, a new player can finish every lesson by tapping only where he points, and his season forecast names exactly the provinces the AI then attacks without changing the campaign
- saves from older versions (in `tests/fixtures`) load with every province owner and lord intact

Run it before pushing a change:

```
npm install
npx playwright install chromium
npm run check
```

It takes about two minutes and ends with "All checks passed" or a list of what failed. It also runs automatically on GitHub after every push (see the Actions tab). Options: `SEASONS=20 npm run check` for longer runs, `ONLY=battle npm run check` to run matching checks only, `CHROME_PATH=/path/to/chrome` to use an installed Chrome.

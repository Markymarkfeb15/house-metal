# House Metal — online campaign infrastructure

This is the first **infrastructure** step, not a playable online release. Solo mode remains unchanged. A multiplayer room is created with a new campaign at turn zero; it never imports the existing solo save.

The host controls House Metal (house 0). The invitee chooses house 1–9. The server stores campaign state, issues private player keys and a single-use invite, alternates seats, and rejects stale or out-of-turn submissions. Keys are independent of the existing game's local storage. Each successful finish-turn is persisted before confirmation.

## Run
Node.js 20+; no dependencies. 
```
HOUSE_METAL_ROOMS=/persistent/rooms.json PORT=8080 node multiplayer/server.mjs
```
Deploy behind HTTPS with a persistent disk, a single server process, and optionally restrict CORS with HOUSE_METAL_ORIGINS (comma-separated origins, defaults to the existing GitHub Pages origin). Back up the rooms file, keep it private, and add rate limits and quotas before public deployment. The host needs to supply an HTTPS endpoint.

## Remaining game integration
The existing campaign engine treats House Metal as the only human faction. Before exposing the multiplayer lobby, make ownership, resources, hero rosters, turn processing, diplomacy, and tactical battles work for either chosen house; preserve canonical house IDs; skip AI decision-making for both human houses; authorize gameplay commands server-side rather than trusting state snapshots; define direct player-vs-player battle resolution. Wire the lobby and turn lock to the client and test on separate devices. No current campaign save is needed. 

# Speed

**Done, 27 Dec:** tickets 1 to 3 are live as v0.126.2 and ticket 4 as v0.126.3. Ticket 5 needed no work beyond a quicker battle start: 40 fighters ran at 60 frames a second in our test browser. It opens again if big battles stutter on Mark's iPhone.

Mark, 27 Dec: "We need speed improvements big time". Asked where he feels it most on his iPhone: "The map". Kept by the sixth Claude thread. The work happens on the branch `speed` (made from v0.125.9); pull requests go into `speed`, never into main. Main waits for Mark's own yes.

## Rules for every ticket

- Same look, same rules, same balance, same saves. Speed is the only change a player may notice.
- Measure before and after on the same machine, three runs each, and put both numbers in the pull request.
- `index.html` stays under 3 MB (about 6 KB left). New code goes into files under `assets/`.
- Run the checks that touch your files, and add one that would fail if your gain were lost by counting work (calls, repaints), not by the clock: the clock depends on the machine.
- Don't raise the version number; Claude does that when it merges.

## What was slow (v0.125.8, measured 27 Dec)

| What Mark does | What happened | Who |
|---|---|---|
| Zooms the map | The whole landscape was painted again, 2 to 5 seconds, at every step of detail and every season | Claude, ticket 1 |
| Taps, drags, marches, or just looks | Every layer of the map was drawn again, up to four times a second | Claude, ticket 1 |
| Opens the game | 9 s to a still map; over a second of it works out the roads, and much of the rest where scenery fits | Claude 1, ChatGPT 2 |
| Zooms close to a lord | The first 3D lord stops the map for half a second to two seconds | ChatGPT 3 |
| Ends a season | 0.5 to 1.4 s, most of it the rivals' turn | ChatGPT 4 |
| Fights a big battle | Painting is the limit | Claude, ticket 5 |

## Ticket 1 (Claude): a painter for the map

`assets/campaign3d/map-painter.js` and `map-painter-worker.js`. The landscape is painted by a worker that runs the game's own script without its start-up. The roads, villages and castles are kept as a finished picture that is painted in short slices. Only armies, names, weather and highlights are drawn for every frame. Both files, `draw`, `drawCampaignLayers` and the map's scroll and touch handlers are Claude's while this series runs.

## Ticket 2 (ChatGPT): work out the roads and the scenery much faster

**Where:** `mergedRoadGeometry`, `drySettlementSite`, `provinceScenery`, `provinceLocalTrails`, `geographicFieldSites`, `sceneTreeReservations`, `seaLane`, `landWay` in `index.html`; `hmReflowRoad`, `hmLandWay`, `hmSegmentBox`, `hmPointInBox` in `assets/campaign3d/expanded-district-layout.js`; and the helpers they lean on (`pointInPoly`, `reliefSegmentDistance`, `provinceClearance`, `provinceAnchorCandidates`, `sceneWaterDistance`).

**Now:** the first call of `mergedRoadGeometry()` takes 1.1 to 1.3 s, and the first visit to a close view another 0.5 to 1 s for its provinces. Almost all of it is the same distance and inside-the-border tests over long point lists.

**Goal:** at least four times faster, with exactly the same answers. Good ways in: bounding boxes before the full test, flat number arrays instead of point objects in the inner loops, a small grid over the border and water segments, a sorted queue in the searches, and no work done twice.

**Must hold:** `JSON.stringify(mergedRoadGeometry())` with its maps written out, every province's `drySettlementSite`, `provinceScenery`, `provinceLocalTrails` and `geographicFieldSites`, and every sea lane are byte for byte what v0.125.9 gives, for a new campaign and for the historical saves in the tests. Put the hashes from v0.125.9 in the new check. If exact answers can't reach the goal, stop at what they can and say so; don't round.

Branch `speed-02-roads`, pull request into `speed`.

## Ticket 3 (ChatGPT): 3D lords that appear without a stop

**Where:** `assets/campaign3d/renderer.source.js` and its bundle, nothing else.

**Now:** the first close look at a lord loads the renderer and a model of 2 to 3 MB, builds the light and compiles the materials inside one map frame. In Safari's engine one lord held the map for 0.5 to 1 s, twice.

**Goal:** no single step of loading or first drawing holds the page for more than about 50 ms. The painted small picture (`drawMapLord`) stays until the live lord is truly ready, then the live one takes its place.

Ways in: `renderer.debug.checkShaderErrors = false` in the shipped bundle, `renderer.compileAsync` before `onReady`, the environment light made once ahead of need and in a step of its own, the walk over every vertex for the feet stored in the manifest instead of worked out on the phone, and one model at a time with a frame between the steps. Keep the look, the feet on the ground, the budgets in `cache-policy.mjs`, the lost-context fallback and the public functions the map calls.

Branch `speed-03-lords`, pull request into `speed`.

## Ticket 4 (ChatGPT): a quicker end of the season

**Where:** `advance`, `enemySeason` and what they call: `rivalPlan`, `rivalThreat`, `rivalNeed`, `rivalRefreshGoals`, `rivalLordFor` and `ensureRivalLords`, `aiRegimentMass`, `rivalRoute`, `mountainPassNetwork`, `armiesAt`, `moveCost`.

**Now:** 0.4 to 1.4 s in our test browser. The same lords, armies and passes are looked up again hundreds of times in one turn. (`newHouseRoster` is already remembered on `speed`.)

**Goal:** half the time or less, with the same game. Remember answers for the length of one turn and forget them the moment something they depend on changes.

**Must hold:** from the same seed, 24 seasons played by the checks' own `hm.seasons` give the same `S`, byte for byte, as v0.125.9, for Metal and two other houses. Put that in the new check with stored hashes.

Branch `speed-04-season`, pull request into `speed`. Start it after tickets 2 and 3.

## Ticket 5 (Claude): big battles

Measured and planned after ticket 1.

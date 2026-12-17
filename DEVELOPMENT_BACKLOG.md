# House Metal — Development Backlog

Last updated: 2026-12-17 (v0.103.3). Preserve current campaign saves; no economy expansion or dragons. These are the numbered requests carried over from the original development backlog conversation. Proposed concepts are not approved for implementation.

| ID | Status | Requested upgrade |
| --- | --- | --- |
| 001 | Implemented | Replace accepted bounty exclamation-point markers with a charcoal hexagon, aged gold double border, ivory skull, crossed double-bladed war axe and spiked mace; scale with map zoom. |
| 002 | Implemented | Widen the southwest crescent, shape two natural asymmetrical peninsulas, and make its offshore island a usable province. |
| 003 | Implemented | Swap Jeff / House Stone with an AI house on the eastern island for new campaigns. House Raven moves southwest. Preserve established campaigns. |
| 004 | Implemented | Near-square battlefield deployment zones, scaled to regiment counts and terrain. Keep ranged units sheltered and no opposing-zone overlap. |
| 005 | Implemented | Bounty completion notification showing emblem, completing lord, rewards, removal of active marker, event history, and victory sound. |
| 006 | Implemented | Soldiers wear stronger house colors and painted chest/tabard, shield and saddlecloth insignias on battle maps. Metal bears, Stone gold lions and Char red suns; brigands retain distinct unmarked gear. |
| 007 | Implemented | New textured battlefield models for all 12 permanent lords of Metal, Stone and Char, using the brigand heroes' detailed art direction. Generic procedural AI commanders remain unchanged. |
| 008 | Implemented | Mark's open-faced Minotaur helm with two curved bull horns exposes his eyes, nose, mouth and beard in both the battlefield sprite and 3D campaign map model. |
| 009 | Implemented | House Metal lavender bear, House Stone gold lion, House Char red sun: shared emblems on lord/army and territory flags, castle roof standards and gate plaques, campaign lord equipment, tactical badges, faction selection, province panels, royal council, dynasty/diplomacy and captured standards. Existing troop/lord artwork preserved. |
| 010 | Implemented | Send surplus stationed troops to another friendly province through a season-based transfer queue; route/ETA preview, roads, mountain passes, sea crossings and blockades, hostile-route warnings and automatic rerouting, veteran XP, save persistence, and local recall. Standing garrisons remain behind; transit troops retain standard pay/food obligations. |
| 011 | Implemented | Verified Mark (Metalhold), Jeff (Stonehold on eastern island), Tyler (Charhold), each with four correct permanent lords, five starting provinces, unique faction rosters and isolated local campaign state. House picker shows saved season, province count and treasury. Hardened switching, corrupt-save handling and stale or absent active snapshot recovery; older Stone campaigns retain their existing southwest seat. |
| 012 | Implemented | Replaced 407 internal province borders, including 37 formerly two-point straight edges, with irregular shared meandering boundaries; particularly reshaped the northern peninsula. Original 197 provinces, coastlines, centers, territory membership, land/sea adjacency, and campaign ownership remain intact. |
| 013 | Implemented | Rebuilt the large southeastern mountain as an irregular branching ridge system with a prominent summit, asymmetric spurs, gradual green foothills, variable rock and snow shading, and connected valleys. Shared height field drives mesh and castle perches. Existing terrain, province borders, road connections, passes and saves preserved. |
| 014 | Implemented | Original lavender war-bear on a plum shield with a metallic steel bezel and legible HOUSE METAL title. Added opaque 180px Apple touch icon, 192/512px web app icons, 32px favicon, app title metadata and standalone web app manifest. Existing campaign storage and game rules unchanged. |
| 015 | Pending | Recovering player and AI lords return with a small house-appropriate understrength troop contingent. |
| 016 | Design requested | Redesign Braxton's specialty and mastery paths; current Shieldwall / Bastion / Counterguard are not satisfying. Mark liked both Iron Champion and Sentinel. Explore a champion + sentinel specialization with two distinct paths; finalize mechanics before changing mastery. |
| 017 | Idea — discussion | Explore expanding permanent lord rosters beyond four, with distinct characters and meaningful recruitment, progression and AI parity. Do not change rosters until agreed. |

## Design candidates (unapproved)

- Braxton as Iron Champion / Sentinel (both directions liked by Mark): one mastery path for duels and counterattacks, another for intercepting attacks and rescuing allied regiments. Exact mechanics pending.
- Earn additional permanent lords through campaign milestones, alliances, sworn service, or legendary encounters; preserve distinguishable roles and avoid free army spam.
- Lord rivalries, battle scars and titles; meaningful relationships and rematches.
- More deliberate diplomacy, including sending envoys and making player-initiated truce proposals.
- Distinct tactical objectives, night ambushes, holding passes, rescuing allies, and breakouts, with maps generated for the objective.
- A war journal with turning points, personal lord achievements, and campaign history.

## Verification

- v0.102.1: bounty marker rendering code and marker-behavior checks.
- v0.102.2: geometry connectivity, province-center validation, and save-position migration checks.
- v0.102.3: three playable faction starts, original troop totals for swapped houses, and legacy layout compatibility.
- v0.102.4: 160 generated battle scenarios / 320 opposing deployment footprints; no capacity, overlap, or invalid-spawn test failures. Existing initialized tactical saves remain unchanged.
- v0.102.5: tested eligible bounty payout, multi-contract notice, repeat/withdrawal/loss/ineligible-raid guards, correct gold and XP, history, persistent notice queue and dismissal.
- v0.102.6: 84 revised transparent troop sprites across 12 houses and 7 types; decoded and visually inspected at tactical scale, unchanged image bounds, brigand assets unchanged; 339 passing faction-routing assertions across Metal, Stone and Char campaigns, including unknown-house fallbacks. All scripts parse.
- v0.102.7: visually inspected 12 transparent 320px lord sprites at battlefield scale; isolated alpha gutters verified, existing portraits and brigands retained; 150 passing hero/rival/portrait/markup routing assertions across all three campaigns; open-face Minotaur geometry rendered with the actual campaign canvas functions from the front and map angle; both scripts parse, save routines unchanged. Generic non-playable-house procedural lord art remains unchanged.
- v0.102.8: 36 passing canonical faction, device and cached image routing assertions across the three playable campaigns; actual canvas map flag, 3D castle and three lord model render tests inspected; both inline scripts parse, save routines and existing sprite atlases unchanged. Release meta tag, visible badge and refresh checker now match.
- v0.102.9: tested timed adjacent and five-edge routes, all three player faction IDs, save/reload and veteran XP, no duplicate arrivals, reserve and quantity validation, siege/occupation/enemy/pass/blockade barriers, cut-off retreat/loss, local recall, and continued transit upkeep. Both inline scripts parse. Release meta, visible badge, and refresh checker agree.
- v0.103.0: 84 campaign start, season advancement, faction roster, army readiness, saves and reset isolation assertions; 21 storage-failure, corrupt slot, stale/missing active snapshot and legacy Stone assertions. Generated tactical encounters using each faction's actual battle initialization; Char marched through Redscar Harbour and Cinderfell to reach the frontier. Timed troop transfer records remained isolated across all three campaigns. Both inline scripts parse; version meta, badge and refresh checker match. Test environment used simulated browser DOM/canvas and local storage; actual mobile rendering not verified.
- v0.103.1: before/after geometry rendering inspected; 258,129 sampled map points, no added/lost land or overlap; total land area unchanged within floating-point tolerance, all 197 province centers inside their polygons, no new polygon self-intersections or edge crossings. Original adjacency, coastline and sea links byte-identical. 33 migration checks across Metal, Stone and Char retain treasury, turns, armies, terrain, ownership, transfer XP/queue and valid markers; markers outside new boundaries return to a valid default location in the same province. Existing three microscopic edge crossings elsewhere in the baseline are unchanged. Both inline scripts parse.
- v0.103.2: rendered and inspected before/after massif art with the actual canvas mesh functions, including overview, close zoom and winter; verified 66 checks across Metal, Stone and Char, including unchanged province terrain, 74 open passes, 900 directed move costs, army/treasury state and valid mountain castle placement. Geometry data unchanged; both inline scripts parse. Mesh cached by zoom tier; release metadata matches.
- v0.103.3: inspected native rounded-mask mockups at 480, 180, 90 and 60 pixels; verified all four PNG files decode at the specified square dimensions and are opaque RGB; validated manifest paths, document metadata, both inline scripts and synchronized release version. Existing installed icons may remain cached by iOS; no campaign storage logic changed.
- iPhone/live rendering and deployment should be checked by playtesting.

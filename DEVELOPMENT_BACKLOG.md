# House Metal — Development Backlog

Last updated: 2026-12-17 (v0.104.1). Preserve current campaign saves; no economy expansion or dragons. These are the numbered requests carried over from the original development backlog conversation. Proposed concepts are not approved for implementation.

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
| 014 | Implemented | Revised per Mark's preference: a large silver-lavender HM monogram on a deep plum brushed background, framed with a double engraved metallic lavender rim and discreet corner flourishes, without a bear, shield, or extra lettering. The app remains titled House Metal. Opaque 180px Apple touch icon, 192/512px web app icons, 32px favicon and standalone manifest; saves unchanged. |
| 015 | Implemented | After serious defeat recovery, permanent player and AI lords with fewer than 20 surviving soldiers regain a small retinue up to 20 total, using their house’s troop mix within Leadership slots. Surviving soldiers and lord progression remain intact, recruits have zero veteran XP, and a returning lord without an army forms one at a safe friendly settlement. No duplicate rewards or spawn during captivity, tactical battles, sieges, occupation or loss of all friendly land; minor wounds and officers are unchanged. Active serious recoveries in older saves are supported. |
| 016 | Implemented | Mark finalized all 12 permanent lords’ specialties and 24 mastery paths. Added the approved player and named rival combat effects, persistent AI paths, level 3/5/7 mastery ranks, combat labels and Blood Price command, saved tactical statuses, and migration of retained/replaced mastery paths without resetting experience. See the finalized roster below. |
| 017 | Core shipped v0.103.8; v0.103.9 Leadership cap; v0.104.0 stat overhaul — follow-up verification and AI parity pending | Expand commissioned officers (not permanent lord rosters). Lieutenants: max 40 soldiers / 1 troop type; captains: 65 / 2; generals: 100 / 3. Attach officers and their own detachments to permanent lords; independent officer engagements are auto-resolve only. Add distinct player-lord, player-officer, enemy-lord/main, enemy-officer tactical phases and autonomous campaign standing orders. Preserve original 12 permanent lords, existing saves and veteran experience; apply equivalent rank restrictions and officer systems to AI. See DEV-017 design below. |
| 018 | Implemented v0.104.1 | Minimize and restore the campaign map's upper-right zoom/settings panel. The compact row keeps previous/next province and the province name/inspection accessible, preserves zoom and pan, closes open settings, and remembers the device's UI preference independently of campaign saves. |

## Design candidates (unapproved)

- Lord rivalries, battle scars and titles; meaningful relationships and rematches.
- More deliberate diplomacy, including sending envoys and making player-initiated truce proposals.
- Distinct tactical objectives, night ambushes, holding passes, rescuing allies, and breakouts, with maps generated for the objective.
- A war journal with turning points, personal lord achievements, and campaign history.

## DEV-016 — Finalized lord roster

Each lord has one base specialty and a choice of two permanent mastery paths (ranks at LV 3/5/7). Listed rank bonuses are ordered I/II/III. Both playable and AI named lords use these rules; AI commanders retain their existing command-regiment representation, use the lord's personal weapon style, and choose a path automatically at LV 3.

| House | Lord | Specialty | Path I | Path II |
| --- | --- | --- | --- | --- |
| Metal | Mark | Warlord — 4% attack per nearby engaged allied infantry regiment, max 12%. | Iron Vanguard — nearby allied assault infantry +6/10/14% damage. | War Marshal — coordinated infantry attacks from different sides in the same round +8/12/16% damage. |
| Metal | Hannah | Battleweaver — magic reduces target attack by 10%, nearby allies gain 5% resistance through opposing turn. | Sanctuary — nearby allies take 6/10/14% less damage. | Stormcaller — 10/20/30% magical splash damage. |
| Metal | Reuben | Momentum — 4% attack per consecutive victory, max 12%, lost on defeat. | Marauder — flank/rear +10/20/30% damage. | First Blood — first attack +20/30/40% damage. |
| Metal | Braxton | Thorns — +20% counterattack damage and +10% against lords. | Iron Champion — additional +10/20/30% against lords. | Blood Debt — each hit received empowers next direct attack by 6/10/14%, max 3 stacks. |
| Stone | Jeff | Royal Guard — infantry with 20+ veteran XP gain +5% attack and 10% resistance. | King’s Blade — adjacent allied infantry empower his melee attacks +10/20/30%. | Lion’s Pride — allied infantry kill grants nearby allied infantry +6/10/14% attack through next round. |
| Stone | Alicia | Deadeye — +15% bow damage from at least 2 tiles. | Eagle Eye — +1 range and +5/10/15% long-range damage. | Rapid Fire — first shot each round follows up against surviving target for 15/25/35% damage. |
| Stone | Granite | Harden — 15% damage resistance. | Earthshaker — 10/20/30% splash damage around melee target. | Colossus — +8/15/22% attack with at least 3 enemies within 2 tiles. |
| Stone | Tavian Stoneward | Iron Guard — Tavian and adjacent braced infantry take 15% less frontal melee damage. | Impaler — +10/20/30% damage against advancing enemies. | Skewer — enemy directly behind melee target takes 20/35/50% damage. |
| Char | Tyler | Warborn — +3% per completed battle round, max 15%. | Hammerfall — full normal damage and one-tile knockback; +10/20/30% damage if blocked. | Ravager — 10/15/20% lingering damage next round. |
| Char | Vorrak Ironskull | Skullcrusher — +15% against armored, shielded or braced targets. | Overhead Smash — +15/25/35% damage when attacking without moving. | Executioner — +15/25/35% damage when target below 30% health. |
| Char | Nyra | Bloodwarden — magical lifesteal 15% of damage. | Siphon — total lifesteal 20/30/40%. | Blood Price — optional 5% max HP sacrifice for next attack +15/25/35% damage. |
| Char | Garrick | Deathless — survives one fatal hit per battle at 1 health. | Death’s Door — +15/25/35% attack after Deathless for remainder of battle. | Rearguard — once per round adjacent attacker hitting ally receives a 30/45/60% damage retaliation. |

Compatible legacy path IDs (Mark Iron Vanguard, Hannah Sanctuary/Stormcaller) retain their ranks. Retired paths reopen for selection at the current level; existing XP, equipment, troops and save slots are unchanged. The combat forecast shows primary damage/counterattack and identifies that follow-up effects resolve during combat. Named AI lords use their own weapon even if the command regiment's troop type differs; troop distribution remains tied to the original regiment. Special damage modifiers are multiplicatively combined with safety caps; reactions and splash do not recursively trigger themselves.

## DEV-017 — Officer command and autonomous detachments (core shipped; follow-up pending)

Mark clarified that this request is about lieutenants, captains and generals, not expanding the original twelve permanent lords.

### Approved hard caps

| Rank | Maximum soldiers | Maximum troop types |
| --- | ---: | ---: |
| Lieutenant | 40 | 1 |
| Captain | 65 | 2 |
| General | 100 | 3 |
| Permanent lord | Existing limits | Existing Leadership-based limits |

These are headcount and distinct troop-type limits for each officer's attached or independent detachment, with AI parity. Existing officer armies above a new limit retain their soldiers and veteran XP; they must reduce to the new cap before adding any troops. Promotions raise both caps automatically.

### Agreed direction

- Officers can be paired with a lord, command their own assigned soldiers, detach with those soldiers, and reunite with the lord. No duplicated units or free troops. Assign/reassign soldiers from the lord's retinue or friendly garrisons, preserving veteran experience; no troop transfers in an active tactical battle.
- A permanent lord is required on the player's side for a manually controlled tactical battle. Independent officer-only engagements are auto-resolved, on attack or defense. Officers attached to a lord participate in the lord's tactical battle.
- Tactical round order: (1) player manually controls the lord and directly commanded units; (2) friendly officers automatically command their own regiments; (3) enemy lord/main army acts; (4) enemy officers act. Skip empty phases. Each unit has exactly one commander and acts once per round. Save and resume phase/order progress.
- Campaign standing orders: reinforce a specified lord and join their command; attack hostile provinces where the officer has a favorable advantage; pursue accepted bounties; defend a province; patrol; scout; raid; replenish from a friendly garrison; hold position. Officers follow normal movement, supply, ownership, siege, and campaign restrictions. No unauthorized war declarations. Report completed, failed or blocked orders; permit cancellation or retasking. Execute after the player's manual actions during season advancement.
- Recruitment methods confirmed below. Keep unique officer portraits, figurines, names, gear and experience. No economy expansion or permanent-lord roster expansion.
- Apply equivalent officer limits and tactical/campaign behavior to AI, while preserving its existing named permanent lords and army counts.

### Confirmed recruitment methods

1. **Military academy:** retain existing 300 G commission and one-season training, with academy capacity and prerequisites.
2. **Battlefield distinction:** distinguished veteran regiments can produce named lieutenant candidates.
3. **Bounty rewards:** eligible completed bounty contracts can produce recruitment candidates.
4. **Local militia commanders:** completing control of an entire territory can reveal a distinguished local commander available for commissioning.
5. **Prisoner rescue:** a successful capture of a castle belonging to a hostile enemy noble house may reveal an imprisoned officer candidate. Exclude neutral, unclaimed, and brigand castles/strongholds; no repeated reward for the same rescue event.
6. **Frontier expeditions:** exceptionally remote, difficult-to-reach expedition sites can yield officer candidates. Their routes must remain achievable through normal map connections, but require meaningful travel, such as mountainous passes, distant islands, or far-flung frontier territory. Avoid easy opportunities near friendly castles. Exact route-cost threshold, encounter difficulty, generation frequency and recruitment costs for new event methods are tuning decisions.

New recruits enter the officer system, not the permanent lord roster. Captains and generals are earned through promotion. Recruitment does not create free army detachments.

### Confirmed promotion merit

| Engagement | Victory credit | Battle XP |
| --- | ---: | ---: |
| Independent ordinary victory | 1.0 | 100% |
| Victory while serving under a lord | 0.5 | 50% |
| Present but no meaningful participation | 0 | 0% |
| Independent hard-fought victory | 1.5 | 125% |

Captain requires level 3, 3 victory credits and at least one independent victory. General requires level 5, 8 victory credits, at least three independent victories since promotion to Captain, and one independently won hard-fought or siege victory. Award once per eligible engagement, including auto-resolved officer battles. Do not let lord victories carry inactive officers to high rank; preserve existing officer levels and ranks during migration.

### v0.103.8 implementation and follow-up

- Shipped hard troop and troop-type limits, legacy over-cap reduction-only behavior, new merit/XP and promotion thresholds, officer roster/portraits, separate detachments with parent lord assignment, veteran-preserving transfers, independent auto-only battles, tagged tactical regiments and exact casualties, friendly officer automation before the enemy and enemy officer automation after its main army, persisted phase completion, standing orders, six player recruitment routes, and AI academy commissions, rank caps, orders, portraits and merit.
- New event candidates require a safe academy slot; one-season training has no recruitment fee. Frontier sites are selected from reachable mountain/coastal locations at least eight movement-cost points from friendly castles when surveyed; prisoner rescues are restricted to eligible captured enemy-house castles. The rescue chance is initially 65%; these are balancing defaults, not final tuning.
- Existing officer wins are provisionally treated as historical independent credit at migration because older saves do not store participation context. Existing rank, level, equipment and troops remain intact.
- Follow-up: extend AI event-based candidate recruitment beyond academy commissions and persist defeated AI officer careers separately from their army objects. AI campaigns use their existing broader planning system and attach/reinforce/attack logic, rather than the complete player standing-order selector. Verify edge cases in AI siege/attached auto-resolve and old active tactical saves, test live iPhone layout and tune recruitment and field strength.

### v0.103.9 — Leadership-based officer attachments

- Each permanent lord commands a maximum of 1 attached officer at Leadership 1–5, 2 at Leadership 6–8, or 3 at Leadership 9+. Effective player Leadership includes class, equipment and discipline modifiers; rivals use their existing Leadership stat. Rank does not change how much attachment capacity a single officer consumes.
- Applies to manual pairing, joining, autonomous reinforcement and rival attachment, with the same tactical attachment limit. Several independent armies already defending one settlement remain distinct local defenders, not attachments to one lord.
- Lords and the officer roster show used/max slots and the next Leadership threshold. Officers assigned to a full lord wait for a command slot; excess attachments in legacy campaigns detach into independent armies with all existing troops and veteran XP preserved. In-progress tactical saves remain undisturbed.
- Starting Metal limits: Mark 3, Hannah 2, Reuben 2, Braxton 1.

### v0.104.0 — Hybrid stat progression and commander combat (approved)

- Every new level grants two distinct automatic stat increases and one freely allocated stat point. Automatic pairs are drawn without replacement using character-specific weights (35/25/20/10/10), excluding the previous level's unordered pair; deterministic career/level seeding prevents refresh rerolls. Unspent player points accumulate. Enemy lords and AI officers use the same automatic growth, with their choice allocated according to their character profile.
- Natural primary/secondary aptitudes: Mark Leadership/Strength; Hannah Skill/Leadership; Reuben Speed/Strength; Braxton Defense/Strength; Jeff Leadership/Defense; Alicia Skill/Speed; Granite Defense/Strength; Tavian Skill/Defense; Tyler Strength/Leadership; Vorrak Strength/Defense; Nyra Skill/Speed; Garrick Defense/Leadership. Officer growth weights reflect troop specialization; other rival lords have role-based weights.
- Existing player stats, ranks, mastery, equipment and XP remain intact. Existing rivals retain their Attack, Defense and Leadership, gaining baseline Speed/Skill with modest historical level scaling. Old AI officer careers that lacked personal stats receive deterministic level-appropriate stats. Old levels do not yield retroactive allocatable points, avoiding duplicate growth; active pre-update tactical battles retain their old combat rules.
- Strength retains raw damage and adds 1.5% armor penetration per point (up to 30% of eligible mitigation), plus a small attack bonus against armored normal regiments. Skill determines hit chance and a 2% critical chance per point (capped at 30%, 1.5× damage) and strengthens counters 2% per point (max 30% above the existing counter coefficient). Commander hit chance is clamp(85 + 3 × (attacker Skill − defender Speed), 50, 95) percent. Ordinary troops use fixed Skill/Speed 6 when facing a commander; ordinary-regiment vs ordinary-regiment attacks retain their established hit rules.
- Speed does not affect movement. A commander with a 4–7 Speed advantage may make one immediate follow-up for 50% normal damage; at 8+ advantage, 75%. Follow-ups roll accuracy independently without a fresh critical or recursive mastery activation, and require a surviving target still within weapon range. Only one Speed follow-up per round; existing Rapid Fire remains a separate mastery. Defense retains HP/resistance; AI commanders are represented by command regiments, not extra soldiers.
- Leadership retains +0.9% army attack per point, troop-type and officer limits; additionally reduces morale loss by 1.5% per point (max 25%), adds one morale point to rally effectiveness per Leadership (max +15), and adds up to four morale recovery points per round/season. Attached officer contingents receive +0.5% attack per parent Leadership (max 10%); tactical support requires the paired lord still active. Troop ownership and officer limits remain separate.
- Character and officer panels display growth weights, saved point balances, allocation buttons, and prior automatic growth; attack forecast displays hit, on-hit critical and possible follow-up/counter chances. Combat log and impact display distinguish misses and criticals. Tactical random roll state is saved and forecasts do not consume rolls. Initial tuning for crits, penetration, counter scaling, morale and officer support is intentionally subject to live playtesting.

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
- v0.103.4: revised the icon to the requested minimal HM monogram; visually tested at 470, 180, 90 and 60 pixels under a rounded mask. All four PNG dimensions and opacity verified, cache-busted icon references, both inline scripts parse. Existing saves and mechanics are unchanged; installed iOS shortcuts may retain the previous icon.
- v0.103.5: per Mark, added a fine double metallic border and corner flourishes to the HM monogram; inspected at 470, 180, 90 and 60 pixels, verified all four PNG dimensions and opaque RGB. The app title, campaign saves and rules remain unchanged.
- v0.103.6: 328 passing assertions across all three playable campaign configurations and all rival house slots: recovery timer, house-specific composition, Leadership limits, existing army IDs and survivor/veteran XP preservation, no repeat after save/reload, capture/release, safe-return restrictions, active recovery migration and minor wound exclusion. Normal season advancement verified with a real Mark defeat/recovery and local save. Both inline scripts parse.
- v0.103.7: 399 passing automated combat, rank, identity, AI, and save-migration assertions across Metal, Stone and Char; all 24 mastery paths tested for player/AI behavior, including alternate-weapon AI command regiments, full-damage knockback/open and blocked, lingering wounds, range, pierce/splash, blood price, lifesteal, deathless, reaction guards, preserved XP and one permanent path selection. Actual generated tactical battles advanced one enemy round and one campaign season for each playable house under a mocked browser/animation environment. Both inline scripts parse. Live iPhone feel and balance remain to be playtested.
- v0.103.8: 126 automated assertions across Metal, Stone and Char using simulated DOM/canvas/localStorage: hard troop and type caps, legacy reduction, transfer conservation and veteran XP, attachment, individual tactical squad IDs and exact survivors, merit and duplicate-award guard, frontier and neutral rescue exclusion, roster output, phase progression/resume, replenishment, AI academy recruitment and rank limits, AI migration isolation and merits, and season advancement. Both inline scripts parse. Live iPhone and the AI parity items listed above remain unverified.
- v0.103.9: 84 passing simulated campaign assertions across Metal, Stone and Char: thresholds, manual pairing and join restrictions, tactical cap, UI, Leadership progression, waiting orders, overflow migration, troop/XP conservation, active tactical save preservation, persisted state and rival parity. Both inline scripts parse. Live mobile layout remains unverified.
- v0.104.0: 655 automated assertions (615 progression/combat/AI/compatibility, 30 statistical roll distributions, full tactical rounds and season progression, 10 Rapid Fire and Hammerfall integration) across Metal, Stone and Char. Verified two distinct weighted automatic points, nonrepeat, persistent free allocation, AI growth, officer power, accuracy floors/ceilings, criticals, follow-up limits, armor, rally and morale, no Speed movement change, no repeat saved roll, ordinary-regiment hit rules, pre-update tactical compatibility, plus both inline scripts parse. 6,000 simulated hit rolls exercised. Live mobile presentation and balance remain unverified.
- v0.104.1: 87 automated assertions across Metal, Stone and Char with simulated DOM/canvas/localStorage, covering minimize/restore, accessibility labels, saved UI preference, retained province navigation, wraparound, no unintended march order, tactical guard, zoom/pan preservation, and unchanged campaign state. Both inline scripts parse. Browser layout verification could not run because the local Chromium binary was unavailable; live iPhone playtesting remains pending.
- iPhone/live rendering and deployment should be checked by playtesting.

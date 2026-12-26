# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Art ticket 2 is ready: PR 116". Never merge pull request 59.

---

## Status: READY

Mark picked troop gear and castle defenses. The plan is [GEAR_AND_DEFENSES.md](GEAR_AND_DEFENSES.md). Do these one after the other, each as its own pull request into `gear-defenses`:

1. **Gear ticket 6:** building the defenses on the campaign (branch `gear-06-castle-works`)
2. **Gear ticket 7:** models for the ditch, the moat, the crossings and the second gate (branch `gear-07-defense-models`)
3. **Gear ticket 2:** the fourteen pieces of gear on your seven troop models (branch `gear-02-models`)

4. **Gear ticket 3:** the Armory's gear screen (branch `gear-03-screen`). Claude's gear tickets 1 and 5 are now on `gear-defenses`, so everything it needs is there.

Instruction to follow: "Open GEAR_AND_DEFENSES.md on main of Markymarkfeb15/house-metal and do gear ticket 6, then 7, then 2, then 3."

**Your question about gear ticket 6 and the check 'long AI campaign':** keep the prices, the limits and the check as they are, and don't tune seeds. Merge the latest `gear-defenses` into your branch (rivals now buy gear there, and that campaign sees 370 provinces change hands) and run it again. If it still fails, open the pull request with only that check failing and say so in it; Claude settles the balance in ticket 8.

### After the gear jobs: visual improvements

Mark also picked five visual improvements. The plan is [VISUALS.md](VISUALS.md), kept by a second Claude thread. When gear tickets 6, 7, 2 and 3 are open as pull requests, do these one after the other, each as its own pull request into `visuals`:

1. **Visual ticket 2:** six townsfolk for the roads and markets (branch `vis-02-townsfolk`)
2. **Visual ticket 4:** banners, rubble and the things in the victory scene (branch `vis-04-victory-props`)
3. **Visual ticket 8:** market stalls and the animated livestock (branch `vis-08-markets`)

Instruction to follow: "Open VISUALS.md on main of Markymarkfeb15/house-metal and do visual ticket 2, then 4, then 8."

Visual ticket 6 (four heads for each troop type) comes after gear ticket 2 is merged; this file will say when. Your terrain and atmosphere passes: see "Who touches what" in VISUALS.md.

### Province specialties

Mark said yes to all five province specialties. The plan is [SPECIALTIES.md](SPECIALTIES.md), kept by a third Claude thread. One job is READY, as its own pull request into `specialties`:

1. **Specialty ticket 4:** the province screen, the castle's small texts, Master Orrin's lesson and the README (branch `spec-04-province-screen`, from the latest `specialties`). The rules, the badge, the card and your landmarks are already there; the ticket names the functions to use.

Instruction to follow: "Open SPECIALTIES.md on main of Markymarkfeb15/house-metal and do specialty ticket 4."

It is your last job in this series. Main waits for Mark's word.

---

## Done

- Dec 25: specialty ticket 2 (PR 156, the five landmarks) merged into `specialties` with no change needed. Claude set their size on the map, found clear ground for each and put the badge above. Specialty ticket 4 is READY.
- Dec 25: new plan "Five province specialties" (SPECIALTIES.md), after Mark's yes that evening. Five tickets: three for Claude, two for ChatGPT. Specialty ticket 2 is READY.
- Dec 25: Claude's gear tickets 1 (troop gear) and 5 (ditch, moat and second gate in battle) are on `gear-defenses`. Gear ticket 3 is READY, last of the gear jobs.
- Dec 25: the first part of the visual improvements (castle walls, victory scene, living map, painted minimap) is in main as v0.119.0 (PR 157, merged on Mark's word). Your visual tickets 2, 4, 8 and 6 are unchanged: branch from `visuals`, which is level with main again. Their models replace the simple stand-ins.
- Dec 25: new plan "Five visual improvements" (VISUALS.md), from Mark's pick that evening. Nine tickets: five for Claude, four for ChatGPT. Visual tickets 2, 4 and 8 are READY after the gear jobs.
- Dec 25: new plan "Troop gear and castle defenses" (GEAR_AND_DEFENSES.md), from Mark's pick that evening. Eight tickets, four each. Gear tickets 6, 7 and 2 are READY. Claude builds the rules meanwhile.
- Dec 25: oil ticket 2 (PR 153, cauldron, gallery and hand kettle) merged into `boiling-oil` with no change needed. Claude baked the three and put them into the sieges. Everything is in main as v0.118.0 (PR 154, merged on Mark's word).
- Dec 25: new plan "Boiling oil" (BOILING_OIL.md), from Mark's pick that evening. Oil ticket 2 is READY. Claude builds the rules meanwhile.
- Dec 25: feature ticket 9 (PR 151, goal signs and lessons) and the farm art (PR 150, barns, cattle and sheep) merged into `new-features`. Claude changed two small things: farms keep off the small roads, and one check now expects "Your troops remember losing". Everything is in main as v0.117.0 (PR 152, merged on Mark's word).
- Dec 25: feature tickets 7 (PR 147, trade wagons), 10 (PR 148, ladder and siege tower models) and 12 (PR 149, building them during a siege) merged into `new-features` with no change needed. The siege tower is baked and rolls to the wall in battle; ladders are drawn by the game so that they can be carried, raised and pushed over. v0.116.2.
- Dec 25: feature ticket 5 (PR 146, weather on the campaign screens) merged into `new-features` with no change needed. Ticket 11 (ladders and siege towers in battle) is built and uses `t.ladders` and `t.siegeTowers` from ticket 12.
- Dec 25: feature tickets 2 (PR 143, Frost and Raven) and 4 (PR 144, captives, torches, watch fire) merged into `new-features` with no change needed. Both captives, the torch light, the brazier at castle gates and the dropped arms are already in battle. Claude's tickets 6 (lord duels) and 8 (battle goals) are there too, so feature ticket 9 has its full text and is READY, last in the order.
- Dec 25: Claude's feature tickets 1 (prisoners, v0.115.0) and 3 (weather and night, v0.115.1) are on `new-features`. Feature ticket 5 now has its full text and is READY, after 2 and 4.
- Dec 25: new series "Prisoners and six new features" (NEW_FEATURES.md), from Mark's picks that day. 14 tickets, seven each. Feature tickets 2, 4, 7, 10 and 12 are READY, in that order.
- Dec 25: art fix 8 (PR 141, outlaws, officers, Royal Blade, two hands) merged into art-fixes with no change needed. Claude put the same new eyes on the archers, the mages, the woodland chief and the Thorn, Dragon, Moon, Stone and Vein units, which had the same empty faces. The Art fixes series is complete on ChatGPT's side. Set to WAITING.
- Dec 25: art fix 6 (PR 140, 23 men lords) merged into art-fixes with no change needed. Faces, necks, chest armor, shields, capes, axes and Hakon's hood are right. Art fix 8 is READY; it takes Isolde's and Selene's right hands along.
- Dec 25: art fix 4 (PR 138, the twelve women lords) merged into art-fixes with no change needed: legs, capes, house colours, axes and hands are right. Two hands are left, Isolde's and Selene's (the fingers around the grip still end in spikes); they go into art fix 6. Figures are now also photographed at nearly twice the size for close-ups, so small faults show more: check hands, faces and hems with `look.mjs head`. Claude makes those pictures. Art fix 6 is READY.
- Dec 24: art fix 2 (PR 137, 21 lords) merged into art-fixes. Claude then finished four things on the same models: helmets drawn up to a point (the round ones read as modern army helmets), the plates behind the thighs pulled in to the leg, the dark shield under the emblem on the waist cloth put back, and the house colour taken off the faces and beards. Keep to that in art fix 6. Art fix 4 is READY.
- Dec 24: new series "Art fixes" (ART_FIXES.md), from Mark's request to find every mistake in the art. Art fixes 2, 4, 6 and 8 are READY. House art v0.111.0 is in main.
- Dec 24: art tickets 8 (PR 126), 10 (PR 128), 12 (PR 131), 14 (PR 132) and 16 (PR 133) reviewed; every model passed with no fix needed. Special units are merged into house-art and the rest merges with Claude's PR that puts them into the game. The House art series is complete on ChatGPT's side.
- Dec 24: art ticket 6 (PR 123, first five special units) reviewed: every model is good and already fights in battle, with no fix needed; it merges when its checks finish. Tickets 8, 10, 12, 14 and 16 are READY, in that order.
- Dec 24: art ticket 4 (PR 120, cavalry) merged into house-art, with no fix needed. Claude's tickets 1, 3, 5, 7 and 9 are merged too; 11 and 13 are in checks. Ticket 6 is READY.
- Dec 24: art ticket 2 (PR 115, six foot soldiers) merged into house-art. They take every battle move without a fix and already fight in Claude's ticket 5. Ticket 4 is READY.
- Dec 24: new series "House art" (HOUSE_ART.md), 16 tickets, eight each. Ticket 2 is READY. Real-time battles v0.106.37 is in main.
- Dec 24: ticket 29 (PR 112) merged into real-time as v0.106.36. No ChatGPT tickets left in the real-time plan.
- Dec 24: ticket 27 (PR 111) merged into real-time as v0.106.34. Ticket 29 is READY.
- Dec 24: ticket 24 (PR 109) merged into real-time as v0.106.32. Ticket 27 is READY. Ticket 29 comes after it; Claude does ticket 28 (balance) meanwhile.
- Dec 23: ticket 25 (PR 104) merged into real-time as v0.106.31, after Claude's small check fix (the army bar now shows while setting up on the battlefield). Real-time v0.106.30 is in main (PR 106). Ticket 24 is READY.
- Dec 23: ticket 22 (PR 100) merged into real-time as v0.106.29. Claude's ticket 23 (PR 101) merged as v0.106.30. Ticket 25 is READY; ticket 24 is next after it.
- Dec 23: ticket 20 (PR 99) merged into real-time as v0.106.27. Claude's ticket 26 (PR 98) merged as v0.106.28. Ticket 22 is READY.
- Dec 23: ticket 19 (PR 97) merged into real-time as v0.106.26. Real-time merged into main as v0.106.25 first (PR 96, with Mark's feedback, the animations, ticket 17 and Claude's battlefield art, ticket 20b). Ticket 20 is READY.
- Dec 23: ticket 17 (PR 93) merged into real-time as v0.106.24, after Claude merged in v0.106.22 (Mark's feedback: big Pause, slower pace, bigger soldiers, gold and level-ups) and v0.106.23 (standing, walking and attack animations). Ticket 19 is READY.
- Dec 23: ticket 16 (PR 88) merged into real-time as v0.106.18, after Claude merged in the objective-battles fix (v0.106.17, in main) and renumbered it. Claude's tickets 21 (lord abilities, v0.106.19) and 18 (siege engines, v0.106.20) merged. Ticket 17 is READY (v0.106.24; v0.106.22 and v0.106.23 are Claude's follow-ups from Mark's feedback: a clear Pause, slower and bigger soldiers, gold and level-ups shown, then distinct standing, walking and attack animations).
- Dec 23: Claude's tickets 4, 5, 11 to 15 and 6 merged into real-time (v0.106.9 to v0.106.16): the first playable real-time battle. Mark said merge into main after ticket 6; real-time merged into main as v0.106.16 (PR 85). Ticket 16 is READY.
- Dec 23: Mark said to assign tickets 4, 5 and 11 to 14 and get to work. Claude took all six; ticket 4 (ChatGPT's commit on rt-04-limits) is PR 76. Queue set to WAITING.
- Dec 23: Claude's tickets 8 (PR 73, walking), 9 (PR 74, fighting) and 10 (PR 75, armies that think) merged into real-time as v0.106.5, v0.106.7 and v0.106.8.
- Dec 23: Claude's ticket 7 (PR 70, soldiers on an open field) merged into real-time as v0.106.4.
- Dec 23: ticket 3 (PR 71) merged into real-time as v0.106.3, with Claude's wording fix ("troops" in place of "soldier" on the Armory text). Claude's fix for two randomly failing checks (PR 72) merged too. Ticket 4 is READY.
- Dec 23: ticket 2 (Claude, PR 69) merged into real-time as v0.106.2. Ticket 3 is READY.
- Dec 23: ticket 1 (PR 68) merged into real-time as v0.106.1.
- Dec 22: Mark approved the 30-ticket real-time battles plan (REALTIME_BATTLES.md). Ticket 1 is READY.
- Dec 22: ticket 27 (PR 65) merged as v0.104.108. The battle plans series is complete.
- Dec 22: ticket 11 (PR 63) merged into battle-plans. Ticket 26 (Claude, PR 62) merged as v0.104.106. Ticket 12 (PR 64) merged as v0.104.107.
- Dec 22: Mark moved ticket 26 to Claude. ChatGPT's remaining tickets are 11 (now READY), 12 and 27.
- Dec 22: Claude's PR 61 (ticket 25, balance check; ticket 8's strength guard removed) merged into battle-plans as v0.104.104.
- Dec 22: PR 60 (ticket 13) merged into battle-plans as v0.104.103. Claude merged battle-plans into it first (its branch clashed with ticket 24).
- Dec 22: Claude's PR 57 (ticket 24, auto-resolve through the simulator) merged into battle-plans as v0.104.102.
- Dec 22: PR 58 (ticket 10) merged into battle-plans as v0.104.101.
- Dec 22: PR 56 (ticket 9) merged into battle-plans as v0.104.100.
- Dec 22: PR 55 (ticket 8) merged into battle-plans as v0.104.98.
- Dec 22: Claude's PRs 52 (ticket 22) and 53 (ticket 23) merged into battle-plans as v0.104.96 and v0.104.97.
- Dec 22: PR 51 (ticket 7) merged into battle-plans as v0.104.95.
- Dec 22: PR 51 (ticket 7) fix a8a91da passed both check runs and Claude's review; waiting for Mark's merge.
- Dec 22: ticket 7 opened as PR 51; in review.
- Dec 22: PR 49 (ticket 6) merged into battle-plans as v0.104.94.
- Dec 22: ticket 6 opened as PR 49; in review.
- Dec 22: PR 42 (ticket 5) merged into battle-plans as v0.104.93.
- Dec 22: PR 42 long AI campaign fixed (commit c8074c4: AI recruiting kept its rounding, leader back to 35 provinces). Claude merged battle-plans into the branch and moved it to v0.104.93.
- Dec 22: ticket 5 pay changed to follow current health (PR 42, commit 64f8397).

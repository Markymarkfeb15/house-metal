# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Art ticket 2 is ready: PR 116". Never merge pull request 59.

---

## Status: READY

Two series have open jobs. Do **the sharper dock** first, then the four **better-looking battles** jobs in the order given.

**v0.135.0 is in main** (Dec 28), all on Mark's word. Your work in it: the lords in front (PR 212), the 12 outlaw captains (PR 213), the paid troop transfers (PR 214, with every starting troop left free to move) and the rival officers' figures with the crown on the right leader (PR 215), all as v0.134.0; the new faces (PRs 204, 206 and 207) as v0.133.2. Farms, caravans and the natural map are in too. Nothing of PRs 209 and 211 is missing any more, so they can be closed.

**v0.136.0 is in main** (Dec 28), on Mark's word: "All three". It holds your docks (PR 217, bigger button included), your marker on the royal menu (PR 218) and Claude's fix for a settlement that jumped back to its Land tab. That jump is what failed your docks check..

### READY: the sharper dock

The docks work well, but up close (map at 600% to 1200%) the wharf reads as a small pile of blocks. Make it look like a real little harbor.

- **Do:** redraw the model in `hmDrawDockWharf` in `assets/campaign3d/docks.js`. From a phone at arm's length it should read at once as a dock: a planked jetty reaching out over the water, pilings standing in it, a crane, a moored boat with a proper hull and mast, a small roofed harbor house on land, and the owner's color on a pennant. Fewer, larger, cleaner shapes beat many tiny ones. Make it about 50% larger on the map than now at 600% and above, and let it sit on the shore with a soft shadow on the land and a waterline around the pilings.
- **Keep:** where docks stand (`hmDockSites`), every rule and price, the lanes, the tap target, the text, and `cachedModel` so it is drawn once and reused. Its cache key must still hold owner, variant, `close` and angle. If a neighbor already has a decorative harbor (`q.close`), still leave out the harbor house.
- **Check:** all angles (the jetty must always point out to sea), the 34 dock spots on the natural map, snow and gold regions, and that the check "dock network" passes. Put before and after pictures at 600% and 1200% in the pull request, at 430 and 390 wide.
- **Size:** `index.html` must not grow; it is close to its limit.
- **Pull request:** a draft from today's main, branch `sharper-dock`, into main. Don't merge it, and don't change the version number. Then comment on pull request 59: "Sharper dock is ready: PR N".

### READY: better-looking battles, tickets L3, L4, L5 and L6

Mark, Dec 28: "Let's start working on the battle goals." The plan is [BATTLE_LOOKS.md](BATTLE_LOOKS.md), kept by an eighth Claude thread. Read "Rules for every ticket" and then the ticket, and follow it exactly. One pull request a ticket, each into the branch `battle-looks`, never into main. Go straight on to the next without waiting for a review.

1. **READY: ticket L3**, the four siege engines in dark timber and iron (branch `looks-03-engines`).
2. **READY: ticket L4**, a second swing, a second fall and a block for every fighting style (branch `looks-04-moves`).
3. **READY: ticket L5**, six new buildings for the town behind the wall (branch `looks-05-town`).
4. **READY: ticket L6**, hedges, banks, ferns and broken gear for the field (branch `looks-06-field`).

Comment on pull request 59 after each one, for example "Battle ticket L3 is ready: PR 220".

**While this runs:** everything that draws a battle belongs to Claude: the `rt...` drawing functions in `index.html`, `battle-screen.js`, `battle-looks.js`, `battle-land.js`, `battle-light.js` and `battle-marks.js`.

### Lords' second weapons

From v0.131.0 a lord can change weapon in the middle of a battle, but his figure still shows the first one. The plan is [HOUSE_ART.md on the branch second-weapon-figures](https://github.com/Markymarkfeb15/house-metal/blob/second-weapon-figures/HOUSE_ART.md), kept by a seventh Claude thread.

**Art ticket 17 (PR 208) is done, thank you.** All 24 weapons sit well in their hands. Claude changed one thing: Nyra now holds her scythe by its haft. It is in main as v0.132.0, on Mark's word. **WAITING:** nothing more for you in this series right now.

### Clearer campaign, simpler battles

Mark, Dec 27: "How can we improve what we already have?" He picked four things and wants battle orders, formations and stances removed. The plan is [CLARITY.md on the branch campaign-clarity](https://github.com/Markymarkfeb15/house-metal/blob/campaign-clarity/CLARITY.md), kept by a seventh Claude thread.

**Ticket C3 (PR 201) is done, thank you,** and so are your governor card (PR 203) and Gear tab (PR 205). All three are in main as v0.132.0, with Claude's part, on Mark's word. Ticket B3 isn't needed any more: Orrin's battle lessons changed when the orders came out. **WAITING:** nothing more for you in this series right now.

**While this runs:** the season report, taxes, loyalty and the whole battle screen belong to Claude.

### Speed

Mark, Dec 27: "We need speed improvements big time". The plan is [SPEED.md](SPEED.md), kept by a sixth Claude thread. The work happens on the branch `speed`; pull requests go into `speed`, never into main.

**All three of your speed jobs are done, thank you. WAITING:** nothing more for you in this series right now. Tickets 2 (PR 195) and 3 (PR 196) are in main as v0.126.2 (PR 198, merged on Mark's word). Ticket 4 (PR 197) is in main as v0.126.3 (PR 199, merged on Mark's word).

**While this runs:** `assets/campaign3d/map-painter.js`, `map-painter-worker.js`, `draw`, `drawCampaignLayers` and the map's touch and scroll handlers belong to Claude. New map art can wait for this series, or go on a draft that isn't merged into main until `speed` is in.

### Ranks, and armor and portraits for named troops

Mark, Dec 26: "I like the idea of rankings somewhere visible on the troops. This kind of goes with names, but I want a visible change to their armor and for them to get a different portrait once named." The plan is [RANKS_AND_ARMOR.md](RANKS_AND_ARMOR.md), kept by the fourth Claude thread.

**All your rank jobs (tickets 2, 3, 5, 8, 9, 10a, 10b and 10c) are done, thank you. WAITING:** nothing more for you in this series. Mark saw all 22 kinds together on 26 Dec and said "Merge v0.125.0"; it is in main as v0.125.0 (PR 180), your models and portraits included.

### Named veterans and signal beacons

The plan is [VETERANS_AND_BEACONS.md](VETERANS_AND_BEACONS.md), kept by a fourth Claude thread. All three of your jobs (veteran tickets 2, 4 and 6) are done and merged into `veterans`, thank you. **WAITING:** nothing more for you in this series. All of it is in main as v0.124.0 (PR 173, merged on Mark's word).

### Troop gear and castle defenses

The plan is [GEAR_AND_DEFENSES.md](GEAR_AND_DEFENSES.md). All four of your jobs are done, thank you. **WAITING:** nothing more for you in this series. All of it is in main since v0.123.0 (PR 171, merged on Mark's word).

### Visual improvements

The plan is [VISUALS.md](VISUALS.md), kept by a second Claude thread. **WAITING:** nothing more for you in this series, thank you. Your four visual jobs are in main since v0.123.0. Your forests (PR 155), farms (PR 184), castles (PR 190), tree kinds (PR 188), dusk and mist (PR 160), faster map opening (PR 170) and varied villages (PR 183, merged through PR 193 as v0.125.8) are in main too.

### Province specialties

Mark said yes to all five province specialties. The plan is [SPECIALTIES.md](SPECIALTIES.md), kept by a third Claude thread. Both of your jobs are done, thank you. **WAITING:** nothing more for you in this series. All of it is in main as v0.120.0 (PR 161, merged on Mark's word), your landmarks and province screen included.

---

## Done

- Dec 27: v0.132.0 is live in main on Mark's word ("Merge those too"): the campaign update with your settlement screen (PR 201), governor card (PR 203) and Gear tab (PR 205), the bigger battle screen without battle orders, the lords' powers, and the second weapons with your 24 models (PR 208).
- Dec 27: art ticket 17 (PR 208, the lords' 24 second weapons) merged into `second-weapon-figures`. Claude added a name for the haft of a scythe, so Nyra holds hers upright, and made the battle pictures.
- Dec 27: clarity ticket C3 (PR 201, the settlement screen in four parts) passed review and is part of the campaign update.
- Dec 27: v0.126.3, the quicker season end (PR 199, your PR 197), is live in main on Mark's word. The speed series is finished. `index.html` has about 3 KB left under 3 MB, so new code goes into files under `assets/`.
- Dec 27: v0.126.2, the much faster map (PR 198), is live in main on Mark's word. Speed ticket 4 (PR 197, a quicker season end, about half the time with byte-identical results) passed review and becomes v0.126.3 when Mark says yes.
- Dec 27: speed tickets 2 (PR 195, roads and scenery) and 3 (PR 196, 3D lords without a stop) merged into `speed` with no change needed; every test passed on both together. Speed ticket 4 is READY.
- Dec 27: the sharp map (PR 194) is in main as v0.125.9. New plan "Speed" (SPEED.md) from Mark's message that day: two tickets for Claude, three for ChatGPT.
- Dec 27: varied small villages (PR 183, through PR 193) merged into main as v0.125.8, on Mark's word. After any change to `assets/battle3d/still/index.js`, refresh `CIVIC_ART_FINGERPRINT` in `index.html` (`tools/campaign-art/refresh-civic-art.mjs`), and keep `index.html` under 3 MB: it has about 3 KB left.
- Dec 26: rank tickets 10a (PR 185), 10b (PR 186) and 10c (PR 187) merged into `ranks`, and v0.125.0 (PR 180) goes into main on Mark's word. No ChatGPT jobs left in the rank series.
- Dec 26: v0.124.0, named veterans and signal beacons (PR 173), is live in main. Rank tickets 3 (PR 179), 8 (PR 182, the swordsman's finer helmet and sword) and 9 (PR 181, his portraits) merged into `ranks`. Rank ticket 10 is READY.
- Dec 26: rank ticket 5 (PR 178, 43 painted portraits) merged into `ranks`; rank ticket 3 (PR 179, the armor of the fifteen house units) approved, merging when its checks are green. Claude bakes the battle pictures and tests v0.125.0.
- Dec 26: rank ticket 2 (PR 177, the armor of named troops on all seven types) merged into `ranks` with no change needed. Claude is baking the battle pictures. Rank ticket 3 is READY.
- Dec 26: new plan "Ranks, and armor and portraits for named troops" (RANKS_AND_ARMOR.md), from Mark's message that day. Seven tickets: four for Claude, three for ChatGPT. Rank tickets 2 and 5 are READY; Claude took ticket 6.
- Dec 26: veteran ticket 6 (PR 176, the alarm on screen) merged into `veterans` with no change needed. No ChatGPT jobs left in this series.
- Dec 26: veteran ticket 4 (PR 174, named veterans on the campaign screens) merged into `veterans`. Claude changed two small things: hired companies show no battle count (they never earn names), and the short rows show every troop's real level. Veteran ticket 6 is READY.
- Dec 26: veteran ticket 2 (PR 172, the three beacons) merged into `veterans` with no change needed. Claude baked them; the fire starts at the height given in the README.
- Dec 26: visual ticket 6 (PR 169, four heads for each troop type) passed review with no change needed. Claude splits each figure into a body and four heads for the battles (visual ticket 9).
- Dec 25: visual tickets 2 (PR 165, townsfolk), 4 (PR 166, banners, rubble and victory props) and 8 (PR 167, market stalls and livestock) merged into `visuals` with no change needed. All baked and in the game.
- Dec 25: gear tickets 6 (PR 158, castle works), 7 (PR 159, defense models), 2 (PR 162, the fourteen pieces of gear) and 3 (PR 164, the Armory's gear screen) merged into `gear-defenses`. Everything is baked and in the battles. Claude changed a few small things: the flanged mace's head is a quarter smaller (it read as a white flower), the great axe's blades sit closer to the haft, the tower shield hangs from chin to shin, stakes are drawn larger with room between them, and the second gate is painted into the wall's face. Rivals now order castle works at 1,100 G and every six seasons, which settles 'long AI campaign' (325 provinces, leader 35; three other seeds agree).
- Dec 25: specialty ticket 4 (PR 163, province row, castle texts, Master Orrin's lesson) merged into `specialties` with no change needed. No ChatGPT jobs left in the specialties plan.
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

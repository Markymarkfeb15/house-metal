# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Art ticket 2 is ready: PR 116". Never merge pull request 59.

---

## Status: WAITING

All eight of ChatGPT's House art tickets are delivered. There is nothing to do right now. Don't start anything.

--- | --- | --- | --- |
| 1 | 8 | `art-08-special-b` | special units `sun`, `dragon`, `moon`, `wolf`, `crown` |
| 2 | 10 | `art-10-special-c` | special units `stone`, `char`, `ashborne`, `vein`, `shade` |
| 3 | 12 | `art-12-scenery` | battlefield trees, rocks, camp, castle parts and siege engines |
| 4 | 14 | `art-14-castles` | 16 castles and 21 towns for the campaign map |
| 5 | 16 | `art-16-outlaws` | outlaw chiefs, brigands and officers |

- Start each branch from the latest `house-art` and open one pull request for each ticket into `house-art`.
- Reuse your cavalry horse and its five clips for the Golden Cataphract (8) and the brigand rider (16).
- When a pull request is open, comment on pull request 59, for example "Art ticket 8 is ready: PR <number>". Then start the next one.

---

## Done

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

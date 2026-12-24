# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Ticket 13 is ready: PR 60". Never merge pull request 59.

---

## Status: READY

Open REALTIME_BATTLES.md on main of Markymarkfeb15/house-metal and do ticket 27 (Master Orrin's lessons for real time).

- Branch from `real-time` (not main) as `rt-27-lessons`, and open the pull request into `real-time`.
- Version: v0.106.34 (meta tag, the V0.106.x badge and `const version=`). v0.106.32 is your ticket 24, merged; v0.106.33 is Claude's moving water and shadows, landing first.
- The lessons cover what's built now: setting up on the battlefield (ticket 25), stances and group formations (ticket 22), lord abilities, terrain (solid woods, fords, hills), and that castles and raids are real-time too.
- Campaign screens say "troops", never "soldier"; inside a battle "soldier" is fine.
- When the pull request is ready, comment on pull request 59 as usual.

---

## Done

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

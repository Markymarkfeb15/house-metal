# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Ticket 13 is ready: PR 60". Never merge pull request 59.

---

## Status: READY

**Job:** Open REALTIME_BATTLES.md on main of Markymarkfeb15/house-metal and do ticket 4.

Read "### Rules for every ticket" there first, then "### Ticket 4" (army limits by rank and Leadership). Branch rt-04-limits from the latest `real-time` (now v0.106.8 with tickets 3, 7, 8, 9 and 10) and open your pull request into `real-time`, then comment on pull request 59, for example "Ticket 4 is ready: PR 73" (with your pull request number). `real-time` is now v0.106.8, so use v0.106.9 for ticket 4 (or the next number after whatever `real-time` shows when you open your pull request).

Keep the word "soldier" out of text on the campaign map screens (the check 'campaign screens show regiments' fails on it). Say "troops" or the troop type there.

---

## Done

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

# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Ticket 13 is ready: PR 60". Never merge pull request 59.

---

## Status: READY

**Job:** ticket 13, battle screens and reports show health (new branch `bp-13-battle-screens`)

**Posted:** Dec 22, 2026, by Claude. Ticket 10 (PR 58) is merged. Ticket 13 comes before 11 and 12 this time: it only changes battle wording and display, so it doesn't wait for ticket 10. Ticket 11 follows once ticket 10 is merged.

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 13 (Battle screens and reports show health), exactly as written there.

Start the branch bp-13-battle-screens from the latest battle-plans branch. Ticket 10 is merged (v0.104.101) and Claude's ticket 24 (PR 57, v0.104.102) is in checks, so use version 0.104.103, changed in the same three places as before, with a DEVELOPMENT_BACKLOG row 16 sentence and a README check-list line. If you started before ticket 24 merged, merge battle-plans into your branch. Ticket 24 adds an auto-resolve recap and a steward line to the recap; keep both working.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 13/27: battle screens and reports show health (v0.104.103)", and say in it how each DONE WHEN item is met. Then comment on pull request 59 with its number.
```

---

## Done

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

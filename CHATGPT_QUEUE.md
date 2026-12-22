# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.

---

## Status: READY

**Job:** ticket 7, healing between battles (new branch `bp-07-healing`)

**Posted:** Dec 22, 2026, by Claude

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 7 (Healing between battles), exactly as written there.

Start the branch bp-07-healing from the latest battle-plans branch. battle-plans is now at version 0.104.94 (tickets 1 to 6 and 14 to 21 are merged, plus a fix for Orrin's threat forecast), so use version 0.104.95, changed in the same three places as before, with a DEVELOPMENT_BACKLOG row 16 sentence and a README check-list line.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 7/27: healing between battles (v0.104.95)", and say in it how each DONE WHEN item is met.
```

---

## Done

- Dec 22: PR 49 (ticket 6) merged into battle-plans as v0.104.94.
- Dec 22: ticket 6 opened as PR 49; in review.
- Dec 22: PR 42 (ticket 5) merged into battle-plans as v0.104.93.
- Dec 22: PR 42 long AI campaign fixed (commit c8074c4: AI recruiting kept its rounding, leader back to 35 provinces). Claude merged battle-plans into the branch and moved it to v0.104.93.
- Dec 22: ticket 5 pay changed to follow current health (PR 42, commit 64f8397).

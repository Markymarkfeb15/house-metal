# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.

---

## Status: READY

**Job:** ticket 10, research, building and culture bonuses as bigger regiments (new branch `bp-10-bonuses`)

**Posted:** Dec 22, 2026, by Claude. Claude is reviewing ticket 9 (PR 56) at the same time; ticket 10 doesn't depend on it, so start now.

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 10 (Research, building and culture bonuses as bigger regiments), exactly as written there.

Start the branch bp-10-bonuses from the latest battle-plans branch. Ticket 9 (PR 56) is in review and Claude's ticket 24 (PR 57) is in checks; they take versions 0.104.100 and 0.104.99. Use version 0.104.101, changed in the same three places as before, with a DEVELOPMENT_BACKLOG row 16 sentence and a README check-list line. When ticket 9 or 24 merges into battle-plans, merge battle-plans into your branch.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 10/27: research, building and culture bonuses as bigger regiments (v0.104.101)", and say in it how each DONE WHEN item is met.
```

---

## Done

- Dec 22: ticket 9 opened as PR 56; in review.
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

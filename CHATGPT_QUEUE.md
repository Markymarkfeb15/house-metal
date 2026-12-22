# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.

---

## Status: READY

**Job:** ticket 6, limits and moving regiments (new branch `bp-06-limits-moves`)

**Posted:** Dec 22, 2026, by Claude

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 6 (Limits and moving regiments), exactly as written there.

Start the branch bp-06-limits-moves from the latest battle-plans branch. battle-plans is now at version 0.104.93 (tickets 1 to 5 and 14 to 21 are merged), so use version 0.104.94, changed in the same three places as before, with a DEVELOPMENT_BACKLOG row 16 sentence and a README check-list line.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 6/27: limits and moving regiments (v0.104.94)", and say in it how each DONE WHEN item is met.

One known problem is not part of this ticket: the 'research tree' check sometimes fails with "Cannot read properties of undefined (reading '2')" in rivalThresholdBase, called from predictThreats. If that is the only failure, don't try to fix it; say so in the pull request.
```

---

## Done

- Dec 22: PR 42 (ticket 5) merged into battle-plans as v0.104.93.
- Dec 22: PR 42 long AI campaign fixed (commit c8074c4: AI recruiting kept its rounding, leader back to 35 provinces). Claude merged battle-plans into the branch and moved it to v0.104.93.
- Dec 22: ticket 5 pay changed to follow current health (PR 42, commit 64f8397).

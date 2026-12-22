# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.

---

## Status: READY

**Job:** fix PR 42 (ticket 5, branch `bp-05-recruit-pay`)

**Posted:** Dec 22, 2026, by Claude

```text
On PR 42 (branch bp-05-recruit-pay, ticket 5), the pay fix is right: the treasury breakdown check shows upkeep -160 and army -165 again. Keep pay and food based on current health.

But the 'long AI campaign' check now fails on both GitHub runs of the latest commit (64f8397): "the largest house holds only 29 provinces; the AI is not playing to win". It needs 32 or more, and it passed on battle-plans before ticket 5 (the largest house held 35).

Find what in ticket 5 slows the rival houses down (look first at rival recruiting through rivalRecruitRegiments and recruitOrder, the rival upkeep and treasury lines, and the size of the regiments rivals now get) and fix that cause. Don't change the check or its threshold, and don't change prices, income or pay.

Push the fix to the same branch, and say in the pull request what the cause was and the new largest-house number from the long AI campaign check.
```

---

## Done

- Dec 22: ticket 5 pay changed to follow current health (PR 42, commit 64f8397).

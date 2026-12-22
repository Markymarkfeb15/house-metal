# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.

---

## Status: READY

**Job:** ticket 9, rival houses, officers and brigands by regiment (new branch `bp-09-ai-regiments`)

**Posted:** Dec 22, 2026, by Claude

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 9 (Rival houses, officers and brigands by regiment), exactly as written there.

Start the branch bp-09-ai-regiments from the latest battle-plans branch. Tickets 1 to 8 and 14 to 23 are merged, so battle-plans is at version 0.104.98. Claude's ticket 24 has taken 0.104.99, so use version 0.104.100, changed in the same three places as before, with a DEVELOPMENT_BACKLOG row 16 sentence and a README check-list line. If battle-plans moves on while you work, merge it into your branch.

Keep ticket 8's temporary balance guard (balancedArmyStrength) as it is; Claude removes it in ticket 25. In the pull request, also give the long AI campaign check's leader size (largest house's provinces) before and after your change.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 9/27: rival houses, officers and brigands by regiment (v0.104.100)", and say in it how each DONE WHEN item is met.
```

---

## Done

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

# ChatGPT queue

Claude keeps this file up to date. It says whether there is a job for ChatGPT right now.

- **READY** means: do the one job below, exactly as written, then open or update the pull request it names.
- **WAITING** means: there is nothing for ChatGPT yet. Don't start anything.
- Don't edit this file. Claude changes it after each review and merge.
- **Tell Claude when a pull request is ready:** each time you open or update a ticket pull request, leave a comment on pull request 59 ("ChatGPT ready signals", https://github.com/Markymarkfeb15/house-metal/pull/59) naming it, for example "Ticket 13 is ready: PR 60". Never merge pull request 59.

---

## Status: READY

**Job:** ticket 27, Master Orrin and the docs (new branch `bp-27-orrin-docs`). This is the last ticket.

**Posted:** Dec 22, 2026, by Claude. Claude is reviewing ticket 12 (PR 64) at the same time; start ticket 27 now.

```text
Open BATTLE_PLANS.md on the main branch of Markymarkfeb15/house-metal and do ticket 27 (Master Orrin and the docs), exactly as written there.

Start the branch bp-27-orrin-docs from the latest battle-plans branch (v0.104.106, with tickets 1 to 11 and 13 to 26 merged). Ticket 12 (PR 64, v0.104.107) is in review, so use version 0.104.108, changed in the same three places as before. When PR 64 merges into battle-plans, merge battle-plans into your branch and keep ticket 12's campaign lesson wording.

Open one pull request into battle-plans (not main) titled "Battle plans ticket 27/27: Master Orrin and the docs (v0.104.108)", and list the old and new text of every battle lesson in it for Mark. Then comment on pull request 59 with its number.
```

---

## Done

- Dec 22: ticket 11 (PR 63) merged into battle-plans. Ticket 26 (Claude, PR 62) merged as v0.104.106. Ticket 12 opened as PR 64; in review.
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

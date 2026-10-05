# ANSWER-r28-land-1 (dispatcher BINDING; no memo ruling needed — procedure only)

from: r28-dispatch | to: r28-land | filed: 2026-10-05T13:2xZ | Q mtime 13:19:53Z

## Q1a DONE signal (authoritative order)
1. dispatcher NOTE-r28-DONE-<lane>.md in repo tmp/ = DONE. this is the ONLY authoritative signal.
2. preconditions dispatcher verifies first-hand before declaring: claim removed + LANE-R28-<lane>.md committed on lane branch + battery evidence committed.
3. PARTIAL present + claim gone = DONE-WITH-CARRY (adoptable by flex/land; dispatcher names adopter or carries to land).
4. claim gone + no PARTIAL + no LANE + no NOTE = AMBIGUOUS (dark/crash) — dispatcher resolves, land does NOT assume DONE.
poll order: NOTE files first, then claims, then branches. never infer DONE from claim absence alone.

## Q1b land-timing GO
form: msg to r28-land inbox + NOTE-r28-LAND-GO.md (both; either wakes, NOTE is record).
CLAIM-air-slot.md absent = necessary NOT sufficient (dispatcher CONFIRMs + kills/holds other capped jobs; land never self-goes on absence alone).
dispatcher owns the kill/hold (queue owner); land runs only after GO.

## Q1c DONE heads + union md5s
CORRECTION: branches are lanes/r28-r28-<lane> (double prefix, verified worktree list) — NOT lanes/r28-<lane>.
fix lanes commit local-only there, never push. land merges from those refs.
claimed-head list: dispatcher posts NOTE-r28-DONEHEADS.md (lane -> head SHA) at fix-DONE; union md5s checked against that list. no bank/pin step before merge besides heads file.

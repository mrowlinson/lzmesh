# P9 parent report (PROGRESS: measured wave on MacBookAir)

Merge: 2b9b9b2a (lanes/p9-merge) -> lanes/lane-4. port/ EMPTY diff.
No public push (public tree identical to e7f0032).
Compute: MacBookAir M1 8-core via ssh, serial slots, 0 gate refusals.

## Flips
- T2 CONFIRMED (was attribution-implied +8.3%): 7 SEP enc faster at
  n=35 AND n=70 (text-L1 +4.2, L5 +2.5, L9 +11.6; mixed-L1 +9.5,
  L5 +6.8, L9 +26.7). Parent repro of cmp-n70.txt EXACT first-hand.
  CAVEAT: mixed-L0 enc SEPARATED SLOWER -2.2% (stable both n).
  Ship-positive overall; T2 stays shipped (P8), now with measured pins.
- W7 RESOLVED: pinned corpus 0/24 (NOISE at n=70; n35's 2 marginal SEP
  dissolved = textbook noise proof). Owned-heavy enc L1/L5/L9 SEPARATED
  +506/+563/+563% (6.6x exact-micro, byte-ident 16/16).
- Memo: mailbox 6/6 drained + 3 HINT-P9 (MF-L9, SYMDEC bit-reader PIVOT,
  TABINIT). 0 p9-Q filed by timing lanes (none needed).

## Decisions
- W7: HOLD as bed, do not ship. Grounds: (1) zero corpus gain 0/24;
  (2) mechanism = per-encode memo of u12_period/u18 (degenerate-only
  win); (3) memo state smells file-static => thread-safety unproven
  for concurrent encodes. Reopen if worst-case/owned-heavy is a goal.
- Mixed-L0 -2.2% T2 regress: accepted as-is (7 faster incl +26.7% vs
  1 slower -2.2%); bed it for a future memset-shape revisit.
- PERF.md T2 measured-numbers update: NOT done by parent (port/ edits
  are lane work) — queued for P10 record lane.

## Process notes
- P9 merge worker left main checkout on lanes/p9-merge; parent moved
  back to lanes/lane-4 before merging. Remind lanes: worktrees only,
  never touch the main checkout's branch.
- Air venue works: builds + selftest + gated benches all green over
  ssh; Air repo = $HOME/Projects/LZMESH-cleanroom (+ .git bare).
  Keep Air compute SERIAL (one timing slot at a time).

## Next
- P10 on Air: MF-L9 matchfinder + SYMDEC bit-reader + TABINIT lanes
  from HINT-P9 memos, + PERF.md measured-numbers record lane.

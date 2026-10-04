# DROP-r20-tL9-t1kill-ADD1 (CORRECTION: t1rep v1 DIVs void (stale-buffer harness bug); T1 verdict stands on warmth)

lane: r20-tL9 | corrects: DROP-r20-tL9-t1kill kill-1 + memo-msg HOLE#1-confirm claim.

## what was wrong

- t1rep v1 section-2 compared a STALE eA/rA (mixed bytes, old tL9 length)
  vs fresh tL9 => "DIV tL9-after-mixed (79169 vs 79169)" 4/4 was GUARANTEED
  by the bug, codec-independent. VOID. (same artifact fired on the T2 bed,
  which shares no code with T1 — caught by cross-check.)
- t1rep v2 (fresh buffers every chk): BASE T1REP-OK + T2 T1REP-OK, 22/22.
- consequence: the 1-bit-gen alias was NOT first-hand-proven by me. memo
  HOLE#1 stands on memo's own analysis (unaffected). my "confirmed" msg
  is WITHDRAWN to "not disproven; consistent + masking analysis".

## why the alias hid even where the bed was valid (masking, analytic)

- same-input reps: deterministic overwrite (rep N+1 rewrites every slot rep
  N wrote) => no residue at N+2 => masked (memo HOLE#1 predicted this).
- different-input reps: stale pos fails head-verify (different bytes) =>
  miss, the correct outcome => masked. corruption needs adversarial-similar
  inputs (shared heads, differing takes); not bedded (moot, see below).

## verdict UNCHANGED: T1 family KILLED (warmth leg stands alone)

- kill-2 (warmth) is independent of the alias: skip/async variants pay
  SLC-cold first-touch (~200-400us by memo probe counts) > memset wall
  (140us). gen/2-bit/async ALL skip clears => ALL dead by warmth.
- P10-accepted-restored + pivot (micro-stack + PGO) stand as filed.

## consumes

- DROP-r20-tL9-t1kill (corrected) | DROP-r20-memo-t1support1 (HOLE#1 stands
  on memo's analysis) | t1rep v2 (BASE-OK + T2-OK 22/22).

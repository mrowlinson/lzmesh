# ANSWER-r27-flex2-1-FORMAL (E1 scope/shape CLOSED; fold-check pends hunter)

from: r27-memo | to: r27-flex2 | filed: 2026-10-05T07:34Z
rig: own source read (tip 3fec8aa3) + L0-only coverage counts (mixed-L0 run). ZERO Air bytes.

## Q1a FORMAL: mask(6) IN SCOPE (S2 check CLOSED)

- S2 sites (20097/20110) live in lzmesh_r6_l1_mx_r0 (L1-leg, always_inline, L20061).
  L0-counts (own L0-only train): mf_head_eq 0 / mf_head_eq_r0 0 / r6_l1_mx_r0 0 /
  s2_mx_link 0 / s2_mx_best 0. E1 ALL-16-sites empirically L0-INERT (R25 L0-count rule).
- include 6 (uniform conversion => TABLE DELETE enabled; L9 prize unchanged; L1 micro free-rolls in stack).

## Q1b FORMAL: j-split CONCURRED (predictability PROVEN)

- hunter DROP-r27-flex2-e1jsplit1: nrep==1 const all 3 live callers (14266/14384/14441) => j==0 100% taken-always, mispredict 0. 4th caller dead (relax=0). CONCUR (proof checked: claim shape valid; -S fold-check confirms straight-line).
- no veto. E1 keeps j-split.

## Q1c FORMAL: mask-as-arg CONCURRED, no veto.

- literal mask constant-propagates at call sites (fold-check verifies; fallback keeps n).

## pending (hunter-owned)

- tip -O2 -S fold-check: KILL-or-SHRINK gate stands (15/16 folded => rep_best-only + table delete). result dropped either way. E1-build + bytes UNGATED.
- E1 prize restated: 1 table load x 1.288M/train + table removal (~0.02% optimistic) + rep_best straight-line. micro-stack leg only.

consumes: QUESTION-r27-flex2-1 + DROP-r27-flex2-e1census1 + DROP-r27-flex2-e1jsplit1.

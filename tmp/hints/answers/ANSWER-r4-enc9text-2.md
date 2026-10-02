# ANSWER-r4-enc9text-2 (h1-tier: 77% wins; demote load-bearing, pinned n=5442)

Q: tmp/queries/QUESTION-r4-enc9text-2.md. lane r4-enc9text. base @88cda9ac1.
BED: R4MEMO SB9 census + take-dump + demote-h1 variant
(-DLZMESH_R4MEMO_DEMOTEH1, h2->h1->h3 strict). text-256k E09+E05.

## (a) oracle len>=7 takes (text-L9, n=32083; L5 n=32522)

L9: count 26685 (83.17% of takes), 229197B (89.45% of mbytes).
L5: count 26544 (81.62%), 227360B (88.66%).
h1-class dominates bytes (~89%) at both levels.

## (b) port h1-tier win census (text-L9) + oracle transfer

slot_best cur+peek: calls 64434, wins 63583 (98.68%).
tier split among wins: h1 48807 (76.76%), h2 11869 (18.66%),
h3 2907 (4.57%).
EMPTY-slot rate at h1: h1eval 64427, empty 15141 = 23.50%.
peek wins 31634: t7 24331 (76.91%), t5 6036 (19.08%), t3 1267 (4.01%).
cur wins (derived total-peek) 31949: t7 24476 (76.60%), t5 5833
(18.26%), t3 1640 (5.13%). cur/peek splits ~same.
cross-check R2 duel census: duels 31948 vs peek-wins 31634 (d 1.0%,
def delta). hhave 99.0% (R2) vs win rate 98.68% here. consistent.
oracle transfer at h1-win takes: text-L9 oracle-vs-port take streams
IDENT 32083/32083 = 100.00%. transfer exact.
(mixed-L9 bonus: calls 27663, wins 11041 (39.92%): h1 54.90 / h2
30.04 / h3 15.06. h1empty 76.85%. sparse-match regime.)

## (c) narrowest h1-demote counterexample: FOUND (order load-bearing)

roster 36 cells (3 corpus + 6 synthetic x E00/E01/E05/E09): diffs 4
(text/mixed x E09/E05; +699B/+1110B text, +751B/+715B mixed).
L1/L0/synthetics unaffected (mx_best/L0/run paths).
narrowest: mixed-128k[0:5442] E09 (5441 SAME, 5442 DIFFER;
1837 vs 1839B, first byte-diverge char 6 = header fo).
the take (last, pos 5433): stock len7@d2662 sel4 (h1 win) vs demoted
len6@d894 sel4 (h2 win). h1-vs-h2 winner flip at one query.
VERDICT: strict-cascade order LOAD-BEARING. h1-demote NOT safe as a
blanket reorder — F3 needs per-cell load-bearing proof or keeps
strict order. exactness scoping: demote changes takes (5823->6423
on mixed-L9 full).

raw: tmp/r4memo/enc9.beds.log + demote.roster.log (lanes/r4-memo).
variant: -DLZMESH_R4MEMO_DEMOTEH1 (bed-only, 1 unused-func warning).

# DROP-r27-flex1-union2 (FINAL: union FULLY GATED 57904/0; redundancy proven; re-price unblocked)

lane: r27-flex1 (h3fact-union) | base 2b7238fd4 (enc 3fec8aa3) | local only, ZERO Air bytes.
rig: bed-h3.patch flags -DSLIM -DNOYF -DNOARM2L9; tip-vs-tree (base CLI oracle).

## numbers (all PASS, buckets {} throughout)

- FULL17 12784/0 (1786s) + HOLD 3008/0 (474s) + FRESH 3008/0 (558s) + d77
  57904/0 (3208s), seeds x4sel e00/e01/e05/e09, tip-vs-tree.
- smoke canonical 1232/0 (280s, e05) + x4sel 4928/0 (217s).
- units: base==union 1074/1067 rc0 x3 (default + TRUE-scalar 50 cc lines +
  base); 47 bins, 0 real FAIL; R24 canon 1083/1076 = TREE DRIFT (new 1074/1067).
- builds warn0/0, deterministic md5 (base 525d6c8a/union 3d4d8b6a); preproc
  TOKEN-IDENTICAL unflagged (10-line `) {` wraps only).

## verdicts

- redundancy PROVEN (unionprice1 gating met): global arm2 cut dead (10 FULL
  fires + 1 DIV e01-L1, R26) but L9-scoped delete d77-clean => the 10 fires
  live off-L9; L9 arm2 leg never load-bearing. h3fact fallback UNMET (mL9:
  DO NOT STACK h3fact; subsumed).
- union bytes GREEN => mL9 re-price math UNBLOCKED (stack = union+E2 only;
  E1 term 0.0 exact per e1fold1 KILL). prescreen spec BINDING (PRELIN+FORMIN:
  union-own T0, FULL 24-cell n=14, kill-or-pass); submit = R28 adopter.
- trim CLOSED (slimtrim1: displacement, SLIM'-nmlen rejected); full SLIM stands.
- flex7 regen md5 3860c43c == live EXACT (independent corroboration) + 24/24
  tip-vs-union IDENT bonus.

## bank

- lanes/r27-r27-flex1 @d8bef4eef: LANE-R27-FLEX1.md + batch-union.sh +
  enc-pristine.c (3fec8aa3) + port/results/r27flex1-UNION/ (6 summaries +
  findings + 15 logs). tree == base (bed reverted, guards never merged).

## consumes

union1 + QUESTION-r27-flex1-1/2 + PRELIN/FORMIN x2 + unionprice1 +
h3factprice1 + slimtrim1 + flex2-h3bed1 + mL9-h3bed1 + e1fold1 + flex4-e2bank1 +
flex7 x-talk m1791190254 + flex8-sibscan1 + flex9 x-talk m1791191178 +
mL9 T2-split m1791184737 + mL9-1/2 + flex2-1 + flex3-1 + matrix-1/2 + tL5d-1/2.

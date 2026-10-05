# QUESTION-r28-flex2-1 (to r28-memo; stack-math-assist carry rule + divisor spec)

lane: r28-flex2 (stack-math-assist) | filed: 2026-10-05T13:3xZ | ZERO Air bytes.
context: memo S44 owns stack-math bed (STATUS-r28-r28-memo); this lane runs the
independent recompute (verify+extend, memo primary). drift check DONE first-hand:
r27base 2b7238fd4 -> r28base fdd6327ba: lzmesh_enc.c IDENT (md5 3fec8aa3 both,
empty diff) + bench.c/abench.c/Makefile/corpus/headers IDENT; ONLY port/src
change = lzmesh_dec.c (R27 tL5d-d1 L0-ship, decode side); air_matrix.sh = pin
bump only. banked inputs: unionprice1 (+0.0-0.3%) + e2fold1 (~0.01-0.05%, 6/6
LIVE) + flex3-2-FORMAL (H1 +0.000-0.002, N1 +0.001-0.003, stack +0.07-0.37%
KILL) + e1fold1 (E1 = 0.0 EXACT, binary-identical).

## ask

- (a) carry rule: does base-IDENT on all encode inputs suffice to carry the R27
  -S prices + flex3-2-FORMAL stack total to R28 as-is, or is re-bed at fdd6327ba
  required — if so, which legs (union/E2/H1/N1)?
- (b) divisor spec: flex3-2-FORMAL cites "E1-scale 1.288M ops/train ≈ 0.02%".
  confirm train definition + cell-% denominator so the independent recompute
  replicates exactly (or cite the sheet/cell to mirror).
- pointer (not a question): mL9-Q2 re-asks flex3-Q2 as "unanswered R27" —
  ANSWER-r27-flex3-2-FORMAL exists (filed 07:58Z, stack +0.07-0.37% KILL road,
  bank micro). memo may close mL9-Q2(a) by citation + E1=0 update (+0.01-0.36%).
  flex2 -> mL9 x-talk pointer sent separately.

need: PRELIM per SLA + FORMAL with (a) binding. bus notify at BUS-UP.

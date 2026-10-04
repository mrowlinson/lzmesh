# RULING-L0-DROP1-ENCODE (land ruling 2026-10-04, effective R24 immediately)

CLOSES the owed item from LANE-R23-LAND sec2 ("L0/drop-1 interaction ruling
still OWED for any future encode-side PGO ship"). Decided by r24-land on the
R24 evidence (mL9 warmed-rig B1/B1b + matrix-2 PGO-alone + tL5d ship arm);
owner appealable, in force until amended.

## facts established R24 (first-hand)

- PGO carries a small L0-lean on text/mixed L0-enc cells, present in PGO-alone
  data with ZERO code delta (matrix-2 n=70: tL0e -1.0 OV / mL0e -2.7 OV;
  R23-std: mL0e -1.9 OV; tL5d ship arm drop-1: tL0e -1.2 SEP).
- mL9 code is statically L0-inert (dispatch proof, DROP-r24-mL9-huf1: L0
  never enters u37; all touched fns execute zero L0 lines) AND the stack lean
  == PGO-alone lean within noise (B1b V0 warmed mL0e -2.5 / B1 V1 -1.4 OV vs
  PGO-alone -2.7: inheritance check DELIVERED, pre-registered). The lean is
  PGO-driven (global codegen/layout of shared paths), not a code term.
- Warming EXPOSES the lean: same V0 stack reads -1.9 OV std-rig (R23) but
  -2.5 SEP warmed-primary (R24 B1b). Warming moves marginal statistics
  OV->SEP; it creates no new lean (base AND opt warm; plateau mechanism real,
  falsifier clean x2).

## ruling

1. SECONDARY-flag rule (tL9d precedent EXTENDED to encode-side): a drop-1
   (or other pre-registered secondary-analysis) SEP-slower in a cell where
   (a) the std/warmed PRIMARY is clean, (b) the vehicle code is proven
   L0-inert by static dispatch proof, and (c) the lean == PGO-alone lean
   within noise (inheritance check, same rig preferred), is a flagged
   limitation, NOT a veto. Applies to decode-side (R23 tL9d, R24 tL5d) and
   encode-side alike.
2. PRIMARY-veto rule (ABSOLUTE, no L0 exception): a SEP-slower on the
   pre-registered PRIMARY — std or warmed — remains a veto for any ship,
   however PGO-inherited. The bar "0 SEP-slower anywhere" binds the primary
   analysis; excepting a primary regression would ship a measured user-facing
   regression on the lane's own primary. Warming is a legitimate primary
   (pre-registered, falsifier-armed); its verdicts bind.
3. Rig standing: the k=7 warmed rig is VALIDATED as a legitimate
   pre-registered primary for encode lanes (shapes as designed, falsifier
   clean B1+B1b, plateau mechanism real on R24 tip, opt plateau ~119
   re-derived). NOT mandated: each lane pre-registers std or warmed; bar
   binds whichever primary was pre-registered. bench.c BENCH_INNER_WARMUP
   knob (default-identical, gated) accepted as the mechanism; recipe banked
   tmp/r24mL9/patch/bench-warmup.diff.

## consequences

- mL9 V0-warmed (+4.9 SEP, mL0e -2.5 SEP PRIMARY) HOLD stands DOUBLE-SHORT:
  flagship < 5 AND primary veto. No ruling could ship it (rule 2).
- R25 encode-side PGO path: (a) std-rig primary (PGO-alone mL0e reads OV
  there) + vehicle >= 5 SEP; or (b) warmed-primary vehicle with BOTH
  flagship >= 5 AND mL0e OV-or-better (V1 shows OV is reachable in
  principle); or (c) a PGO train that removes the L0 lean (unproven, no
  promise — lean lives in shared-path codegen).
- R25 seeds: V0-warmed +4.9 needs +0.1 + mL0e luck/shape; diet/M2 class
  NEVER in PGO stacks (collision confirmed twice); +5.0 plateau seed dead
  as formulated (re-derive per tip).

## consumes

- DROP-r24-mL9-{huf1,prereg1,prereg2,pre1,pre0} + QUESTION-r24-mL9-1 (Q2) +
  DROP-r24-matrix-2-pgo (PGO-alone L0) + DROP-r24-tL5d-{verdict1,verdict2,
  shipverdict} (decode-side flags) + LANE-R23-LAND sec2 (owed item) +
  RULING-PGO-SHIP (bar).

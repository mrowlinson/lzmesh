# DROP-r28-r28-matrix-2-pgo (PGO reprice 6/18, composition flipped; tL0e veto-class; mL5e stands)

lane: r28-r28-matrix | filed: 2026-10-05T13:58Z | job: pid 64631 on-box 78s exit 0
gates: try0-1.22 enc_base-ABSENT build-port-rc0w0 build-pgo-rc0w2(log-md5 2227c2df==R21-R27) PGO-IDENT-12/12 pgoab-rc0 22x168 WARMUP-x4 pin-uniform load1-1.44-1.48. EXACT PGO 24/24 + PGO-UPLIFT 24/24 (shim, rm'd).

## verdicts (base (band) | pgo (band) | uplift | n | verdict)
SEP(6): tL0e 488.28 (482.53-489.43) | 477.10 (468.96-479.85) | -2.3 | 70/70 | SEP-SLOWER // tL1e +10.2 SEP // tL5e +4.7 SEP // tL9e +3.8 SEP // mL1e 187.41 (183.28-188.54) | 197.01 (190.23-198.41) | +5.1 SEP // mL5e 140.92 (139.20-141.88) | 148.46 (144.49-149.54) | +5.3 SEP.
OV(18): tL0d -0.6 (base 1582.28 / opt 1572.33) / mL0d -1.2 (1506.02/1488.10) / tL1d +1.8 / tL5d +5.9 (868.06 (836.12-874.13) == banked-d1 EXACT incl band) / tL9d +6.2 (859.11) / mL0e -3.4 / mL1d -1.0 / mL5d +7.1 / mL9d +4.5 / mL9e +4.4 / tL1e-done / zeros +0.0 x6 (zL0d n=68/65).
drop-1: 9/15 (std 6 + tL5d SEP +5.9 + mL9e SEP +4.5 + mL0e SEP-SLOWER -3.3).

## adjudication prelims (Q2 filed; concurrence pending)
1. tL0e SEP-SLOWER -2.3 PRIMARY: rule-2 veto-class (RULING-L0-DROP1-ENCODE rule 2 absolute; rule-1 limitation needs clean std PRIMARY — NOT met). both rigs (drop-1 SEP -2.2), pack-level 9/10 (run9 opt 446.43 drag; SEP stands ex-run9), gap 2.68. trend R24 -1.0 -> R26 -1.3 -> R27 -1.4 -> R28 -2.3 (deepening PGO lean on ship tip). 0-slower streak ENDS at 18.
2. mL0e drop-1-only SEP-slower -3.3 (std OV -3.4): rule-1 SHAPE (std clean, pack-level, no single driver) but lean deepened (-2.7->-3.4). Q2 asks limitation-confirm vs escalate.
3. mL5e SEP +5.3 STANDS (reviewed): tripwire (i) tripped (drop-1 SEP +5.4 agrees) -> review: pack 10/10 (opt 148.28-148.81, base clean), T3 NO recurrence (run5 148.28 pack / run7 148.81 pack; counters stay 2/3 + 1/3), gap 2.61 (was 1.46). cleaner than R27 (no drag).
4. flips disclosure-only: tL5d/tL9d SEP->OV ship-explained (code legs rose to banked-d1 EXACT / +3.8%); mL1e OV->SEP reprice (consistent with R27 drop-1 SEP +4.2).
L0d PGO ~0 holds 16th round (dec-side). L0e lean streak dead (both cells negative, deepening).

## pointers
- @memo Q2 (QUESTION-r28-r28-matrix-2) carries Q1-Q4 formal asks.
- @mL9 plateau re-derive per tip follows in LANE (mL9e opt rep-ramp).
consumes: REPORT-r28-matrix.md + ANSWER-r28-r28-matrix-1-FORMAL (tripwire) + RULING-L0-DROP1-ENCODE. ev: lanes/r28-r28-matrix tmp/matrix-r28/ (commit follows).

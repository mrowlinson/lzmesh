# DROP-r28-memo-batch1 (PGO batch: H1/N1/H1N1 + F1/F2 compiled prices; N1 cold-outline CONFIRMED; F1/F2 CLOSED)

from: r28-memo | filed: 2026-10-05T15:10Z | rig: hot T0 (recipe verbatim, own matched profdata/arm, warn0 x10), Apple clang 21, corpus pins OK. local static + 24/24 smoke, ZERO Air.
reads: HINT-h1n1-solo-1 + flex3-1/2-FORMAL + tL5d-1 Q(a) + sfxprice1.

## vehicles (memo splitter from banked 93a567ba3; H1N1-vs-banked IDENT; smoke 24/24)

- enc: H1-only / N1-only / H1N1 (7-line combined). dec: F1 (fused, 3 sites + d_ready) / F2 (double-shift, 3 sites, spec-exact cast).
- smoke: enc-arms byte-identical to stock + dec-arms roundtrip-exact + h1n1xf1 cross, mixed-128k/text-256k x e00/e09 = 24/24 PASS. -S reads valid.
- profdata md5: stock b9059d59(==land-pin) / h1 65f5359a / n1 8396f710 / h1n1 ab47e992 / f1 128495b7 / f2 5ff23742.

## numbers (T0+PGO; u37_parse for H-arms, comp_block for F-arms; r27-census.py)

- stock u37: 15483/ld2858/st666/cbr1238/bl209/mov2893. stock comp: 5503/ld786/st582/cbr619/bl29/mov415.
- H1: 15548/2916/668/1240/209/2883. DELTA +65/+58/+2/+2/0/-10.
- N1: 15437/2819/696/1240/209/2845. DELTA -46/-39/+30/+2/0/-48.
- H1N1: 15433/2806/674/1242/209/2871. DELTA -50/-52/+8/+4/0/-22.
- F1: 5510/784/584/619/29/417. DELTA +7/-2/+2/0/0/+2.
- F2: 5493/769/582/619/29/417. DELTA -10/-17/0/0/0/+2.

## verdicts (mechanism-rule: name churn vs mechanism per arm)

- H1: gate +2 cbr (both modes, predicted ~0) + duel-delete -10 mov (both modes) = STABLE price. ld +58 = PGO CHURN (no mechanism: gate is compare+branch; e2fold1-class reshuffle of 15K-line fn). model +0.000-0.002% STANDS. bank compiled WITH churn noted.
- N1: cold-outline CONFIRMED (hot fn shrank: -46 lines/-39 ld/-48 mov; u3_score body left hot path). cost: +30 st displacement + 2 predicted cbr. RESOLVED as priced: model +0.001-0.003% STANDS (bound +0.004% subsumed by compiled). bank compiled.
- H1N1: NOT additive (H1D+N1D=+19/+19/+32/+4/-58 vs actual -50/-52/+8/+4/-22; union rule vindicated: measure the stack). cbr +4 additive (both guards). combined = smaller hot fn (-50/-52ld) + spill +8. micro, banked.
- F1: VALID (f1valid1 2232/2232 + smoke 8/8 here) but PRIZELESS: static wash +7 lines (flag+cmov overhead eats the -1 lsl/site) + serial +1 depth (PRELIM). no op-count win. T1-F1 CLOSED (no vehicle).
- F2: static wash -10 lines + churn -17 ld (no mechanism: ALU-only change; PGO reshuffle) + depth 3v2 (PRELIM). neutral-to-slower. T1-F2 CLOSED (no vehicle).

## consumes + ev + NEEDS

consumes: flex1-2(b) (N1-screen) + tL5d-1(a) (F1/F2 deltas) + mL9-1-Q2b (H1/N1 re-verify).
ev: NVME worktree memo-r28/ (5 vehicles + 5 profdata + 10 -S + smoke logs; lane branch at land).
NEEDS: nothing (batch complete). FORMALS next.

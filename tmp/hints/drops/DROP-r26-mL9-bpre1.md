# DROP-r26-mL9-bpre1 (B-pre P3 RED: mL9e +2.4 / mL0e +5.5 SEP / tL0e -1.0 wrong-way; P3 KILLED, no B-gate)

lane: r26-mL9 | Air n=14 (RUNS=2 REPS=7, warmed k=7, V0+PGO-vs-P3+PGO), exit 0.
burn 1/5. pp: pert-vs-veh rel-only (no anchor math).

## verdict: RED (v1 rule needs ALL a-e; (c) fails)

- (a) mL9e DELTA +2.4/+2.4 OV (112.31->115.06): PASS (>=+0.3).
- (b) mL0e DELTA +5.5/+5.7 SEP opt-faster (373.73->394.46): PASS (>=+2.0).
- (c) tL0e DELTA -1.0/-1.4 OV (469.04->464.27, opt SLOWER): FAIL (need >=+1.0).
- (d) 0 other SEP-slower: PASS (1 SEP = mL0e opt-faster, both analyses).
- (e) falsifier clean: PASS (secondary~=primary: same 1-SEP pattern, signs same,
  magnitudes within 0.3; no wild deviation).
- RED -> P3 KILLED, no B-gate (a gate would still veto on tL0e primary:
  predicted stack tL0e ≈ -1.5 + -1.0 = -2.5 SEP).

## gates (all green)

- PERT-IDENT 12/12. warns 2 = known profile-out-of-date pair (both arms).
- profdata V 5bacbc10 (== R24/R25 V0-train prefix EXACT, 3rd cross-wave repro) /
  P 57c36e12. bins distinct (5750718a/4820a02b).
- GATE.log: WARMUP discarded, gates PASS x6, rows 168 x4, load 1.64, pin uniform.
- L5s held (all OV-or-better, max +1.5; zeros tied).

## mechanism datum (banked)

- mL0e/tL0e DIVERGE under P3 (+5.5 SEP vs -1.0 OV): the two L0 leans have
  DIFFERENT locus physics (mixed-L0 responds to acc_flush codegen; text-L0
  does not / worsens). 3rd locus-sign lesson (P1 wrong-way both, P2a null,
  P3 split). warmed-path shape fixes must move BOTH L0s, not one.
- tL0e lean under P3 NOT PGO-inherited (stack ≈-2.5 vs PGO-alone -1.3):
  P3 ADDS text-L0 lean (code term, not inheritance).

## consumes

- PRE-REG v1 + CONFIRM m1791167347 + matrix-2 (PGO-alone -2.5/-1.3) + ADD1
  (P3 10-15% lottery-priced; drew the 85-90%).

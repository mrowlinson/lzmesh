# R3 FLUSH4 — triage: R2->R3 closure + remainder classification

- Classes: (ZA,VALID) 131 / (ZA,MUT) 1475 / (DIFF,MUT) 5 / (REV,MUT) 16.
  Zero (DIFF,VALID). Zero CRASH/TIMEOUT/NONDET/ORACLE_BAD.
- Row-identity vs R2 (same keys incl mut_idx): ZA sets identical both ways
  (0 added, 0 removed); REV identical (0/0). DIFF61 valid: 61/61 closed to
  both-ok-equal (preview redrive + zero valid-DIFF in campaign).
- Remaining 5 DIFFs = R2 expansion-5 EXACTLY: same rows, same mutant bytes
  (mut_sha match), same byte-level detail incl p_sha (e.g. giant
  4b00c0c64f017aaa, 49B->1,526,727,168B). Non-MTF class persists as predicted.
- Giant re-verified byte-stable 3x via pipe-sha (full sha256 match all runs).
- Agree deltas: both-ok-equal 25,915 -> 26,591 (+676 = 61 valid + 615 mut
  MTF-carried, exact); both-refused 81,542 UNCHANGED (to the row: ZA sets
  identical, oracle bit-identical).
- DIFF61 predictions scorecard: valid-61->equal YES (61/61); mut-620 large
  drop to non-zero residual YES (620->5, residual = expansion-5 as predicted);
  expansion-5 persist YES (5/5 byte-identical); reverse-16 persist YES (16/16
  row-identical); asym ~unchanged YES (exactly unchanged). 5/5.
- Repros: 5/5 live-verified (R3R1 giant, R3R2 expansion-small, R3R3 asym-valid,
  R3R4 asym-mut, R3R5 reverse-mut) in repros/ + manifest.json.
- Verdict: MTF corruption gate LIFTED (zero valid-DIFF). FAIL overall solely
  on expansion-5 (missing output cap, P0, own fix) + known asym/reverse remainders.

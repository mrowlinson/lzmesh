# FLUSH4 — triage (R9->R10 delta, M33 DUT)

- R9 423 (REV 8 / ZA 415 all-MUT) -> R10 884 (REV 0 / ZA 884 = 837 MUT + 47 VALID).
- REV: removed 8/8 (all e00, byte-ident R9 vectors -> both-refused on R10
  pair, closure-proved). Added 0. e00-8 CLOSED by Q1 gate.
- ZA: carried 415/415 (bytes stable, moved 0) + ADDED 469 / removed 0.
  Added = 422 MUT (e00 233 / e05 93 / e09 88 / e01 8; append 141 /
  dup 141 / byte1 45 / swap2 43 / bit1 42 / bit3 8 / byte4 1 /
  splice_ins 1) + 47 VALID (e00 26 / e05 10 / e09 10 / e01 1).
- 0-new-rows check: FAILED — 469 new divergence rows (full list
  added_r10.txt). 51 families touched, 47 incl their valid base.
- Attribution: all 26 e00 added-valids are 51/59/75B streams (13/8/5) =
  Q1 shape gate over-fire (Q3 P1-UNSAFE realized: valid Apple blobs
  refused). 21 e05/e09/e01 added-valids (26-55B, non-Q1 shapes) = B1
  reject-leg over-fire. Header-preserving ops (append/dup 282/422)
  dominate MUT adds -> family-header-driven.
- R9R1 (==R8R1 bytes): now both-refused (closed, good). R9R2 (==R8R2):
  still o=ok/p=ref (carried ZA).
- CRASH/TIMEOUT/NONDET 0. DIFF 0. Sanity 27318+81558+884=109760 exact.
- Repros: R10R1 added-valid e05 26B, R10R2 added-mut e05 m37, R10R3
  added-valid e00 51B — all live-verified o=ok/p=refused.
- Verdict: FAIL-REGRESSION (P0 valid-breakage + 422 new mut divergences;
  REV-8 close is the only green leg).

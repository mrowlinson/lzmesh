# U11CLOSER — CR-948-U11 TERMINAL-OPEN closure probe

Verdict: **U11-CLOSED**. Q1F5E hash consts hold all legs: values byte-exact
Pal==Msh at every load site + mechanism live-verified (recompute / stride /
hb-steps) + byte-identity 100% × 3 legs + MOK 0 fail.

Legs: L0 host27-26A428, L1 sim27-24A434, L2 Pal26.5-23F77. B270 unacquirable
(ACQ.md: no build/UDID/asset/remote; 24A437 ramdisk route recorded for owner).

## Predictions scorecard (PREDICT.md + ADDENDUM.md + work/PREDICT-x44.txt)

- P-S1 Pal anchors: HOLD (621, 431t/101s/54T, sha 5b66…f7d54e, text 371132,
  const 485569, cstring 311, size 961088B).
- P-S2 consts Pal==Msh: HOLD (C1 ×4+4 sites, C2 ×3+4, C3 ×4+8; regs differ,
  values identical).
- P-S3 rep triple: HOLD (all 3×16B exact both builds, live + file).
- P-H1 24 fresh words: HOLD 24/24 exact, x25=49.
- P-H2 stride: HOLD 690/690 exact vs step=1+((p-1)>>8) (deck hand-candidates
  off-by-one misreads; MD formula itself exact).
- P-H3 host idiom: HOLD (+1072, x7/x30=C1/C2, h3 in w1).
- P-X0 smoke/info/sel: HOLD (INFO-IDENTICAL all legs).
- P-X1 byte-identity every cell: HOLD (76 matrix + 8 ctl + 8 fh + det + info).
- P-X2 determinism: HOLD (9/9 sha 43076663…).
- P-HB1 L5-negative: HOLD (pairs noflip + HB5 split0 constant + 72/72 seed
  sweep noflip, all legs).
- P-HB2 L9 flip-sets: HOLD non-vacuous (seed5 18→19 + seed6 19→20 flip
  [T,T,T]; L5 twins [F,F,F]).
- P-B1 zeros/period4 TAKE: HOLD structural (COMP 55/66B, identical all legs;
  S-token isolation needs tokdump — declared limitation).
- P-B2 rand ≥3/4 RAW-or-no-take: HOLD (3 RAW + 1 COMP-take at P=1000).
- P-B3' ST pattern equality: HOLD (step 258→259 uniform all legs).
- P-B4' EXT k* equality: HOLD (k*=2 all legs; len saturates k≈8 all legs).
- X44 (hb20): HOLD (x25=44 const, 8/8 words, 30825/30825 all-hit exact).
- MISCALIBRATION (non-verdict): TAKE Δ-threshold −40 too strict; observed
  TAKES at −18/−23/−27 via RAW→COMP flip. Future detectors: use block-type.

## Evidence lines (values)

- CONSTS: C1=0x995d97cb4c1db100 C2=0x97cb4c1db1000000 C3=0x3779b100.
  Pal file 0x1bb68: x7×4 (+476/+780/+4408/+5252), x30×3, w24×4+.
  Host rt 0x19630eb40: x7×4 (+492/+3240/+4088/+6620), x30×4, w1×8.
  Idiom: mul/lsr→x13, mul/lsr→x14, mul/lsr#20→w15 + heads + insert loop.
- LIVE: x25=49 (N=2000,hb15,L5) + x25=44 (N=40000,hb20,L9), constant all hits.
  h1=(w·C1)>>(64−hb), h2=(w·C2)>>(64−hb), h3=(w32·C3)>>20.
- STRIDE: 690/690 visits exact, first gap 257→259, model v+=1+((v−1)>>8).
- REP: 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e /
  00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f /
  00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f (both builds).
- XBLD: matrix 75/75 SAME (+det scorer-artifact closed 9/9); MOK7 0 fail
  (75×7 + 8×7 + 8×7 + det 3 + smoke); walk ok all (sum==N, FF-final).
- FLIP: L9-seed5 (16382,16383) [T,T,T] nb=2; L9-seed6 (32766,32767) [T,T,T]
  sp0 12181→12192; L5 twins [F,F,F]. HB5/HB9 series constant+identical.
- FINDING (non-U11): L9 hashes densely (30825 hits/40K, match-skip gaps);
  stride-skipping = L5 match-free behavior. Level loops share consts.

## Residuals (owner-lane, non-U11)

- R-EXT-RULE exact j arithmetic → finder-micromodel lane.
- R-STRIDE-L9 exact skip rule w/ match-jumps → finder-micromodel lane.
- R-SUB16K small-boundary observability → GAP-10 W1 (carried).
- B270/24A437-arm64e → coordinator/arm64e lane (route in ACQ.md).
- S-token isolation (S(d64,L64) proof) → GAP-07 B2 tokdump lane.

## Files

- U11CLOSER.md (this), ACQ.md, PREDICT.md, ADDENDUM.md, CHECKPOINT-H.md
- u11lib.py, u11probe.c, u11probe_host/sim270/sim265, u11run.py, u11score.py,
  u11fh.py, inputs/ (89), out/ (enc+raw+MOK), logs/ (ACQ/H/S/B), work/
  (pal26.dylib, pal_enc.dis, matrix.txt, verdict.txt, fh.log, PREDICT-x44.txt)

## Attestation

Reads: KICKOFF + 03-full + 02-(1..1001) + 10-one-window(133/166) + GAPTABLE +
Q1FINDER5.md + XBLD3.md + own files. No search over LZMESH docs. No 2nd window
on docs/10. No commits. Writes confined tmp/u11closer/. Devices u11-270/265
created/used/deleted; protected booted devices untouched. lldb/disassembly on
Apple TEXT only; no decompiler output. B270: no forbidden contact.

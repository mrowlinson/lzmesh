# tmp/r25land/RECOMPUTE-LOG.md (r25-land: every landed number re-derived first-hand)

base: lanes/lane-4 @7b4e78291. tools: hunter-committed port/bench/cmp.py +
matrix tmp/matrix-r25/recompute25.py (R5/R7/R9-R24 verbatim) + land
paired_check.py (NVME waves/r25-land/, per-(run,rep) sign). outputs in
this dir (*-land.txt) + NVME waves/r25-land/ (shim, logs, tiers).

## tL5d 12/12 EXACT (diff-clean vs lanes/r25-tL5d cmp files)

- G1 std: cmp-stack.txt + cmp-code.txt EXACT (tL5d-stack-land.txt,
  tL5d-code-land.txt). stack 1/23 (only SEP tL0d +1.6 non-flagship),
  flagship +3.3% OV (896.06 [844.59-925.93] -> 925.93 [862.07-950.57]);
  code 0/24, flagship +2.0% OV. 0 SEP-slower (grep).
- G1 drop-1: cmp-stack-drop1.txt + cmp-code-drop1.txt EXACT. 1/24 + 0/24,
  same-cell, falsifier clean.
- P1 std x4 (ab/ab-{code,stack,b1,p2}): EXACT. code +2.7 OV / stack -1.8
  OV / B1 +8.0 OV / P2 -6.0 OV (all 0/24, n=14/14).
- P1 drop-1 x4: EXACT. code-d1 3 SEP (tL1d/tL5d/tL9d, all <5, verified
  in-file); others 0/24.
- paired uniformity (land script): P2 14/14 neg (med -5.5 vs hunter -5.6,
  0.1 method); B1 14/14 pos (proper-median +5.7 vs hunter +5.6; land
  script upper-median +7.0 artifact, moot). collider CONFIRMED.
- pp land: stack rel +3.3pts / gap-share +1.8pp (gap -45.5%); code +2.0 /
  +1.1pp. bar (>=5 SEP flagship) missed -> HOLD stands.

## mL9 6/6 EXACT (diff-clean vs lanes/r25-mL9 cmp files)

- B1reg std+d1 (r24mL9/ab-gate/): EXACT. mL9e +4.7 SEP (114.05
  [113.33-114.57] -> 119.39 [117.48-120.33], 11/13); mL0e -2.8 SEP +
  tL0e -1.5 SEP PRIMARY vetos (only 2 slower-SEPs, grep). DOUBLE-RED.
- P1 std+d1: EXACT. mL9e DELTA +1.0 OV (passes +0.3); mL0e -1.6 wrong-way
  (need +1.5); tL0e -4.0 SEP. RED.
- P2a std+d1: EXACT. 0/24 null (mL9e -0.7, mL0e -0.3); d1 1 SEP = tL0e
  +0.7 opt-faster secondary-only. RED.
- inheritance: mL0e -2.8 vs PGO-alone -2.5 (D0.3); tL0e -1.5 vs -1.2
  (D0.3). PGO-driven x2 (within noise).
- pp land: B1reg rel +4.7pts / gap-share +1.8pp (anchor 296.91).
  Q-2 margin trigger 4.7 < 5.3 FAILED -> burn not authorized.

## matrix VALUES-IDENTICAL 24/24 + PGO IDENTICAL 24/24

- recompute25.py re-run on branch ev: MATRIX identical (only WARN-line
  path prefixes differ; values diff-clean after normalize) 23/1, top-6
  enc order identical, 24/24 UNMOVED. PGO via land shim (bbase->port,
  bnew->apple): IDENTICAL 6/18.
- cmp-pgo.txt read first-hand: 6 SEP all opt-faster (+10.3/+4.7/+4.1/
  +8.4/+8.4/+5.4); mL9e base-hi 114.18 > opt-lo 114.14 overlap 0.04 +
  suspect-opt:run2; negatives all OV (tL0e -1.2 / mL0e -2.5 / L0decs)
  -> 0 SEP-slower (16th straight).
- DIV-lines.txt (this dir): datalines md5 5d68b09c == R24 pin EXACT.
- SHIP-CONFIRM: PGO bnew 897.67 (844.31-922.85) inside gate 896.06
  (842.89-924.56); rel +0.2% / gap-share +0.1pp. HOLD B1P2 +0.2/+0.1pp
  UNMOVED (banked 877.19 > 833.33 band top). mL9e +0.4/+0.2pp RECONFIRM
  (112.01 inside R24 band; banked V0 119.05 above).
- L5 tip: tL5e 105.75 (+0.1) / mL5e 140.45 (+0.2) / tL5d 825.08 (+0.2) /
  mL5d 1582.28 (+0.0) vs R24 RANKING — all UNMOVED, medians inside.
  Apple-noise corroborated: tL0e apple -7.7% (1033.06->953.00), tL0d
  apple -8.9% (2380.95->2168.22), zL9e apple -1.4%, ports UNMOVED.
- drop-1: PGO 10/14 (tL0e -1.1 SEP-slower flagged NOT-veto per RULING
  rule 1, std primary clean); matrix 0 flips. plateau 119.53 re-derived
  (rep-ramp tops, top-2 avg; R24 ~119).

## sidecar 48/48 corroborated (NVME waves/r25-sidecar/verdicts-e0*.txt)

- 16/16 refused x3 selectors (oracle|ON|OFF = refused|refused|ok,
  off-bytes == expected); controls 4/4 agree; oracle==off 4/20 per
  selector. check1 load-bearing incl run=34=bound+1. R1m CLOSED, concur.

## prereg/rotation calls (land judges)

- witnesses (sha256-8, mailbox): f2acae1b / 67c02ed7 / 16fd6ea2 /
  601d2929 / 761f2e77 / 5a82671c (v2.1 in-place) ALL MATCH.
- mL9 script rotation COMPLIANT: v1 sec1 says "md5-pinned at burn";
  R24 OUT-fix disclosed + content-verified + pinned 7e4488ef at burn.
- tL5d v2 post-P1-selection ACCEPTED for HOLD/bank: disclosed L5-6,
  zero B1B2a bytes at filing; fresh gate owed for any future B1B2a ship.

## bytes (land tree = tip, zero src delta)

- pins enc 3fec8aa3 / dec 0dae2df4 EXACT. -S: enc __text 234360 / insn
  58590 / bl 1022 (== R23/R24); dec 21928 / 5482 / 40; u37_parse 14572
  / u37_build 2627 (== R24). recipe: size -m + otool -tv tab-pattern.
- units default 1076 PASS / 6 XFAIL / 6 XPASS / 0 FAIL rc0 (port_cli
  built first; log land-unit-default.log). smoke default 1232/0 PASS
  vs land-built oracle_probe (101s; bytes differ from Sep-17 main-copy,
  toolchain rebuild from pinned oracle_probe.c).
- tiers (gate arm tip-vs-tip) + scalar set: summaries filed in this
  dir (land-*-summary.json) + logs NVME. (see LANE sec3 for verdicts)
- hunter bytes re-verified on branches: mL9 30/30 summaries PASS +
  units 1076 x6 0 FAIL; tL5d bb-unit 1076 + 6 XFAIL (same set as land).

## L5-neutrality (load-bearing): HELD, 7th round

- B1reg L5s SEP/OV-faster (+5.5/+8.2/+6.1 SEP, +10.1 OV, zeros tied);
  G1 stack/code L5s all OV-or-tied; matrix L5 UNMOVED; PGO L5
  SEP/OV-faster; 0 L5 SEP-slower anywhere. layout-perturb UNRUN with
  cause (0 ship claims).

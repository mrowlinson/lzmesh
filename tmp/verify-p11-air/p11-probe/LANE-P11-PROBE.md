# LANE-P11-PROBE (Tue Sep 29 2026)

## Verdicts (numbers first)

- BYTE-IDENTITY: FULL 57904 cells base=91/new=91 ENC_DIFF, NEW=0 FIXED=0.
  Holdout 3008 cells 3=3 NEW=0. Unit 4/4 green (1073 PASS 0 FAIL x3 default
  + x1 scalar, exit 0). Gate PASSED. All on Air (oracle gate 24/24 pinned
  sha-ident local-vs-Air).
- TIMING (Air slot 1, gated A/B): n=35 10 SEP/14 OVERLAP; n=70 same 10 SEP
  cells, same magnitudes. 0 gate refusals both. Verdict: CONFIRMED FASTER.
- SHIP: yes. +34..50% enc throughput on u37 cells (6 cells), +52..100% on
  zeros-enc (4 cells), L0-enc + dec untouched (OVERLAP, zeros-dec +0.0%
  exact). Single commit 126c1448.

## Timing (Air M1, taskpolicy-t0l0, load1 ~1.4-1.7, thr 16)

n=70 (RUNS=10 REPS=7), SEPARATED opt-faster:

| cell | uplift |
|---|---|
| text-enc L1/L5/L9 | +42.1/+42.6/+48.3% |
| mixed-enc L1/L5/L9 | +36.1/+39.6/+45.9% |
| zeros-enc L0/L1/L5/L9 | +51.8/+100.0/+100.0/+95.2% |

n=35 same 10 cells SEP (text +41/+45/+50, mixed +34/+37/+48,
zeros +51/+95/+100/+95). text/mixed L0-enc OVERLAP (-0.4..+1.2%).
All 12 dec cells OVERLAP (zeros-dec +0.0% exact, timer floor).
cmp.py repro EXACT locally (diff clean both n).

## Bed (ship-off census.patch, Air; bed==port_cli bytes 12/12 cells)

Per-encode u37 builds, base code:

- large u37 (mixed/text x L1/L5/L9): want37=2 emit37=1 build=3 parse=6
  reparse=3. = (want + dispatch re-want + real emit) x (parse + F1
  re-parse). 4/6 parses killed (67%). d1=2 d1emit=0 (n>62 instant reject).
- small e01/e09 (14160 encodes, pinned PYTHONHASHSEED=0): builds
  hist 0:6350 1:6946 2:10 5:854. Killed = 6946 + 20 + 854x4 = 10382 of
  11236 builds (92.4%). build=5 kept: 4/5 killed (80%). build=1/2 RAW:
  100% killed (want-probe + G1-bail trial, bytes discarded).
- killed trial == whole parse (identical code path, same tables).
  L0 + zeros: 0 builds (negative controls).

Fusion check (census on new): mixed-L5 build 3->2 parse 6->4 reparse
3->2. Mechanism proven before batteries.

## Code (1 commit, 126c1448 on lanes/p11-probe)

- port/src/lzmesh_enc.c: lzmesh_p11_arm() evaluates the want chain ONCE,
  returns dispatch arm; lzmesh_encode switches on arm. Arm order + gates
  mirror want_comp + dispatch line-for-line (verified skeleton diff).
  Wants pure in (src,size,level)+cached env knobs => 1 eval == 2.
  want_comp kept intact (API compat, no external callers).
- zeros-enc 2x: old path re-scanned is_run + nblocks in dispatch; on a
  ~20-40us run encode that dominated. Bytes identical (FULL 0 NEW).

## Consumed / mailbox

- ANSWER-p10-tabinit-1: bed-first routing obeyed (counters before code).
- ANSWER-p10-AIR-UP: reboot noted (Air up 2h, daemons settled load
  ~1.4); oracle gate re-bedded anyway (24/24 ident sha 1e627ce5...).
- No QUESTION filed (no approach abandoned). answers/ polled, none open.

## Provenance

- Base 2ebb15d6 (lane-4); new = lanes/p11-probe @ 126c1448 (+ evidence).
  Air builds from local git-archive tarballs; Air checkout ed9443a8
  never switched, verified clean before/after. /tmp/p11-probe removed.
- Battery venue: AIR (gate passed; 15.2 refusal gone on 27.0.1).
  18 shards xargs -P8, same Air oracle both sides.
- This dir: batt-{base,new}-{full-s0..s7,hold-s0}/ (summary+findings;
  vectors/ excluded, repro via --seed-offset), batt-compare.txt,
  ab-n35/ ab-n70/ TSVs + GATE.log, cmp-n35/70.txt (+ -local repro),
  unit-new-{1,2,3,scalar}.log, census/ (p11-corpus.txt, bytecheck.txt,
  .env.err), d1sweep/bytdiff (.txt + .py, pinned), oraclegate.py +
  oracle-{local,air}.pinned (cmp-identical), newc-e05.err (fusion
  census), census.patch (ship-off), batt-air.sh, cmp-batt.py.
- Claim tmp/CLAIM-p11-probe.md filed, removed at end. No push.

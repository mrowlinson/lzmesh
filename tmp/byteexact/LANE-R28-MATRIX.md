# LANE-R28-MATRIX (Round 28: fresh SHIP-tip ranking + PGO reprice; d1 SHIP-CONFIRM; tL0e veto; mL5e stands)

- Base: r27-land2 @fdd6327ba (SHIP tip: tL5d-d1 L0-ship; enc 3fec8aa3/dec 5a147a81). rev-parse match, drift 0.
- Branch: lanes/r28-r28-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-matrix).
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA echo ONLY (fdd6327ba, SHIP-tip comment; non-gating log text) + results r28matrix-* (tiers pending batch window).
  enc/dec md5 unchanged (3fec8aa3/5a147a81). No new bins.
- Tree pins R28: EXPECT_SHA fdd6327ba207c803f54bc685ce8d403b24565135,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 5a147a81d4df9269f52e652981dd5776.
- Jobs: air_matrix.sh submit (pid 56465) exit 0; PGO submit (pid 64631) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.29, pgo 1.22); idle-verify first-hand (load 1.07, 0 bench jobs,
  disk 0.05 MB/s; BB bzserv 20-22% push-churn SETTLED pre-submit: 22.4->8.7->drained,
  fseventsd/mds/Finder indexing the push drained in parallel; pre-submit gate passed).
  Slot: GO GRANTED GO-r28-matrix-1 (matrix FIRST per BUS-UP order matrix->mL9-H1N1->mL9-stack->tL5d->land-timing);
  CLAIM-air-slot.md 13:25Z->13:53Z (28 min incl both jobs + pulls + clean); RELEASE + REPORT filed, remote-clean VERIFIED.
  Lane-id ACCEPTED r28-r28-matrix (brief setup steps pin verbatim x3; R2 amended wave-wide for mixed ids).
  BUS-UP consumed + ANNOUNCE/CONFIRM/RUN-START/RUN-STOP/RELEASE + REPORT + drop/Q notices (m1791206454/650/093/924/370/435, all acked sub-1s).
- Wall: matrix 618s on-box (13:31:25Z->13:41:43Z; ==R27 to the second; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 78s on-box (13:44:58Z->13:46:16Z, ==R27). Matrix-end->PGO-submit
  gap 187s (>60s floor respected, dispatcher-logged).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). No local build per AIR-MAX (probe-only:
  local toolchain == Air; Air BUILD-MATRIX-OK rc=0/warn0 is the gate).
- run8 load 2.03 noted (matrix headers; cmp header load1 1.12-2.03); 0 suspect flags, EXACT x4 green.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R28 SHIP base, enc 3fec8aa3 + dec 5a147a81); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box vecs line sha 1e627ce5e114d6d7... == R27 line EXACTLY, == R23-R27;
  pulled oracle-now.bin == pinned oracle-air.pinned, cmp IDENTICAL; pinned file unchanged since harness creation).
- quiet-wait try-0 pass (1.29); rc=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 20/20 runs rows=168/168; header audit bins-differ (bench vs abench) + pins uniform
  taskpolicy-t0l0; side order alternating 5x[port apple] + 5x[apple port];
  void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs (per-file counts verified 9/3/12);
  DIV datalines md5 5d68b09c == R12-R28 EXACTLY (ship-tip dec change: 0 byte-divergence, lossless confirmed behaviorally).
  (Script's stale "want 120" text vs actual 90 IDENT lines = 9/run x 10: non-gating echo, disclosed.)
- Recompute (tmp/matrix-r28/recompute28.py = R5/R7/R9-R27 verbatim, md5
  1c2551f3; checker pair tmp/r28scratch/r25_cmp_check.py +
  r25_uplift_exact.py, R25 copies): row-audit PASS (20/20x168); MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout). 9 ns==0 skips = zL0d floor (n=61/70).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.22); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21-R27, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform;
  load1 flat 1.44-1.48. Verdicts 6 SEP (5 faster, 1 slower) / 18 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  worktree pgo-shim, rm'd after per R27).
- HEADLINE: R27 6 SEP (0 slower) -> R28 6 SEP (1 slower): +tL0e SEP-SLOWER -2.3 / +mL1e SEP +5.1 /
  -tL5d OV +5.9 / -tL9d OV +6.2; holds tL1e +10.2 / tL5e +4.7 / tL9e +3.8 / mL5e +5.3.
  0-slower streak ENDS at 18 (memo FORMAL-confirmed rule-2 veto (BINDING)).
- tL0e SEP-SLOWER -2.3 PRIMARY (was OV -1.4): base 488.28 (482.53-489.43), opt 477.10
  (468.96-479.85), gap 2.68, n=70/70; drop-1 SEP-SLOWER -2.2 (n=60/60). pack-level 9/10
  (opt run-meds 475.29-479.85); run9 opt 446.43 = DRAG (SEP stands ex-run9: opt-hi ~479-480 < base-lo 482.53).
  trend R24 -1.0 -> R26 -1.3 -> R27 -1.4 -> R28 -2.3 (deepening systematic PGO lean on ship tip).
  RULING-L0-DROP1-ENCODE rule 2 (PRIMARY-veto ABSOLUTE): rule-1 limitation UNAVAILABLE (std not clean).
  WAVE CONSEQUENCE: every R28 PGO-stack variant tL0e-veto-bound.
- mL0e: std OV -3.4, drop-1-only SEP-SLOWER -3.3: rule-1 flagged LIMITATION (memo FORMAL; deepening watch R29).
  pack-level (opt run-meds 385.80-391.85, no single driver); std overlap via base low tail (base-lo 383.44, tightens to 396.70 ex-rep1).
  lean deepened R24 -2.7 -> R26 -2.5 -> R27 -2.8 -> R28 -3.4/-3.3.
- mL5e SEP +5.3 STANDS (was +5.4): base 140.92 (139.20-141.88), opt 148.46 (144.49-149.54), gap 2.61 (was 1.46).
  tripwire (i) TRIPPED (drop-1 SEP +5.4 agrees = SIGNAL) -> review DONE: pack-driven 10/10 (opt 148.28-148.81, base clean),
  T3 CLEAN (run5 148.28 pack = NO 3rd recurrence, stays 2/3; run7 148.81 pack = NO 2nd, stays 1/3), no drag.
  memo FORMAL-concurred; DROP-r28-mL9-t4watch1 independently concurs (counters stay).
- tL5d OV +5.9 (was SEP +9.2): SHIP-EXPLAINED (code leg 827.81->868.06 == banked d1 868.06 (836.12-874.13) EXACT incl band).
  tL9d OV +6.2 (was SEP +7.7): SHIP-EXPLAINED (code leg +3.8%, bands disjoint). mL1e SEP +5.1 (was OV +4.5):
  REPRICE (R27 drop-1 already SEP +4.2 = independent collection agrees = signal). disclosure-only (memo FORMAL-concurred).
- L0d PGO ~0 16th round (tL0d -0.6 / mL0d -1.2 OV). L0e PGO-lean streak dead. Mixed-dec PGO uplifts shrank
  (ship code rose, all OV both waves): mL1d +6.0->-1.0 / mL5d +10.0->+7.1 / mL9d +7.7->+4.5 / tL1d +4.5->+1.8.

## SHIP-CONFIRM (tL5d-d1) + R23-ship re-base + HOLD reconfirm (V0/union)

SHIP-CONFIRM = R28 legs inside ship-arm opt bands (gate-r27tL5d.log n=35: tL0d opt 1572.33 (1515.15-1582.28), mL0d opt 1488.10 (1470.59-1506.02)).
- text L0 dec (SHIP flagship, R27 +20.1): tip 1552.80 (1373.63-1582.28) INSIDE, rel -1.2%, gap-share -0.8pp (R28 apple 2304.20).
  PGO base 1582.28 (= band-hi boundary) + PGO opt 1572.33 (= median EXACT). CONFIRMED.
- mixed L0 dec (co-flagship, R27 +17.9): tip 1506.02 (1373.63-1506.02) AT band-hi (boundary), rel +1.2%, gap-share +0.8pp (apple 2314.81).
  PGO base 1506.02 (boundary) + PGO opt 1488.10 (median EXACT). CONFIRMED.
- text L9 dec (R23 D1P4 ship): code present (tree pins); value RE-BASED 827.81->865.05 (+4.5%, +2.4pp, bands disjoint, d1 shared-path effect). new null 865.05.
- mixed L9 enc (V0-warmed HOLD flagship): R28 112.31 (107.55-113.96) vs R27 112.31 (107.09-113.96): median EXACT, rel +0.0%, gap-share +0.0pp.
  RECONFIRM. banked V0-warmed 119.39 (117.48-120.33) above tip band: HOLD stands.
- union HOLD: N/A-timing (never timed; bytes-gated only; R28 prescreen deferred per DROP-r27-flex1-union2). bytes-basis intact
  (enc 3fec8aa3 unchanged + DIV-md5 stable + 24/24 tip-vs-union IDENT banked). mL9 rebuts if read differs (pointer in drop-1).
- L5-neutrality: RE-BASED on ship tip (tL5d 865.05 / mL5d 1666.67 new nulls; enc legs tL5e -0.0% / mL5e -0.3% UNMOVED).
  9-round pre-ship neutrality held; ship moves L5d by construction.

## Delta vs R27 (full table RANKING.md)

- Top-6 enc rank order IDENTICAL: mL9e -62.1 (#1, +0.1) / tL9e -61.3 (#2, +0.0) /
  mL5e -60.0 (#3, +0.1) / mL1e -59.5 (#4, -0.1) / tL1e -57.5 (#5, +0.2) /
  tL5e -57.0 (#6, +0.0).
- SHIP-MOVED 8/8 mixed/text dec (all UP, +4.0% to +22.0%): tL0d +22.0 / mL0d +19.3 /
  mL1d +7.1 / tL1d +5.4 / mL9d +4.9 / tL9d +4.5 / tL5d +4.5 / mL5d +4.0.
  Formal CHECKs (median outside prior band): tL0d/mL0d/tL9d/tL5d/tL1d (tL9d/mL0d/tL0d bands disjoint).
  Directional-inside (inside+overlap but +4-7% beyond enc-noise ±0.8%, 8/8 sign-consistent): mL1d/mL9d/mL5d.
- UNMOVED 16/16 rest (all enc + all zeros-dec): rels within -0.8%/+0.5% except zeros-L1-enc
  -4.8% MEDIAN-QUANTIZATION-MIRROR (band identical, inside+overlap; R27 noted +5.0% up, R28 reverted).
- NOISE (disclosed, port UNMOVED): tL0e gap -2.7pp APPLE-SIDE (apple 971.25->1018.44 +4.9%, port -0.8% inside+overlap);
  zL0e +1.2pp (apple 1984.63->1953.12); run8 load 2.03 (0 suspect flags).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=61/70; R27 n=64/70), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R27: SEP count 6 -> 6 (composition flipped: +tL0e-slower/+mL1e, -tL5d/-tL9d; adjudication above).
  1 slower (tL0e; 0-slower streak ends at 18). L0d PGO ~0 16th round.

## Drop-1 secondaries (R23-onward standard: std primary + drop-1 secondary)

- PGO drop-1: 9 SEP / 15 OV (std 6 + tL5d SEP +5.9 + mL9e SEP +4.5 + mL0e SEP-slower -3.3).
  mL5e drop-1 SEP +5.4 (agrees std = tripwire i SIGNAL, reviewed, STANDS). tL0e drop-1 SEP-slower -2.2 (agrees std = veto packs).
  tL5d drop-1 SEP +5.9 (same uplift as std OV +5.9: sliver boundary). mL9e drop-1 SEP +4.5 (std OV +4.4: sliver).
- Matrix drop-1 uniformity: 0 flips (23/1 both ways, same zL0d floor n=51/60).
- Plateau re-derived per tip (standing): mL9e opt rep-ramp 113.84 117.65 118.60 116.60 119.16 119.27 119.33,
  top-2 avg 119.30 (~119.3; R27 119.02, R26 119.31, R25 119.53). base tops ~114.34. mechanism intact on ship tip.

## Bytes gates (LANDED by land 16:2xZ in LAND-WINDOW; batch pid 41445 exit 0)

Gate semantics (R23 RESOLVED): gate = BASE-vs-TREE (tip CLI vs tip CLI here,
tree==tip), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (enc unchanged).

- units: 1083-anywhere/1076-linestart/0F/0S BOTH modes TRUE-scalar (47 test
  files, 51 scalar flag-lines, bins-differ, streams 12/12 IDENT).
- smoke: 1232/0 x2 (default + scalar).
- gate arm 0 NEW: HOLD 3008/0 + FRESH 3008/0 + FULL 12784/0 + d77 57904/0
  (12/12 shards PASS; merged locally via merge_shards.py).
- forensics R26-identical: FULL 0 / HOLD 3 md5 28e88582 / FRESH 8 md5
  c67cba34 / d77 90 byte-IDENTICAL vs r26matrix-d77-vsoracle.
- filed: port/results/r28matrix-{hold,fresh,full,d77,smoke,smoke-scalar} +
  {-vsoracle x4} (summaries+findings ONLY, no vectors).
- in-matrix bytes already green: IDENT=9 DIV=3 md5 5d68b09c == R12-R28,
  PGO-IDENT 12/12.

## Comms + evidence

- Sent: ANNOUNCE+laneid-CONFIRM+GO-request (m1791206454) + GO-CONFIRM (m1791206650) + RUN-START matrix (m1791207093) +
  RUN-STOP matrix + RUN-START pgo (m1791207924) + DONE/RELEASE + REPORT (m1791208370) + drops/Q2 notice (m1791208435).
  All acked sub-1s (0.22/0.25/0.73s sampled; triples via dispatcher).
  Received: BUS-UP + LANEDIFF (lane-id ACCEPTED r28-r28-matrix, R2 amended) + GO-r28-matrix-1 + memo PRELIM/FORMAL triggers (Q1 PRELIM+FORMAL, Q2 PRELIM+FORMAL).
  Q/A 2 filed (Q1 PRELIM+FORMAL CLOSED pre-data; Q2 PRELIM+FORMAL CLOSED post-data). Drops 2/2 (matrix-1 + matrix-2-pgo),
  mailbox + branch. Q/A diff 0 VERIFIED (2/2+ CLOSED).
- Footguns owned x4: /tmp probe-file (rm'd same run; NVME ban honored after) + pgo-shim relative-depth (fixed, EXACT green, shim rm'd) +
  pgrep -c on BSD (no such flag; reran BSD-correct) + pipe-masked waitmsg rc (redrained with rc capture).
- Evidence on branch: tmp/matrix-r28/{RANKING.md, RANKING-mechanical.txt, recompute28.py (md5 1c2551f3),
  recompute-out.txt, recompute-pgo-out.txt, cmp-matrix-drop1.txt, cmp-pgo-drop1.txt,
  ev/ (idle1-6 + remote-clean logs), matrix-ev/ (job+build logs + cmp + oracle-now.bin + matrix/ incl raw/),
  pgo/ (SUBMIT-CMD.txt + job+build logs + cmp + pgobytes28.txt + gated-pgoab/), drop1/ (mport/mapple/pbase/pnew + headers)} +
  tmp/r28scratch/{r25_cmp_check.py, r25_uplift_exact.py, gen_ranking28.py, run_medians.py, plateau.py, rankstage/} +
  tmp/hints/drops/DROP-r28-r28-matrix-{1-matrix,2-pgo}.md + port/results/r28matrix-*/ (tiers pending) + this LANE.
- pp conventions (R28 apple anchors): mL9e 296.21 / tL9e 226.86 / mL1e 461.25 /
  mL5e 350.14 / tL9d 1543.21 / tL5d 1506.02 / tL0d 2304.20 / mL0d 2314.81. SHIP-CONFIRM tL0d: rel -1.2% + gap-share -0.8pp.
  SHIP-CONFIRM mL0d: rel +1.2% + gap-share +0.8pp.
  HOLD V0: rel +0.0% + gap-share +0.0pp (median EXACT).
- Consumes: LANE-R27-MATRIX + RANKING-R27 + DROP-r27-tL5d-shipverdict (ship bands via gate-r27tL5d.log) +
  RULING-L0-DROP1-ENCODE (rules 1+2) + ANSWER-r28-r28-matrix-1-PRELIM/FORMAL (tripwire carry + T3 BINDING) +
  ANSWER-r28-r28-matrix-2-PRELIM/FORMAL (4 adjudications BINDING) + DROP-r28-mL9-t4watch1 (mL5e concurrence) +
  DROP-r28-memo-rigvalid1 (enc-unchanged corroboration; no gate impact) + DROP-r28-mL9-h1n1regen1 (queue-2nd confirmed) +
  DROP-r27-flex1-union2 (union bytes-gated, timing N/A) + d8bef4eef (union bank) + BUS-UP/GO-r28-matrix-1/LANEDIFF.
  Scanned hunter-domain: tL5d-t2mech1/t2design1/leanprice1/sfxf11/t1close1 + mL9-t3poskill1 + flex2-stackmath1 + memo-f1valid1 +
  HINT-h1n1-solo-1/2 + flex3-p1locus1 (all incidental or no-matrix-mention; nothing owed to matrix).

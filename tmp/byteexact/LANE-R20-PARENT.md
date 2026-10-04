# LANE-R20-PARENT (land: 0 SHIP + 2 HOLD + ranking + memo 2/2 + bus; verdicts first-hand)

branch: lanes/r20-land | base: lanes/lane-4 @b1998617f | style: caveman. numbers-first.
grade: PROGRESS (matrix committed + both flagships fully-gated verdicts; every filing re-derived first-hand incl recompute x2 + DIV md5 + reconfirm arithmetic + staged md5s + -S + PMU + bytes tiers + ack audit; 0 voids; 0 carries).
ships: NONE. holds: tL9 T2 (Air-killed stack, banked 8b3748b19, NOT merged) + mL9 no-vehicle (beds-only, e95edbd54, NOTHING banked).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD tL9 T2-alloccache (lanes/r20-tL9 @8b3748b19, BANKED, enc e4940491):
  __thread 64-slot best-fit free-list, 66-line pure insert (66+/0- verified).
  Air prescreen n=6 x2 (T2+PGO): ab1 tL9e +0.3% OV (87.83->88.07) / ab2
  +0.8% OV (87.50->88.25); 4 SEP all opt-faster both runs, 20 OV, 0 slower.
  rel-uplift +0.9pts (ab2) + gap-share +0.3pp land-recomputed (gap
  -61.4->-61.1 vs apple 226.86; hunter filed +0.1pp coarse off matrix
  anchor, no verdict impact). kill = PGO-interaction drag (PGO active per
  L1/L5 SEP; T2 drags
  L9e under PGO; noinline 83235->77452 did NOT recover) + fixed ceiling
  +4.4 < 5. T1-genbit KILLED by warmth (SLC-cold 200-400us > 140us wall;
  P10-accepted RESTORED; alias leg voided by harness bug, owned).
  L5-neutrality HELD (tL5e +4.0 SEP both runs; 0 slower anywhere).
- HOLD mL9 no-vehicle (lanes/r20-mL9 @e95edbd54, beds only, tree == tip):
  nparse=1 all 9 cells (P11/P14 fused) + shape map (bestcall 68.6 / tabinit
  7.2 / huf-build 9.3 / huf-emit 5.2 / h3-probe 2.7) + h3 nblocks 3/5 +
  pins EXACT (mL9e 32708) + tip.s 76994 EXACT. stack ceiling ~2-3%
  (bestcall 1-2 + emit ~1 + alloc ~0.5; SIMD KILLED structurally by memo).
  pp N/A both conventions (no vehicle). no Air burn (bar discipline).
- RANKED matrix (lanes/r20-matrix @05d61f645, MERGED pins+evidence):
  fresh H9-tip n=70: 23 SEP / 1 OV (zL0d n=64/70 floor cell), zero flips.
  HOLD-reconfirm 1/1: mL9e 112.41 in R19 band, rel -0.3%, gap-share -0.1pp.
  KILL-reconfirm 1/1: tL9e 87.97 in R19 band, rel -0.0%, gap-share -0.0pp.
  UNMOVED 22/22 (rels -1.3/+0.9). DIV md5 5d68b09c == R12-R19 EXACT.
  PGO 5 SEP / 19 OV (tL1e +10.7 / tL5e +4.2 / tL9e +4.0 / mL1e +5.2 /
  mL5e +5.5; mL9e OV +4.0 tail-touch 2nd round; tL9d EXACT-touch OV
  739.64==739.64). 0 slower = 11th straight 0-slower round.
  L5-neutrality: tL5e -0.1% UNMOVED + PGO tL5e SEP +4.2.
- CLOSED memo (lanes/r20-memo @f95c2a768, MERGED beds+Q/A+drops):
  Q/A 2/2 FORMAL (diff 0 both stems, verified first-hand): mL9-1 Q1 NONE
  (T1 HUNT->killed, ADD1+CORRECTION) + Q2 LEAVE + Q3 peek-CLOSE; tL9-1 Q1
  split-TOP/ticket-CLOSE (PMU) + Q2 lo-skip-CLOSE (text-L9 DIV) + Q3
  picked-over. 7 drops. PMU 19/19 rc0 EXACT (smoke + Q1-16row).
  bytes count-only (recon EXACT every rig). bed-only, zero port diff.

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- matrix: recompute20.py (md5 1c2551f3) land-rerun => RECOMPUTE-IDENTICAL
  (row-audit 20/20x168, verdicts 23/1, medians/bands match filings).
  DIV datalines md5 5d68b09c EXACT (recipe: DIV lines, numeric run order);
  per-run 9/3/12/0 x10. reconfirm arithmetic hand-verified: rel -0.319/
  -0.034 + gap-share (R20port-R19tip)/R20apple -0.122/-0.013pp. R19 refs
  from base RANKING.md (112.77/88.00/106.25 EXACT). tL5e -0.085% UNMOVED.
- pgo: cmp-pgo.txt 5 SEP all opt-faster + uplifts match; tL9d 739.64 ==
  739.64 EXACT-touch OV; mL9e overlap 114.35<114.58 tail-touch; PGO-IDENT
  12/12; build-pgo log byte-identical R19 (md5 2227c2df); oracle-now.bin
  == pinned cc1e7e4b EXACT.
- tL9 Air: ab1/ab2 cmp.txt re-read: +0.27%/+0.86% flagship OV, 4 SEP faster
  each, 0 slower each; pp +0.9pts/+0.1pp recomputed vs apple 226.86.
- staged md5s: T2 e4940491 + base 3fec8aa3 + dec db4ae6b7 EXACT; diff 66+/0-.
- -S (recipe recovered: ^ld/^st/^b./^bl): tip 2745/1186/1020/332 frame 928;
  t2ni 2745/1186/1020/335 frame 928 EXACT. file 76994/83235/77452 +
  parse 19230/22361/19238 EXACT. bl swap free-27 -> t2_free-30 only.
- PMU re-aggregated from q1 tables: split +764K/+336K/+13.7K, hemit +418K,
  probe +15.6K miss_ld — all to the digit; tip baseline tight (spreads
  <=1.8% except cycles-unread).
- bytes tiers: T2 JSONs FULL2 12784/0 + HOLD2 3008/0 + FRESH2 3008/0 +
  smoke 1232/0 + d77 57904/0 (inline-only, attribute delta, moot precedent);
  units NVME logs 1076/6/0 x2 IDENTICAL-base (cmp PASS-IDENT both modes,
  0 real FAILs); mL9 pins/nparse/shape logs match filings.
- builds/GATE: matrix port diff = EXPECT pins only; mL9/memo port diffs
  empty; merged-tree make unit x2 = 1076/6/0 + 1076/6/0 rc=0 warn 0
  (port_cli built first) + selftest OK (sabotage FAILs as expected).
  port/src+include+tests == base (land adds pins + records only).

## 3. LAND RULINGS (units count; d77 inline-only; no union; layout standing; PGO policy)

- units count: merged-tree make unit = 1076/6/0 both modes (total 1082);
  brief 1083 stale (tL9 noted). gate passes (0 FAILs, IDENTICAL-base).
- d77 inline-only accepted under R18-D24 moot-termination precedent
  (noinline delta is attribute-only; re-gate on merge if T2 ever ships).
- no union re-measure: zero ships => no union exists. layout-perturb gate
  NOT run by any lane (no ship claims; standing gate awaits future stack).
- PGO-ship policy ruling still OPEN (tL9 asked; moot R20: stack below bar
  regardless). carried to S37, not decided here.
- gap-share conv: (R20port-R19tip)/R20apple, verified x2 flagships.

## 4. COMMS GRADE: A (dispatch 120/120 + land-tail clean)

- dispatch ack-log: R20 rows 120/120 triples, ack<15s 100% (119 sub-1s);
  7 negative latencies = post-ack file-edit artifacts (true sub-1s).
  17/17 drops triaged, Q/A 2/2 FORMAL diff 0 (verified first-hand).
  Air matrix (n=70+PGO, gap 174s) + tL9 (2 prescreens, gaps ~5min) clean
  (claim-poll + idle-checks + cool-downs kept). PMU memo smoke + Q1-16row
  clean (19 runs vs granted 16, disclosed rerun). catches owned (clock
  drift corrected, 467s claim-sit fixed, 5 pre-daemon intercepts, 10
  backfills, R19-known sender gap).
- land-tail: selftest A/B/C PASS + Part-D FAIL (known watch.sh gap) +
  ANNOUNCE + hb, all sub-second triples. daemons rebooted post-wrap
  (macOS no-setsid noted).

## 5. EVIDENCE + CARRIES (S37 seed)

- tmp/r20land/: RECOMPUTE-LOG.md + recompute-land.txt (IDENTICAL) + DIV log
  + -S census + PMU re-agg + md5.txt + merged-tree units x2/selftest logs.
  land drop gates1.
- banked (NOT merged): tL9 T2 vehicle + Air kill (8b3748b19). merged:
  matrix + memo + mL9 beds + 17 drops + 2Q/2A + dispatch + this parent.
- S37: separate-TU T2 (layout-pure PGO test) + backup micros g1/radix
  (<=0.3% each, parked) + bestcall/emit/alloc micro-stack (~2-3%, needs
  2+ fresh points) + tL9d EXACT-touch watch + mL9e OV tail-touch watch +
  PGO-stack closer standing by + PGO-ship policy ruling open. next wave
  needs a FRESH mechanism (tabinit/T1 + peek + emit + SIMD + lo-skip +
  bestcall-fat ALL dead R20).

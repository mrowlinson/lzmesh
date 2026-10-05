# LANE-R27-MATRIX (Round 27: fresh R26-tip ranking + PGO reprice; SHIP-CONFIRM tL5d/tL9d + HOLD reconfirm d1/V0; mL5e flip-back SEP)

- Base: lanes/lane-4 @2b7238fd4 (R26 landed, all-HOLD zero-src-delta). rev-parse match, drift 0.
- Branch: lanes/r27-r27-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-matrix).
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (2b7238fd4, R26-land comment) + results r27matrix-* (tiers pending batch window).
  enc/dec md5 unchanged (3fec8aa3/0dae2df4). No new bins (tip == R26 bytes, holds banked unmerged).
- Tree pins R27: EXPECT_SHA 2b7238fd4e9ca04a26c6ef0a28859b83c41654ce,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 0dae2df417bd56d06dc30f94fa0ebd31.
- Jobs: air_matrix.sh submit (pid 70590) exit 0; PGO submit (pid 78709) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.01, pgo 1.23); idle-verify first-hand (load 1.42->1.12, 0 bench jobs,
  BB NOT scanning: bzserv 0.0%/Backblaze11 0.4%, disk 0.00 MB/s; early bzserv spike = push churn).
  Slot: GO GRANTED GO-r27-matrix-1 (matrix FIRST per BUS-UP order matrix->tL5d->mL9; queue empty);
  CLAIM-air-slot.md filed at GO-send, held through pulls; RELEASE + handoff pending batch-window ruling (tiers sequenced post-gate).
  BUS-UP consumed 07:15:44Z + ANNOUNCE/GO + RUN-START/STOP x2 + REPORT + drop notices + tL5d anchor handshake (m1791184893/901/950/803/785).
- Wall: matrix 618s on-box (07:19:01Z->07:29:19Z; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 78s submit->end (07:32:36Z->07:33:54Z, no
  inter-run cooldown in run_gated --ab, same as R11-R27). Matrix-end->PGO-submit
  gap 197s (>60s floor respected, dispatcher-logged).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). No local build per AIR-MAX (probe-only:
  local 27.0.1/clang 21.0.0 == Air, toolchain-local.txt; Air BUILD-MATRIX-OK rc=0/warn0 is the gate).

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R27 base, enc 3fec8aa3 + dec 0dae2df4 hold-tip); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R23-R26); pull-integrity PASS
  (pulled oracle-now.bin == pinned oracle-air.pinned; local oracle rebuild skipped per AIR-MAX, OS match 27.0.1==27.0.1).
- quiet-wait try-0 pass (1.01); rc=0 EGATED=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 10/10 runs rows=168/168 both sides; pin uniform taskpolicy-t0l0
  (load1 1.02-1.27); side order alternating 5x[port apple] + 5x[apple port];
  void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines md5 5d68b09c == R12-R27 EXACTLY (hold tip, banked unmerged).
- Recompute (tmp/matrix-r27/recompute27.py = R5/R7/R9-R26 verbatim, md5
  1c2551f3; checker pair tmp/r27scratch/r25_cmp_check.py +
  r25_uplift_exact.py, R25 copies): row-audit PASS (20/20x168); MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout). 6 ns==0 skips = zL0d floor (n=64/70).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.23); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21-R26, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform, 0
  refusals; load1 flat 1.34-1.37. Verdicts 6 SEP (6 faster, 0 slower) / 18 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  worktree pgo-shim, rm'd after).
- HEADLINE: R26 5 SEP + mL5e = 6 SEP. uplifts: tL1e +10.2 / tL5e +4.8
  / tL9e +3.8 / tL5d +9.2 / tL9d +7.7 / mL5e +5.4.
  0 slower = 18th straight 0-slower round.
- mL5e SEP +5.4 FLIP-BACK (R25 SEP +5.4 -> R26 OV +5.1 -> R27 SEP +5.4; opt lo 143.51 > base hi 142.05, gap 1.46).
  tripwire (Q1 PRELIM + t3watch1, Q1-FORMAL extended i-iv): (i) drop-1 SEP +5.4 agrees = SIGNAL, TRIPPED -> review;
  (ii) run5 recurs low (144.01 vs pack 148.1-149.2, min 126.65) as DRAG not driver (SEP holds with run5 in; ex-run5 cleaner); run7 CLEAN (148.63);
  single-index 2x = FLAG (T3 promotion needs SEP-slower: absent); (iii) >=2-run tail: NO (run5 only); (iv) no slower.
  VERDICT SEP +5.4 STANDS (pack-driven 9/10, rep-1-robust), disclosed + T3 carried (3rd recurrence = pattern). Q2 concurrence + Q1-FORMAL-notation pending (Q2 PRELIM due ~07:51Z); call ships unless overruled.
- tL5d SEP +9.2 (was +7.9; base 827.81, opt 904.16). tL9d SEP +7.7 (was +8.2; base 827.81, opt 891.27).
- mL9e OV +3.8 (was +3.9 OV). mL1e OV +4.5 suspect-opt:run2 (was +4.6 OV suspect run1). tL1d OV +4.5 (was +4.5).
  mL9d OV +7.7 (was +7.0). mL5d OV +10.0 (was +9.3). mL1d OV +6.0 (was +4.0). L0 PGO ~0 15th round (tL0e -1.4 /
  mL0e -2.8 OV). zL0d n=64/66 floor; zeros encs +0.0 OV.

## R26-SHIP-CONFIRM (tL5d + tL9d) + R26-HOLD reconfirm (d1 + V0-warmed)

SHIP-CONFIRM = R27 arm median inside prior band (tL5d: PGO-stack arm vs R24 gate bnew band, same artifact class pure-T0-PGO; tL9d: tip code leg vs R26 tip band, code in tip).
HOLD-reconfirm = R27 tip-port median inside R26 tip-port band + banked stack still above tip band.

- text L5 dec (SHIP flagship, R24 +8.2): PGO arm 904.16 (841.75-925.93) vs gate 896.06
  (842.89-924.56). median INSIDE, rel +0.9%, gap-share +0.5pp (R27 apple 1515.15). CONFIRMED.
- text L9 dec (SHIP flagship, R23 +23.8 code): tip 827.81 (801.28-836.12) vs R26 tip 825.08
  (803.86-836.12). rel +0.3%, gap-share +0.2pp, median inside, bands overlap. CONFIRMED (UNMOVED).
- d1 HOLD: tip 827.81 (801.28-833.33) vs R26 827.81 (798.72-833.33). rel +0.0%, gap-share +0.0pp, median EXACT.
  banked d1 code 868.06 (836.12-874.13, +4.9 SEP n=35 G1) still above tip band (868.06 > 833.33) + B1B2a 925.93 above:
  HOLD stands, code unmerged.
- mixed L9 enc (V0-warmed HOLD flagship): R27 112.31 (107.09-113.96) vs R26 tip 112.56
  (107.30-114.06). rel -0.2%, gap-share -0.1pp, median inside, bands overlap.
  RECONFIRM. banked V0-warmed 119.39 (117.48-120.33, +4.7 SEP n=35) above
  tip band: HOLD stands. Gap -62.2->-62.2 (#1->#1).
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED; mL5e +0.2% UNMOVED;
  tL5d +0.0% UNMOVED; mL5d +0.0% UNMOVED. HELD, 9th round.
- tip stability: 24/24 UNMOVED (all rels within -1.0%/+0.6% except zeros-L1-enc
  +5.0% median-quantization (band identical, inside+overlap); medians inside, bands overlap).

## Delta vs R26 (full table RANKING.md)

- Top-6 enc rank order IDENTICAL: mL9e -62.2 (#1, -0.2) / tL9e -61.3 (#2, +0.0) /
  mL5e -60.1 (#3, -0.2) / mL1e -59.4 (#4, +0.1) / tL1e -57.7 (#5, +0.0) /
  tL5e -57.0 (#6, -0.1).
- NOISE (disclosed, port UNMOVED): zeros-L9-enc +7.2pp (apple 939.90->919.12,
  port identical 2976.19, Apple-side mirror of R26 -12.0pp); zeros-L1-enc +2.9pp
  (port median quantized 2976.19->3125.00, band identical); zeros-L0-enc +1.2pp
  (apple 2016.13->1984.63); tL0d +1.1pp (apple+port drift, both in-band); else <=0.3pp.
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=64/70; R26 n=63/70), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R26: SEP count 5 -> 6 (mL5e flip-back SEP +5.4, tripwire-reviewed), 0 slower (18th straight).
  L0 PGO ~0 15th round.

## Drop-1 secondaries (R23-onward standard: std primary + drop-1 secondary)

- PGO drop-1: 7 SEP / 17 OV (std 6 + mL1e +4.2). mL5e drop-1 SEP +5.4 (agrees std flip = tripwire i).
  tL0e drop-1 -1.3 OV (R26 SEP-slower limitation NOT reproduced; std primary clean both waves).
- Matrix drop-1 uniformity: 0 flips (23/1 both ways, same zL0d floor n=54/60).
- Plateau re-derived per tip (standing): mL9e opt rep-ramp 113.84 117.21 117.87
  115.05 117.76 118.88 119.16, top-2 avg 119.02 (~119.0; R26 119.31, R25 119.53). base tops
  ~114. mechanism intact on R27 tip.

## Bytes gates (PENDING batch window; gate arm 0 NEW + forensics arm pre-existing tip DIVs)

Gate semantics (R23 RESOLVED): gate = BASE-vs-TREE (tip CLI vs tip CLI here,
tree==tip), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (enc unchanged).

- STATUS: tiers sequenced post-gate-serial per batch-window request (deterministic,
  CPU-heavy d77; concurrent-capped rejected to protect tL5d/mL9 ship timing).
  port/results/r27matrix-{hold,fresh,full,d77} + vsoracle land in final commit.
  units canonical 1083-anywhere/1076-linestart BOTH modes TRUE-scalar + smoke 1232/0 x2 same window.
- (section finalized at land commit; in-matrix bytes already green: IDENT=9 DIV=3
  md5 5d68b09c == R12-R27, PGO-IDENT 12/12.)

## Comms + evidence

- Sent: ANNOUNCE+GO (m1791184554) + RUN-START/STOP x2 (m1791184747, m1791185563) + REPORT +
  batch-window request (m1791185796) + 2 drop notices (tL5d anchors m1791184901/785, memo FORMAL-trigger m1791185786).
  Received: BUS-UP 07:15:44Z + GO GRANTED GO-r27-matrix-1 + tL5d L0-request m1791184893 + tL5d ACKs x2 +
  NOTE-r27-matrix-t3watch1 + FORMAL-IN matrix-1.
  Q/A 2 filed (Q1 PRELIM+FORMAL consumed, Q2 PRELIM due ~07:51Z; both cited). Drops 2/2 (matrix-1 + matrix-2-pgo),
  mailbox + branch.
- Footgun owned x1: waitmsg head-truncate on NOTE-t3watch1 delivery (same class as R26 matrix truncation);
  no data lost (drop carried content); drains print full ever since. /tmp probe-file footgun x1 (rm'd same run).
- Evidence on branch: tmp/matrix-r27/{RANKING.md, RANKING-mechanical.txt, recompute27.py,
  recompute-out.txt, recompute-pgo-out.txt, cmp-matrix-drop1.txt, cmp-pgo-drop1.txt,
  toolchain-local.txt, ev/ (job+build logs + cmp + oracle-now.bin + matrix/ incl raw/), pgo/{SUBMIT-CMD.txt,
  ev/ (job+build logs + cmp + pgobytes27.txt + gated-pgoab/)}} +
  tmp/r27scratch/{r25_cmp_check.py, r25_uplift_exact.py, gen_ranking.py, gen_ranking27.py, merge_shards.py,
  recompute26-out.txt} +
  tmp/hints/drops/DROP-r27-r27-matrix-{1-matrix,2-pgo}.md + port/results/r27matrix-*/ (tiers pending) + this LANE.
- pp conventions (R27 apple anchors): mL9e 296.91 / tL9e 226.76 / mL1e 461.25 /
  mL5e 352.61 / tL5d 1515.15 / tL9d 1543.21 / tL0d 2136.75 / mL0d 2314.81. SHIP-CONFIRM tL5d: rel +0.9% + gap-share +0.5pp.
  SHIP-CONFIRM tL9d: rel +0.3% + gap-share +0.2pp.
  HOLD d1: rel +0.0% + gap-share +0.0pp (median EXACT). HOLD V0: rel -0.2% + gap-share -0.1pp.
- Consumes: LANE-R26-MATRIX + LANE-R26-LAND + RANKING-R26 + DROP-r26-matrix-{1,2}
  + r26-tL5d cmp-code.txt (d1 868.06 band) + DROP-r26-tL5d-verdict1 + LANE-R26-ML9 (V0 119.39 band)
  + RULING-PGO-SHIP + RULING-L0-DROP1-ENCODE + ANSWER-r27-r27-matrix-1-PRELIM/FORMAL
  + DROP-r27-mL9-t3watch1 (run5+run7 method; run7 clean here) + DROP-r27-tL5d-prereg2 (falsifier compat)
  + tL5d anchor handshake (m1791184893 etc.) + BUS-UP/GO-r27-matrix-1/FORMAL-IN.
  Scanned hunter-domain N/A: memo-duall01 + memo-p2kill1 + memo-j4tail1 + flex2-e1jsplit1 + ANSWER-r27-mL9/tL5d/flex2 (nothing owed to matrix).

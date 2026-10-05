# LANE-R26-MATRIX (Round 26: fresh hold-tip ranking + PGO reprice; SHIP-CONFIRM tL5d EXACT + tL9d + HOLD reconfirm B1B2a/V0)

- Base: lanes/lane-4 @3acc740e6 (R25 landed, all-HOLD zero-src-delta). rev-parse match, drift 0.
- Branch: lanes/r26-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r26-matrix).
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (3acc740e6, R25-land comment) + results r26matrix-*.
  enc/dec md5 unchanged (3fec8aa3/0dae2df4). No new bins (tip == R25 bytes, holds banked unmerged).
- Tree pins R26: EXPECT_SHA 3acc740e69e1d110962bbe4d6d2983c265e42fcd,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 0dae2df417bd56d06dc30f94fa0ebd31.
- Jobs: air_matrix.sh submit (pid 50999) exit 0; PGO submit (pid 59627) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.18, pgo 1.04); post-rm calm 1.24, 0 bench jobs in ps.
  Slot: GO->CONFIRM m1791158274 (dispatcher idle first-hand 1.15/0 jobs, queue EMPTY);
  claim filed at GO, held through all pulls; released after remote rm (RUN-STOP x2 +
  RUN-START x2 + REPORT + RELEASE m1791167031; mL9 B-pre queued 2nd behind, GO'd).
  BUS-UP consumed (resent after my truncation footgun, owned) + ANNOUNCE + GO +
  resend-req x2 (both my drain footguns, owned) + ping replies x2 + 2 drop notices x2.
  Air FREE on release.
- Wall: matrix 618s on-box (23:58:26Z->00:08:44Z; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 79s submit->end (02:12:52Z->02:14:11Z, no
  inter-run cooldown in run_gated --ab, same as R11-R26). Matrix-end->PGO-submit
  gap ~2h (>60s floor respected, dispatcher-logged PASS).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). Local smoke (build-only, rc=0 warn 0,
  build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R26 base, enc 3fec8aa3 + dec 0dae2df4 hold-tip); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0 (build-local.log);
  BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R23-R25); local recheck PASS two
  ways (local oracle run 1e627ce5 AND pulled oracle-now.bin == pinned cc1e7e4b
  AND local run == pinned cc1e7e4b; local 27.0.1/clang 21 == Air).
- quiet-wait try-0 pass (1.18); rc=0 EGATED=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 10/10 runs rows=168/168 both sides; pin uniform taskpolicy-t0l0
  (load1 1.11-1.38); side order alternating 5x[port apple] + 5x[apple port];
  void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; IDENT rows 90 (9/run x10, local
  audit; in-script "want 120" counts 12 cells x10 = stale when DIVs present, same
  as R25); DIV datalines md5 5d68b09c == R12-R25 EXACTLY (hold tip, banked unmerged).
- On-box bytes-summary IDENT line missing again (BSD `paste -sd+` usage error,
  same cosmetic as R10-R25; local audit above authoritative).
- Recompute (tmp/matrix-r26/recompute26.py = R5/R7/R9-R25 verbatim, md5
  1c2551f3; checker pair tmp/r26scratch/r25_cmp_check.py +
  r25_uplift_exact.py, R25 copies md5 f02f4474/4ac4d6c9): row-audit 20/20x168 PASS; MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).
- 2nd method (flex7 recompute26x.py, fresh code, expectations-adapted copy +
  mapping in tmp/r26scratch/): 7x EXACT-24/24 (matrix std/drop1 vs recompute-out
  + cmp, ranking order, PGO std/drop1 vs recompute-pgo-out + cmp) + row-audits
  20/20x168 x2 + SHIP-CONFIRM/HOLD checks OK + banked-above-band True x2 +
  stability inside+overlap 24/24. RESULT ALL-OK. Note: flex7 full-precision
  SHIP-CONFIRM rel/pp = -0.0/-0.0 (median 896.057348 vs 896.06); RANKING quotes
  +0.0/+0.0 under the R25 rounded-median convention ((896.06-896.06)/896.06);
  both are 0.0, median EXACT at 2dp.

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.04); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21-R25, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform, 0
  refusals; load1 flat 1.30-1.59. Verdicts 5 SEP (5 faster, 0 slower) / 19 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  waves/r26-matrix/pgo-shim, rm'd after).
- HEADLINE: R25 6 SEP - mL5e = 5 SEP. uplifts: tL1e +10.2 / tL5e +4.7
  / tL9e +4.1 / tL5d +7.9 / tL9d +8.2.
  0 slower = 17th straight 0-slower round.
- mL5e SEP->OV +5.1 (was +5.4 SEP): opt lo 141.31 < base hi 142.21,
  overlap 0.90, suspect-opt:run5 (dropping opt run5 separates; single-run low
  tail). noise mirror of mL9e R24->R25 flip. verdict OV stands on primary.
- tL5d SEP +7.9 (was +8.4; base 830.56, opt 896.06). tL9d SEP +8.2 (was +8.4;
  base 825.08, opt 892.86).
- mL9e OV +3.9 (was +4.2 OV). mL1e OV +4.6 suspect-opt:run1 (was +4.3 OV). tL1d OV +4.5 (was +4.7).
  mL9d OV +7.0 (was +7.7). mL5d OV +9.3 (was +8.6, wide-band settle). L0 PGO ~0 14th round (tL0e -1.3 /
  mL0e -2.5 OV). zL0d n=63/68 floor; zeros encs +0.0 OV (R25 zL9e +2.5 std-rig hop gone).

## R25-SHIP-CONFIRM (tL5d + tL9d) + R25-HOLD reconfirm (B1B2a + V0-warmed)

SHIP-CONFIRM = R26 arm median inside prior band (tL5d: PGO-stack arm vs R24 gate bnew band, same artifact class pure-T0-PGO; tL9d: tip code leg vs R25 tip band, code in tip).
HOLD-reconfirm = R26 tip-port median inside R25 tip-port band + banked stack still above tip band.

- text L5 dec (SHIP flagship, R24 +8.2): PGO arm 896.06 (841.75-922.85) vs gate 896.06
  (842.89-924.56). median EXACT, inside. rel +0.0%, gap-share +0.0pp. CONFIRMED.
- text L9 dec (SHIP flagship, R23 +23.8 code): tip 825.08 (803.86-836.12) vs R25 tip 818.33
  (778.33-836.12). rel +0.8%, gap-share +0.4pp, median inside, bands overlap. CONFIRMED (UNMOVED).
- B1B2a HOLD: tip 827.81 (798.72-833.33) vs R25 tip 825.08 (798.72-833.33). rel +0.3%, gap-share +0.2pp, UNMOVED.
  banked stack 925.93 (862.07-950.57, +3.3 OV n=35) still above tip band (925.93 > 833.33): HOLD stands, code unmerged.
- mixed L9 enc (V0-warmed HOLD flagship): R26 112.56 (107.30-114.06) vs R25 tip 112.01
  (107.28-113.96). rel +0.5%, gap-share +0.2pp, median inside, bands overlap.
  RECONFIRM. banked V0-warmed 119.39 (117.48-120.33, +4.7 SEP n=35) above
  tip band: HOLD stands. Gap -62.3->-62.0 (#1->#1).
- L5-neutrality (load-bearing): tL5e +0.2% UNMOVED; mL5e -0.1% UNMOVED;
  tL5d +0.3% UNMOVED; mL5d +1.3% UNMOVED; PGO tL5e SEP +4.7 / mL5e OV +5.1 (flip, no regression)
  / tL5d SEP +7.9 / mL5d OV +9.3 (no PGO regression). HELD, 8th round.
- tip stability: 24/24 UNMOVED (all rels within -0.6%/+1.3%, medians inside,
  bands overlap).

## Delta vs R25 (full table RANKING.md)

- Top-6 enc rank order IDENTICAL: mL9e -62.0 (#1, +0.3) / tL9e -61.3 (#2, -0.1) /
  mL5e -59.9 (#3, -0.2) / mL1e -59.5 (#4, -0.2) / tL1e -57.7 (#5, -0.1) /
  tL5e -56.9 (#6, +0.1).
- NOISE (disclosed, all Apple-side, port UNMOVED): zeros-L9-enc -12.0pp (apple 905.80->939.90,
  port identical 2976.19, amplified by port-faster convention); zeros-L5-enc -2.3pp (apple median
  quantized 5008.01->5208.33, port identical); else <=0.9pp.
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=63/70; R25 n=64/70), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R25: SEP count 6 -> 5 (mL5e out on 0.90 run5-tail overlap), 0 slower (17th straight).
  L0 PGO ~0 14th round.

## Drop-1 secondaries (R23-onward standard: std primary + drop-1 secondary)

- PGO drop-1: 8 SEP / 16 OV (std 5 + tL1d +4.5 + mL1e +4.5 + tL0e -1.2 SEP-slower).
  tL0e slower = PGO-inherited L0 lean (enc identical both arms) => flagged limitation
  per RULING-L0-DROP1-ENCODE rule 1, NOT veto (std primary clean).
- Matrix drop-1 uniformity: 0 flips (23/1 both ways, same zL0d floor n=53/60).
- Plateau re-derived per tip (standing): mL9e opt rep-ramp 114.16 117.59 118.20
  115.15 118.26 119.11 119.50, top-2 avg 119.31 (~119.3; R25 119.53). base tops
  ~114. mechanism intact on R26 tip.

## Bytes gates (gate arm 0 NEW + forensics arm documents pre-existing tip DIVs)

Gate semantics (R23 RESOLVED): gate = BASE-vs-TREE (tip CLI vs tip CLI here,
tree==tip), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (enc unchanged).

- Gate arm (tip-vs-tip; tree==tip): HOLD 3008/0 + FRESH 3008/0 + FULL 12784/0 (4-seed-shard exact-merge)
  + d77 57904/0 (6-seed-shard exact-merge), ALL PASS. 0 NEW. Filed canonical r26matrix-{hold,fresh,
  full,d77} (empty findings).
- Forensics arm (oracle-vs-tip, pre-existing DIV baseline): FULL 12784/0;
  HOLD 3008/3 (ENC_DIFF x3, byte-IDENTICAL findings to R25, md5 28e88582);
  FRESH 3008/8 (all ENC_DIFF, byte-IDENTICAL findings to R25, md5 c67cba34);
  d77 57904/90 (all ENC_DIFF, byte-IDENTICAL findings to R25 SAME 90).
  Filed as r26matrix-*-vsoracle.
- d77/FULL method note: all tiers sharded by seed (FULL 4 shards 5/4/4/4, d77 6 shards
  13x5+12, gate + forensics each), exact-merged (cells/buckets summed, findings
  concatenated shard-order, vectors union, seconds=max shard, verdict recomputed;
  merge_shards.py committed in tmp/r26scratch/). Deterministic per-seed corpus =>
  merge exact; forensics byte-identical to R25 single-run-equivalent proves it.
  Local box shared (load 120-190, siblings' tiers concurrent): shards starved but
  exact (d77-g0 3848s wall under contention).
- units x2: default 1076P/6XFAIL/6XPASS/0F/0S + scalar 1076/6/6/0/0, rc0 x2
  (port_cli built BEFORE make unit per standing note; TRUE-scalar 52 cc-lines
  with -DLZMESH_SCALAR=1 after clean rebuild, bins differ 525d6c8a/fe219dcd,
  streams byte-identical 823aa981).
- smoke x2 (vs oracle): 1232/0 PASS default (122.7s) + 1232/0 PASS scalar (132.9s).
- -S: enc.o __text 234360 / insn 58590 / bl 1022 (== R23-R25);
  u37_parse 14572 / u37_build 2627 (== R24-R25, enc.o). dec.o: __text 21928 /
  insn 5482 / bl 40 (== tL9d/tL5d record). Recipe: size -m
  (section __TEXT __text) + otool -tv insn-line count (^[0-9a-f]+ TAB) +
  bl count + per-fn insn spans. (First count returned 0: space-vs-tab pattern
  footgun, caught + fixed first-hand.) Layout-perturb gate: N/A (no ship claim).

## Comms + evidence

- Sent: ANNOUNCE + GO + resend-req x2 (both my drain footguns: head-truncate +
  /dev/null redirect, owned; drains print ever since) + RUN-START/STOP x2 +
  REPORT + RELEASE + 2 drop notices x2 (dispatch + memo) + ping replies x2.
  Received: CONFIRM m1791158274 (claim verified, idle 1.15, queue empty) + BUS-UP
  m1791158080 resend + status ping + NUDGE + ping-2 + PGO green-light m1791166262
  (same CONFIRM scope) + flex7 recomp2 notice + flex8 pgohold1 notice.
  Q/A 0/0 mine (no cell given up, none owed). Drops 2/2 (matrix-1 + matrix-2-pgo),
  mailbox + branch.
- Worktree footgun owned: duplicate `worktree add` raced orchestrator setup ->
  emptied index + 124596 missing files + stale lock; repaired first-hand
  (lock rm after holder-dead verify, index reset, checkout restore, status 0,
  pins verified). Siblings unaffected (147440 all).
- Local fan-out lesson: 26 parallel calls serialized under 300s yields (~2h wall);
  own it in scheduling (yield small, chain deliberately).
- Evidence on branch: tmp/matrix-r26/{RANKING.md, recompute26.py,
  recompute-out.txt, recompute-pgo-out.txt, cmp-matrix-drop1.txt, cmp-pgo-drop1.txt,
  build-local.log, oracle-local.bin, logs/ (unit x2 + build logs x3), ev/ (pulled matrix-ev minus oracle_probe bin),
  pgo/{SUBMIT-CMD.txt, ev/ (minus n.bin/g.bin)}} +
  tmp/r26scratch/{r25_cmp_check.py, r25_uplift_exact.py, gen_ranking.py, merge_shards.py} +
  tmp/hints/drops/DROP-r26-matrix-{1-matrix,2-pgo}.md + port/results/r26matrix-*/ + this LANE.
- pp conventions (R26 apple anchors): mL9e 296.21 / tL9e 226.86 / mL1e 461.25 /
  mL5e 350.14 / tL5d 1524.39 / tL9d 1543.21. SHIP-CONFIRM tL5d: rel +0.0% + gap-share +0.0pp.
  SHIP-CONFIRM tL9d: rel +0.8% + gap-share +0.4pp.
  HOLD B1B2a: rel +0.3% + gap-share +0.2pp. HOLD V0: rel +0.5% + gap-share +0.2pp.
- Consumes: LANE-R25-MATRIX + LANE-R25-LAND + RANKING-R25 + DROP-r25-matrix-{1,2}
  + LANE-R25-TL5D (B1B2a stack 925.93 (862.07-950.57) + verdict1) + DROP-r25-tL5d-verdict1
  + LANE-R25-ML9 (B1reg 119.39 (117.48-120.33)) + DROP-r25-mL9-b1reg + RULING-PGO-SHIP +
  RULING-L0-DROP1-ENCODE + R26 drops (memo tipfrozen1/h3probe1/runscan-erratum1 read;
  flex7 recomp2 consumed for layout; flex8 pgohold1 concurred 28e88582/c67cba34;
  flex5/9/10 + mL9 scanbed/h3bed scanned hunter-domain N/A) + ANSWER-r26-mL9-1 PRELIM/FORMAL/ADD1
  scanned (hunter-domain, nothing owed to matrix).

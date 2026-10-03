# LANE-R18-MATRIX (Round 18: fresh tip ranking + PGO re-measure; R17-SHIP CONFIRM 1/1 + HOLD 1/1 + UNMOVED 22/22)

- Base: lanes/lane-4 @0001e940f (R17 landed, D20 tL9e ship in tip). rev-parse match, drift 0.
- Branch: lanes/r18-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r18-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA pin ONLY (0001e940f, enc c9f8cefd, comment). enc/dec md5
  unchanged (c9f8cefd/db4ae6b7). No new bins (tip == R17 bytes, D20 in tip).
- Tree pins R18: EXPECT_SHA 0001e940feb6bc26c0adb4b204b948a65730fd5c,
  enc md5 c9f8cefde49cb15ecce2d28b1904a5ca, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 62277) exit 0; PGO submit (pid
  70537) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.39/1.20; matrix TSV-header load
  range 1.05-3.46 (run7 spike, run7/8 medians normal both sides,
  interleave immunizes; wide-band lows are run4/5 low-load rep
  noise, both sides dip together), pgo flat 1.45; post-rm 1.35
  calm with no foreign compute (no bench/air jobs in ps).
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r18-
  matrix.md + tmp/air-slot-r18-matrix.md FIRST (idle
  verified 0.99/1.34, no jobs), dispatcher CONFIRM m1791029239
  (holder matrix, lat 0.0s), held through all pulls, released after remote rm +
  commit. BUS-UP read+acked (m1791029138, lat 22.5s).
  Self-tag lesson: 2 copies to dispatcher/r18-dispatch bounced
  home via [r18-matrix] subject tag (tag wins over lane); resent
  tagged [r18-dispatch], landed. SLOT-OK x2, loads disclosed.
- Wall: matrix 618s (12:07:25Z->12:17:43Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (12:21:12Z->12:22:30Z, no inter-run cooldown in run_gated
  --ab, same as R11-R17). Matrix-end->PGO-start gap 209s (>60s cool-down rule).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R18 base, enc c9f8cefd D20);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == local); local
  recheck PASS two ways (local oracle run == pinned cc1e7e4b AND
  pulled oracle-now.bin == pinned cc1e7e4b == R5/R7/R9-R17).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R17 EXACTLY (D20 byte-identical ship).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R17; local audit
  above authoritative).
- Recompute (tmp/matrix-r18/recompute18.py = R5/R7/R9-R17
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r18_cmp_check.py + r18_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.20); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R17, same
  as R4/R7/R9-R17); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat 1.45. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r18-matrix/pgo-shim, rm'd after).
- HEADLINE: same 6 SEP cells as R17, zero flips (9th straight
  0-slower round), uplifts repriced noise only (no ship):
  tL1e +7.5->+7.1 / tL5e +2.6->+2.4 / tL9e +2.8->+3.0 (base now
  87.54 D20) / mL1e +8.6->+8.9 / mL5e +6.5->+5.8 / mL9e +4.9->+4.8
  (all within +/-0.4 except mL5e -0.7, noise-class).
  L0 PGO ~0 again (tL0e -1.0 / mL0e -3.8 OV; static diet only, 6th
  round). tL9d sliver persists OV (+4.9 -> +5.5, bands overlap
  737.25<739.64, no exact touch; watch R19). tL5d OV
  (+6.2 -> +5.9). mL9d OV (+1.1 -> +6.0, wide bands).
  Zeros L0d n=68/67 (ns==0 drops both sides, same floor cell OV).

## R17-SHIP CONFIRM 1/1 + HOLD 1/1 + UNMOVED 22/22

R17 shipped D20 (tL9e +6.0 SEP gate 87.47); mL9 HOLD (union 0e5d9667 unmerged).
CONFIRM = R18 tip-port median inside D20 ab1 bnew band. UNCHANGED/UNMOVED =
band overlap (HOLD cells are untouched paths; median-inside alongside).

- text L9 enc (SHIP): R18 87.08 (83.67-87.66) vs D20 bnew
  87.47 (86.67-87.69). rel -0.4%, gap-share +2.1pp, median inside.
  CONFIRM. Gap -63.6->-61.5 (#2->#4, ship repriced in matrix).
- mixed L9 enc (HOLD): R18 106.66 (95.85-108.61) vs R17 tip
  105.09 (100.32-106.03). rel +1.5%, overlap, median OUTSIDE
  (above). UNCHANGED. Level sits inside D20 bnew band
  105.29-108.70 too = ship's +2.3 OV mL9e nudge (helper is
  shared-path), not drift. Wide low end = run4/5 rep noise.
- Std: 22/22 UNMOVED. Loudest rels: zeros-L5-enc -4.8%
  (quantized 3125->2976 median hop back, bands overlap) /
  mixed-L5-dec -3.3% / text-L0-enc -2.5% (wide-band noise,
  overlap). Rest within -1.8%/+0.0%.
  n=70-vs-n=70 cross-run agreement = tip stable, no drift.

## Delta vs R17 (full table RANKING.md)

- Top-5 reshuffled by ship: mL9e -64.6->-63.4 (#1->#1, +1.2,
  port +1.5% + apple drift) / mL1e -62.3->-62.3 (#4->#2, +0.0
  tie-break) / mL5e -62.3->-61.9 (#3->#3, +0.4) / tL9e -63.6->-61.5
  (#2->#4, +2.1 SHIP) / tL1e -57.2->-57.2 (#5->#5, +0.0).
  tL5e -56.7->-56.7 (#6->#6, +0.0).
- SHIP move: tL9e +2.1pp (D20 in tip, CONFIRMed). mL9e +1.2pp
  (ship nudge + apple drift, disclosed above).
- NOISE (same classes as R17, disclosed): text-L0-enc -5.0pp
  (wide bands both sides; port 482.63->470.37, apple 957.90
  ->1035.20 drift); text-L0-dec -5.1pp (apple 2201.92->2369.72
  drift, wide bands 1982-2475); zeros-L9-enc +9.6pp (apple
  932.84->905.80 drift, tiny-denominator leverage); zeros-L5-enc
  -2.9pp (port median hop 3125->2976, quantized); mixed-L5-dec
  -1.2pp (wide-band noise).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=63/70, same floor cell), same
  19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R17: SEP count 6 -> 6, same cells, 0 slower (9th
  straight round). All uplifts within -0.7/+0.3 (noise). tL9d sliver
  persists OV without exact touch; L0 PGO ~0 6th round.

## Reading (R18 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (106.66/111.84,
  -63.4) / mixed L1 enc (173.13/181.54, -62.3) / mixed L5 enc
  (132.14/138.56, -61.9) / text L9 enc (87.08/91.31, -61.5) /
  text L1 enc (139.04/145.79, -57.2).
  Decode frontier = mixed L1 (-56.0, #7). Enc still owns the
  deficit list (8th round).
- Real enc (text/mixed L9/L5/L1): port 87-173 vs Apple
  226-459 (-57% to -63%, SEPARATED). L0s: mixed
  398 vs 862 (-53.8%), text 470 vs 1035 (-54.6%, noisy).
  Decode residual std: text -47/-53%, mixed -46/-56%.
- PGO: enc gains stable on D20 tip (tL1e +7.1 / tL5e +2.4 /
  tL9e +3.0 / mL1e +8.9 / mL5e +5.8 / mL9e +4.8 SEP).
  PGO-stack (+8.9 mL1e) still a closer. mL0e PGO -3.8 OV
  (no L0 PGO headroom at all, confirmed 6th round).

## Evidence

- tmp/matrix-r18/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r18/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes18.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r18/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r18/recompute18.py (= R5/R7/R9-R17
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r18_ranking.py, parsed
  not transcribed; rank order = recompute native; R17 refs
  parsed from R17 RANKING.md + recompute-out; ship ref parsed
  from filed D20 cmp.txt; PGO uplift strings from filed
  cmp-pgo.txt; CONFIRM arithmetic hand-verified: rel -0.4%
  + gap-share +2.1pp).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R17 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r18scratch/, committed
  scratch, repo-tmp per scratch rule) + r18_ranking.py
  (section-set adapted: SHIP-CONFIRM + HOLD + 22-UNMOVED) +
  ranking self-test log (self-test vs R17 data: table-1 24/24
  + PGO block 24/24 byte-identical pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: BUS-UP read+acked (m1791029138, lat 22.5s; serial
  matrix per CONFIRM m1791029239); consumed
  DROP-r18-tL9-shape1 + DROP-r18-memo-census1/2 (D20-tip context).
  Wrote drops DROP-r18-matrix-1-matrix.md + DROP-r18-matrix-2-pgo.md
  (main tmp/hints/drops/) + bus msgs (announce, claim, hold,
  RELEASE) + heartbeats. Inbox drained every turn (exit 2 = empty).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R17-SHIP CONFIRM 1/1 + HOLD 1/1 + UNMOVED 22/22)

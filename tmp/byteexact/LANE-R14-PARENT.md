# LANE-R14-PARENT (land: 0 SHIPs + 2 HOLDs + ranking + bus; verdicts first-hand)

branch: lanes/r14-land | base: lanes/lane-4 @2c00ece7c | style: caveman. numbers-first.
grade: A (all filings verified first-hand incl TSV medians + DIV md5 + TRUE-scalar re-runs; 0 voids; comms 100% bar PASS).
ships: none. holds: tl1stack H5+g1 (+4.7 SEP below bar, banked) + mL9 runscan-v2 (+3.6 OV below bar, banked).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD tl1stack (lanes/r14-tl1stack @32664adb1, NOT merged): H5 J4-L1spec
  rebase + g1-hist-4lane (gate 1024), enc e4cc8936 (+56/-10 enc.c only).
  Air n=35 ab1: 3 SEP all opt-faster / 21 OV / 0 slower: tL1e +4.7%
  (128.80->134.92, 34/35 reps, 5/5 runs) / tL5e +2.0% / tL9e +1.1%.
  gap-pp tL1e -60.4->-58.5 (+1.9pp vs R14 apple 325.10). green below bar
  (H5 +3.5-HOLD + l1cont2 +3.8-HOLD precedent). span_hide KILLED pre-Air
  (whole-file asm IDENTICAL, clang VRP folds it); dbits-4acc closer ab2
  FAILED (+3.5% OV, disturbed box) and reverted (patch banked). bytes green
  incl 57904-direct NEW=0 both binaries. banked verbatim for R15.
  PGO-stack +12.0 SEP tL1e (matrix-2) stands as the +5+ closer (build-only).
- HOLD mL9 (lanes/r14-mL9 @87704abdf, NOT merged): runscan-fuse v2
  (1 shared verbatim runscan pointer-shared into u29/u30/u32 layouts),
  enc 3fcff538 (+94/-30 enc.c only). Air n=35 ab1: 3 SEP all opt-faster /
  21 OV / 0 slower: mL9e +3.6% OV flagship (105.22->108.98) / mL5e +4.6%
  SEP best / tL9e +1.4 / tL5e +1.4 SEP. gap-pp mL9e -64.8->-63.3 (+1.5pp),
  mL5e -62.5->-60.5 (+2.0pp). green below bar. v1 memcpy PMU-killed
  (miss_st +3.3); v2 A/B ld -3.3 / st -1.7 / br -9.4 == 2 removed scans.
  bytes green incl 57904-direct NEW=0. banked verbatim for R15.
- RANKED matrix (lanes/r14-matrix @da642266d, merged pins-only +
  evidence): fresh n=70, 23 SEP/1 OV. top-5 UNCHANGED: mL9e -64.8 /
  tL9e -64.7 / mL5e -62.5 / mL1e -62.1 / tL1e -60.4. R13-CONFIRM 3/3
  (within 0.8pp), HOLD 2/2 UNCHANGED, UNMOVED 19/19. PGO 6 SEP/18 OV,
  0 slower (5th straight 0-slower round): holds tL1e +12.0 / tL5e +4.5 /
  tL9e +5.8 / mL1e +6.7 / mL5e +6.8 / mL9e +5.1; tL9d OV +5.9 sliver
  persists (watch); L0 PGO ~0 2nd round.
- MEMO (lanes/r14-memo @9bdf02e9c, merged beds+answer, 0 port diff):
  Q-r14-mL9-1 -> PRELIM Q+12 (peek-win 16.8% both corpora, NO clean cut,
  F4-analog DEAD, r0-micro +0.03); span KILL (asm-identical, urgent,
  verified+dropped pre-Air); stack ceiling +4.3-4.8 (HIT by +4.7);
  H5 = fetch diet (br-slope RETIRED for loop-size cuts); m1-ambiguity
  CLOSED. 3 drops.
- DISPATCH (865883212 on lanes/r13-dispatch, merged log): 45/45 routed,
  100% sub-1s (cold-start fix VERIFIED). bus already on lane-4 (sec5).

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- tl1stack cmps: read ab1 + ab2 full 24 lines each. ab1: 3 SEP opt-faster
  (tL1e +4.7 / tL5e +2.0 / tL9e +1.1), 21 OV, verdict 3/21. ab2: 0/24,
  tL1e +3.5 OV. grep SEPARATED(base faster) = 0 x2. GATE 12/12 both,
  load1 flat, rows 168. base 128.80 in-band vs matrix tip 128.70.
  rel +4.75 + gap -58.50 recomputed (apple 325.10).
- mL9 cmp: read full 24 lines. 3 SEP opt-faster (mL5e +4.6 / tL9e +1.4 /
  tL5e +1.4), 21 OV, flagship mL9e +3.6 OV. 0 slower. remote==local md5
  6c8fddff (CMP-EXACT). bases in-band (mL9e 105.22 vs 104.43; tL9e EXACT).
  rel +3.57 + gap -63.30 recomputed (apple 296.91).
- matrix: recomputed 3/24 medians from 20 raw TSVs: mL9e 104.43/-64.8,
  tL1e 128.70/-60.4, mL0e 401.93/-53.4, n=70/70, EXACT vs RANKING.md.
  DIV datalines md5 5d68b09c == R13 recomputed (x10 runs identical).
  cmp-matrix 23/1, cmp-pgo 6 SEP opt-faster / 0 slower, oracle-gate 24/24
  + TREE/CORPUS-PIN-OK (job log), GATE 264 PASS, MATRIX.log rows 168x20.
- HOLD bytes: tl1stack FULL 12784/0 (77.8s) + HOLD/FRESH 3008/0 + d77
  57904/0 (422.7s) + dbits-binary FULL/d77 same-0 + smoke 1232/0 x2;
  mL9 FULL 12784/0 (76.4s) + HOLD/FRESH 3008/0 + d77 57904/0 (310.5s) +
  smoke 1232/0 x2. summary.json 0-div all. units filings: 1083/1076 +
  m19-cli-cap 16 + 47 scalar cc lines (TRUE rebuild) BOTH lanes/modes.
  (fail-grep hits = xfail=2 only, 0 real fails.)
- merged tree: port/ diff vs lane-4 = pins-only air_matrix.sh (3 lines).
  HOLD markers absent: h5_l1j4long 0, shared_runscan 0, rc->nb 0
  (lzmesh_g1_emit 6 = stock, same on base). enc 992a8804 / dec db4ae6b7.
- memo Q/A diff 0: main queries/ holds exactly 1 r14 Q
  (QUESTION-r14-mL9-1: peek census + open mechs + kills); ANSWER PRELIM
  covers (a)+(b)+(c) with tables + rank + kill-list. 1/1 answered.
  memo polled main + 3 sib worktrees; tl1stack/matrix filed 0 Qs.
- dispatch ack-log: recomputed e2e (ack_ts - id-epoch) over 45 msgs:
  45 sub-1s (slowest 0.98s x2). 53 lines = 45 msg + 1 q + 7 drops.
  EXACT match to LANE-R14-DISPATCH bins. sec5 for bar verdict.

## 3. LIVE GATES ON LAND TIP (land-ran, tmp/r14land/)

- build: clang 21 default warn 0 + scalar (-DLZMESH_SCALAR=1) warn 0.
- units default: 1083 anywhere / 1076 linestart, rc=0, m19-cli-cap 16.
- units scalar (TRUE rebuild, 47 scalar cc lines): 1083/1076, rc=0,
  m19 16. canonical 1083/1076 BOTH modes (no voids this round:
  both lanes' scalar logs are TRUE rebuilds, R13 VOID class gone).
- smoke: 1232/0 PASS default (45.0s) + 1232/0 PASS scalar (oracle_probe).
- port selftest: OK (sabotage FAILs as expected).
- FULL/HOLD/FRESH/d77 NOT re-run: 0 port delta vs R13 land tip
  (pins-only air_matrix.sh), R13 land gates carry by byte-identity.

## 4. LAND RULINGS (flagship base; inbox tail triaged)

- flagship base: INCREMENTAL (union-tip, R13-Q1 ruling stands).
  tl1stack drop cites it; mL9 A/B staged base==tip bins. HOLDs stand
  regardless (banked stacks unmerged by design, NO-CLAIM combined).
- PGO-stack: PRICED-HOLD again (+12.0 tL1e R14, 5th 0-slower round;
  build-only, no ship precedent; the R15 closer if text-L1 must clear 5).
- inbox: land/ empty all wave; post-dispatch-wrap tail (2 dispatcher +
  2 r14-dispatch msgs: tl1stack run2+HOLD/RELEASE, mL9 running+HOLD/
  RELEASE) triaged-by-land: contents match final commits, no action.
  no sendmsg (daemons expired with dispatch wrap; avoids orphans).
  heartbeat STATUS-r14-land filed instead.

## 5. COMMS-PROOF (ack<15s distribution from triples; bar verdict)

- source: tmp/comms/ack-log.jsonl (45 msgs, 45/45 full triples + 1 q + 7 drops).
- method: e2e = ack_ts - id-epoch, recomputed first-hand (sec2).
- distribution: 0-1s: 45 | 1-2s: 0 | 2-5s: 0 | 5-15s: 0 | 15s+: 0.
- ack<15s rate: 45/45 = 100%. bar: PASS (cold-start fix verified:
  daemons-before-announce, BUS-UP first, zero >1s misses).
- COMMS-grade: A (bus worked: 45/45 routed, serial + relays correct,
  0 lost; self-tag epidemic 5x caught+relayed; post-wrap tail 4x
  land-triaged, unrouted by design after wrap).
- bus state: already merged on lane-4 (r13-land); dispatch branch
  865883212 correctly parented pre-land, merged log-only (sec6).

## 6. MERGES (order + SHAs; HOLDs excluded by HOLD)

1. matrix @da642266d (pins-only air_matrix.sh + evidence).
2. memo @9bdf02e9c (beds + PRELIM, 0 port diff).
3. dispatch log @865883212 (LANE + ack-log 45/45 + heartbeat + selftest).
4. this parent: LANE + SKIPPED (S30 closed, S31) + Q/A collect
   (QUESTION-r14-mL9-1 + ANSWER via memo + 12 drops incl land-gates1)
   + README R14 fold + tmp/r14land/.
- conflicts: 0 across all 3 merges.

## 7. CITATIONS (every drop/answer read)

- DROP-r14-matrix-1: USED (CONFIRM frame, tip lanes, DIV md5, gap-pp apples).
- DROP-r14-matrix-2: USED (PGO-stack +12.0 price, 6/18/0slower, sliver watch).
- DROP-r14-memo-tl1stack: USED (span KILL, stack math HIT, g1 spec/price).
- DROP-r14-memo-model: USED (fetch-diet rules, fold-check precedent).
- DROP-r14-memo-mL9bed: USED (PRELIM pointer, recon cross-check).
- DROP-tl1stack-bytes1: USED (gate recipe, pre-Air stack numbers carried).
- DROP-tl1stack-air1: USED (HOLD numbers cross-check, model HIT note).
- DROP-r14-mL9-profile1: USED (parse shape, K1-K4 kills).
- DROP-r14-mL9-bytes1: USED (v1 bytes + PMU anchor context).
- DROP-r14-mL9-pmu1: USED (v1 KILL evidence, v2 design).
- DROP-r14-mL9-air1: USED (HOLD numbers cross-check, range-landed note).
- ANSWER-r14-mL9-1 PRELIM: USED (Q/A diff 0 proof).
- ANSWER-r13-tl1-1 PRELIM+ADD1: NOT re-read (prior-wave, memo cites).

## 8. CARRIES (S31 seeds)

1. H5+g1 e4cc8936 (lanes/r14-tl1stack @32664adb1): exact + green +4.7 SEP.
   rebase verbatim as R15 stack base (bytes proven).
2. runscan-v2 3fcff538 (lanes/r14-mL9 @87704abdf): exact + green +3.6 OV.
   rebase verbatim as R15 L9 base (bytes proven).
3. PGO-stack +12.0 tL1e: build-only closer (land ruling sec4).
4. T2-fusion (+0.15-0.3, needs proof-read) + dbits patch (re-run quiet box).
5. n2-drill + drain/flood census (memo offers) + g1-mL9 +0.4-0.6 free.
6. tL9d OV +5.9 sliver: watch next matrix. fetch-curve 2nd datum open.
7. comms: PROTOCOL note for self-tag epidemic (5x this wave).

# LANE-R13-PARENT (land: 1 SHIP + 1 HOLD + ranking + bus; verdicts first-hand)

branch: lanes/r13-land | base: lanes/lane-4 @66d7320b6 | style: caveman. numbers-first.
grade: A- (all filings verified first-hand; 1 void caught+covered by land re-run; comms bus merged+PASS).
ships: l0res (mL0e +9.8 SEP). holds: tl1 H5 (+3.5 SEP below bar, banked).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, both pp convs)

- SHIP l0res (lanes/r13-l0res @da5306123): D1 radix-sorts (n>=64) + D2b
  dbits-reuse, enc 0db0b219 -> 992a8804 (+89/-11 enc.c only).
  Air n=35: 3 SEP all opt-faster / 21 OV / 0 slower (grep slower 0,
  verified in cmp.txt): mL0e +9.8% (372.02->408.50) / mL1e +5.2% /
  mL5e +4.4% (g1 bonus). gap-pp vs R13 Apple: mL0e -57.5->-52.6
  (+4.9pp) / mL1e -64.0->-61.9 (+2.0) / mL5e -64.0->-62.5 (+1.5).
  flagship clears bar ~2x. bytes: FULL 12784/0 x2 + HOLD 3008/0 x2 +
  FRESH 3008/5 x2 (rows IDENTICAL, standing) + 57904-direct 57904/90
  x2 (rows IDENTICAL, standing) + smoke 1232/0 x3 + units (see sec3)
  + matrix-12 IDENT + sort-diff 2.5M vecs 0 fails. merged.
- HOLD tl1 H5 (lanes/r13-tl1 @d4afc1676, NOT merged): J4 L1-spec gate,
  enc e3e77a54 (+12/-6). Air n=35: 2 SEP / 22 OV / 0 slower:
  tL1e +3.5% (123.64->127.94) / tL5e +1.5%. green below bar
  (l1cont2 +3.8-HOLD precedent). gap-pp tL1e -61.9->-60.6 (+1.3pp).
  bytes green incl 57904-direct DIV=0. banked verbatim for R14.
  PGO-stack +12.2 SEP tL1e (matrix-2) priced as the +5+ closer
  (build-only; no source stack clears 5: 3.5+0.5~1+0.2~0.4<5).
- RANKED matrix (lanes/r13-matrix @330325fb2, merged pins-only +
  evidence): fresh n=70, 23 SEP/1 OV. top-5: mL9e -66.0 / tL9e -64.8
  / mL5e -64.0 / mL1e -64.0 / tL1e -60.6. R12-CONFIRM 8/8, UNMOVED
  16/16. PGO 6 SEP/18 OV, 0 slower (4th round): holds tL1e +12.2 /
  tL5e +4.7 / tL9e +6.1 / mL1e +7.3 / mL5e +6.3 / mL9e +5.1; flips
  tL0e SEP->OV -1.0 (ship ate it), tL9d SEP->OV +5.7 sliver (watch).
- MEMO (lanes/r13-memo @62f38864b, merged beds+answers, 0 port diff):
  Q-r13-tl1-1 -> PRELIM+ADD1 (J4 PASS 8.9%/fires 0.42%/0 calls; H5
  +0.3-0.6 MARGINAL TRY; (b) full rank + 8 kills); S29-N5 PRICED
  (H4-mixed = mem-op diet, slope-0 superseded); 3 drops.
- DISPATCH (lanes/r13-dispatch @fbc692ec3, merged log): 27/27 routed
  + PMU-mutex ruled. bus itself merged from lanes/r12-comms
  @13ab3842 (0 port/ diff, selftest PASS, sec5).

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- l0res cmp.txt: read full 24 lines. 3 SEP opt-faster (mL0e +9.8 /
  mL1e +5.2 / mL5e +4.4), 21 OV, verdict line 3/21. GATE.log 12/12
  PASS (10 + WARMUP pair), load1 1.22 flat, rows 168. bases
  corroborate matrix-1 tip (mL0e 372.02 vs 366.57 in-band).
- l0res bytes: summary.json FULL 12784/0 x2, HOLD 3008/0 x2, FRESH
  3008/5 x2, d77 57904/90 x2, smoke 1232/0 x2. findings.jsonl md5
  base==stack (fresh 6f9799e6, d77 6aa36424) => NEW=0 PROVEN.
- l0res enc diff: read full +89/-11. radix helper (OR-gated passes,
  all-equal early-out, copy-back on odd passes) + rank site
  (~freq ASC over sym-DESC reversal == msort order) + huff site
  (stable ASC == insertion ties) + D2b (dbits=fbits; V2c comment
  proves equality, *data sole consumer, early-returns precede).
  correct by construction + 2.5M-diff + batteries.
- merged enc.c md5 992a8804 == ship md5 EXACT => all lane byte
  gates carry verbatim to land tip. dec db4ae6b7 untouched.
- tl1 cmp.txt: read full 24 lines. 2 SEP (tL1e +3.5 / tL5e +1.5),
  22 OV, 0 slower. HOLD arithmetic confirmed (+3.5 < 5).
  tl1 bytes: FULL/HOLD/FRESH/d77 DIV=0 shape (diff-vs-base).
  H5 ABSENT from merged tree (grep h5_l1j4long = 0).
- matrix: recomputed 3/24 gaps from 20 TSVs (10 runs x2 sides):
  mL0e 366.57/-57.5, tL1e 127.94/-60.6, tL0e 483.56/-48.2 medians
  EXACT vs RANKING.md (bands use trimmed convention, mine min/max).
  cmp-pgo.txt tL1e +12.2 / 6 SEP lines match RANKING. DIV datalines
  md5 5d68b09c == R12 (LANE quote; ship byte-identical).
- memo Q/A diff 0: main queries/ holds exactly 1 r13 Q
  (QUESTION-r13-tl1-1, J4 census + (b) rank + kills); ANSWER PRELIM
  covers (a)+(c)+prelim-(b), ADD1 covers /11 correction + FULL (b).
  1/1 answered, 0 STUCK filed wave-wide.
- dispatch ack-log: recomputed e2e (ack_ts - id-epoch) over 27 msgs:
  22 sub-1s (slowest 0.98s) + 5 at 16.71-16.72s (cold-start
  announces, all 5 lanes). EXACT match to LANE-R13-DISPATCH bins.
  27/27 full triples + 1 Q-ack. sec5 for bar verdict.

## 3. LIVE GATES ON LAND TIP (land-ran, tmp/r13land/)

- build: clang 21 default warn 0 + scalar (-DLZMESH_SCALAR=1) warn 0.
- units default: 1083 anywhere / 1076 linestart, fail=0 (rc 0).
- units scalar (TRUE rebuild + port_cli): 1083/1076, fail=0,
  m19-cli-cap pass=16 (no SKIP). VOIDS l0res scalar logs
  (byte-identical to default, 0 cc lines = default-binary rerun)
  AND tl1 "canonical" 1074/1067 (SKIP artifact: no ./port_cli in
  CWD, m19-cli-cap pass=7 skipped; same artifact in R12 logs).
  LAND RULING: canonical = 1083/1076 BOTH modes (port_cli built).
- smoke: 1232/0 PASS default (43.3s) + 1232/0 PASS scalar (42.3s).
- port selftest: OK (sabotage FAILs as expected).
- FULL/HOLD/FRESH/d77 NOT re-run: merged enc == ship bytes md5-exact,
  lane batteries carry (precedent: byte-identity carries gates).

## 4. LAND RULINGS (tl1 Q1/Q2 + units; inbox 3/3 claimed)

- Q1 flagship base: INCREMENTAL (union-tip, letter of the bar).
  HOLD stands regardless (combined unmeasured by design, NO-CLAIM).
- Q2 PGO-stack: PRICED-HOLD (build-only, no ship precedent; +12.2
  tL1e banked as the R14 closer if text-L1 must clear 5).
- units canonical: 1083-anywhere/1076-linestart both modes (sec3).
- inbox: dispatcher-online + Air-HOLD relay + tl1-RULING relay, all
  read; rulings above close the loop (no live consumer to reply to;
  daemons expired pre-land; heartbeat filed instead).

## 5. COMMS-PROOF (ack<15s distribution from triples; bar verdict)

- source: tmp/comms/ack-log.jsonl (27 msgs, 27/27 full triples).
- method: e2e = ack_ts - id-epoch, recomputed first-hand (sec2).
- distribution: 0-1s: 22 | 1-2s: 0 | 2-5s: 0 | 5-15s: 0 | 15s+: 5.
- ack<15s rate: 22/27 = 81%. bar: FAIL on letter (5 misses).
- misses: all 5 = cold-start announces at 16.71-16.72s (daemons
  booting; slowest = matrix announce 16.72s). steady-state: 22/22
  sub-1s (slowest 0.98s) = PASS.
- COMMS-grade: B+ (bus worked: 27/27 routed, mutex ruled, 0 lost;
  -1 grade for cold-start gap; fix: daemons-up BEFORE announces).
- selftest: PASS failures=0 (re-verified in main checkout with
  merged bus complete; worktree run fails Part-D pre-existing:
  watch.sh hardcodes main path + worktree lacks PASS1DONE state.
  pristine 13ab3842 fails identically => not merge-caused. main
  lacked watch.sh (dispatch branched pre-bus); restored as-found).

## 6. MERGES (order + SHAs; tl1 excluded by HOLD)

1. r12-comms bus @13ab3842 (0 port/ diff, verified empty).
2. matrix @330325fb2 (pins-only air_matrix.sh + evidence).
3. memo @62f38864b (beds + PRELIM/ADD1, 0 port diff).
4. l0res SHIP @da5306123 (enc.c + rig + evidence).
5. dispatch @fbc692ec3 (LANE + ack-log + heartbeat; daemons
   byte-identical to bus tip, +88 lines only).
6. this parent: LANE + SKIPPED (S29 closed, S30) + Q/A collect
   (QUESTION-r13-tl1-1 + 10 drops) + README R13 fold + tmp/r13land/.
- conflicts: 0 across all 5 merges.

## 7. CITATIONS (every drop/answer read)

- DROP-r13-matrix-1: USED (tip lanes, CONFIRM frame, DIV md5).
- DROP-r13-matrix-2: USED (PGO-stack +12.2 price, 6/18/0slower).
- DROP-r13-l0res-pricing: USED (dose model vs measured +9.8).
- DROP-r13-l0res-bytes1: USED (SKIP-artifact callout corroborated;
  their scalar logs VOIDed, sec3).
- DROP-r13-l0res-air1: USED (flagship numbers cross-check).
- DROP-tl1-bytes1: USED (H5 green; PMU-collision rule; their
  scalar "canonical" CORRECTED, sec3).
- DROP-tl1-air1: USED (HOLD numbers cross-check).
- DROP-r13-memo-N5: USED (N5 priced => S29-N5 closed).
- DROP-r13-memo-l0res: USED (corroboration of ship pricing).
- DROP-r13-memo-tl1: USED (answer pointers).
- ANSWER-r13-tl1-1 PRELIM + ADD1: USED (Q/A diff 0 proof).
- ANSWER-r12-h123-1/2: NOT re-read (prior-wave, memo cites).

## 8. CARRIES (S30 seeds)

1. H5 e3e77a54 (lanes/r13-tl1 @d4afc1676): exact + green +3.5 SEP.
   rebase verbatim as R14 stack base (bytes proven).
2. PGO-stack +12.2 tL1e: build-only closer (land ruling Q2).
3. g1-hist-4lane (+0.5-1) + span_hide (+0.2-0.4): banked, need
   blast+gates+Air; stack math still <5 with H5.
4. NEON-hist (16.5% mixed-L0) + emit (53-56%): own projects.
5. tL9d SEP->OV +5.7 sliver: watch next matrix.
6. comms: daemons-up-before-announce; watch.sh CWD-relative fix.

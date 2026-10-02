# LANE-R12-MATRIX (Round 12: fresh tip ranking + PGO re-measure + Apple exact-cap; R11 6/6 CONFIRM + 24/24 UNMOVED)

- Base: lanes/lane-4 @49c308acf (R11 shipped). rev-parse match, drift 0.
- Branch: lanes/r12-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = harness ONLY
  (air_matrix.sh 5 lines: EXPECT_SHA 49c308acf + dec md5 re-pin
  db4ae6b7 + serial-guard exactcap x2; NEW port/bench/air/r12matrix/:
  abench-exact.c = abench.c twin, 3 code lines n+64->n + header,
  air_exactcap.sh = air_matrix.sh shape for exact bins).
- Tree pins R12: EXPECT_SHA 49c308acf7a08601c03a2004651caae96087b06b,
  enc md5 41ec58b7aa0621fea606dc6f5c258831 (== R9/R10/R11 enc),
  dec md5 db4ae6b77fd721301a7c46c4cb677a2c (R11 lastblock ship),
  bench-exact a7935b173fc8b6f4c51a3fb6ef251904 (== R11),
  abench-exact 96bf3acfcc880c8de12449e4024c56de (new).
- Jobs: air_matrix.sh submit (pid 93135) exit 0; PGO submit (pid
  1656) exit 0; air_exactcap.sh submit (pid unrecorded, submit-tail
  cut) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.39/1.11/1.44; cmp ranges matrix
  1.10-1.70, pgo 1.23-1.29, xcap 1.10-1.35; box idle between
  (post-rm 1.22). Backblaze: scaffold resident + bzfilelist
  worker +1.5s CPU/3.5min wall (~0.7%, idle scan), ZERO
  bztransmit pre + post; disclosed, flat loads, A/B interleaved
  immunizes drift anyway.
  Slot claimed main tmp/CLAIM-r12-matrix.md + tmp/air-slot-r12-
  matrix.md FIRST (priority holder), held through all pulls,
  released after remote rm. No sibling timing claims live;
  SLOT-OK x3, flat loads throughout.
- Wall: matrix 618s (13:51:10Z->14:01:28Z; 9x60s cooldowns);
  pgo 78s (14:03:22Z->14:04:40Z, no inter-run cooldown in
  run_gated --ab, same as R11); exactcap 615s (14:08:02Z->
  14:18:17Z; 9x60s cooldowns).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x2 MATRIX.log + x24 GATE.log matrix, same x2/x24
  exactcap; PGO WARMUP x4 GATE.log. 264 gate PASS x2 matrix arms
  (240+24 warmup), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  all 3. Local smokes (schema-only L0, BENCH_FORCE, load1 16.33,
  no timing quoted) verified std + exact harness paths pre-submit.

## Gates matrix + exactcap (all PASS)

- SLOT-OK; TREE-PIN-OK (R12 enc+dec; xcap +2 exact-bin pins);
  CORPUS-PIN-OK 3/3 x2.
- BUILD-MATRIX-OK rc=0 warnings=0; BUILD-EXACT-OK lib + 2 exact
  bins rc=0 warn 0; local rebuild same rc=0/0 (build-local.log);
  BUILD-ORACLE-OK x2.
- ORACLE-GATE-24/24-PASS x2 (vecs sha 1e627ce5 == R9/R10/R11);
  local recheck oracle-now.bin == oracle-air.pinned PASS x2
  (md5 cc1e7e4b == R5/R7/R9/R10/R11).
- quiet-wait try-0 pass x3; rc=0 EGATED=0 x3; 264/264 cell-side
  gate PASS x2 arms, 0 non-zero rc; 10/10 runs rows=168/168
  both sides x2; pin uniform taskpolicy-t0l0 x2; side order
  5x[port apple] + 5x[apple port] x2; void=0 x2.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs x2 arms; DIV
  data-lines all-runs md5 5d68b09c matrix == exactcap == R11
  run-data EXACTLY (mixed L1 34181/34181 DIV@1151, L5 32799/
  32796, L9 32708/32707 -- R11 lastblock timing-only confirmed,
  enc bytes untouched).
- On-box bytes-summary line missing x2 (BSD `paste -sd+` usage
  error, same cosmetic as R10/R11; local audit above
  authoritative).
- Recompute (tmp/matrix-r12/recompute12.py = R5/R7/R9/R10/R11
  verbatim, md5 1c2551f3; checker pair from worktree-tmp copies
  of /tmp/r7_*.py, repo-tmp per scratch rule): row-audit PASS;
  MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24; XCAP EXACT-
  24/24 + XCAP-UPLIFT EXACT-24/24 (shim symlinks, rm'd after).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.11); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R11, same
  as R4/R7/R9/R10/R11); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 1.23-1.29 flat. Verdicts 8 SEP (8 faster, 0 slower) /
  16 OV. EXACT-24/24 values+verdicts AND uplifts-24/24.
- HEADLINE: tL1d suspect-run watch CLOSED (R11 OV +7.8 suspect-
  opt:run1 excursion -> R12 OV +2.9, no suspect flag, bands
  714-758 vs 733-796 overlap; no PGO effect, excursion was
  the +7.8). tL5d SEP->OV (+8.4 -> +6.5, bands touch: base p90
  735.29 vs opt p10 733.14, 2.15 sliver overlap; borderline,
  median still +6.5). tL9d SEP holds (+8.3 -> +5.2). All 7 enc
  SEP hold (+2.6/+11.0/+4.3/+6.1 text, +13.4/+10.4/+8.3 mixed;
  within 1.5pp of R11). Net SEP 9->8, 0 slower (3rd straight
  round). Zeros L0 dec n=67/65 (ns==0 drops both sides, same
  floor cell OV).

## R11-ship re-confirm: CONFIRM x6 exact + UNMOVED x24 std

Both conventions: rel% = (R12port-R11ref)/R11ref x100;
gap-pp = R12gap-R11gap. Exact CONFIRM = R12 exact-port median
inside R11 A/B-opt band (tip == shipped bytes, expect ~0%).
Std UNMOVED = R12 std-port band overlaps R11 std-port band
(EQ leg dead in std shape). (Subsumes R11-lastblock n=70
re-confirm + l1cont2-HOLD unchanged-check, flagged H.)

- text-L1-dec EXACT: R12 746.27 (722.54-757.58) vs A/B opt
  748.50 (721.29-758.96). rel -0.3%, inside. CONFIRM.
- text-L5-dec EXACT: R12 729.93 (710.03-737.46) vs A/B opt
  728.86 (712.25-737.46). rel +0.1%, inside. CONFIRM.
- text-L9-dec EXACT: R12 724.64 (712.05-739.64) vs A/B opt
  724.64 (704.26-739.64). rel +0.0% EXACT, inside. CONFIRM.
- mixed-L1-dec EXACT: R12 1054.87 (990.51-1157.41) vs A/B opt
  1077.59 (992.06-1157.41). rel -2.1%, inside. CONFIRM.
- mixed-L5-dec EXACT: R12 1373.63 (1126.13-1489.89) vs A/B opt
  1373.63 (1213.59-1498.85). rel +0.0% EXACT, inside. CONFIRM.
- mixed-L9-dec EXACT: R12 1237.62 (1050.42-1329.79) vs A/B opt
  1262.63 (1100.37-1344.09). rel -2.0%, inside. CONFIRM.
- Std: 24/24 UNMOVED, rel within +/-2.9% (dec +0.0/+2.2/-0.5
  mixed L1/L5/L9, +2.6/+2.9/+2.6 text L1/L5/L9; enc -0.4/-1.8/
  -1.6/-0.9 mixed, -1.1/-0.9/-0.3/-0.8 text; zeros/mixed-L0
  pinned +0.0). H cells: text-L1-enc -0.9%, text-L5-enc -0.3%,
  bands overlap. Two exact medians reproduce A/B opt EXACTLY
  (tL9d 724.64, mL5d 1373.63); all 6 within 2.1%. n=70-vs-n=35
  cross-run agreement = SHIP is real, no fluke.

## Apple exact-cap baseline: gap-pp N/A CLOSED (both convs)

- Exact-shape gaps (port-exact vs apple-exact, n=70, all SEP
  Apple): text-L1-dec -47.8% (apple-ex 1428.57), text-L5-dec
  -53.0% (1552.80), text-L9-dec -53.9% (1572.33), mixed-L1-dec
  -57.0% (2450.98), mixed-L5-dec -48.4% (2659.57), mixed-L9-dec
  -48.5% (2403.85). Full bands in RANKING.md.
- rel% (within-R11-A/B, ship shape): +26.0/+15.7/+15.7 text,
  +6.9/+7.7/+6.1 OV mixed (unchanged, CONFIRMd above).
- gap-share: exact gaps sit +0.0..+1.2pp vs R11 std gaps
  (cross-shape ref, different Apple baseline, labeled xshape:
  +1.2/+0.2/+0.6 text, +0.5/+1.1/+0.0 mixed). Apple-exact
  medians run +1.7/+2.5/+1.9% above R12 std-apple on text
  (cross-run, NO-CLAIM): Apple also decodes slightly faster
  with exact-cap buffers, so the lastblock win does NOT move
  the Apple gap much -- expected, both convs now quotable.
- Cross-run pre/post estimate (NO-CLAIM, LANE-only: R11 n=35
  exact-base vs R12 n=70 apple-exact, different jobs, drift-
  uncontrolled): pre gaps -58.4/-59.4/-60.2 text, -58.9/-52.0/
  -50.5 mixed; post above; deltas +10.6/+6.4/+6.3 text,
  +1.9/+3.6/+2.0 mixed. NOT adjudicated (protocol: no shared
  gate); the adjudicated facts are the within-run rel% and the
  exact gaps.

## Delta vs R11 (full table RANKING.md)

- SHIP HOLDS, ranking steady: #1 mixed-L0-enc -69.8 (held
  -0.1pp). Top-8 ALL enc again. Sub-pp swaps only: mL1/mL5-enc
  swap #3/#4 (-0.6/-0.3pp), tL0/tL1-enc swap #6/#7 (-2.6/-0.4pp
  gaps, tL0 apple-band drift, wide-band noise).
- FLAT: all non-zero non-noise cells within +/-1.4pp (all enc,
  all mixed/text L1/L5/L9 dec, mixed/text L0 dec).
- NOISE (same classes as R11, disclosed): text L0 enc -2.6pp +
  text L0 dec -3.9pp (apple wide-band drift, bands overlap both
  runs); zeros L0 enc -1.8pp (port-quantum 1488 vs 1524);
  zeros L9 enc -19.0pp (apple floor-band drift 947 vs 893,
  port pinned; floor display-only).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=64/70 vs R11 65/70, same floor cell, ns==0
  drops), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R11: SEP count 9 -> 8, 0 slower (3rd straight round).
  SAME 7 enc SEP cells hold; text-L1-dec OV holds (+2.9, was
  +7.8 suspect); text-L5-dec SEP->OV (+6.5 sliver); text-L9-dec
  SEP holds (+5.2).

## Reading (R12 territories)

- Top-5: mixed L0 enc (-69.8) / mixed L9 enc (-66.7) / mixed L1
  enc (-66.0) / mixed L5 enc (-66.0) / text L9 enc (-65.5).
  Decode frontier = mixed L1 (-57.1, #9) then text L9 (-53.3,
  #10). Enc still owns the deficit list (2nd round).
- Real enc (text/mixed L9/L5/L1): port 78-159 vs Apple 226-460
  (-60% to -67%, SEPARATED). Decode residual std: text -48/
  -53%, mixed -48/-57%. Decode exact gaps: text -48/-54%,
  mixed -48/-57% (lastblock banked, Apple-gap visible now).
- PGO: enc gains hold on R11 code (+3 to +13 SEP); dec SEP only
  tL9d now (+5.2). No new PGO watch (tL1d closed; tL5d sliver
  is band-touch, re-measure next round will place it).

## Evidence

- tmp/matrix-r12/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r12/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes12.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r12/exactcap/ (same shape, cmp-exactcap.txt).
- tmp/matrix-r12/recompute12.py (= R5/R7/R9/R10/R11 1c2551f3) +
  recompute-out.txt + recompute-pgo-out.txt +
  recompute-exactcap-out.txt + RANKING.md (generated by
  worktree-tmp r12_ranking.py, parsed not transcribed; rank
  order = recompute native; R11 refs parsed from HEAD
  tmp/matrix-r11/RANKING.md; A/B opt parsed from
  tmp/r11lastblock/air/n35v2/cmp-exact.txt).
- Remote matrix-ev/ + pgo-ev/ + exactcap-ev/ + port/build-pgo/
  + exact bins surgical-rm after pull (pull-complete: local
  767+47+767 files = remote 768+49+768 minus oracle_probe x2
  minus n.bin/g.bin; nested matrix-ev/matrix-ev + pgo-ev/
  pgo-ev echo from submit-sync re-upload of pulled dirs --
  disclosed, removed, pre-job syncs only, zero timing impact).
  Stale r2push-ev/r3push-ev left (not mine). No ENOSPC/EMFILE
  events (box disk 19%).
- Checkers as worktree-tmp copies (tmp/r12scratch/, uncommitted
  scratch, repo-tmp per scratch rule) + r12_ranking.py +
  ranking self-test log (self-test vs R11 data rc=0, PGO 9/15
  reproduced exactly pre-run).
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x3 arms, PGO 8/16 adjudicated EXACT, exact-gap N/A
## closed, oracle-gate green x2, R11 CONFIRM 6/6 + UNMOVED 24/24)

# LANE-R13-MATRIX (Round 13: fresh tip ranking + PGO re-measure; R12 8/8 CONFIRM + 16/16 UNMOVED)

- Base: lanes/lane-4 @66d7320b6 (R12 shipped). rev-parse match, drift 0.
- Branch: lanes/r13-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pins ONLY (EXPECT_SHA 66d7320b6 + EXPECT_ENC_MD5 0db0b219, 3
  lines). No new bins (no exactcap round: R12 ships enc-only,
  CONFIRM via std-shape A/B-opt bands).
- Tree pins R13: EXPECT_SHA 66d7320b65576430354cc8f650d243de69b3623b,
  enc md5 0db0b2198075cccbc904ec3b0849610b (R12 union),
  dec md5 db4ae6b77fd721301a7c46c4cb677a2c (== R11/R12).
- Jobs: air_matrix.sh submit (pid 11621) exit 0; PGO submit (pid
  20128) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.35/1.27; matrix cmp range
  1.13-1.36, pgo 1.58-1.63; box idle between (post-rm 1.28).
  Backblaze: scaffold resident + bzfilelist worker, ZERO
  bztransmit pre + mid + post; disclosed, flat loads, A/B
  interleaved immunizes drift anyway.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r13-
  matrix.md + tmp/air-slot-r13-matrix.md FIRST (priority
  holder), held through all pulls, released after remote rm +
  commit. No sibling timing claims live; bus HOLD announced to
  tl1/l0res/dispatcher, all acked by silence + PMU ruling
  (local-only work). SLOT-OK x2, flat loads throughout.
- Wall: matrix 619s (17:40:50Z->17:51:09Z; 9x60s cooldowns);
  pgo 78s (17:53:58Z->17:55:16Z, no inter-run cooldown in
  run_gated --ab, same as R11/R12).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smokes (BENCH_FORCE
  schema-only L0, load1 23.7, no timing quoted) verified build
  rc=0 warn 0 + run_gated path pre-submit; build-local.log kept.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R13 union enc + dec); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local recheck oracle-now.bin ==
  oracle-air.pinned PASS (md5 cc1e7e4b == R5/R7/R9/R10/R11/R12).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12 EXACTLY (mixed L1 34181/34181 DIV@1151,
  L5 32799/32796, L9 32708/32707 -- R12 ships byte-identical,
  port bytes untouched).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10/R11/R12; local audit
  above authoritative).
- Recompute (tmp/matrix-r13/recompute13.py = R5/R7/R9/R10/R11/
  R12 verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  of /tmp/r7_cmp_check.py + /tmp/r7_uplift_exact.py, repo-tmp
  per scratch rule): row-audit PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.27); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R12, same
  as R4/R7/R9/R10/R11/R12); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 1.58-1.63 flat. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks, rm'd after).
- HEADLINE: ships ate PGO headroom on L0 + mixed L1/L5/L9 enc.
  tL0e SEP->OV (+2.6 -> -1.0, bands 480-489 vs 472-483 overlap;
  l0 ship consumed the gain). mL1e +13.4->+7.3, mL5e +10.4->
  +6.3, mL9e +8.3->+5.1 SEP hold but smaller (h123 ship took
  half). tL1e SEP holds AND grows (+11.0->+12.2). tL5e +4.7 /
  tL9e +6.1 SEP hold. tL9d SEP->OV (+5.2 -> +5.7, band-touch
  sliver 737-739 overlap; NEW sliver watch, median still +5.7).
  tL5d OV holds (+6.5 -> +5.2; R12 sliver stays OV). Net SEP
  8->6, 0 slower (4th straight round). Zeros L0 dec n=67/68
  (ns==0 drops both sides, same floor cell OV).

## R12-ship re-confirm: CONFIRM x8 + UNMOVED x16

Both conventions: rel% = (R13port-R12ref)/R12ref x100;
gap-pp = R13gap-R12gap. CONFIRM = R13 tip-port median inside
R12 A/B-opt band (tip == shipped union bytes, expect ~0%).
UNMOVED = R13 tip-port band overlaps R12 std-port band
(untouched paths; ship cells excluded).

- mixed-L0-enc: R13 366.57 (349.16-369.82) vs A/B opt 374.25
  (352.11-376.51). rel -2.1%, inside. CONFIRM.
- text-L0-enc: R13 483.56 (363.85-488.38) vs A/B opt 486.38
  (477.29-488.28). rel -0.6%, inside. CONFIRM. (Wide tip band
  363-488: noisy cell, apple wide too 871-1082.)
- text-L1-enc: R13 127.94 (126.24-128.61) vs A/B opt 128.53
  (127.16-129.13). rel -0.5%, inside. CONFIRM.
- text-L5-enc: R13 101.83 (100.64-102.25) vs A/B opt 101.92
  (101.04-102.32). rel -0.1%, inside. CONFIRM.
- text-L9-enc: R13 79.88 (78.40-80.28) vs A/B opt 80.18
  (79.44-80.38). rel -0.4%, inside. CONFIRM.
- mixed-L1-enc: R13 166.11 (161.06-167.79) vs A/B opt 167.11
  (163.48-168.60). rel -0.6%, inside. CONFIRM.
- mixed-L5-enc: R13 126.01 (124.37-127.68) vs A/B opt 126.14
  (124.93-127.50). rel -0.1%, inside. CONFIRM.
- mixed-L9-enc: R13 101.05 (96.29-102.22) vs A/B opt 101.05
  (98.60-102.39). rel +0.0% EXACT, inside. CONFIRM.
- Std: 16/16 UNMOVED (all dec + all zeros). Loudest rels:
  mixed-L1-dec +5.7% (wide-band noise 968-1157 vs 976-1128,
  overlap), mixed-L9-dec +4.6% (wide bands overlap), zeros-L0-
  enc +2.4% (port-quantum 1524 vs 1488, bands touch at 1524).
  Rest within +/-1.8%. mL9e median reproduces A/B opt EXACTLY
  (101.05); all 8 within 2.1%. n=70-vs-n=35 cross-run
  agreement = SHIPs real, no fluke.

## Delta vs R12 (full table RANKING.md)

- SHIPS MOVE RANKING: mL0e #1->#7 (-69.8->-57.5, +12.3pp),
  tL0e #6->#11 (-63.8->-48.2, +15.6pp, apple-band drift
  inflates: R13 apple 932.67 vs R12 1039.51, bands overlap).
  h123 cells +0.7..+2.0pp (mL1e/mL5e +2.0, tL1e +1.9, tL5e
  +1.8, tL9e/mL9e +0.7). New #1 mixed-L9-enc -66.0 (held
  +0.7pp).
- FLAT: non-ship non-noise cells within +/-0.7pp (dec
  text-L9/L5/L1, mixed-L5/L0, zeros-L1/L5-enc).
- NOISE (same classes as R12, disclosed): text-L0-dec +7.4pp
  (apple-band drift 2096 vs 2380, wide bands overlap);
  mixed-L1-dec +2.0pp (port median drift +5.7%, wide bands
  overlap); mixed-L9-dec +1.4pp (wide bands); zeros-L9-enc
  +26.2pp (apple floor-band drift 874 vs 947, port pinned;
  floor display-only).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=62/70 vs R12 64/70, same floor cell, ns==0
  drops), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R12: SEP count 8 -> 6, 0 slower (4th straight round).
  tL0e SEP->OV (ship ate it); tL9d SEP->OV (sliver); 6 enc SEP
  hold (tL1e grows +11.0->+12.2; mixed L1/L5/L9 shrink).

## Reading (R13 territories)

- Top-5 (MiB/s | MB/s, gap): mixed L9 enc (101.05 | 105.96,
  -66.0) / text L9 enc (79.88 | 83.76, -64.8) / mixed L5 enc
  (126.01 | 132.13, -64.0) / mixed L1 enc (166.11 | 174.18,
  -64.0) / text L1 enc (127.94 | 134.15, -60.6).
  Decode frontier = mixed L1 (-55.1, #8) then text L9 (-53.2,
  #9). Enc still owns the deficit list (3rd round).
- Real enc (text/mixed L9/L5/L1): port 80-166 vs Apple
  227-461 (-59% to -66%, SEPARATED). L0s banked: mixed
  367 vs 862 (-57.5%), text 484 vs 933 (-48.2%, noisy).
  Decode residual std: text -39/-53%, mixed -46/-55%.
- PGO: enc gains hold on R12 code except L0 (tL1e +12.2 /
  tL5e +4.7 / tL9e +6.1 / mL1e +7.3 / mL5e +6.3 / mL9e +5.1
  SEP); L0 PGO ~0 now (tL0e -1.0 / mL0e -3.2 OV). No PGO
  gain left on L0 (static diet only); tL1e PGO-stack (+12.2)
  still the closer for tL1 residual. New watch: tL9d sliver
  (SEP->OV on 737-739 touch, re-measure next round places it).

## Evidence

- tmp/matrix-r13/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r13/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes13.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r13/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r13/recompute13.py (= R5/R7/R9/R10/R11/R12
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r13_ranking.py, parsed
  not transcribed; rank order = recompute native; R12 refs
  parsed from HEAD tmp/matrix-r12/RANKING.md; A/B opt parsed
  from tmp/r12l0/air-cmp-local.txt + tmp/r12h123/air/ab1/
  cmp-local.txt; PGO uplift strings from filed cmp-pgo.txt).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull (pull-complete: local 768+47 files = remote
  768+49 minus oracle_probe minus n.bin/g.bin; nested
  pull dirs flattened to tmp/, root cleaned, no re-upload
  echo -- tmp/ push-excluded). Stale r2push-ev/r3push-ev left
  (not mine). No ENOSPC/EMFILE events (box disk ~19%).
- Checkers as worktree-tmp copies (tmp/r13scratch/, committed
  scratch, repo-tmp per scratch rule) + r13_ranking.py +
  ranking self-test log (self-test vs R12 data: table-1 rows
  24/24 + PGO block byte-identical pre-run).
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: read dispatcher-online (m1790962682-50927-1e58, acted:
  heartbeat + claim protocol), PMU-MUTEX ruling
  (m1790963479-57635-0332, ignored-with-reason: matrix uses no
  xctrace/PMU, Air timing only). Wrote drops DROP-r13-matrix-
  1-matrix.md + DROP-r13-matrix-2-pgo.md (main tmp/hints/
  drops/) + 3 bus msgs (claim announce m1790962797-51583-36ba
  dispatcher / m1790962798-51585-caeb tl1 / m1790962798-51587-
  d394 l0res) + heartbeats. Inbox drained every turn (exit 2 =
  empty); drops/ watched; answers/ re-checked (nothing for
  matrix). Read DROP-r13-l0res-pricing.md (L0 residual: sorts
  15.3% mixed / bitc 8.3%, D1 radix + D2 NEON-bitc design):
  no action for matrix (measurement closed), consistent with
  drop-2 guidance (PGO~0 on L0 -> static diet only).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R12 CONFIRM 8/8 + UNMOVED 16/16)

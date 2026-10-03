# LANE-R16-PARENT (land: 0 SHIP + 2 HOLD + ranking + tool + bus; verdicts first-hand)

branch: lanes/r16-land | base: lanes/lane-4 @2a4cf0966 | style: caveman. numbers-first.
grade: A (every filing re-derived first-hand incl full 24-cell TSV recomputes x3 + DIV md5 + TRUE-scalar land re-runs; 0 voids; comms bar PASS).
ships: NONE (0/2 hunters below bar). holds: mL9 union (4/5 SEP flagship, banked 0e5d9667, NOT merged) + tL9 YF-MEMSET (asm no-op, NOT merged).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD mL9 (lanes/r16-mL9 @a297f64b3, NOT merged, banked union 0e5d9667):
  tip c5ed7082 + 22 banked hunks verbatim (runscan-v2 19 + drain 3, G1 dropped
  identical-in-tip; enc.c only, md5 0e5d9667, dec untouched db4ae6b7).
  Air ab1 n=35 union-vs-tip: 4 SEP all opt-faster / 20 OV / 0 slower: flagship
  mixed L1 +9.5% (172.65->189.11) / mixed L5 +5.5 / text L1 +4.7 / text L9 +1.0;
  mixed L9 flagship +3.7% OV (5/5 runs positive, bands touch).
  Air ab2 n=35 runscan-only-vs-tip: 2 SEP / 22 OV / 0 slower (mixed L5 +4.9 /
  text L5 +1.6). bisection: drain superadditive on L1 (mixed L1 +3.6 OV ->
  +9.5 SEP, +5.9pp), costs text L5 (SEP -> -0.5% OV, no harm). union dominates.
  gap-pp vs R16 ranking: mL1e +3.6 / mL5e +2.1 / tL1e +2.0 / tL9e +0.4 (R16 conv, r16-fixforward recompute).
  HOLD: 4/5 SEP flagship, one short (precedent: R13 H5 +3.5, R14 +4.7/+3.6, R15 +3.2).
  bytes green union-vs-tip (prescreen NEW=0 all tiers + oracle d77 57904/0 PASS).
- HOLD tL9 (lanes/r16-tL9 @e973b26b6, NOT merged, YF-MEMSET asm-KILLED):
  take-tail consumed-mark byte loop -> memset + hi>=m guard (enc.c only,
  md5 a1c39145, dec untouched db4ae6b7). KILL with cause, 5 axes: (1) asm:
  clang -O2 ALREADY emits bl _memset at YF site (-S delta guard-only 8 diff
  lines, file -1 line, 8 memsets both); (2) PMU branch 3x3: br +0.4 / cyc -1.2 /
  taken +0.6 (noise); (3) PMU l1d 3x3: ld +0.7 / st -0.1 (noise); (4) prescreen
  n=6: 0 SEP / 24 OV, tL9e +0.1%; (5) gate n=35: 0 SEP / 24 OV, tL9e +0.0%
  (82.43->82.43, 35/35), 0 SEP-slower. datum #3: -O0/-g shape cannot price -O2
  ship code under idiom recognition; -S fold-check gates Air (would have saved
  a serial slot). bytes green vs tip (prescreen NEW=0 all tiers + smoke oracle x2).
- RANKED matrix (lanes/r16-matrix @887a8f126, merged pins-only + evidence):
  fresh n=70, 23 SEP / 1 OV (same OV cell zL0d, zero flips). top-5 same cells,
  #1/#2 swap back: mL9e -64.7 (#2->#1) / tL9e -63.7 (#1->#2, +1.1pp) /
  mL1e -62.3 / mL5e -62.1 / tL1e -57.1 (+3.4pp on the ship).
  R15-ship stability 3/3 CONFIRM (rel -0.1/+0.1/+0.0, medians inside A/B-new) +
  HOLD 1/1 UNCHANGED (mL9e +0.6% rel, overlap) + UNMOVED 20/20. PGO 6 SEP /
  18 OV, 0 slower (7th straight round), same 6 cells (text legs repriced:
  tL1e +12.0->+7.2 etc). L0 ~0 4th round. tL9d OV sliver persists (+6.4,
  touch 739.64 exact, watch OPEN). DIV md5 5d68b09c == R15.
- MEMO (lanes/r16-memo @11ba811e9, merged beds+LANE, 0 port/tools diff): Q/A 0/0
  (0 r16 Qs all wave; 15-min SLA never triggered). T2+S4 pricing autopsy PRELIM:
  miss cause FOUND (69K sb_of DATA-CHAINS folded into br denominator +
  H4-discounted; rule-2 amendment: split br/chain/memop legs first). l1x
  bisection bed: path-change DEAD (4/4 identical x3 cells) + drain DEAD on L1
  (dcalls=0); interaction TIMING-only (tL1 +7.4 / mL1 +3.3 unexplained;
  PMU 4-variant queued). 2 drops stand; beds 9 loopers warn 0 + recon EXACT.
- TOOL lzpackfix (lanes/r16-lzpackfix @895f78d97, merged tools/lzpack + LANE,
  0 port diff): file accept + stdin/stdout streaming + never-silent errors
  (EPIPE exit 1, SIGPIPE ignored); .tlz format byte-identical (land cmp
  old-vs-new bundles IDENTICAL). BUILD warn-zero + selftest PASS (4 frame +
  7 CLI) land re-verified first-hand.
- DISPATCH (3974c90a7, merged log): 38/38 msgs tripled + 6/6 drops, 0 Qs,
  42/44 sub-15s (misses 31.0s cold-start + 29.7s daemon-gap, both with cause;
  slowest steady-state 1.009s; drops 6/6 sub-0.01s). post-wrap tail 12x
  land-triaged (sec4).

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- mL9 ab1: read full 24-line cmp + recomputed ALL 24 cells from raw TSVs
  (ns->MiB/s, 0-time dropped): 4/20/0 EXACT (medians+bands to 2dp; 3/4 SEP hold
  under strict raw min/max, tL9e +1.0 p10-p90 SEP only). mL9e +3.7 OV (bands
  touch 105.22/106.11). GATE 12 lines PASS, load1 1.11 flat, rows 168 x10,
  bases in-band vs matrix tip (tL1e 139.04 vs 138.97, tL9e 82.35 vs 82.48).
- mL9 ab2: full 24-cell recompute 2/22/0 EXACT (mL5e +4.9 minmax-SEP /
  tL5e +1.6 p90-SEP; mL1e +3.6 OV). GATE 12 PASS, load1 1.24-1.30.
- mL9 bytes filings: prescreens full 12784/0 + hold 3008/0 + fresh 3008/0 +
  d77 57904/0 div 0 (summary.json, e00,e01,e05,e09) + oracle d77 57904/0 PASS
  (2849.4s) + smoke 1232/0 PASS x2 (61.7s/56.1s). units 1076 PASS + 6 XFAIL +
  0 FAIL x2 (47 scalar cc lines TRUE, warn 0). pins blob-verified: union
  0e5d9667 / base c5ed7082 / dec db4ae6b7.
- tL9 ab1: full 24-cell recompute 0/24/0 EXACT (tL9e 82.43->82.43 +0.0%,
  35/35; grep SEPARATED(base faster) = 0). prescreen cmp 0/24/0 (+0.1%).
  GATE 12 PASS, load1 1.19 flat, rows 168 x10, base in-band (tL9e 82.43).
- tL9 bytes filings: prescreens 12784/0 + 3008/0 + 3008/0 + 57904/0 div 0
  (NVME gates/, header-only div.tsv) + smoke 1232/0 PASS x2 (56.5s/72.0s,
  findings empty). units 1076/6/0/0 x2, PASS-lines IDENTICAL-R15 both modes
  (scalar superset +9 cli-cap = clean rerun, all PASS). enc md5 a1c39145
  blob-verified. asm: -S diff 8 lines guard-only, 77036->77035, 8 memsets
  both arms (base already memsets YF site). PMU csv medians recomputed EXACT:
  br +0.4 / cyc -1.2 / taken +0.6 / ld +0.7 / st -0.1 / l1d-cyc +5.7
  (new-r3 load-56 outlier, 5/6 runs flat); tsv recon EXACT 12/12
  (m0=79169 ck=b022c61938b6e2f7).
- matrix: recomputed top-5 medians+bands from 20 raw TSVs EXACT n=70/70
  (mL9e 104.82/-64.7, tL9e 82.48/-63.7, mL1e 173.85/-62.3, mL5e 132.63/-62.1,
  tL1e 138.97/-57.1). DIV datalines md5 5d68b09c EXACT (30 dl over 10 runs).
  cmp-matrix 23/1, cmp-pgo 6 SEP / 0 slower, MATRIX GATE 264/264, PGO bytes
  12/12 IDENT, tL9d touch 739.64 exact. pins-only diff = EXPECT_SHA +
  EXPECT_ENC_MD5 lines (values == lane-4 tip + c5ed7082).
- memo: git diff base->tip over port/+tools/ = EMPTY. queries/ + answers/ hold
  0 r16 files; 0 watcher Q-acks. Q/A diff 0. drops branch==main byte-identical.
- lzpackfix: BUILD.sh warn-zero build + `lzpack t` selftest PASS first-hand
  (4 frame + 7 CLI). old-vs-new dir bundles cmp IDENTICAL; new accepts file,
  old refuses. git diff base->tip over port/ = EMPTY.
- dispatch: ack-log 85 = 41 base + 44 R16 (base cmp IDENTICAL; 38 msg + 6 drop).
  send->ack recomputed 42/44 sub-15s (same 2 miss ids 31.0s/29.7s). 0 Qs.
- merged tree: port/src diff vs lane-4 = EMPTY (no ship bytes). port/ delta =
  README fold + matrix pin lines only. HOLD markers absent from port/src.

## 3. LIVE GATES ON LAND TIP (land-ran, tmp/r16land/)

- builds: base (lane-4 archive) + land-tip default + clean scalar rebuild,
  rc=0 warn 0 all 3. md5 enc c5ed7082 / dec db4ae6b7 (== tip, merge intact).
- FULL 12784/0 (130.0s) + HOLD 3008/0 (26.3s) + FRESH 3008/0 (26.7s) +
  d77 57904/0 (726.9s), NEW=0, e00,e01,e05,e09, base-vs-new (merge-integrity).
- units default 1076/6/0 rc=0 + TRUE-scalar 1076/6/0 rc=0 (47 scalar cc lines,
  warn 0 both). PASS-lines IDENTICAL-R15 default. canonical BOTH modes.
- smoke 1232/0 PASS default (139.5s) + 1232/0 PASS scalar (150.9s, oracle_probe).
- port selftest OK (loopback PASS 1232 + sabotage FAILs as expected).

## 4. LAND RULINGS (flagship base; inbox tail triaged; no Air)

- flagship base: INCREMENTAL (union-tip, R13-Q1 ruling stands). mL9 A/B staged
  base==tip bins (in-band); tL9 staged base==tip bins (in-band). HOLDs stand
  regardless (banked union unmerged, NO-CLAIM combined).
- no union re-measure: zero ships (both HOLD unmerged) => no union exists.
  mL9 "union re-measure mandatory on merge" carry is CONDITIONAL on a future
  merge, recorded in S33.
- tL9 YF dead: compiler-idiom kill, no revisit (any future L9 take-mark work
  must show -S delta > guard-noise first; datum #3 recorded in S33).
- drain-x-L1 timing: mL9 bisection priced the effect (+5.9pp) but mechanism is
  timing-only per memo l1x; memo PMU 4-variant queued, carries in S33.
- PGO-stack: PRICED-HOLD again (+7.2 tL1e repriced, 7th 0-slower round;
  build-only, unneeded this wave).
- no land Air: all Air evidence carries by byte-identity (HOLD A/B bases
  in-band + pins blob-verified) + land TSV recompute; Air idle all land shift
  (claim-poll: no holder; cool-down respected by design).
- inbox: r16-land drained every turn (own LAND-UP only). post-dispatch-wrap
  tail 12x land-triaged (r16-dispatch 9 + closed-lane direct 2 + own boot 1:
  mL9 smoke/claim/release, tL9 gates/claim/prescreen/release/PMU-release):
  contents match final commits, serial intact (matrix->mL9->tL9 interim chain,
  PMU tL9 solo then released). no action. 1 land self-msg only.
- orphan ktrace (memo FLAG, 14GB instrumentsVOuQOH.ktrace): left in place,
  no-action (dispatch triage stands; provenance unknown, not adopted).

## 5. COMMS-PROOF (ack<15s distribution from triples; bar verdict)

- sources: tmp/comms/ack-log.jsonl (dispatch 44 + land 20 = 64 R16 lines over
  41 base = 105) + ack/*.json. land 20 = append 18 (11 tail msgs + 1 live boot
  + 6 tail drops) + LAND-DONE + gates1.
- method: e2e = ack_ts - id-epoch for msgs, mtime-method for drops (dispatcher
  convention); late/tail flagged by cause.
- dispatcher 44 (land recomputed): 42/44 sub-15s (misses 31.0s pre-daemon
  cold-start + 29.7s dead-daemon gap, both with cause). slowest steady 1.009s.
- land-append 18 (EXCLUDED with cause): post-wrap tails 11x msgs (e2e
  122s-2383s, arrived after dispatch wrap, acked at land ackd boot; contents
  land-triaged, serial intact; same class as R15's 9x tail) + 6x drops
  (mtime-e2e 122s-2387s, same class).
- land live 3/3 sub-1s: LAND-UP e2e 0.911s + gates1 drop ack 0.0s + LAND-DONE
  triple e2e 0.875s.
- live-shift combined: 45/47 sub-15s (dispatch 42/44 + land live 3/3).
  bar: PASS. COMMS-grade: A (bus worked: serial + claims/releases correct,
  0 lost; land finish-route clean; 1 land lost-pop own-goal, bodies recovered
  via subjects + commits, triples intact).
- bus state: already merged on lane-4 (r13-land); dispatch branch correctly
  parented pre-land, merged log-only.

## 6. MERGES (this branch; HOLD rule: drops-only, lanes stay readable)

- 7d0a76de8 matrix RANKED+PGO+R15-CONFIRM (pins-only + evidence).
- 126bc32b4 memo beds (bed-only + LANE Final, zero port diff).
- 0932a5b80 lzpackfix tool (file+stdio+never-silent, 0 port diff).
- 6ace705e1 dispatch log (LANE-R16-DISPATCH + ack-log 44 + heartbeat).
- this parent: LANE + SKIPPED (S32 closed, S33) + drops collect (13 incl
  land-gates1; memo 2 already via memo merge) + ack-log land extension (20) +
  README R16 fold + tmp/r16land/.
- conflicts: 0 across all 4 merges.
- b44485a1e fixup: parent evidence commit caught tmp/r16land/units-scalar.log
  mid-write (928-PASS prefix of the combined build+test log); recommitted
  complete (1076/6/0). cause: shared-path staging race in this worktree;
  all 12 evidence blobs re-audited byte-exact post-fix. port/ untouched
  (pub push 3d2b09e stands).
- NOT merged (HOLD, banked on lanes): mL9 union 0e5d9667 (lanes/r16-mL9) +
  tL9 YF-MEMSET a1c39145 (lanes/r16-tL9). drops carry the verdicts.

## 7. CITATIONS (every drop read)

- DROP-r16-mL9-air1/air2: USED (HOLD numbers ab1/ab2, gap-pp convs).
- DROP-r16-mL9-bytes1/smoke1: USED (bytes recipe + smoke x2 cross-check).
- DROP-r16-tL9-air1/shape1: USED (prescreen/gate numbers + shape artifact note).
- DROP-r16-tL9-bytes1/pmu1: USED (gate recipe + PMU medians recomputed EXACT).
- DROP-r16-matrix-1-matrix: USED (RANKING frame, DIV md5, gap-pp apples).
- DROP-r16-matrix-2-pgo: USED (PGO 6/18/0, closer, sliver watch).
- DROP-r16-memo-autopsy1/l1x1: USED (rule-2 amendment + DEAD verdicts carried).
- DROP-r16-land-gates1: LAND (this shift's live-gate record).

## 8. HYGIENE (with attribution)

- land wrote: NVME waves/r16-land/ only (gates.sh + gates/ + vfy/ + lzpack/ +
  logs; kept as evidence) + repo tmp/comms/heartbeats/STATUS-r16-land.md
  (record, allowed) + ack/triage runtime (ignored dir) + this branch.
  every shell exported TMPDIR=NVME.
- land did NOT write: /private/tmp (0 r16-land files; present r16*/lzmesh*
  files all pre-date land shift: Oct 1-2 mtimes, sibling lanes', untouched),
  $TMPDIR-default (never used), repo tmp/ outside records (no scratch).
- merges touch: tmp/ records + tools/lzpack + port/README + air_matrix.sh pin
  only. port/src EMPTY vs lane-4 (only lzmesh counts: 0-line delta).
- prune (post-FF): r16 hunter worktrees (wt-r16-memo, wt-r16-mL9, wt-r16tL9-base,
  wt-r16-dispatch, wt-r16-matrix) + wt-r16-land + dangling tmp symlinks. lane
  branches KEPT (HOLD banks readable).

## 9. CARRIES (see S33)

- banked union 0e5d9667 (5th-SEP hunt) + drain-x-L1 timing mechanism (memo PMU
  4-variant) + layout-perturbation gate before any ship claim.
- rule-2 pricing (br/chain/memop split) + datum #3 (-S fold-check gates Air).
- tL9d OV sliver (+6.4, touch 739.64 exact) + PGO-stack closer + S1/S5 stock.


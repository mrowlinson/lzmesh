# LANE-R15-PARENT (land: 1 SHIP + 1 HOLD + ranking + tool + bus; verdicts first-hand)

branch: lanes/r15-land | base: lanes/lane-4 @a131f7ce8 | style: caveman. numbers-first.
grade: A (every filing re-derived first-hand incl full 24-cell TSV recompute + DIV md5 + TRUE-scalar land re-runs; 0 voids; comms bar PASS).
ships: tl1 stack+T2+S4 (tL1e +7.9 SEP, 0 slower n=35, c5ed7082). holds: mL9 3-layer (mL9e +3.2 OV below bar, banked d4060747, NOT merged).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- SHIP tl1 (lanes/r15-tl1 @0216171b6, MERGED: enc.c c5ed7082 +142/-46, 1 file, dec untouched db4ae6b7):
  banked H5+g1 stack e4cc8936 verbatim + T2 per-site fusion (S3/S6 NEW legs, sb reused, T2 loops deleted,
  memo spec verbatim; parse-point fusion KILLED by memo, 4 causes) + S4-thread (probe bitc[8] -> mblk ->
  S4 memo-path, sufbits=bitc, sbb=dsym>>3). Air ab1 n=35: 3 SEP all opt-faster / 21 OV / 0 slower:
  tL1e +7.9% flagship (128.93->139.12, 35/35 reps) / tL5e +4.3% / tL9e +2.9%.
  gap-pp vs R15 apple (324.89/244.98/226.45): tL1e -60.3->-57.2 (+3.1) / tL5e -58.4->-56.6 (+1.8) /
  tL9e -64.6->-63.6 (+1.0). T2+S4 realized ~+3.2 vs priced +0.3-0.5 (superadditive, 2nd pricing miss;
  memo fetch-model autopsy owed). PGO-stack + dbits closers MOOT (bar cleared clean). prescreen n=6 +8.2 SEP consistent.
- HOLD mL9 (lanes/r15-mL9 @757627af2, NOT merged, banked d4060747 + g1only 3f930821):
  3-layer stack (runscan-v2 3fcff538 verbatim + G1-hist-4lane + 3x empty-drain, enc.c only, H5 skipped with
  cause). Air ab1 n=35: 5 SEP all opt-faster / 19 OV / 0 slower: flagship mL9e +3.2% OV (104.95->108.32,
  5/5 runs +2.0-3.8, gap -63.3 +1.4pp) / tL1e +9.7 SEP / mL1e +6.6 SEP / mL5e +4.6 SEP / tL9e +2.0 / tL5e +1.0.
  Air ab2 G1-alone n=35: 1/23/0 (tL1e +1.4 SEP only) => ab1 L1s are unpriced runscan-x-G1 INTERACTION
  (wave-class: tl1 T2+S4 also 6-10x over price). HOLD: flagship below bar + L1s off-flagship + unexplained +
  overlap shipped tL1e. PMU diet-confirmed (br -10.0 / ld -2.6 / st -3.9, agr<1.1). bytes green x2 binaries.
- RANKED matrix (lanes/r15-matrix @a7c0790be, merged pins-only EXPECT_SHA 1-line + evidence):
  fresh n=70, 23 SEP / 1 OV (same OV cell zL0d, zero flips). top-5 same cells, #1/#2 noise swap:
  tL9e -64.8 (#2->#1) / mL9e -64.7 (#1->#2, 0.1pp) / mL5e -62.6 / mL1e -62.1 / tL1e -60.5.
  R13-stability 3/3 CONFIRM + HOLD 3/3 UNCHANGED (rel -0.2% each) + UNMOVED 18/18. PGO 6 SEP / 18 OV,
  0 slower (6th straight round), same 6 cells (PGO-stack +12.0 tL1e closer HOLDS, unneeded).
  L0 PGO ~0 3rd round. tL9d OV sliver persists (+4.9, touch 739.64 exact, watch R16).
- MEMO (lanes/r15-memo @f484d37df, merged beds+answers, 0 port/tools diff): Q/A 2/2, both PRELIMs in SLA
  (tl1 Q+4, mL9 Q+2) + bedded FINALs. tl1: parse-fusion KILLED, per-site S3/S6 VALID + byte-proven IDENT 6/6,
  S4-thread lead spec. mL9: n2 sub-cut KILLED (wins every bin), EMPTY-DRAIN diet EXACT (IDENT 6/6, +0.5-1.0
  RANGE, 79% of 27622 drains empty), dominance KILLED, flood kill STANDS. 2 drops + 5 rerunnable patchers.
- TOOL lzpack (lanes/r15-lzpack @15dee2bc6, merged tools/lzpack + LANE, 0 port diff): tar+LZBITMAP CLI
  (522 lines, system libcompression, warn-zero build), selftest PASS (land re-verified first-hand),
  port/ ratio 0.408 at 102/274 MB/s. XCTRACE pipeline: NVME lane dir -> CSV to repo -> pack -> delete raw.
- DISPATCH (1fb0fc7da, merged log): 22/22 routed+triaged + 2Q + 1 drop, 24/25 sub-15s (sole miss pre-boot
  Q backfill 109s; slowest live 0.99s). post-wrap tail 9x land-triaged (sec4).

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- tl1 ab1: read full 24-line cmp + recomputed ALL 24 cells from raw TSVs (ns->MiB/s, 0-time dropped):
  3/21/0 EXACT (medians to 2dp incl n=34/31 zeros-L0d; SEP holds under strict raw min/max, stronger than
  filed p10-p90). rel +7.90/+4.30/+2.90 + gap-pp +3.1/+1.8/+1.0 recomputed (R15 apples). GATE 12/12,
  load1 1.38-1.51 flat, rows 168 x10, base in-band vs matrix tip. prescreen cmp 3/21/0 consistent.
- tl1 bytes filings: full-s4vstip 12784/0 + hold/fresh 3008/0 + d77 57904/0 (summary.json NEW=0, e00,e01,e05,e09);
  units 1083 anywhere / 1076 linestart x2 modes, 0 real FAILs (fail-grep hits = "0 FAIL" tallies only);
  scalar build log = TRUE -DLZMESH_SCALAR=1 cc lines, warn 0; smoke 1232/0 PASS x2 (summaries).
  enc md5 c5ed7082 / base 992a8804 / dec db4ae6b7 blob-verified.
  NOTE: tl1 LANE sec0 cites enc.c +86/-28; actual diff vs land tip is +142/-46 (numstat, land-measured).
  bytes unaffected (md5 carries); +142/-46 used in sec1 + README.
- mL9 ab1+ab2: read full 24-line cmps: 5/19/0 + 1/23/0, grep SEPARATED(base faster) = 0 x2, GATE 12/12 x2.
  TSV recompute: mL9e 104.95->108.32 +3.21 OV / tL1e +9.72 SEP / mL1e +6.58 SEP, n=35/35, EXACT.
  HOLD ruling confirmed (flagship +3.2 OV < +5 SEP bar; precedent: R13 H5 +3.5, R14 +4.7/+3.6).
- matrix: recomputed 3/24 medians from 20 raw TSVs: tL9e 79.82/-64.8, mL9e 104.21/-64.7, tL1e 128.40/-60.5,
  n=70/70 EXACT vs RANKING.md. DIV datalines md5 5d68b09c EXACT (30 DIV + 90 IDENT over 10 runs).
  cmp-matrix 23/1, cmp-pgo 6 SEP / 0 slower, MATRIX GATE 264/264. pins-only diff = 1 EXPECT_SHA line.
- memo: git diff base->tip over port/+tools/ = EMPTY (0 port diff). main queries/ holds exactly 2 r15 Qs;
  answers/ holds 2 PRELIMs + 2 ADD1s. Q/A diff 0. memo LANE cites mL9 drops.
- lzpack: BUILD.sh warn-zero build + `lzpack t` selftest PASS first-hand (0.826/0.368/1.000/empty OK).
  git diff base->tip over port/ = EMPTY.
- merged tree: port/src diff vs tl1 tip = EMPTY (ship bytes intact, Air carries). port/ delta vs R14 land tip
  = enc.c (+86/-28) + tl1 Air rig + matrix pin line. mL9 markers absent (NOT merged by HOLD).

## 3. LIVE GATES ON LAND TIP (land-ran, tmp/r15land/)

- builds: base (R14 archive) + land-tip default + clean scalar rebuild, rc=0 warn 0 all 3.
- FULL 12784/0 (71.4s) + HOLD 3008/0 (14.2s) + FRESH 3008/0 (14.4s) + d77 57904/0 (412.3s), NEW=0, e00,e01,e05,e09.
- units default 1083/1076 rc=0 0FAIL + TRUE-scalar 1083/1076 rc=0 0FAIL (47 scalar cc lines). canonical BOTH modes.
- smoke 1232/0 PASS default (47.9s) + 1232/0 PASS scalar (oracle_probe).
- port selftest OK (sabotage FAILs as expected).

## 4. LAND RULINGS (flagship base; inbox tail triaged; no Air)

- flagship base: INCREMENTAL (union-tip, R13-Q1 ruling stands). tl1 base staged == tip bins (in-band).
  mL9 A/B staged base==tip bins. HOLD stands regardless (banked stack unmerged, NO-CLAIM combined).
- no union re-measure: single ship (mL9 HOLD unmerged) => no union exists; tl1 ab1 stands as the ship gate.
  mL9 "union = land re-measure" carry is CONDITIONAL on a future merge, recorded in S32.
- PGO-stack: PRICED-HOLD again (+12.0 tL1e, 6th 0-slower round; build-only, unneeded this wave).
- no land Air: all Air evidence carries by byte-identity (ship bytes intact) + land TSV recompute; Air idle
  all land shift (claim-poll: no holder; cool-down respected by design).
- inbox: r15-land drained every turn (own LAND-UP only). post-dispatch-wrap tail 9x (r15-dispatch 8 +
  dispatcher 1: matrix RELEASE, tl1 CLAIM + prescreen + SHIP/RELEASE, mL9 PMU CLAIM/DONE/RELEASE + Air
  CLAIM/RELEASE, memo wave-done) auto-triaged at land daemon boot, land-read: contents match final commits,
  serial intact (matrix->tl1->mL9, PMU mL9 solo). no action. no orphans sent (1 land self-msg only).

## 5. COMMS-PROOF (ack<15s distribution from triples; bar verdict)

- sources: tmp/comms/ack-log.jsonl (dispatcher 25 + land-append 16 = 41 lines) + ack/*.json.
- method: e2e = ack_ts - id-epoch for msgs, mtime-method for Qs (dispatcher convention); late/tail flagged by cause.
- dispatcher 25 (land recomputed): 25/25 sub-1s by ack-file latency; 24/25 sub-15s by send→ack (sole miss
  Q-r15-tl1-1 pre-boot backfill: mtime 1790978204 vs ack 1790978314 = 110s, matches filed 109.5s). slowest live 0.99s.
- land live 3/3 sub-1s: LAND-UP e2e 0.008s + land drop ack 0.0s + LAND-DONE triple e2e 0.008s.
- land-append 13 (EXCLUDED with cause): post-wrap tails 9x (e2e 87s-3211s, arrived after dispatch wrap,
  acked at land daemon boot; contents land-triaged, serial intact; same class as R14's 4x tail) + late-popped
  peer direct 4x (e2e 45s-863s: memo/matrix->tl1/mL9 PRELIM/queue notices, direct mode, hunters popped after wrap).
- live-shift combined: 27/28 sub-15s. bar: PASS. COMMS-grade: A (bus worked: serial + claims/releases
  correct, venue fix same-shift, 0 lost; cold-start fix holds 2nd wave).
- bus state: already merged on lane-4 (r13-land); dispatch branch correctly parented pre-land, merged log-only.

## 6. MERGES (order + SHAs; mL9 excluded by HOLD)

1. tl1 SHIP @0216171b6 (enc.c + evidence + LANE).
2. matrix @a7c0790be (pins-only air_matrix.sh + evidence).
3. memo @f484d37df (beds + answers + LANE, 0 port diff).
4. lzpack tool @15dee2bc6 (tools/lzpack + LANE, 0 port diff).
5. dispatch log @1fb0fc7da (LANE + ack-log 25 + heartbeat).
6. this parent: LANE + SKIPPED (S31 closed, S32) + drops collect (13 incl land-gates1; 2 Q + 4 A
   already via memo merge, main copies byte-identical) + ack-log land extension (41 lines) + README R15 fold
   + tmp/r15land/.
- conflicts: 0 across all 5 merges.

## 7. CITATIONS (every drop/answer read)

- DROP-r15-tl1-air1: USED (SHIP numbers cross-check, base in-band).
- DROP-r15-tl1-bytes1: USED (gate recipe, stack numbers carried).
- DROP-r15-mL9-air1/air2: USED (HOLD numbers cross-check ab1/ab2).
- DROP-r15-mL9-bytes1/gates1/drain1/pmu1: USED (bytes + PMU + drain audit context; banked).
- DROP-r15-matrix-1-matrix: USED (RANKING frame, tip lanes, DIV md5, gap-pp apples).
- DROP-r15-matrix-2-pgo: USED (PGO 6/18/0, PGO-stack closer, sliver watch).
- DROP-r15-memo-t2fuse: USED (fusion spec + census, ship mechanism audit).
- DROP-r15-memo-n2drain: USED (n2 KILL + drain diet, HOLD mechanism audit).
- DROP-r15-land-gates1: LAND (this shift's live-gate record).
- ANSWER-r15-tl1-1 PRELIM+ADD1: USED (parse-KILL obeyed by ship; S4 spec coded verbatim).
- ANSWER-r15-mL9-1 PRELIM+ADD1: USED (n2/dominance KILLs obeyed; drain diet in banked stack).
- ANSWER-r14-*: NOT re-read (prior-wave, memo cites).

## 8. CARRIES (S32 seeds)

1. mL9 3-layer d4060747 (lanes/r15-mL9 @757627af2): exact + green, flagship +3.2 OV.
   rebase verbatim as R16 L9 base (bytes proven). L1 interaction (+9.7/+6.6, not-G1) needs bisection +
   layout-perturbation test BEFORE any ship claim (attribution unknown, overlaps shipped tL1e).
2. Ship union rule: any future mL9-derived merge MUST Air re-measure the union vs tip (tl1 already shipped).
3. T2+S4 pricing miss (~+3.2 realized vs +0.3-0.5 priced): memo owes fetch/dynamic-cut autopsy (H5-analog 2nd miss).
4. dbits-4acc patch (r14tl1stack, bytes-green, Air-unproven): stays banked.
5. S1/S5 T2 sites stock (S1 no adjacent loop, S5 verify-only). n2 KILLED (no-cut ceiling +0.2).
6. tL9d OV +4.9 sliver: watch next matrix. PGO-stack +12.0: build-only closer standing by.
7. lzpack tool merged: future xctrace waves use PIPELINE.md (NVME lane dir -> CSV -> pack -> delete raw).
8. comms: post-wrap tail auto-triage at daemon reboot is benign (flag-by-cause); no PROTOCOL change needed.

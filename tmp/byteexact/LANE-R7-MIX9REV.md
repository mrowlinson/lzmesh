# LANE-R7-MIX9REV (S22 mix9 revival: R7-IRA on shipped text9; HOLD)

lane: r7-mix9rev | base: lanes/lane-4 @aa28097f8 (rev-parse verified, drift 0)
branch: lanes/r7-mix9rev | box: LOCAL (bytes/counts) + Air (timing only)
TARGET: mixed L9 enc (S22 flagship) | style: caveman full. fragments. numbers-first.

## 0. HEADLINE

- R7-IRA: mix9 insert razor (862c9eb52) carried onto shipped text9
  WITHOUT re-colliding T9 i5 bodies: T9 trace arms verbatim; clean
  arms versioned (span run-split + h1-main + e7/e5/e3 tails; flood
  h1-main + e7/e5/e3 tails). 1 file +156/-38, exact by construction.
- Bytes GREEN: FULL(17/0) 12784 DIV=0 + HOLD(4/17) 3008/0 +
  FRESH(4/21) 3008/0 = 18800 DIV=0 vs ac44f320. smoke 12/12 IDENT
  pins hold + env arms (H1=0/RUN=2/SLOT=0) 36/36. units new 1076/0
  x2 vs base 1076/0 x2 (parity first-hand). warn 0.
- Mechanism in counters: counts bed cut mixed 347347 / text 721153
  retired branches (runck + h1ck + tail-b, all loop-invariant
  predictable; span/flood calls at L1/L5 = 0). PMU 300 reps/side:
  mixed-L9 -11.50% br / -10.17% taken; text-L9 -9.38% / -9.22%.
  __text +1968B (+0.8%), bl 1062 = 1062.
- Timing (Air prescreen, gated A/B 951, quiet box, 2 runs n=25):
  ab1: text-L9-enc +2.5% SEP, mixed-L9-enc +0.7% OV, 0 slower.
  ab2: text-L9-enc +2.6% SEP, mixed-L9-enc +0.7% OV, 0 slower.
  2/2 agree. 1 SEP-faster, 0 SEP-slower, 17 OV each.
- Verdict: HOLD (green below bar). NOT redundant-again: +2.5/+2.6
  SEP text is incremental over shipped text9 (novel signal, 2/2).
  NOT ship: flagship mixed +0.7 OV x2, below >=5 bar. L1 gate
  closed by design (951 both runs; L1/L5 all OV controls).

## 1. WHAT WAS BUILT (port/src/lzmesh_enc.c +156/-38 over ac44f320)

- Span clean arm: outer qbr_run split. run=1 runs T9 gm main/tail
  verbatim (isrun checks kept). run=0 (default) drops run check,
  versions main on h1 (two loops), tails e7/e5/e3 (h3+h2 / h3).
- Flood clean arm: no run gate; h1-versioned main + e7/e5/e3 tails
  (pos0 guards + leg order + hashes + stores verbatim).
- Untouched verbatim: both trace arms (ho_trh), i5_direct fast path,
  r0/r1 peek legs, gate snapshot, parse call sites. T9 mechanism kept.
- Proofs in comments: run/trh/h1 parse-start snapshots (P5-HOIST);
  e7 == T9 gm (same min/edge formula); ranges partition by bounds;
  mid/tail i>=size-7 kills h1 leg incl flag check; [e3,end) no-op.
- Env coverage: H1=0 / RUN=2 / SLOT=0 arms all smoke IDENT 12/12
  (cold arms are T9-verbatim code paths, hot arms proven above).

## 2. MECHANISM (counts + PMU, no timing claims)

- Counts bed (copy-only rig, destructor dump, out bytes pins EXACT):
  mixed-L9 span 5823 calls main 108125 tail 4, flood 508 calls main
  131065 tail 4 (SPAN 108129 / FLOOD 131069 == mix9 census EXACT);
  text-L9 span 32083 calls main 229509 tail 0, flood 302 calls main
  262135 tail 0. run=0 h1=1 trh=0 trace=0 both. L1/L5 span/flood
  calls = 0/0 (reachability: i5_on == L9-only + catchup L9-gated).
- Cut volume: mixed runck 108129 + h1ck 239196 + tail-b 22 = 347347;
  text runck 229509 + h1ck 491644 + 0 = 721153. 100% predictable
  (loop-invariant predicates; isrun never called via short-circuit).
- PMU branch mode (xctrace CPU Counters, p22pmu recipe a4dc00c00,
  port_loop, taskpolicy-t0l0, 300 reps/side, out exact both):
  mixed 4619200 -> 4087867 br/rep (-11.50%), taken -10.17%;
  text 11392433 -> 10323400 br/rep (-9.38%), taken -9.22%.
  Text base 43.46 br/B == r6text9 post-T9 43.55/B (cross-check).
- Observed cut exceeds counts-predicted ~45% both cells (codegen:
  &&-chain + loop-layout effects). Direction + magnitude confirm
  insert-loop mechanism. Cycles quoted nowhere (load-36 box).
- otool: __text 245116 -> 247084 (+1968, +0.8%, versioning cost);
  bl 1062 -> 1062 (0 new calls).

## 3. BYTE GATE (LOCAL, fresh binaries)

- base: ac44f320 blob build (warn 0). new: b4379cbd tip (warn 0).
  Rebuild byte-identical to gated new-cli (cmp IDENTICAL).
- smoke 12/12 rc+bytes IDENT (mixed 87875/34181/32799/32708; text
  138269/82232/79704/79169; zeros 79/27/27/27). Env arms 36/36.
- FULL(17/0) 12784 DIV=0 (92.3s) | HOLD(4/17) 3008/0 | FRESH 3008/0.
- units (F2 recipe: clean + all + unit per mode, port_cli first):
  new default 1076/0, new scalar 1076/0 (true rebuild, flag in log);
  base default 1076/0, base scalar 1076/0. parity x2 first-hand.

## 4. TIMING PRESCREEN (Air M1, gated A/B, BENCH_LEVELS=951)

- Builds: scp base enc.c (tmp/ excluded from push) + pushed tree;
  make clean + full recompile both sides remote; enc.o x3 lines,
  warn 0 x2; md5 base ac44f320 vs new b4379cbd. Tree restored new.
- Slot: claimed first-come after matrix release (claim read-back);
  load1 1.44 at claim; Backblaze procs idle; remote outputs rm'd +
  verified 0 leftovers; slot released right after.
- ab1 (RUNS=5 REPS=5, n=25, 18 cells, gates 10/10 PASS, load
  1.20-1.26, rows 90/90, pin taskpolicy-t0l0): text-L9-enc +2.5%
  SEP (61.36 60.79-61.59 vs 62.92 62.50-63.18); mixed-L9-enc +0.7%
  OV (76.69 73.88-77.26 vs 77.21 74.49-78.13); L1/L5 enc OV
  (-1.8/+0.0/-1.6/-0.3); dec all OV ~0; zeros OV (floor artifacts,
  never quoted). 1 SEP-faster, 0 slower, 17 OV. No suspects.
- ab2 (same n=25, gates 10/10 PASS, load 1.18 flat, rows 90/90):
  text-L9-enc +2.6% SEP (61.30 60.99-61.56 vs 62.88 62.34-63.14);
  mixed-L9-enc +0.7% OV (76.27 74.03-77.12 vs 76.78 72.17-77.86);
  1 SEP-faster, 0 slower, 17 OV. 1 suspect-base (text-L1-enc run4,
  OV cell, noise-side, unquoted). 2/2 agree with ab1.
- Base medians converge with text9 ab2 opt (independent runs, same
  branches): text 61.36 = 61.36; mixed 76.69 vs 76.64 (0.07%).
- L1 HOLE CLOSED: 951 prescreen both runs from the start (the hole
  that helped kill mix9). L1/L5 cells all OV controls; span/flood
  unreachable there (counts 0 + i5_on proof, sec2).
- Local cmp.py recompute from pulled TSVs EXACT both runs (this
  file's numbers ARE the recompute; no remote-side verdicts used).

## 5. REDUNDANCY ANALYSIS (why HOLD, not KILL)

- R6 killed mix9 for 3 reasons: (1) 11-region i5 conflict, (2) L1
  hole, (3) redundant win (opt medians within 0.3% of text9).
- This revival: (1) solved (T9 skeleton kept, versioning added, no
  collision); (2) solved (951-gated from the start); (3) TESTED:
  mix9-unique cuts (run-version + h1-hoist + e-tails) carry +2.5/
  +2.6 SEP on text-L9 over SHIPPED text9, 2/2 runs. Same-branch
  convergence explained R6 (both stacks cut query+insert bulk);
  the residual IRA versioning is real but small and text-sided.
- Below bar + flagship OV = HOLD per ladder. S22 disposition for
  parent: close-as-HOLD (revival fully gated, alt-L9 evidence kept)
  or carry (text-side residual +0.3-2.6 stack material).

## 6. MAILBOX

- No QUESTION filed (port-side insert mechanism; counts + FULL +
  Air decide; r6-mix9 precedent: 0 Qs). answers/ re-checked before
  finalize: nothing addressed to r7-mix9rev. r7-memo unblocked.

## 7. FILES (this branch; local-only, never push)

- port/src/lzmesh_enc.c (R7-IRA +156/-38).
- tmp/byteexact/LANE-R7-MIX9REV.md (this file).
- tmp/r7mix9rev/{prescreen_full.py,smoke12.py,enc-base.c,
  {full,hold,fresh}/{summary.json,div.tsv},units-{default,scalar}.log,
  pmu/branch-cells.csv,prescreen/{build-base.log,build-new.log,
  build-base-md5.txt,build-new-md5.txt,cmp1-951.txt,cmp2-951.txt,
  ab1/,ab2/}} (binaries excluded).
- Scratch NOT committed (/tmp/r7mix9rev): counts rig + beds, PMU
  loopers/traces/xmls, base/new CLIs, Air driver, V1 ablation
  variant (built, byte-checked, PMU unrun -- slot released first).

## 8. REPRO (local)

- base: tmp/r7mix9rev/enc-base.c (= git show aa28097f8:port/src/
  lzmesh_enc.c, md5 ac44f320). variant: tip (md5 b4379cbd).
- `make -C port port_cli` (warn=0) then smoke12.py base-vs-new +
  prescreen_full.py tiers per sec3. PMU: p22pmu recipe + port_loop.
- Air: sec4 submits (prescreen remote, slot-claimed, clean-build
  verified, 0 leftovers). cmp.py local recompute.

## 9. APPLIED-HINTS

- LANE-R6-MIX9 862c9eb52 (IRA razor logic carried; WHAT was
  redundant: bulk insert splits == T9 splits within 0.3%).
- LANE-R6-TEXT9 4419c2875 (T9+QBR skeleton kept; coordinate rule:
  never re-collide same i5 bodies).
- LANE-R6-PARENT sec2b/3 (3 kill reasons; S22 reopen condition).
- LANE-R5-FLAGSHIP 04a59855b (QBR base: run-hoist, r0 legs).
- HINT-P23-DIRTY-SEARCH (MSH call-free legs; insert-side shape).
- HINT-R6-QBRNEXT (query shaves exhausted; store branches next;
  volumes sized: this lane beds the store-branch residual).
- HINT-R6-L1VIRGIN (L1 virgin path; L1-control design).

# LANE-R6-TEXT9 (R6-T9: peek-r1 + drain-split + gate-snapshot; SHIP-CANDIDATE)

lane: r6-text9 | base: lanes/lane-4 @208f2cdcd (verified rev-parse, drift 0)
branch: lanes/r6-text9 | box: LOCAL (bytes/counts) + Air (timing only)
TARGET: text L9 enc (#2, -75.6%) | style: caveman. fragments. numbers-first.

## 0. HEADLINE

- R6-T9: 1 file +317/-69 on QBR carry (port/src/lzmesh_enc.c). exact cuts:
  (a) peek_r1 fast legs (L9 relax1 peek rep+slot, QBR-r0 mirror);
  (b) flood/span trace-split + size main/tail split (pos0 guards verbatim);
  (c) direct fast path; (d) parse-top L9 gate snapshot (P5/P18 precedent).
- stack: QBR carry verbatim 2bdfac2fc (md5 f4d60b9a) + R6-T9 (md5 ac44f320).
  base md5 f4cc2699 (R4 pin). all deltas measured base-vs-tip cumulative.
- bytes GREEN: FULL(17/0) 12784 DIV=0 + HOLD(4/17) 3008/0 + FRESH(4/21)
  3008/0 = 18800 DIV=0. smoke 12/12 IDENT (e09 79169/32708 pins hold).
  units default 1076/0/6/6 + scalar 1076/0/6/6 = base EXACT x2. warn 0.
- mechanism: PMU retired branches text-L9 -23.78%/rep, taken -22.44%/rep
  (57.14->43.55 br/B). otool: 0 new bl (992 vs 997), r1 fns inlined.
  cost: __text +6824B (+2.9%, loop duplication). no local timing claims.
- timing (Air prescreen, gated A/B, n=25, levels 951, 18 cells):
  text L9 enc +10.6% SEPARATED (61.36 vs 55.51, bands apart);
  mixed L9 enc +14.3% SEPARATED (sibling mix9 cell, same L9 code);
  16 OVERLAP, 0 SEP-slower. recompute from TSVs EXACT.
- gap: text -75.6% -> -72.9% (F2 oracle pin 226.65; -2.7pp closed).
- verdict: SHIP-CANDIDATE (NEW=0 + units parity + 0 slower + 10.6>=5 bar).

## 1. WHAT WAS BUILT (port/src/lzmesh_enc.c +317/-69 over QBR carry)

- rep_best_r1 + slot_best_r1: L9 peek contract (u8 + pp+8<=size).
  elig/need/size/fused/head-fallback dead; r-fuse + EMPTY-fuse (QBR proofs);
  wb_ok holds (qq+8<=pp+7<size); huge-split runs stock relax=1;
  win_tier omitted (L9 caller reads tier only under level==5).
  call sites: r0have (pos+9<=size), hhave L9 arm, n2 (pos+10<=size).
  tail/!u8/L1/L5 run stock (L1/L5 arms byte-identical lines).
- i5_flood: ho_trh outer-split (trace arm stock verbatim) + size-split
  main [fup,gm) gateless / tail [gm,ins) gated. guards+stores verbatim.
- i5_span: same splits; qbr_run + h1 kept. i5_direct: fast path
  (!ho_trh && pos+8<=size). skipback untouched (text max lit-run 19,
  step>1 never fires there; zero text volume).
- gate snapshot: r6_u8/m4/t4lag/t4pd/t4peek/tcpr/zj4/wj4/o4/u3k sampled
  once at parse top (read-once cached = same values); L9 arms branch
  on locals. L1/L5 sites untouched. t4_sbduel left (sig change, tiny).

## 2. MECHANISM (counts only, no timing claims)

- R3 text-L9 self: flood 15.8 / peek-drain 13.4 / cur-query 12.9 /
  peek-query 8.8. QBR cut cur-query (-5.4% br, +1.6% text). R6-T9 cuts
  the rest: peek legs (~50% slot_best calls) + flood/span loops
  (~490k pos x 6 branches) + gate calls.
- PMU text-L9 300 reps/side, out=79169 both: branch 4.49339e9 ->
  3.42482e9 (-23.78%/rep); taken 2.05391e9 -> 1.59304e9 (-22.44%/rep).
- otool: __text 238292 -> 245116 (+6824, +2.9%); bl 997 -> 992 (-5);
  no outline r1/head_eq/flood/span/direct. icache cost, Air-approved.
- kills respected, untouched: h1-demote blanket (memo counterexample),
  F1 (0/24), duel-math (1.0%), store diets (P25-28), YF gate (verbatim).

## 3. BYTE GATE (LOCAL, fresh binaries)

- base: 208f2cdcd blob build (warn 0, f4cc2699). new: tip (warn 0, ac44f320).
- smoke 12/12 rc+bytes IDENT (text 138269/82232/79704/79169;
  mixed 87875/34181/32799/32708; zeros 79/27/27/27).
- FULL(17/0) 12784 DIV=0 (78s) | HOLD(4/17) 3008/0 | FRESH(4/21) 3008/0.
- units: default 1076/0/6/6, scalar 1076/0/6/6 (clean rebuilds,
  -DLZMESH_SCALAR=1 verified in log, warn 0); base 1076/0/6/6. EXACT.
  (QBR 1033 = stale-env artifact; F2 + r5-land-rerun + here = 1076.)
- scalar-redo note: first scalar `make unit LZMESH_SCALAR=1` did NOT
  rebuild (same binaries, log diff = build echoes only) -> discarded;
  canonical = make clean + make all + make unit per mode (F2 recipe).

## 4. TIMING PRESCREEN (Air M1, gated A/B, BENCH_LEVELS=951)

- builds: make clean + full recompile both sides (enc.o x3 lines,
  warn 0); md5 base f4cc2699 vs new ac44f320. claim-polled each submit;
  load1 1.40-1.45; Backblaze procs idle; remote outputs rm'd + verified.
- run (RUNS=5 REPS=5, n=25, 18 cells, all gate PASS, pin taskpolicy-t0l0):
  text enc L9 +10.6% SEP (55.51 55.12-55.69 vs 61.36 60.90-61.62);
  mixed enc L9 +14.3% SEP (67.02 vs 76.64); text/mixed enc L1/L5 OV
  (+0.8-2.3%, noise-side positive); all dec OV (+0.0-0.7%); zeros OV.
  verdicts: 2 SEP-faster, 0 SEP-slower, 16 OV. recompute EXACT.
- no second run: bar cleared 2x (10.6 vs 5.0) with 0 slower; bands apart.

## 5. KILLS + CLOSE-POINTERS (first-hand)

- SKIPPED (zero text volume): skipback split (lit-run cap 19, step>1 dead).
- SKIPPED (tiny): YF consumed-mark memset (8B/take), t4_sbduel snapshot
  (1 branch/duel, needs sig change), extend dispatch (scalar-correctness).
- NOTED: mixed-L9 +14.3% SEP rides this branch (sibling r6-mix9 owns
  mixed cell; parent sorts landing: this branch heals both L9 enc cells).
- NEXT: emit-side branch gap (P-lane); oracle MSH 1-cand shape (P23).

## 6. MAILBOX

- no QUESTION filed (no cell abandoned; all cuts exact-by-construction).
- answers/ re-checked before commit: nothing new since r5flag (consumed
  by QBR carry). sibling QUESTION-r6-mix1-1 = memo's job, not mine.

## 7. FILES (this branch; local-only, never push)

- port/src/lzmesh_enc.c (QBR carry +317/-69 R6-T9).
- tmp/byteexact/LANE-R6-TEXT9.md (this file).
- tmp/r6text9/prescreen_full.py + {full,hold,fresh}/{summary.json,div.tsv}.
- tmp/r6text9/units-{default,scalar}.log (1076/0/6/6 x2).
- tmp/r6text9/pmu/branch-cells.csv (PMU sums + deltas).
- tmp/r6text9/prescreen/{build-base.log,build-new.log,cmp-951.txt,
  GATE.log,ab bbase+bnew run TSVs/logs} (Air n=25; binaries excluded).
- scratch NOT committed (/tmp): loopers, traces, base tree, stock_enc.c
  (= `git show 208f2cdcd:port/src/lzmesh_enc.c`, R3 precedent).

## 8. REPRO (local)

- base: `git show 208f2cdcd:port/src/lzmesh_enc.c`. variant: tip.
- `make -C port port_cli` (warn=0) then prescreen_full.py base-vs-new
  (full/hold/fresh per sec3). PMU: p22pmu recipe (a4dc00c00) + port_loop.
- Air: sec4 submits (prescreen remote, claim-polled, clean-build verified).

## 9. APPLIED-HINTS

- ANSWER-r4-enc9text-1 (8.1 B/take drain cost; lit-run cap 19 -> skipback skip).
- ANSWER-r4-enc9text-2 (h1-demote load-bearing -> respected, untouched).
- F2 carry bd3929be1 (stores not bottleneck -> attacked queries/drains).
- QBR 04a59855b (carried verbatim; r0 proofs reused for r1; text +1.6 base).
- HINT-P23-DIRTY-SEARCH (call-free shape) + HINT-P24-PROVENANCE (diet kills).
- R3 enc9 kills + R5 memo census (peek==duels, no short-circuit).

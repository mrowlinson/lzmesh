# r14memo beds (r14-memo, tip 2c00ece7c; all /tmp-built, repo holds tables+scripts)

build: cc -O2 -Iport/include <loop.c> <enc.c> <dec.c> -o <bin> (warn 0 all).
loop = tmp/r13l0res/enc_loop.c verbatim. gcov: -c + -fprofile-arcs -ftest-coverage.
bytes: every variant IDENT m0/ck on all 6 cells (tL1 dd24/mL1 bf3f/tL5 9780/
mL5 a38a/tL9 b022/mL9 971b; m0 82232/34181/79704/32799/79169/32708).
excluded-regen: /tmp/r14memo/{enc_loop_*,*.s,*.gcov,*.sample} (recipes here).

## j4/J4TABLE.md — TRUE J4 census (instrumented, 3 encodes/cell, per-rep /3)

| cell | eval | m1short | wpins_eval | wpins_true | litok | distpass | backext | fire |
| tL1 | 34524 | 34524 | 0 | 0 | 3896 | 34522 | 3894 | 184 |
| mL1 | 5137 | 4859 | 278 | 278 | 1594 | 5137 | 1594 | 46 |
| tL5 | 32387 | 32387 | 0 | 0 | 338 | 32382 | 336 | 5 |
| mL5 | 5911 | 5726 | 185 | 0 | 523 | 5911 | 490 | 14 |
| tL9 | 31949 | 31949 | 0 | 0 | 299 | 31945 | 297 | 1 |
| mL9 | 5783 | 5600 | 183 | 0 | 496 | 5783 | 467 | 10 |
CLOSES R13 carry-2 (m1 clause ambiguity): gcov's "m1-body 3896/rep" was
misattributed (compiler reorder); TRUE m1 evals = 34524/rep tL1, ALL short.
wpins arm 0-dynamic on text; env default ON (278/278 TRUE mL1).
H5 differential tL1: 3 br/eval x 34524 = 103K = 2.2% text-br + -217 asm lines.

## g1/G1TABLE.md — caller split + n-histo + sample (per-rep)

caller: site1 (g1_emit 16310) = 0 ALL cells; site2 (p16_measure 17846) = 100%.
g1_emit NEVER runs on matrix (0 entries all cells). p16_measure 5/rep text, 3/rep mixed.
| cell | calls | n: <=64 <=256 <=1K <=4K <=64K | hist incs |
| tL1 | 20 | 1 2 3 6 8 | 79184 (n/call 3959) |
| mL1 | 12 | 0 1 5 4 2 | 33326 (2777) |
| tL5 | 16 | 1 0 3 4 8 | 70543 (4409) |
| mL5 | 12 | 0 2 3 5 2 | 30601 (2551) |
| tL9 | 16 | 1 0 2 7 6 | 69889 (4368) |
| mL9 | 12 | 0 2 4 4 2 | 30462 (2539) |
n<=16: 0 everywhere. gate-1024 keeps 95%+ prize (below-gate op share ~5%).
sample tL1 (2655): parse 57.6 / h3_split 9.0 / p16_emit 8.9 / h3_probe 8.1 /
g1_build 4.4 / p16_measure 3.2 / s3 0.8 / rank 0.6. g1 region 5.8%; hist-loop
34% of g1 leaves = 2.0% enc => 4lane 2-3x => +1.0-1.3 (floor 0.8 w/ noise).
parse leaves: h1_catchup 14623: 613 (23% enc) / u37_best 13951: 336 (13%) /
challenger 14250: 140 (5%) / J4-gate lines: 25 (0.9% => H5 = fetch diet).
H1 mirror spec: u35_lengths 8820-8865 (4-lane x4-unroll + tail + GATE 1024).

## span/SPANPROOF.md — asm-identity + exactness

variant: caller2-inline (hoist lo, drop retest) in /tmp copy. bytes IDENT 6/6.
cc -S -O2 whole-file: 77206 lines, ZERO diff vs tip (compiler VRP folds it).
span_hide: 0 bl (fully inlined, no outline sym). KILL verdict stands.
exactness: R0 L1-only by call-graph (u37_best 12292/12356 gates); p11_hide
gates pos; caller1 dead (sh1=0 all cells); hide-TRUE tL1 109 / mL1 3836 per rep.
mL1 hide rate 51% vs tL1 0.35% (rule load-bearing, kept in all variants).

## ml9/ — lazy peek-win census (mL9.lazy + tL9.lazy raw, 3 encodes each)

bins: len <=6/7-16/17-38/39 x dist <=19/<=256/<=4K/>4K x lit 0/1-7/8+.
wins 16.8% BOTH (mL9 937/5590, tL9 5373/31948 per rep). repcur=0 (E3 gate).
recon EXACT vs R2 duels (5590/31948). full 48-cell rows in the two .lazy files.
verdict: NO clean cut (wins reach len17-38); F4-analog DEAD (see ANSWER-r14-mL9-1).

## patch/ — rerun patchers (python, anchor-asserted, apply to tip enc.c copy)

ins_j4g1span.py (J4/g1/span census), lazy_peek.py (48-cell lazy), h5_rebase.py
(d4afc1676 logic), span_inline.py (caller2 diet). each: cp enc.c + patch + build.

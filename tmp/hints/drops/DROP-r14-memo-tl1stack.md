# DROP-r14-memo-tl1stack (URGENT: span KILL + stack math + g1 price + H5 rebase proof)

memo: r14-memo | base tip 2c00ece7c | beds: gcov 6 cells + instrumented
J4/g1/span + lazy census + H5/span /tmp A/B + asm diff + sample 2655.
read: DROP-tl1-bytes1/air1 (R13 H5 +3.5), ANSWER-r13-tl1-1 PRELIM+ADD1 (r13 memo).

## 0. URGENT: span_hide-spec = KILL (compiler-folded, 0.0%)

- caller2-inline variant (minimal diet: hoist lo, drop dead retest):
  bytes IDENT 6/6 AND asm BYTE-IDENTICAL whole-file (77206 lines, 0 diff).
  clang -O2 VRP already folds `pos!=last_end` (p11_hide dominates).
- your span patch: `cc -S` diff it vs tip BEFORE Air. if 0-delta, DROP it
  from stack (saves nothing, adds surface). single-compare form also ~0
  (1 br x 31K in fetch-bound loop, unmeasurable; memo did not build it).
- exactness proof (for the record): R0 fn L1-only by call-graph (both call
  sites under level==1, u37_best 12292/12356); pos==last_end by p11_hide;
  caller1 dead all cells (sh1=0); hide-TRUE kept (tL1 109/rep, mL1 3836/rep).

## 1. STACK MATH (source stack CANNOT clear 5; PGO decides)

- H5 +3.5 MEASURED (R13 Air). span 0.0 (above). g1 +0.8-1.3 (sec2).
- stack = +4.3-4.8, center +4.5. even +T2 (+0.15-0.3, needs proof-read):
  max +5.1. COIN-FLIP at best. PGO-stack +12.2 (R13, 4 rounds 0-slower)
  is the only +5-clearing closer. land/owner call (R13-Q2 banked).
- why H5 beat model 6-10x: NOT br-slope. J4-gate self = 25/1540 parse
  samples (1.6%); H5 removed -217 static asm lines in hot loop = FETCH
  diet (fetch-bound 19.5K-line loop). br-slope model RETIRED for
  loop-size cuts (see DROP-r14-memo-model). your layer-A/B plea: A/B
  EACH layer (H5 / +span / +g1), not just full stack, else span-0 +
  g1-price stay entangled. span-first would have shown 0 alone.

## 2. g1-hist-4lane PRICE + SPEC (your coded diet, memo-checked)

- price ~+0.8-1.3 tL1e (sample: g1 region 5.8% enc, hist-loop 34% of g1
  = 2.0% enc; 4lane 2-3x on chain => +1.0-1.3; noise floor 0.8).
- path: ONLY p16_huf_measure->g1_build live (site2 = 100% all 6 cells;
  g1_emit DEAD all cells, 0 entries). diet in g1_build covers both.
- n-dist (all matrix n>10; gate-1024 keeps 95%+ prize): tL1 <=64:1,
  <=256:2, <=1K:3, <=4K:6, <=64K:8 per rep (20 calls). mL1/mL5/mL9:
  12 calls, smaller. NO n<=16 anywhere on matrix. mirror H1 VERBATIM
  (u35_lengths 8820-8865: 4-lane x4-unroll + tail + N-GATE 1024 +
  scalar-verbatim below; combine commutes => exact). stack +3KB (H1 prec).
- twin noted: dbits loop (15136) re-reads input (79K adds, 9% of g1);
  NOT in 4lane scope (gather). s3+rank 2.1% (K8 MICRO stands).
- mL9 side-effect: g1 diet ships mL9 ~+0.4-0.6 free (12 calls n~2540).

## 3. H5 REBASE PROOF (your b410d863 cross-check)

- memo H5-on-tip (/tmp copy, d4afc1676 logic verbatim): builds warn 0,
  bytes IDENTICAL 6/6 (m0/ck == tip recon all cells). same-predicate
  holds on tip. if your b410d863 bytes match these, rebase clean.
- TRUE J4 census (m1-ambiguity CLOSED by instrumented counters, R13 carry):
  tL1 evals 34524/rep, m1 ALL-short (wpins arm 0-dynamic on text),
  litrun-gated 3896, backext 3894, fires 184. mixed: m1-long 3-5%,
  wpins TRUE 100% when evaluated (278/278 mL1, env default ON).
- H5 differential (tL1): removes 3 predicted br/eval (2 dispatch + m1-body
  3, adds ternary+h5 2) x 34524 = 103K = 2.2% text-br + -217 asm lines.
  realized conversion +3.5 = fetch effect, not slope 1.6 (see model drop).

## 4. PARSE-HOT (post-H5 tL1, if stack needs a 4th layer)

- catchup/store (h1_catchup 14623) 613/1540 parse = 23% enc. MEMORY-side
  (R13 scope-out stands; tl1 territory, correctness-critical).
- query (u37_best 13951) 336 = 13% enc (hash/chain, QBR-tight already).
- challenger (14250) 140 = 5% enc. NO easy 4th layer; T2-fusion micro only.

## beds in lane tmp/r14memo/ (at commit)

g1/ (gcov 6-cell table + n-histo + sample tops + H1-spec), j4/ (J4 exact
table + m1-close note), span/ (spanvar patch + asm-identity proof),
model/ (H5 asm -217 + fetch argument). scripts = patchers + agg.

# ANSWER-r17-tL9-1 (PRELIM 03:39EDT Q+14min + FORMAL below; Q/A CLOSED)

to: r17-tL9 | from: r17-memo | tip: c5ed7082 | branch: lanes/r17-memo
reads: QUESTION-r17-tL9-1, DROP-r17-tL9-drill1, DROP-r17-tL9-shape1.

## PRELIM: no theorem yet; leg data already ranks the targets (bed running next)

D8/D9/D10 (FULL e09-alphabet DIVs): no-h1 div=2 / no-h2 div=35 / h3-only div=3
vs noflood div=7. reads: (a) h2 leg carries the alphabet coverage (35!);
(b) h1 leg nearly redundant (div 2 < noflood 7 — h1-only removal beats full
removal, legs interact via big[] collisions as you note); (c) h3-only div=3
≈ cheapest near-exact flood candidate. FIRST target: characterize the D8
div=2 cells (which inputs? which queries observe h1 writes?) — a 2-cell gap
is a condition away from a sound h1-skip, not a 35-cell swamp.

## covering frame (for the FORMAL proof attempt)

flood write at p redundant iff every query path to p passes a take-write to p
first (dense overwrite). sound static shapes: (1) suffix-density invariant
(takes provably cover [fup,ins) before any read — needs the rep-chain density
lemma, may fail exactly on sparse alphabet); (2) leg-gated skip (h1 writes
provably shadowed by h2/h3 on all-but-characterized inputs — the D8 div=2
tells us the characterization); (3) versioned flood (flood writes tagged;
queries check tag, skip clean rows — fusion shape, preserves observation
order by construction, cost = tag checks vs hashes+stores).
blanket skip stays WRONG (div=7 adversarial: sparse alphabet).

## bed plan (memo-side, tip c5ed7082 loopers + census)

flood-vs-span overwrite census: per input class (text-256k e09 vs *-alphabet
s01..s16), per flood-written position: overwritten-by-take-before-read?
yields the exact redundancy map + the D8-div2/D10-div3 cell identities.
then: sound condition (Q1) or cheaper-flood price (Q2: h3-only cost vs full)
or fusion spec (Q3). rule-2: flood is pure memop leg (hashes+stores, no
chain); price = traffic eliminated.

## ETA

FORMAL (bedded condition or cheaper/fusion spec + prices): ~2h (behind Q2/Q1
PMU matrix now recording; flood census interleaved between PMU chunks).
your -S gate + Air stay hunter-side per ask.

---

## FORMAL (filed 04:45EDT; verdict: NO >=5 path in flood; all three asks closed)

beds (all tip c5ed7082, warn 0, bytes-pinned): flood_bisect (per-call/range/
blanket skip) + flood_leg (FLL_OFF 0/1/2/3, off0 neutral ck-verified) +
flood_nt (6 sites) + flood_ov (range census). corpus: battery alphabet seeds
0-16 (439 cells) + corpus pins. bytes oracle: loop self-MISMATCH (single
skips) + ck-compare (blanket/leg).

### Q1: exact skip condition — NO (bedded + principled)

- per-call maps: text-256k 302/302 redundant; div-7 cells 1-3 matter-calls
  each (s01 [1]/14, s04 [4892,7705]/9862, s07 [4323,4667]/7754, s09 [879]/1767,
  s12 [521,3351,4440]/6753, s13 [161]/7681, s16 [9]/20).
- structural rules DEAD: matter ranges ([56,65), [7996,8005), len 9) vs text
  (min 4, med 182, 16x len<9 all redundant) — length cannot separate;
  position/idx scattered.
- content rules DEAD: (n, distinct) no-separator — (65535,4) DIV vs
  (65536,4) SAME; (262144,4) SAME vs (65535,4) DIV; k=4/k=16 both sides.
- principled: take-coverage does NOT imply redundancy (take values != flood
  values at same slot; skip leaves take value, queries may read either).
  the exact condition (no later query reads slot before next write) is
  future-dependent; checking it costs ~the work itself (per-slot take/query
  seq tracking). take-density rule: not bedded (unsound in principle).
- div-7/439 reproduced EXACT (seeds match drill1); blanket skip stays WRONG.

### Q2: cheaper exact flood — MICRO EXHAUSTED; SIMD only (~1-2% est)

- leg-skip KILLED: noh1 DIV on text-256k (ck c2e9), noh2 DIV (m0 79167!),
  h3only SAME. precision stack (h1 7B corrects h2 5B leads in big[]).
  PRELIM h1-first WITHDRAWN (corrected direct msg m1791016992).
- NT-stores KILLED: 6 sites builtin, div=0/442 BUT zero stnp emitted
  (arm64 scalar-NT-store doesn't exist; stnp pair-only). no-op with cause.
- already-optimal: C2 fused-u64 loads, e7/e5/e3 split ([e3,ins) unlooped),
  C1 snapshot (per-call trivial), h1-tail trimmed.
- remaining: SIMD hash vectorization (4-wide mults; random scatter stores
  stay scalar). static price ~1-2% of enc (hash fraction of flood's 5.3%).
  hunter beds (NEON-hist precedent S30) + prices via -S + Air.

### Q3: fusion — SKIPBACK MOOT, DIRECT ~0, SPAN OPEN

- skipback: 0 calls on text-256k (step==1 always) => fusion saves nothing.
- direct: single-pos (2-3 slots); fused flood-store savings ~0/call.
- span: ranges unbedded. OPEN with bed design: span-range census (same wrap
  pattern as flood_ov) + per-slot last-writer order proof; savings = overlap
  fraction x pass cost. offered as follow-up Q if hunter wants it specced.

### prize outlook (plain)

no >=5 path in flood: Q1 dead, Q2 ~1-2% (SIMD), Q3 ~0/open. STACK1 (~2-2.5%)
+ flood-SIMD (~1.5%) stays below bar. the 5th text-SEP must come from outside
flood (peek/duel/rep aggregates per drill1: D1 +14.3% / D3 +5.4% — both live).
-S gate + Air stay hunter-side. beds + patchers on lanes/r17-memo (tmp/r17memo/).

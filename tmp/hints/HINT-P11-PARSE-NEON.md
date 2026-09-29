# HINT-P11-PARSE-NEON (p11-memo, own-source + P3/P4 lessons — parse side)

BUILDS ON: HINT-P10-MF-L9 (F1/F2/F3 now killed — see HINT-P11-STORES
K1). This memo scopes what is LEFT: parse-top efficiency + the
scalar-vs-NEON verdict with distributions. Wall: own source
@2ebb15d6 + own beds + in-tree precedent. No Air compute.

## P1. PARSE TOP IS SMALL (do not lead here)

HOTSPOTS-P7 H2 split: u37_best 2-10% of enc; rep probes are 2B/4B
head compares (cheap); flood/direct/span dominate (20-41%/<=16%).
Parse-top beds rank AFTER every D5 store bed. Two bounded items:

- P1a cuts scan (:12580): `while (nh<ncut && pos>=cuts[nh]) nh++`
  is O(ncut) PER POS + J4 backtrack arm. Bed ncut distribution on
  bench+full; if ncut<=2 everywhere => DEAD. Else pointer-carry
  (cuts sorted; pos monotonic except J4 step-back-1) — branch-only.
- P1b i4_tier redo (e05): 192048 calls = full cascade recompute
  after EVERY n1 hit (P4 sec, 0.5/query). Cache tier across the
  peek? takes-risk (tables mutate between calls); BED-ONLY: count
  calls where (big,small) unchanged since last tier at same pos.
  Expect ~0 (stores interleave) => likely DEAD; 1 bed to confirm.

## P2. NEON: CLOSED (P3 lesson applied, numbers cited)

- P3-N2 post-mortem (LANE-P3-PARENT): 98% of copies n<16, NEON
  covered 5.5% of copy-bytes; 10-20% prediction DEAD. Mandate: no
  blind NEON on unmeasured distributions.
- P4-N3 applied it (LANE-P4-N3): distributions first, scalar
  fail-fast shipped, ZERO vector loops — correct call (P4-PARENT).
- Extend (only shipped NEON, P3-N1 16B path): P4 measured 393426
  extends, avg 7.3B, len>=16 only 414 (0.1%). N1 wins via per-call
  collapse (1 NEON iter vs 7 scalar), NOT long-match throughput.
  Nothing left: shortening the scalar tail further is sub-1%.
- heq widths are 3/5/6/7B (h3/h2/S2/h1) — single word-load +
  compare each (P5-W3). Vectorizing heq = N2-repeat (setup >>
  1 compare). NO-GO by construction; no bed needed.
- Flood/span/store loops: serial verdicts + data-dependent skips
  (HOTSPOTS-P7 H2: "walk NO (serial pos/step)"). NO-GO.

VERDICT: no new NEON anywhere on the enc path. Re-bed
extend-length ONLY if a parse change shifts the distribution
(cheap: 1 counter; gate, not project).

## P3. SCALAR SHAPES LEFT (all branch/traffic micro, takes-gated)

- D5b version-stamp vis[] (HINT-P11-STORES): biggest scalar item.
- D5c verdict hoist: integer preconditions above heq.
- Cut-gate 4-8% (e01, H2 split): fold into P1a bed.
- rep-path: rep_best already head-compare-first; extend only on
  verify. No fat (~0 expected; do not bed without new evidence).

## ORDER

1. D5 store beds first (STORES memo). 2. P1a (1 bed, likely DEAD).
3. P1b (1 bed, likely DEAD). 4. P2: nothing — closed, cite this.
Parse-side expectation: 0-2% unless D5b lands (it is store-side).

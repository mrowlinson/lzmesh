# DROP-r20-memo-simd1 (SIMD exactness: KILLED structurally, both cells)

memo: r20-memo | rig: loop_simd v2 (i5_span + i5_flood arm-trip split +
h1-main per-leg d1..d4 collision census + C1 fires), warn0, bytes EXACT
both cells. base H9 3fec8aa3. n=3enc; per-rep /3.
note: v1 mis-targeted g6_store (dead on L9: 0 trips) — owned, scrapped;
v2 instruments the real hot loops (i5_span/i5_flood always_inline mains).
corroboration: span h1m 229509 text / 108125+4tails mixed == census1
EXACT; flood fh1m 262135 / 131065+4tails EXACT; span calls 5823 mixed
EXACT (Q-r19-mL9-1); flood calls 508 mixed EXACT.

## arm split (trips/rep): 100% hot h1-main

span: calls 32083 text / 5823 mixed, ALL hot+h1; trh/run/noh1 0; tails
~0 (mixed e5/e3 2 each). flood: calls 302 / 508, ALL hot+h1; tails 0;
C1 restores 239 / 1203 fires/rep (pos0 snapshot path live).
per-iter kernel (both mains): 1 u64 ld + h3 (u32 mul+shr) + h2/h1 (u64
mul+shr each) + 3 scattered u32 stores. store-only (no table reads):
flood C1 proof (R8 comment) + span code read confirm no intra-pass
query observes mid-pass tables.

## collisions (same slot, ins-distance d; upper bound): text clean, mixed 52%

text span (/rep): h1 d1 0 / d2 0 / d3 3 / d4 17; h2 d1 0 / d2 0 / d3 25 /
d4 187; h3 d1 17 / d2 28 / d3 427 / d4 833 (<=0.36%). flood mirrors.
mixed span (/rep): h1 d1 56087 / d2 55990 / d3 55893 / d4 55796 (~52% EVERY
d!); h2/h3 same ~52%. flood mirrors (~52%). cause: zeros runs (h1h2
identity: w8=0 => all slots 0, every pair collides; values differ
i,i+1,.. => last-must-win).

## kill (5 independent bars, any one fatal)

1. u64-mul legs NOT NEON-native: h1/h2 need 32-bit decomposition (~4-6
   instrs/leg/4-wide) or stay scalar; only h3 (u32) vectorizes clean.
2. transfer floor swamps saves: 4 iters need 4 scalar u64lds (overlapping
   bytes, no single vector load) + 4 mov-to-vec + 12 umov slot extracts
   ~= 20+ instrs to save 3 mults + ~9 ALU. net negative by construction
   (confirms + extends tL9 naive-h3 static read to all legs).
3. 12 scattered u32 stores stay scalar (no NEON scatter): the dominant
   cost is unmoved.
4. mixed needs per-batch last-wins reduction (52% collide): conflict path
   is the COMMON case in runs, eats the gain where volume lives.
5. text nearly clean (<=0.36%) but FULL-correctness still needs the
   conflict path (FULL corpus contains runs/zeros cells): check cost on
   every batch, fires ~0. pays nothing.
ceiling reprice: 1-2% (tL9 sketch) => <=0 (negative likely). expert-SIMD
DEAD as a family: no ticket, no hunter build. bytes-first moot.

## consumes

QUESTION-r20-mL9-1 Q1 (SIMD leg bedded) | LANE-R19-TL9 sec3 (naive-h3
static + 1-2% sketch priced here) | DROP-r19-memo-census1 (iters
corroborated) + h1h2 (zeros-run mechanism reused) | STATUS-r20-tL9 hb1
(SIMD-iff-needed routed: NOT needed).

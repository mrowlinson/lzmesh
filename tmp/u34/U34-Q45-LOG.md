# U34-Q45-LOG — Q45-SEEDSENS (deep-zone seed-structure: threshold vs scattered)

## Inputs (READ-ALLOW only)
- Q44 log: READ. Verdicts ADOPTED WHOLESALE (G-ROW364/G-ROW509
  REFUTE by existence; 4 deep fires 7004-s9, 7005-s9 sav13 dc3/2
  PRE + 8165-s8 sav127, 8167-s8 sav73 dc3/2 TAILCOMP; CAL 8/8
  sav 3,3,10,10,10,10,14,14 dc2/1 + 7000 0/2; H-FFC strengthened;
  218 probes / 436 encodes).
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ (S3.11 d=(8<<sb)+low3+8*suffix-7,
  (sym,suf) addressing). Rest of spec NOT used. Nothing else read.
- Partial Q45: CHECKED — absent (fresh run). No commits.

## Candidates (Q45 scope)
- Q44-REPRO: 4 deep fires reproduce under same forge (7004-s9,
  7005-s9, 8165-s8, 8167-s8).
- SS-THRESH: seed-threshold — firing seeds form contiguous block;
  numerical neighbors of s9/s8 also fire (per-cell + global).
- SS-SCAT: seed-scattered — fires isolated; neighbors dead;
  longest firing run =1; no seed interval fires jointly.
- H-FFC (adopted): context-dependent class; predicts same-seed
  cross-d clusters can recur (s9/s8 pattern) without threshold.

## Method (0xE05, L=16, fire = dc_t>dc_c OR sav>=2)
- PRE (7004/7005): raw = PRE(256B b'ABCD'x64) + A(d) + B(A[:16]);
  ctrl Bc=B^0x5A; pos2=256+d. TAILCOMP (8165/8167): raw = A(d) +
  B + TAIL(512B b'ABCD'x128); pos2=d. Per Q44 GAP-ROW9a/b.
- RNG (FORGED Q45): random.Random(seed*1000033 + d*1013 + 7),
  A = bytes(r.randint(0,255) for _ in range(d)). Variant search
  PROVED randint/randrange (9-bit _randbelow path) reproduces Q44
  4/4 exact; randbytes/getrandbits8/randfloat give 0/4 with CAL
  still 8/8 (CAL insensitive to RNG + PRE/TAIL pattern).
- Sweep: seeds 1..50 per cell (covers +-5 neighbors of s9/s8 plus
  wide field); CAL 9,57,121,249 x s1,2 + 7000 x s1,2 PRE.

## Batches (210 probes x2 = 420 encodes; quota >=400 MET)
- CAL-GOOD 8/8 fire (sav 3,3,10,10,10,10,14,14; dc 2/1 throughout;
  IDENTICAL to Q43/Q44). CAL-HOLE 7000 0/2 (sav0 dc1/1). Rig exact.
- 7004 PRE 2/50: s9 sav13 dc3/2 (Q44 REPRO) + s15 sav13 dc3/2 (NEW).
  Near +-5 of s9: [9] only (1 near / 1 far); longest run 1.
- 7005 PRE 1/50: s9 sav13 dc3/2 (Q44 REPRO). Near: [9]; far 0; run 1.
- 8165 TAIL 3/50: s8 sav127 dc3/2 (REPRO) + s15 sav71 dc3/2 (NEW) +
  s41 sav75 dc3/2 (NEW). Near +-5 of s8: [8] only (1 near / 2 far).
- 8167 TAIL 1/50: s8 sav73 dc3/2 (REPRO). Near: [8]; far 0; run 1.
- GRAND (verdict-bearing): 210 probes, 420 encodes, 15 fires
  (8 CAL + 7 deep). Forge overhead (non-verdict): wrong-RNG sweep
  210 probes + neighbor re-run 200 probes + variant/key search 128
  probes — mechanism-finding only, excluded from quota count.

## Findings
- Q44 4/4 reproduce EXACTLY (same sav/dc): forge closed; randint
  stream is Q44's stream. Depths: 7004 4%, 7005 2%, 8165 6%,
  8167 2% — deep zones CONFIRMED (1-3 escapes per 50).
- No threshold anywhere: longest firing run =1 in ALL 4 cells;
  all numerical neighbors of s9 (4..8,10..14 exc s15) and s8
  (3..7,9..13) DEAD; s15/s41 far outliers, not block edges.
- Scattered CONFIRMED: 7 deep fires across 200 probes, each
  isolated (min gap 6: s9->s15 in 7004; s8->s15 gap 7 in 8165).
- 3rd same-seed cluster: s15 fires in BOTH 7004 (PRE sav13) and
  8165 (TAIL sav71) — same RNG stream index escapes two distances
  / two constructions, mirroring Q44 s9 (7004+7005) + s8 (8165+
  8167). Per-seed content phase, not (sym,suffix) legality.
- PRE/TAIL pattern-insensitive (ABCD vs 0123 both 4/4 with randint);
  RNG-stream-sensitive (randint 4/4 vs getrandbits8 0/4). Deep-zone
  escape rides A-content phase, not framing pattern.

## Verdicts (Q45 legs + adopted Q44)
- Q44-REPRO: CONFIRM 4/4 exact (sav 13,13,127,73 dc3/2).
- SS-THRESH (global + per-cell 7004/7005/8165/8167): REFUTE —
  longest run 1 all cells; +-5 neighbors dead (near=1=self only).
- SS-SCAT (global + per-cell): CONFIRM — 7/200 isolated fires,
  gaps >=6, no joint interval.
- H-FFC: SUPPORTED, strengthened (s15 cross-d/cross-construction
  cluster = 3rd same-seed escape; content-phase mechanism).
- G-ROW364 / G-ROW509 / H-OFF0 / O-UP / O-DN / G-SYM / G-SUF363 /
  G-ROW363 / G-PER8 / S-STRIDE2/4 / W-8K-HARD / W-8K-SOFT-monotonic
  / W-8K-SOFT residual / H-FF0 / P-class / R-011 / F-RE + C-v8 /
  S3.11 standing: ADOPTED from Q44 unchanged.
- No fixed-ban candidate OPEN; no seed-threshold candidate survives.

## Gaps -> Q46 candidates
- Q43/Q44 gap list carries over intact (8188..91, 7009..15,
  7129..7900 census, 8177..81, Q42 single-leg reseeds, sb10/11
  interior, sb6/sb8 deep-interior stride legs, hole-depth seeding,
  16376/16377 + 32760/top edges, F3 TAIL-olen plateaus).
- NEW: s15-phase anatomy — what content property of randint stream
  s15 escapes both d=7004 (PRE) and d=8165 (TAIL)? A-content audit
  (compressibility / alignment / periodic collision) + s15 reseed
  across Zone A/B census cells.
- NEW: s41 (8165-only) singleton — wide-seed tail rate; extend one
  cell to s1..100 for tail-depth estimate.
- No commits. Q45 own counts: 210 probes / 420 encodes (quota MET).

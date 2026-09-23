# U34-Q46-LOG — Q46-DISTSTR (distance-structure of the 7 scattered fires)

## Inputs (READ-ALLOW only)
- Q45 log: READ. Verdicts ADOPTED WHOLESALE (Q44-REPRO
  CONFIRM 4/4; SS-THRESH REFUTE run-1/neighbors-dead;
  SS-SCAT CONFIRM 7/200 isolated; forge RNG=randint
  CAL-8/8; H-FFC strengthened by s15 cross-d cluster).
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ (S3.11
  d=(8<<sb)+low3+8*suffix-7; sb9 spans 4089..8184,
  d_max(9)=8184, sb10 starts 8185 — edge inside 8165
  sweep range). Rest of spec NOT used. Nothing else read.
- Partial Q46: CHECKED — absent (fresh run). No commits.

## Candidates (Q46 scope)
- Q45-REPRO-center: 7 Q45 fires reproduce at sweep centers
  (off=0) with exact sav/dc.
- DIST-CLUST: d-sweep fires cluster in contiguous distance
  blocks (distance-driven structure).
- DIST-UNIF: fires uniform-random across +-20 (no d-structure).
- H-OFF0-EDGE: fires associate with band edges (sb boundary
  8184/8185, stripe low3 edges 0/7).

## Method (0xE05, L=16, fire = dc_t>dc_c OR sav>=2)
- Forge = Q45 verbatim: random.Random(seed*1000033+d*1013+7),
  A=bytes(randint(0,255) x d); PRE (7004/7005): pre+A+B /
  pre+A+Bc, B=A[:16], Bc=B^0x5A; TAILCOMP (8165/8167):
  A+B+TAIL / A+Bc+TAIL. NOTE: RNG key includes d, so A-content
  differs per sweep step (confound logged, not removed).
- 7 sweeps (one per Q45 fire): d0+-20, seed fixed at firing
  seed: (7004,9,P) (7004,15,P) (7005,9,P) (8165,8,T)
  (8165,15,T) (8165,41,T) (8167,8,T). 41 probes each.
- CAL: 9,57,121,249 x s1,2 + 7000 x s1,2 PRE (Q45 deck).

## Batches (297 probes x2 = 594 encodes; quota >=400 MET)
- CAL-GOOD 8/8 fire (sav 3,3,10,10,10,10,14,14 dc2/1,
  IDENTICAL Q43/Q44/Q45). CAL-HOLE 7000 0/2 (sav0 dc1/1).
- SWEEP (7004,9): 16/41. Blocks: 6984-6988, {6994},
  {7004 sav13 dc3/2}, {7005 sav13 dc3/2}, 7009-7016 (8-run).
- SWEEP (7004,15): 16/41. Blocks: 6984-6988, {6997 sav13
  dc4/3}, {7001 sav13 dc3/2}, {7004 sav13 dc3/2}, 7009-7016.
- SWEEP (7005,9): 15/41. Blocks: 6985-6988, {6994},
  {7004}, {7005 sav13 dc3/2}, 7009-7016.
- SWEEP (8165,8): 25/41. Blocks: 8145-8157 (13-run, gap
  8158), {8159 sav48}, {8165 sav127 dc3/2}, {8167 sav73
  dc3/2}, 8177-8185 (9-run across sb9/sb10 edge).
- SWEEP (8165,15): 22/41. Blocks: 8145-8157 (gap 8151),
  {8165 sav71 dc3/2}, 8177-8185 (8181 sav71 variant).
- SWEEP (8165,41): 23/41. Blocks: 8145-8157 (8156 sav70
  dc3/2 variant), {8165 sav75 dc3/2}, 8177-8185.
- SWEEP (8167,8): 25/41. Blocks: 8147-8157, {8159 sav48},
  {8165 sav127 dc3/2}, {8167 sav73 dc3/2}, 8177-8187
  (11-run across sb9/sb10 edge).
- GRAND: 287 sweep probes + 10 CAL = 297 probes /
  594 encodes; 142 sweep fires (8 CAL extra).

## Findings
- Centers 7/7 EXACT (sav 13,13,13,127,71,75,73; dc3/2
  exc 7004-s15-repeat): Q45 forge closed on d-axis too.
- BLOCKS, not scatter: longest runs 13 (8145-8157), 11
  (8177-8187), 8 (7009-7016, FULL stripe suf365 low3 0-7),
  9 (8177-8185); dead gaps 5-9 wide between (6989-6993,
  6995-7003, 7006-7008, 7017+, 8158-8164, 8166, 8168-8176).
  142/287 (~49%) in tight blocks.
- TWO CLASSES split by seed-sensitivity: BAND cells
  (sav9 dc2/1 69xx; sav56/49/156/149 dc2/1 81xx) are
  IDENTICAL across seeds s9/s15 (69xx) and s8/s15/s41
  (81xx) — distance-driven, content-blind DESPITE d-keyed
  RNG. DEEP cells (sav13 dc3/2+ 69xx; sav127/73/71/75/
  70/48 dc3/2 81xx) move with seed — content-phase.
- Seed-sensitive stripes localized: suf363/364 (6993-7008;
  singletons 6994/6997/7001/7004/7005) flanked by
  seed-blind stripes 361/362/365; suf509/510 zone
  (8158-8176; 8156-var/8159/8165/8167 + dead 8166)
  flanked by blind blocks 8145-8157 / 8177+.
- sb9/sb10 edge 8184/8185 TRANSPARENT: 8177-8187 fires
  continuously across it (sav149 both sides; suf511 lb7
  -> sb10 low3 0 suf0). No edge step, no edge gap.
- No low3-edge association: full 0-7 stripes fire (suf365
  8/8; suf507 8/8); singletons sit mid-stripe (low3 1,3,
  4,6) as often as edges.
- Cross-fire: (8165,s8) sweep hits 8167 sav73 = Q45
  8167-s8 signature; (8167,s8) sweep hits 8165 sav127 =
  Q45 8165-s8 signature. Deep cells seed-locked, d-local.
- 8166 dead in ALL 3 covering sweeps (s8 x2, s15/s41 in
  range); 7000-hole dead again (CAL + inside dead gap).

## Verdicts (Q46 legs + adopted Q45)
- Q45-REPRO-center: CONFIRM 7/7 exact sav/dc at off=0.
- DIST-CLUST: CONFIRM — contiguous blocks (runs 8-13),
  ~49% rate in blocks vs 0% in gaps; seed-blind BAND
  stripes prove distance-driven structure.
- DIST-UNIF: REFUTE — block/gap alternation, full-stripe
  runs, dead gaps >=5; nothing uniform on d-axis.
- H-OFF0-EDGE: REFUTE — blocks are stripe-interior/full-
  stripe, not edge-seated; sb9/sb10 boundary crossed
  seamlessly (fires both sides, same sav); no low3 0/7
  association (mid-stripe singletons + full-stripe runs).
- SS-SCAT (Q45, seed-axis): STANDS — no conflict: seed-axis
  scatter (7/200) and d-axis blocks coexist; axis-dependent
  structure (DEEP class seed-scattered AND d-clustered).
- H-FFC: SUPPORTED, refined — DEEP class (dc3/2+) is the
  context/content-phase class; BAND class (dc2/1) is its
  content-blind complement. Two-class model replaces 1-dim.
- G-ROW364 / G-ROW509 / O-UP / O-DN / G-SYM / G-SUF363 /
  G-ROW363 / G-PER8 / S-STRIDE2/4 / W-8K-HARD / W-8K-SOFT /
  H-FF0 / P-class / R-011 / F-RE + C-v8 / S3.11 standing:
  ADOPTED from Q45 unchanged. H-OFF0 (general): WEAKENED —
  edge-proximity leg refuted; non-edge residue (if any) OPEN.

## Gaps -> Q47 candidates
- Band-block extents: where do 7009-7016, 6984-6988,
  8145-8157, 8177-8187 blocks start/end? (extend sweeps to
  +-60; find block edges + next gaps).
- Stripe census: which suf stripes in sb9 are BAND-blind
  vs DEEP-sensitive vs dead? (stride-8 d census, 2 seeds).
- 8166 triple-dead + 7000-hole: reseeds (s1..50) to test
  absolute-hole vs deep-tail.
- s41-8156 (sav70) / s15-8181 (sav71) variants: seed-flip
  anatomy of a BAND cell going DEEP-signature.
- d-keyed-RNG confound removal: fixed-A sliding-window
  construction (vary d with IDENTICAL A prefix) to isolate
  pure distance effect from content phase.
- Q43/Q44/Q45 gap lists carry over (8188..91 now PARTIALLY
  covered 8185-8187 fire; 7009..15 CLOSED=band-block 8/8;
  rest intact).
- No commits. Q46 own counts: 297 probes / 594 encodes.

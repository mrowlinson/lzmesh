# U34-Q53-LOG — G8-H3 LEG-1: length-skew sweep (NEW TARGET, S3.11 closed)

## Inputs (READ-ALLOW only)
- Q52 log: READ. Verdicts ADOPTED WHOLESALE
  (no relitigation; MID tier = fresh-seed
  control s45/s46).
- oq.py: READ + RAN (encode + parse_comp
  only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ. S6.7
  maxDistance filter (length x distance
  interaction exists in-spec) + S6.6 far-
  window scale + S7.3 economic floors =
  motivation: does the S3.11 map skew with
  input LENGTH? Rest NOT used.
- Nothing else read. No commits.

## Candidates (Q53 scope)
- Q52-ADOPT: adopt Q52 verdicts wholesale.
- SKEW-FIRE: null = fire/dead map is
  length-invariant at fixed d (3 tiers).
- SKEW-MECH: mechanism (COMP/RAW path,
  sav scale) shifts with length even if
  map holds.
- SKEW-MIDLONG: MID vs LONG exact match.
- SKEW-TIERSTEP: 8181|8182 gap direction
  preserved across tiers.
- SKEW-DEADZONE: 7218 dead holds all tiers.
- SKEW-BOUNDARY: 8145 flake recurs with
  SAME (seed,build) combos all tiers.
- SKEW-EXOTIC: A-gated exotics recur
  cross-tier with same dc signature.

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge per Q52 §Method (re-derived, NO
  Q50 bytes): M = A+B+tail, C = A+Bc+
  tail, B = A[:16], Bc = B^0x5A; dkey/
  alt = sha256-counter(seed,d,stream);
  fixA = per-seed buf[:d]; sav =
  len(enc_C)-len(enc_M); dc via
  parse_comp; lb = len(enc_C).
- Length sweep varies TAIL ONLY (A/B/Bc
  byte-identical across tiers per
  seed/build/d): SHORT = AABBx16 (32B),
  MID = AABBx256 (512B, Q52-canonical),
  LONG = AABBx2048 (4096B). Totals ~7K-
  8.2K / ~7.5K-8.7K / ~11K-12.3K.
- 12 fixed d: 7063/7156/7218/7242/7435/
  7559/7838/8145/8146/8149/8181/8182 x
  3 tiers x seeds s45/s46 x builds
  dkey/fixA/alt = 216 probes.
- SHORT tier hit TIER-1 gate flip (C ->
  RAW, parse_comp N/A): recovered via
  lengths/tags/sav (fire by sav>=2;
  dc_M recorded where M stayed COMP).

## Batches (216 probes + 160 recovery/dup
## encodes / 596 encodes; quota >=400 MET;
## 0 ENCFAIL)
- R-A MAIN: 216 probes / 432 encodes.
  MID+LONG 144/144 parsed COMP/COMP
  nb1/1. SHORT 72/72 asymmetric (63
  M-COMP/C-RAW + 9 R/R) => PERR by
  design, recovered in R-B.
- R-B SHORT-RECOVER: 72 probes / 144
  encodes. Tags + lens + sav + dc_M.
- Dupes: run-1 2/2 AGREE then harness
  KeyError on SHORT key (script bug,
  not oracle split); run-2 8/8 AGREE
  byte-identical (incl 7218-R/R +
  8145-R/R + 7242-R/R dead combos).
  Combined 10/10, 0 splits.

## Findings
- FIRE/DEAD 216/216 PROBE-LEVEL AGREE
  across tiers. Every (cell,seed,build)
  fires/deads identically at SHORT/MID/
  LONG. Per-cell F-counts: 7063 6/6;
  7156 6/6; 7218 0/6; 7242 5/6; 7435
  6/6; 7559 6/6; 7838 6/6; 8145 4/6;
  8146 6/6; 8149 6/6; 8181 6/6; 8182
  6/6 — SAME all 3 tiers (63/72 each).
- MID==LONG EXACT: 144/144 identical
  fire/sav/dc/lb/tc to the byte (lb
  unchanged though input +3.5KB: tail
  fully absorbed at zero marginal
  cost). Zero skew MID->LONG.
- SHORT mechanism differs, verdict
  same: fire = M-COMP/C-RAW (sav
  7-16, small but >=2 always); dead =
  R/R sav0 (len byte-equal). TIER-1
  gate (COMP iff D>fo) flips C to RAW
  at short tail; the B/Bc 16B delta
  decides the gate exactly where it
  decides the match at MID/LONG.
- Dead combos cross-tier IDENTICAL:
  7218 all 6; 7242 s46-alt; 8145
  s45-fixA + s46-alt. SHORT R/R dead
  <=> MID/LONG M-side-only or dc1/1
  dead, same combos (9/9).
- Exotics recur cross-tier: 7063-s45-
  alt dcM3 (SHORT sav12 / MID sav69
  dc3/2 lb-shifted); 7156-s46-alt
  dcM3 (SHORT sav7 / MID sav24 dc3/2
  lb-shifted). Same dc signature,
  both tiers, lb-shifted both.
- Tier step preserved: 8181|8182 =
  SHORT 16|10, MID 93|86, LONG 93|86
  (gap 6/7/7, same direction; sav
  scale is tier-relative, cf Q52
  forge-relative sav).
- MID control corroborates Q52: all 12
  cells match Q52 fire/dead incl
  8145 4/6 flake, 7242 5/6, 7218 D,
  sav constants 51/74/75/55/48/81/
  59/93/86 reproduce at fresh seeds
  s45/s46 (same forge family).
- No multi-block anywhere (nb1/1 all
  parsed; RAW lens = ds+6 exact).
- S6/S7 reading: no length x distance
  skew in d 7K-8.2K x n 7K-12.3K
  (S6.7 filter cuts live at shorter
  truelen; S6.6 decay at 48M+ scale;
  S7.3 floors stable: B-match take
  decides identically all tiers).

## Verdicts
| candidate | verdict | counts |
| Q52-ADOPT | ADOPTED | wholesale; MID control 72/72 fire-match + sav constants reproduce |
| SKEW-FIRE | CONFIRM no-skew | 216/216 probe-level agree; 12/12 cells same F-count all tiers |
| SKEW-MECH | CONFIRM mechanism-shift | SHORT 63 C/R + 9 R/R vs MID/LONG 144 C/C; sav 7-16 vs 24-93; map preserved through different channel |
| SKEW-MIDLONG | CONFIRM exact | 144/144 fire/sav/dc/lb/tc byte-identical |
| SKEW-TIERSTEP | CONFIRM preserved | 8181\|8182 gap same direction 3/3 tiers (16\|10, 93\|86, 93\|86) |
| SKEW-DEADZONE | CONFIRM | 7218 D18/18 (6 R/R + 12 dc1/1) |
| SKEW-BOUNDARY | CONFIRM | 8145 F4/6 all tiers; dead combos identical (s45-fixA, s46-alt) |
| SKEW-EXOTIC | CONFIRM | 2/2 exotics recur cross-tier, same dc3 signature |

- Gate reading: G8-generalization leg-1
  PASS: map = fire/dead + tier steps is
  length-invariant over 7K-12.3K at
  fixed d (probe-level, not just
  majority). sav constants are tier-
  relative (extends Q52 forge-relative
  ruling: no sav universals across
  length either). H3 leg (boundary-
  hold: dead-zone + boundary + exotic
  cells stable) corroborated as part
  of same sweep; H3 label undefined
  in allowed reads, used here as
  boundary-hold shorthand.

## Gaps -> coordinator
- SHORT sav floor (min fire sav7,
  7156-s46-alt exotic) nearer the
  sav>=2 line than MID (min 24): a
  shorter tier (tail x4?) could press
  the gate-flip boundary; not run.
- Length sweep caps at ~12.3K (single-
  block by design); multi-block tiers
  untested (parse would need walk).
- No commits. Q53 own counts: 216
  probes / 596 encodes (R-A 432; R-B
  144; dupes 20). 0 ENCFAIL. 72
  design-PERR (SHORT C-RAW, recovered).
  Flags 0 unexplained (9 SHORT R/R =
  in-class dead, combo-matched).

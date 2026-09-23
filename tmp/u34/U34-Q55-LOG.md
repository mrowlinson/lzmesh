# U34-Q55-LOG — G8-H3 LEG-3: drift-law
## (Q54 follow-up: SHORT/MID ratio census
## + MID sub-tier onset probe)

## Inputs (READ-ALLOW only)
- Q54 log: READ. Verdicts ADOPTED
  WHOLESALE (MID==LONG exact 72/72;
  SHORT drift universal; tier-relative
  ~1/4-1/5; dead-zero; exotics recur).
- oq.py: READ + RAN (encode +
  parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ. S7.3
  floors + S6.7/S6.6 scale-shape =
  motivation: is the drift a CONSTANT
  ratio (one scale factor) or cell-
  dependent? Rest NOT used.
- Nothing else read. No commits.

## Candidates (Q55 scope)
- Q54-ADOPT: adopt Q54 verdicts
  wholesale.
- RATIO-CONST: sav_SHORT/sav_MID is a
  CONSTANT ratio across cells (all
  within ±0.03 of median).
- RATIO-CELLDEP: ratio is cell-
  dependent (spread >> within-cell
  noise, rank stable).
- CENSUS-DRIFT: fresh seeds reproduce
  SHORT<MID universally, no overlap.
- CENSUS-UNIFORM: within (cell,tier)
  sav constant across seed/build.
- SUB-PLATEAU: MSUB sav==MID sav
  (onset below MSUB tail).
- SUB-DRIFT: MSUB sav==SHORT sav
  (onset above MSUB tail).
- SUB-GRAD: MSUB strictly between
  (graduated drift).
- SUB-GATE: MSUB gate channel == MID
  (C/C) not SHORT (M-COMP/C-RAW).
- DEADZERO-55: dead sav==0 all tiers
  incl MSUB.
- XFORGE-55: fresh-seed sav constants
  match Q54 exactly (3rd instantiation).
- FIRE-INV-55: fire/dead invariant
  x-tier incl MSUB.

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge per Q54 §Method (re-derived,
  NO Q54/Q53 bytes): M = A+B+tail,
  C = A+Bc+tail, B = A[:16],
  Bc = B^0x5A; dkey/alt =
  sha256-counter(seed,d,build);
  fixA = per-seed buf[:d] (prefix-
  consistent); sav = len(enc_C)-
  len(enc_M); dc via parse_comp; RAW
  (parse N/A): fire by sav>=2.
- Tiers vary TAIL ONLY (A/B/Bc byte-
  identical across tiers per seed/
  build/d): SHORT = ABx16 (32B),
  MSUB = ABx64 (128B, NEW bisect),
  MID = ABx256 (512B). NO LONG
  (SAV-MIDLONG adopted, not re-run).
- 12 fixed d (Q54 set) x 3 tiers x
  FRESH seeds s47/s48 x builds
  dkey/fixA/alt = 216 probes.
- Paired stats per combo (72): MSUB
  vs (SHORT,MID) -> EQMID/EQSHORT/
  BETWEEN/OTHER/UNINF(dead 0=0=0).

## Batches (234 probes / 480 encodes;
## quota >=400 MET; 0 ENCFAIL)
- R-A MAIN: 216 probes / 432 encodes.
  SHORT 66 M-COMP/C-RAW + 6 R/R
  (same gate-flip channel as Q54).
  MSUB 72/72 C/C. MID 72/72 C/C.
- R-B DUPES: 6 probes re-encoded /
  12 encodes, 6/6 AGREE (sav+tag+dc).
- R-C 8182-PIN: 18 probes / 36
  encodes (split-combo forensics).

## Findings
- SAV TABLE (normal-fire sav by cell
  x tier; dead/exotic excepted):
  cell | SHORT | MSUB | MID
  7063 | 14 | 51 | 51
  7156 | 16 | 74 | 74
  7218 | (dead) | (dead) | (dead)
  7242 | 16 | 75 | 75
  7435 | 13 | 55 | 55
  7559 | 10 | 48 | 48
  7838 | 14 | 81 | 81
  8145 | 12 | 59 | 59
  8146 | 13 | 59 | 59
  8149 | 16 | 59 | 59
  8181 | 16 | 93 | 93
  8182 | 10 (5/6) | 86 (5/6) | 86 (5/6)
         +14 (1/6)| +59 (1/6)| +59 (1/6)
- MSUB==MID EXACT everywhere: 66/66
  informative combos EQMID, 0
  EQSHORT, 0 BETWEEN, 0 OTHER
  (6 UNINF = 7218 dead 0=0=0).
  Plateau already at 128B tail:
  drift onset is BELOW MSUB.
- Gate flip brackets onset: MSUB
  CC=72/72 (= MID regime); SHORT
  MCR=66/RR=6. TIER-1 C-RAW channel
  closes between 32B and 128B tail.
- RATIO CENSUS (10 clean cells):
  7063 .2745 | 7156 .2162 |
  7242 .2133 | 7435 .2364 |
  7559 .2083 | 7838 .1728 |
  8145 .2034 | 8146 .2203 |
  8149 .2712 | 8181 .1720.
  n=10 min .1720 max .2745
  spread .1025 median .2148 mean
  .2189; 10/10 in [0.15,0.30].
  Within-cell noise is ZERO (sav
  exact), so spread .10 = real
  cell-dependence, ~6x tighter
  than constant-tolerance. Rank
  replicates Q54 (8181/7838 low,
  7063/8149 high).
- Band law holds, constant law dies:
  median .215 ~= 1/4.6 (Q54's
  "~1/4-1/5" as BAND, not value).
- Fresh-seed drift universal: 66/66
  firing combos sav_SHORT<sav_MID,
  0 gt; ranges SHORT 7-16 vs
  MSUB/MID 22-93, no overlap.
- X-forge: 10/11 cells match Q54
  SHORT+MID constants EXACTLY (3rd
  instantiation, fresh seeds);
  11th (8182) majority 5/6 matches
  (10|86). Sav = cell geometry +
  rare A-byte level-split.
- 8182 SPLIT (new phenomenon): combo
  s48/dkey carries 14|59|59 with
  NORMAL dc2/1 (same signature as
  majority 10|86|86 dc2/1) — sav
  takes two levels at one cell.
  Majority lens byte-identical
  across 5 combos (A-byte-
  independent); minority lenM/lenC
  both differ. Minority ratio
  14/59=.237 in-band. Uniformity
  192/195 (98.5%); sole deviant.
- Exotic recurs w/ plateau: 1 combo
  (8149 s47/alt) sav 7|22|22 dcM
  3/3/3 — MSUB==MID, SHORT<MID,
  signature stable. Exotic MID 22
  < normal floor 48: exotic values
  span wider range. SHORT floor 7
  = exotic row (as Q54).
- Dead: 6 combos (7218 6/6) x 3
  tiers = 18/18 sav==0. 7218 fully
  dead at fresh seeds (Q54: 5 dead
  +1 exotic — address shift, class
  stable).
- Fire/dead x-tier: 72/72 agree
  (SHORT+MSUB+MID). Decision
  invariant across gate flip.
- Floors: SHORT min-fire 7, MSUB 22,
  MID 22 (exotic rows).

## Verdicts
| candidate | verdict | counts |
| Q54-ADOPT | ADOPTED | wholesale; own census corroborates drift class (66/66 lt, no overlap) |
| RATIO-CONST | REFUTE | spread .1025 over 10 cells, ~6x ±0.03 tolerance; 8182 split kills constancy twice |
| RATIO-CELLDEP | CONFIRM | spread .1025 vs ZERO within-cell noise; rank replicates Q54 (low 8181/7838, high 7063/8149) |
| CENSUS-DRIFT | CONFIRM drift | 66/66 firing combos SHORT<MID; ranges 7-16 vs 22-93, no overlap |
| CENSUS-UNIFORM | CONFIRM w/ 1 exception | 192/195 carry cell-tier sav; sole deviant 8182 s48/dkey 14\|59\|59 vs 10\|86\|86 (same dc2/1) |
| SUB-PLATEAU | CONFIRM exact | 66/66 informative combos MSUB==MID; 0 EQSHORT/0 BETWEEN/0 OTHER |
| SUB-DRIFT | REFUTE | 0/66 MSUB==SHORT |
| SUB-GRAD | REFUTE at MSUB | 0/66 strictly between (graduated shape between 32-128B tails NOT excluded) |
| SUB-GATE | CONFIRM MID-regime | MSUB CC=72/72 = MID; SHORT MCR=66/RR=6; onset bracketed (32B,128B) tail |
| DEADZERO-55 | CONFIRM | dead sav==0, 18/18 (6 combos x 3 tiers) |
| XFORGE-55 | CONFIRM | 10/11 cells exact both tiers vs Q54 (fresh seeds, 3rd forge); 11th majority-match |
| FIRE-INV-55 | CONFIRM | 72/72 x-tier fire agree incl MSUB |

- Gate reading: G8-drift-law leg
  PASS with lawform: sav_SHORT =
  r(d) * sav_MID with CELL-
  DEPENDENT r(d) in [.17,.28],
  median ~.21; plateau (MSUB==MID)
  reached by 128B tail with NO
  graduated intermediate at the
  tested point — drift is a GATE
  STEP tied to the TIER-1 C-RAW
  channel, not a length ramp. H3
  holds: dead-zero + exotic-
  signature stable, now incl
  sub-tier. Transfer rule stands:
  decision transfers, value scales
  by r(d) cross-regime.

## Gaps -> coordinator
- Exact gate-flip tail boundary in
  (32B,128B) unbisected (1-2 tails
  x 12 cells would pin it).
- 8182 sav-level split (14|59|59 vs
  10|86|86, same dc2/1): first
  within-cell sav non-uniformity;
  mechanism open (A-byte level, not
  dc signature). Watch for repeats.
- Exotic MID value (22) undercuts
  normal floor (48): exotic sav
  range wider than normal; floor
  claims must scope to normals.
- No commits. Q55 own counts: 234
  probes / 480 encodes (R-A 432;
  R-B 12; R-C 36). 0 ENCFAIL.
  6/6 dupes AGREE.

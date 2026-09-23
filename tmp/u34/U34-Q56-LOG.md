# U34-Q56-LOG — G8-H3 LEG-4: 8182-split anatomy
## (Q55 follow-up: split reproduce + neighbor sweep
## + trigger determination)

## Inputs (READ-ALLOW only)
- Q55 log: READ. Verdicts ADOPTED
  WHOLESALE (RATIO-CONST refute,
  RATIO-CELLDEP confirm, drift 66/66,
  uniformity 192/195 + 8182-split novel).
- oq.py: READ + RAN (encode +
  parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ. S7.3
  floors + S6.7 scale-shape =
  motivation only (boundary zone).
- Nothing else read. No commits.

## Candidates (Q56 scope)
- Q55-ADOPT: adopt Q55 verdicts
  wholesale.
- FORGE-PIN: forge construction pinned
  exact (reproduce Q55 table incl
  minority byte-identical).
- SPLIT-REPRO: 8182 split recurs at
  fresh seeds (minority level recurs).
- SPLIT-NEIGHBOR: dc-identical split at
  8180/8181/8183/8184.
- SPLIT-EXOTIC-8181: fresh neighbor
  split is exotic-class (dc-different).
- SPLIT-TRIG-SEED: trigger is seed
  (builds of one seed split together).
- SPLIT-TRIG-BUILD: trigger is build
  (one build splits across seeds).
- SPLIT-TRIG-ASTATE: trigger is
  per-combo A-state (deterministic,
  scattered singles).
- SPLIT-TRIG-NONDET: split is
  nondeterministic (dupes disagree).
- SPLIT-DC-IDENT-RECUR: a fresh
  dc-identical split recurs.
- SPLIT-RATIO: fresh minority ratio
  in-band [.15,.30].
- RATIO-BAND-55: Q55 band [.17,.28]
  covers fresh neighbor cells.
- PLATEAU-56: MSUB==MID fresh seeds
  incl minority level.
- UNIFORM-56: within (cell,tier) sav
  constant except split cells.
- XFORGE-56: majority constants match
  Q55 exactly (4th instantiation).
- FIRE-INV-56: fire/dead invariant
  x-tier all combos.
- NB-TRIG: split trigger is B
  re-occurrence in A (full or prefix).

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge per Q55 §Method (re-derived):
  M = A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails SHORT ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tiers
  share A/B/Bc byte-identical.
- PINNED construction (R-0 screen over
  4 tag fmts x 2 seed fmts x 3 counter
  fmts, oracle-ONLY): tag
  "build:seed:d" (s-label), A =
  sha256(tag || ":c" decimal) stream;
  fixA = per-seed master[:d]
  ("fixA:seed" master tag G1; G1-G4
  indistinguishable on Q55 data).
- R-A1: 8182 x 8 FRESH seeds s49-s56 x
  3 builds x 3 tiers = 72 probes.
- R-A2: neighbors 8180/8181/8183/8184 x
  s49-s54 x 3 builds x S/M = 144.
- R-B: dupes (minority x4, majority x2)
  + flake-hunt x2 + Q55-minority
  reconfirm x2 + minority/control MSUB
  x2 = 12 probes.
- R-C: A-forensics pure math (0
  encodes): B/Bc full + prefix>=4
  re-occurrence in A.

## Batches (311 probes / 622 encodes;
## quota >=400 MET; 0 ENCFAIL)
- R-0 PIN: 83 probes / 166 encodes
  (screen 48 + minority-pin 52 +
  determinism/confirm 66).
- R-A MAIN: 216 probes / 432 encodes.
  SHORT tags 96/96 C/R; MSUB/MID
  120/120 C/C. 0 R/R this quanta.
- R-B DUPES+: 12 probes / 24 encodes,
  6/6 dupes AGREE (sav+tag+dc+sha).
- R-C MATH: 0 encodes.

## Findings
- FORGE EXACT: pinned forge reproduces
  Q55 10/10 check cells incl 8182
  s48/dkey MINORITY (S=14 M=59 dc2/1)
  + alt 3/3. Majority content-free:
  ALL 24 screen variants gave 8181
  MID=93 dc2/1 (1 transient excepted,
  see Gaps). Majority lens byte-
  identical across 24 fresh 8182
  combos (lenM 8226/8227/8231, lenC
  8236/8313/8317).
- 8182 NO fresh split: 24/24 combos
  10|86|86, 8 fresh seeds x 3 builds.
  Pooled split rate now 1/30 (Q55 1/6
  + Q56 0/24): rare A-state, not
  per-seed.
- 8181 SPLITS (neighbor): s50/alt
  11|58|58 vs majority 16|93|93
  (MSUB run post-hoc: 58, plateau
  carries). BUT dc 3/x vs 2/x =
  EXOTIC-class (dcM 3 signature, cf
  Q55 8149 exotic), NOT dc-identical.
  First exotic at 8181. Minority MID
  58 ~= Q55 8182-minority 59 (watch).
- No other deviant: 8180 18/18 15|93;
  8183 18/18 11|86; 8184 18/18 12|86.
  dc-identical splits fresh: 0/96
  combos.
- Trigger pattern: minorities are
  single scattered combos (s48/dkey,
  s50/alt): differ in BOTH seed and
  build; sibling builds of same seed
  majority. Seed-trigger and build-
  trigger both dead. Deterministic
  per combo (dupes byte-identical
  incl sha; Q55 minority re-confirmed
  fresh-process byte-identical) ->
  A-STATE.
- Mechanism NOT B-recurrence: nB=0
  and nBc=0 in ALL 96 fresh combos;
  no B/Bc prefix>=4 re-occurs in ANY
  A incl both minorities. Trigger
  mechanism OPEN (sub-prefix/hash-
  level event suspected).
- BAND BREAK: fresh SHORT/MID ratios
  8180 .1613, 8183 .1279, 8184 .1395
  all BELOW Q55 [.17,.28]. Pooled
  band [.128,.275], spread .147
  (was .1025): CELLDEP strengthened,
  Q55 band REFUTED as universal.
  Fresh minority 11/58=.190 in-band.
- MID clusters: {8180,8181}->93,
  {8182,8183,8184}->86. SHORT rises
  with d inside cluster (15,16 /
  10,11,12).
- Plateau: MSUB==MID 26/26 (8182
  24/24 fresh + 8181 minority 58==58
  + majority control 93==93).
- Uniformity (MAIN): 214/216 tier-
  reads constant (99.1%); sole
  deviant 8181 s50/alt.
- Fire: 216/216 reads fire all tiers;
  dead 0. Gate bracket corroborated
  (SHORT C/R, MSUB/MID C/C, no R/R).

## Verdicts
| candidate | verdict | counts |
| Q55-ADOPT | ADOPTED | wholesale; forge re-derived EXACT (minority byte-identical) |
| FORGE-PIN | CONFIRM | 10/10 table + 3/3 alt + minority exact; fixA-tag 4-way unpinned (OPEN sub-note) |
| SPLIT-REPRO | REFUTE | 0/24 fresh combos split at 8182 (8 seeds x 3 builds); pooled rate 1/30 |
| SPLIT-NEIGHBOR | REFUTE | 0/72 neighbor combos dc-identical split |
| SPLIT-EXOTIC-8181 | CONFIRM exotic-class | 1/72: s50/alt 11\|58\|58 dc3/x vs 16\|93\|93 dc2/x; first exotic at 8181 |
| SPLIT-TRIG-SEED | REFUTE | sibling builds of s48/s50 majority; minorities differ in seed |
| SPLIT-TRIG-BUILD | REFUTE | minorities span dkey (Q55) + alt (Q56); no build recurs |
| SPLIT-TRIG-ASTATE | CONFIRM | deterministic scattered singles; dupes 6/6 byte-identical |
| SPLIT-TRIG-NONDET | REFUTE | 6/6 dupes AGREE + 11 stable-hash repeats; 1 run-1 transient OPEN (see Gaps) |
| SPLIT-DC-IDENT-RECUR | REFUTE | 0 fresh recurrences; sole instance remains Q55 8182 s48/dkey |
| SPLIT-RATIO | CONFIRM in-band | 11/58=.190 in [.15,.30] |
| RATIO-BAND-55 | REFUTE | 8180 .161, 8183 .128, 8184 .140 all < .17; pooled [.128,.275] |
| PLATEAU-56 | CONFIRM | MSUB==MID 26/26 incl exotic-level 58==58 |
| UNIFORM-56 | CONFIRM w/ 1 deviant | 214/216 tier-reads constant; deviant 8181 s50/alt |
| XFORGE-56 | CONFIRM | 8181 16\|93 + 8182 10\|86 exact (4th instantiation); new 8180 15\|93, 8183 11\|86, 8184 12\|86 |
| FIRE-INV-56 | CONFIRM | 216/216 fire all tiers; 0 dead |
| NB-TRIG | REFUTE | nB=nBc=0 all 96 combos; no prefix>=4 in either minority A |

- Gate reading: split = rare
  deterministic A-state (~1/30 at
  8182; 1/72 exotic-class at
  neighbors), trigger mechanism OPEN
  below prefix level. dc-identical
  split NOT reproduced: stays
  singleton. Ratio lawform stands as
  CELL-DEPENDENT with WIDENED band
  [.128,.275]; median claim needs
  recompute over pooled cells. H3
  holds: exotic-signature (dcM 3)
  recurs at new cell, plateau carries
  exotic level.

## Gaps -> coordinator
- Run-1 transient: F2/s47/str 8181M
  missed 93 once (no-HIT line), then
  93 in 8/8 later observations with
  identical sha fd4181beac5d across 3
  processes. Possible oracle flake
  (ENCFAIL-vs-value unlogged that
  run). Nondeterminism REFUTED by
  dupes, but single miss unresolved;
  log HIT-conditions explicitly next
  quanta (print all sav, not HITs).
- Split mechanism below prefix level:
  needs hash-bucket/short-prefix (k=2
  -3 map) or parser-lens forensics;
  current A-stats (full+prefix>=4)
  all-null discriminators.
- fixA master tag 4-way unpinned
  (G1-G4 all fit Q55 fixA data);
  G1 used. A fixA-minority (0/56 so
  far) would discriminate.
- 8181-minority MID 58 vs Q55
  8182-minority MID 59: near-coincident
  values, different dc — coincidence
  or level attractor? Watch.
- Q55 band [.17,.28] dead; pooled
  band [.128,.275] from 13 cells;
  median recompute owed.
- No commits. Q56 own counts: 311
  probes / 622 encodes (R-0 166;
  R-A 432; R-B 24; R-C 0). 0 ENCFAIL.
  6/6 dupes AGREE.

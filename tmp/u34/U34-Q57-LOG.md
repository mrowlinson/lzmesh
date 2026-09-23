# U34-Q57-LOG — G8-H3 LEG-5: EXOTIC-CENSUS (deep-zone sweep)
## (Q56 follow-up: adopt Q56 + bound exotic rate over d 6900-7200 + 8100-8200)

## Inputs (READ-ALLOW only)
- Q56 log: READ. Verdicts ADOPTED
  WHOLESALE (SPLIT-REPRO refute 0/24
  pooled 1/30, SPLIT-NEIGHBOR refute
  0/72, SPLIT-EXOTIC-8181 confirm,
  forge pinned EXACT 10/10).
- oq.py: READ + RAN (encode +
  parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ
  (lines 857-981 only). Boundary-zone
  motivation only.
- Nothing else read. No commits.

## Candidates (Q57 scope)
- Q56-ADOPT: adopt Q56 verdicts
  wholesale.
- FORGE-REPRO: census forge reproduces
  Q56 majorities + byte-exact lens.
- CENSUS-COVER: >=400 encodes over
  full span (step 10, 2 seeds).
- EXOTIC-RATE: exotic-class event rate
  bounded over census combos.
- DC-IDENT-RECUR: fresh dc-identical
  sav-split recurs (Q55-8182 class).
- DC-EXOTIC-RECUR: fresh dcM-3 exotic
  recurs.
- FIRE-ZONE: deep span splits into
  live/dead majority zones by d.
- DEAD-DROP: live-cell combo drops to
  sav 0 (novel direction).
- FIRE-IN-DEAD: dead-cell combo fires
  with live signature (novel).
- SPLIT-8182-FRESH: fresh 8182 minority
  at validation seeds.
- UNIFORM-57: within (cell,tier) sav
  constant except deviants.
- PLATEAU-57: MSUB==MID on deviants.
- FIRE-INV-57: fire/dead invariant.
- RATIO-BAND-57: pooled band update.
- DUPES-57: determinism re-confirm.
- TRIG-57: seed/build trigger re-test.

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge re-derived from Q56 §Method:
  M = A+B+tail, C = A+Bc+tail,
  B = A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d" s-label; A =
  sha256(tag || ":c" decimal) stream.
- Builds inferred [dkey,alt,str]
  (Q56 names dkey+alt, gap line
  "F2/s47/str"); seeds fresh s57,s58.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side;
  dc from parse_comp footer.
- R-A CENSUS: 42 cells (6900-7200 +
  8100-8200 step 10) x 2 seeds x
  3 builds x tiers S/MID = 504 probes.
- R-B VAL: 8181/8182 x 2 seeds x
  3 builds x S/MSUB/MID = 36 probes
  (lens vs Q56 triple 8226/8227/8231
  + 8236/8313/8317).
- R-C DUPE: first deviant both tiers
  x2 runs = 4 probes.
- R-D POSTHOC: MSUB on each MID
  deviant = 9 probes.
- ONE batched oracle call. Summary
  block crashed post-hoc (ZeroDiv:
  MID-maj-0 dead cells); all cell/
  val/dupe/posthoc lines printed,
  summary recomputed by hand.

## Batches (553 probes / 1106 encodes;
## quota >=400 MET; 0 ENCFAIL)
- R-A CENSUS: 504 probes / 1008
  encodes. 0 ENCFAIL.
- R-B VAL: 36 probes / 72 encodes.
- R-C DUPE: 4 probes / 8 encodes,
  2/2 AGREE (sav+tags+dc+sha+lens).
- R-D POSTHOC: 9 probes / 18 encodes.

## Findings
- FORGE BYTE-EXACT (majority): 8182
  lens-exact 5/6 x 3 tiers (S
  8226/8236, MSUB 8227/8313, MID
  8231/8317); 8181 16|93|93 6/6;
  8180 15|93 6/6 (Q56 exact).
  Census forge == Q56 pinned forge.
- FIRE-ZONE (novel, big): 26/42 cells
  majority-DEAD (sav 0/0 6/6; S R/R
  dcNone, MID C/C dc1/1 sav0); 16/42
  majority-LIVE (S C/R dc2, MID C/C
  dc2 sav>0). Live/dead alternates
  with d at coarse scale. 8180-84
  live pocket bracketed by dead
  8170/8190. MID always C/C (live or
  dead); SHORT tag tracks zone.
- Deviants: 9 combos / 252 (3.6%),
  17 tier-reads / 504 (3.4%):
  - dcM-3 EXOTIC x4 combos (8 reads):
    6990 s58/dkey 8|36, 7110 s57/dkey
    12|49 (both fire-in-dead); 7150
    s58/str 7|13 (live cell, BELOW
    maj 10|74); 8140 s58/str 12|18
    (fire-in-dead; 9 from Q55 8149).
  - DC-IDENTICAL live split x1:
    7040 s58/str MID 77 vs 44 dc2/1
    (S clean 12: tier-local; 2nd
    instance of Q55-8182 class;
    direction ABOVE vs Q55 below).
  - FIRE-IN-DEAD live-sig x1:
    7080 s58/dkey 10|22 dc2/1 (normal
    dc, dead cell).
  - DEAD-DROP x3: 7070 s57/alt,
    7090 s57/alt, 7100 s57/str
    (sav 0/0 vs live maj; R/R + dc1/1).
- 8182 FRESH minority (VAL): s57/dkey
  8|18|18 vs maj 10|86|86 (5/6).
  Pooled 8182 minority now 2/36
  combos (Q55 1/6 + Q56 0/24 + Q57
  1/6). Class OPEN (dc unlogged).
- Trigger: devs span s57/s58 x
  dkey/alt/str (dkey 3, alt 2, str 4;
  s57 4, s58 5): no seed/build
  trigger, A-STATE corroborated.
  Watch: s57/alt dead-drop at BOTH
  7070+7090 (diff d => diff A).
- Plateau: MSUB==MID 9/9 incl exotic
  36/77/49/13/18/22, dead 0/0,
  VAL-deviant 18==18.
- Fire: 194/504 fire; 310/504 dead
  (304 zone-dead + 6 dead-drop).
  Universal-fire REFUTED; zone holds
  it (live cells 186/192 fire).
- Band: live-cell ratios min .1351
  (7150 10/74), max .3636 (6960 +
  7100 16/44). Q56 pooled [.128,.275]
  upper BROKEN; pooled [.128,.364],
  spread .236. MID levels cluster:
  43/44(x6)/51(x4)/52(x2)/74/75/93.
- Uniformity: 487/504 reads constant
  (96.6%).

## Verdicts
| candidate | verdict | counts |
| Q56-ADOPT | ADOPTED | wholesale; forge re-derived BYTE-EXACT (lens triple match) |
| FORGE-REPRO | CONFIRM | 8182 lens-exact 5/6 x3 tiers; 8181 16\|93 6/6; 8180 15\|93 6/6 |
| CENSUS-COVER | CONFIRM | 553 probes / 1106 encodes, 42 cells, 0 ENCFAIL |
| EXOTIC-RATE | CONFIRM ~3.6% | 9/252 combos; 17/504 reads; dcM-3 4/252 (1.6%) |
| DC-IDENT-RECUR | CONFIRM 2nd instance | 7040 s58/str MID 77 vs 44 dc2/1; S-clean tier-local |
| DC-EXOTIC-RECUR | CONFIRM | 4 fresh dcM-3 (6990, 7110, 7150, 8140); both directions |
| FIRE-ZONE | CONFIRM novel | 26/42 cells majority-dead; live/dead alternates with d |
| DEAD-DROP | CONFIRM novel | 3 combos (7070/7090 s57/alt, 7100 s57/str) sav 0 vs live |
| FIRE-IN-DEAD | CONFIRM novel | 7080 s58/dkey 10\|22 dc2/1 in dead cell (+4 dc3 fire-ins) |
| SPLIT-8182-FRESH | CONFIRM event, OPEN class | s57/dkey 8\|18\|18 1/6; pooled 2/36; dc unlogged |
| UNIFORM-57 | CONFIRM w/ 9 devs | 487/504 reads constant (96.6%) |
| PLATEAU-57 | CONFIRM | MSUB==MID 9/9 incl exotic + dead levels |
| FIRE-INV-57 | REFUTE universal | 194/504 fire; zone-conditioned (live 186/192, dead 8/312) |
| RATIO-BAND-57 | REFUTE Q56 upper | fresh [.135,.364]; pooled [.128,.364]; Q55 band deader |
| DUPES-57 | CONFIRM | 2/2 agree incl exotic both tiers |
| TRIG-57 | CORROBORATE A-STATE | devs span seeds x builds; s57/alt x2 watch noted |

- Gate reading: exotic rate ~1/28
  combos over deep span; dcM-3 recurs
  (4x) + dc-identical recurs (7040).
  Deep zone is NOT uniformly live:
  G8-H3 generalization MUST condition
  on fire-zone (d-dependent take/miss
  gate, 26/42 dead at step 10).
  8182-split class now 3 instances
  across cells (8182-Q55, 7040-Q57,
  8182-Q57-unclassified). Plateau +
  determinism hold throughout.

## Gaps -> coordinator
- 8182 s57/dkey 8|18|18 class OPEN
  (VAL print omitted per-combo dc;
  lens M+2/S-C-same logged). Re-probe
  1 combo + dc next quanta.
- s57/alt dead-drop x2 cells (7070,
  7090): coincidence vs (seed,build)
  bias? Needs (s57,alt) sweep.
- 8140 dc3 vs Q55 8149 exotic (d9
  apart): same pocket? Bisect 8140-49.
- Dead-zone mechanism OPEN (d-gate
  shape, edges unbisected step-10
  only); SHORT R/R vs MID C/C-dc1/1
  split unexplained.
- Builds [dkey,alt,str] inferred from
  Q56 names (majority-identityexact,
  A-identity unproven: no shared
  (seed,build,d) with Q56).
- Summary ZeroDiv: dead cells un-
  anticipated; ratios live-only.
  No data lost.
- No commits. Q57 own counts: 553
  probes / 1106 encodes (R-A 1008;
  R-B 72; R-C 8; R-D 18). 0 ENCFAIL.
  2/2 dupes AGREE.

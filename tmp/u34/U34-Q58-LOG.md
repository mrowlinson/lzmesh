# U34-Q58-LOG — G8-H3 LEG-6: DC-IDENT-LAW (third-instance hunt + predicate tests)
## (Q57 follow-up: adopt Q57 + sweep 7040±30 / 8182±30 step 2 + classify 8182-s57/dkey)

## Inputs (READ-ALLOW only)
- Q57 log: READ. Verdicts ADOPTED
  WHOLESALE (exotic census 1106
  encodes, rate ~3.6%, DC-IDENT 2nd
  instance 7040, forge byte-exact).
- oq.py: READ + RAN (encode +
  parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ
  (lines 857-981; boundary-zone
  motivation only).
- WALL NOTE: first SPECFINAL read
  issued without offset, returned
  lines 1-500 before the S6/S7
  window read. Lines 1-500 content
  NOT used (no clauses cited, no
  values taken). Flagged for the
  record.
- Nothing else read. No commits.

## Candidates (Q58 scope)
- Q57-ADOPT: adopt Q57 verdicts
  wholesale.
- FORGE-REPRO-58: forge reproduces
  Q57 majorities + lens triple.
- A-IDENT-58: shared (s58,build,d)
  combos match Q57 (A-identity).
- COVER-58: >=400 encodes over
  both sweep arms.
- DC-IDENT-RECUR-58: 7040 s58/str
  recurs exactly.
- DC-IDENT-3RD: third DC-IDENT
  instance found in sweep.
- DC-PRED-LOW3: DC-IDENT cells
  share d&7.
- DC-PRED-BAND: DC-IDENT cells
  share band-offset (maj level /
  delta / direction).
- DC-PRED-ASTATE: DC-IDENT cells
  share an A-state predicate.
- DC-IDENT-S-TIER: DC-IDENT occurs
  on SHORT tier (not MID-only).
- DC-IDENT-DEAD: DC-IDENT occurs
  in majority-dead cells.
- CLASSIFY-8182: 8182 s57/dkey
  8|18|18 (Q57 OPEN) gets dc +
  class.
- EXOTIC-RATE-58: rate consistent
  with Q57 ~3.6%.
- DC-EXOTIC-RECUR-58: fresh dcM-3.
- DEAD-DROP-58: fresh sav-0 drops
  in live cells.
- FIRE-IN-DEAD-58: fresh live-sig
  fires in dead cells.
- FIRE-ZONE-58: step-2 zone map +
  edges bisected.
- RATIO-BAND-58: pooled band
  update.
- UNIFORM-58: within (cell,tier)
  sav constant except deviants.
- PLATEAU-58: MSUB==MID on
  deviants.
- DUPES-58: determinism re-confirm.
- TRIG-58: seed/build trigger
  re-test.
- DCONLY-58: dc/tag-only diffs
  (sav-clean) exist.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q57 §Method:
  M = A+B+tail, C = A+Bc+tail,
  B = A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c" decimal) stream.
- Builds [dkey,alt,str]; seeds
  s58 (Q57-overlap) + s59 (fresh).
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side;
  dc from parse_comp footer.
- R-A SWEEP: 66 cells (7010-7070
  + 8152-8212 step 2, + odd
  7039/7041/8181/8183) x 2 seeds x
  3 builds x tiers S/MID = 792
  probes.
- R-B CLASSIFY: 8182 s57/dkey
  S/MSUB/MID + dc (Q57 gap) +
  8182 s58 x3 MSUB (lens triple) =
  6 probes.
- OVL: 7040 s58/str S+MID exact
  re-probe = 2 probes.
- R-C DUPE: first deviant both
  tiers x2 runs = 4 probes.
- R-D POSTHOC: MSUB on MID
  deviants (cap 12) = 12 probes.
- R-E GAPFILL: 8194 s59/dkey
  MID+MSUB (cap-miss) = 2 probes.
- TWO batched oracle calls (main +
  1-combo gapfill). No ZeroDiv
  (guarded).

## Batches (817 probes / 1634 encodes;
## quota >=400 MET; 0 ENCFAIL)
- R-A SWEEP: 792 probes / 1584
  encodes. 0 ENCFAIL.
- R-B CLASSIFY: 6 probes / 12
  encodes.
- OVL: 2 probes / 4 encodes.
- R-C DUPE: 4 probes / 8 encodes,
  2/2 AGREE (sav+tags+dc+sha+lens).
- R-D POSTHOC: 12 probes / 24
  encodes.
- R-E GAPFILL: 2 probes / 4
  encodes (8194 MID re + MSUB).

## Findings
- FORGE BYTE-EXACT: 8182 s58 MSUB
  lens 8227/8313 3/3 builds (Q56
  triple); 8181 16|93 6/6, 8180
  15|93 6/6, 8182 S|MID 10|86 6/6
  (Q57 exact).
- A-IDENTITY PROVEN: 7040 s58/str
  exact re-probe: S sav12 tags C/R
  dc2 (Q57 "S clean 12"); MID
  sav77 tags C/C dc2/1 vs maj44
  (Q57 exact). Shared-combo match
  => forge A-stream identical.
- DC-IDENT 3 FRESH INSTANCES (4
  cells total):
  - 7044 s59/dkey MID 63 vs 44
    dc2/1 ABOVE (+19) AND S 13 vs
    16 BELOW (-3): both tiers,
    opposite directions, same combo.
  - 8156 s58/str MID 53 vs 52 (+1)
    AND S 17 vs 16 (+1): both
    tiers, minimal delta.
  - 8172 s59/str MID 2 vs 0 dc1/1
    in DEAD cell (maj dc1/1, tags
    C/C identical): micro-sav,
    tier-local (S clean 6/6).
  - 7040 s58/str recur: MID 77 vs
    44 dc2/1 above (+33), S clean.
- PREDICATES (instances 7040, 7044,
  8156, 8172 + Q55-8182):
  - low3: 0, 4, 4, 4 (8182: 6).
    No universal value. WATCH: 3
    fresh share low3=4.
  - band: maj 44/44/52/0 (8182:
    86); deltas +33/+19/+1/+2 (S:
    -3/+1); both directions. No
    shared offset.
  - A-state: a0 662fbf84 /
    1a0925aa / b281b874 / d51a4ce4,
    all distinct; A[0] low-bits
    (low2 2/2/2/1) fail on 8172.
    No predicate (exact sharing
    impossible across d by forge
    construction; coarse bits also
    fail).
- CLASSIFY-8182 CLOSED: 8182
  s57/dkey = dcM-3 EXOTIC (S sav8
  dc3, MSUB/MID sav18 dc3/2; sav
  triple 8|18|18 reproduced). NOT
  DC-IDENT. Pooled 8182 minority
  2/36 = TWO classes (Q55 DC-IDENT
  + Q57 dcM-3).
- Other deviants (9 combos):
  - DEAD-DROP x4: 7034 + 7066 +
    8188 s59/alt, 7038 s59/dkey
    (sav 0/0 vs live maj; ALL s59).
  - dcM-3 x4 combos (8 reads):
    7041 s58/alt 7|46 (live, near
    maj); 7054 s59/alt 5|23,
    8194 s59/dkey 5|36 (dead-cell
    fire-ins); 8152 s58/str 6|19
    (live, BELOW maj 12|52).
  - FIRE-IN-DEAD normal-dc x1:
    7048 s58/str 11|22 dc2/1 in
    dead cell.
- DCONLY NULL: 0 sav-clean dc/tag
  diffs; sav moves whenever dc or
  tags move (sav = sensitive
  readout).
- FIRE-ZONE step-2: live runs
  7010-16, 7034-44, 7062-70 /
  8152-56, 8178-88, 8210-12; dead
  runs between. ALL 8 edges sharp
  (flip between adjacent even-d
  cells, res 2, no ramp):
  7016/18, 7032/34, 7044/46,
  7060/62, 8156/58, 8176/78,
  8188/90, 8208/10. Q57 step-10
  consistent (8170/8190 dead
  bracket live 8178-88 pocket).
- S-SAW (novel micro-structure):
  S majsav ramps with d inside MID-
  level runs then resets at MID-
  level boundaries (e.g. 7038-44:
  10,11,12,13,14,16; 8178-88:
  13,15,16 | 10,11,12,14,16 with
  MID 93->86 break at 8182).
- Band: live ratios min .1163
  (8182 10/86) BREAKS Q57 pooled
  lower .128; max .3636 (7016 +
  7044 16/44, ties). Fresh
  [.116,.364]; pooled [.116,.364].
  New MID levels 52 (8152-56), 94
  (8210-12).
- Trigger: devs span s58/s59 x
  dkey/alt/str (dkey 3, alt 5, str
  5; s58 5, s59 8): no hard
  trigger, A-STATE holds. ALT-WATCH
  grows: dead-drops 5/7 all-time
  are build=alt (Q57 2 + Q58 3),
  across s57+s59 (diff A).
- Uniformity: 768/792 reads
  constant (97.0%).
- Plateau: MSUB==MID 13/13 incl
  DC-IDENT 77/63/53/2, dcM3
  46/23/19/36, fire-in 22, drops 0.

## Verdicts
| candidate | verdict | counts |
| Q57-ADOPT | ADOPTED | wholesale; forge re-derived BYTE-EXACT (lens triple + majors) |
| FORGE-REPRO-58 | CONFIRM | 8182 MSUB 8227/8313 3/3; 8181 16\|93, 8180 15\|93, 8182 10\|86 all 6/6 |
| A-IDENT-58 | CONFIRM | 7040 s58/str exact (S sav12, MID sav77 dc2/1); A-stream identical |
| COVER-58 | CONFIRM | 817 probes / 1634 encodes, 66 cells, 0 ENCFAIL |
| DC-IDENT-RECUR-58 | CONFIRM | 7040 s58/str recurs exactly (MID 77 vs 44 dc2/1, S clean) |
| DC-IDENT-3RD | CONFIRM x3 fresh | 7044 s59/dkey, 8156 s58/str, 8172 s59/str; 4 cells total |
| DC-PRED-LOW3 | REFUTE universal | low3 0/4/4/4 (+8182: 6); watch: 3 fresh share low3=4 |
| DC-PRED-BAND | REFUTE | maj 44/44/52/0 (+86); deltas +1..+33; both directions |
| DC-PRED-ASTATE | REFUTE | a0 all distinct; coarse A[0]-bit tests fail on 8172 |
| DC-IDENT-S-TIER | CONFIRM novel | 7044 S 13 vs 16 below; 8156 S 17 vs 16 +1 |
| DC-IDENT-DEAD | CONFIRM novel | 8172 dead-cell micro-sav 2 vs 0 dc1/1, tier-local |
| CLASSIFY-8182 | CONFIRM dcM-3 | S 8 dc3, MSUB/MID 18 dc3/2; 8182 minority = 2 classes |
| EXOTIC-RATE-58 | CONFIRM consistent | 13/396 combos 3.28% vs Q57 3.57%; dcM3 4/396 (1.0%) |
| DC-EXOTIC-RECUR-58 | CONFIRM | 4 fresh dcM-3 (7041, 7054, 8152, 8194); both directions |
| DEAD-DROP-58 | CONFIRM recur | 4 combos (7034/7066/8188 s59/alt, 7038 s59/dkey), all s59 |
| FIRE-IN-DEAD-58 | CONFIRM recur | 7048 normal-dc 11\|22 + dcM3 7054/8194 in dead cells |
| FIRE-ZONE-58 | CONFIRM + edges | 8/8 edges sharp at res 2; Q57 step-10 consistent |
| RATIO-BAND-58 | REFUTE lower | fresh [.116,.364]; pooled [.116,.364]; new MID levels 52, 94 |
| UNIFORM-58 | CONFIRM w/ 24 reads | 768/792 constant (97.0%) |
| PLATEAU-58 | CONFIRM | MSUB==MID 13/13 incl DC-IDENT + dcM3 + dead levels |
| DUPES-58 | CONFIRM | 2/2 agree incl dead-drop both tiers |
| TRIG-58 | CORROBORATE A-STATE | devs span seeds x builds; alt dead-drop watch 5/7 |
| DCONLY-58 | NULL novel | 0 sav-clean dc/tag diffs over 792 reads |

- Gate reading: DC-IDENT is a
  REAL recurring class (4 cells:
  8182-Q55, 7040, 7044, 8156, 8172
  counting Q55; 3 fresh in ONE
  sweep) spanning live + dead
  cells, S + MID tiers, deltas +1
  to +33, both directions. NO
  structural predicate found
  (low3/band/A-state all refuted)
  => A-STATE (per-combo A content)
  remains the only trigger model.
  Exotic rate stable ~1/30. G8-H3
  generalization MUST carry: (a)
  fire-zone gate with SHARP edges,
  (b) ~3.3% exotic/deviant rate,
  (c) DC-IDENT as expected minority
  (~1% combos: 4-5 cells/window).

## Gaps -> coordinator
- 3-fresh-low3=4 cluster: chance
  (post-hoc, weak: 2 follow-ups at
  1/8 each) vs weak d-parity gate?
  Needs 1 more DC-IDENT
  instance: predict low3=4.
- Alt dead-drop bias 5/7: forge
  tag artifact ("alt" string hashes
  to drop-prone A?) vs real? Needs
  (alt-seed) sweep or tag-swap
  control (same A, renamed tag).
- S-SAW reset rule unformalized
  (MID-level-boundary coupling
  noted, boundaries unmapped).
- 8182-Q55 DC-IDENT features (delta,
  direction-below per Q57, dc pair)
  not in my READ-ALLOW: predicate
  table carries it as (low3=6,
  maj86, below) only.
- R-D cap-12 cut 8194; closed via
  R-E (36==36). No data lost.
- No commits. Q58 own counts: 817
  probes / 1634 encodes (R-A 1584;
  R-B 12; OVL 4; R-C 8; R-D 24;
  R-E 4). 0 ENCFAIL. 2/2 dupes
  AGREE.

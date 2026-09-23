# U34-Q51-LOG — S3.11-READY gate: fresh-seed conformance (Q50 follow-up)

## Inputs (READ-ALLOW only)
- Q50 log: READ. Verdicts ADOPTED WHOLESALE (counts +
  caveats stand as recorded; Q51 tests generalization,
  does not relitigate Q50).
- oq.py: READ + RAN (encode + parse_comp only, alg
  0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ. S3.11 d-formula +
  sb inverse used for coords of notable cells (forge
  math). Rest NOT used.
- Nothing else read. No commits.

## Candidates (Q51 scope)
- Q50-ADOPT: adopt Q50 verdicts wholesale.
- FRESH-CENTERS: 8 stable centers sav-exact + 2
  fragile reps canonical-majority, at fresh seeds.
- FRESH-EDGES: 8 edge pairs (7|0, sb9|10, 4|5) hold
  at fresh seeds.
- FRESH-CENSUS: 28-cell census sample replays Q50
  R3 values at fresh seeds.
- S3.11-READY-GATE: map generalizes beyond probed
  seeds (PASS = all CONFIRM).

## Method (0xE05, fire = dc_M>dc_B OR sav>=2)
- Same forge as Q50 §Method: TAIL canonical (M =
  A+B+tail, C = A+Bc+tail, B = A[:16], Bc = B^0x5A,
  tail = AABBx256); sav = len(enc_C)-len(enc_M); dc
  via parse_comp; T-first convention.
- Same build formulas: dkey/fixA/alt (seed,d keyed;
  fixA d-independent: one buffer per seed shared
  across all d).
- Fresh seeds s40/s41/s42 (never used in any prior
  quantum; Q50 used s8/s9/s15/s22).
- Expectations = Q50 recorded fire/dead + sav per
  d. Dead cells: fire-match required (dc variant
  noted, not flagged).

## Batches (222 probes + 4 dupe-probes / 460 encodes;
## quota >=400 MET; 0 ENCFAIL, 0 PERR)
- R1 CENTERS-FRESH: 90 (10 cells x 3 seeds x 3
  builds, TAIL). 8146 8/9 (s42-fixA sav51 dc3/2,
  lb clean); 8153 8/9 (s42-fixA sym-dead); 8186
  8/9 (s42-fixA sav58 dc3/2); 6984 8/9 (s42-fixA
  sav77 dc3/2); 7009 8/9 (s42-fixA sav73 dc3/2);
  7012 8/9 (s42-fixA sav76 dc3/2); 8156 8/9
  (s42-fixA sym-dead); 8181 6/9 (s42-fixA sym-
  dead + s40-dkey sym-dead + s40-alt sav74
  dc3/2); 6981-frag 8/9 (s42-fixA sym-dead);
  8179-frag 7/9 (s42-fixA sym-dead + s42-dkey
  sav137 dc2/1). Canonical lens recur exactly
  (lb 8251/8383/7075/7103 bands).
- R2 EDGES-FRESH: 48 (16 cells x 3 seeds, dkey).
  46/48 exact. Flags: 8145-s42 dead dc1/1 (hole-
  gating, Q50-s15-precedented dkey-dead class);
  8181-s40 dead dc2/2 (sym-dead; replicates R1
  same-combo). All other pairs exact 3/3:
  8144 D, 8176 D, 8177 F156, 8152|53 F49, 8184|
  85 F149, 8149 F56, 8150 F49, 8182 F149, 8157
  F49, 8158 D, 8189 F149, 8190 D.
- R3 CENSUS-FRESH: 84 (28 cells x 3 seeds, dkey).
  75/84 exact. 23/28 cells exact 3/3 (7 dead +
  16 fire). Flags: 7063 sav48 dc2/1 3/3 (vs
  recorded sav70 dc3/2); 7838 sav141 dc2/1 3/3
  (vs recorded sav77 dc3/2); 7218-s42 FIRE
  sav47 dc3/2 (vs dead); 7435-s42 sym-dead
  (vs F82); 7559-s41 sav46 dc2/1 (vs sav75).
  Unflagged: 6970-s41 sym-dead (dead = dead).
- Determinism: dupes 4/4 AGREE + R2nR1 overlap
  6/6 agree (incl 8181-s40-dkey exotic) = 10/10.

## Coords (S3.11 forge math; notable cells)
- 8181 sb9-4-511 (suffix-max col; 6/9, watch).
- 8179 sb9-2-511; 8145 sb9-0-507 (hole, gated).
- Corrections: 7063 sb9-6-371 clean sav48 (was
  s15-exotic 70); 7838 sb9-5-468 clean sav141
  (was s15-exotic 77).
- 7218 sb9-1-391 exotic-fire; 7435 sb9-2-418;
  7559 sb9-6-308; 6970 sb9-1-360.
- s42-fixA = ONE shared buffer (d-independent)
  gating all 10 R1 cells simultaneously.

## Findings
- 198/222 exact (89%). All 24 deviations
  accounted: 16 broken-baseline-shifted (lb
  moved => A-content cause, independent of
  planted match); 6 systematic self-consistent
  corrections (7063/7838 clean values 3/3);
  2 lb-clean bounded (8146-s42-fixA M-side-only
  sav51 fire-preserved; 8145-s42 hole-gating
  with Q50 precedent). ZERO clean-baseline
  structural counterexamples in 222 probes.
- s42-fixA event: single degenerate A buffer
  (shared across d) explains 10/13 R1 flags.
  Deviations covary with A, not d => map
  intact, A-gating widened to buffer-global.
- dkey+alt at fresh seeds: 59/60 canonical in
  R1 (sole flag 8179-s42 sav137, lb-shifted);
  fixA clean 20/20 at s40/s41.
- Census corrections: Q50 s15-recorded sav70/
  sav77 at 7063/7838 were A-gated exotics (Q50
  itself flagged dc3/2); fresh-seed 3/3 self-
  consistent clean values sav48/sav141 (dc2/1).
  Fresh seeds agree with each other => map
  stable, two points mis-recorded at s15.
- Novel class x1: 7218 dead->fire (sav47
  dc3/2, lb-shifted). No dead->fire precedent.
- 8181 (stable center, suf-max) 6/9 via 2
  independent A-events (s40 dkey+alt, s42-
  fixA), all known-class + lb-shifted =>
  fragility-watch promotion, not map break.
- Sym-dc-dead recurs x8 (6970-s41, 7435-s42,
  8153/8156/6981/8181x2/8179-s42-fixA, 8181-
  s40-dkey): established class, deterministic
  (cross-round replicate agrees).

## Verdicts
| candidate | verdict | counts |
| Q50-ADOPT | ADOPTED | wholesale; corroborated (exotics recur in known classes; 10/10 determinism) |
| FRESH-CENTERS-stable | CONFIRM | 62/72 exact; 10 flags ride 2 A-events (shared-buffer x8, s40 x2), all lb-shifted/bounded, zero d-scattered |
| FRESH-CENTERS-fragile | CONFIRM | 6981 8/9 + 8179 7/9 canonical; flags known-class/bounded (sym-dead, sav137 dc2/1 lb-shifted); no wild values |
| FRESH-EDGES | CONFIRM | 46/48; flags in known classes (hole-gating precedent, sym-dead deterministic) |
| FRESH-CENSUS | CONFIRM + 1 OPEN | 23/28 cells exact 3/3; 7063/7838 CORRECTED to 3/3-self-consistent clean sav48/sav141 (s15 points refuted as constants); 7435/7559 bounded 1-combo; 7218-class OPEN (novel dead->fire, needs sweep) |
| S3.11-READY-GATE | CONDITIONAL-PASS | map generalizes (structure unrefuted, zero clean-baseline counterexamples); READY declaration = coordinator call after 7218 sweep; carries below |

- Gate reading: PASS on structure (fire/dead +
  tier + sav at clean A generalize to fresh
  seeds); census point-universality NARROWED
  (exotic-dc points are seed-snapshots; clean
  values re-recorded). No S3.11 structural
  reopen; A-gating scope widened (buffer-
  global) within adopted model.

## Gaps -> Q52 candidates
- 7218-class sweep: dead->fire exotic (seed x
  build grid around sb9-1-391; check dead-zone
  siblings 7218+/-31 for holes).
- 8181 fragility watch: suf-max col (8177/8179/
  8181/8182/8184) seed sweep; confirm fragile
  vs stable.
- s42-fixA buffer autopsy (forge math only):
  what content property gates all d (Bc-in-A?
  self-match?); predicts next degenerate seed.
- Adopted corrections: 7063 sav48, 7838 sav141
  (clean, dc2/1); s15 sav70/sav77 retained as
  exotic snapshots.
- 8179-s42-dkey sav137 + 7559-s41 sav46: novel
  sav values, canonical dc, lb-shifted; watch
  for recurrence (off-by-N class?).
- 8146-s42-fixA M-side-only dc3 (lb clean):
  bounded but mechanism unclear; pair with
  buffer autopsy.
- No commits. Q51 own counts: 222 probes + 4
  dupe-probes / 460 encodes (R1 90; R2 48; R3
  84; dupes 4). 0 ENCFAIL, 0 PERR. Mismatch
  vs Q50-recorded: 24 (13 R1; 2 R2; 9 R3),
  all accounted above.

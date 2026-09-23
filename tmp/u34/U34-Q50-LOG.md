# U34-Q50-LOG — S3.11-CLOSURE sweep (Q49 follow-up)

## Inputs (READ-ALLOW only)
- Q49 log: READ. Verdicts ADOPTED WHOLESALE (BAND-XBUILD
  +2 caveats; VARIANT-IMMATERIAL CLOSE; LIVE-S3.11-LEG CUT;
  DEEP-FLIP SPLIT 8165/others; MICRO-CLOSURE PARTIAL;
  HOLE-LEAD refined suf-start+A-gated; Q46-RESID 6986
  forge-fire/6994 anomaly; LOW3-TIER/FORGE-SPLIT/TIER-2STEP/
  DC-FLAT sustained).
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ. S3.11 d-formula + sb
  inverse used for coords of new cells (forge math). Rest
  NOT used.
- Nothing else read. No commits.

## Candidates (Q50 scope)
- Q49-ADOPT: adopt Q49 verdicts wholesale.
- CLOSURE-CENTERS: 8 BAND centers sav-exact (Q44-REPRO
  style) + 2 fragile reps replicate exact Q49 patterns.
- EDGES-EXACT: sb9|10 + low3 7|0 + low3 4|5 pairs sharp.
- BLOCK-CENSUS: stride map sb9-upper + sb10 entry.
- FORGE-SPLIT: PRE decoupled, TAIL canonical 20/20.
- Q46-REPRO: 6986-s9 fire / 6994-s9 dead recheck.
- DEEP-REPRO: 8165 one-off replicate + 8159/6997 dead.
- S3.11-READY: full map holds jointly (verdict below).

## Method (0xE05, fire = dc_M>dc_B OR sav>=2)
- Rebuild from Q49 §Method: T=match input (B=A[:16]),
  C=broken (Bc=B^0x5A); PRE=pre+A+B(C), pre=ABx64;
  TAIL=A+B(C)+TAIL, tail=AABBx256; sav=len(enc_C)-
  len(enc_M); dc via parse_comp; T-first convention.
- Builds: dkey=Random(seed*1000033+d*1013+7).randbytes
  (d); fixA=Random(seed*1000033+7).randbytes(9000)[:d];
  alt=Random(seed*7919+d*1000033+13).randbytes(d).
- Seeds s8/s15/s22 (+s9 R5). Layout TAIL canonical
  except R4/R5 paired PRE+TAIL.

## Batches (274 probes / 548 encodes; quota >=400 MET;
## 0 ENCFAIL, 0 PERR)
- R1 CENTERS: 90. 8146 56 9/9; 8153 49 9/9; 8186 149
  9/9; 6984 41 9/9; 7009 48 9/9; 7012 41 9/9; 8156 49
  9/9; 8181 156 9/9. All dc2/1, lens canonical per d.
  6981: 48 7/9 + dead s15-alt + sav100 s22-alt (EXACT
  Q49 replicate, combo-identical). 8179: 156 8/9 +
  sav157 s15-alt (EXACT Q49 replicate, combo-identical).
- R2 EDGES: 70. 8144 dead 4/4; 8145 s8/s22 56 4/4,
  s15 1F/2D (dead dkey/fixA, fire alt); 8176 dead 4/4;
  8177 s8/s22 156 4/4, s15 2F/1D (fire dkey/alt, dead
  fixA). 8152|53: 49 8/8 both. 8184: 149 3/4 +
  sav110 s22-alt dc3/2 (lm8236/lb8346); 8185: 149 4/4.
  8149: 56 3/4 + dead s22-alt dc2/2 (lm=lb=8336);
  8150: 49 4/4. 8181: 156 4/4; 8182: 149 3/4 +
  sav150 s22-dkey. 8157: 49 4/4; 8158: dead 4/4.
  8189: 149 4/4; 8190: dead 4/4.
- R3 CENSUS (s15 dkey TAIL): 44. dead: 6970,7001,7032,
  7187,7218,7249,7280,7311,7342(dc2/2),7373,7404,8192,
  8200. fire: 7063 sav70 dc3/2; 7094/7125 41; 7156
  sav129; 7435-7528 sav82 x4; 7559/7590 sav75; 7621
  sav107; 7652 sav139; 7683-7807 sav140 x5; 7838 sav77
  dc3/2; 7869 sav110 dc2/1; 7900 sav79; 7931 48;
  7962-8086 49 x5; 8117/8148 56; 8151 49; 8179 156;
  8185 149. All other firing dc2/1.
- R4 FORGE-SPLIT: 40. TAIL canonical 20/20 (8146 56,
  8153 49, 8186 149, 6984 41, 7009 48, 7012 41, 8156
  49, 8181 156, 8145 56, 8177 156). PRE: sav9 flat
  13/20; dead 7/20 (8146 2/2, 8145 2/2, 8177 2/2,
  6984-s8 1/2 with s22 sav9). PRE-dead + TAIL-
  canonical pairs 7/7.
- R5 Q46: 12. 6986-s9: PRE sav9 3/3, TAIL sav41 3/3
  (all builds). 6994-s9: dead 6/6 (3 builds x 2
  layouts).
- R6 DEEP: 18. 8165: dead 5/6, FIRE 1/6 alt-s8
  sav110 dc2/1 (lm8218/lb8328) — same-combo Q49
  replicate. 8159 dead 6/6; 6997 dead 6/6.
- Determinism: R4nR1 20/20 + R2nR1 16/16 + R3nR1
  (8179-s15-dkey) 1/1 = 37/37 agree, lens identical.

## Coords (S3.11 forge math; new cells)
- Pre-boundary: 8144 sb9-7-506 dead; 8176 sb9-7-510
  dead. Holes: 8145 sb9-0-507, 8177 sb9-0-511 (Q49).
- New dead: 8158 sb9-5-508 (4/4); 8190 sb10-5-0
  (4/4); 8192 sb10-7-0; 8200 sb10-7-1.
- suf508 run: 8153(0)-F49, 8156(3)-F49, 8157(4)-F49,
  8158(5)-DEAD, 8159(6)-DEAD.
- Exotics: 8184 sb9-7-511 sav110 dc3/2; 7869
  sb9-4-472 sav110 dc2/1; 8149 sb9-4-507 dead dc2/2;
  7342 sb9-5-406 dead dc2/2; 7063 sb9-6-371 sav70
  dc3/2; 7838 sb9-5-468 sav77 dc3/2; 8182 sb9-5-511
  sav150.
- No-step: 8152|53 sb9-7-507|sb9-0-508 both 49;
  8184|85 sb9-7-511|sb10-0-0 both 149.

## Findings
- 8 centers sav-exact 72/72 across 3 seeds x 3
  builds; canonical lens per d (lb 8251/8383/7075/
  7103 bands).
- Fragile caveats replicate combo-identically (6981
  dead-s15-alt + sav100-s22-alt; 8179 sav157-s15-
  alt) -> deterministic A-gating, not noise.
- 7|0 edges sharp: 8144|45 D|F 8/8, 8176|77 D|F 8/8
  (s8/s22); s15 A-gating matches Q49 5-build splits
  on 3-build subset (8145 dead dkey/fixA; 8177 dead
  fixA).
- sb9|10: no step (8184|85 both 149); 8152|53 no
  step (both 49). LOW3 4|5 steps hold: 8149|50 56|
  49, 8181|82 156|149 (modulo 1-combo exotics each).
- sav110 FAMILY x4: 8165-s8-alt (Q49+Q50 repro),
  8184-s22-alt dc3/2, 7869-s15-dkey dc2/1 (+Q49
  8165 only). Alt-keyed 2/4, dkey 1/4.
- Symmetric-dc dead (sav0 dc2/2) x2: 8149-s22-alt,
  7342-s15-dkey. Distinct from dc1/1 dead.
- Off-by-one savs: 8182 sav150 s22-dkey (joins 8179
  sav157 class); PRE sav9 flat 13/13 where firing.
- Census dead zones (stride-31 coarse): ~6970-7032,
  ~7187-7404; tier runs 82 x4, 140 x5, 49 x5; sb10
  mixed onset (8185/86/89 fire 149; 8190/92/200
  dead).
- 8151-s15 gap CLOSED: fires 49 (sb9-6-507).
- FORGE-SPLIT holds jointly: 7 PRE-dead combos all
  TAIL-canonical; 6984 PRE seed-gated (s8 D/s22 F)
  with TAIL 41 fixed.
- 6986-s9 fires 6/6 (PRE9/TAIL41); 6994-s9 dead 6/6.

## Verdicts
- Q49-ADOPT: ADOPTED wholesale + corroborated on all
  re-probed legs (counts above).
- CLOSURE-CENTERS: CONFIRM — 72/72 sav-exact; 2
  fragile patterns combo-identical to Q49.
- EDGES-EXACT: CONFIRM — 7|0 sharp 16/16; sb9|10 +
  8152|53 no-step; 4|5 steps hold modulo bounded
  1-combo exotics.
- BLOCK-CENSUS: MAP-RECORDED (descriptive; 44
  cells) — dead zones + tier runs + sb10 mixed
  onset; stride-31 coarse, boundaries unbisected.
- FORGE-SPLIT: CONFIRM — TAIL-canonical 20/20
  independent of PRE (dead or sav9).
- Q46-REPRO: CONFIRM — 6986 forge-fire 6/6; 6994
  anomaly sustained 6/6.
- DEEP-REPRO: CONFIRM — 8165 same-combo fire repro
  (deterministic); 8159/6997 dead +6/6 each.
- VARIANT-IMMATERIAL: SUSTAINED — new dead cells
  (8158/8190) neighbor firing canonical cells;
  35/35 (Q49) + 20/20 (Q50 R4) decoupled.
- LIVE-S3.11-LEG: stays CUT (no counter-evidence).
- HOLE-LEAD: CONFIRM — sharp suf-start edges +
  s15 A-gating reproduced.
- LOW3-TIER / TIER-2STEP: SUSTAINED (steps in
  place; full-stripe exception carries).
- DC-FLAT: PARTIAL — canonical 2/1-F + 1/1-D holds
  except bounded exotics: dc3/2 x3 (7063, 7838,
  8184-alt), dc2/2 symmetric-dead x2 (8149-alt,
  7342).
- S3.11-READY: MAP-HOLDS-JOINTLY YES — every
  settled verdict re-verified in one pass holds;
  new finds bounded (sav110 x2 new, sym-dc-dead
  x2, dead cells 8158/8190, off-by-one 8182).
  READY declaration = coordinator call; carries
  below.

## Gaps -> Q51 candidates
- sav110 family mechanism (8165/8184/7869 + census
  for more; alt 2/4 vs dkey 1/4; dc 2/1 vs 3/2).
- Symmetric-dc dead class (8149-alt, 7342): census
  + build sweep.
- 8158/8190 dead cells: seed/build sweep (hole vs
  deep); suf508 low3-ladder bisection (0-7).
- Census dead-zone bisection (~6970-7032, ~7187-
  7404 edges; stride-31 too coarse for steps).
- sb10 map past 8200; sub-6970 extent.
- 8182-sav150 / 8179-sav157 off-by-one class.
- 6981 B1-leading fragility mechanism (Q49 carry,
  untouched); 6994-s9 anomaly (Q46-forge delta).
- B2 full-stripe LOW3 exception (Q48 carry).
- No commits. Q50 own counts: 274 probes / 548
  encodes (R1 90; R2 70; R3 44; R4 40; R5 12; R6
  18). 0 ENCFAIL, 0 PERR. Dupes 37/37 agree.

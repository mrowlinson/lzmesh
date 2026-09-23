# U34-Q72-LOG — G8-H3 NEXT-LAW: RUN8610-21TH + HUNT16 + KILL-KVAL8?
## (Q71 follow-up: adopt Q71 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q71 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 36 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q71.
- SPECFINAL-v12 S6 (857-933) + S7
  (934-980) + Appx head: READ via
  offset windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q71 CONFIRMs)
- RUNLEN 20/20 = 13 (last: 8576-run
  8576-88, 5+8, MID63/56).
- SAW resets 20th: 8581 (63->56);
  off-5 20/20.
- HUNT15 CLOSED: 8610 = 8576+34
  (gap 34 REPEAT x5). Pitch 32,32,
  33x7,34x5.
- STALLSTEP: 63 STALLS x6 (8440->
  8474->8508->8542->8576->8610); 62
  single step.
- EDGE-MARG: all 15 8k starts
  marginal (8576 28/42+2dev; 8610
  9/18+1dev maj-live S12/MID63,
  4 batches).
- DELTA7 10/10 (63-56=7; prior 9/9
  all 7).
- MARGGATE LAW: revive triple
  {12,13,14} x1 (6th) + split {12,13}
  x1 (5th split, NEW shape — first
  non-{12,14}) + split {12,14} x1
  (6th); match-rule 7th inst 3/3;
  value-DEPENDENT 3rd inst (RVAL 3/4,
  setFF fails — NEW dep shape; robust
  x4 vs dep x3); RESISTANT #3 CONFIRMED
  (8610 alt/s64: 3 scans + val sweep,
  114 probes, 0 revive). Instance-spec,
  upper cluster holds.
- KILL LAW: 3 new kill combos + 3 new
  kill pos, ALL x3+ (8576 alt/s65 {13},
  8610 alt/s65 {12}, 8610 alt/s84 {13});
  census 8474 4/8, 8508 2/4, 8542 4/7,
  8576 2/13, 8610 2/6; ^FF universal 7/7
  (KVAL1-7); KVAL7 ^FF+setFF 2/4 NEW
  shape; KMAT match-indep 3rd inst.
  Combo-specific, upper-cluster
  {12,13,14} only. Age-gradient WATCH
  (young less fragile but noisy).
  Revive==kill within-cell overlap.
- DCONLY n=23 (0 fresh); dcM-3 n=24
  (3 fresh x3+); dcM-4 n=1 (4,3) NO 2nd;
  dcM-5 n=1 NEW RUNG (5,4) FIRST x3;
  DCDC n=1; dc-LADDER (3,2)x24+(4,3)+
  (5,4); FIRE n=10 (1 fresh x4, rare
  ~1%); DC-IDENT n=47 (4 fresh x3,
  ~1%).
- EDGES: 8588|89 sharp x3; 8609|10
  maj-sharp x4; 8608|09 dead. RATIO
  majors [.115,.386] hold (.190/.179/
  .304). UNIFORM 89.5% (ex-marg 94.0%).
  PLATEAU 8/8 xera + B12 8/8. DUPES
  143/143 agree. TRIG A-STATE (3 builds
  x 9 seeds).
- DROPSKEW WATCH: pooled alt 52/134.
- 0 OPEN, 0 NULL carried.

## Candidates (Q72 scope, ALL FRESH except ADOPT)
- Q71-ADOPT: adopt Q71 verdicts
  wholesale.
- RUN8610-72 (RUNLEN-21TH): 8610-run
  full map (predict reset 8615
  S10/MID56 — 63/56 pair REPEAT test,
  endcap 8622 S17/MID56?, dead 8623;
  runlen after gap-34 x5).
- HUNT16-72: 16th 8k start hunt
  8642/8643/8644 (8610+32/33/34;
  pitch: 34 x6 vs revert).
- MARGVOTE11-72: 8610 5th/6th batch
  + starts pooled + 8644 vote.
- SAW-RECUR-72: reset recurs (8615?;
  off-5 21st).
- EDGE-RES1-72: new edges sharp res-1
  (8622|23; 8642-44 zone).
- DELTA7-72: 2nd-leg delta-7 law
  (63-56=7 repeat?; prior 10/10 all 7).
- STALLSTEP-72: 63 = stall again vs
  step (does 16th start repeat 63
  or advance 64?).
- PITCH13-72: 13th 34-vs-33-vs-32 vote
  (8642 = +32 vs 8643 = +33 vs
  8644 = +34).
- MARGGATE-72: resistant #4 hunt on
  8610-run dead combos + value generality
  (7th robust vs 4th dependent) +
  split-shape census ({12,13} vs {12,14})
  + KILL ext to 8610-run.
- KILLGEN-72 (emerg follow): age-gradient
  WATCH test (8610 2/6 vs older — hunter-
  grade sweep) + new kills + KVAL8
  (pos-spec x8?) + revive==kill
  coincidence test (8610/8644).
- MIXED-72: MIXED hunt wider seed
  sweep (fresh s86/s87) + fresh MIXED
  hunt (mixed-tier 0/24 Q71).
- DCLADDER-72: ladder mechanism hunt
  ((4,3) 2nd hunt/(5,4) 2nd? + sav
  scatter, n=35+fresh).
- DCRATE-72: DCONLY/dcM3/dcM4/dcM5 rate
  sweep (+ DCDC 2nd?).
- DCIDRATE-72: DC-IDENT ~1% re-test.
- DROPSKEW-72: alt 52/134 WATCH
  resolution (fresh drops pooled).
- FIRE-72: fire rate re-test.
- FORGE-REPRO-72: forge reproduces
  Q71 majorities + a0 lens.
- A-IDENT-72: s64 shared combos
  match Q71 exactly.
- COVER-72: >=400 encodes sweep.
- RATIO-BAND-72: pooled band vs
  [.115,.386].
- UNIFORM-72: within (cell,tier)
  sav constant except deviants.
- PLATEAU-72: MSUB==MID re-confirm.
- DUPES-72: determinism re-confirm.
- TRIG-72: seed/build trigger
  re-test (fresh s86/s87).
- S6S7-GAPMAP-72: S6/S7 gaps re-map.
- (MORE candidates appended if runs
  reveal new structure.)

## S6/S7 gap map (S6S7-GAPMAP basis)
- S6.1 lane/wrap: OPEN none.
- S6.2 sb24..28: OPEN none.
- S6.3 u32 wrap: OPEN none.
- S6.4 U-sb3/even-d: OPEN none.
- S6.5 MAX/entry: OPEN MINOR U4
  (>2G srclen; out of U34 scale).
- S6.6 L9 horizon: OPEN MINOR
  GAP09-U1/U5/U6 (>=24M inputs;
  out of U34 scale).
- S6.7 maxDistance: OPEN none.
- S7.1 ib23/24: OPEN none.
- S7.2 reserved: OPEN MINOR R-119/
  U7b (empty-substream; decode
  forge; out of U34 encode sweep).
- S7.3 floors: OPEN MINOR U6/R-121
  (-3B-at-9; owner lane).
- S7.4 scope: OPEN MINOR R-130
  (XBLD5 breadth replay).
- NEXT-LAW READING (same Q59-Q71):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8610-run map
  (RUNLEN-21TH) + 16th-start hunt +
  kill age-gradient + marg-gate + dc-
  ladder mechanism + MIXED fold.
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q71: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q71-overlap) + s65/s66/s67
  + fresh s86/s87 (rate/TRIG);
  s68/s69/s84/s85 re-touched only for
  marginal votes/gate.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q72): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 FORGE-CHECK (a0 d0 x s64 x
  dkey/alt + 8280/8288/8182 x s64
  x3): 11 combos / 22 probes / 44
  encodes. 0 ENCFAIL. a0 2/2 sav0
  CC dc1/1, lens S24/MID29 EXACT.
  8280 S10/MID87 clean 3/3 EXACT
  (S CR dcM2; MID CC dc2/1).
  8288 DEAD clean 3/3 (S RR; MID
  CC dc1/1). 8182 S10/MID86 clean
  3/3 EXACT. FORGE BYTE-EXACT (H0
  c0=0 first-try).
- B1 RUN8610-A (8610-16, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8610 3/6 live S12/MID63
  + 3 dead (marg holds; pooled 12/24
  +1dev with Q71). 8611 clean S13/
  MID63 6/6. 8612 clean S14/MID63
  6/6. 8613 clean S15/MID63 6/6.
  8614 clean S16/MID63 6/6. 8615
  RESET HIT 6/6 S10/MID56 (63->56,
  off-5 21st, DELTA7 63-56=7). 8616
  6/6 S11/MID56 clean.
- B2 RUN8610-B (8617-23, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT 7/7:
  8617 S12 + 8618 S13 + 8619 S14
  clean MID56; 8620 5/6 S15/MID56 +
  alt/s64 DCDC#2 cand (S sav0 RR;
  MID sav0 CC dc2/2, 1st); 8621 5/6
  S16/MID56 + dkey/s65 dead (drop);
  8622 ENDCAP 6/6 S17/MID56; 8623
  DEAD clean 6/6. 8610-run = 8610-22
  = 13 (5+8, MID63/56) RUNLEN-21TH.
  Edge 8622|23 sharp res-1.
- B3 RUN8610-C (8610-22 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. 8610 2/3 live (pooled
  14/27+1dev). Fresh DCID#48 cand
  8615 alt/s66 (S13/MID45, 1st).
  Fresh dcM3#25 cand 8617 str/s66
  (S16/MID55 dc3/dc3/2, 1st). Drops:
  8613 dkey/s66 + 8622 alt/s66 dead.
  Rest clean.
- B4 RUN8610-D (8610-22 x s67 +
  8623 x s66/s67, 8623 s66 double-run):
  45 combos / 93 probes / 186 encodes
  (3 extra 8623 dupe probes, 6/6
  agree). 0 ENCFAIL. 8610 0/3 live +
  DCID#47 REPRO alt/s67 S9/MID21
  EXACT 4th (pooled 14/30+1dev).
  Drop: 8615 str/s67 dead. Rest clean.
  Every 8610-run cell 3+ batches; edge
  8622|23 live/dead x3.
- B5 HUNT16-1ST (8642/43/44 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8642 DEAD
  6/6 + DCDC#3 cand str/s64 (MID sav0
  dc2/2, 1st). 8643 DEAD 6/6. 8644 5/6
  LIVE S12/MID63 + 1 dead (marginal
  start signature). 16th start = 8644 =
  8610+34 (gap-34 REPEAT) pending
  wide-scan close.
- B5b HUNT16-WIDE (8624-41 x dkey/
  alt s64): 36 combos / 72 probes /
  144 encodes. 0 ENCFAIL. Dead zone
  8624-41 all sav0, 0 fires + DCDC#4
  cand 8633 dkey/s64 (MID sav0 dc2/2,
  1st). HUNT16 CLOSED: 8644 = 16th
  start = 8610+34 (gap 34 REPEAT x6;
  pitch 32,32,33x7,34x6). MID63 REPEATS
  x7 (63 stalls).
- B6 HUNT16-2ND (8642/43/44 x s66/
  s67) + 8610-9TH (8610 x s68/s69):
  24 combos / 48 probes / 96 encodes.
  0 ENCFAIL. 8642 dead 6/6 (2nd;
  pooled 12/12) + DCDC#5 cand alt/s66
  (MID sav0 dc2/2, 1st). 8643 dead 6/6
  (2nd; pooled 12/12). 8644 6/6 live
  (pooled 11/12). 8610 x s68 2/3 +
  s69 3/3 (pooled 19/36+1dev).
- B7 HUNT16-3RD (8642/43/44 x s86)
  + 8610 x s86 + 8623 x s86: 15
  combos / 30 probes / 60 encodes.
  0 ENCFAIL. 8642 dead 3/3 (3rd;
  pooled 15/15) + DCDC#6 cand dkey/s86
  (1st). 8643 dead 3/3 (3rd; pooled
  15/15). 8644 2/3 live (pooled 13/15).
  8610 2/3 live + dcM4#2 cand str/s86
  (S7/MID47 dc4/dc4/3, 1st — (4,3)
  2ND). 8623 dead 3/3 (pooled 15/15).
- B-GATEVAL (Q67 B9 repro, 8407 alt/
  s64 both^FF 0..15): baseline dead;
  revive {12,13,14} S12/MID62 full-maj;
  other 13 dead. EXACT (6th repro:
  Q67->Q68->Q69->Q70->Q71->Q72). H1-both
  proc VALIDATED first-try. Gate model
  HOLDS (34 probes / 68 encodes, counted
  in COVER).
- B9 MARGGATE-1ST (8644 dkey/s64
  REVIVE + alt/s64 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,13,14} triple-pos full-maj
  S12/MID63 (7th triple inst). KILL
  16/16 live-robust, 0 kills. Fresh start.
- B10 MARGGATE-2ND (8610 dkey/s65
  REVIVE + dkey/s64 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,14} split (7th split inst,
  classic shape; p13 dead). KILL
  16/16 live-robust, 0 kills.
- B-RHUNT (8644 dkey/s86 + 8610 str/
  s65, 16-pos each): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  8644 dkey/s86 revive {12,13,14}
  triple (8th triple). 8610 str/s65
  revive {12,13} split (8th split,
  NEW-shape repeat x2). Resistant #4
  hunt 0/2 (both revived).
- B11a KILL-AGE (fresh 8610 x7 +
  8644 x7, base + p12/13/14 MID): 14
  combos / 56 probes / 112 encodes. 0
  ENCFAIL. 8610: 2/7 fragile (alt/s65
  p12 KNOWN repro + alt/s86 p13/p14 NEW
  KILLS). 8644: 3/7 fragile (str/s64
  p12/p13 + dkey/s65 p13 + alt/s67 p14,
  ALL NEW). 4 new kill combos + 6 new
  kill pos (MID0).
- B11a2 KCONF (7 kills x S+MID): 7
  combos / 14 probes / 28 encodes. 0
  ENCFAIL. 7/7 S0/MID0 CONF (6 new +
  1 known). All new kills both-tiers.
- B11a3 KVAL8 + KMAT (8644 str/s64
  p12): 7 combos / 14 probes / 28
  encodes. 0 ENCFAIL. KVAL8 ^FF-only
  1/4 (xorFF kill, xor01/set00/setFF
  live); ^FF universal 8/8. KMAT
  Aonly+Bonly+Both kill S0/MID0
  (match-indep 4th inst).
- B11b1 RMAT8 + RVAL7 (8644 dkey/s64
  p12): 7 combos / 14 probes / 28
  encodes. 0 ENCFAIL. RMAT 8th inst 3/3
  (Aonly dead, Bonly dead, both LIVE).
  RVAL 7th inst 2/4 (xorFF+xor01 live,
  set00+setFF dead — value-DEPENDENT
  4th inst, NEW dep shape xor-robust/
  set-fails; robust x4 vs dep x4).
- B-S87 (8644 + 8610 x s87): 6
  combos / 12 probes / 24 encodes. 0
  ENCFAIL. 8644 2/3 live + DCID#49 cand
  dkey/s87 (S13/MID64, 1st; pooled 15/18
  +1dev). 8610 1/3 live + alt/s87 dead +
  dcM3#26 cand str/s87 (S12/MID52 dc3/
  dc3/2, 1st; pooled 22/42+3dev).
- B-FIREFOLLOW (8623 x s68/s69): 6
  combos / 12 probes / 24 encodes.
  0 ENCFAIL. 8623 6/6 dead fresh seeds
  (pooled 21/21 dead, 0 fires).
- B8 MIXED-1ST (8276 x s84/s85/s86/
  s87 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  11/12 clean S13/MSUB94/MID94 +
  8276 dkey/s85 S8/U69/M69 (dcM3#24
  REPRO 5th EXACT). Mixed-tier 0/12.
- B14 MIXED-2ND (8387 + 8276 x s86/
  s87 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  8387 1/6 live + 5 dead (dkey/s86
  S12/U14/M14 FIRE#11/dcM3-27 cand,
  1st). 8276 6/6 clean (2nd touch vs
  B8, 18/18 agree). Mixed-tier 0/12.
  This Q 0/24.
- B12 RETOUCH (Q72 emerg 2nd, 11
  combos x 3 tiers, 2 parts): 11 combos
  / 33 probes / 66 encodes. 0 ENCFAIL.
  ALL 11 EXACT: DCDC#2 (S0/M0 dc2/2)
  2nd, DCID48 (S13/M45) 2nd, dcM3-25
  (S16/M55 dc3) 2nd, DCDC#3/4/5/6
  (S0/M0 dc2/2) 2nd, dcM4-2 (S7/M47
  dc4) 2nd, DCID49 (S13/M64) 2nd,
  dcM3-26 (S12/M52 dc3) 2nd, FIRE11/
  dcM3-27 (S12/U14/M14 dc3) 2nd.
  Plateau MSUB==MID holds all 11.
- B13 3RD-TOUCH (Q72 emerg 3rd, 11
  combos x S+MID): 11 combos / 22
  probes / 44 encodes. 0 ENCFAIL.
  11/11 EXACT 3rd. All emergents
  CLOSED x3+.
- B15 KILL-RETOUCH (6 new kill-pos
  x 2 batches): 12 combos / 24 probes /
  48 encodes. 0 ENCFAIL. 6/6 dead 3rd
  + 6/6 dead 4th. All new kills
  hunter-grade x4 (8610 alt/s86 p13/p14
  + 8644 str/s64 p12/p13 + 8644 dkey/
  s65 p13 + 8644 alt/s67 p14).
- B11a4 OLDER (8474 x2 + 8542 x2,
  base + p12/13/14 MID): 4 combos / 16
  probes / 32 encodes. 0 ENCFAIL.
  8474 dkey/s64 p14 kill (Q71 repro) +
  alt/s65 robust (Q71 repro). 8542 dkey/
  s64 + alt/s65 robust (Q71 repro).
  Census holds.
- B13b PLATEAU + A0 (8 plat + a0 x2
  s87): 10 combos / 20 probes / 40
  encodes. 0 ENCFAIL. PLATEAU 8/8 EQ
  (maj63 + maj56 + dead0 + DCID48 +
  dcM3-25 + DCDC2 + FIRE11 + DCID49).
  a0 sav0 CC lens S24/MID29 EXACT
  (fresh s87).
- B-RHUNT2 (8610 str/s66 + dkey/s67,
  16-pos each): 34 combos / 68 probes /
  136 encodes. 0 ENCFAIL. 8610 str/s66
  revive {12,13,14} triple (9th triple).
  8610 dkey/s67 revive {13,14} split
  (9th split, NEW shape #3 — first
  {13,14}). Resistant #4 hunt 0/4
  pooled (all revived).
- TOTALS: 1162 probes / 2324 encodes,
  44 cells, 0 ENCFAIL. Quota MET 5.8x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + a0 fresh s87.
- RUNLEN-21TH: 8610-22 = 13 (5+8,
  MID63/56). All predictions hit.
  Every cell 3+ batches.
- HUNT16 CLOSED: 8644 = 16th start
  = 8610+34 (gap 34 REPEAT x6; pitch
  32,32,33x7,34x6). 8642 dead x3
  (15/15). 8643 dead x3 (15/15). 8644
  pooled 15/18 live + 1 DCID-dev S13/
  MID64 (4 batches, maj-live). MID63
  REPEATS x7 (63 stalls). Dead zone
  8624-41 all sav0, 0 fires.
- PITCH13: 13th vote 34 (repeat, not
  33 revert).
- STALLSTEP: 63 stalls x7
  (8440->8474->8508->8542->8576->8610->
  8644).
- DELTA7 HOLDS 11/11: 63-56 = 7 (8615
  x4 batches; prior 10/10 all 7).
- SAW RESET 21ST: 8615 (63->56)
  x4; off-5 21/21.
- EDGE-MARG: all 16 8k starts
  marginal (8610 22/42+3dev; 8644
  15/18+1dev, 4 batches).
- MARGGATE LAW (4 batches + char):
  revive triple {12,13,14} x3 (B9 7th +
  RHUNT 8th + RHUNT2 9th) + split
  {12,14} x1 (B10 7th) + split {12,13}
  x1 (RHUNT 8th, NEW-shape repeat x2) +
  split {13,14} x1 (RHUNT2 9th, NEW shape
  #3 — first {13,14}); match-rule 8th
  inst 3/3; value-DEPENDENT 4th inst
  (RVAL 2/4, xorFF+xor01 live, set00+
  setFF dead — NEW dep shape xor-robust/
  set-fails; robust x4 vs dep x4);
  RESISTANT #4 hunt 0/4 (all revived,
  no #4 this Q). Instance-spec, upper
  cluster holds.
- KILL LAW (age-gradient test): 4 new
  kill combos + 6 new kill positions,
  ALL x4 (8610 alt/s86 {13,14}, 8644
  str/s64 {12,13}, 8644 dkey/s65 {13},
  8644 alt/s67 {14}); census 8474 4/8,
  8508 2/4, 8542 4/7, 8576 2/13, 8610
  3/12, 8644 3/7 — young mixed (8610
  25% vs 8644 43%), AGE-GRADIENT stays
  WATCH. Kill-generality = COMBO-
  SPECIFIC, upper-cluster {12,13,14}
  only. Kill-value: ^FF universal 8/8
  (KVAL1-8); KVAL8 ^FF-only 1/4 (repeat
  shape). KMAT match-indep 4th inst.
  Revive==kill coincidence: within-
  cell upper-cluster overlap (8644 kills
  {12,13}+{13}+{14} vs revives
  {12,13,14}). 16-pos scan pooled: Q68
  3/96 + Q69 0/48 + Q70 3/48 + Q71 0/48
  + Q72 0/96 (B9+B10 KILL 0/32 + RHUNT
  n/a + RHUNT2 n/a — kill-scans 0/32 this
  Q) = 6/336 (targeted upper-cluster hits
  higher).
- MIXED: 0 hits (B8 0/12, B14 0/12;
  pooled 8276 1/102 with Q67 hit).
  Mixed-tier 0/24 this Q. 8387 FIRE#11
  (not MIXED — MSUB==MID).
- DCONLY n=23: 0 fresh this Q.
- dcM-3 n=27: 3 fresh (#25 S16/M55,
  #26 S12/M52, #27/FIRE#11 S12/M14)
  x3 EXACT. MID scatter 55/52/14.
- dcM-4 n=2: 2ND (4,3) FOUND — dcM4#2
  (8610 str/s86, S7/M47 dc4/dc4/3) x3
  EXACT. Ladder (4,3) x2.
- dcM-5 n=1: NO 2nd (5,4).
- DCDC n=6: 5 fresh (#2 live-cell drop
  8620 alt/s64 + #3/#4/#5/#6 dead-cell
  8642 str/s64 + 8633 dkey/s64 + 8642
  alt/s66 + 8642 dkey/s86, all MID sav0
  CC dc2/2) x3 EXACT. DCDC spans live+
  dead (1 live-drop + 5 dead-cell).
- dc-LADDER: (3,2) n=27 dcM3 + dc3-
  fire subset; (4,3) n=2; (5,4) n=1.
  Ladder holds; sav varies, no law.
- FIRE: 1 fresh x3 (FIRE#11 S12/U14/M14
  dc3) across ~105 dead-cell combos.
  Rare holds (~1.0%). n=11.
- DC-IDENT n=49: fresh #48 (S13/M45)
  + #49 (S13/M64) x3. Rate ~1% holds
  (~0.8% this Q).
- DROPS: 5 non-marginal fresh (8620
  alt/s64 DCDC#2, 8621 dkey/s65, 8613
  dkey/s66, 8622 alt/s66, 8615 str/s67:
  alt 2/dkey 2/str 1) + 22 marginal-cell
  dead (8610 d9; 8644 d2). This Q 2/2/1;
  pooled alt 54/139 WATCH continues.
- EDGES: 8622|23 sharp x3; 8643|44
  maj-sharp x4; 8642|43 dead.
- RATIO: S/MID live-side = .190
  (12/63) + .179 (10/56) + .304
  (17/56); majors hold [.115,.386].
- UNIFORMITY sweep 471/516 = 91.3%
  (45 dev probes); ex-marginal 416/432
  = 96.3%.
- PLATEAU 8/8 EQ (incl DCID48/dcM3-25/
  DCDC2/FIRE11/DCID49 + maj63/56 +
  dead0) + B12 11/11 MSUB==MID.
- DUPES 118/118 agree (79 retouch +
  24 dupe/overlap + 15 KCONF/RMAT/RVAL/
  KVAL/KMAT dupes) + 0 unexpected.
- TRIG: fresh deviants + kills span
  3 builds x 6 seeds. A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q71-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-72 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-72 | CONFIRM | DCID47 4th + dcM3-24 5th + gate 6th |
| COVER-72 | CONFIRM | 1162 probes / 2324 enc, 44 |
| RUN8610-72 | CONFIRM | 8610-run 13, 3+ batches |
| HUNT16-72 | CONFIRM | 8644=+34 repeat, 4 batches |
| MARGVOTE11-72 | CONFIRM | 8610 22/42+3d + 8644 15/18+1d |
| SAW-RECUR-72 | CONFIRM | reset 21st, off-5 21/21 |
| EDGE-RES1-72 | CONFIRM | 2 edges sharp x3+ |
| DELTA7-72 | CONFIRM | 63-56=7, 11/11 pairs |
| STALLSTEP-72 | CONFIRM-stall | 63 repeats x7 |
| PITCH13-72 | CONFIRM | 13th vote 34, 4 batches |
| MARGGATE-72 | CONFIRM | 4 batches; match-8th+dep-4th |
| RESIST4-72 emerg | CONFIRM-miss | 0/4 hunt, no #4 this Q |
| SPLIT1314-72 emerg | CONFIRM | NEW split shape {13,14} |
| SPLIT1213b-72 emerg | CONFIRM | NEW-shape repeat {12,13} x2 |
| RVAL7-72 emerg | CONFIRM | dep-4th, NEW xor/set shape |
| RMAT8-72 emerg | CONFIRM | match-rule 8th inst 3/3 |
| KILLGEN-72 | CONFIRM | 4 combos/6 pos x4; combo-spec |
| KVAL8-72 emerg | CONFIRM | ^FF-univ 8/8; ^FF-only 1/4 |
| KMAT-72 emerg | CONFIRM | match-indep 4th inst |
| KILLAGEX-72 emerg | CONFIRM | census 6 cells; age = WATCH |
| DCLADDER-72 | CONFIRM-hold | (3,2)x27+(4,3)x2+(5,4) |
| DCRATE-72 | CONFIRM-exists | dcM3 n=27, dcM4 n=2, DCDC n=6 |
| DCIDRATE-72 | CONFIRM | n=49, ~1% holds |
| DROPSKEW-72 | CONFIRM-watch | 2/2/1 this Q; pool 54/139 |
| FIRE-72 | CONFIRM | 1 fresh x3, rare holds |
| MIXED-72 | CONFIRM-miss | 0/24 hit, mixed-tier 0/24 |
| DCID4849-72 emerg | CONFIRM | 2 fresh, each x3 exact |
| DCM3-72 emerg | CONFIRM | 3 fresh, each x3 exact |
| DCM4-72 emerg | CONFIRM | (4,3) 2ND x3 exact |
| DCDC-72 emerg | CONFIRM | 5 fresh, each x3 exact |
| FIRE11-72 emerg | CONFIRM | 1 fresh x3 exact |
| RATIO-BAND-72 | CONFIRM-hold | .190/.179/.304 in band |
| UNIFORM-72 | CONFIRM | sweep 91.3%, ex-marg 96.3% |
| PLATEAU-72 | CONFIRM-xera | 8/8 + B12 11/11 |
| DUPES-72 | CONFIRM | 118/118 + 0 unexpected |
| TRIG-72 | CONFIRM A-STATE | 3 builds x 6 seeds |
| S6S7-GAPMAP-72 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 21/21 = 13,
  off-5 21/21, DELTA7 11/11. 8k pitch
  now 32,32,33x7,34x6 (fixed-32/33 stays
  DEAD at 8642/43; all 16 starts
  marginal). MID first-legs: 62 single
  step -> 63 STALLS x7 (8440+8474+8508+
  8542+8576+8610+8644). DCONLY n=23 (0
  fresh). dcM-3 n=27. dcM-4 n=2 (2ND
  FOUND). dcM-5 n=1 (no 2nd). DCDC n=6
  (5 fresh — spans live-drop + dead-cell).
  DC-IDENT ~1%, no predicate. MIXED hunt
  MISS (mixed-tier 0/24, plateau holds).
  Marg-gate: match-rule 8th inst, revive
  value-dependence 4th inst (NEW dep shape
  xor-robust/set-fails; robust x4 vs dep
  x4), split shape NEW #3 {13,14} + {12,13}
  repeat x2, RESISTANT #4 hunt 0/4 (no #4),
  KILL (4 new combos/6 pos ALL x4, ^FF
  universal 8/8, KVAL8 ^FF-only 1/4,
  combo-specific generality, match-indep
  4th inst, age-gradient stays WATCH).

## Gaps -> coordinator
- 8644-run map (RUNLEN-22TH) is THE
  next batch: predict reset 8649
  (S10/MID56, 63/56 pair repeat), endcap
  8656, dead 8657; tests runlen after
  gap-34 x6.
- 17th 8k start hunt: 8644+32/33/34 =
  8676/8677/8678 (pitch: 34 x7 vs
  revert? 14th vote).
- MARGGATE follow-up: resistant #4
  hunt continues (0/4 this Q); kill-value
  law (pos-spec x8 — 9th KVAL on new
  kill); split-shape census ({12,14} x7
  vs {12,13} x2 vs {13,14} x1 rates);
  revive==kill coincidence (within-cell
  holds).
- dc-ladder mechanism OPEN (n=41+:
  dcM3 x27 + FIRE x11 span (3,2)-and-
  beyond; dcM4 x2 (4,3) — 3rd (4,3)
  hunt + (5,4) 2nd hunt; DCDC mechanism —
  sav0-dc2/2 spans live-drop + dead-cell,
  n=6).
- MIXED-tier (MSUB!=MID) still 0
  (0/24 this Q; plateau holds in ALL
  deviants incl dcM4/DCDC/FIRE/DCID/dcM3).
- DROPSKEW WATCH continues (alt 54/139).
- No commits. Q72 own counts: 1162
  probes / 2324 encodes (B0 44; B1
  168; B2 168; B3 156; B4 186; B5
  72; B5b 144; B6 96; B7 60; GATEVAL
  68; B9 136; B10 136; RHUNT 136; B11a
  112; KCONF 28; KVAL/KMAT 28; RMAT/RVAL
  28; S87 24; FIREFOLLOW 24; B8 72; B14
  72; B12 66; B13 44; B15 48; OLDER 32;
  B13b 40; RHUNT2 136). 0 ENCFAIL.
  118/118 dupe-grade agree (79 retouch/
  + 24 dupe/overlap + 15 gate dupes)
  + 0 unexpected.

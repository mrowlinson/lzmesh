# U34-Q66-LOG — G8-H3 NEXT-LAW: RUN8407-15TH + HUNT10 + GATE/MIXED-FOLD
## (Q65 follow-up: adopt Q65 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q65 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 26 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q65.
- SPECFINAL-v12 S6 (857-976) + S7
  tail (977-1096 R-130 + Appx head):
  READ via offset windows ONLY. No
  lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q65 CONFIRMs)
- RUNLEN 14/14 = 13 (last: 8374-run
  8374-86, 5+8, MID95/88).
- SAW resets 14th: 8379 (95->88);
  off-5 14/14.
- HUNT9 CLOSED: 8407 = 8374+33
  (6th straight 33). Pitch 32,32,
  33x6.
- SUBBAND: 95 single step (NOT stall);
  62 = NEW first-leg (8407 S12/MID62).
- EDGE-MARG: all 9 8k starts
  marginal (8374 35/40 10b; 8407
  13/18 4b).
- DELTA7 4/4 (95-88=7; prior 59-52,
  93-86, 94-87 all 7).
- MARGGATE LAW: revive positions
  instance-specific ({12,14}/{13,14}/
  {12,13,14}/none), cluster B-region
  upper; all revives full-maj; match
  A[12]==B[12] required (1 inst);
  value-dependent, no 1-bit rule;
  KILL 0/24 (live robust). Asymmetry
  law candidate.
- DCONLY n=10 (all x3+); dcM-3 n=7
  (each x3); dc-LADDER rung (3,2)
  spans live+fire; FIRE x2 (dc3 2/2);
  PARTFIRE n=1 (8387 alt/s66 S8/MID8
  CC nom-dc, x3; MSUB fold Q66);
  DC-IDENT n=25 (~1%).
- EDGES: 8386|87 maj-sharp x4;
  8406|07 maj-sharp x4; 8405|06 dead.
  RATIO majors [.115,.386] hold
  (.193/.194). UNIFORM 92.9%
  (ex-marg 95.1%). PLATEAU 8/8 xera.
  DUPES 35/35 agree. TRIG A-STATE (3
  builds x 4+ seeds).
- DROPSKEW WATCH: pooled alt 18/47.
- 0 OPEN, 0 NULL carried.

## Candidates (Q66 scope, ALL FRESH except ADOPT)
- Q65-ADOPT: adopt Q65 verdicts
  wholesale.
- RUN8407-66 (RUNLEN-15TH): 8407-run
  full map (predict reset 8412
  S10/MID55?, endcap 8419 S17/MID55?,
  dead 8420; 62/55 pair test).
- HUNT10-66: 10th 8k start hunt
  8439/8440 (8439 dead-anchor;
  7th 32-vs-33 vote).
- MARGVOTE6-66: 8407 5th/6th batch
  + starts pooled + 8374 vote.
- SAW-RECUR-66: reset recurs (8412?;
  off-5 15th).
- EDGE-RES1-66: new edges sharp res-1
  (8419|20; 8439|40 zone).
- DELTA7-66: 2nd-leg delta-7 law
  (62-55=7?; prior 4/4 all 7).
- STALLSTEP-66: 62 = new stall start
  vs single step (1st-leg law).
- PITCH7-66: 7th 33-vs-32 vote
  (8439 = +32 vs 8440 = +33).
- MARGGATE-66: match-rule generality
  (2nd inst) + resistant dkey/s70
  wider scan + KILL ext.
- PARTFIRE-MIXED-66: MSUB read on
  PARTFIRE#1 (triple-8 = fold) +
  MIXED-8276 repro + fresh MIXED hunt.
- DCLADDER-66: ladder mechanism hunt
  ((2,1)/(3,2)/(4,3) + sav scatter,
  n=9+fresh).
- DCRATE-66: DCONLY/dcM3 rate sweep.
- DCIDRATE-66: DC-IDENT ~1% re-test.
- DROPSKEW-66: alt 18/47 WATCH
  resolution (fresh drops pooled).
- FIRE-66: fire rate re-test.
- FORGE-REPRO-66: forge reproduces
  Q65 majorities + a0 lens.
- A-IDENT-66: s64 shared combos
  match Q65 exactly.
- COVER-66: >=400 encodes sweep.
- RATIO-BAND-66: pooled band vs
  [.115,.386].
- UNIFORM-66: within (cell,tier)
  sav constant except deviants.
- PLATEAU-66: MSUB==MID re-confirm.
- DUPES-66: determinism re-confirm.
- TRIG-66: seed/build trigger
  re-test (fresh s74/s75).
- S6S7-GAPMAP-66: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q65):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8407-run map
  (RUNLEN-15TH) + 10th-start hunt +
  marg-gate + dc-ladder mechanism +
  PARTFIRE/MIXED fold. Spec gap
  living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q65: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q65-overlap) + s65/s66/s67
  + fresh s74/s75 (rate/TRIG);
  s68/s69/s70/s72/s73 re-touched
  only for marginal votes/gate.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q66): DEAD =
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
  C/C dc1/1, lens S24/MID29 EXACT.
  8280 S10/MID87 clean 3/3 EXACT
  (S CR dcM2; MID CC dc2/1).
  8288 DEAD clean 3/3 (S RR; MID
  CC dc1/1). 8182 S10/MID86 clean
  3/3 EXACT. FORGE BYTE-EXACT (H0
  c0=0 first-try).
- B1 RUN8407-A (8407-13, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8407 4/6 live S12/MID62
  + dead alt/s64 + dcM-3 #7 repro
  alt/s65 (5th batch). 8408 clean
  S13/MID62. 8409 5/6 + DCONLY#11
  emerg dkey/s64 (MID sav0 dc2/2,
  1st). 8410 clean S15/MID62. 8411
  5/6 + DCID#26 emerg str/s64
  (S11/MID19 tags+dc=maj, 1st).
  8412 RESET HIT 6/6 S10/MID55
  (62->55, off-5 15th, DELTA7
  62-55=7). 8413 clean S11/MID55.
- B2 RUN8407-B (8414-20, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT 7/7:
  8414 5/6 S12/MID55 + DROP8414
  dkey/s64 (sav0, 1st); 8415 S13,
  8416 S14, 8417 S15 clean; 8418
  5/6 S16/MID55 + DROP8418 alt/s64
  (sav0, 1st); 8419 ENDCAP S17/MID55
  clean 6/6; 8420 DEAD clean 6/6.
  8407-run = 8407-19 = 13 (5+8,
  MID62/55) RUNLEN-15TH. Edge
  8419|20 sharp res-1.
- B3 RUN8407-C (8407-19 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. All majors recur; 8407
  3/3 live (pooled 20/27). Fresh
  dcM-3 #8 8419 alt/s66 (S12/MID48
  dc3/2, endcap, 1st).
- B4 RUN8407-D (8407-19 x s67 +
  8420 x s66/s67): 45 combos /
  90 probes / 180 encodes. 0
  ENCFAIL. 8407 3/3 live (pooled
  23/30, 7 batches). Fresh dcM-3
  #9 8415 str/s67 (S7/MID62 dc3/2,
  1st; MID62 >maj55). 8420 dead
  6/6 (2nd batch; pooled 12/12).
  Every 8407-run cell 3+ batches;
  edge 8419|20 live/dead x3.
- B5 HUNT10-1ST (8438/39/40 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8438 DEAD
  clean 6/6; 8439 DEAD clean 6/6
  (32-gap dead); 8440 S12/MID63 4/6
  + dead alt/s64 + dead str/s64.
  10th 8k start = 8440 = 8407+33
  (7th straight 33; marginal). NOTE
  MID63: NEW first-leg (62 single
  step, not stall).
- B6 HUNT10-2ND (8438/9/40 x s66/s67)
  + 8407-8TH (8407 x s68/s69): 24
  combos / 48 probes / 96 encodes. 0
  ENCFAIL. 8438/8439 dead 12/12 (2nd
  batch). 8440 6/6 live S12/MID63
  (2nd; pooled 10/12 maj). 8407 4/6
  live + dead dkey/s68 + dead
  dkey/s69 (8th batch; pooled
  27/36).
- B7 HUNT10-3RD (8438/9/40 x s74
  fresh) + 8407 x s74 + 8420 x s74:
  15 combos / 30 probes / 60 encodes.
  0 ENCFAIL. 8438/8439 dead 6/6
  (3rd; pooled 15/15 each). 8440
  2/3 live + dead dkey/s74 (3rd;
  pooled 12/15 maj). 8407 x s74
  3/3 live (pooled 30/39). 8420 x
  s74 2/3 dead + DCONLY#12 emerg
  str/s74 (MID sav0 dc2/2 vs maj
  dc1/1, dead-cell variant, 1st).
  8420 pooled 14/15 dead (3 batches).
- B8 PARTFIRE-MIXED-1ST (PARTFIRE#1
  MSUB + 8276 x s64-67 x3, 3 tiers):
  13 combos / 39 probes / 78 encodes.
  0 ENCFAIL. PARTFIRE#1 8387 alt/s66
  TRIPLE-8 S8/MSUB8/MID8 CC dc2/1
  (fold 1st batch). MIXED-8276 0/12
  (all S13/MSUB94/MID94 clean; no
  deviant; hunt continues).
- B9 MARGGATE-1ST (8407 alt/s64
  REVIVE + dkey/s64 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,13,14} full-maj
  S12/MID62; other 13 dead. KILL
  0/16 (live robust).
- B10 MARGGATE-2ND (8440 alt/s64
  REVIVE + dkey/s65 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {13,14} full-maj S12/MID63;
  other 14 dead. KILL 0/16.
  Instance-specific, upper cluster.
- B11 MARGGATE-3RD (match-rule +
  value + resist): 35 combos / 70
  probes / 140 encodes. 0 ENCFAIL.
  MATCH 3/3 (pos12/13/14 Aonly dead,
  Bonly dead, both LIVE — 2nd inst).
  VAL pos13 4/4 LIVE (00/FF/xor01/
  xorFF; value-robust here vs Q65
  value-dependent — instance-spec).
  RESIST 8374 dkey/s70 0/20 (0..15
  both + 16..19 A-only; resistant
  holds wider).
- B12 RETOUCH (Q66 emerg 2nd + known
  4th): 13 combos / 27 probes / 54
  encodes. 0 ENCFAIL. ALL 13 EXACT:
  DCONLY#11/#12 2nd, dcM-3 #8/#9 2nd,
  DCID#26 2nd, DROP8414/8418 2nd,
  DCONLY#9 4th, dcM-3 #7 4th, DCID#23
  4th, DROP8386 4th, FIRE#2 4th,
  PARTFIRE#1 4th + fold 2nd (triple-8).
- B13 DUPES+PLATEAU+A0+TRIG (7 dupes
  + 8 plat + a0 x2 + 8440 x s75 x3
  + 8407 x s75): 21 combos / 42
  probes / 84 encodes. 0 ENCFAIL.
  DUPES 7/7 3rd-touch EXACT (ALL emerg
  CLOSED to x3). PLATEAU 8/8 EQ
  (MSUB==MID incl MID62/55/63 +
  PARTFIRE fold 3rd). a0 sav0 C/C
  dc1/1 lens S24/MID29 (fresh s74).
  s75: 8440 2/3 live + dead dkey/s75
  (fresh, 4th batch; pooled 14/18);
  8407 dkey/s75 live (pooled 31/40).
- B14 MIXED-HUNT-2ND (8276 + 8387 x
  s74/s75 x3, 3 tiers): 12 combos /
  36 probes / 72 encodes. 0 ENCFAIL.
  8276 6/6 clean S13/MSUB94/MID94
  (2nd; pooled 18/18, 0 MIXED).
  8387 6/6 dead (2nd; pooled 12/12
  ex-PARTFIRE, 0 sibling).
- TOTALS: 822 probes / 1644 encodes,
  25 cells, 0 ENCFAIL. Quota MET 4.11x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + B13 a0 fresh s74.
- RUNLEN-15TH: 8407-19 = 13 (5+8,
  MID62/55). 15/15 predictions hit.
  Every cell 3+ batches.
- HUNT10 CLOSED: 8440 = 10th 8k start
  = 8407+33 (7th straight 33; pitch
  32,32,33x7). 8438/8439 dead x3
  batches (15/15 each). 8440 pooled
  14/18 maj-live (4 batches).
  MID63: NEW first-leg (62 single
  step, not stall).
- DELTA7 HOLDS 5/5: 62-55 = 7 (8412
  x3 batches; prior 4/4 all 7).
- SAW RESET 15TH: 8412 (62->55) x3;
  off-5 15/15.
- EDGE-MARG: all 10 8k starts
  marginal (8407 31/40 9b; 8440
  14/18 4b).
- MARGGATE LAW (3 batches): revive
  {12,13,14}/{13,14} instance-spec,
  cluster B-region upper; all revives
  full-maj; match A==B required (2nd
  inst 3/3); value-robust here 4/4
  (vs Q65 value-dependent — instance-
  spec, no 1-bit rule); KILL 0/32
  (live robust). Resistant dkey/s70
  0/20 holds wider. Asymmetry law
  holds.
- PARTFIRE FOLD: triple-8 S8/MSUB8/
  MID8 CC dc2/1 x3 batches (B8/B12/
  B13). MIXED-8276 hunt 0/18 (2
  batches); 8387 sibling hunt 0/12
  ex-PARTFIRE. Fold CONFIRMED, MIXED
  elusive (seed-specific?).
- DCONLY n=12: #11 (8409 dkey/s64)
  x3, #12 (8420 str/s74 dead-cell
  variant sav0 dc2/2 vs maj dc1/1)
  x3, all EXACT. All 12 instances 3+.
- dcM-3 n=9: #8 (8419 S12/MID48),
  #9 (8415 S7/MID62) each x3 EXACT.
  Sav scatter widens (MID 48/62;
  prior 21..96; #9 MID62 >maj55).
- dc-LADDER rung generality: (3,2)
  spans live-cell deviants (dcM3 x9)
  AND dead-cell fires (FIRE x2).
  Ladder (2,1)->(3,2)->(4,3) holds;
  sav varies, no law; 0 dcM4 fresh.
- FIRE#2 x4 — fire carries dc3 (2/2).
  0 fresh fires (rare holds).
- DC-IDENT n=26: fresh #26 (S11/
  MID19) x3. Rate ~1% holds.
- DROPS fresh: 2 non-marginal (dkey/
  alt, determ) + 7 marginal-cell dead
  reads (dkey 4, alt 2, str 1;
  dkey-heavy this Q; pooled alt
  21/56 WATCH continues).
- EDGES: 8419|20 sharp x3 (14/15
  dead); 8439|40 maj-sharp x4;
  8438|39 dead.
- RATIO: S/MID live-side = .309
  (17/55) + .194 (12/62) + .190
  (12/63); majors hold [.115,.386].
- UNIFORMITY sweep 211/225 = 93.8%
  (14 dev); ex-marginal-cell 182/189
  = 96.3%.
- PLATEAU 8/8 EQ (16/16 xera).
  DUPES 34/34 agree (20 retouch/dupe
  + 8 plat-MID + 4 a0 + 2 gate-repro)
  + 0 unexpected.
- TRIG: fresh deviants span 3 builds
  (dkey 2, alt 2, str 3) x 4 seeds
  (s64/s66/s67/s74). A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q65-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-66 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-66 | CONFIRM | 8407 x s64 6/6 + retouch exact |
| COVER-66 | CONFIRM | 822 probes / 1644 enc, 25 |
| RUN8407-66 | CONFIRM | 8407-run 13, 3+ batches |
| HUNT10-66 | CONFIRM | 8440=+33, 4 batches |
| MARGVOTE6-66 | CONFIRM | 8407 31/40 + 8440 14/18 |
| SAW-RECUR-66 | CONFIRM | reset 15th, off-5 15/15 |
| EDGE-RES1-66 | CONFIRM | 2 edges sharp x3+ |
| DELTA7-66 | CONFIRM | 62-55=7, 5/5 pairs |
| STALLSTEP-66 | CONFIRM | 62 single step (63 new) |
| PITCH7-66 | CONFIRM | 7th vote 33, 4 batches |
| MARGGATE-66 | CONFIRM | 3 batches; match-2nd+resist |
| DCLADDER-66 | CONFIRM-exists | rung (3,2) spans live+fire |
| DCRATE-66 | CONFIRM-exists | DC n=12, dcM3 n=9 |
| DCIDRATE-66 | CONFIRM | n=26, ~1% holds |
| DROPSKEW-66 | CONFIRM-watch | 5/3/1 this Q; pool WATCH |
| FIRE-66 | CONFIRM-rare | 0 fresh, FIRE#2 x4 |
| PARTFIRE-FOLD-66 emerg | CONFIRM | triple-8 x3 batches |
| DCONLY1112-66 emerg | CONFIRM | x3 exact |
| DCM3-89-66 emerg | CONFIRM | each x3 exact |
| DCID26-66 emerg | CONFIRM | x3 exact |
| DROP8414/18-66 emerg | CONFIRM | x3 exact |
| RATIO-BAND-66 | CONFIRM-hold | .309/.194/.190 in band |
| UNIFORM-66 | CONFIRM | sweep 93.8%, ex-marg 96.3% |
| PLATEAU-66 | CONFIRM-xera | 8/8 + Q65 8/8 |
| DUPES-66 | CONFIRM | 34/34 + 0 unexpected |
| TRIG-66 | CONFIRM A-STATE | 3 builds x 4+ seeds |
| S6S7-GAPMAP-66 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 15/15 = 13,
  off-5 15/15, DELTA7 5/5. 8k pitch
  now 32,32,33x7 (fixed-32 stays
  DEAD; all 10 starts marginal). MID
  first-legs: 62 single step -> 63
  new subband. DCONLY n=12 (0 OPEN).
  dcM-3 n=9. DC-IDENT ~1%, no
  predicate. PARTFIRE triple-8 fold
  CLOSED (MIXED hunt 0/18). Marg-gate:
  match-rule 2nd inst, value instance-
  spec, live unkilled 32/32, resistant
  holds 0/20.

## Gaps -> coordinator
- 8440-run map (RUNLEN-16TH) is THE
  next batch: predict reset 8445
  (S10/MID56? — 2nd leg TBD, delta-7
  guess), endcap 8452, dead 8453;
  tests 63/56 pair.
- 11th 8k start hunt: 8440+32/33 =
  8472/8473 (8th 33-vs-32 vote).
- MIXED elusive (0/18 at 8276; 0/12
  at 8387 ex-PARTFIRE): needs wider
  seed sweep (s68/s69/s72/s73) or
  different d; PARTFIRE fold CLOSED.
- MARGGATE follow-up: value-rule
  generality (robust vs dependent);
  resistant dkey/s70 multi-flip?
  KILL ext to 8440-run.
- dc-ladder mechanism OPEN (n=11:
  dcM3 x9 + FIRE x2 share (3,2);
  0 dcM4 fresh).
- No commits. Q66 own counts: 822
  probes / 1644 encodes (B0 44; B1
  168; B2 168; B3 156; B4 180; B5
  72; B6 96; B7 60; B8 78; B9 136;
  B10 136; B11 140; B12 54; B13 84;
  B14 72). 0 ENCFAIL. 34/34 dupe-grade
  agree (20 retouch/dupe + 8 plateau-
  MID + 4 a0 + 2 gate-repro) + 0
  unexpected.

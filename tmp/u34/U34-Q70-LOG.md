# U34-Q70-LOG — G8-H3 NEXT-LAW: RUN8542-19TH + HUNT14 + LADDER-(5,4)?
## (Q69 follow-up: adopt Q69 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q69 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 30 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q69.
- SPECFINAL-v12 S6 (857-976) + S7
  tail (977-1096 R-130 + Appx head):
  READ via offset windows ONLY. No
  lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q69 CONFIRMs)
- RUNLEN 18/18 = 13 (last: 8508-run
  8508-20, 5+8, MID63/56).
- SAW resets 18th: 8513 (63->56);
  off-5 18/18.
- HUNT13 CLOSED: 8542 = 8508+34
  (gap 34 REPEAT x3). Pitch 32,32,
  33x7,34x3.
- STALLSTEP: 63 STALLS x4 (8440->
  8474->8508->8542); 62 single step.
- EDGE-MARG: all 13 8k starts
  marginal (8508 16/24; 8542 14/18
  maj-live S12/MID63, 4 batches).
- DELTA7 8/8 (63-56=7; prior 7/7
  all 7).
- MARGGATE LAW: revive triple
  {12,13,14} x3 + split {12,14}
  (RSV2, 2nd split inst); match-rule
  5th inst 3/3; value-robust 4th
  inst 4/4; resistant #3 hunt 0/2
  (both revived, OPEN). Instance-
  spec, upper cluster holds.
- KILL LAW: 0/48 Q69 (pooled 3/144);
  KRET 3/3 4th; kill-value REFINED:
  ^FF universal killer 3/3 (KVAL1
  ^FF+set00, KVAL2 ^FF-only, KVAL3
  ^FF+xor01); 2nd killer instance-
  spec. 3rd kill instance MISS.
  Revive==kill pos coincidence on
  8508 ({12,14}); adj on 8474.
- DCONLY n=22 (all x3+); dcM-3 n=18
  (each x3); dcM-4 n=1 FIRST (4,3)
  rung x3 (8516 alt/s66 S0/MID13
  dc4/3, MSUB==MID); dc-LADDER (3,2)
  spans live deviants + dead fires
  (n=25); FIRE x7 (5 fresh x3 / ~204
  dead reads, rare ~2.4%); DC-IDENT
  n=36 (~1%).
- EDGES: 8520|21 sharp x3; 8541|42
  maj-sharp x4; 8540|41 dead. RATIO
  majors [.115,.386] hold (.190/
  .179/.304). UNIFORM 90.7%
  (ex-marg 94.1%). PLATEAU 8/8 xera.
  DUPES 63/63 agree. TRIG A-STATE (3
  builds x 5 seeds).
- DROPSKEW WATCH: pooled alt 38/96.
- 0 OPEN, 0 NULL carried.

## Candidates (Q70 scope, ALL FRESH except ADOPT)
- Q69-ADOPT: adopt Q69 verdicts
  wholesale.
- RUN8542-70 (RUNLEN-19TH): 8542-run
  full map (predict reset 8547
  S10/MID56 — 63/56 pair REPEAT test,
  endcap 8554 S17/MID56?, dead 8555;
  runlen after gap-34 x3).
- HUNT14-70: 14th 8k start hunt
  8574/8575/8576 (8542+32/33/34;
  pitch: 34 x4 vs revert).
- MARGVOTE9-70: 8542 5th/6th batch
  + starts pooled + 8576 vote.
- SAW-RECUR-70: reset recurs (8547?;
  off-5 19th).
- EDGE-RES1-70: new edges sharp res-1
  (8554|55; 8574-76 zone).
- DELTA7-70: 2nd-leg delta-7 law
  (63-56=7 repeat?; prior 8/8 all 7).
- STALLSTEP-70: 63 = stall again vs
  step (does 14th start repeat 63
  or advance 64?).
- PITCH11-70: 11th 34-vs-33-vs-32 vote
  (8574 = +32 vs 8575 = +33 vs
  8576 = +34).
- MARGGATE-70: resistant #3 hunt on
  8542 dead combos + value generality
  (5th robust vs 2nd dependent) +
  KILL ext to 8542-run.
- KILLGEN-70 (emerg follow): 3rd kill
  instance hunt + kill-value law
  (^FF-univ 3/3 vs wider, 4th KVAL)
  + revive==kill pos coincidence
  test (8542) vs adjacent.
- MIXED-70: MIXED hunt wider seed
  sweep (fresh s82/s83) + fresh MIXED
  hunt (mixed-tier 0/24 Q69).
- DCLADDER-70: ladder mechanism hunt
  ((3,2)/(4,3)/(5,4)? + sav scatter,
  n=25+fresh).
- DCRATE-70: DCONLY/dcM3/dcM4 rate
  sweep.
- DCIDRATE-70: DC-IDENT ~1% re-test.
- DROPSKEW-70: alt 38/96 WATCH
  resolution (fresh drops pooled).
- FIRE-70: fire rate re-test.
- FORGE-REPRO-70: forge reproduces
  Q69 majorities + a0 lens.
- A-IDENT-70: s64 shared combos
  match Q69 exactly.
- COVER-70: >=400 encodes sweep.
- RATIO-BAND-70: pooled band vs
  [.115,.386].
- UNIFORM-70: within (cell,tier)
  sav constant except deviants.
- PLATEAU-70: MSUB==MID re-confirm.
- DUPES-70: determinism re-confirm.
- TRIG-70: seed/build trigger
  re-test (fresh s82/s83).
- S6S7-GAPMAP-70: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q69):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8542-run map
  (RUNLEN-19TH) + 14th-start hunt +
  kill-generality + marg-gate + dc-
  ladder mechanism + MIXED fold.
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q69: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q69-overlap) + s65/s66/s67
  + fresh s82/s83 (rate/TRIG);
  s68/s69 re-touched only for
  marginal votes/gate.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q70): DEAD =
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
- B1 RUN8542-A (8542-48, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8542 5/6 live S12/MID63
  + dead str/s64 (EXACT Q69-B5 repro,
  A-IDENT). 8543 5/6 S13/MID63 +
  DCID#37 cand str/s65 (S14/MID64,
  1st). 8544 5/6 S14/MID63 + DCID#38
  cand dkey/s64 (S15/MID64, 1st).
  8545 clean S15/MID63 6/6. 8546 5/6
  S16/MID63 + dcM3#19 cand str/s65
  (S8/MID32 dc3, 1st). 8547 RESET
  HIT 6/6 S10/MID56 (63->56, off-5
  19th, DELTA7 63-56=7). 8548 clean
  S11/MID56 6/6.
- B2 RUN8542-B (8549-55, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT 7/7:
  8549 S12 + 8550 S13 + 8551 S14
  clean MID56; 8552 5/6 S15/MID56 +
  DCID#39 cand alt/s65 (S9/MID48,
  1st); 8553 S16 clean; 8554 ENDCAP
  6/6 S17/MID56; 8555 DEAD clean 6/6.
  8542-run = 8542-54 = 13 (5+8,
  MID63/56) RUNLEN-19TH. Edge
  8554|55 sharp res-1.
- B3 RUN8542-C (8542-54 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. All majors recur; 8542
  1/3 live (dead dkey/s66 + dcM3#20
  cand alt/s66 S9/MID51 1st; pooled
  6/9). Fresh DCID#40 cand 8551
  dkey/s66 (S12/MID43, 1st). Rest
  clean.
- B4 RUN8542-D (8542-54 x s67 +
  8555 x s66/s67, 8555 double-run):
  51 combos / 102 probes / 204 encodes
  (6 extra 8555 dupe probes, 6/6
  agree). 0 ENCFAIL. 8542 2/3 live
  (pooled 8/12). Fresh DCONLY#23 cand
  8543 dkey/s67 (MID sav0 dc2/2, 1st).
  Fresh DCID#41 cand 8551 dkey/s67
  (S15/MID57, 1st). 8555 dead 12/12
  (pooled 18/18). Every 8542-run
  cell 3+ batches; edge 8554|55
  live/dead x3.
- B5 HUNT14-1ST (8574/75/76 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8574 DEAD
  6/6. 8575 DEAD 6/6. 8576 3/6 LIVE
  S12/MID63 + 3 dead (marginal start
  signature). 14th start = 8576 =
  8542+34 (gap-34 REPEAT) pending
  wide-scan close.
- B5b HUNT14-WIDE (8556-73 x dkey/
  alt s64): 36 combos / 72 probes /
  144 encodes. 0 ENCFAIL. Dead zone
  8556-73 all sav0 except 1 singleton
  dc-deviant: 8558 alt/s64 MID sav0
  dc2/2 (DCDC cand, 1st — dead-cell
  sav0 with dc2/2 vs dead-maj dc1/1,
  NEW shape). 0 pure fires. HUNT14
  CLOSED: 8576 = 14th start = 8542+34
  (gap 34 REPEAT x4; pitch 32,32,33x7,
  34x4). MID63 REPEATS x5 (63 stalls).
- B6 HUNT14-2ND (8574/75/76 x s66/
  s67) + 8542-9TH (8542 x s68/s69):
  24 combos / 48 probes / 96 encodes.
  0 ENCFAIL. 8574 dead 6/6 (2nd;
  pooled 12/12). 8575 5/6 dead +
  FIRE#8 cand dkey/s67 (S11/MID87,
  1st — big MID87). 8576 5/6 live +
  dead str/s67 (pooled 8/12). 8542
  x s68 2/3 + s69 3/3 (pooled 13/18).
- B7 HUNT14-3RD (8574/75/76 x s82)
  + 8542 x s82 + 8555 x s82: 15
  combos / 30 probes / 60 encodes.
  0 ENCFAIL. 8574 dead 3/3 (3rd;
  pooled 15/15). 8575 dead 3/3 (3rd;
  pooled 14/15 + FIRE#8). 8576 2/3
  live + DCID#42 cand alt/s82 (S12/
  MID51, 1st; pooled 10/15 live +1
  dev maj-live). 8542 3/3 live
  (pooled 16/21). 8555 2/3 dead +
  dcM3/FIRE#9 cand alt/s82 (S7/MID43
  dc3, 1st; pooled 20/21 dead + dev).
- B-GATEVAL (Q67 B9 repro, 8407 alt/
  s64 both^FF 0..15): baseline dead;
  revive {12,13,14} S12/MID62 full-maj;
  other 13 dead. EXACT (4th repro:
  Q67->Q68->Q69->Q70). H1-both proc
  VALIDATED first-try (mutate offsets
  p + d+p both msgs). Gate model HOLDS
  (34 probes / 68 encodes, counted
  in COVER).
- B9 MARGGATE-1ST (8576 str/s64
  REVIVE + dkey/s64 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,13,14} triple-pos full-maj
  S12/MID63; other 13 dead. KILL 16/16
  live-robust, 0 kills. Fresh start.
- B-S83 (8576 + 8542 x s83): 6
  combos / 12 probes / 24 encodes. 0
  ENCFAIL. 8576 0/3 live + DCID#43
  cand str/s83 (S12/MID52, 1st;
  pooled 10/18 live + 2 dev). 8542
  2/3 live (pooled 18/24).
- B10 MARGGATE-2ND (8542 alt/s83
  REVIVE + dkey/s83 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,14} split-pos full-maj
  S12/MID63 (3rd split inst); p13
  dead. KILL p12+p13+p14 ALL KILL
  (S0/MID0) — FIRST TRIPLE-KILL
  instance. Fresh seed.
- B11a KILL-CHAR (KRET + 8474 sweep):
  15 combos / 30 probes / 60 encodes.
  0 ENCFAIL. KRET 8508 dkey/s66 p14
  dead 5th + p12 dead (2nd kill same
  combo: {12,14} double-kill). 8474
  sweep 7/12 live + 5 dead.
- B11a2 8474-P14 + KVAL456 (7 p14 +
  9 value): 16 combos / 32 probes /
  64 encodes. 0 ENCFAIL. 8474 p14
  kills 4/7 combos (dkey/s64, alt/s64,
  dkey/s65, str/s67; robust 3/7).
  KVAL4 p12 ^FF-only (1/4); KVAL5 p13
  ^FF+xor01+setFF (3/4, NEW shape);
  KVAL6 p14 ^FF+set00+setFF (3/4, NEW
  shape). ^FF universal 6/6. Value
  profile POSITION-specific in same
  combo.
- B11a3 KMAT + KHUNT4 (6 + 17):
  23 combos / 46 probes / 92 encodes.
  0 ENCFAIL. KMAT 6/6 kill (Aonly +
  Bonly all 3 pos — match-indep 2nd
  inst). KHUNT4 8576 dkey/s65 16/16
  live-robust, 0 kills.
- B11c KILLGEN-X emerg (8508 sweep
  6 + cross-combo 18 + 8576-frag 12):
  36 combos / 72 probes / 144 encodes.
  0 ENCFAIL. 8508: str/s65 p12 NEW
  KILL (p13/p14 robust); dkey/s64 +
  str/s64 robust 12/13/14. 8542: str/
  s65 {14} + str/s66 {14} + str/s69
  {13} NEW KILLS (3 combos); dkey/s67
  robust. 8576: str/s82 p12 NEW KILL;
  str/s65 + dkey/s66 robust. Kill
  census: 8474 4/7 combos fragile
  (p14); 8508 2/4 (dkey/s66 {12,14},
  str/s65 {12}); 8542 4/5 (dkey/s83
  {12,13,14}, str/s65 {14}, str/s66
  {14}, str/s69 {13}); 8576 1/5
  (str/s82 {12}). 6 new kill combos,
  8 new kill positions this Q.
  Kill-generality = COMBO-SPECIFIC,
  upper-cluster {12,13,14} only.
- B11b1 REVIVE-CHAR + RSV (6 + 17):
  23 combos / 46 probes / 92 encodes.
  0 ENCFAIL. RMAT 6th inst 3/3 (Aonly
  dead, Bonly dead, both LIVE).
  RVAL 5th inst 3/4 (xor01+setFF live,
  set00 DEAD — value-DEPENDENT 2nd
  inst). RSV (8542 dkey/s66): revive
  {12,14} split (4th split inst, not
  resistant).
- B11b2 RSV2 (8576 alt/s64 16-pos):
  17 combos / 34 probes / 68 encodes.
  0 ENCFAIL. Revive {12,13,14} triple
  (5th triple inst, not resistant).
  Resistant #3 hunt 0/2 (both
  revived, still OPEN).
- B8 MIXED-1ST (8276 x s74/s75/s82/
  s83 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  12/12 clean S13/MSUB94/MID94.
  Mixed-tier (MSUB!=MID) 0/12.
- B-FIREFOLLOW (8575 + 8558 + 8555
  x s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8575 6/6 dead
  (FIRE#8 singleton, not start). 8558
  5/6 dead + DCDC repro alt/s64 (MID
  sav0 dc2/2, 2nd EXACT). 8555 6/6
  dead (FIRE#9 singleton).
- B12 RETOUCH (Q70 emerg 2nd, 13
  combos x 3 tiers): 13 combos / 39
  probes / 78 encodes. 0 ENCFAIL. ALL
  13 EXACT: DCID37 (S14/MID64) 2nd,
  DCID38 (S15/MID64) 2nd, dcM3-19 S8/
  U32/M32 2nd, DCID39 (S9/MID48) 2nd,
  dcM3-20 S9/U51/M51 2nd, DCID40
  (S12/MID43) 2nd, DCONLY23 (MID sav0
  dc2/2) 2nd, DCID41 (S15/MID57) 2nd,
  DCDC#1 (MID sav0 dc2/2) 3rd, FIRE#8
  S11/U87/M87 2nd, DCID42 (S12/MID51)
  2nd, FIRE#9/dcM3-21 S7/U43/M43 2nd,
  DCID43 (S12/MID52) 2nd. Plateau
  MSUB==MID holds all 13.
- B13 3RD-TOUCH (Q70 emerg 3rd, 13
  combos x S+MID): 13 combos / 26
  probes / 52 encodes. 0 ENCFAIL.
  13/13 EXACT 3rd (DCDC#1 now 4th).
  All emergents CLOSED x3+.
- B13b PLATEAU + A0 (8 plat + a0 x2
  s83): 10 combos / 20 probes / 40
  encodes. 0 ENCFAIL. PLATEAU 8/8 EQ
  (maj63 + maj56 + dead0 + DCID64 +
  dcM3-32 + DCONLY0 + FIRE87 + DCDC0).
  a0 sav0 CC (fresh s83).
- B14 MIXED-2ND (8387 + 8276 x s82/
  s83 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  8387 6/6 dead (6th; pooled 0/36
  ex-PARTFIRE, 0 sibling). 8276 6/6
  clean (fresh seeds; pooled 1/78
  with Q67 hit).
- B15a/b KILL-RETOUCH (12 kill-pos
  x 2 batches): 24 combos / 48 probes /
  96 encodes. 0 ENCFAIL. 12/12 dead
  2nd + 12/12 dead 3rd. All new kills
  hunter-grade x3 (triple p12/p13/p14
  + 8508 str/s65 p12 + 8542 str/s65
  p14 + str/s66 p14 + str/s69 p13 +
  8576 str/s82 p12 + 8474 p14 x4).
- TOTALS: 1239 probes / 2478 encodes,
  44 cells, 0 ENCFAIL. Quota MET 6.2x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + a0 fresh s83.
- RUNLEN-19TH: 8542-54 = 13 (5+8,
  MID63/56). All predictions hit.
  Every cell 3+ batches.
- HUNT14 CLOSED: 8576 = 14th start
  = 8542+34 (gap 34 REPEAT x4; pitch
  32,32,33x7,34x4). 8574 dead x3
  (15/15). 8575 dead x3 (14/15 +
  FIRE#8). 8576 pooled 10/18 live +
  2 DCID-dev S12/MID51-52 (4 batches,
  maj-live). MID63 REPEATS x5
  (63 stalls).
- PITCH11: 11th vote 34 (repeat, not
  33 revert).
- STALLSTEP: 63 stalls x5
  (8440->8474->8508->8542->8576).
- DELTA7 HOLDS 9/9: 63-56 = 7 (8547
  x4 batches; prior 8/8 all 7).
- SAW RESET 19TH: 8547 (63->56)
  x4; off-5 19/19.
- EDGE-MARG: all 14 8k starts
  marginal (8542 18/24, 6 batches;
  8576 10/18+2dev, 4 batches).
- MARGGATE LAW (2 batches + char):
  revive triple {12,13,14} x2 (B9 +
  RSV2 = triple 4th+5th) + split
  {12,14} x2 (B10 + RSV = split 3rd+
  4th); match-rule 6th inst 3/3;
  value-DEPENDENT 2nd inst (RVAL 3/4,
  set00 fails); resistant #3 hunt 0/2
  (both revived, still OPEN). Instance-
  spec, upper cluster holds.
- KILL LAW (REWRITE — kills COMMON):
  FIRST TRIPLE-KILL (8542 dkey/s83
  {12,13,14}); census 8474 4/7 combos
  fragile (p14), 8508 2/4, 8542 4/5,
  8576 1/5; 6 new kill combos + 8 new
  kill positions, ALL x3. Kill-
  generality = COMBO-SPECIFIC,
  upper-cluster {12,13,14} only.
  Kill-value REFINED: ^FF universal
  6/6 (KVAL1-6); 2nd/3rd killers
  POSITION-specific in same combo
  (KVAL4 ^FF-only 1/4, KVAL5 ^FF+
  xor01+setFF 3/4, KVAL6 ^FF+set00+
  setFF 3/4 — 2 NEW shapes). KMAT 6/6
  match-independent (2nd inst).
  Revive==kill coincidence: within-
  cell upper-cluster overlap (8542
  kill {12,13,14} superset of revive
  {12,14}); same-combo untestable by
  def. 16-pos scan rate: Q68 3/96 +
  Q69 0/48 + Q70 3/48 = 6/192 pooled
  (targeted upper-cluster hits far
  higher).
- MIXED: 0 hits (B8 0/12, B14 0/12;
  pooled 8276 1/78). Mixed-tier 0/24
  this Q. 8387 0/36 ex-PARTFIRE
  (6th, 0 sibling).
- DCONLY n=23: #23 live-cell x3,
  EXACT.
- dcM-3 n=21: 3 fresh (#19 S8/M32,
  #20 S9/M51, #21/FIRE#9 S7/M43)
  x3 EXACT. MID scatter 32/51/43.
- dcM-4 n=1: NO 2nd (4,3); (5,4) 0
  sightings.
- DCDC n=1 NEW CLASS: dead-cell sav0
  dc2/2 (8558 alt/s64) x4 EXACT —
  same (sav0,CC,dc2/2) signature as
  DCONLY but on DEAD cell. dc-deviance
  spans cell states (parallels (3,2)
  spanning live deviants + dead fires).
- dc-LADDER: (3,2) n=21 dcM3 + dc3-
  fire subset; FIRE#8 = pure non-dc
  fire (S11/MID87 dc2/1, NEW nuance —
  not all fires carry (3,2)). (4,3)
  n=1. Ladder holds; sav varies, no law.
- FIRE: 2 fresh x3 (FIRE#8 S11/M87
  big, FIRE#9 S7/M43 dc3) across
  ~114 dead-cell combos. Rare holds
  (~1.8%).
- DC-IDENT n=43: fresh #37 (S14/M64)
  + #38 (S15/M64) + #39 (S9/M48) +
  #40 (S12/M43) + #41 (S15/M57) +
  #42 (S12/M51) + #43 (S12/M52) x3.
  Rate ~1% holds.
- DROPS: 0 non-marginal fresh. 20
  marginal-cell dead (dkey6/alt8/str6;
  pooled alt 46/116 WATCH continues).
- EDGES: 8554|55 sharp x3; 8575|76
  maj-sharp x4; 8574|75 dead.
- RATIO: S/MID live-side = .190
  (12/63) + .179 (10/56) + .304
  (17/56); majors hold [.115,.386].
- UNIFORMITY sweep 536/582 = 92.1%
  (46 dev); ex-marginal 480/498 =
  96.4%.
- PLATEAU 8/8 EQ (incl DCID64/dcM3-32/
  DCONLY0/FIRE87/DCDC0 + maj63/56 +
  dead0) + B12 13/13 MSUB==MID.
- DUPES 83/83 agree (56 retouch/dupe
  + 8 plat + 2 a0 + 17 gate-repro)
  + 0 unexpected.
- TRIG: fresh deviants + kills span
  3 builds x 8 seeds. A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q69-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-70 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-70 | CONFIRM | 8542 repro + gate exact 4th |
| COVER-70 | CONFIRM | 1239 probes / 2478 enc, 44 |
| RUN8542-70 | CONFIRM | 8542-run 13, 3+ batches |
| HUNT14-70 | CONFIRM | 8576=+34 repeat, 4 batches |
| MARGVOTE9-70 | CONFIRM | 8542 18/24 + 8576 10/18+2dev |
| SAW-RECUR-70 | CONFIRM | reset 19th, off-5 19/19 |
| EDGE-RES1-70 | CONFIRM | 2 edges sharp x3+ |
| DELTA7-70 | CONFIRM | 63-56=7, 9/9 pairs |
| STALLSTEP-70 | CONFIRM-stall | 63 repeats x5 |
| PITCH11-70 | CONFIRM | 11th vote 34, 4 batches |
| MARGGATE-70 | CONFIRM | 2 batches; match-6th+dep-2nd |
| KILLGEN-70 | CONFIRM | triple-1st; 6 combos/8 pos x3 |
| KVAL456-70 emerg | CONFIRM | ^FF-univ 6/6; pos-spec shapes |
| KMAT-70 emerg | CONFIRM | match-indep 6/6, 2nd inst |
| KILLGENX-70 emerg | CONFIRM | census 4 cells; combo-spec |
| DCLADDER-70 | CONFIRM-hold | (3,2) n=21; (4,3) no-2nd |
| DCRATE-70 | CONFIRM-exists | DC n=23, dcM3 n=21, DCDC n=1 |
| DCIDRATE-70 | CONFIRM | n=43, ~1% holds |
| DROPSKEW-70 | CONFIRM-watch | 6/8/6 this Q; pool 46/116 |
| FIRE-70 | CONFIRM | 2 fresh x3, rare holds |
| MIXED-70 | CONFIRM-miss | 0/24 hit, mixed-tier 0/24 |
| DCID3743-70 emerg | CONFIRM | 7 fresh, each x3 exact |
| DCM3-70 emerg | CONFIRM | 3 fresh, each x3 exact |
| DCONLY23-70 emerg | CONFIRM | 1 fresh x3 exact |
| DCDC1-70 emerg | CONFIRM | NEW shape x4 exact |
| FIRE89-70 emerg | CONFIRM | 2 fresh x3 exact |
| RATIO-BAND-70 | CONFIRM-hold | .190/.179/.304 in band |
| UNIFORM-70 | CONFIRM | sweep 92.1%, ex-marg 96.4% |
| PLATEAU-70 | CONFIRM-xera | 8/8 + B12 13/13 |
| DUPES-70 | CONFIRM | 83/83 + 0 unexpected |
| TRIG-70 | CONFIRM A-STATE | 3 builds x 8 seeds |
| S6S7-GAPMAP-70 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 19/19 = 13,
  off-5 19/19, DELTA7 9/9. 8k pitch
  now 32,32,33x7,34x4 (fixed-32/33 stays
  DEAD at 8574/75; all 14 starts
  marginal). MID first-legs: 62 single
  step -> 63 STALLS x5 (8440+8474+8508+
  8542+8576). DCONLY n=23 (0 OPEN). dcM-3
  n=21. dcM-4 n=1 (no 2nd). DCDC n=1 NEW.
  DC-IDENT ~1%, no predicate. MIXED hunt
  MISS (mixed-tier 0/24, plateau holds).
  Marg-gate: match-rule 6th inst, revive
  value-dependence 2nd inst (set00 fails,
  robust x4 vs dependent x2), KILL LAW
  rewritten (kills common not rare:
  triple-1st, 6 new combos/8 pos ALL x3,
  ^FF universal 6/6, pos-spec profiles,
  combo-specific generality, match-indep
  2nd inst), resistants hold (#2 0/29;
  #3 hunt 0/4 pooled Q69-Q70).

## Gaps -> coordinator
- 8576-run map (RUNLEN-20TH) is THE
  next batch: predict reset 8581
  (S10/MID56, 63/56 pair repeat), endcap
  8588, dead 8589; tests runlen after
  gap-34 x4.
- 15th 8k start hunt: 8576+32/33/34 =
  8608/8609/8610 (pitch: 34 x5 vs
  revert? 12th vote).
- MARGGATE follow-up: resistant #3
  hunt continues (0/4 pooled Q69-Q70);
  kill-value law (pos-spec x6 — 7th
  KVAL on new kill; age-gradient WATCH:
  8576 1/5 vs older 4/7+2/4+4/5 needs
  hunter-grade test); revive==kill
  coincidence (within-cell holds).
- dc-ladder mechanism OPEN (n=30+:
  dcM3 x21 + FIRE x9 span (3,2)-and-
  beyond; dcM4 x1 (4,3) — 2nd (4,3)
  hunt + (5,4)?; DCDC mechanism —
  sav0-dc2/2 spans live+dead).
- MIXED-tier (MSUB!=MID) still 0
  (0/24 this Q; plateau holds in ALL
  deviants incl DCDC/FIRE/DCID/dcM3/
  DCONLY).
- DROPSKEW WATCH continues (alt 46/116).
- No commits. Q70 own counts: 1239
  probes / 2478 encodes (B0 44; B1
  168; B2 168; B3 156; B4 204; B5
  72; B5b 144; B6 96; B7 60; GATEVAL
  68; B9 136; S83 24; B10 136; B11a
  60; B11a2 64; B11a3 92; B11c 144;
  B11b1 92; B11b2 68; B8 72; FIREFOLLOW
  72; B12 78; B13 52; B13b 40; B14 72;
  B15 96). 0 ENCFAIL. 83/83 dupe-grade
  agree (56 retouch/dupe + 8 plateau
  + 2 a0 + 17 gate-repro) + 0 unexpected.

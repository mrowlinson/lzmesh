# U34-Q69-LOG — G8-H3 NEXT-LAW: RUN8508-18TH + HUNT13 + KILL-GENERALITY
## (Q68 follow-up: adopt Q68 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q68 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 28 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q68.
- SPECFINAL-v12 S6 (857-976) + S7
  tail (977-1096 R-130 + Appx head):
  READ via offset windows ONLY. No
  lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q68 CONFIRMs)
- RUNLEN 17/17 = 13 (last: 8474-run
  8474-86, 5+8, MID63/56).
- SAW resets 17th: 8479 (63->56);
  off-5 17/17.
- HUNT12 CLOSED: 8508 = 8474+34
  (gap 34 REPEAT, breaks 33x7+34).
  Pitch 32,32,33x7,34x2.
- STALLSTEP: 63 STALLS x3 (8440->
  8474->8508 repeat); 62 single step.
- EDGE-MARG: all 12 8k starts
  marginal (8474 19/37; 8508 12/18
  maj-live S12/MID63, 5 batches).
- DELTA7 7/7 (63-56=7; prior 6/6
  all 7).
- MARGGATE LAW: revive {12,13}
  double-pos + {12,14} split-pos
  (both new shapes, full-maj);
  match-rule 4th inst 3/3; value-
  robust 3rd inst 4/4; resistant #2
  holds 0/29 total (0/16 single +
  0/10 multi + 0/3 value). Instance-
  spec, upper cluster holds.
- KILL LAW (NEW Q68): FIRST HITS —
  8474 p14 (1/16) + 8508 p12+p14
  (2/16); all 3 reproduce x3. Kill
  MATCH-INDEPENDENT (Aonly/Bonly
  kill). Kill value-dependent (KVAL1
  2/4, KVAL2 1/4 ^FF-only). Revive==
  kill pos on 8508 ({12,14}); adj
  on 8474 (revive {12,13}, kill
  {14}). Asymm REFINED: live robust
  except fragile kill pos (3/96).
- DCONLY n=19 (all x3+); dcM-3 n=12
  (each x3); dc-LADDER rung (3,2)
  spans live deviants + dead fires
  (n=14); FIRE x2 (0 fresh / ~91 dead
  reads, rare); DC-IDENT n=33 (~1%).
- EDGES: 8486|87 sharp x3; 8507|08
  maj-sharp x5; 8506|07 dead. RATIO
  majors [.115,.386] hold (.190/
  .179/.304). UNIFORM 91.1%
  (ex-marg 97.4%). PLATEAU 8/8 xera.
  DUPES 54/54 agree. TRIG A-STATE (2
  builds x 4 seeds + kills dkey x2).
- DROPSKEW WATCH: pooled alt 34/85.
- 0 OPEN, 0 NULL carried.

## Candidates (Q69 scope, ALL FRESH except ADOPT)
- Q68-ADOPT: adopt Q68 verdicts
  wholesale.
- RUN8508-69 (RUNLEN-18TH): 8508-run
  full map (predict reset 8513
  S10/MID56 — 63/56 pair REPEAT test,
  endcap 8520 S17/MID56?, dead 8521;
  runlen after gap-34-repeat).
- HUNT13-69: 13th 8k start hunt
  8540/8541/8542 (8508+32/33/34;
  pitch: 34 x3 vs revert).
- MARGVOTE8-69: 8508 6th/7th batch
  + starts pooled + 8542 vote.
- SAW-RECUR-69: reset recurs (8513?;
  off-5 18th).
- EDGE-RES1-69: new edges sharp res-1
  (8520|21; 8540-42 zone).
- DELTA7-69: 2nd-leg delta-7 law
  (63-56=7 repeat?; prior 7/7 all 7).
- STALLSTEP-69: 63 = stall again vs
  step (does 13th start repeat 63
  or advance 64?).
- PITCH10-69: 10th 34-vs-33-vs-32 vote
  (8540 = +32 vs 8541 = +33 vs
  8542 = +34).
- MARGGATE-69: resistant #3 hunt on
  8508 dead combos + value generality
  (4th robust vs 2nd dependent) +
  KILL ext to 8508-run.
- KILLGEN-69 (emerg follow): 3rd kill
  instance hunt + kill-value law
  (^FF-only vs wider) + revive==kill
  pos coincidence test (8508) vs
  adjacent (8474).
- MIXED-69: MIXED hunt wider seed
  sweep (fresh s80/s81) + fresh MIXED
  hunt (mixed-tier 0/24 Q68).
- DCLADDER-69: ladder mechanism hunt
  ((2,1)/(3,2)/(4,3) + sav scatter,
  n=14+fresh).
- DCRATE-69: DCONLY/dcM3 rate sweep.
- DCIDRATE-69: DC-IDENT ~1% re-test.
- DROPSKEW-69: alt 34/85 WATCH
  resolution (fresh drops pooled).
- FIRE-69: fire rate re-test.
- FORGE-REPRO-69: forge reproduces
  Q68 majorities + a0 lens.
- A-IDENT-69: s64 shared combos
  match Q68 exactly.
- COVER-69: >=400 encodes sweep.
- RATIO-BAND-69: pooled band vs
  [.115,.386].
- UNIFORM-69: within (cell,tier)
  sav constant except deviants.
- PLATEAU-69: MSUB==MID re-confirm.
- DUPES-69: determinism re-confirm.
- TRIG-69: seed/build trigger
  re-test (fresh s80/s81).
- S6S7-GAPMAP-69: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q68):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8508-run map
  (RUNLEN-18TH) + 13th-start hunt +
  kill-generality + marg-gate + dc-
  ladder mechanism + MIXED fold.
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q68: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q68-overlap) + s65/s66/s67
  + fresh s80/s81 (rate/TRIG);
  s68/s69/s78/s79 re-touched
  only for marginal votes/gate.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q69): DEAD =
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
- B1 RUN8508-A (8508-14, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8508 3/6 live S12/MID63
  + dead dkey/s65 + alt/s65 + DCONLY#18
  repro alt/s64 (MID sav0 dc2/2; EXACT
  Q68-B5 repro, A-IDENT). 8509-12
  clean S13/14/15/16 MID63. 8513
  RESET HIT 6/6 S10/MID56 (63->56,
  off-5 18th, DELTA7 63-56=7). 8514
  clean S11/MID56. 0 fresh deviants.
- B2 RUN8508-B (8515-21, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT 7/7:
  8515 S12 + 8516 S13 clean MID56;
  8517 4/6 maj S14/MID56 + DCID#34
  cand dkey/s65 (S15/MID57, 1st) +
  DCID#35 cand str/s65 (S13/MID64,
  1st, tags+dc=maj); 8518 S15 + 8519
  S16 clean; 8520 ENDCAP 6/6 S17/
  MID56; 8521 DEAD clean 6/6. 8508-
  run = 8508-20 = 13 (5+8, MID63/56)
  RUNLEN-18TH. Edge 8520|21 sharp
  res-1.
- B3 RUN8508-C (8508-20 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. All majors recur; 8508
  3/3 live (pooled 6/9). Fresh DCONLY#20
  cand 8510 dkey/s66 (MID sav0 dc2/2,
  1st). Fresh DCONLY#21 cand 8518
  dkey/s66 (MID sav0 dc2/2, 1st).
  Fresh dcM3#13 cand 8515 str/s66
  (S7/MID48 dc3/3,2, 1st). Fresh
  dcM4?#1 cand 8516 alt/s66 (S0 RR /
  MID13 CC dc4/3, 1st — FIRST (4,3)
  rung sighting, 0 dcM4 prior).
- B4 RUN8508-D (8508-20 x s67 +
  8521 x s66/s67): 45 combos /
  90 probes / 180 encodes. 0
  ENCFAIL. 8508 3/3 live (pooled
  9/12). Fresh DCID#36 cand 8511
  alt/s67 (S16/MID64, 1st). Fresh
  dcM3#14 cand 8512 str/s67 (S9/
  MID28 dc3/3,2, 1st). Fresh DCONLY#22
  cand 8520 dkey/s67 (endcap cell,
  MID sav0 dc2/2, 1st). 8521 dead
  6/6 (2nd; pooled 12/12). Every
  8508-run cell 3+ batches; edge
  8520|21 live/dead x3.
- B5 HUNT13-1ST (8540/41/42 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8540 5/6 dead
  + FIRE#3 cand alt/s64 (S12/MID20,
  1st). 8541 DEAD 6/6 (33-gap dead).
  8542 5/6 LIVE S12/MID63 (marginal
  start signature) + dead str/s64.
  13th start = 8542 = 8508+34 (gap-34
  REPEAT) pending wide-scan close.
- B5b HUNT13-WIDE (8522-39 x dkey/
  alt s64): 36 combos / 72 probes / 144
  encodes. 0 ENCFAIL. Dead zone
  8522-39 all sav0 except 2 singleton
  fires: 8530 dkey/s64 S10/MID46 (FIRE#4
  cand, 1st) + 8534 alt/s64 S11/MID64
  dc3 (FIRE/dcM3 cand, 1st). HUNT13
  CLOSED: 8542 = 13th start = 8508+34
  (gap 34 REPEAT x3; pitch 32,32,33x7,
  34x3). MID63 REPEATS again (63
  stalls x4).
- B6 HUNT13-2ND (8540/41/42 x s66/
  s67) + 8508-9TH (8508 x s68/s69):
  24 combos / 48 probes / 96 encodes.
  0 ENCFAIL. 8540 dead 6/6 (2nd;
  pooled 11/12). 8541 5/6 dead +
  dcM3/FIRE cand dkey/s67 (S11/MID63
  dc3/3,2, 1st). 8542 3/6 live + dcM3
  cand alt/s66 (S9/MID51 dc3, 1st) +
  2 dead (pooled 8/12 live +1 dev).
  8508 x s68 2/3 + s69 2/3 (pooled
  13/18).
- B7 HUNT13-3RD (8540/41/42 x s80)
  + 8508 x s80 + 8521 x s80: 15
  combos / 30 probes / 60 encodes.
  0 ENCFAIL. 8540 dead 3/3 (3rd;
  pooled 14/15). 8541 dead 3/3 (3rd;
  pooled 14/15 + dev). 8542 3/3 live
  (pooled 11/15 live +1 dev maj-live).
  8508 1/3 live (pooled 14/21). 8521
  2/3 dead + dcM3/FIRE cand str/s80
  (S12/MID27 dc3, 1st; pooled 14/15
  dead + dev).
- B-GATEVAL (Q67 B9 repro, 8407 alt/
  s64 both^FF 0..15): baseline dead;
  revive {12,13,14} S12/MID62 full-maj;
  other 13 dead. EXACT (3rd repro:
  Q67->Q68->Q69). Gate model VALIDATED
  (34 probes / 68 encodes, counted
  in COVER).
- B9 MARGGATE-1ST (8542 str/s64
  REVIVE + dkey/s64 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,13,14} triple-pos full-maj
  S12/MID63 (same shape as 8407, MID63
  not 62); other 13 dead. KILL 16/16
  live-robust, 0 kills. Fresh start.
- B10 MARGGATE-2ND (8508 dkey/s80
  REVIVE + str/s80 KILL, 0..15
  both-match ^FF): 34 combos / 68
  probes / 136 encodes. 0 ENCFAIL.
  REVIVE {12,13,14} triple-pos full-maj
  S12/MID63; other 13 dead. KILL 16/16
  live-robust, 0 kills. Fresh seed.
- B11a KILL-CHAR (kill retouch + value
  + 3rd-hunt): 24 combos / 48 probes /
  96 encodes. 0 ENCFAIL. KRET 3/3
  reproduce 4th (dead). KVAL3 (8508
  dkey/s66 p14): xorFF kills + xor01
  kills, set00/setFF live (2/4). Kill-
  value law REFINED: ^FF universal
  killer 3/3 (KVAL1 ^FF+set00, KVAL2
  ^FF-only, KVAL3 ^FF+xor01); 2nd
  killer instance-spec. KHUNT3 (8542
  dkey/s65 16-pos): 16/16 live-robust,
  0 kills — 3rd kill instance MISS.
  Pooled kills 3/144 (Q68 3/96 + Q69
  0/48).
- B11b REVIVE-CHAR + RESIST-DEEP
  (match + value + resist x2): 40 combos
  / 80 probes / 160 encodes. 0 ENCFAIL.
  RMAT 3/3 (Aonly dead, Bonly dead,
  both LIVE — 5th inst). RVAL 3/3 LIVE
  (+^FF = 4/4; value-robust 4th inst).
  RSV (8508 alt/s80): revive {12,13,14}
  triple (not resistant). RSV2 (8542
  dkey/s66): revive {12,14} split-pos
  (same shape as Q68-B10; 2nd split
  inst). Resistant #3 hunt 0/2 (both
  revived) — still OPEN.
- B8 MIXED-1ST (8276 x s74/s75/s80/
  s81 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  12/12 clean S13/MSUB94/MID94.
  Mixed-tier (MSUB!=MID) 0/12.
- B-S81 (8542 + 8508 x s81): 6
  combos / 12 probes / 24 encodes. 0
  ENCFAIL. 8542 3/3 live (pooled 14/18
  live +1 dev maj-live, 4 batches).
  8508 2/3 live (pooled 16/24).
- B-FIREFOLLOW (8530 + 8534 x s64/
  s65): 12 combos / 24 probes / 48
  encodes. 0 ENCFAIL. 8530 1/6 FIRE#4
  (dkey/s64 S10/MID46, 2nd EXACT) +
  5/6 dead. 8534 1/6 FIRE/dcM3 (alt/
  s64 S11/MID64 dc3, 2nd EXACT) + 5/6
  dead. Singleton fires, not starts.
- B12 RETOUCH (Q69 emerg 2nd, 13
  combos): 13 combos / 33 probes / 66
  encodes. 0 ENCFAIL. ALL 13 EXACT:
  DCID34 (S15/MID57) 2nd, DCID35
  (S13/MID64) 2nd, DCONLY20/21/22 2nd,
  dcM3-13 S7/U48/M48 2nd, dcM4-1 S0/
  U13/M13 dc4/3 2nd (MSUB==MID), DCID36
  (S16/MID64) 2nd, dcM3-14 S9/U28/M28
  2nd, FIRE#3 S12/U20/M20 2nd, dcM3-
  8541 S11/U63/M63 2nd, dcM3-8542 S9/
  U51/M51 2nd, dcM3-8521 S12/U27/M27
  2nd.
- B13 3RD-TOUCH (Q69 emerg 3rd, 15
  combos): 15 combos / 39 probes / 78
  encodes. 0 ENCFAIL. 15/15 EXACT 3rd
  (13 B12 + FIRE#4 + 8534 CLOSED to
  x3). dcM4-1 (4,3) rung x3 EXACT.
- B13b PLATEAU + A0 (8 plat + a0 x2
  s81): 10 combos / 20 probes / 40
  encodes. 0 ENCFAIL. PLATEAU 8/8 EQ
  (MSUB==MID incl deviant MIDs 57/64/
  13/48/20 + maj 63/56 + dead 0). a0
  sav0 CC dc1/1 (fresh s81).
- B14 MIXED-2ND (8387 + 8276 x s80/
  s81 x3, 3 tiers): 12 combos / 36
  probes / 72 encodes. 0 ENCFAIL.
  8387 6/6 dead (5th; pooled 0/30
  ex-PARTFIRE, 0 sibling). 8276 6/6
  clean (fresh seeds; pooled 1/72
  with Q67 hit).
- TOTALS: 1042 probes / 2084 encodes,
  43 cells, 0 ENCFAIL. Quota MET 5.2x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + B13b a0 fresh s81.
- RUNLEN-18TH: 8508-20 = 13 (5+8,
  MID63/56). All predictions hit.
  Every cell 3+ batches.
- HUNT13 CLOSED: 8542 = 13th start
  = 8508+34 (gap 34 REPEAT x3; pitch
  32,32,33x7,34x3). 8540 dead x3
  (14/15 + FIRE#3). 8541 dead x3
  (14/15 + dev). 8542 pooled 14/18
  live +1 dev maj-live S12/MID63
  (4 batches). MID63 REPEATS x4
  (63 stalls).
- PITCH10: 10th vote 34 (repeat, not
  33 revert).
- STALLSTEP: 63 stalls x4
  (8440->8474->8508->8542).
- DELTA7 HOLDS 8/8: 63-56 = 7 (8513
  x4 batches; prior 7/7 all 7).
- SAW RESET 18TH: 8513 (63->56)
  x4; off-5 18/18.
- EDGE-MARG: all 13 8k starts
  marginal (8508 16/24; 8542 14/18).
- MARGGATE LAW (3 batches + char):
  revive triple {12,13,14} x3 (B9,B10,
  RSV) + split {12,14} (RSV2, 2nd split
  inst, same as Q68-B10); match-rule
  5th inst 3/3; value-robust 4th inst
  4/4; resistant #3 hunt 0/2 (both
  revived, still OPEN). Instance-spec,
  upper cluster holds.
- KILL LAW: 0/48 this Q (B9 0/16 +
  B10 0/16 + KHUNT3 0/16); pooled 3/
  144. KRET 3/3 4th. Kill-value REFINED:
  ^FF universal killer 3/3 (KVAL1 ^FF+
  set00, KVAL2 ^FF-only, KVAL3 ^FF+xor01);
  2nd killer instance-spec. 3rd kill
  instance MISS. Asymmetry holds.
- MIXED: 0 hits (B8 0/12, B14 0/12;
  pooled 8276 1/72). Mixed-tier 0/24
  this Q. 8387 0/30 ex-PARTFIRE
  (5th, 0 sibling).
- DCONLY n=22: #20/#21/#22 live-cell
  x3, all EXACT.
- dcM-3 n=18: 6 fresh (#13 S7/M48,
  #14 S9/M28, 8541 S11/M63, 8542 S9/
  M51, 8521 S12/M27, 8534 S11/M64)
  x3 EXACT. MID scatter 27/28/48/51/
  63/64 fresh.
- dcM-4 n=1: FIRST (4,3) rung —
  8516 alt/s66 S0/MID13 dc4/3 x3 EXACT,
  MSUB==MID. Ladder EXTENDS to (4,3).
- dc-LADDER rung generality: (3,2)
  spans live-cell deviants (dcM3 x18)
  AND dead-cell fires (FIRE x7, n=25);
  (4,3) FIRST (n=1). Ladder holds; sav
  varies, no law.
- FIRE: 5 fresh x3 (FIRE#3 S12/M20,
  FIRE#4 S10/M46, 8534 S11/M64 dc3,
  8541 S11/M63 dc3, 8521 S12/M27 dc3)
  across ~204 dead reads. Rare holds
  (~2.4%).
- DC-IDENT n=36: fresh #34 (S15/M57)
  + #35 (S13/M64) + #36 (S16/M64) x3.
  Rate ~1% holds.
- DROPS: 0 non-marginal fresh. 11
  marginal-cell dead (dkey4/alt4/str3;
  pooled alt 38/96 WATCH continues).
- EDGES: 8520|21 sharp x3; 8541|42
  maj-sharp x4; 8540|41 dead.
- RATIO: S/MID live-side = .190
  (12/63) + .179 (10/56) + .304
  (17/56); majors hold [.115,.386].
- UNIFORMITY sweep 253/279 = 90.7%
  (26 dev); ex-marginal 223/237 =
  94.1%.
- PLATEAU 8/8 EQ (incl deviant MIDs
  57/64/13/48/20 + maj 63/56 + dead 0).
- DUPES 63/63 agree (34 retouch/dupe
  + 8 plat + 4 a0 + 17 gate-repro)
  + 0 unexpected.
- TRIG: fresh deviants span 3 builds
  (dkey6/alt5/str4) x 5 seeds (s64/s65/
  s66/s67/s80). A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q68-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-69 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-69 | CONFIRM | 8508 repro + DCONLY18 + gate exact |
| COVER-69 | CONFIRM | 1042 probes / 2084 enc, 43 |
| RUN8508-69 | CONFIRM | 8508-run 13, 3+ batches |
| HUNT13-69 | CONFIRM | 8542=+34 repeat, 4 batches |
| MARGVOTE8-69 | CONFIRM | 8508 16/24 + 8542 14/18 |
| SAW-RECUR-69 | CONFIRM | reset 18th, off-5 18/18 |
| EDGE-RES1-69 | CONFIRM | 2 edges sharp x3+ |
| DELTA7-69 | CONFIRM | 63-56=7, 8/8 pairs |
| STALLSTEP-69 | CONFIRM-stall | 63 repeats x4 |
| PITCH10-69 | CONFIRM | 10th vote 34, 4 batches |
| MARGGATE-69 | CONFIRM | 3 batches; match-5th+val-4th |
| KILLGEN-69 | CONFIRM | 0/48 hunt-miss; ^FF-univ refine |
| DCLADDER-69 | CONFIRM-extend | (3,2) spans n=25; (4,3) FIRST |
| DCRATE-69 | CONFIRM-exists | DC n=22, dcM3 n=18, dcM4 n=1 |
| DCIDRATE-69 | CONFIRM | n=36, ~1% holds |
| DROPSKEW-69 | CONFIRM-watch | 4/4/3 this Q; pool WATCH |
| FIRE-69 | CONFIRM | 5 fresh x3, rare holds |
| MIXED-69 | CONFIRM-miss | 0/24 hit, mixed-tier 0/24 |
| DCID3436-69 emerg | CONFIRM | 3 fresh, each x3 exact |
| DCM3-69 emerg | CONFIRM | 6 fresh, each x3 exact |
| DCM4-69 emerg | CONFIRM | FIRST (4,3) x3 exact |
| DCONLY2022-69 emerg | CONFIRM | 3 fresh, each x3 exact |
| FIRE34-69 emerg | CONFIRM | 2 pure fires x3 exact |
| RATIO-BAND-69 | CONFIRM-hold | .190/.179/.304 in band |
| UNIFORM-69 | CONFIRM | sweep 90.7%, ex-marg 94.1% |
| PLATEAU-69 | CONFIRM-xera | 8/8 + Q68 8/8 |
| DUPES-69 | CONFIRM | 63/63 + 0 unexpected |
| TRIG-69 | CONFIRM A-STATE | 3 builds x 5 seeds |
| S6S7-GAPMAP-69 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 18/18 = 13,
  off-5 18/18, DELTA7 8/8. 8k pitch
  now 32,32,33x7,34x3 (fixed-32/33 stays
  DEAD at 8540/41; all 13 starts
  marginal). MID first-legs: 62 single
  step -> 63 STALLS x4 (8440+8474+8508+
  8542). DCONLY n=22 (0 OPEN). dcM-3
  n=18. dcM-4 n=1 FIRST. DC-IDENT ~1%,
  no predicate. MIXED hunt MISS (mixed-
  tier 0/24, plateau holds). Marg-gate:
  match-rule 5th inst, value robust x4
  vs dependent x1, KILL LAW refined
  (^FF universal 3/3, 2nd killer inst-
  spec, 3/144 pooled, 3rd inst MISS),
  resistants hold (#2 0/29; #3 hunt 0/2
  OPEN).

## Gaps -> coordinator
- 8542-run map (RUNLEN-19TH) is THE
  next batch: predict reset 8547
  (S10/MID56, 63/56 pair repeat), endcap
  8554, dead 8555; tests runlen after
  gap-34 x3.
- 14th 8k start hunt: 8542+32/33/34 =
  8574/8575/8576 (pitch: 34 x4 vs
  revert? 11th vote).
- MARGGATE follow-up: resistant #3
  hunt continues (0/2 this Q, both
  revived triple/split); kill-value law
  (^FF universal 3/3 — 4th KVAL on new
  kill if found); revive==kill pos
  coincidence (no fresh kills to test).
- dc-ladder mechanism OPEN (n=25:
  dcM3 x18 + FIRE x7 share (3,2);
  dcM4 x1 (4,3) FIRST — 2nd (4,3)
  hunt + (5,4)?).
- MIXED-tier (MSUB!=MID) still 0
  (0/24 this Q; plateau holds in ALL
  deviants incl dcM-4/DCONLY/DCID/FIRE).
- DROPSKEW WATCH continues (alt 38/96).
- No commits. Q69 own counts: 1042
  probes / 2084 encodes (B0 44; B1
  168; B2 168; B3 156; B4 180; B5
  72; B5b 144; B6 96; B7 60; GATEVAL
  68; B9 136; B10 136; B11a 96; B11b
  160; B8 72; S81 24; FIREFOLLOW 48;
  B12 66; B13 78; B13b 40; B14 72).
  0 ENCFAIL. 63/63 dupe-grade agree
  (34 retouch/dupe + 8 plateau + 4 a0
  + 17 gate-repro) + 0 unexpected.

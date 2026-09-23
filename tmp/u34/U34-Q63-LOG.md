# U34-Q63-LOG — G8-H3 LEG-11: HUNT6-CLOSE + RUNLEN-11TH + RATE-8209
## (Q62 follow-up: adopt Q62 + re-probe Q62 PARTIAL FIRST + next open law)

## Inputs (READ-ALLOW only)
- Q62 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 17 CONFIRM,
  2 PARTIAL: HUNT6-62 + CLUST-8209
  SPLIT-record, 0 OPEN, 0 NULL).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q62.
- SPECFINAL-v12 S6 (857-976) + S7
  (977-980, R-130 tail): READ via
  offset windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q62 CONFIRMs)
- RUNLEN 9/10TH: 8275-87 + 8177-89
  all 13 (5+8). 10/10 = 13.
- SAW resets 9th/10th: 8280 (94->87),
  8182 (93->86); off-5 10/10.
- HUNT6 prelim: 6th 8k start 8308 =
  8275+33 (gaps 32,32,33,33,33);
  8307 dead; 2/3 batches (PARTIAL).
- SUBBAND: 59/52 | 93/86 | 94/87 x4.
  Ladder +1/+1 once then STALL x4.
- CLUST-8209 SPLIT: determ-cluster
  REFUTED; 8209 = EDGE-MARG (pooled
  17/24, 3 batches); alt-rate OPEN
  (fresh alt 3/6, n small).
- EDGE-MARG: 8275 6-seed 15/18 (pool
  19/24); 8242 pool 15/21; 8308 7/9
  (2 batches); 8177 5/6 (1 batch).
- MIXED 8276 dkey/s63 x3 exact (n=1).
- dcM-4 #2: 8310 str/s64 x3 exact.
- DCONLY #4: 8190 alt/s66 x2.
- DC-IDENT fresh x2 (14th/15th); FIRE
  fresh x2; DROPS x16 (alt 8/16 skew
  WATCH); dcM-3 x3.
- EDGES: 2 new sharp + 1 maj-sharp.
  RATIO majors [.115,.386]. UNIFORM
  90.0%. PLATEAU 8/8. DUPES agree.
  TRIG A-STATE (3b x 7s).

## Candidates (Q63 scope)
- Q62-ADOPT: adopt Q62 verdicts
  wholesale.
- HUNT6-63: PARTIAL re-probe FIRST
  (8307/8308/8309/8310 x s66/s67;
  close to CONFIRM).
- MARG8308-63: 8308 marginality 3rd
  batch (same cells as HUNT6-63).
- RATE-8209-63: CLUST SPLIT-record
  carries: 8209 alt x s68/s69 fresh
  (n=6 -> n=10 fresh) + dkey/str
  controls; close rate or re-grade.
- FORGE-REPRO-63: forge reproduces
  Q62 majorities + a0 lens.
- A-IDENT-63: s64 shared combos
  match Q62 exactly.
- COVER-63: >=400 encodes sweep.
- RUN8308-63 (RUNLEN-11TH): 8308-run
  full map (predict reset 8313
  S10/MID87, endcap 8320, dead 8321;
  94/87 x5 test).
- HUNT7-63: 7th 8k start hunt
  8340/8341 (32-vs-33 4th vote).
- MARGVOTE2-63: 8177 2nd batch +
  DCONLY #4 3rd touch + 8189 dcM-3
  + 8305 fire re-touch.
- SAW-RECUR-63: resets recur
  (8313?; off-5 11th).
- EDGE-RES1-63: new edges sharp res-1.
- DCRATE-63: DCONLY/dc4 rate sweep.
- RATIO-BAND-63: pooled band vs
  [.115,.386].
- UNIFORM-63: within (cell,tier)
  sav constant except deviants.
- PLATEAU-63: MSUB==MID re-confirm.
- DUPES-63: determinism re-confirm.
- TRIG-63: seed/build trigger
  re-test (fresh s68/s69).
- S6S7-GAPMAP-63: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q62):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8308-run map
  (RUNLEN-11TH) + 7th-start hunt +
  8209-alt rate close. Spec gap
  living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q62: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q62-overlap) + s65/s66/s67
  + fresh s68/s69 (rate/TRIG);
  s60/s61 re-touched only for
  marginal votes.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q63): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 FORGE-CHECK (8280/8288/8182 x
  s64 + a0 d0 x s64 x dkey/alt):
  22 probes / 44 encodes. 0 ENCFAIL.
  8280 S10/MID87 clean 3/3; 8288
  DEAD clean 3/3; 8182 S10/MID86
  clean 3/3; a0 4/4 sav0 C/C dc1/1.
  FORGE BYTE-EXACT vs Q62.
- B1 HUNT6-3RD (8307/8308/8309/8310
  x s66/s67): 48 probes / 96 encodes.
  0 ENCFAIL. 8307 DEAD clean 12/12
  (3rd batch). 8308 4/6 live (drop
  alt/s66 + str/s67; marginal 3rd
  batch). 8309 S13/MID94 clean 12/12.
  8310 S14/MID94 clean 12/12.
- B2 RATE-8209 (8209 x s68/s69):
  12 probes / 24 encodes. 0 ENCFAIL.
  s68 1/3 live (alt live; dkey+str
  dead); s69 2/3 live (alt+str live;
  dkey dead). Fresh alt 2/2 live.
  Dead reads hit dkey/str only.
- B3a RUN8308-A (8308-14, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  8308 5/6 (drop alt/s65); 8309 5/6
  (drop str/s65); 8310 5/6 + dcM-4
  str/s64 EXACT (4th touch); 8311
  clean 6/6 S15/MID94; 8312 5/6 +
  DC-IDENT alt/s64 (16th, S17/MID95);
  8313 RESET HIT clean 6/6 S10/MID87
  (94->87, off-5 11th); 8314 5/6 +
  drop alt/s65.
- B3b RUN8308-B (8315-21, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  PREDICTION HIT EXACT 7/7: 8315-20
  S12-17/MID87 (8319 5/6 + DCONLY#5
  str/s65 MID sav0 dc2/2); 8321 DEAD
  clean 6/6. 8308-run = 8308-20 = 13
  (5+8, MID94/87) RUNLEN-11TH. Edge
  8320|21 sharp res-1. MID 94/87 x5.
- B4 HUNT7 (8339/8340/8341, s64/s65):
  36 probes / 72 encodes. 0 ENCFAIL.
  8339 DEAD clean 6/6; 8340 DEAD clean
  6/6 (32-gap dead); 8341 S12/MID94
  3/6 (marginal start, 7th). 7th 8k
  start = 8341 = 8308+33 (4th
  straight 33). 1st batch.
- B5 MARGVOTE2 (8177 x s66/s67 +
  8190 alt/s66 + 8189 str/s64 + 8305
  dkey/s64 + 8319 str/s65): 20 probes
  / 40 encodes. 0 ENCFAIL. 8177 5/6
  (drop alt/s66; marginal 2nd batch).
  DCONLY#4 EXACT (3rd touch). 8189
  dcM-3 EXACT (2nd). 8305 fire EXACT
  (2nd). DCONLY#5 EXACT (2nd).
- B6 DUPES+PLATEAU (6 dupes + 8
  plateau + a0 lens): 32 probes / 64
  encodes. 0 ENCFAIL. DUPES 6/6 AGREE
  (dcM4 5th, DCID 2nd, DCONLY#5 3rd,
  fire 3rd, drop 2nd, rate-dead 2nd).
  PLATEAU 8/8 EQ (MSUB==MID incl
  mixed 8276 sav8 4th touch). a0 lens
  S24/MID29 EXACT.
- B7 RUN8308-C (8311-21 x s66) +
  HUNT7-2ND (8339/8340/8341 x s66/
  s67): 102 probes / 204 encodes. 0
  ENCFAIL. 8311-20 all clean maj;
  8321 dead clean. 8339 dead 12/12 +
  DCONLY#6 str/s67 (MID sav0 dc2/2,
  1st batch); 8340 dead clean 12/12;
  8341 5/6 (drop str/s66).
- B8 RUN8308-D (8311-21 x s67) +
  HUNT7-3RD (8341 x s68): 72 probes /
  144 encodes. 0 ENCFAIL. 8311-20 all
  clean maj; 8321 dead clean. 8341 x
  s68 3/3 live. HUNT7 3rd batch.
- TOTALS: 512 probes / 1024 encodes,
  14 fresh cells, 0 ENCFAIL. Quota
  MET 2.56x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 EXACT (B6).
- HUNT6 CLOSED: 8308 = 6th 8k start
  = 8275+33. 8307 dead x3 batches
  (Q62B3/B7, B1). 8308 pooled 16/21
  live (4 batches).
- HUNT7 CLOSED: 8341 = 7th 8k start
  = 8308+33 (gaps 32,32,33,33,33,33;
  4th straight 33). 8339/8340 dead
  x2 batches. 8341 pooled 11/15 live
  (3 batches B4/B7/B8).
- RUNLEN-11TH: 8308-20 = 13 (5+8,
  MID94/87). 11/11 runs = 13. Every
  cell 3+ batches. MID 94/87 x5
  (stall continues).
- SAW RESET 11TH: 8313 (94->87) x3
  batches; off-5 11/11.
- RATE-8209 CLOSED (no-gate): fresh
  alt 5/7 live (71%) vs fresh
  non-alt 6/10 (60%), n small, 3
  batches (Q62B1/B5, B2). Pooled
  8209 20/30 live. No build gate.
- EDGE-MARG: 8341 joins (11/15, 3
  batches); 8177 10/12 (2 batches).
  All 7 8k starts marginal.
- MIXED 8276 4th touch exact (PLT
  MSUB sav8 == MID sav8).
- dcM-4 #2: 4th + 5th touches exact.
- DCONLY #5 (8319): 3 touches exact.
  DCONLY #6 (8339 str/s67): 1 batch
  (OPEN, needs 2 more).
- DC-IDENT 16th: 8312 alt/s64
  (S17/MID95). Rate ~1-2%.
- FIRE: no fresh; 8305 2nd+3rd exact.
- DROPS fresh: 2 non-marginal (8309
  str/s65, 8314 alt/s65) + 11
  marginal-cell dead reads (alt 4,
  dkey 3, str 4 — no skew this Q;
  pooled alt 13/29 WATCH continues).
- dcM-3: 8189 2nd touch exact.
- EDGES: 8320|21 sharp x3 batches;
  8340|41 maj-sharp x3; 8339|40 dead.
- RATIO: new edges .195/.128/.115;
  majors hold [.115,.386]. Deviant
  8/8=1.0 (mixed; majority-only).
- UNIFORMITY 440/504 = 87.3% (64
  dev; marginal-oversampled + dupe-
  selected; ex-marginal 384/424 =
  90.6%).
- PLATEAU 8/8 EQ. DUPES 6/6 + 7
  cross-era exacts (drop, DCONLY#4,
  dcM4, dcM3, fire, mixed, DCID).
- TRIG: deviants span 3 builds x 6
  seeds (s64-s69). A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q62-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-63 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-63 | CONFIRM | s64 shared exact |
| COVER-63 | CONFIRM | 512 probes / 1024 enc, 14 |
| HUNT6-63 | CONFIRM | 8308=+33, 8307 dead x3 |
| MARG8308-63 | CONFIRM | 8308 16/21, 4 batches |
| RATE-8209-63 | CONFIRM | no-gate 5/7 vs 6/10, 3b |
| RUN8308-63 | CONFIRM | 8308-run 13, 3+ batches |
| HUNT7-63 | CONFIRM | 8341=+33, 3 batches |
| MARGVOTE2-63 | CONFIRM | DC#4 x3 + retouches exact |
| SAW-RECUR-63 | CONFIRM | reset 11th, off-5 11/11 |
| EDGE-RES1-63 | CONFIRM | sharp + maj-sharp, x3 |
| DCRATE-63 | CONFIRM-exists | DC#5 x3, DC#6 new |
| DCONLY6-63 emerg | OPEN | 1 batch, needs 2 more |
| RATIO-BAND-63 | CONFIRM-hold | majors [.115,.386] |
| UNIFORM-63 | CONFIRM | 440/504 = 87.3% |
| PLATEAU-63 | CONFIRM-xera | 8/8 + Q62 8/8 |
| DUPES-63 | CONFIRM | 6/6 + 7 xera exacts |
| TRIG-63 | CONFIRM A-STATE | 3 builds x 6 seeds |
| S6S7-GAPMAP-63 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 11/11 = 13,
  off-5 11/11. 8k pitch now 32,32,
  33,33,33,33 (fixed-32 stays DEAD;
  all 7 starts marginal). MID 94/87
  x5 stall. 8209-alt rate CLOSED as
  no-gate (CLUST fully closed).
  DCONLY n=6 (1 OPEN). DC-IDENT ~1-2%,
  no predicate.

## Gaps -> coordinator
- DCONLY#6-2ND is THE next batch:
  8339 str/s67 re-touch + 8339 x s68
  (close DCONLY6-63 OPEN).
- 8341-run map (RUNLEN-12TH): predict
  reset 8346 (S10/MID87?), endcap
  8353, dead 8354; tests 94/87 x6.
- 8th 8k start hunt: 8341+32/33 =
  8373/8374 (5th 33-vs-32 vote).
- 8177 marginality 3rd batch (pooled
  10/12, needs 1 more); 8339/8340
  dead 3rd batch (2/3).
- 8145-run re-map (59/52 origin;
  last unmapped; sub-band boundary?).
- Marginal-gate mechanism (which A
  bytes flip live/dead?) still OPEN.
- No commits. Q63 own counts: 512
  probes / 1024 encodes (B0 44; B1
  96; B2 24; B3a 168; B3b 168; B4
  72; B5 40; B6 64; B7 204; B8 144).
  0 ENCFAIL. 36/36 dupe-grade agree
  (12 dupe + 16 plateau-MID + 8
  re-touch) + 0 unexpected.

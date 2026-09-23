# U34-Q64-LOG — G8-H3 LEG-12: DCONLY6-CLOSE + RUNLEN-12TH + HUNT8
## (Q63 follow-up: adopt Q63 + re-probe Q63 OPEN FIRST + next open law)

## Inputs (READ-ALLOW only)
- Q63 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 19 CONFIRM,
  1 OPEN: DCONLY6-63 emerg 1 batch,
  0 NULL).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q63.
- SPECFINAL-v12 S6 (857-976) + S7
  tail (977-980 R-130 + Appx head):
  READ via offset windows ONLY. No
  lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q63 CONFIRMs)
- RUNLEN 11/11TH: 8308-20 = 13
  (5+8, MID94/87). 11/11 = 13.
- SAW resets 11th: 8313 (94->87);
  off-5 11/11.
- HUNT6 CLOSED: 8308 = 8275+33
  (8307 dead x3). HUNT7 CLOSED:
  8341 = 8308+33 (4th straight 33).
  Pitch 32,32,33,33,33,33.
- SUBBAND: 59/52 | 93/86 | 94/87 x5
  (stall continues).
- RATE-8209 CLOSED no-gate (fresh
  alt 5/7 vs non-alt 6/10; pooled
  20/30). CLUST fully closed.
- EDGE-MARG: all 7 8k starts
  marginal (8308 16/21 4b; 8341
  11/15 3b; 8177 10/12 2b).
- MIXED 8276 x4; dcM-4 #2 x5;
  DCONLY #5 x3; DC-IDENT 16 known
  (~1-2%); FIRE 8305 x3; dcM-3 x2.
- EDGES: 8320|21 sharp x3;
  8340|41 maj-sharp x3; 8339|40 dead.
  RATIO majors [.115,.386]. UNIFORM
  87.3% (marg-oversampled). PLATEAU
  8/8. DUPES agree. TRIG A-STATE
  (3b x 6s s64-s69).
- OPEN carried: DCONLY#6 (8339
  str/s67 MID sav0 dc2/2, 1 batch).

## Candidates (Q64 scope)
- Q63-ADOPT: adopt Q63 verdicts
  wholesale.
- DCONLY6-64: OPEN re-probe FIRST
  (8339 str/s67 re-touch + 8339 x
  s68/s69 fresh + 8340 dead-3rd;
  close to CONFIRM or re-grade).
- RUN8341-64 (RUNLEN-12TH): 8341-run
  full map (predict reset 8346
  S10/MID87, endcap 8353, dead 8354;
  94/87 x6 test).
- HUNT8-64: 8th 8k start hunt
  8372/8373/8374 (5th 32-vs-33 vote).
- MARGVOTE3-64: 8177 3rd batch +
  8341 marginal votes + DCONLY#6
  3rd touch + 8339/8340 dead 3rd.
- RUN8145-64: 8145-run re-map (1st
  run, 59/52 origin; predict 8145-49
  MID59, reset 8150 MID52, endcap
  8157, dead 8158).
- FORGE-REPRO-64: forge reproduces
  Q63 majorities + a0 lens.
- A-IDENT-64: s64 shared combos
  match Q63 exactly.
- COVER-64: >=400 encodes sweep.
- SAW-RECUR-64: resets recur
  (8346?; 8150?; off-5 12th/13th).
- EDGE-RES1-64: new edges sharp res-1.
- DCRATE-64: DCONLY/dc4 rate sweep.
- RATIO-BAND-64: pooled band vs
  [.115,.386].
- UNIFORM-64: within (cell,tier)
  sav constant except deviants.
- PLATEAU-64: MSUB==MID re-confirm.
- DUPES-64: determinism re-confirm.
- TRIG-64: seed/build trigger
  re-test (fresh s70/s71).
- S6S7-GAPMAP-64: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q63):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = DCONLY6 close
  + 8341-run map (RUNLEN-12TH) +
  8th-start hunt + 8145-run map.
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q63: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q63-overlap) + s65/s66/s67
  + s68/s69 + fresh s70/s71 (rate/
  TRIG); s60/s61 re-touched only
  for marginal votes.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q64): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 FORGE-CHECK (forge-exact pre-
  check: a0 d0 x s64 x dkey/alt +
  8280 x s64 x3): 5 combos / 10
  probes / 20 encodes. a0 2/2 sav0
  C/C dc1/1, lens S24/MID29 EXACT.
  8280 S10/MID87 clean 3/3 EXACT.
  FORGE BYTE-EXACT vs Q63.
- B0-rest (8288/8182 x s64): 6 combos
  / 12 probes / 24 encodes. 8288 DEAD
  clean 3/3; 8182 S10/MID86 clean 3/3.
  B0 TOTAL 11 combos / 22 probes / 44
  encodes. 0 ENCFAIL. FORGE-REPRO EXACT.
- B1 DCONLY6-2ND (OPEN FIRST: 8339
  str/s67 + 8339 x s68/s69 + 8340 x
  s68/s69): 13 combos / 26 probes /
  52 encodes. 0 ENCFAIL. DCONLY#6
  RE-TOUCH EXACT (MID sav0 dc2/2,
  2nd batch). 8339 fresh 6/6 dead
  clean (dc1/1). 8340 dead 3rd batch
  clean 6/6.
- B2a RUN8341-A (8341-47, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8341 3/6 live S12/MID94
  (marginal 4th batch). 8342 5/6 +
  drop str/s65. 8343 clean S14/MID94.
  8344 5/6 + DCID#17 alt/s64 (S8/
  MID57). 8345 clean S16/MID94. 8346
  RESET HIT clean 6/6 S10/MID87
  (94->87, off-5 12th). 8347 5/6 +
  DCID#18 alt/s64 (S12/MID88).
- B2b RUN8341-B (8348-54, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT EXACT 7/7:
  8348 S12/MID87 5/6 + DCONLY#7 emerg
  alt/s65 (MID sav0 dc2/2, 1st batch);
  8349 S13/MID87 + drop dkey/s64 +
  DCID#19 dkey/s65 (S12/MID44); 8350
  clean S14; 8351 S15 5/6 + drop
  dkey/s65; 8352 clean S16; 8353
  ENDCAP S17/MID87 5/6 + DCID#20
  dkey/s64 (S11/MID87, S-only);
  8354 DEAD clean 6/6. 8341-run =
  8341-53 = 13 (5+8, MID94/87)
  RUNLEN-12TH. Edge 8353|54 sharp
  res-1. MID 94/87 x6.
- B2c RUN8341-C (8341-53 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. All majors recur; 8341
  2/3 live (str/s66 dead). No fresh
  deviants.
- B2d RUN8341-D (8341-53 x s67 +
  8354 x s66/s67): 45 combos / 90
  probes / 180 encodes. 0 ENCFAIL.
  All clean maj (8341 3/3 live).
  8354 dead clean 6/6. Every 8341-run
  cell 3+ batches; edge 8353|54
  sharp x3.
- B3 HUNT8-1ST (8372/8373/8374 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8372 DEAD
  clean 6/6; 8373 DEAD clean 6/6
  (32-gap dead); 8374 S12/MID95 5/6
  (drop dkey/s64; marginal start,
  8th). 8th 8k start = 8374 = 8341+33
  (5th straight 33). NOTE MID95: 8th
  first-leg un-stalls 94->95.
- B4 HUNT8-2ND (8372/3/4 x s66/s67)
  + 8177-3RD (8177 x s68/s69): 24
  combos / 48 probes / 96 encodes. 0
  ENCFAIL. 8372/8373 dead 12/12 (2nd
  batch). 8374 6/6 live S12/MID95
  (2nd; pooled 11/12). 8177 6/6 live
  S12/MID93 (marginality 3rd batch;
  pooled 16/18).
- B5 RUN8145-A (8145-51, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8145 clean 6/6 S12/MID59
  (start, live). 8146 S13/MID59 5/6 +
  DCONLY#8 emerg dkey/s65 (MID sav0
  dc2/2, 1st). 8147 clean S14. 8148
  clean S15. 8149 S16/MID59 5/6 +
  DCSAV#1 emerg alt/s65 (S5/MID81,
  dc 3/2 vs maj 2/1; sav+dc double
  deviant, 1st). 8150 RESET HIT clean
  6/6 S10/MID52 (59->52, off-5 13th).
  8151 clean S11/MID52.
- B6 RUN8145-B (8152-58, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT EXACT 7/7:
  8152 S12, 8153 S13, 8154 S14, 8155
  S15, 8156 S16, 8157 ENDCAP S17/MID52,
  8158 DEAD clean 6/6. 8145-run =
  8145-57 = 13 (5+8, MID59/52).
  Edge 8157|58 sharp res-1.
- B7 RUN8145-C (8145-57 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. 8145 2/3 live (alt/s66
  dead; marginality shows). 8147 2/3
  + drop dkey/s66. 8150 2/3 maj +
  DCSAV#2 emerg alt/s66 (S6/MID51 dc
  3/2; sav+dc double, 1st). 8154 2/3
  maj + DCID#21 alt/s66 (S15/MID53).
  Rest clean maj.
- B8 RUN8145-D (8145-57 x s67 +
  8158 x s66/s67): 45 combos / 90
  probes / 180 encodes. 0 ENCFAIL.
  All clean maj except DCID#22
  8153 alt/s67 (S13/MID49, MID-only).
  8158 dead clean 12/12. Every
  8145-run cell 3+ batches; edge
  8157|58 sharp x3.
- B9 HUNT8-3RD (8372/3/4 x s70 fresh)
  + 8341 x s70: 12 combos / 24 probes
  / 48 encodes. 0 ENCFAIL. 8372/8373
  dead 6/6 (3rd batch). 8374 1/3 live
  (str; dkey+alt dead; pooled 12/15,
  3 batches). 8341 2/3 maj + dcM-3 #4
  emerg dkey/s70 (S9/MID52 dc3/2;
  folded from DCSAV tag, 1st).
- B10 RETOUCH (13 x S/MID + MIXED
  MSUB/MID): 14 combos / 28 probes /
  56 encodes. 0 ENCFAIL. ALL EXACT:
  DCONLY#6 3rd (CLOSED), #7 2nd, #8
  2nd; dcM-3 #2/#3/#4 2nd (fold:
  DCSAV sig == dcM-3 sig 3/2);
  DCID#17/#19 2nd; dcM4 #2 6th
  (S6/MID31 dc4/3); FIRE 4th (S11/
  MID31 dc3/2); dcM-3 #1 3rd (S9/
  MID31 dc3/2); DCONLY#4 4th; #5 4th;
  MIXED 5th (MSUB==MID sav8).
- B11 DUPES+PLATEAU+A0+TRIG (6 dupes
  + 8 plat + a0 x2 + 8374 x s71): 19
  combos / 38 probes / 76 encodes. 0
  ENCFAIL. DUPES 6/6 AGREE (DCONLY#7
  3rd, #8 3rd, dcM-3 #2/#3/#4 3rd,
  DCID#20 2nd — ALL emerg CLOSED).
  PLATEAU 8/8 EQ (MSUB==MID incl
  MID95 + MID59/52). a0 sav0 C/C
  dc1/1 (lens S24/MID29 per B0).
  8374 x s71 3/3 live S12/MID95
  (fresh, 4th batch; pooled 15/18).
- TOTALS: 894 probes / 1788 encodes,
  31 fresh cells, 0 ENCFAIL. Quota
  MET 4.47x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + B11 a0 re-touch.
- DCONLY6 CLOSED: 8339 str/s67 MID
  sav0 dc2/2 x3 touches (B1/B10/Q63).
  Q63 OPEN CLOSED.
- DCONLY n=8: #7 (8348 alt/s65) x3,
  #8 (8146 dkey/s65) x3, all EXACT.
  All 8 instances 3+ touches.
- dcM-3 n=4: FOLD — DCSAV#1/2/3 sig
  (M-dc3/C-dc2, sav-dev) == dcM-3 #1
  sig (8189 S9/MID31 dc3/2). #2
  (8149 S5/MID81), #3 (8150 S6/MID51),
  #4 (8341 S9/MID52) each x3 EXACT.
  #1 x3 (B10). dc-LADDER noted:
  live-nom (2,1) -> dcM3 (3,2) ->
  dcM4 (4,3); sav varies (no law).
- RUNLEN-12TH: 8341-53 = 13 (5+8,
  MID94/87). 14/14 predictions hit.
  Every cell 3+ batches. MID 94/87
  x6 (stall holds through 12th).
- RUNLEN-13TH: 8145-57 = 13 (5+8,
  MID59/52). 14/14 predictions hit.
  Every cell 3+ batches. 1st run
  mapped; all 8 runs now mapped.
- 13/13 runs = 13. Last unmapped
  run closed.
- HUNT8 CLOSED: 8374 = 8th 8k start
  = 8341+33 (5th straight 33; pitch
  32,32,33,33,33,33,33). 8372/8373
  dead x3 batches. 8374 pooled 15/18
  (4 batches). MID95: 8th first-leg
  UN-STALLS 94->95 (2nd leg TBD).
- SAW RESET 12TH + 13TH: 8346
  (94->87) x4 batches; 8150 (59->52)
  x3; off-5 13/13.
- EDGE-MARG: all 8 8k starts
  marginal (8145 11/12 3b; 8177
  16/18 3b; 8341 22/30 5b; 8374
  15/18 4b).
- MIXED 8276 5th exact (PLT sav8).
- dcM-4 #2 6th (S6/MID31 dc4/3).
- DC-IDENT n=22: fresh #17 (S8/
  MID57) x2, #18 (S12/MID88), #19
  (S12/MID44) x2, #20 (S11/MID87
  S-only) x2, #21 (S15/MID53), #22
  (S13/MID49 MID-only). Rate 6/406
  = 1.5% (~1-2% holds).
- FIRE: no fresh; 8305 4th (S11/
  MID31 dc3/2 — fire carries dc3).
- DROPS fresh: 4 non-marginal (dkey
  3, str 1) + 8 marginal-cell dead
  reads (alt 3, dkey 3, str 2 — no
  skew; pooled alt 16/41 WATCH).
- EDGES: 8353|54 sharp x3;
  8373|74 maj-sharp x4; 8157|58
  sharp x3; 8372|73 dead.
- RATIO: new edges .195/.126/.327;
  majors hold [.115,.386].
- UNIFORMITY sweep 788/828 = 95.2%
  (40 dev); ex-marginal-cell 710/732
  = 97.0%; incl retouch-selected
  820/885 = 92.7%.
- PLATEAU 8/8 EQ + xera. DUPES 6/6
  + 14 retouch exacts.
- TRIG: deviants span 3 builds x 5
  deviant-bearing seeds (s64-s67 +
  s70); s68/s69/s71 clean small-n.
  A-STATE (no build/seed gate).

## Verdicts
| candidate | verdict | counts |
| Q63-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-64 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-64 | CONFIRM | s64 shared 11 combos exact |
| COVER-64 | CONFIRM | 894 probes / 1788 enc, 31 |
| DCONLY6-64 | CONFIRM | 3rd touch exact; OPEN CLOSED |
| DCONLY7-64 emerg | CONFIRM | x3 exact |
| DCONLY8-64 emerg | CONFIRM | x3 exact |
| DCM3-234-64 emerg | CONFIRM | fold DCSAV==dcM3; each x3 |
| RUN8341-64 | CONFIRM | 8341-run 13, 3+ batches |
| HUNT8-64 | CONFIRM | 8374=+33, 4 batches |
| MARGVOTE3-64 | CONFIRM | 8177 x3 + starts pooled |
| RUN8145-64 | CONFIRM | 8145-run 13, 3+ batches |
| SAW-RECUR-64 | CONFIRM | resets 12th+13th, off-5 13/13 |
| EDGE-RES1-64 | CONFIRM | 3 edges sharp x3+ |
| DCRATE-64 | CONFIRM-exists | DC n=8, dcM3 n=4 |
| RATIO-BAND-64 | CONFIRM-hold | majors [.115,.386] |
| UNIFORM-64 | CONFIRM | sweep 95.2%, ex-marg 97.0% |
| PLATEAU-64 | CONFIRM-xera | 8/8 + Q63 8/8 |
| DUPES-64 | CONFIRM | 6/6 + 14 retouch exacts |
| TRIG-64 | CONFIRM A-STATE | 3 builds x 5+ seeds |
| S6S7-GAPMAP-64 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 13/13 = 13,
  off-5 13/13. 8k pitch now 32,32,
  33,33,33,33,33 (fixed-32 stays
  DEAD; all 8 starts marginal). MID
  94/87 stalled x6 then UN-STALLS to
  95 at 8th run. DCONLY n=8 (0 OPEN).
  dcM-3 n=4 (fold closed). DC-IDENT
  ~1.5%, no predicate. dc-ladder
  (2,1)->(3,2)->(4,3) noted, sav
  varies, no law claimed.

## Gaps -> coordinator
- 8374-run map (RUNLEN-14TH) is THE
  next batch: predict reset 8379
  (S10/MID88? — 2nd leg TBD, delta-7
  guess), endcap 8386, dead 8387;
  tests 95/88 pair + stall-vs-step.
- 9th 8k start hunt: 8374+32/33 =
  8406/8407 (6th 33-vs-32 vote).
- Marginal-gate mechanism (which A
  bytes flip live/dead?) still OPEN.
- dc-ladder mechanism ((2,1)/(3,2)/
  (4,3) + sav scatter) OPEN, n=7.
- No commits. Q64 own counts: 894
  probes / 1788 encodes (B0 44; B1
  52; B2a 168; B2b 168; B2c 156; B2d
  180; B3 72; B4 96; B5 168; B6 168;
  B7 156; B8 180; B9 48; B10 56; B11
  76). 0 ENCFAIL. 52/52 dupe-grade
  agree (28 retouch + 12 dupe + 8
  plateau-MID + 4 a0) + 0 unexpected.

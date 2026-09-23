# U34-Q62-LOG — G8-H3 LEG-10: CLUST-8209 CLOSE + RUNLEN-9TH + SUBBAND
## (Q61 follow-up: adopt Q61 + re-probe Q61 PARTIAL FIRST + next open law)

## Inputs (READ-ALLOW only)
- Q61 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 19 CONFIRM,
  1 REFUTE fixed-32, 1 PARTIAL
  CLUST-8209, 0 OPEN, 0 NULL).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q61.
- SPECFINAL-v12 S6 (857-936) + S7
  (977-980, R-130 tail): READ via
  offset windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q61 CONFIRMs)
- RUNLEN 6/7/8TH: 8209-21, 8242-54,
  7089-7101 all 13 (5+8). 8/8 = 13.
- SAW resets 7th/8th: 8247 (94->87),
  7094 (51->44); off-5 8/8.
- PITCH-32-as-fixed REFUTED: gaps
  32,32,33,33; 5th 8k start 8275.
- EDGE-MARG: starts content-marginal
  (8242 11/15 live 5-seed, 8275 4/6).
- MID-LADDER: 7k fixed 51/44 x4; 8k
  94/87 x3 stall; 8145-run 59/52 =
  separate sub-band (OPEN).
- DC-IDENT fresh x3 (~1-2%); FIRE
  fresh x2; DROPS x12 (alt watch);
  DCONLY #3; dcM-3 x3; dcM-4 n=1.
- EDGES res-1: 3 sharp + 2 maj-sharp.
  RATIO majors [.115,.386]. UNIFORM
  94.1%. PLATEAU 15/15. DUPES 8/8 +
  46/48 + 1/1. TRIG A-STATE (3b x 4s).

## Candidates (Q62 scope)
- Q61-ADOPT: adopt Q61 verdicts
  wholesale.
- CLUST-8209-62: PARTIAL re-probe
  FIRST (8209 x s64/s65/s66/s67;
  close or re-grade).
- FORGE-REPRO-62: forge reproduces
  Q61 majorities + a0 lens.
- A-IDENT-62: s64 shared combos
  match Q61 exactly.
- COVER-62: >=400 encodes sweep.
- RUN8275-62 (RUNLEN-9TH): 8275-run
  full map (predict reset 8280
  S10/MID87, endcap 8287, dead 8288;
  94/87 x4 test).
- HUNT6-62: 6th 8k start hunt
  8307/8308 (32-vs-33 3rd vote).
- SUBBAND-62: 8177-run re-map
  (Q59-era 2-seed; 59/52 vs 93/86?).
- MIXED-8276-62: 8276 mixed tag-flip
  3rd touch (n=1).
- EDGE-MARG-62: 8275 5-seed vote
  (marginal-gate follow-up).
- SAW-RECUR-62: resets recur
  (8280?/8182?; off-5 9th/10th).
- EDGE-RES1-62: new edges sharp res-1.
- DCRATE-62: DCONLY/dc4 rate sweep.
- RATIO-BAND-62: pooled band vs
  Q61 [.115,.386].
- UNIFORM-62: within (cell,tier)
  sav constant except deviants.
- PLATEAU-62: MSUB==MID re-confirm.
- DUPES-62: determinism re-confirm.
- TRIG-62: seed/build trigger
  re-test (fresh s65/s66/s67).
- S6S7-GAPMAP-62: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same as Q59-Q61):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8275-run map
  (RUNLEN-9TH) + 6th-start hunt +
  MID-SUBBAND (8177-run re-map).
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q61: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q61-overlap) + s65/s66/s67
  (fresh); s60/s61 re-touched only
  for marginal votes.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q62): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B1 CLUST-8209 (8209 x s64/s65/s66/
  s67, FIRST per brief): 24 probes /
  48 encodes. 0 ENCFAIL. 8209 IS
  MARGINAL (run-start, like 8242/
  8275): S live12 8/12, MID live94
  8/12. Per-seed live: s64 1/3, s65
  1/3, s66 3/3, s67 3/3. Dead reads
  span ALL builds (dkey 2/4, alt
  1/4, str 1/4; fresh-only dkey 1/3,
  alt 1/3, str 0/3 — NO alt gate).
  s64 2nd-touch EXACT recur of Q61
  B5 (alt live + dkey full-dead +
  str sav0-dc2/2 exotic drop). Alt
  pooled ~4/8 across eras but fresh
  alt rate == other builds; cluster
  hypothesis DYING, marginal frame
  WINS. Needs B7b (s60/s61) to close.
- B0 OVL (Q61-B6a 8 cells x s64 +
  a0): 52 probes / 104 encodes. 0
  ENCFAIL. 8/8 EXACT recur incl
  8221 alt/s64 exotic drop (S dead,
  MID sav0 dc2/2 — 4th touch, same
  build). Resets/edges/endcaps all
  3/3. a0 4/4 (sav0 C/C dc1/1;
  S24/MID29 lens). FORGE BYTE-EXACT.
- B2a RUN8275-A (8275-81, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  8275 S12/MID94 5/6 + drop dkey/s64
  (marginal start recurs); 8276-79
  S13-16/MID94 (8278 5/6 + exotic
  drop str/s64 MID sav0 dc2/2);
  8280 S10/MID87 RESET HIT clean 6/6
  (94->87, off-5 9th); 8281 S11/MID87
  5/6 + DC-IDENT dkey/s64 (S12/MID88,
  tags+dc identical).
- B2b RUN8275-B (8282-88, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  PREDICTION HIT EXACT 7/7: 8282-87
  S12-17/MID87 all 6/6 clean; 8288
  DEAD clean 6/6. 8275-run = 8275-87
  = 13 (5+8, MID94/87) RUNLEN-9TH.
  Edge 8287|88 sharp res-1. MID 94/87
  x4 (stall continues).
- B3 HUNT6 (8304-10, s64/s65): 84
  probes / 168 encodes. 0 ENCFAIL.
  6th 8k start = 8308 = 8275+33
  (gaps 32,32,33,33,33; 3rd straight
  33). 8307 DEAD clean 6/6 (32-gap
  dead). 8308 S12/MID94 5/6 + drop
  alt/s65 (marginal start recurs);
  8309 S13/MID94 5/6 + drop str/s65;
  8310 S14/MID94 5/6 + dcM-4-flavor
  str/s64 (S6 dc4/-, MID31 dc4/3 —
  candidate #2). 8305 DEAD 5/6 +
  fire dkey/s64 (S11/MID31 dc3).
- B4a SUBBAND-A (8177-83, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  8177 S12/MID93 5/6 + drop str/s64
  (marginal start recurs, 5th); 8178-
  81 S13-16/MID93 clean; 8182 S10/
  MID86 RESET HIT clean 6/6 (93->86,
  off-5 10th); 8183 S11/MID86 clean.
- B4b SUBBAND-B (8184-90, s64/s65):
  84 probes / 168 encodes. 0 ENCFAIL.
  8184-88 S12-16/MID86 clean; 8189
  S17/MID86 5/6 + dcM-3-flavor str/
  s64 (S9 dc3/-, MID31 dc3/2); 8190
  DEAD clean 6/6. 8177-run = 8177-89
  = 13 (5+8, MID93/86) RUNLEN-10TH.
  Edge 8189|90 sharp res-1. Sub-band
  map: 59/52 | 93/86 | 94/87 x4.
- B5 MARGVOTE (8275 x s60/s61/s66/s67
  + 8209 x s60/s61 + 8242 x s65/s66):
  48 probes / 96 encodes. 0 ENCFAIL.
  8275 6-seed vote 15/18 live (s60/s61/
  s66 3/3, s64 2/3, s65 3/3, s67 1/3;
  dead = s64 dkey + s67 dkey/alt — no
  gate). 8209: s60 alt DEAD + s61 alt
  DC-IDENT (S13/MID95) — alt hot but
  flavors vary (dead/DCID/mixed), 4
  clean across eras; deterministic-
  cluster DEAD, rate question OPEN.
  8242 x s65/s66: alt dead both (pooled
  8242 15/21 live). Alt skew in dead
  reads continues (WATCH).
- B6 MIXED+DCRATE (8276 x s63 + 8310
  x s64/s66 + dead 8288/8190/8307 x
  s66/s67): 54 probes / 108 encodes.
  0 ENCFAIL. MIXED 8276 dkey/s63
  EXACT recur (S8 C/C tag-flip, MID8
  DC-IDENT; 2nd touch). dcM-4 cand
  8310 str/s64 EXACT recur (S6 dc4/-,
  MID31 dc4/3; 2nd touch) + s66 clean.
  Fresh FIRE 8288 alt/s66 (S11/MID76
  dc3). Fresh DCONLY #4: 8190 alt/s66
  (MID sav0 dc2/2 vs 1/1, S-clean).
  8307 dead clean.
- B7 POSTHOC-3RD (7 cells x s66 + 6
  dupes + 8 plateau): 70 probes / 140
  encodes. 0 ENCFAIL. 3RD: 8280/8287/
  8182/8189 clean 3/3; 8288 fire alt/
  s66 recurs exact (2nd touch); 8308
  2/3 + drop alt/s66; 8190 DCONLY
  alt/s66 recurs exact (2nd touch).
  DUPES 6/6 AGREE (mixed 3rd, dcM4
  3rd, DCID + 3 exotics). PLATEAU 8/8
  EQ (DCID/fire/dcM4/exotic/mixed/
  fire2/live/dead ctrls).
- TOTALS: 668 probes / 1336 encodes,
  19 fresh cells + 14-cell 8177
  re-map, 0 ENCFAIL. Quota MET 3.34x.

## Findings
- FORGE BYTE-EXACT: B0 52/52 (8/8
  cells incl 8221 alt exotic) + a0
  4/4 (S24/MID29) + B1 s64 exact.
- RUNLEN 9/10TH: 8275-87 (5+8,
  MID94/87) + 8177-89 (5+8, MID93/
  86). 10/10 runs = 13.
- SAW RESET 9TH/10TH: 8280 (94->87)
  + 8182 (93->86); off-5 10/10.
- HUNT6: 6th 8k start = 8308 =
  8275+33 (gaps 32,32,33,33,33; 3rd
  straight 33). 8307 dead clean.
  2 batches — needs 3rd touch.
- SUBBAND: 8177-run 93/86 (re-map,
  3 batches). Sub-band map: 8145-run
  59/52 | 8177-run 93/86 | 8209+
  94/87 x4. Ladder +1/+1 once (93/86
  ->94/87) then STALLS x4.
- CLUST-8209 SPLIT: deterministic-
  cluster REFUTED (4+ clean across
  3 batches/4 seeds, flavors vary
  dead/DCID/mixed); 8209 = EDGE-MARG
  member (pooled 17/24 live, 3
  batches); alt-rate question OPEN
  (fresh alt 3/6 vs base ~6%, n
  small, marginal-confounded).
- EDGE-MARG: 8275 6-seed 15/18 (pool
  19/24); 8242 pool 15/21; 8308
  marginal 7/9 (2 batches); 8177
  marginal 5/6 (1 batch). No gate.
- MIXED 8276 dkey/s63 3rd touch
  exact (S8 C/C tag-flip, MID8
  DC-IDENT). Deterministic n=1 class.
- dcM-4 #2: 8310 str/s64 (S6 dc4/-,
  MID31 dc4/3) 3 touches exact.
- DCONLY #4: 8190 alt/s66 (MID sav0
  dc2/2, S-clean) 2 touches.
- DC-IDENT fresh x2 (14th/15th):
  8281 dkey/s64 (S12/MID88), 8209
  alt/s61 (S13/MID95). Rate ~1-2%.
- FIRE fresh x2: 8305 dkey/s64
  (S11/MID31 dc3) + 8288 alt/s66
  (S11/MID76 dc3). 7 batches span.
- DROPS fresh x16 (alt 8/16 — skew
  WATCH continues; dkey 4, str 4).
- dcM-3 fresh x3 (8189 str/s64 +
  2 fire-flavors, Q61 taxonomy).
- EDGES: 2 new sharp (8287|88,
  8189|90) + 1 maj-sharp (8307|08);
  3 old sharp hold (B0).
- RATIO: edges re-touched exactly
  (10/87=.115, 17/44=.386). Majors
  hold [.115,.386]. Deviant excursion
  8/8=1.0 (mixed; band majority-only).
- UNIFORMITY 594/660 = 90.0% (66
  dev; marginal-oversampled; ex-
  marginal 542/588 = 92.2%).
- PLATEAU 8/8. DUPES 6/6 + B0 48/48
  + B1-s64 6/6 + fire/DCONLY 2nds.
- TRIG: deviants span 3 builds x 7
  seeds (s60/s61/s63-s67). A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q61-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-62 | CONFIRM | B0 52/52 + a0 4/4 + B1 |
| A-IDENT-62 | CONFIRM | s64 4 batches exact |
| COVER-62 | CONFIRM | 668 probes / 1336 enc, 19+14 |
| RUN8275-62 | CONFIRM | 8275-run 13, 3 batches |
| HUNT6-62 | PARTIAL | 8308=+33, 2/3 batches |
| SUBBAND-62 | CONFIRM | 8177-run 93/86, 3 batches |
| MIXED-8276-62 | CONFIRM-exists | 3 touches exact, n=1 |
| EDGE-MARG-62 | CONFIRM | 8275 6-seed + 8242 re |
| MARG-8209-62 emerg | CONFIRM | 8209 17/24, 3 batches |
| SAW-RECUR-62 | CONFIRM | resets 9/10, off-5 10/10 |
| EDGE-RES1-62 | CONFIRM | 2 sharp + 1 maj-sharp |
| CLUST-8209-62 | PARTIAL | determ REFUTE; rate OPEN |
| DCRATE-62 | CONFIRM-exists | dcM4 #2 x3, DCONLY #4 |
| RATIO-BAND-62 | CONFIRM-hold | majors [.115,.386] |
| UNIFORM-62 | CONFIRM | 594/660 = 90.0% |
| PLATEAU-62 | CONFIRM-xera | 8/8 + Q61 15/15 |
| DUPES-62 | CONFIRM | 6/6 + 48/48 + 2nds |
| TRIG-62 | CONFIRM A-STATE | 3 builds x 7 seeds |
| S6S7-GAPMAP-62 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 10/10 = 13,
  off-5 10/10. 8k pitch now 32,32,
  33,33,33 (fixed-32 stays DEAD;
  drift explained by EDGE-MARG:
  all 5 8k starts marginal). MID
  sub-bands TRISECTED (59/52 | 93/86
  | 94/87 x4); ladder stalled. 8209-
  alt deterministic-cluster DEAD —
  marginal sampling + hot-combo rate
  question (fresh 3/6, n small).
  dcM-4 now n=2 (3-touch exact);
  MIXED n=1 (3-touch exact); DCONLY
  n=4. DC-IDENT ~1-2%, no predicate.

## Gaps -> coordinator
- HUNT6-3RD is THE next batch:
  8307/8309/8310 x s66/s67 (close
  HUNT6-62 PARTIAL to CONFIRM).
- 8308-run map (RUNLEN-11TH): predict
  reset 8313 (S10/MID87?), endcap
  8320, dead 8321; tests 94/87 x5.
- 7th 8k start hunt: 8308+32/33 =
  8340/8341 (4th 33-vs-32 vote).
- 8145-run re-map (59/52 origin;
  last unmapped; sub-band boundary?).
- 8177 marginality 1 batch (needs 2
  more); 8308 marginality 2 batches
  (needs 1 more); DCONLY #4 needs
  3rd touch; 8189 dcM-3 + 8305 fire
  need re-touch (1 batch each).
- CLUST rate: 8209 alt x s68/s69
  (fresh 2 seeds; n=6 -> n=10 fresh)
  or accept OPEN.
- Marginal-gate mechanism (which A
  bytes flip live/dead?) still OPEN.
- No commits. Q62 own counts: 668
  probes / 1336 encodes (B1 48; B0
  104; B2a 168; B2b 168; B3 168; B4a
  168; B4b 168; B5 96; B6 108; B7
  140). 0 ENCFAIL. 70/70 dupe-grade
  agree (12 dupe + 48 B0 + 6 B1-s64
  + 4 fire/DCONLY 2nds) + 2 fresh
  minority reads (8308 alt/s66 drop,
  expected).

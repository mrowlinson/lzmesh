# U34-Q65-LOG — G8-H3 NEXT-LAW: RUN8374-14TH + HUNT9 + GATE/LADDER
## (Q64 follow-up: adopt Q64 + NO carried OPEN — all candidates FRESH)

## Inputs (READ-ALLOW only)
- Q64 log: READ. Verdicts ADOPTED
  wholesale (1 ADOPTED + 20 CONFIRM,
  0 OPEN, 0 NULL — CLEAN SWEEP).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59-Q64.
- SPECFINAL-v12 S6 (857-976) + S7
  tail (977-1096 R-130 + Appx head):
  READ via offset windows ONLY. No
  lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q64 CONFIRMs)
- RUNLEN 13/13 = 13 (all runs mapped;
  last: 8341-run + 8145-run, 5+8).
- SAW resets 13th: 8346 (94->87);
  8150 (59->52); off-5 13/13.
- HUNT8 CLOSED: 8374 = 8341+33
  (5th straight 33). Pitch 32,32,
  33,33,33,33,33.
- SUBBAND: 94/87 x6 stall, then
  UN-STALLS 94->95 at 8th first leg
  (8374 S12/MID95 pooled 15/18 4b).
- EDGE-MARG: all 8 8k starts
  marginal (8145 11/12 3b; 8177
  16/18 3b; 8341 22/30 5b; 8374
  15/18 4b).
- MIXED 8276 x5; dcM-4 #2 x6;
  DCONLY n=8 (all x3+); dcM-3 n=4
  (DCSAV fold closed, each x3);
  DC-IDENT n=22 (~1.5%); FIRE 8305
  x4 (S11/MID31 dc3/2).
- EDGES: 8353|54 sharp x3; 8373|74
  maj-sharp x4; 8157|58 sharp x3;
  8372|73 dead. RATIO majors
  [.115,.386]. UNIFORM 95.2%
  (ex-marg 97.0%). PLATEAU 8/8 xera.
  DUPES agree. TRIG A-STATE (3
  builds x 5+ seeds).
- dc-LADDER noted: live-nom (2,1)
  -> dcM3 (3,2) -> dcM4 (4,3); sav
  varies, no law.
- DROPSKEW WATCH: pooled alt 16/41.
- 0 OPEN, 0 NULL carried.

## Candidates (Q65 scope, ALL FRESH except ADOPT)
- Q64-ADOPT: adopt Q64 verdicts
  wholesale.
- RUN8374-65 (RUNLEN-14TH): 8374-run
  full map (predict reset 8379
  S10/MID88, endcap 8386 S17/MID88,
  dead 8387; 95/88 pair test).
- HUNT9-65: 9th 8k start hunt
  8405/8406/8407 (8405 dead-anchor;
  6th 32-vs-33 vote).
- MARGVOTE5-65: 8374 5th/6th batch
  + starts pooled + 8341 vote.
- SAW-RECUR-65: reset recurs (8379?;
  off-5 14th).
- EDGE-RES1-65: new edges sharp res-1
  (8386|87; 8406|07 zone).
- DELTA7-65: 2nd-leg delta-7 law
  (95-88=7?; prior 94-87, 59-52,
  93-86 all 7).
- STALLSTEP-65: 95 = new stall start
  vs single step (1st-leg law).
- PITCH6-65: 6th 33-vs-32 vote
  (8406 = +32 vs 8407 = +33).
- MARGGATE-65 (NEW mechanism): A-flip
  gate scan on 8374 marginal cell
  (which A bytes flip live/dead?).
- DCLADDER-65: ladder mechanism hunt
  ((2,1)/(3,2)/(4,3) + sav scatter,
  n=7+fresh).
- DCRATE-65: DCONLY/dcM3 rate sweep.
- DCIDRATE-65: DC-IDENT ~1.5% re-test.
- DROPSKEW-65: alt 16/41 WATCH
  resolution (fresh drops pooled).
- FIRE-65: fire rate re-test.
- FORGE-REPRO-65: forge reproduces
  Q64 majorities + a0 lens.
- A-IDENT-65: s64 shared combos
  match Q64 exactly.
- COVER-65: >=400 encodes sweep.
- RATIO-BAND-65: pooled band vs
  [.115,.386].
- UNIFORM-65: within (cell,tier)
  sav constant except deviants.
- PLATEAU-65: MSUB==MID re-confirm.
- DUPES-65: determinism re-confirm.
- TRIG-65: seed/build trigger
  re-test (fresh s72/s73).
- S6S7-GAPMAP-65: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same Q59-Q64):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = 8374-run map
  (RUNLEN-14TH) + 9th-start hunt +
  marg-gate + dc-ladder mechanism.
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q64: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s64 (Q64-overlap) + s65/s66/s67
  + fresh s72/s73 (rate/TRIG);
  s68/s69/s70/s71 re-touched only
  for marginal votes.
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q65): DEAD =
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
  3/3 EXACT. FORGE BYTE-EXACT.
- B1 RUN8374-A (8374-80, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. 8374 5/6 live S12/MID95
  + dead dkey/s64 (marginal 5th).
  8375 clean S13/MID95. 8376 clean
  S14/MID95. 8377 5/6 + DCONLY#9
  emerg dkey/s65 (MID sav0 dc2/2,
  1st). 8378 clean S16/MID95. 8379
  RESET HIT 5/6 S10/MID88 (95->88,
  off-5 14th, DELTA7 95-88=7) +
  dcM-3 #5 emerg dkey/s65 (S9/MID55
  dc3/2, 1st). 8380 clean S11/MID88.
- B2 RUN8374-B (8381-87, s64/s65):
  42 combos / 84 probes / 168 encodes.
  0 ENCFAIL. PREDICTION HIT EXACT 7/7:
  8381 S12, 8382 S13, 8383 S14 clean;
  8384 4/6 maj S15/MID88 + dcM-3 #6
  emerg alt/s65 (S6/MID21 dc3/2, 1st)
  + DCONLY#10 emerg str/s65 (MID sav0
  dc2/2, 1st); 8385 S16 clean; 8386
  ENDCAP S17/MID88 clean 6/6; 8387
  DEAD clean 6/6. 8374-run = 8374-86
  = 13 (5+8, MID95/88) RUNLEN-14TH.
  Edge 8386|87 sharp res-1.
- B3 RUN8374-C (8374-86 x s66):
  39 combos / 78 probes / 156 encodes.
  0 ENCFAIL. All majors recur; 8374
  3/3 live (pooled 23/27). Fresh
  DCID#23 8385 dkey/s66 (S17/MID89,
  tags+dc = maj, 1st).
- B4 RUN8374-D (8374-86 x s67 +
  8387 x s66/s67; note 8387 x s67
  ran 2x, harmless): 51 combos /
  102 probes / 204 encodes. 0
  ENCFAIL. 8374 3/3 live (pooled
  26/30, 6 batches). Fresh DCID#24
  8376 dkey/s67 (S15/MID94) +
  DCID#25 8376 alt/s67 (S15/MID96)
  (sav-only, 1st). DROP 8386 str/s67
  (sav0, endcap, 1st). PARTFIRE#1
  8387 alt/s66 (S8/MID8 CC nom-dc,
  sav8 <fire-9, 1st). 8387 else dead
  11/12. Every 8374-run cell 4
  batches; edge 8386|87 maj-sharp x4.
- B5 HUNT9-1ST (8405/8406/8407 x
  s64/s65): 18 combos / 36 probes /
  72 encodes. 0 ENCFAIL. 8405 DEAD
  clean 6/6; 8406 DEAD clean 6/6
  (32-gap dead); 8407 S12/MID62 4/6
  + dead alt/s64 + dcM-3 #7 emerg
  alt/s65 (S9/MID22 dc3/2, 1st).
  9th 8k start = 8407 = 8374+33
  (6th straight 33; marginal). NOTE
  MID62: NEW first-leg (95 single
  step, not stall).
- B6 HUNT9-2ND (8405/6/7 x s66/s67)
  + 8374-7TH (8374 x s68/s69): 24
  combos / 48 probes / 96 encodes. 0
  ENCFAIL. 8405/8406 dead 12/12 (2nd
  batch). 8407 6/6 live S12/MID62
  (2nd; pooled 10/12 maj). 8374 5/6
  live + dead alt/s68 (7th batch;
  pooled 31/36).
- B7 HUNT9-3RD (8405/6/7 x s72
  fresh) + 8374 x s72: 12 combos /
  24 probes / 48 encodes. 0 ENCFAIL.
  8405 2/3 dead + FIRE#2 emerg
  str/s72 (S12/MID45 dc3/2, 1st).
  8406 dead 3/3 (3rd). 8407 0/3 live
  (s72 fully dead; pooled 10/15 maj,
  3 batches — heavily marginal).
  8374 x s72 3/3 live (8th batch;
  pooled 34/39).
- B8 MARGGATE-1ST (A-flip scan x20
  pos, 8374 alt/s64 KILL + dkey/s64
  REVIVE): 42 combos / 84 probes /
  168 encodes. 0 ENCFAIL. KILL: NO
  single flip kills (live robust
  20/20). REVIVE: exactly pos12
  revives (S12/MID95 full maj);
  other 19 stay dead. Gate ASYMM,
  B-region (A[12]/B[12]).
- B9 MARGGATE-2ND (gap-fill + A/B
  disentangle + value sweep): 18
  combos / 36 probes / 72 encodes. 0
  ENCFAIL. pos14 ALSO revives (full
  B-region 0-15 complete: revive =
  {12,14}). Aonly12 dead, Bonly12
  dead, both12 LIVE (repro) — gate
  needs A[12]==B[12] match. Value
  sweep (match): {35,00,FF} LIVE;
  {ca,cb,90} dead — value-dependent,
  no 1-bit rule. KILL still 0/24.
- B10 MARGGATE-3RD (generality: 3
  fresh dead instances x pos12/14/
  13): 12 combos / 24 probes / 48
  encodes. 0 ENCFAIL. 8374 dkey/s70:
  NO revive (resistant). 8374
  alt/s68: {13,14} revive. 8407
  dkey/s72: {12,13,14} revive. Gate
  positions INSTANCE-specific,
  cluster B-region upper (12-14);
  all revives full-maj. Gate law:
  some dead instances revive via
  single B-region flips; live
  unkilled 24/24.
- B11 RETOUCH (Q65 emerg 2nd + known
  4th/3rd): 16 combos / 32 probes /
  64 encodes. 0 ENCFAIL. ALL 16
  EXACT: DCONLY#9/#10 2nd, dcM-3
  #5/#6/#7 2nd, DCID#23/#24/#25 2nd,
  DROP8386 2nd (determ dead-read),
  PARTFIRE#1 2nd, FIRE#2 2nd,
  DCONLY#7/#8 4th, dcM-3 #2/#4 4th,
  DCID#20 3rd.
- B12 DUPES+PLATEAU+A0+TRIG (7 dupes
  + 8 plat + a0 x2 + 8407 x s73 x3
  + 8374 x s73): 21 combos / 42
  probes / 84 encodes. 0 ENCFAIL.
  DUPES 7/7 3rd-touch EXACT
  (DCONLY#9/#10, dcM-3 #5/#6/#7,
  PARTFIRE#1, FIRE#2 — ALL emerg
  CLOSED to x3). PLATEAU 8/8 EQ
  (MSUB==MID incl MID95/88/62). a0
  sav0 C/C dc1/1 lens S24/MID29. s73:
  8407 3/3 live S12/MID62 (fresh,
  4th batch; pooled 13/18); 8374
  dkey/s73 live (pooled 35/40).
- TOTALS: 696 probes / 1392 encodes,
  17 fresh cells, 0 ENCFAIL. Quota
  MET 3.48x.

## Findings
- FORGE BYTE-EXACT: B0 22/22 + a0
  lens S24/MID29 + B12 a0 re-touch.
- RUNLEN-14TH: 8374-86 = 13 (5+8,
  MID95/88). 14/14 predictions hit.
  Every cell 4 batches.
- HUNT9 CLOSED: 8407 = 9th 8k start
  = 8374+33 (6th straight 33; pitch
  32,32,33x6). 8405/8406 dead x3
  batches. 8407 pooled 13/18
  maj-live (4 batches) + dcM-3 #7.
  MID62: NEW first-leg (95 single
  step, not stall).
- DELTA7 HOLDS 4/4: 95-88 = 7 (8379
  x4 batches; prior 59-52, 93-86,
  94-87 all 7).
- SAW RESET 14TH: 8379 (95->88) x4;
  off-5 14/14.
- EDGE-MARG: all 9 8k starts
  marginal (8374 35/40 10b; 8407
  13/18 4b).
- MARGGATE LAW (3 batches): revive
  positions instance-specific
  ({12,14} / {13,14} / {12,13,14} /
  none), cluster B-region upper;
  all revives full-maj; match
  A[12]==B[12] required (1 inst);
  value-dependent, no 1-bit rule;
  KILL 0/24 (live robust). Asymmetry
  law candidate.
- DCONLY n=10: #9 (8377 dkey/s65)
  x3, #10 (8384 str/s65) x3, all
  EXACT. All 10 instances 3+ touches.
- dcM-3 n=7: #5 (8379 S9/MID55),
  #6 (8384 S6/MID21), #7 (8407
  S9/MID22) each x3 EXACT. Sav
  scatter widens (MID 21..96).
- dc-LADDER rung generality: (3,2)
  spans live-cell deviants (dcM3 x7)
  AND dead-cell fires (FIRE x2).
  Ladder (2,1)->(3,2)->(4,3) holds;
  sav varies, no law.
- FIRE#2 (8405 str/s72 S12/MID45
  dc3/2) x3 — fire carries dc3 (2/2).
- PARTFIRE#1 NEW CLASS (8387 alt/s66
  S8/MID8 CC nom-dc) x3. MIXED
  sibling? (needs MSUB read, Q66).
- DC-IDENT n=25: fresh #23 (S17/
  MID89) x2, #24 (S15/MID94) x2, #25
  (S15/MID96) x2. Rate ~1% (holds
  ~1-2%).
- DROPS fresh: 1 non-marginal (str,
  endcap 8386, determ) + 6
  marginal-cell dead reads (dkey 2,
  alt 2, str 2 — even; pooled alt
  18/47 WATCH continues).
- EDGES: 8386|87 maj-sharp x4;
  8406|07 maj-sharp x4; 8405|06 dead.
- RATIO: S/MID live-side = .193
  (17/88) + .194 (12/62); majors
  hold [.115,.386].
- UNIFORMITY sweep 222/239 = 92.9%
  (17 dev); ex-marginal-cell 193/203
  = 95.1%.
- PLATEAU 8/8 EQ (16/16 xera).
  DUPES 35/35 agree (23 retouch/dupe
  + 8 plat-MID + 4 a0) + gate-repro
  exact + 0 unexpected.
- TRIG: fresh deviants span 3 builds
  (dkey 3, alt 4, str 3) x 4 seeds
  (s65/s66/s67/s72). A-STATE.

## Verdicts
| candidate | verdict | counts |
| Q64-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-65 | CONFIRM | B0 22/22 + a0 lens exact |
| A-IDENT-65 | CONFIRM | 8374 x s64 3/3 + a0 exact |
| COVER-65 | CONFIRM | 696 probes / 1392 enc, 17 |
| RUN8374-65 | CONFIRM | 8374-run 13, 4 batches |
| HUNT9-65 | CONFIRM | 8407=+33, 4 batches |
| MARGVOTE5-65 | CONFIRM | 8374 35/40 + 8407 13/18 |
| SAW-RECUR-65 | CONFIRM | reset 14th, off-5 14/14 |
| EDGE-RES1-65 | CONFIRM | 2 edges maj-sharp x4 |
| DELTA7-65 | CONFIRM | 95-88=7, 4/4 pairs |
| STALLSTEP-65 | CONFIRM | 95 single step (62 new) |
| PITCH6-65 | CONFIRM | 6th vote 33, 3 batches |
| MARGGATE-65 | CONFIRM | 3 batches; asym+instance law |
| DCLADDER-65 | CONFIRM-exists | rung (3,2) spans live+fire |
| DCRATE-65 | CONFIRM-exists | DC n=10, dcM3 n=7 |
| DCIDRATE-65 | CONFIRM | n=25, ~1% holds |
| DROPSKEW-65 | CONFIRM-even | 2/2/2 this Q; pool WATCH |
| FIRE-65 | CONFIRM-exists | FIRE#2 x3, dc3 2/2 |
| PARTFIRE-65 emerg | CONFIRM-exists | x3; MSUB fold Q66 |
| DCONLY910-65 emerg | CONFIRM | x3 exact |
| DCM3-567-65 emerg | CONFIRM | each x3 exact |
| RATIO-BAND-65 | CONFIRM-hold | .193/.194 in band |
| UNIFORM-65 | CONFIRM | sweep 92.9%, ex-marg 95.1% |
| PLATEAU-65 | CONFIRM-xera | 8/8 + Q64 8/8 |
| DUPES-65 | CONFIRM | 35/35 + 0 unexpected |
| TRIG-65 | CONFIRM A-STATE | 3 builds x 4+ seeds |
| S6S7-GAPMAP-65 | CONFIRM | map re-delivered, same |

- Gate reading: RUNLEN 14/14 = 13,
  off-5 14/14, DELTA7 4/4. 8k pitch
  now 32,32,33x6 (fixed-32 stays
  DEAD; all 9 starts marginal). MID
  first-legs: 95 single step -> 62
  new subband. DCONLY n=10 (0 OPEN).
  dcM-3 n=7. DC-IDENT ~1%, no
  predicate. PARTFIRE new class n=1.
  Marg-gate: revive exists (B-region,
  instance-specific), live unkilled.

## Gaps -> coordinator
- 8407-run map (RUNLEN-15TH) is THE
  next batch: predict reset 8412
  (S10/MID55? — 2nd leg TBD, delta-7
  guess), endcap 8419, dead 8420;
  tests 62/55 pair.
- 10th 8k start hunt: 8407+32/33 =
  8439/8440 (7th 33-vs-32 vote).
- PARTFIRE-vs-MIXED fold: MSUB read
  on 8387 alt/s66 (triple-8 = fold).
- MARGGATE follow-up: match-rule
  generality (1 inst); dkey/s70
  resistant wider scan.
- dc-ladder mechanism OPEN (n=9:
  dcM3 x7 + FIRE x2 share (3,2)).
- No commits. Q65 own counts: 696
  probes / 1392 encodes (B0 44; B1
  168; B2 168; B3 156; B4 204; B5
  72; B6 96; B7 48; B8 168; B9 72;
  B10 48; B11 64; B12 84). 0
  ENCFAIL. 35/35 dupe-grade agree
  (23 retouch/dupe + 8 plateau-MID
  + 4 a0) + gate-repro + 0
  unexpected.

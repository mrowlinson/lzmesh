# U34-Q59-LOG — G8-H3 LEG-7: S-SAW-RESET + LOW3-GATE + ALT-DROP
## (Q58 follow-up: adopt Q58 + re-probe Q58 OPEN/RECUR + next open law)

## Inputs (READ-ALLOW only)
- Q58 log: READ. Verdicts ADOPTED
  WHOLESALE (4 DC-IDENT cells, S-SAW
  novel, fire-zone sharp res-2,
  rate ~3.3%, forge byte-exact).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW).
- SPECFINAL-v12 S6 (857-936) + S7
  (934-1053): READ via offset
  windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Candidates (Q59 scope)
- Q58-ADOPT: adopt Q58 verdicts
  wholesale.
- FORGE-REPRO-59: forge reproduces
  Q58 majorities + lens triple.
- A-IDENT-59: shared (s58/s59,build,d)
  combos match Q58 (A-identity).
- COVER-59: >=400 encodes over
  sweep arms.
- DC-IDENT-RECUR-59: 7040/7044/8156/
  8172 recur exactly.
- FIRE-ZONE-RECUR-59: Q58 live/dead
  runs recur.
- LOW3-PRED-59: next fresh DC-IDENT
  has low3=4 (Q58 watch).
- DC-IDENT-5TH: fresh DC-IDENT
  instance in sweep.
- ALT-DROP-59: alt dead-drop bias
  re-test (fresh seed s60).
- TAGSWAP-59: same-A renamed-tag
  control AGREEs (no label leak).
- S-SAW-MAP-59: step-1 ramp mapped
  over >=1 MID-level run.
- S-SAW-RESET-59: reset coincides
  with MID-level boundary.
- FIRE-EDGE-RES1-59: edges bisected
  to res-1 (odd-d).
- EXOTIC-RATE-59: rate consistent
  with Q58 ~3.3%.
- DC-EXOTIC-RECUR-59: fresh dcM-3.
- DEAD-DROP-RECUR-59: fresh sav-0
  drops in live cells.
- FIRE-IN-DEAD-59: fresh live-sig
  fires in dead cells.
- RATIO-BAND-59: pooled band update.
- UNIFORM-59: within (cell,tier)
  sav constant except deviants.
- PLATEAU-59: MSUB==MID on
  deviants.
- DUPES-59: determinism re-confirm.
- TRIG-59: seed/build trigger
  re-test.
- DCONLY-59: dc/tag-only diffs
  (sav-clean) exist.
- S6S7-GAPMAP-59: S6/S7 gaps mapped;
  next-law scale justification.

## S6/S7 gap map (S6S7-GAPMAP basis)
- S6.1 lane/wrap: OPEN none.
- S6.2 sb24..28: OPEN none.
- S6.3 u32 wrap: OPEN none.
- S6.4 U-sb3/even-d: OPEN none.
- S6.5 MAX/entry: OPEN MINOR U4
  (>2G srclen unprobed; out of U34
  scale).
- S6.6 L9 horizon: OPEN MINOR
  GAP09-U1/U5/U6 (decay mech, 64M
  outlier, 48-52M cliff; needs
  >=24M inputs; out of U34 scale).
- S6.7 maxDistance: OPEN none.
- S7.1 ib23/24: OPEN none.
- S7.2 reserved: OPEN MINOR R-119/
  U7b (empty-substream reserved
  mode; decode-forge; out of U34
  encode sweep).
- S7.3 floors: OPEN MINOR U6/R-121
  (-3B-at-9 geometry; owner lane).
- S7.4 scope: OPEN MINOR R-130
  (XBLD5 breadth replay).
- NEXT-LAW READING: no S6/S7 gap is
  probale at U34 encode-only ~8KB
  scale. NEXT open law at U34 scale
  = Q58 unformalized NOVELs:
  S-SAW-RESET + LOW3-GATE (+ ALT-DROP
  resolution). This is the spec gap
  that lives at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q58: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s59 (Q58-overlap) + s60 (fresh).
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side;
  dc from parse_comp footer.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 OVL: 14 probes / 28 encodes.
  FORGE BYTE-EXACT 14/14: 7040
  s58/str S sav12 C/R dc2 + MID
  sav77 C/C dc2/1; 7044 s59/dkey
  S13/MID63; 8156 s58/str S17/
  MID53; 8172 s59/str MID2 dc1/1
  + S sav0 R/R (dead-tier clean);
  a0 662fbf84/1a0925aa/b281b874/
  d51a4ce4 all match Q58; 8182
  MSUB lens 8227/8313 3/3; 8182
  s57/dkey 8|18|18 dcM-3.
  0 ENCFAIL.
- B1 SAW-A (7032-7040 step1, s59/s60):
  108 probes / 216 encodes. 0 ENCFAIL.
  Majors: 7032 DEAD (0 R/R + 0 C/C
  dc1/1); 7033-7037 LIVE MID51, S
  ramp 12,13,14,15,16; 7038-7040
  LIVE MID44, S 10,11,12 (RESET at
  7037/7038 = MID 51->44 boundary).
  Edge res-1: 7032|7033 sharp.
  DEVs: 7033 s60/dkey drop sav0;
  7034 s59/alt drop RECUR (Q58);
  7038 s59/dkey drop RECUR + s60/
  dkey drop fresh. Drop MID dc:
  1/1 (dead-like) or 2/2 (sym).
- B2 SAW-B (7041-7048 step1, s59/s60):
  96 probes / 192 encodes. 0 ENCFAIL.
  Majors: 7041-7045 LIVE MID44, S
  ramp 13,14,15,16,17; 7046-7048
  DEAD clean 6/6. Edge res-1:
  7045|7046 sharp. DEVs: 7043 s59/
  dkey drop sav0; 7044 s59/dkey
  DC-IDENT RECUR (S13 vs 16 below,
  MID63 vs 44 above, dc2/1).
  Drop builds B1+B2: dkey 4, alt 1
  (alt bias NOT showing here).
- B3 SAW-C (8176-8183 step1, s59/s60):
  96 probes / 192 encodes. 0 ENCFAIL.
  Majors: 8176 DEAD; 8177-8181 LIVE
  MID93, S ramp 12,13,14,15,16;
  8182-8183 LIVE MID86, S 10,11
  (RESET at 8181/8182 = MID 93->86
  boundary; 2nd SAW instance).
  Edge res-1: 8176|8177 sharp.
  8180 15|93 + 8181 16|93 + 8182
  10|86 match Q58. DEVs: 8177 s60/
  dkey + s60/alt drops; 8178 s60/
  dkey drop; 8183 s60/alt drop.
- B4 SAW-D (8184-8190 step1, s59/s60):
  84 probes / 168 encodes. 0 ENCFAIL.
  Majors: 8184-8189 LIVE MID86, S
  ramp 12,13,14,15,16,17; 8190
  DEAD. Edge res-1: 8189|8190
  sharp. DEVs: 8187 s59/str FRESH
  dcM-3 (S sav7 dc3 vs 15; MID
  sav27 dc3/2 vs 86; below maj);
  8188 s59/alt drop RECUR (Q58);
  8189 s60/str drop sav0.
  Drop builds Q59: dkey 6, alt 4,
  str 1 (fresh only: dkey 5, alt 2,
  str 1; s60 spans all 3 builds).
- B5 EDGE (7017/8157/8209, s59/s60):
  36 probes / 72 encodes. 0 ENCFAIL.
  7017 LIVE 17|44 (edge res-1:
  7017|7018); 8157 LIVE 17|52
  (edge: 8157|8158); 8209 LIVE
  12|94 + DOUBLE-alt drops (s59/alt
  + s60/alt sav0, same cell; edge:
  8208|8209). All sharp.
- B6 RECUR-CELL (8156/8172 full):
  24 probes / 48 encodes. 0 ENCFAIL.
  8156: S16/MID52 clean 6/6 (Q58
  DC-IDENT was s58, out of sweep
  seeds); majors match Q58. 8172:
  S dead-clean; MID DEV s59/str
  sav2 dc1/1 DC-IDENT RECUR.
- B8a DEAD-RUN (7049-7057 step1):
  108 probes / 216 encodes. ALL
  DEAD clean except 7054 s59/alt
  fire-in-dead dcM-3 RECUR (S5 dc3,
  MID23 dc3/2; Q58 exact).
- B8b EDGE+RUN (7058-7066 step1):
  108 probes / 216 encodes. 0 ENCFAIL.
  7058-7060 DEAD; 7061 LIVE 12|51
  (+ s60/alt drop; edge res-1:
  7060|7061 sharp); 7062-7065 S
  ramp 13,14,15,16 MID51; 7066
  RESET S10 MID44 (+ s59/alt drop
  RECUR). 3rd SAW instance:
  boundary-at-offset-5 AGAIN.
  Fresh dcM-3: 7064 s60/dkey (S9
  dc3 vs 15; MID42 dc3/2 vs 51).
  RUN-LEN WATCH: 7033-7045 = 13
  cells (5+8 split); 8177-8189 =
  13 cells (5+8 split). PREDICT
  7061-run: 7061-7073 live (13),
  S 10..17 over 7066-7073, DEAD
  at 7074. B9 tests it.
- B9 RUNLEN-TEST (7067-7075 step1,
  s59/s60): 108 probes / 216 encodes.
  0 ENCFAIL. PREDICTION 18/18 HIT:
  7067-7073 S 11,12,13,14,15,16,17
  MID44 all clean 6/6; 7074-7075
  DEAD clean 6/6. Run 7061-7073 =
  13 cells (5+8). Edge res-1:
  7073|7074 sharp.
- B7 POSTHOC: 24 probes / 48 encodes.
  MSUB 12/12 PLATEAU (sav+tags+dc
  all match MID: DC-IDENT 63/2,
  dcM-3 27/42/23, drops 0). TAGSWAP
  2/2 AGREE (same-A renamed-tag;
  no label channel). DUPES 4/4
  AGREE (drop both tiers + 8172
  DC-IDENT + 7040 DC-IDENT).
- B10 RECUR-3RD: 4 probes / 8 encodes.
  7040 s58/str S+MID + 8156 s58/str
  S+MID all 4/4 RECUR exact.
- B11 RECUR-3RD-b: 2 probes / 4 encodes.
  8156 s58/str S+MID RECUR (3rd touch).
- TOTALS: 812 probes / 1624 encodes,
  64 cells, 0 ENCFAIL. Quota MET 4x.

## Findings
- FORGE BYTE-EXACT: B0 14/14 + all
  Q58 majors recur (8180 15|93, 8181
  16|93, 8182 10|86, 8156 16|52,
  7044/7054/7034/7038/7066/8188
  deviants exact, a0 4/4).
- DC-IDENT RECUR 4/4, >=3 touches
  each: 7040 (B0+B7+B10), 7044
  (B0+B2+B7), 8156 (B0+B10+B11),
  8172 (B0+B6+B7). 0 FRESH in 384
  sweep combos (NULL; rate-favored
  ~0.5%/combo; LOW3-pred untested).
- S-SAW FORMALIZED (3 runs step-1):
  run-start S=12 +1/d; MID-level
  step => S resets to 10 +1/d;
  boundary-at-offset-5 3/3 (7037/8
  51->44, 8181/2 93->86, 7065/6
  51->44); run cap S=17.
- FIRE-RUNLEN-13 (emergent, then
  PROSPECTIVE): runs 7033-45,
  8177-89 = 13 cells (5+8); B9
  predicted 7061-73 + 7074-dead
  18/18 HIT. 3/3 runs = 13.
- EDGES res-1: 8/8 Q58 edges sharp
  (7032|33, 7045|46, 7060|61,
  8176|77, 8189|90 fully mapped;
  7017|18, 8157|58, 8208|09 live-side
  + Q58 dead-side) + new 7073|74.
- ALT BIAS DEAD: fresh drops 11
  (dkey 5, alt 5, str 1); s60 spans
  all builds; all-time 10/18 = 56%
  (was 5/7 = 71%). No build trigger;
  A-STATE holds. Watch: 8209 double-
  alt (both seeds, one cell).
- DROP FLAVORS: dead-like MID dc1/1
  (9) vs sym dc2/2 (7034, 8188
  recurs); S always R/R sav0.
  Stable across batches.
- dcM-3: 2 fresh (8187 s59/str 7|27,
  7064 s60/dkey 9|42; both below
  maj) + 7054 recur. Fire-in-dead:
  recur-only (7054), 0 fresh.
- RATIO BAND: fresh [.116,.386];
  max 17/44 @7017/7045/7073 BREAKS
  Q58 .364. Pooled [.116,.386]. MID
  levels seen: 0,44,51,52,86,93,94.
- UNIFORMITY 729/768 = 94.9% (39
  deviant reads; 8172 S-clean is
  the lone tier-local). DCONLY 0.
- PLATEAU 12/12 incl dc (MSUB dc ==
  MID dc on all classes). TAGSWAP
  2/2 AGREE. DUPES 4/4 AGREE.

## Verdicts
| candidate | verdict | counts |
| Q58-ADOPT | ADOPTED | wholesale; all majors+deviants recur |
| FORGE-REPRO-59 | CONFIRM | B0 14/14 + majors across 9 batches |
| A-IDENT-59 | CONFIRM | a0 4/4; shared combos exact |
| COVER-59 | CONFIRM | 812 probes / 1624 encodes, 64 cells |
| DC-IDENT-RECUR-59 | CONFIRM | 4/4 cells, >=3 touches each |
| FIRE-ZONE-RECUR-59 | CONFIRM | all Q58 runs recur + extend |
| LOW3-PRED-59 | OPEN carried | 0 fresh instances; untested |
| DC-IDENT-5TH | NULL | 0 fresh in 384 combos |
| ALT-DROP-59 | REFUTE | fresh alt 5/11; all-time 56% |
| TAGSWAP-59 | CONFIRM | 2/2 AGREE; no label channel |
| S-SAW-MAP-59 | CONFIRM | 3 runs step-1 mapped |
| S-SAW-RESET-59 | CONFIRM | reset==MID-step 3/3 + 18/18 pred |
| FIRE-EDGE-RES1-59 | CONFIRM | 8/8 edges sharp at res-1 |
| EXOTIC-RATE-59 | CONFIRM | fresh 13/384 = 3.4% |
| DC-EXOTIC-RECUR-59 | CONFIRM | 2 fresh + 1 recur, 3 batches |
| DEAD-DROP-RECUR-59 | CONFIRM | 11 fresh + 4 recur, 6 batches |
| FIRE-IN-DEAD-59 | PARTIAL | recur-only (7054); 0 fresh |
| RATIO-BAND-59 | REFUTE upper | fresh max .386; pooled [.116,.386] |
| UNIFORM-59 | CONFIRM | 729/768 = 94.9%, 39 dev reads |
| PLATEAU-59 | CONFIRM | 12/12 MSUB==MID (sav+tags+dc) |
| DUPES-59 | CONFIRM | 4/4 + tagswap 2/2 AGREE |
| TRIG-59 | CONFIRM A-STATE | devs span s59/s60 x 3 builds |
| DCONLY-59 | NULL re-conf | 0 sav-clean diffs, 768+ reads |
| S6S7-GAPMAP-59 | CONFIRM | map delivered; U34-scale next-law |
| FIRE-RUNLEN-59 | CONFIRM emerg | 3/3 runs = 13 cells; 3rd prospective |

- Gate reading: S-SAW-RESET-LAW +
  FIRE-RUNLEN-13 are now the G8-H3
  structural core (ramps, resets,
  13-cell runs, sharp edges — all
  prospective-tested). DC-IDENT
  stays a real ~0.5% minority with
  NO predicate (LOW3-GATE still
  needs 1 fresh instance). Alt bias
  was small-n noise. Exotic rate
  stable ~1/30 on fresh basis.

## Gaps -> coordinator
- LOW3=4 prediction STILL untested
  (0 fresh DC-IDENT in 384 combos).
  Needs new-d hunt with fresh seeds.
- RUNLEN-13 needs 4th run: map
  8140-8160 (predict 8152-run start
  ~end-12) + 7005-7025 (7010-run
  bounds). Edge-spacing law (what
  sets dead/live positions?) is the
  NEXT open law after runlen.
- 8209 double-alt: cell-level drop
  clustering (n=1 cell). Watch.
- 7017/8157/8209 dead-side edges
  adopt Q58 even-d values (Q59 mapped
  live-side only). 1-probe closes.
- No commits. Q59 own counts: 812
  probes / 1624 encodes (B0 28; B1
  216; B2 192; B3 192; B4 168; B5
  72; B6 48; B8a 216; B8b 216; B9
  216; B7 48; B10 8; B11 4).
  0 ENCFAIL. 6/6 agree checks.

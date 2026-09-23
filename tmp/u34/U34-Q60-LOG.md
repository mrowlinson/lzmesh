# U34-Q60-LOG — G8-H3 LEG-8: RUNLEN-4TH + EDGE-SPACING + LOW3-HUNT
## (Q59 follow-up: adopt Q59 + re-probe Q59 OPEN/PARTIAL/NULL + next open law)

## Inputs (READ-ALLOW only)
- Q59 log: READ. Verdicts ADOPTED
  WHOLESALE (S-SAW-RESET-LAW +
  FIRE-RUNLEN-13 structural core,
  4 DC-IDENT cells recur >=3
  touches, alt-bias REFUTED,
  ratio band [.116,.386],
  exotic rate ~3.4% fresh).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59.
- SPECFINAL-v12 S6 (857-936) + S7
  (977-996, S7.4 tail): READ via
  offset windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q59 CONFIRMs)
- S-SAW-RESET-LAW: run-start S=12
  +1/d; MID-level step => S resets
  to 10 +1/d; boundary-at-offset-5
  3/3; run cap S=17.
- FIRE-RUNLEN-13: 3/3 runs = 13
  cells (5+8 split); 3rd run
  prospective 18/18 HIT.
- FIRE-EDGE-RES1: sharp res-1 edges.
- DC-IDENT real ~0.5%/combo, NO
  predicate yet (LOW3=4 untested).
- ALT-DROP REFUTED (all-time 56%).
- PLATEAU MSUB==MID (sav+tags+dc).
- A-STATE (no seed/build trigger).
- DCONLY NULL (0 sav-clean diffs).

## Candidates (Q60 scope)
- Q59-ADOPT: adopt Q59 verdicts
  wholesale.
- FORGE-REPRO-60: forge reproduces
  Q59 majorities + a0 lens.
- A-IDENT-60: shared combos match.
- COVER-60: >=400 encodes sweep.
- LOW3-PRED-60: OPEN re-probe — next
  fresh DC-IDENT has low3=4.
- DC-IDENT-5TH-60: NULL re-probe —
  fresh DC-IDENT in new sweep.
- FIRE-IN-DEAD-60: PARTIAL re-probe —
  fresh live-sig in dead cells.
- DCONLY-60: NULL re-probe —
  sav-clean dc/tag diffs exist?
- RUNLEN-4TH-60: NEXT LAW (a): 4th
  13-cell run (8140-60 + 7005-25
  map; predict starts ~end-12).
- EDGE-SPACE-60: NEXT LAW (b):
  edge-spacing law — what sets
  dead/live positions?
- SAW-RECUR-60: S-SAW ramps recur
  on new runs (reset==MID-step).
- EDGE-RES1-60: new edges sharp
  res-1 + close Q59 dead-side
  adopts (7018/8158/8208).
- ALT-WATCH-60: 8209 double-alt
  clustering watch.
- RATIO-BAND-60: pooled band check
  vs Q59 [.116,.386].
- UNIFORM-60: within (cell,tier)
  sav constant except deviants.
- PLATEAU-60: MSUB==MID re-confirm.
- DUPES-60: determinism re-confirm.
- TRIG-60: seed/build trigger
  re-test (fresh s61/s62).
- S6S7-GAPMAP-60: S6/S7 gaps re-map;
  next-law scale justification.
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
- NEXT-LAW READING (same as Q59):
  no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = edge-spacing
  (what sets dead/live positions?)
  + runlen-4th confirmation + LOW3
  gate resolution. Spec gap living
  at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q59: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s60 (Q59-overlap) + s61/s62
  (fresh; LOW3 hunt needs new A).
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side;
  dc from parse_comp footer.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 OVL: 8 probes / 16 encodes.
  FORGE BYTE-EXACT 8/8: 7040
  s58/str S sav12 C/R dc2 + MID
  sav77 C/C dc2/1; 7044 s59/dkey
  S13/MID63; 8156 s58/str S17/
  MID53; 8172 s59/str S sav0 R/R
  + MID sav2 dc1/1. a0 4/4 match
  (662fbf84/1a0925aa/b281b874/
  d51a4ce4). 0 ENCFAIL.
  (forge: A=sha256(tag+":c"+i)
  stream; tag="build:seed:d".)
- B1 EDGE-CLOSE (7018/8158/8208/
  8209, s60/s61): 48 probes / 96
  encodes. 0 ENCFAIL. 7018 DEAD
  clean 6/6 (edge 7017|18 sharp);
  8158 DEAD clean 6/6 (8157|58
  sharp); 8208 5/6 DEAD + FRESH
  fire-in-dead 8208 str/s61 (S12
  dc3, MID59 dc3/2); 8209 LIVE
  maj S12/MID94 + s60/alt DROP
  RECUR + FRESH DC-IDENT 8209
  alt/s61 (S13 vs 12, MID95 vs
  94, tags+dc identical; +1/+1
  like 8156). 8209 low3=1 (vs
  LOW3=4 watch). Alt @8209: 3/3
  deviant (s59 drop, s60 drop,
  s61 DC-IDENT).
- B2 RUN-A (8140-8149 step1,
  s60/s61): 120 probes / 240
  encodes. 0 ENCFAIL. 8140-8144
  DEAD clean 6/6; 8145 LIVE S12/
  MID59 RUN START (+2 drops);
  8146 S13/MID59 + drop + dcM-3
  str/s61 (S10 vs 13, MID69 vs
  59); 8147 S14 + 8148 S15 clean;
  8149 S16/MID59 + FRESH
  DC-IDENT 8149 dkey/s61 (S12 vs
  16, MID57 vs 59, tags+dc
  identical). 8149 low3=5 (2nd
  anti-LOW3 vote). PREDICT from
  SAW+RUNLEN: reset at 8150
  (S10/new MID), run 8145-8157
  (13), DEAD 8158 (already
  confirmed B1); 8156 16|52 +
  8157 17|52 (Q59) fit S10@8150.
  B3 tests 8150-8155.
- B3 RUN-B (8150-8157+8159-8160,
  s60/s61): 120 probes / 240
  encodes. 0 ENCFAIL. PREDICTION
  HIT EXACT: 8150 S10/MID52 RESET
  (59->52, boundary-at-offset-5
  4th instance); 8151-8155
  S11-15/MID52; 8156 16|52 +
  8157 17|52 recur (Q59); 8159 +
  8160 DEAD clean. Run 8145-8157
  = 13 cells (5+8). RUNLEN-13
  4th instance CONFIRMED.
  Edges 8144|45 + 8157|58 sharp
  res-1. Fresh dcM-3: 8153
  dkey/s60 (S10 vs 13, MID57 vs
  52). 0 fresh DC-IDENT here.
- B4 RUN-C (7005-7014 step1,
  s60/s61): 120 probes / 240
  encodes. 0 ENCFAIL. 7005 S12/
  MID51 (+drop) RUN START?;
  7006-7009 S13-16/MID51; 7010
  S10/MID44 RESET (51->44,
  boundary-at-offset-5 5th
  instance); 7011-7014 S11-14/
  MID44. PREDICT: 7004 DEAD (run
  start edge), 7015-7017 S15-17/
  MID44 (7017 17|44 Q59 fits),
  run 7005-7017 = 13 (5th
  RUNLEN). 2 FRESH DC-IDENT:
  7008 dkey/s61 (S10 vs 15,
  MID7 vs 51, low3=0) + 7013
  alt/s60 (S14 vs 13, MID45 vs
  44 +1/+1, low3=5). LOW3=4 now
  0/4 fresh (1,5,0,5). Drops:
  7005 alt/s60 + 7006 str/s61
  (sym dc2/2).
- B5 RUN-D (7004+7015-7025,
  s60/s61): 144 probes / 288
  encodes. 0 ENCFAIL. 7004 DEAD
  (edge 7004|05 sharp); 7015
  S15/MID44 + DC-IDENT alt/s60
  (+1/+1, low3=7, 5th fresh) +
  dcM-3 str/s60; 7016 S16/MID44
  + dcM-4 FIRST alt/s60 (S5 dc4,
  MID21 dc4/3); 7017 17|44 clean
  (Q59 fit); 7018 DEAD (12/12
  agree vs B1 = free dupes);
  7019-7025 DEAD except: DCONLY
  FIRST 7019 dkey/s61 (MID sav0
  C/C 2/2 vs 1/1) + 7024 alt/s61
  (same flavor); FIRE fresh
  7021 alt/s61 (S12/MID51 =
  run-start signature). Run
  7005-7017 = 13 (5+8) 5th
  RUNLEN. Edge 7017|18 sharp.
- B6 POSTHOC: 23 probes / 46
  encodes. MSUB PLATEAU 15/15
  (sav+tags+dc == MID on all
  fresh classes: DC-IDENT x5,
  dcM-4, DCONLY x2, fire x2,
  dcM-3 x3, drop, maj control).
  DUPES 8/8 AGREE (2nd touch:
  8209 DC-IDENT, 7019 DCONLY,
  7016 dc4, 7008 DC-IDENT).
  ORDER-SWAP 2/2 AGREE (byte-
  identical across call order;
  nearest honest analog of
  Q59 tagswap, whose exact
  procedure the Q59 log does
  not specify).
- B7 S62-3RD (key cells x s62):
  54 probes / 108 encodes. 0
  ENCFAIL. 3rd-batch touches
  AGREE: 8145 S12/MID59, 8150
  S10/MID52, 8157 S17/MID52,
  7005 S12/MID51, 7010 S10/
  MID44 (all 3/3). 6th FRESH
  DC-IDENT: 7017 dkey/s62 (S9
  vs 17, MID40 vs 44, low3=1;
  LOW3 now 0/6). 3rd FRESH
  fire-in-dead: 7024 dkey/s62
  (S12/MID57). 7019 + 7021 s62
  dead-clean (DCONLY/fire stay
  minority).
- B8 PERIOD-TEST (7088-90 /
  8240-42 / 8213-15, s60/s61)
  + 3rd touches: 114 probes /
  228 encodes. 0 ENCFAIL.
  PITCH-28 HIT: 7088 DEAD maj
  (+fire str/s61), 7089 LIVE
  S12/MID51 (+2 drops), 7090
  S13/MID51 — 7th run start @
  7061+28 EXACT. PITCH-32 MISS
  BY 1: 8240 + 8241 DEAD clean,
  8242 LIVE S12/MID94 — 8th
  start @ 8209+33 (gaps 32,32,
  33). SAW-6TH: 8213 S16/MID94
  + 8214 S10/MID87 RESET +
  8215 S11/MID87, all 3 exact
  (8209+5 boundary). 3rd-touch
  6/6 AGREE: 7024 + 7019
  DCONLY, 7016 dc4 (all exact).
- TOTALS: 651 probes / 1502
  encodes (+10 order-control
  encodes), 50 fresh cells, 0
  ENCFAIL. Quota MET 3.75x.

## Findings
- FORGE BYTE-EXACT: B0 8/8 +
  a0 4/4 + all Q59 majors recur
  (8156 16|52, 8157 17|52, 7017
  17|44, 8209 12|94, 8209 s60/
  alt drop RECUR).
- DC-IDENT FRESH x6 (5th-10th
  all-time): 8209 alt/s61 (+1/
  +1, low3=1), 8149 dkey/s61
  (low3=5), 7008 dkey/s61
  (low3=0), 7013 alt/s60 (+1/+1,
  low3=5), 7015 alt/s60 (+1/+1,
  low3=7), 7017 dkey/s62
  (low3=1). low3 fresh {1,5,0,
  5,7,1}, all-time 3/10 = 30%
  @4. LOW3-GATE DEAD (0/6).
  Rate ~6/339 = 1.8%/combo
  (narrow basis consistent w/
  Q59; combined U34 6/723).
- RUNLEN 4TH + 5TH: 8145-8157
  (5+8, MID59/52) + 7005-7017
  (5+8, MID51/44), both fully
  mapped + 3rd-batch s62 agree
  + prospective sub-predictions
  exact. 5/5 runs = 13.
- SAW RESET 4TH/5TH/6TH: 8150
  (59->52), 7010 (51->44),
  8214 (94->87); boundary-at-
  offset-5 6/6 all-time. B8
  3/3 exact on 6th.
- EDGE-PITCH: 7k starts 7005,
  7033, 7061, 7089 = pitch 28
  x3 EXACT (all =5 mod 28;
  prospective HIT) + shared
  MID51/44 pair all 4 runs.
  8k starts 8145, 8177, 8209,
  8242 = gaps 32,32,33 (pros-
  pective MISS by 1). Pitch-28
  LAW; pitch-32 OPEN (drift?).
- EDGES res-1: 7 new sharp
  (7004|05, 7017|18, 8144|45,
  8157|58, 8208|09maj, 7088|89,
  8241|42) + 3 Q59 dead-side
  adopts CLOSED (7018/8158 DEAD
  clean; 8208 DEAD maj + fire).
- DCONLY EXISTS (NULL dead):
  7019 dkey/s61 + 7024 alt/s61,
  both MID sav0 C/C 2/2 vs dead
  1/1, S-clean tier-local;
  touches B5+B6+B8 agree.
  Rate ~2/339 soft.
- dcM-4 FIRST: 7016 alt/s60
  (S5 dc4, MID21 dc4/3); B5+B6+
  B8 agree. New class (n=1).
- FIRE FRESH x4: 8208 str/s61
  (dcM-3), 7021 alt/s61 (S12/
  MID51 run-start sig), 7024
  dkey/s62 (S12/MID57), 7088
  str/s61 (dcM-3); 4 batches.
  PARTIAL->CONFIRM. 3/4 carry
  S12.
- dcM-3 fresh x3 live (8146,
  8153, 7015) + 2 fire-flavor.
  Drops fresh x7 (alt 3, dkey
  1, str 3; s60+s61). All-time
  alt 13/25 = 52% (dead bias).
  8209 alt 3/3 deviant, mixed
  flavor (drop,drop,DC-IDENT).
- RATIO: fresh max .364 (7016
  16/44, within band); fresh
  min .115 (8214 10/87, nicks
  Q59 .116 by .001). Pooled
  [.115,.386]. New MID levels
  59, 87, 94.
- UNIFORMITY 674/720 = 93.6%
  (46 deviant reads; tier-local
  x2: 7019 + 7024 S-clean).
- PLATEAU 15/15 incl dc on ALL
  fresh classes. DUPES 8/8 +
  12/12 free (7018 B1vB5) +
  6/6 3rd-touch + ORDER 2/2.
- TRIG: deviants span 3 builds
  x 3 seeds. A-STATE holds.
- MID-LADDER watch: 8k runs
  MID93/86 -> 94/87 (+1/+1);
  7k runs all MID51/44. 2nd-
  half MID rule OPEN.

## Verdicts
| candidate | verdict | counts |
| Q59-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-60 | CONFIRM | B0 8/8 + a0 4/4 |
| A-IDENT-60 | CONFIRM | s60 shared combos recur |
| COVER-60 | CONFIRM | 651 probes / 1502 enc, 50 cells |
| LOW3-PRED-60 | REFUTE | 0/6 fresh (1,5,0,5,7,1) |
| DC-IDENT-5TH-60 | CONFIRM | 6 fresh (5th-10th), 6 batches |
| FIRE-IN-DEAD-60 | CONFIRM | 4 fresh, 4 batches |
| DCONLY-60 | CONFIRM-exists | n=2, 3 batches agree |
| DCM4-60 emerg | CONFIRM-exists | n=1, 3 batches agree |
| RUNLEN-4TH-60 | CONFIRM | 8145-57 mapped, 3rd-batch ok |
| RUNLEN-5TH-60 emerg | CONFIRM | 7005-17 mapped, 3rd-batch ok |
| SAW-RECUR-60 | CONFIRM | resets 4/5/6, off-5 6/6 |
| EDGE-RES1-60 | CONFIRM | 7 new sharp + 3 closes |
| EDGE-PITCH-28 emerg | CONFIRM | 4 starts, 3x28, prosp HIT |
| EDGE-SPACE-60 | PARTIAL | 28-band law; 32-band OPEN |
| EDGE-PITCH-32 emerg | OPEN | gaps 32,32,33; miss by 1 |
| ALT-WATCH-60 | CONFIRM-no-bias | all-time 52%; 8209 clust OPEN |
| RATIO-BAND-60 | CONFIRM-update | pooled [.115,.386] |
| UNIFORM-60 | CONFIRM | 674/720 = 93.6% |
| PLATEAU-60 | CONFIRM | 15/15 incl dc |
| DUPES-60 | CONFIRM | 8/8+12/12+6/6+2/2 |
| TRIG-60 | CONFIRM A-STATE | 3 builds x 3 seeds |
| S6S7-GAPMAP-60 | CONFIRM | map re-delivered, same reading |
| RUNLEN-6/7/8-OPEN emerg | OPEN | endcaps 8221/7101/8254 unprobed |

- Gate reading: LOW3-GATE is
  DEAD (0/6 fresh, all-time
  30%). DC-IDENT is a real
  ~1-2% minority with NO
  positional predicate — the
  predicate hunt moves to
  A-content. DCONLY + dcM-4
  are real (existence locked,
  rates soft). Pitch-28 is a
  LAW (4/4 starts); pitch-32
  drifts (33 on 4th gap) —
  edge-spacing is BAND-LOCAL,
  not global. 5/5 runs = 13,
  6/6 resets at offset-5.

## Gaps -> coordinator
- PITCH-32 resolution is THE
  next law: map 8209-run endcap
  (predict 8216-21 S12-17/MID87,
  8222 DEAD) + gap 8223-8241 +
  8242-run (predict reset 8247,
  endcap 8254, dead 8255) +
  7089-run (predict reset 7094,
  endcap 7101, dead 7102). 5th
  8k start tests 32-vs-33.
- MID-LADDER: 2nd-half MID rule
  (93/86->94/87; 7k fixed 51/
  44). Needs 8242-run 2nd half.
- DCONLY/dc4 rates: sweep more
  dead cells w/ fresh seeds
  (7019-7025 s62 gave 0 more;
  n=2/1 stay soft).
- 8209 alt s62 unprobed (cell-
  clustering test: 3/3 deviant
  so far, mixed flavor).
- A-content predicate for
  DC-IDENT (positional gates
  exhausted: low3 dead).
- No commits. Q60 own counts:
  651 probes / 1502 encodes
  (B0 16; B1 96; B2 240; B3
  240; B4 240; B5 288; B6 46;
  B7 108; B8 228; +10 order-
  control encodes). 0 ENCFAIL.
  28/28 agree checks (8 dupe +
  12 free + 6 3rd-touch + 2
  order).

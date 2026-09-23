# U34-Q61-LOG — G8-H3 LEG-9: PITCH-32 RESOLUTION + MID-LADDER
## (Q60 follow-up: adopt Q60 + re-probe Q60 OPEN/PARTIAL + next open law)

## Inputs (READ-ALLOW only)
- Q60 log: READ. Verdicts ADOPTED
  WHOLESALE (5/5 RUNLEN-13, SAW
  resets 4/5/6 + off-5 6/6,
  PITCH-28 LAW, LOW3-GATE DEAD,
  DCONLY-exists, dcM-4-exists,
  FIRE-CONFIRM, band [.115,.386]).
- oq.py: READ (encode + parse_comp
  only, alg 0xE05). NOTE: file as
  read exposes NO --batch flag (92
  lines, smoke-only main); batches
  run as inline heredoc drivers
  importing oq (no new files; honors
  WRITE-ALLOW). Same as Q59/Q60.
- SPECFINAL-v12 S6 (857-936) + S7
  (977-996, S7.4 tail): READ via
  offset windows ONLY. No lines 1-500.
- Nothing else read. No commits.

## Adopted basis (Q60 CONFIRMs)
- RUNLEN-13 5/5 (5+8 split all):
  8145-57 MID59/52; 7005-17
  MID51/44; +3 earlier Q59 runs.
- S-SAW-RESET-LAW: run-start S=12
  +1/d; MID-step => S resets to
  10 +1/d; boundary-at-offset-5
  6/6; run cap S=17.
- PITCH-28 LAW: 7k starts 7005,
  7033, 7061, 7089 (=5 mod 28),
  shared MID51/44 pair.
- 8k starts 8145, 8177, 8209,
  8242 = gaps 32,32,33 (PITCH-32
  OPEN, drift by 1).
- LOW3-GATE DEAD (0/6 fresh).
- DCONLY-exists (n=2) + dcM-4-
  exists (n=1); FIRE-CONFIRM.
- ALT no-bias (52%); 8209 alt
  3/3 deviant mixed-flavor.
- PLATEAU MSUB==MID; A-STATE;
  band [.115,.386].

## Candidates (Q61 scope)
- Q60-ADOPT: adopt Q60 verdicts
  wholesale.
- FORGE-REPRO-61: forge reproduces
  Q60 majorities + a0 lens.
- A-IDENT-61: s62 shared combos
  match Q60 B7 exactly.
- COVER-61: >=400 encodes sweep.
- P32-ENDCAP-61: OPEN re-probe (a):
  8209-run endcap 8216-21 S12-17/
  MID87, 8222 DEAD (RUNLEN-6th
  half).
- P32-GAP-61: OPEN re-probe (b):
  gap 8223-8241 dead? + 5th 8k
  start hunt 8272-76 (32->8274
  vs 33->8275).
- RUNLEN-6TH-61: OPEN re-probe:
  8242-run full map (reset 8247?,
  endcap 8254, dead 8255).
- RUNLEN-7TH-61: OPEN re-probe:
  7089-run map (reset 7094?,
  endcap 7101, dead 7102).
- EDGE-SPACE-61: PARTIAL re-probe:
  band-local pitch law (28-band
  vs 32/33-band rule?).
- MID-LADDER-61: NEXT LAW (a):
  2nd-half MID rule (8242-run
  2nd half + 7089-run 2nd half;
  8k +1/+1 vs 7k fixed?).
- SAW-RECUR-61: resets recur
  (8247?/7094?; off-5 7/8/9th).
- EDGE-RES1-61: new edges sharp
  res-1.
- CLUST-8209-61: 8209 alt s63/
  s64 (4/3 deviant so far? test).
- DCRATE-61: DCONLY/dc4 rate
  sweep (dead x fresh seeds).
- RATIO-BAND-61: pooled band vs
  Q60 [.115,.386].
- UNIFORM-61: within (cell,tier)
  sav constant except deviants.
- PLATEAU-61: MSUB==MID re-confirm.
- DUPES-61: determinism re-confirm.
- TRIG-61: seed/build trigger
  re-test (fresh s63/s64).
- S6S7-GAPMAP-61: S6/S7 gaps re-map.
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
- NEXT-LAW READING (same as Q59/
  Q60): no S6/S7 gap probale at U34
  encode-only ~8KB scale. NEXT open
  law at U34 scale = PITCH-32
  resolution (endcaps + 5th start)
  + MID-LADDER (2nd-half MID rule).
  Spec gap living at our scale.

## Method (0xE05, DC-IDENT := sav-deviant with tags+dc identical to tier majority)
- Forge re-derived from Q60: M =
  A+B+tail, C = A+Bc+tail, B =
  A[:16], Bc = B^0x5A; A len d;
  tails S ABx16 (32B), MSUB ABx64
  (128B), MID ABx256 (512B); tag
  "build:seed:d"; A = sha256(tag ||
  ":c"+decimal) stream.
- Builds [dkey,alt,str]; seeds
  s62 (Q60-overlap) + s63/s64
  (fresh).
- sav = len(C_enc)-len(M_enc); tags
  C/R = COMP(0x01)/RAW per side
  (M-side first); dc from parse_comp
  footer per COMP side.
- Operational defs (Q61): DEAD =
  maj sav0 both tiers; LIVE = maj
  sav>=9; drop = sav<=2 on LIVE
  cell; fire = sav>=9 on DEAD cell.
- Hunter grade: CONFIRM needs >=3
  independent probe batches.
- (batches/flushes appended below)

## Batches (quota >=400 encodes)
- B0 OVL (Q60-B7 9 cells x s62):
  54 probes / 108 encodes. 0
  ENCFAIL. FORGE BYTE-EXACT: 8145
  S12/MID59, 8150 S10/MID52, 8157
  S17/MID52, 7005 S12/MID51, 7010
  S10/MID44 all 3/3; 7017 dkey
  DC-IDENT RECUR (S9 vs 17, MID40
  vs 44, tags+dc identical); 7024
  dkey fire RECUR (S12/MID57);
  7019 + 7021 s62 dead-clean.
  Live sig S C/R dc2/- + MID C/C
  dc2/1; dead sig S sav0 R/R +
  MID sav0 C/C dc1/1. a0 4/4
  (zero-cost tag check).
- B1 ENDCAP-8209 (8216-8222,
  s62/s63): 84 probes / 168
  encodes. 0 ENCFAIL. PREDICTION
  HIT EXACT 7/7: 8216-21 S12-17/
  MID87 all 6/6 clean; 8222 DEAD
  clean 6/6. 8209-run = 8209-21
  = 13 (5+8, MID94/87) RUNLEN-6TH.
  Edge 8221|22 sharp res-1.
- B2a RUN8242-A (8242-8248,
  s62/s63): 84 probes / 168
  encodes. 0 ENCFAIL. 8242 SPLIT
  3/3 dead/live (S12/MID94 live
  sig) — MARGINAL cell, edge
  position is A-content dependent
  (dead {dkey,alt}/s62 + str/s63;
  live str/s62 + {dkey,alt}/s63;
  anti-correlated by seed). 8243
  S13/MID94 5/6 + drop; 8244
  S14/MID94 5/6 + drop; 8245-46
  S15-16/MID94 clean; 8247 S10/
  MID87 RESET HIT (94->87, off-5
  7th); 8248 S11/MID87.
- B2b RUN8242-B (8249-8255,
  s62/s63): 84 probes / 168
  encodes. 0 ENCFAIL. 8249-54
  S12-17/MID87 (8253 5/6 + drop
  alt/s62 w/ MID dc2/2); 8254
  S17 clean; 8255 DEAD clean 6/6.
  8242-run = 8242-54 = 13 (5+8,
  MID94/87) RUNLEN-7TH. Edge
  8254|55 sharp. MID-LADDER: 8242-
  run REPEATS 8209-run 94/87 pair
  (+1/+1 ladder STALLS).
- B3a RUN7089-A (7091-7096,
  s62/s63): 72 probes / 144
  encodes. 0 ENCFAIL. 7091 S14/
  MID51 5/6 + DC-IDENT dkey/s63
  (S8 vs 14, MID57 vs 51); 7092
  clean; 7093 S16/MID51 4/6 + 2
  dcM-3 (dkey/s62 S11/MID52,
  str/s63 S12/MID69, dc3/2);
  7094 S10/MID44 RESET HIT (51->
  44, off-5 8th); 7095 clean;
  7096 S12/MID44 5/6 + DC-IDENT
  str/s62 (S9 vs 12, MID19 vs 44).
- B3b RUN7089-B (7097-7102,
  s62/s63): 72 probes / 144
  encodes. 0 ENCFAIL. 7097 S13/
  MID44 5/6 + DC-IDENT dkey/s62
  (S12 vs 13, MID36 vs 44);
  7098-7101 S14-17/MID44 clean;
  7102 DEAD clean 6/6. 7089-run =
  7089-7101 = 13 (5+8, MID51/44)
  RUNLEN-8TH. Edge 7101|02 sharp.
  MID-LADDER: 7k pair fixed 51/44
  all 4 runs CONFIRM.
- B4a GAP (8223/24+8232/33+
  8240/41, s62/s63): 72 probes /
  144 encodes. 0 ENCFAIL. ALL
  DEAD clean 6/6 (sparse 6/19;
  post-endcap + mid-gap + pre-
  start). 8240/41 2nd-batch
  agree w/ Q60.
- B4b HUNT5 (8271-8276, s62/
  s63): 72 probes / 144 encodes.
  0 ENCFAIL. 5th 8k start = 8275
  = 8242+33 (gaps 32,32,33,33).
  8271 DEAD 5/6 + fire alt/s63
  (S10/MID34); 8272-73 DEAD
  clean; 8274 DEAD 5/6 + fire
  dkey/s63 (S9/MID18 dc3/2);
  8275 LIVE S12/MID94 4/6 + 2
  drops (MARGINAL start recurs);
  8276 S13/MID94 5/6 + mixed
  dkey/s63 (S8 C/C tag-flip,
  MID8 DC-IDENT).
- B5 MARGCLUST (8242 x s60/s61/
  s64 + 8209 x s62/s64 + 8243/44
  x s64): 42 probes / 84 encodes.
  0 ENCFAIL. 8242 5-seed vote:
  s60 3/3 live, s61 3/3 live, s62
  1/3, s63 2/3, s64 2/3 = 11/15
  live (maj-LIVE, content-marginal;
  no seed/build gate). 8209 alt:
  s62 CLEAN + s64 CLEAN (streak
  broken, 3/5 deviant = still
  elevated vs ~6% base); s64 drops
  dkey (full dead) + str (MID
  dc2/2). 8243/44 s64 3/3 clean.
- B6a 3RD (8221/22+8247+8254/55+
  7094+7101/02 x s64): 48 probes /
  96 encodes. 0 ENCFAIL. 7/8 cells
  3/3 exact; 8221 2/3 + drop alt/
  s64 (S dead, MID sav0 dc2/2).
  46/48 reads agree.
- B6b DCRATE (7019-7025 x s64):
  42 probes / 84 encodes. 0
  ENCFAIL. All dead-clean except
  FRESH DCONLY #3: 7022 str/s64
  (MID sav0 C/C 2/2 vs 1/1,
  S-clean tier-local).
- B7 POSTHOC: 42 probes / 84
  encodes. PLATEAU 15/15 (MSUB==
  MID sav+tags+dc on ALL fresh
  classes: DC-IDENT x3, dcM-3 x2,
  fire x2, mixed, DCONLY, drops,
  live/dead controls). DUPES 8/8
  AGREE (2nd touch: 7091 DC-IDENT,
  7022 DCONLY, 8276 mixed, 8242
  alt/s64). ORDER-SWAP 1/1 AGREE.
- TOTALS: 768 probes / 1536
  encodes, 43 fresh cells, 0
  ENCFAIL. Quota MET 3.84x.

## Findings
- FORGE BYTE-EXACT: B0 54/54 +
  a0 4/4 + Q60 majors recur (incl
  7017 DC-IDENT + 7024 fire).
- RUNLEN 6/7/8TH: 8209-21 (5+8,
  MID94/87) + 8242-54 (5+8,
  MID94/87) + 7089-7101 (5+8,
  MID51/44), all fully mapped +
  s64 3rd-batch agree. 8/8 runs
  = 13.
- SAW RESET 7TH/8TH: 8247 (94->
  87) + 7094 (51->44); boundary-
  at-offset-5 8/8 all-time.
- PITCH-32 REFUTED-as-fixed: 5th
  8k start = 8275 = 8242+33
  (gaps 32,32,33,33). 8k pitch
  drifts 32->33; 7k pitch-28
  stands (4/4 + 7089-run mapped).
- EDGE-MARG (emerg): run-start
  cells are content-marginal:
  8242 11/15 live over 5 seeds
  (s60+s61 3/3 live; s62 1/3,
  s63 2/3, s64 2/3; no seed or
  build gate) + 8275 4/6 live.
  Edge position is per-combo
  A-content dependent. Explains
  pitch drift: nominal starts
  sit on a live/dead boundary.
- MID-LADDER: 7k pair fixed 51/44
  all 4 runs; 8k 94/87 repeats x3
  (8209, 8242, 8275-first-half;
  +1/+1 ladder STALLS). 8145-run
  59/52 = separate sub-band (why
  OPEN).
- DC-IDENT FRESH x3 (11th-13th):
  7091 dkey/s63 (S8/MID57), 7096
  str/s62 (S9/MID19), 7097 dkey/
  s62 (S12/MID36). +1 mixed 8276
  dkey/s63 (S8 C/C tag-flip,
  MID8 DC-IDENT). Rate ~4/372 =
  1.1%/combo (consistent ~1-2%).
- FIRE FRESH x2: 8271 alt/s63
  (S10/MID34) + 8274 dkey/s63
  (S9/MID18 dc3/2). 6 batches
  all-time span.
- DROPS fresh x12 (builds 3 x
  seeds 3; alt 5/12). All-time
  alt bias watch continues.
- DCONLY #3: 7022 str/s64 (2
  touches: B6b+B7). n=3, rate
  still soft. dcM-4: 0 fresh
  (n=1 stays).
- dcM-3 fresh x3 (7093 x2 +
  8274 fire-flavor).
- EDGES res-1: 3 new sharp
  (8221|22, 8254|55, 7101|02) +
  2 majority-sharp marginal
  (8241|42, 8274|75).
- 8209 alt: s62+s64 CLEAN (streak
  broken; 3/5 deviant = elevated
  vs ~6% base, not deterministic).
- RATIO: majority-read extremes
  re-touch band edges exactly
  (17/44=.386, 10/87=.115).
  Pooled majors hold [.115,.386].
  Deviant excursion: 8276 S8/MID8
  = 1.0 (band is majority-only).
- UNIFORMITY 723/768 = 94.1%
  (45 deviant reads). PLATEAU
  15/15. DUPES 8/8 + 46/48 3rd-
  touch + ORDER 1/1.
- TRIG: deviants span 3 builds x
  4 seeds. A-STATE holds.

## Verdicts
| candidate | verdict | counts |
| Q60-ADOPT | ADOPTED | wholesale; all majors recur |
| FORGE-REPRO-61 | CONFIRM | B0 54/54 + a0 4/4 |
| A-IDENT-61 | CONFIRM | s62 shared recur incl deviants |
| COVER-61 | CONFIRM | 768 probes / 1536 enc, 43 cells |
| P32-ENDCAP-61 | CONFIRM | 7/7 exact + s64 3rd touch |
| P32-GAP-61 | CONFIRM/REFUTE | gap dead; fixed-32 REFUTED |
| RUNLEN-6TH-61 | CONFIRM | 8209-run 13, 3rd-batch ok |
| RUNLEN-7TH-61 | CONFIRM | 8242-run 13, 3rd-batch ok |
| RUNLEN-8TH-61 emerg | CONFIRM | 7089-run 13, 3rd-batch ok |
| EDGE-MARG-61 emerg | CONFIRM | 8242 5-seed + 8275 2 batches |
| EDGE-SPACE-61 | CONFIRM-band | 28 fixed; 8k 32->33 drift |
| MID-LADDER-61 | CONFIRM | 7k fixed; 8k 94/87 x3 stall |
| SAW-RECUR-61 | CONFIRM | resets 7/8, off-5 8/8 |
| EDGE-RES1-61 | CONFIRM | 3 sharp + 2 maj-sharp |
| CLUST-8209-61 | PARTIAL | streak broken; 3/5 elevated |
| DCRATE-61 | CONFIRM-exists | DCONLY #3, 2 touches |
| RATIO-BAND-61 | CONFIRM-hold | majors [.115,.386] |
| UNIFORM-61 | CONFIRM | 723/768 = 94.1% |
| PLATEAU-61 | CONFIRM | 15/15 incl dc |
| DUPES-61 | CONFIRM | 8/8+46/48+1/1 |
| TRIG-61 | CONFIRM A-STATE | 3 builds x 4 seeds |
| S6S7-GAPMAP-61 | CONFIRM | map re-delivered, same reading |

- Gate reading: PITCH-32 as a
  fixed law is DEAD (gaps
  32,32,33,33) — replaced by
  EDGE-MARG: nominal run starts
  sit on a content-dependent
  live/dead boundary (8242 11/15,
  8275 4/6), so pitch measured
  from majority-starts drifts.
  8/8 runs = 13, 8/8 resets at
  offset-5. MID pairs are
  band-fixed (7k 51/44 x4, 8k
  94/87 x3); the +1/+1 ladder
  was a 2-point transient, now
  STALLED. DC-IDENT stays a real
  ~1-2% minority, no predicate.

## Gaps -> coordinator
- 8275-run map is THE next law
  (RUNLEN-9TH): predict reset
  8280 (S10/MID87?), endcap 8287,
  dead 8288; tests 94/87 x4.
- 6th 8k start hunt: 8275+32/33
  = 8307/8308 (32-vs-33 3rd vote).
- MID-SUBBAND: why 8145-run 59/52
  vs 8177+ 93/86->94/87? Needs
  8177-run re-map (Q59-era, 2-seed).
- Marginal-gate: per-combo A-content
  gate for 8242-class cells (which
  A bytes flip live/dead?).
- DCONLY/dc4 rates still soft
  (n=3/1); 8276 mixed tag-flip
  class n=1 (needs 3rd touch).
- 8209 alt s65+ (cluster 3/5;
  test vs base rate w/ 1-2 more
  seeds).
- No commits. Q61 own counts:
  768 probes / 1536 encodes
  (B0 108; B1 168; B2a 168; B2b
  168; B3a 144; B3b 144; B4a 144;
  B4b 144; B5 84; B6a 96; B6b 84;
  B7 84). 0 ENCFAIL. 55/57 agree
  checks (8 dupe + 46 3rd-touch
  + 1 order; 2 reads = 8221 drop
  minority, expected).


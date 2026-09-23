# E01GATE PREDICTIONS deck — committed BEFORE any probe runs
Status: PREDICTIONS ONLY. No probe has run. No harness built. Measurements fill E01GATE.md later.
Model under test (exclusively from E01SRC.md):
- S0 dispatch: level=selector low byte; 0->L0 litonly, 1->L1 matchloop, 5->L5, 9->L9, else fail enc=0. plain cmp w5, no score.
- TIER-1 per-block (Flush+2176 cmp D vs fo u16, +2180 b.le->RAW): COMP iff D>fo else RAW. binds mid-stream (tails). budget doubles cap 0xf3f0 both paths. recents restored on RAW.
- TIER-2 whole-input (Enc+7824 cmp outpos vs n, +7828 b.ls->keep): keep COMP-stream iff outpos<=n (outpos EXCL ff) else whole-input raw fallback (single raw n+5, then ff). outpos includes ALL block bytes (COMP+RAW).
- Corollary single-block fresh flip <=> fo<=n-10 (tier-1 implied). n22-kept-despite-total>input (22<=22 keep, ff makes 23). tail-13-COMP kept over shorter RAW (never size-compared).
- Pre-check dead (w10=0x2156c always hs). F-neg1 x0 (no cap fail). All dec MOK.

Own corpora (defined here, fresh):
- Z(n): 0x41 'A' x n. (matches E01SRC zeros shape: fo12 small-D, fo16 D16385, flush1 D16385.)
- R(n): deterministic incompressible: xorshift64* seed 0x9E3779B97F4A7C15, emit low byte per step, n bytes.
Selector: 0xE00|level. Decode: same selector (decoder ignores level per KICKOFF; MOK=dec==n && memcmp==0).

Notation: Rk=whole-raw total k; Ck=comp total k; walk [R D=n]=raw block, [C D=n bo b fo f]=comp block; T1 w12=D w10=fo -> hit; T2 w8=outpos w3=n -> hit; L0x1/L1xN=parse-loop hits.

## Group D — level dispatch (16 cells). Corpus Z n=100.
Rule: enc>0 dec=100 MOK for levels {0,1,5,9}; enc=0 for all others. No other input dependence.
| id | level | pred enc | pred walk | pred lldb | pred dec/MOK |
|---|---|---|---|---|---|
| D00 | 0 | 23 | [C D100 bo12 fo12][END] | DISP w5=0, L0 x1, T1(100,12)COMP, T2(22,100)keep | 100/1 |
| D01 | 1 | 23 | [C D100 bo12 fo12][END] | DISP w5=1, L1 x1, T1(100,12)COMP, T2(22,100)keep | 100/1 |
| D02 | 2 | 0 (fail) | — | DISP w5=2 -> fail path, no T1/T2 | N/A (no output) |
| D03 | 3 | 0 | — | DISP w5=3 -> fail, no T1/T2 | N/A |
| D04 | 4 | 0 | — | DISP w5=4 -> fail (cmp>4 falls? E01SRC: level>4 branch; 4 hits cbz?no, cmp#1?no -> fail) | N/A |
| D05 | 5 | >0 COMP (exact TBD, struct only) | [C D100 ..][END] single | DISP w5=5 -> L5, T1 COMP, T2 keep | 100/1 |
| D06 | 6 | 0 | — | DISP w5=6 -> fail | N/A |
| D07 | 7 | 0 | — | DISP w5=7 -> fail | N/A |
| D08 | 8 | 0 | — | DISP w5=8 -> fail | N/A |
| D09 | 9 | >0 COMP (exact TBD) | [C D100 ..][END] single | DISP w5=9 -> L9, T1 COMP, T2 keep | 100/1 |
| D10 | 10 | 0 | — | DISP w5=10 -> fail | N/A |
| D11 | 11 | 0 | — | DISP w5=11 -> fail | N/A |
| D12 | 12 | 0 | — | DISP w5=12 -> fail | N/A |
| D13 | 13 | 0 | — | DISP w5=13 -> fail | N/A |
| D14 | 14 | 0 | — | DISP w5=14 -> fail | N/A |
| D15 | 15 | 0 | — | DISP w5=15 -> fail | N/A |
Notes: D04 path: E01SRC decompile: level>4? 4 not >4; ==0?no; !=1?yes -> fail. so fail. D02/D03 same fail. D00/D01 exact 23 via fo12 (D100<=258). D05/D09 sizes NOT predicted (L5/L9 parse unresolved); only succ+MOK+single-COMP predicted.

## Group B — TIER-2 boundary, single-block Z (18 cells). fo=12, outpos=22 for all.
Rule: T1 COMP always (D=n>=18>12). T2: RAW iff 22>n (n<=21) else keep (n>=22). RAW total n+6 single-R; COMP total 23 single-C (bo=fo=12, empty bitstream).
| id | n | lvl | pred total | pred walk | pred T1 | pred T2 | dec |
|---|---|---|---|---|---|---|---|
| B01 | 18 | E00 | R24 | [R D18][END] | (18,12)COMP | (22,18)RAW | 18/1, L0x1 |
| B02 | 19 | E00 | R25 | [R D19][END] | (19,12)COMP | (22,19)RAW | 19/1 |
| B03 | 20 | E00 | R26 | [R D20][END] | (20,12)COMP | (22,20)RAW | 20/1 |
| B04 | 21 | E00 | R27 | [R D21][END] | (21,12)COMP | (22,21)RAW | 21/1 |
| B05 | 22 | E00 | C23 | [C D22 bo12 fo12][END] | (22,12)COMP | (22,22)keep | 22/1 |
| B06 | 23 | E00 | C23 | [C D23 bo12 fo12][END] | (23,12)COMP | (22,23)keep | 23/1 |
| B07 | 24 | E00 | C23 | [C D24 ..][END] | (24,12)COMP | (22,24)keep | 24/1 |
| B08 | 25 | E00 | C23 | [C D25 ..][END] | (25,12)COMP | (22,25)keep | 25/1 |
| B09 | 26 | E00 | C23 | [C D26 ..][END] | (26,12)COMP | (22,26)keep | 26/1 |
| B10 | 18 | E01 | R24 | [R D18][END] | (18,12)COMP | (22,18)RAW | 18/1, L1x1 |
| B11 | 19 | E01 | R25 | [R D19][END] | (19,12)COMP | (22,19)RAW | 19/1 |
| B12 | 20 | E01 | R26 | [R D20][END] | (20,12)COMP | (22,20)RAW | 20/1 |
| B13 | 21 | E01 | R27 | [R D21][END] | (21,12)COMP | (22,21)RAW | 21/1 |
| B14 | 22 | E01 | C23 | [C D22 bo12 fo12][END] | (22,12)COMP | (22,22)keep | 22/1 |
| B15 | 23 | E01 | C23 | [C D23 bo12 fo12][END] | (23,12)COMP | (22,23)keep | 23/1 |
| B16 | 24 | E01 | C23 | [C D24 ..][END] | (24,12)COMP | (22,24)keep | 24/1 |
| B17 | 25 | E01 | C23 | [C D25 ..][END] | (25,12)COMP | (22,25)keep | 25/1 |
| B18 | 26 | E01 | C23 | [C D26 ..][END] | (26,12)COMP | (22,26)keep | 26/1 |
Flip ±1: 21->RAW, 22->keep, both levels. B04/B05 and B13/B14 are the ±1 pairs. All B: F-neg1 x0.

## Group A — TIER-1 tail boundary, E00 Z multi-block (9 cells). flush1 D16385 fo16 COMP 26B.
Rule: tail D=n-16385, fo=12; tail RAW iff D<=12 else COMP. tail COMP=22B, tail RAW=5+D. T2 keep always (outpos<=48<<n). Total=outpos+1.
| id | n | tail D | pred tail | pred outpos | pred total | pred walk | pred T1 hits | pred T2 |
|---|---|---|---|---|---|---|---|---|
| A01 | 16393 | 8 | RAW 13B | 39 | 40 | [C 16385/16][R D8][END] | (16385,16)COMP,(8,12)RAW | (39,16393)keep |
| A02 | 16394 | 9 | RAW 14B | 40 | 41 | [C 16385/16][R D9][END] | COMP,RAW | (40,16394)keep |
| A03 | 16395 | 10 | RAW 15B | 41 | 42 | [C][R D10][END] | COMP,RAW | (41,16395)keep |
| A04 | 16396 | 11 | RAW 16B | 42 | 43 | [C][R D11][END] | COMP,RAW | (42,16396)keep |
| A05 | 16397 | 12 | RAW 17B | 43 | 44 | [C][R D12][END] | (16385,16)COMP,(12,12)RAW | (43,16397)keep |
| A06 | 16398 | 13 | COMP 22B | 48 | 49 | [C 16385/16][C D13 fo12][END] | (16385,16)COMP,(13,12)COMP | (48,16398)keep |
| A07 | 16399 | 14 | COMP 22B | 48 | 49 | [C][C D14 fo12][END] | COMP,COMP | (48,16399)keep |
| A08 | 16400 | 15 | COMP 22B | 48 | 49 | [C][C D15 fo12][END] | COMP,COMP | (48,16400)keep |
| A09 | 16401 | 16 | COMP 22B | 48 | 49 | [C][C D16 fo12][END] | COMP,COMP | (48,16401)keep |
Flip ±1: A05(D12)RAW vs A06(D13)COMP. D==fo->RAW boundary exact. flush1 bo=fo=16 (empty lanes, REPEAT). All A: L0 hits x2 (one per block parse? L0 head per block; predict DISP w5=0 x1 + L0 x2? E01SRC single-block L0 x1; multi-block likely x2. record actual; primary pred is T1/T2 + totals). dec=n MOK all.

## Group C — TIER-1-vs-TIER-2 conflict + incompressible (8 cells). Corpus R.
Rules: R incompressible -> T1 RAW every block (fo>=D, exact fo NOT predicted, only inequality + T1-RAW hit). T2 veto always (outpos=n+5k>n) -> whole-input single RAW total n+6. Final walk always [R D=n][END] regardless of k. Conflict reading: T1 already-RAW + T2-veto agree on kind but differ on framing (multi-RAW discarded -> single-RAW); B-group cells show opposite conflict (T1-COMP overruled by T2-RAW). E00 k predicted exact (L0 D=budget+1: 16385,32769,62449.. cap 0xf3f0); E01 k predicted SAME but LOW confidence (primary pred = final single-RAW + T2-RAW hit + all-T1-RAW, not k).
| id | n | lvl | pred k | pred outpos(pre-ff) | pred total | pred T1 hits | pred T2 | dec |
|---|---|---|---|---|---|---|---|---|
| C01 | 100 | E00 | 1 (D100) | 105 | R106 | RAW x1 (100<=fo) | (105,100)RAW | 100/1 |
| C02 | 100 | E01 | 1 (D100) | 105 | R106 | RAW x1 | (105,100)RAW | 100/1 |
| C03 | 1000 | E00 | 1 (D1000) | 1005 | R1006 | RAW x1 | (1005,1000)RAW | 1000/1 |
| C04 | 1000 | E01 | 1 (D1000) | 1005 | R1006 | RAW x1 | (1005,1000)RAW | 1000/1 |
| C05 | 50000 | E00 | 3 (16385,32769,846) | 50015 | R50006 | RAW x3 | (50015,50000)RAW | 50000/1 |
| C06 | 50000 | E01 | 3? (low-conf) | n+5k (k meas) | R50006 | RAW xk (all) | (outpos,50000)RAW | 50000/1 |
| C07 | 200000 | E00 | 5 (16385,32769,62449,62449,25948) | 200025 | R200006 | RAW x5 | (200025,200000)RAW | 200000/1 |
| C08 | 200000 | E01 | 5? (low-conf) | n+5k | R200006 | RAW xk (all) | (outpos,200000)RAW | 200000/1 |
Key conflict checks: C05/C07 prove T2 discards multi-block T1 output (final framing single, not k blocks). C01-C04 prove same-shape veto (T1-RAW + T2-RAW hits, final R). L0/L1 hit counts recorded, not predicted (except L0 x= k blocks? predict L0 xk for C01/C03/C05/C07; L1 xk-ish unknown for E01, record).

## Group Z — degenerate (4 cells). Corpus Z.
| id | n | lvl | pred total | pred walk | pred T1 | pred T2 | dec |
|---|---|---|---|---|---|---|---|
| Z01 | 0 | E00 | 1 | [END] only: `ff` | no flush (special-case size0, no T1) | no T2 (direct ff) | 0/1 (vacuous) |
| Z02 | 0 | E01 | 1 | [END] only: `ff` | none | none | 0/1 |
| Z03 | 1 | E00 | R7 | [R D1][END]: `00 01 00 00 00 41 ff` | (1,12)RAW (fo 12 predicted, D1<=fo) | (6,1)RAW | 1/1 |
| Z04 | 1 | E01 | R7 | [R D1][END] same bytes | (1,12)RAW | (6,1)RAW | 1/1 |

## Verdict rule (pre-registered)
- TWO-GATE-CONFIRMED iff: (i) all D succ/fail exact (16/16); (ii) all B totals+walks+T2-hits exact (18/18) with T1-COMP all; (iii) all A totals+tails+T1-flip exact incl A05/A06 ±1 (9/9) with T2-keep all; (iv) all C final single-RAW + T2-RAW + all-T1-RAW (8/8; E01 k exempt); (v) all Z exact (4/4); (vi) MOK every decodable cell (43/43; D-fail 12 N/A). Total scored cells 55 (43 MOK-applicable). Any miss -> REFUTED with per-cell pred-vs-meas table + analysis.
- Score format: TWO-GATE-CONFIRMED (x/55) or REFUTED (x/55) + miss list.
- Every claim row: pred vs meas + enc/dec sizes + walk + lldb hits + transcript refs.
Deck sealed: 55 cells. Probes may now run. Harness + lldb next.

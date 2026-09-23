# IDXHIST5 PREDICTED — 24 fresh cells, committed before any run
# Timestamp: 2026-09-16T23:39Z (disk-first, predictions-before-measurement)
# Source rules: IDXHIST4.md §2 (trigger) + §4 (T2) + §5 (port R1-R6). No other input.
# Host: macOS 27.0 26A428 arm64. Codec: Apple /usr/lib/libcompression.dylib via own dlopen CLI.
# Method planned: own CLI + own SB-API hist driver (x23 counters), lldb on own harness only.

## Extracted trigger rule (IDXHIST4 §2)
- B-REACHED iff tail ends periodic/long-match. B=1: pure periodic any period/size,
  noisy periodic, 2-period concats, rand-head+periodic-tail. B=0: random-tail,
  periodic-head+rand-tail, E00, degenerate/raw. Perfect split 60+ runs.
- A-REACHED iff >=1 main-path match. A=0: pure periodic single-match, degenerate, E00.
  A>0: else (1B noise -> 1-2, random -> 10s-1000s).
- B-LIVE iff B-reached AND index<=15. Pure p1..15 live, p16+ blocked. Noisy mostly blocked.
- B index = period exactly iff pure periodic. Else structural/large, open.
- A indices = match distances. <=15 read T3/T1, <=7 also T2, >15 skip.
- Footer: A_c15+B_c15 = token_count - k. k=0 for B=1 streams (pure/noisy-per/C64/
  randhalfp4). k small 1-7 for B=0 random-tail / plants / alpha / big randoms.
- Order pairs: B takes SECOND half / tail. m_p4p8 A4:1 B8:1, m_p8p4 A8:1 B4:1.
  m_p4halfrand A41 (4:1+40blk) B0. m_randhalfp4 A42 (all blk) B4:1.
- E00 zeroes triple. E01/E09 same routing as E05, A counts vary, B same.
- Edge: pos0/pos4095 1B noise invisible (A0 B1live). pos2048 1B: A2 B1live (per4).

## Extracted T2 table (IDXHIST4 §4)
- B sweep p1..20 @4K: T2=1 for 1..7 (7/7), 0 for 8..15 (8/8), unreachable 16+ (5/5).
- T3=1 for 1..15 (15/15), 0 for 16+ (5/5). T1=c7=T3 every cell.
- Confirms: p4 sizes, runA, p8p4, randhalfp4, big rand64p4, E01/E09 per4, p4p8/p6p10.
- A-side same form. Verdict CLOSE. T2-live = index<=7 exact, both sites.

## Extracted port rule R1-R6 (IDXHIST4 §5)
- R1 gate15: d>15 read NONE of T3/T1/T2. Copy via alt path, decode ok.
- R2 live15: 1<=d<=15 read T3[d]+T1[d] exactly once each. T3=T1 100/100, 454 paired.
- R3 gate7: within R2, d<=7 read T2[d] once. 8..15 no T2. 253 reads 1..7.
- R4 two sites one rule: A (main) + B (terminal) same thresholds/pairing/skip.
- R5 routing: B once-or-zero by tail class. A per remaining match. Short/term-class
  fire neither (k). Port implements R1-R3 per match presented, NOT assume every token presents.
- R6 state: tables constant. Contents/sizes beyond gates OPEN, need dump probe.
- Checks: (i) 15 live/16 blocked at B pure. (ii) T2 1..7 only. (iii) T3=T1 always.
  (iv) B-once-or-zero by tail pairs. (v) E00 zero. (vi) blocked decode correct.

## Freshness statement (24 cells)
- New periods 21/24/32 (IDXHIST4 covered 1..20 only). New sizes 2K/8K/12K/32K
  (IDXHIST4 bound used 1K/4K/16K/64K/1M). New concats (p21p4/p4p21/p24p8/p8p24/
  p32p6/rand-p21/p21-rand). New noisy (p21/p24/p32 1B/1pct/edge). E01/E09 on new
  periods (IDXHIST4 E01/E09 only per4/C64/D32). No cell repeats IDXHIST4 exactly.

## Generator spec (deterministic, own gen5.py)
- pure(p,n): bytes([65+(i%p) for i in range(n)]). Distinct bytes per period, min period=p.
- rand(n,seed): random.Random(seed).randbytes(n).
- concat(a,b): a+b bytes.
- noisy1B(base,pos): flip base[pos]^=0xFF (single byte invert).
- noisy1pct(base,seed,pct=1): for i in range(n): if Random(seed).random()<0.01: flip.
- Sizes: 2K=2048 4K=4096 8K=8192 12K=12288 32K=32768.
- Selectors: E05=0xE05 E01=0xE01 E09=0xE09. Encode+decode with same selector.

## Predictions table (B-reached + index-history)
# Legend: B=[0/1] idx (live/block) T3/T2. A=[0/>0] detail. tc=token_count k. walk=blocks.
# PASS iff B-reached ok AND B-live ok (B_T3>0 vs =0) AND A-zero ok (A_c15==0 vs >0)
#   AND exact idx ok where stated EXACT (pure/concat/edge). Noisy/rand-mix idx OPEN,
#   live/block only. T3=T1=c7 + T2<=T3<=c15 + no OOB must hold all cells.

01 v5_p21_4k_e05 pure21 4K E05: B=1 idx21 EXACT blocked T3=0 T1=0 c7=0 T2=0. A=0.
  tc=1 k=0. walk 1 block clean. Rationale: pure periodic single-match, 21>15 gate.
02 v5_p24_4k_e05 pure24 4K E05: B=1 idx24 EXACT blocked T3=0 T2=0. A=0. tc=1 k=0. 1 blk.
03 v5_p32_4k_e05 pure32 4K E05: B=1 idx32 EXACT blocked T3=0 T2=0. A=0. tc=1 k=0. 1 blk.
04 v5_p21_8k_e05 pure21 8K E05: B=1 idx21 EXACT blocked. A=0. tc=1 k=0. 1 blk.
05 v5_p24_12k_e05 pure24 12K E05: B=1 idx24 EXACT blocked. A=0. tc=1 k=0. 1 blk.
06 v5_p32_32k_e05 pure32 32K E05: B=1 idx32 EXACT blocked. A=0. tc=1 k=0. 1 blk.
07 v5_p21_2k_e05 pure21 2K E05: B=1 idx21 EXACT blocked. A=0. tc=1 k=0. 1 blk.
08 v5_p32_2k_e05 pure32 2K E05: B=1 idx32 EXACT blocked. A=0. tc=1 k=0. 1 blk.
09 v5_p21_4k_e01 pure21 4K E01: B=1 idx21 EXACT blocked. A=0. Same routing as E05.
10 v5_p24_4k_e09 pure24 4K E09: B=1 idx24 EXACT blocked. A=0. Same routing.
11 v5_p32_8k_e09 pure32 8K E09: B=1 idx32 EXACT blocked. A=0. Same routing.
12 v5_p21_8k_e01 pure21 8K E01: B=1 idx21 EXACT blocked. A=0. Same routing.
13 v5_p21p4_4k_e05 p21-2K+p4-2K E05: B=1 idx4 EXACT live T3=1 T1=1 c7=1 T2=1.
  A=1 idx21 EXACT blocked c15=1 T3=0. tc=2 k=0. 1 blk. B takes 2nd half.
14 v5_p4p21_4k_e05 p4-2K+p21-2K E05: B=1 idx21 EXACT blocked T3=0. A=1 idx4 EXACT
  live T3=1 T2=1. tc=2 k=0. 1 blk.
15 v5_p24p8_8k_e05 p24-4K+p8-4K E05: B=1 idx8 EXACT live T3=1 T2=0 (8>7).
  A=1 idx24 EXACT blocked. tc=2 k=0. 1 blk.
16 v5_p8p24_8k_e05 p8-4K+p24-4K E05: B=1 idx24 EXACT blocked. A=1 idx8 EXACT live
  T3=1 T2=0. tc=2 k=0. 1 blk.
17 v5_p32p6_4k_e05 p32-2K+p6-2K E05: B=1 idx6 EXACT live T3=1 T2=1. A=1 idx32 EXACT
  blocked. tc=2 k=0. 1 blk.
18 v5_rand2kp21_4k_e05 rand2K(s5)+p21-2K E05: B=1 idx21 blocked (EXACT period?
  PREDICT idx21 by randhalfp4 precedent B4:1, but ALLOW large-blocked as PASS if
  still blocked — idx CLASS blocked required, exact 21 preferred). B_T3=0.
  A>0 tens (20-60) mix live/blocked, exact OPEN. tc=A+1 k=0. 1 blk. Tail decides B.
19 v5_p21rand_4k_e05 p21-2K+rand2K(s6) E05: B=0. A>0 includes A21:1 blocked +
  random bulk tens. A_c15>0, A_T3>=0 (some live likely), exact OPEN. tc=A+k,
  k small 1-3 (p4halfrand precedent k2). 1 blk. Random tail kills B.
20 v5_p21_4k_1Bmid_e05 p21-4K 1B@2048 E05: B=1 blocked (idx OPEN large/structural,
  >15 required, exact not required). B_T3=0. A=1-3 small blocked (gap 2048?).
  A_T3=0 predicted, ALLOW small live as long as A>0? NO — predict A_T3=0 strictly,
  live=FAIL for this sub-field but B-reached still scores. tc=A+1 k=0. 1 blk.
21 v5_p24_8k_1Bmid_e05 p24-8K 1B@4096 E05: B=1 blocked idx OPEN >15. B_T3=0.
  A=1-3 blocked A_T3=0. tc=A+1 k=0. 1 blk.
22 v5_p32_4k_1pct_e05 p32-4K 1pct(s7) E05: B=1 blocked idx OPEN >15. B_T3=0.
  A>0 tens mix live/blocked exact OPEN. tc=A+1 k=0. 1 blk.
23 v5_p24_4k_1Bmid_e09 p24-4K 1B@2048 E09: B=1 blocked idx OPEN >15. B_T3=0.
  A>0 small 1-4 (parse may vary vs E05, still small). tc=A+1 k=0. 1 blk.
24 v5_p21_4k_1Bpos0_e05 p21-4K 1B@0 E05: B=1 idx21 EXACT blocked (edge invisible,
  behaves pure). A=0. tc=1 k=0. 1 blk. Sharp test of edge-invisibility at new period.

## Global predictions (all 24)
- Walks 24/24 clean, single-block 24/24. No timeouts. Determinism: reps identical.
- Invariants 24/24: T3=T1=c7 per site. T2<=T3<=c15. 0 zero-reads, 0 OOB.
  T3 reads only 1..15, T2 only 1..7 where live.
- Footer: B=1 cells k=0 (A+B=tc). B=0 cell (#19) k small 1-3.
- Blocked cells decode byte-correct (match=1). E01/E09 routing same as E05.
- Port checks: (i) 21/24/32 blocked at B (extends 16-blocked). (ii) T2 1..7 only.
  (iii) T3=T1 always. (iv) B-once-or-zero by tail. (vi) blocked decode ok.

## Scoring
- Per-cell PASS as defined above. Score x/24.
- Verdict: RULE-CONFIRMED iff 24/24 PASS. PARTLY iff B-reached 24/24 but >=1
  live/idx/A-zero miss, or 20-23 PASS. REFUTED iff any B-reached miss or <20 PASS.
- Index-history CLOSED iff T2 form + gate15 + skip policy + routing hold 24/24
  with 0 OOB. Else OPEN items listed.
- Port-harness final MUSTs derived from R1-R6 + fresh evidence, stated exactly.

## Unresolved carried from IDXHIST4 (to close or keep open)
- B-index non-pure derivation (300/2048/56000 class). Cells 18/20-23 test it.
- k predicate (len-2 hypothesis). Cells 13-19 test k=0 vs k>0 split.
- Table contents/sizes beyond gates. Out of scope, stays open.
- x9=len / x2-4 roles. Out of scope, stays open.
- A-count noise scaling. Cells 20-21 test +1 offset at new periods.

# IDXHIST5.md — rule-validator: A/B trigger + port rule on 24 fresh cells

Predictions-first. PREDICTED-24.md committed 2026-09-16T23:39Z, before any run.
Baselines/hist 23:41-23:55Z. Mtimes prove order. Scoring rule from PREDICTED-24.md,
unchanged after measurement.

Host macOS 27.0 26A428 arm64 (own sw_vers). Cache image /usr/lib/libcompression.dylib
base 0x196303000. Harness addrs enc 0x1963549d8 dec 0x1963095a4 [MEASURED, match
IDXHIST4]. Slide 0x4bbc000 via __TEXT load-file every run (method=hdr, 26 runs)
[MEASURED]. PCs from IDXHIST4.md (allowed): A_c15 0x191752688 A_T3 0x191752698
A_T1 0x1917526a4 A_c7 0x1917526b8 A_T2 0x1917526c8 B_c15 0x1917527d4 B_T3
0x1917527e4 B_T1 0x1917527f0 B_c7 0x191752804 B_T2 0x191752814. All BPs locs=1 each
run [MEASURED]. Method: own dlopen CLI (idx5_probe.c) + own SB-API hist driver
(hist5.py, x23 counters, no per-hit I/O) + own corpora (gen5.py) + own walker
(walk5.py). lldb on own harness only. No disassembly. No sibling source read.
No commits. No strays (ps clean at end).

## 1. Controls + baselines [MEASURED]

- Batch E05/E01/E09: 24/24 ok, match=1 each. fail 0. No timeouts.
- Walks: 24/24 clean, single-block 24/24. ds sums exact, END final, 0 trailing.
- dec_scratch 65536 all selectors. enc_scratch 1388428 E05, 1372044 E01, 8728460 E09.
- Determinism: p21 x2 identical, p24p8 x2 identical (A3 24:2 4072:1 B16:1 both),
  1pct x2 identical (A96 B1312:1 both). enc baseline vs hist-run identical (p21, p24p8).
- Invariants 24/24: T3=T1=c7 per site. T2<=T3<=c15. 0 zero-reads, 0 OOB.
  Live T3 reads only {4,6,8} (values 4/6/8), live T2 only {4,6}. Blocked 0 T-reads.
- Positive control: p21 cell first run A0 B21:1 blocked — PCs CONFIRMED (slide/addrs match).

## 2. Predicted vs measured (24 cells)

Legend: P=predicted, M=measured. B=B-reached 0/1 + idx + live(T3)/T2. A=c15 + detail.
tc=token_count, k=tc-(A+B). PASS iff B-reached ok + B-live ok + A-zero ok + exact idx
where EXACT stated. Noisy/rand-mix idx OPEN (class only).

01 p21_4k_E05 pure21 4K: P B1 idx21 blocked A0 tc1 k0. M B_c15=1 21:1 T3=0 T2=0,
A=0, tc=1 k=0, enc=54, 1blk. PASS.
02 p24_4k_E05: P B1 idx24 blocked A0 tc1. M B1 24:1 T3=0, A0, tc1 k0, enc=57. PASS.
03 p32_4k_E05: P B1 idx32 blocked A0 tc1. M B1 32:1 T3=0, A0, tc1 k0, enc=65. PASS.
04 p21_8k_E05: P B1 idx21 blocked A0 tc1. M B1 21:1, A0, tc1 k0, enc=54. PASS.
05 p24_12k_E05: P B1 idx24 blocked A0 tc1. M B1 24:1, A0, tc1 k0, enc=57. PASS.
06 p32_32k_E05: P B1 idx32 blocked A0 tc1. M B1 32:1, A0, tc1 k0, enc=65. PASS.
07 p21_2k_E05: P B1 idx21 blocked A0 tc1. M B1 21:1, A0, tc1 k0, enc=54. PASS.
08 p32_2k_E05: P B1 idx32 blocked A0 tc1. M B1 32:1, A0, tc1 k0, enc=65. PASS.
09 p21_4k_E01: P B1 idx21 blocked A0. M B1 21:1 T3=0, A0, tc1 k0, enc=54. PASS.
10 p24_4k_E09: P B1 idx24 blocked A0. M B1 24:1, A0, tc1 k0, enc=57. PASS.
11 p32_8k_E09: P B1 idx32 blocked A0. M B1 32:1, A0, tc1 k0, enc=65. PASS.
12 p21_8k_E01: P B1 idx21 blocked A0. M B1 21:1, A0, tc1 k0, enc=54. PASS.
13 p21p4_4k_E05: P B1 idx4 live T2=1, A1 idx21 blocked, tc2 k0. M B1 4:1 T3=1 T1=1
c7=1 T2=1, A2 21:1 2027:1 T3=0, tc=3 k=0, enc=64. B ok, A-zero ok, A count 1v2,
tc 2v3. FAIL (boundary token 2027=2048-21 missed; trigger holds).
14 p4p21_4k_E05: P B1 idx21 blocked, A1 idx4 live T2=1, tc2. M B1 21:1 T3=0,
A1 4:1 T3=1 T2=1, tc2 k0, enc=61. PASS exact.
15 p24p8_8k_E05: P B1 idx8 live T2=0, A1 idx24 blocked, tc2. M B1 16:1 T3=0
blocked, A3 24:2 4072:1 T3=0, tc4 k0, enc=69. B-reached ok (1), B-live FAIL
(live v blocked), B idx 8v16, A 1v3, tc 2v4. FAIL. Deterministic x2. Large->small
misaligned: B takes 16=2*8, extra boundary 4072=4096-24 + split 24:2.
16 p8p24_8k_E05: P B1 idx24 blocked, A1 idx8 live T2=0, tc2. M B1 24:1 T3=0,
A1 8:1 T3=1 T1=1 c7=1 T2=0, tc2 k0, enc=64. PASS exact. Small->large clean.
17 p32p6_4k_E05: P B1 idx6 live T2=1, A1 idx32 blocked, tc2. M B1 6:1 T3=1 T2=1,
A1 32:1 T3=0, tc2 k0, enc=73. PASS exact. Large->small clean here (6 vs 4/8? open).
18 rand2K+p21_4k_E05: P B1 blocked (21 preferred, large-blocked allowed), A>0 tens,
tc=A+1 k0. M B1 63:1 T3=0 blocked, A0, tc1 k0, enc=2148, litc=2111. B ok
(class blocked), A-zero FAIL (>0 v 0). FAIL. Random head as literals (2111),
no A matches. randhalfp4 A42 precedent did NOT transfer (their rand likely
match-bearing, ours randbytes incompressible). Trigger B=1 holds.
19 p21+rand_4k_E05: P B0, A>0 incl 21:1 + bulk, k1-3. M B0, A1 21:1 T3=0, tc2
k1, enc=2108, litc=2069. B ok, A-zero ok (>0), k1 in range. PASS (bulk tens
absent — random tail as literals — but zero/class + k correct per OPEN rule).
20 p21_1Bmid_E05: P B1 blocked idx OPEN, A1-3 blocked T3=0, tc=A+1 k0. M B1 21:1
T3=0, A2 21:2 T3=0, tc3 k0, enc=64. PASS. B idx=period despite noise.
21 p24_8k_1Bmid_E05: P B1 blocked, A1-3 blocked. M B1 24:1, A2 24:2, tc3 k0,
enc=67. PASS.
22 p32_1pct_E05: P B1 blocked idx OPEN, A tens mix OPEN, tc=A+1 k0. M B1 1312:1
T3=0, A96 (32:33 64:11 128:7 2912:7 768:6 832:6 416:4 544:4 1888:4 2432:4 480:3
1472:3 1440:2 1120:1 1376:1) T3=0 T2=0, tc97 k0, enc=254, dc=18. B ok, A-zero ok.
PASS (A all-blocked, no live — base 32 blocked, noise adds no small distances).
23 p24_1Bmid_E09: P B1 blocked, A small 1-4 (E09 parse may vary). M B1 24:1,
A2 24:2, tc3 k0, enc=67. PASS. E09 same as E05.
24 p21_1Bpos0_E05: P B1 idx21 blocked, A0, tc1 (edge invisible). M B1 21:1 T3=0,
A0, tc1 k0, enc=55, litc=22. PASS exact. Edge-invisibility holds at 21.

Score: 21/24 PASS. B-reached 24/24. B-live 23/24. A-zero 23/24.
Fails: #13 (A count/boundary), #15 (B live/idx + counts), #18 (A-zero).
All 3 are token-count/A-model misses, NOT B-reached misses. Trigger predicate holds.

Footer k: k=0 in all 23 B=1 cells (A+B=tc exact, incl tc97). k=1 in sole B=0 cell
(#19, tc2 A1). Perfect split. Supports k=short/term-class, B=last iff len>=3.

## 3. Verdict

PARTLY. B-reached trigger RULE-CONFIRMED 24/24 (tail-periodic => B=1, random-tail
=> B=0, edge invisible, E01/E09 same routing, concats tail-takes-B). Live/idx/count
details PARTLY (21/24): large->small concats emit boundary tokens (#13 2027,
#15 4072 + split), #15 B takes 16 not 8, random-prefix yields A0 literals not
bulk matches (#18). No B-reached miss, no gate violation, no OOB.

Index-history story: GATES-CLOSED, VALUES-OPEN.
- CLOSED: gate15 (21/24/32 blocked extends 16-blocked; 15-live from IDXHIST4 untested
fresh but consistent), gate7 (T2=1 only at 4/6, 0 at 8, 0 at blocked), T3=T1=c7
24/24, skip policy (blocked 0 T-reads, decode correct 24/24), B-once-or-zero
(B_c15 1 in 23 cells, 0 in 1 cell, never >1), k split (0 iff B=1).
- OPEN: B-idx non-pure derivation (16 vs 8, 63 vs 21, 1312, 2027/4072 boundary
formula gap-21/24? needs joint modeling), table contents/sizes (still need dump
probe), x9/x2-4 roles (untouched), large->small vs small->large asymmetry
mechanism (p32p6 clean but p21p4/p24p8 split — period-ratio? open).

## 4. Port-harness final MUSTs (R1-R6 + fresh)

- R1 gate15: d>15 read NONE of T3/T1/T2. Holds at 16/21/24/32/63/1312/2027/4072.
- R2 live15: 1<=d<=15 read T3[d]+T1[d] once each. Holds at 4/6/8 (T3=T1 24/24).
- R3 gate7: d<=7 read T2[d] once, else none. Holds: T2=1 at 4/6, 0 at 8, 0 blocked.
- R4 two sites one rule. Holds: A-blocked + B-blocked identical skip; A-live +
B-live identical pairing.
- R5 routing: B once iff periodic/long-match tail, else zero. Holds 24/24.
Port MUST implement R1-R3 per match presented, MUST NOT assume every token
presents (k=1 in #19). MUST NOT assume A>0 with random prefix (#18 A0).
MUST NOT assume tc=2 for 2-period concats (#13 tc3, #15 tc4; boundary tokens real).
- R6 state: tables constant (reps identical). Contents OPEN — port fills from later
dump probe, not guesses.
- Fresh MUSTs: 21/24/32 blocked at B (extends 15/16 boundary). Edge-byte invisibility
holds (pos0). E01/E09 same routing as E05 (A counts may vary — here identical for
pure/1B, but do not assert). Blocked decode byte-correct (match=1 all blocked).
- Checks: (i) 21/24/32 blocked at B pure. (ii) T2 only 1..7. (iii) T3=T1 always.
(iv) B-once-or-zero by tail (incl p21rand B0). (v) E01/E09 routing same (E00 zero
carried from IDXHIST4, not retested). (vi) blocked decode correct.

## 5. Unresolved

- B-idx non-pure: 16 (p24p8, 2*8?), 63 (rand+p21), 1312 (1pct), 2027/4072
(boundary gaps 2048-21/4096-24). Correlated, not derived. Pure identity (idx=period)
extends to 21/24/32 (12/12 pure + edge + 1Bmid). Rest open.
- Large->small asymmetry: p4p21/p8p24/p32p6 clean 2-token, p21p4 3-token, p24p8
4-token with B16. Period ratio? Boundary search? Open.
- k predicate: values 0 (x23) + 1 (x1) fit len-2 hypothesis, unconfirmed (needs
token-lens). Carried.
- Table contents/sizes, x9/x2-4, stream-vs-block regs: untouched, carried from IDXHIST4.
- A-count noise scaling +1 offset (IDXHIST4): 1Bmid gives A2 at 21/24 (same as per4
A2) — offset not tested across run-vs-periodic at new periods (no runA fresh). Open.
- 12 rarity: no live 12 observed (live only 4/6/8). Sampling, no action.

## Evidence files (this dir only)

PREDICTED-24.md, CHECKPOINT-01/02.md, idx5_probe.c, idx5_probe, gen5.py, walk5.py,
hist5.py, dbg_mods5.py, dbg_ready5.py, manifest_24.txt, inputs/ (24), enc/ (24),
enc_hist/ (24+reps), hist/ (24 .bin.hist.txt + smoke + 2 reps), baseline_run.log,
walk_baseline.log, run_hist.log. No disassembly. No sibling reads.

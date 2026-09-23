# IDXHIST6.md — values-closer: 3 missed cells → CLOSED x3

Determinism-first. 5x each cell, then neighbors. 46 hist runs total.
Gates hold 46/46. Values deterministic 15/15 reps. No scatter anywhere.

Host macOS 27.0 26A428 arm64 (own sw_vers). Addrs enc 0x1963549d8 dec
0x1963095a4 match IDXHIST5. Slide 0x4bbc000 base 0x196303000 every run
46/46 (method=__TEXT load-file in-driver). PCs from IDXHIST5.md (allowed):
A_c15 0x191752688 A_T3 0x191752698 A_T1 0x1917526a4 A_c7 0x1917526b8
A_T2 0x1917526c8 B_c15 0x1917527d4 B_T3 0x1917527e4 B_T1 0x1917527f0
B_c7 0x191752804 B_T2 0x191752814. BPs locs=1 each run 46/46 [MEASURED].
Method: own dlopen CLI (idx6_probe.c) + own lldb-embedded driver (hist6.py,
10 addr BPs, regs x0-x28 at c15, counts at T, maxstops 5000, deadline 90-120s)
+ own corpora (gen6.py: byte=i%period; rand=Random(seed).randbytes) + own
walker (walk6.py) + own summarizer/verifier (sum6.py, verify6.py). lldb on
own harness only. No disassembly. No sibling source read (IDXHIST5.md only).
No commits. No strays (ps 0 at end).

## 0. idx register correction: x23, not x8 [MEASURED]

- pure cells (7): x8==x23==period. coincidence.
- concat cells: x23 gives IDXHIST5 vals exactly (21/2027/4, 24/4072/16,
  63); x8 = pointer (A, ASLR-varies) or aux (B: 2052/4112/2111).
- all idx below = x23. future probes MUST use x23.
- aux x9/x19/x25 recorded per hit, semantics not interpreted (off-task).

## 1. Controls + baselines [MEASURED]

- 34/34 ok match=1. walks 34/34 clean single-block, ds exact, END final.
- dec_scratch 65536, enc_scratch 1388428 E05 all.
- enc sizes reproduce IDXHIST5 exactly: pure21 54, pure24 57, pure32 65,
  p21p4 64 tc3, p24p8 69 tc4, rand2K_p21 2148 tc1 litc2111.
- hist-vs-baseline bytes: 46/46 cmp-identical (encode unperturbed by BPs).
- gates 46/46 (verify6.py, 0 fails): T3=T1=c7 per site; T2<=T3<=c15;
  T3=live(<=15)-count; T2=(<=7)-count; blocked 0 T-reads; idx in 1..16M;
  B-once-or-zero (B=1 all 46; no B=0 in corpus); phase=dec all hits.
- k=tc-(A+B)=0 all 46 (all B=1). B=0/k=1 case not retested (carried).

## 2. Cell c13 (IDXHIST5 #13 p21p4): boundary 2027 → CLOSED

(a) 5x: A2 [21:1,2027:1] T0, B1 [4:1] T1111. identical 5/5. stops7 exit0.
enc sha 6/6 identical (baseline+5).
neighbors (7/7 same shape A2/B1/tc3/k0, B=P2 live T2=1):
p20p4 A[20,2028] B[4]; p22p4 A[22,2026] B[4]; p21p3 A[21,2027] B[3];
p21p5 A[21,2027] B[5]; p21p6 A[21,2027] B[6];
p21p4_2k A[21,1003] B[4] (H1024); p21p4_8k A[21,4075] B[4] (H4096).
(b) sub-rule CLOSED 8/8: boundary = H-P1 exactly (2048-21=2027,
2048-20=2028, 2048-22=2026, 1024-21=1003, 4096-21=4075). A=[P1,H-P1]
blocked, B=P2 live. P1 in {20,21,22}, P2 in {3,4,5,6}, H in {1024,2048,4096}.
(c) port: no new decoder MUST. gates hold 8/8 (blocked A 0T, live B
T3=T1=c7=1 T2=1, decode correct). encoder byte-identity note: boundary
tokens real, value H-P1 (S5 validation aid, not decoder MUST).
verdict: CLOSED.

## 3. Cell c15 (IDXHIST5 #15 p24p8): B16 + split + 4072 → CLOSED

(a) 5x: A3 [24:2,4072:1] T0 (order 24,4072,24), B1 [16:1] T0 blocked.
identical 5/5. stops4 exit0. enc sha 6/6 identical.
neighbors: p23p8 A[23,4073] B[8]live; p25p8 A[25,4071] B[8]live;
p24p4 A[24,4072] B[4]live; p24p7 B[7]live; p24p9 B[9]live (T2=0, 9>7);
p24p16 A[24] B[16]blocked tc2 NO boundary; p24p8_4k A[24] B[8]live tc2
CLEAN; p24p8_16k A[24] B[8]live tc2 CLEAN.
phase test (predicted in CHECKPOINT-04 BEFORE running): H mod 24: 512→8
clean, 1024→16 anomaly, 2048→8 clean, 4096→16 anomaly, 8192→8 clean.
p24p8_2k (H1024): A3 [24:2,1000:1] B[16] tc4 enc69 — anomaly reproduced.
p24p8_1k (H512): A1[24] B[8] tc2 enc65 — clean. 2/2 fresh predictions hit.
(b) sub-rule CLOSED: (1) boundary=H-P1 when present (4072, 1000; same
rule as c13). (2) anomaly package (split P1:2 + B=16 blocked) iff
H mod P1 == 16, 5/5 across H in {512,1024,2048,4096,8192}; B=16=phase.
all other (P1,P2) neighbors clean B=P2 live. scope: verified (24,8) only.
(c) port: no new decoder MUST. gates hold 11/11 (blocked 0T incl B16,
T3=T1=c7, T2 iff idx<=7, decode correct). encoder note: phase-dependent
parse quirk (S5 territory).
verdict: CLOSED.

## 4. Cell c18 (IDXHIST5 #18 rand+p21): A0 + B63 → CLOSED

(a) 5x: A0, B1 [63:1] T0 blocked. identical 5/5. stops1 exit0. x8=2111=litc.
enc sha 6/6 identical.
neighbors (7/7 A0, B1 blocked, tc1, k0): seeds s1/s2/s3 B=63 (seed-indep);
rand1K B=105=5*21; rand3K B=168=8*21; p20 B=180=9*20; p22 B=198=9*22.
B=litc-randlen in all (source=tail start): 2111-2048=63, 1129-1024=105,
3240-3072=168, 2228-2048=180, 2246-2048=198. B=k*P, k in {3,5,8,9}.
(b) sub-rule CLOSED: random head → A0 (8/8: seeds x4, randlen 1K/2K/3K,
P in {20,21,22}); B blocked 8/8; B=k*P source-at-boundary. the IDXHIST5
FAIL was A-zero (B class blocked was OPEN-correct); A-zero now a rule.
k formula open (deterministic, seed-indep; parser-hash model = S5 work).
(c) port: no new decoder MUST — confirms existing R5 MUST-NOT (assume
A>0). gates hold 8/8 at every B value (blocked 0T, decode correct). B is
stream data; k unpredictability IRRELEVANT to decoder (matters only for
byte-identity encoder parse, S5.2 hardest-property).
verdict: CLOSED (A0 rule closes FAIL; k documented, decoder-irrelevant).

## 5. Port-harness MUSTs delta

- no new R1-R6. no gate change. all 46 runs gate-consistent.
- R5 notes confirmed: boundary tokens real with value H-P1 (c13/c15);
  A0 with random prefix 8/8 (c18); tc in {1,2,3,4} varies by shape, k=0
  whenever B=1 (46/46); MUST NOT assume tc=2 for concats (tc3/tc4 seen).
- method MUST for future idx probes: idx=x23 (x8 misleads outside pure).

## 6. Unresolved

- k formula (rand-head B=k*P): values {3,5,8,9} deterministic seed-indep,
  no formula. S5 parser-hash modeling. decoder-irrelevant.
- boundary PRESENCE rule open (VALUE closed): p24p8_4k/16k + p24p16 clean
  (no H-P1 token) vs p24p4/7/9 + p21p4-family boundary. what decides?
- phase-anomaly scope: verified (24,8) only. c13 family shows no phase
  effect. generalization (H mod P1 == 2*P2?) untested.
- B=0 / k=1 (IDXHIST5 #19 random-tail): not retested. carried.
- table contents/sizes, x9/x2-4 roles, aux reg semantics: untouched. carried.

## Evidence files (this dir only)

idx6_probe.c, idx6_probe, gen6.py, walk6.py, hist6.py, sum6.py, verify6.py,
CHECKPOINT-01..04.md, inputs/ (34 .bin), enc/ (34 .E05.bin), hist/ (46 .txt:
cal x7, c13_r x5, c15_r x5, c18_r x5, n_ x24), enc_hist_*.bin (46),
logs/gen6.log, logs/baseline6.log, logs/walk6.log. No disassembly.
No sibling reads. No commits. No strays.

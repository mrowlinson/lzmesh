# Q5-ANSWERS — QUERYPROBE-Q5 P0-mechanism oracle batch (ORACLE-ONLY)

Owner: cleanroom-re (this session). Wall: ORACLE-RIG lane — own ctypes
harness (q5/o5.py, written fresh, NOT oq.py) dlopening
/usr/lib/libcompression.dylib; ENC for minting + DEC for verdicts.
Reads: SPECFINAL-v2 + AMENDLOG + APPENDIX-H + P1/Q3/Q4-ANSWERS +
FUZZDEC-R10 + added_r10.log + FLUSH4 + CLAIMS-AUDIT-R17 + REFRESH16 +
GAPLOG-u6x (all read_file). NO R10 vectors, NO port/main/evidence/.c,
NO base search — all probe shapes minted in-q5 via oracle ENC
(217 Q1-family + 81 runs + 324 multitok + 91 s01ctx = oracle-native
equivalents, every base RT-verified). Writes: q5/ only. No commits.

Oracle decodes: 3652 (budget <=6000: MET).
o5.py smoke + 4 / mint_q1 217 / probe_subleg 750 / probe_subleg2 1046 /
mint_b1 81 / mint_b1c 324 / probe_b1edge 494 / hunt_s01ctx 91 /
probe_s01ctx 118 / probe_s01full 512 / probe_t1cell 19.
UB/nondet: NONE (0 crashes, 0 timeouts, 0 ORACLE_BAD; re-runs identical).

## (a) Q1 SUB-LEG attribution — ANSWERED (10 shapes x A1/A2/A3)

All three legs fire on every 51/59/75B valid; sets are ctx-keyed.

A1 (count/positional head-tag leg). Dual-class form: counts of low2==01
(C01) and low2==11 (C11) gated per regime ({00,10} filler unless noted):
- S1 51B 09 (L0[6]=00): {01,10}x1, 11x0 (=P1 A1 EXACT). K R / M D / A R.
- S2 51B 91: C01=1 AND C11=1 (10 filler-free: 3->4 ok, 3->2 ok). F6 proven.
- S3 51B 41 = S9 75B 41 (IDENTICAL 28-cell maps): oddx3, bit1 free.
  Length-independent given L0-prefix.
- S4/S6 59B 42: C01=3 AND C11=2 (swaps DIFF-ok => count, not positional).
- S5 59B 82: C01=2 AND C11=2 (swap ok).
- S7 75B 0214: POSITIONAL, no count — H1{00,11} H2{00,01} H3-7{00,11};
  10 refused everywhere; 11-count free (4/5/6 ok); all-00 ok.
- S8 75B 0222: non-00x6 AND C11=4 (3-way move DIFF-ok; 11:4->5 REF).
- s01ctx-n100 51B 09 (L0[6]=10): {01,10}x1, 11x0 (P1 A1 reproduced).
Tag-11: refused ONLY in 09/low2/N=1 ctx; native/required elsewhere.

A2 (L0[4]@15). Key = (led, L0[6], T); T = any INACTIVE head has bit2:
- (09, one-hot, T=0): even-nonzero n=127 FULL (P1 T=0 CONFIRMED).
- (09, one-hot, T=1): one-hot-7 FULL-subset (P1 T=1 CONFIRMED, n102).
- (09, 00, T=1): popcount==2 & even n=21 FULL (S1) — P1 REFUTED here.
- (91/41/42/82, 00, T=1): one-hot-7 (S2-S6,S9 subsets).
- (0214/0222, 00, T=*): popcount==2-even subset (S7,S8).
A3 (L0[8]@19). hi-nibble FREE x lo-set (3 FULL: n=64/32/64):
- s01ctx (09,one-hot,T=0): lo{2,3,4,5,9,a,c} n=112 (P1 loose CONFIRMED).
- S1 (09,00,T=1): lo{2,4,a,c} n=64 (P1-strict-minus-1).
- S2 (91): lo{6,e} n=32. S3/S9 (41): lo{2,6,a,e}. S4/S5/S6 (59B): lo{0,4,8,c}
  n=64 (lo=0 ACCEPTS — P1 "lo-0 refused both" REFUTED outside s01).
  S7: {00,08,0e,10,18,1a} subset. S8: {x0,x8} subset.
A4/A5/A6: L0[0]=09 pair-context holds; L0[6] FULL n=255 = NONZERO
(P1 one-hot-8 REFUTED in s01ctx-n100 — active@H1 ctx); L0[1]=00 EXACT
(4/4 REF) + L0[9] FREE (4/4 ok, P1 A6 re-confirmed); tails DATA (DIFF-ok).

## (b) B1-RANGE edges — ANSWERED (bisected + misfire mechanism)

07-run single-token (len-extra @11): n=33 accept L in [23,0xFE] SAME-clamp,
floor knife-edge (22 REF), NO cap in u8 (0xFE ok), 0xFF REF (u32-chain
overruns 1B lens stream). n=65: [55,0xFE], floor 54 REF, same cap.
Rule: floor=exact-native (undershoot never), overshoot clamped to ds.
C0-multitok (sp3A-n512-35B, bo==fo/dc0/noHuf, b10=c4): native @11=65
ACCEPTS with P1-range=[508,540] (parse-proof a fixed-offset L-read MUST
refuse it); @11 8/8 values ok DIFF (pure DATA, not an L-field).
MISFIRE MECHANISM: B1's fixed-offset L-read parses a data byte as L on
multi-token RAW shapes => bogus out-of-range => refuse. Predicts R10's
21 are multi-token (tc>1). u6x: arm B1 ONLY on tc==1 + tok-pattern + L-form.

## (c) B2/B3 EXCLUSION — ANSWERED (NO / NO)

B2-refuse routed? NO (measured): rep@9 5/5 DIFF-ok x2 shapes; multitok
@12 5/5 DIFF-ok; S1 tail DIFF-ok; S1 L0[9] FREE; S1 L0[1] EXACT-refuse
(structural, correctly strict). Data decodes through everywhere probed.
B3-refuse routed? NO on B1-side (bo==fo => zero index bytes exist —
parse-proof, nothing to validate); live-but-passing on Q1-side (S1 idx
flips 5/5 REF, idx-zero REF, ib-low3 SAME — P1 B3 re-confirmed).

## (d) N-REGIME confirmation — ANSWERED (confirm + correct)

CONFIRM: 09/low2/N=1 s01-cell (S1 + s01ctx-n100, full L0-matrix above);
0214-structured class (S7 positional rules).
CORRECT (led never keys N alone — add rows): 41-led bit0/N=3 (S3+S9,
vs Q3 N=4); 91-led dual C01=1/C11=1 (S2, vs Q3 N=3); 02-led count-type
(S8 non-00x6/C11=4, vs Q3 structured-only); 09-led L0-split by L0[6]
inside one N-regime. R10's 26 span MANY cells incl (led,N) combos
absent from Q3 (41/3, 91/2, 0222/count) => sit OUTSIDE Q3-QA cells;
same-cell ones sit outside P1's L0 sets. Port s01-gate over-fires both.

## (e) REV-8 vs valids DISCRIMINANT — ANSWERED (keyed YES, universal NO)

REV-analogs on s01ctx-n100: N-kill->00 REF (covers P1 rows s01/s04/s09/
s15/s07sp-class); L0[8]->00 REF (s02-class). P1's 8/8 dispositions
re-explained in-ctx (59B s07p + 75B s11 = N 2->1 in OWN ctx per P1).
No SINGLE byte separates: s02 passes N/fails L0[8]; N-kills pass L0/
fail N; same-led pairs share bytes across regimes (impossibility proof).
MINIMAL = keyed conjunction (THE u6x gate predicate):
REFUSE iff [L0[0..9] matches a KNOWN-regime key] AND [that regime's
(count/positional + L0[4]-set + L0[8]-set) rule FAILS].
s01-ctx bytes (~13): 7 heads + L0[4]+L0[8] + L0[6]nonzero + L0[1,2,3,5,7]
=00 + L0[0]=09 (L0[9] EXCLUDED: FREE). Other ctxs per (a) tables.
Unknown ctx => SKIP (fail-closed accept). 59B/75B N-checks MUST be
ctx-keyed too (S4/S5/S6 dual-class would break under low2/N=2).

## Still-OPEN (owed, not findings)

1. T=0 outside (09,one-hot): predicted even-127 (P1), unconfirmed in Q5.
2. S7 L0[8] FULL (hi-asymmetric subset; sweep iff u6x gates 0214-ctx).
3. 09-led 59B (Q3 sparse128 bit0/N=1 cell): no Q5 instance.
4. 01-led (p100/p16 N=7 cells): no Q5 instance.
5. True R10 bytes (outside wall): 21-multitok-tc>1 prediction + 26-ctx
   census need a parse-audit lane with vector access (audit-R17 Pass 0).
6. L0[6] one-hot-vs-nonzero ctx boundary (active-position dependence?).

## Verdict

ANSWERED: (a) sub-leg tables x10 shapes, (b) bisected edges + misfire
mechanism, (c) B2/B3 exclusion, (d) regime confirm + 4 corrections,
(e) keyed discriminant + impossibility proof. 3652/6000 decodes,
0 crash/nondet. u6x unblocked: narrow Q1 by (a)+(d) tables, re-gate B1
by (b) tc==1 + tok-pattern, serve (e) as gate predicate.
Files: o5.py, mint_*.py/bin/raw, probe_*.py, res_*.txt, FLUSH1-3, ANSWERS.

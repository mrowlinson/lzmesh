# COMPRAW9 — gate-mapper: POS-DEPENDENT formula, GATE-UNIVERSAL thresh. PREDICT-THEN-VERIFY null 29/41, framing 41/41
Style: terse fragments. Predictions disk-first (PREDICTED.md/csv 19:00:24/34 < harness.c/enc 19:00:51/54 < RUN9.log 19:01:36, stat-proven). Depth max. Checkpointed.
Harness: compraw9_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, own build, no compression.h).
Input: TOTAL 8192 default, P×S per cell, island 0x41 overwrite [P:P+S), sea random.Random(400).getrandbits(8). Seed 400 FRESH single. 41 cells E05 (a/b/d) + E00/E09 (c). 41 encodes +18 det (6×3x).
Sea clean: 3runs=0 all 41, down0≠41 all 41 (no +4/-1 micro).

## Formula+gate (from COMPRAW8 ONLY, before runs)
T2(S)=8232-S. Gate: T2>8193→RAW8198 else COMP T2. TOTAL-general null: T2=TOTAL+40-S, thresh=TOTAL+1, RAW=TOTAL+6.
Pred: (a) S36/38 RAW, S39 COMP8193, S41 COMP8191, S47 COMP8185 same all P. (b) S10/20 RAW, S80/100/200 COMP. (c) null same-gate both levels; alt E00 RAW both (S5.7 literals-only). (d) T4096 COMP4096, T16384 COMP16384.

## Results (null SAME-gate)
a-pos 30: VHIT 19/30 SHIT 6/30. b-size 5/5 5/5. c-level 3/4 3/4 (alt 4/4). d-total 2/2 2/2. All 29/41 16/41.
Framing 41/41 walk-exact endFF dec==TOTAL. COMP single-block+END 24/24, RAW single+END 17/17. Det 3x stable 6/6.
Gate-thresh 41/41: all COMP n<=TOTAL+1, all RAW n=TOTAL+6. No COMP over thresh. No RAW under (inferred).
C(P)=n+S (COMP E05 TOTAL8192): P0 8221(5/5), P500 8226(5/5), P1000 8228(5/5), P2000 8232(3/3 b03-05), P3000 8237(1), P4000 8237(1), P6000 8234(2/2). Slope -1 holds (S-indep), intercept P-dep.

## 41 evidence (pred -> meas; foot; v/s)
a01 P0S36 RAW8198 -> COMP8185 967d7c14 t2ln6lit8157 VHIT?VMISS SMISS-13
a02 P0S38 RAW8198 -> COMP8183 6eda5b60 t2ln6lit8155 VMISS SMISS-15
a03 P0S39 COMP8193 -> COMP8182 229b1da2 t2ln6lit8154 VHIT SMISS-11
a04 P0S41 COMP8191 -> COMP8180 da54f171 t2ln6lit8152 VHIT SMISS-11
a05 P0S47 COMP8185 -> COMP8174 ef9c755c t2ln6lit8146 VHIT SMISS-11
a06 P500S36 RAW8198 -> COMP8190 a4def8de t2ln11lit8157 VMISS SMISS-8
a07 P500S38 RAW8198 -> COMP8188 d3cd9ce8 t2ln11lit8155 VMISS SMISS-10
a08 P500S39 COMP8193 -> COMP8187 18da33b9 t2ln11lit8154 VHIT SMISS-6
a09 P500S41 COMP8191 -> COMP8185 7b73fa89 t2ln11lit8152 VHIT SMISS-6
a10 P500S47 COMP8185 -> COMP8179 a94fc1b2 t2ln11lit8146 VHIT SMISS-6
a11 P1000S36 RAW8198 -> COMP8192 9f091157 t2ln11lit8159 VMISS SMISS-6
a12 P1000S38 RAW8198 -> COMP8190 58bd9c22 t2ln11lit8157 VMISS SMISS-8
a13 P1000S39 COMP8193 -> COMP8189 0d1581d4 t2ln11lit8156 VHIT SMISS-4
a14 P1000S41 COMP8191 -> COMP8187 c4e360f1 t2ln11lit8154 VHIT SMISS-4
a15 P1000S47 COMP8185 -> COMP8181 54f05dc5 t2ln11lit8148 VHIT SMISS-4
a16 P3000S36 RAW8198 -> RAW8198 fae30ccf ID1 VHIT SHIT
a17 P3000S38 RAW8198 -> RAW8198 4db42d30 ID1 VHIT SHIT
a18 P3000S39 COMP8193 -> RAW8198 6d7048b0 ID1 VMISS SMISS+5 (infer T2 8198>8193)
a19 P3000S41 COMP8191 -> RAW8198 2512c741 ID1 VMISS SMISS+7 (infer 8196>8193)
a20 P3000S47 COMP8185 -> COMP8190 3011624d t2ln11lit8157 VHIT SMISS+5 (C8237)
a21 P4000S36 RAW8198 -> RAW8198 8fbe8688 ID1 VHIT SHIT
a22 P4000S38 RAW8198 -> RAW8198 72bafb66 ID1 VHIT SHIT
a23 P4000S39 COMP8193 -> RAW8198 3d6db036 ID1 VMISS SMISS+5 (infer 8198>8193)
a24 P4000S41 COMP8191 -> RAW8198 c47e04b0 ID1 VMISS SMISS+7 (infer 8196>8193)
a25 P4000S47 COMP8185 -> COMP8190 6dbdb1b0 t2ln11lit8157 VHIT SMISS+5 (C8237)
a26 P6000S36 RAW8198 -> RAW8198 5c9018ba ID1 VHIT SHIT
a27 P6000S38 RAW8198 -> RAW8198 d924c1f2 ID1 VHIT SHIT
a28 P6000S39 COMP8193 -> RAW8198 df30976d ID1 VMISS SMISS+5 (infer 8195>8193)
a29 P6000S41 COMP8191 -> COMP8193 2b969cab t2ln11lit8160 VHIT SMISS+2 (C8234 boundary keep)
a30 P6000S47 COMP8185 -> COMP8187 2eefba69 t2ln11lit8154 VHIT SMISS+2 (C8234)
b01 P2000S10 RAW8198 -> RAW8198 4be222f4 ID1 VHIT SHIT
b02 P2000S20 RAW8198 -> RAW8198 0f0d87f4 ID1 VHIT SHIT
b03 P2000S80 COMP8152 -> COMP8152 d96ddc84 t2ln11lit8119 VHIT SHIT
b04 P2000S100 COMP8132 -> COMP8132 e0aa21b4 t2ln11lit8099 VHIT SHIT
b05 P2000S200 COMP8032 -> COMP8032 a508c76f t2ln11lit7999 VHIT SHIT
c01 P2000S38E00 RAW8198 -> RAW8198 a255b597 ID1 VHIT SHIT (null+alt agree)
c02 P2000S41E00 COMP8191 -> RAW8198 ef5df7c7 ID1 VMISSnull/ALTHIT SMISS+7 (E00 no-match)
c03 P2000S38E09 RAW8198 -> RAW8198 a255b597 ID1 VHIT SHIT (==c01 bytes)
c04 P2000S41E09 COMP8191 -> COMP8191 86f94667 t2ln11lit8158 VHIT SHIT (==E05 formula)
d01 T4096P2000S40 COMP4096 -> COMP4096 3bfacac4 t2ln11lit4063 VHIT SHIT
d02 T16384P2000S40 COMP16384 -> COMP16384 e1a2d042 t2ln11lit16351 VHIT SHIT

## Autopsy (P-prefix mechanism; S-indep, P-dep)
Toks: P0 07c0 (ls0 short, no v0 len) ln6; others c7c0 (ls3ESC) ln11. All fl0000 RAW, dis0, tok2.
Lens decode (S3.10): v0=up-lit, v1=island-match, v2=down-lit. v0=(P-1)+prefix, v1=S-prefix, v2=TOTAL-(P+S). Lit=1+v0+v2. n=20+lit+2+ln.
Prefix (island bytes as lit before match, S-indep): P0 1 (first-byte), P500 1, P1000 3, P2000 7, P3000 12, P4000 12, P6000 9.
Vals: P0S41 v1 extra31 len40=S-1; P500S41 v0 500 v1 40; P1000S41 v0 1002 (999+3) v1 38; P2000S41 v0 2006 v1 34=S-7; P3000S47 v0 3011 v1 35=S-12; P4000S47 v0 4011 v1 35; P6000S41 v0 6008 v1 32=S-9.
C(P)=20+2+ln+(1+v0+v2)+S? Simplifies C=8221/8226/8228/8232/8237/8237/8234. Lit shift = prefix-7 (vs P2000) except P0 extra -5 ln (no v0). Gate holds on actual C(P)-S: all COMP<=8193, all RAW infer>8193.
Why prefix varies OPEN (hash/lazy P-coupling; rep0 should fire at P+1 always yet gated 1..12; non-monotonic 12→9; needs dense P-map + finder model).
(b) extremes: prefix 7 same (S80 v1 73=S-7, S200 v1 193). Linear to S200. No chunking.
(c) E00 S41 RAW (no island match, attempt>thresh). E09==E05 bytes-shape (C8232). c01==c03 RAW bytes identical.
(d) v0 2003+3=2006 prefix7 same; v2 scales (2053/14341). T2=TOTAL+40-S exact. Single-block even 16K. Thresh TOTAL+1 holds.

## Verdict: POS-DEPENDENT formula, GATE-UNIVERSAL thresh, SIZE-UNIVERSAL, LEVEL-SPLIT
Formula T2=8232-S REJECTED universal; T2(P,S)=C(P)-S with C above (P0..6000). Slope -1 universal, intercept P-dep ±. Gate T2>TOTAL+1→RAW holds 41/41 (E05/E09; E00 separate: no-match→RAW).
Domain: TOTAL 4096/8192/16384, P 0..6000, S 10..200, E05/E09. E00 outside (literals-only).
Port-harness rule: MUST NOT hardcode 8232-S or 8193; MUST encode actual + compare per S5.3 (prefix P-coupling shifts ±12, near-edge flips verdicts: P3000/4000 S39/S41, P6000 S39). MAY use TOTAL+1 thresh as heuristic correctness-only, never byte-identity.

## Artifacts
compraw9_enc.c/enc, run9.py/log/stdout, PREDICTED.md/csv (19:00:24/34), MEASURED.csv, TOKDUMP9.py/log/stdout, VERIFY9.py/VERIFY9.log, COMPRAW9.md, work/ (41 .bin +41 .lz +18 det).

## Unresolved
1. Prefix(P) function 1,1,3,7,12,12,9 — non-monotonic, S-indep; need dense P-map 0..8000 step100 + sea-varying to model finder/lazy coupling.
2. P0 ln6 vs ln11 — first-byte interaction fully autopsied here (v0 absent) but P0..10 transition unmapped (when does v0 appear?).
3. RAW attempt sizes inferred via C(P), not directly observed (encoder rejects); need forced-COMP probe (if API allows) or side-channel to confirm T2>thresh.
4. E00 COMP-attempt shape unknown (always RAW here; larger S may COMP? test S200/1000 E00).
5. TOTAL-general beyond 16K (64K multi-block? budget doubling → C breaks; test 64K/1M).
6. Seed-generality of C(P) (seed400 clean 0 3-runs; test seeds 401/402 for prefix stability vs sea-micro interplay).

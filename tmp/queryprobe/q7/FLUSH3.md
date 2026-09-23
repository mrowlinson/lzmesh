# Q7 FLUSH3 — Task 3 done (H1/H2 + bisection). 604/6000 decodes.

## (c) H1/H2 SPLIT (5 bases, all RT-OK, XOR01 full maps)
H1a win43-pub: tol 8/31 (16-19 DIFF + 27D,29D,30S,31S=ib).
H1b my-uc2-n42: tol 5/31 (27-30D + 31S) = Q4c-H1 EXACT repro.
H1c win63-pub e05: tol 22/50 (payload DATA decodes-through + 51S=ib).
H2a R7: tol 4/31 (32-34D + 35S=ib). H2b R8: SAME 4.
UNIVERSAL (5/5): footer/counts EXACT-gate (litc +-1/+-2 REF, tc REF,
m1 2->0/1 REF); ib-low3 SAME.
SPLIT VERDICT: NO H1/H2 class boundary. Q4c "H2 ZERO tolerant" NOT
reproduced: H2a/H2b (same D2/D3 family, adjacent cells R7/R8) show a
3-byte index DIFF window + ib SAME. H1a vs H1b (SAME class/shape,
diff input) have DIFFERENT maps (8 vs 5) -> tolerance is
LAYOUT/instance-dependent (DATA bits decode-through, STRUCTURAL bits
refuse), not class-gated. Q4c-H1/H2 gap = instance artifact of its
two specific blobs. (Q4c-H2's exact R6 base unreproducible: input
bytes outside read-allow; adjacent-cell reproduction stands.)

## (d) R-081 BISECTION (lit edge closed both sides; tok/len/dist edges found)
D1 (k,g): n51: K=4 @g<=2, K=3 @g>=3 (B5's k4-RAW was g=4 spread).
n60: K=5 @any g<=5, K=6 @g<=2. Groupspan CONFIRMED as co-gate.
D2 K(n) g=1: 42:2 45:2 48:2 51:4 55:4 60:6 65:6 70:8. PREDICTS every
Q4a onset (u2:42 u3/4:50 u5/6:58 u8:66 all inside K-flip intervals).
Lit edge bisected per-u AND per-n: CLOSED.
D3 e05 modes census: lcg8: n100 m0002 (lit) -> n200 m0012 (+tok) ->
n400+ m0492 ALL-FOUR (tc72+). tok edge in (100,200]; len/dist edge
in (200,400]. lorem/word: lit-HUF ONLY thru n4000 (tc frozen 8/1,
len frozen 123/64B) — tok-HUF needs token COUNT (lorem tc8 never).
D3b n2047: e01 m0012 tc24 (lit+tok); e05 m0492 tc549 (all-four).
Census tokc-11 tension: my min tok-HUF tc=24 (edge tokc owed D6).
D4 lane periodic u32/48/64: firstCOMP = 59/75/91 = 27+u (joins Q6a
u11/14/26 on 27+u; u4/6/8 on 22+u; u2 special; u1 REPEAT). Break
u8->u11 = fo==bo -> fo>bo framing regime. Sharp 1-step, RT'd.
D5 q7lcg-u8 e05: n62 -> 63B m000a (Q6-win63 SHAPE reproduced with
independent PRNG at SAME n!) + hole n68 + reflip n71 (m0202 dc1).
Oscillation CONFIRMED 5th instance.
OWED D6 (Task 4 ride-along): bisect tok edge (100,200] + len/dist
edge (200,400] in lcg8 (edge tokc/lenc/distc pins S5.5 (13,14]).

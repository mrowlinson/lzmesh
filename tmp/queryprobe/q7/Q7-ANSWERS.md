# Q7-ANSWERS — QUERYPROBE-Q7 packer-gating oracle batch (ORACLE-ONLY)

Owner: cleanroom-re (this session). Wall: ORACLE-RIG lane — fresh
harness (q7/o7.py, written fresh, zero prior-rig reads) dlopening
/usr/lib/libcompression.dylib; selectors {0xE00,E01,E05,E09} as
algorithm ids (S1.2), NULL scratch (S1.6). ENC for minting + DEC for
verdicts. Reads: SPECFINAL-v2 (S1/S2.3/S2.5/S3/S4.1/S5.5/S5.7/App-E),
APPENDIX-H (H1/H2/H10/H11), P1/Q3/Q4/Q5/Q6-ANSWERS, HUF-CENSUS-R1,
REFRESH22-NOTES, GAPLOG-u33, GAPLOG-pack1 (all read_file). NO port/
main/evidence/.c, NO base search — all shapes minted in-q7 (smoke
12/12 incl enc0/enc1 spec vectors, Q4a/Q6a parity cells, win63-e05
byte-identical repro). Writes: q7/ only. No commits.

Oracle decodes: 890 (budget <=6000: MET). Smoke 5 + q7a 45 + q7b 197
+ q7c 227 + q7d 130 + q7d2 4 + q7e 110 + q7e2 95 + q7e3 48 + q7e4 0
+ q7e5 0 + q7e6 29 (enc uncounted per Q3 precedent). UB/nondet: NONE
(0 crashes, 0 timeouts, 0 partials; re-runs identical incl B2/Q6
exact repro + uc2 natives identical n90..110).

## (a) HIGHER-U onset — ANSWERED (table + formula + blowup)

e00 uniform-cycle (Q4a-identical texture), ENC scan + RT'd boundaries:

| u | last RAW n | first HUF n | first-HUF shape |
| 27 | 106 | 107 | m004a 11/97/108 (same as u26) |
| 28 | 106 | 107 | +HOLE 111-113 (island, 2nd e00 family) |
| 30 | 113 | 114 | m004a 11/104/115 |
| 32 | 113 | 114 | m004a (plateau pair) |
| 40 | 130 | 131 | m004a 11/121/132 |
| 48 | 153 | 154 | m004a 11/144/155 |
| 56 | 169 | 170 | m004a 11/160/171 |
| 64 | 186 | 187 | m004a 11/177/188 |
| 96 | 303 | 304 | m000a tc1 lc5 bo15 (len leg RAW) |
| 128 | 447 | 448 | m000a tc1 lc5 bo15 |
| 192 | 1593 | 1594 | m000a tc1 lc5 bo15 |
| 256 | — | NONE<=2000 | all RAW |

Plateau pairs persist (27/28 ~ Q4a 3/4,5/6). u28 island:
107-110H/111-113R/114+H (ntrans=3). u96+ onset shape flips
m004a->m000a (m3 1->0, bo 11->15). Blowup 448->1594 (u128->u192)
= amortization margin (8-log2u)->0 + header growth; u256 (cycle
AND q7lcg-random) never HUFs <=2000/4000.
Dense-island (audit-R21 S5 step-1): e05 u8 + u14 n60..130 =
142/142 COMP non-HUF, ZERO HUF -> dense non-existence on periodic.
T3-4pt: u256 q7lcg n2000/4000 x seeds7/99 x e05/e00 = 8/8 RAW
(Q6 n<=1200 extended to 4000 + e00).
Rule for packer: e00 onset is the K(n) edge (see (d)), NOT a u-only
formula; gate shapes with margin (u14/u28 islands + u96 mode flip).

## (b) C2-vs-C4 TEXTURE mechanism — ANSWERED (k + groupspan gate)

B1 C2-novel (ucycle8,60+R novel) R0..24: ALL COMP m0200, litc 8..32,
never HUF (Q6 extended R16->R24). B2 C2b-cycling: R7/litc15 +
R8/litc16 HUF m0202 47B, R9+ absorb m0000 fixed-39B lic8 (Q6 EXACT
repro). B3 C4-novel (lead12+body30+R): ALL COMP m0000 dc0, litc
13..37, never HUF, NO absorb thru R24. B4 C4-cycling: NO HUF
(litc14..21 RAW), absorb R9-12 fixed-43B lic13 dc1, regrow R13+
(tc3). B6 core-len 40..100+R8: blob frozen 42B lic16 (match eats
core; counts frozen as n grows, extends Q6a to trail textures).
MECHANISM: lit-HUF needs LOW lit-leg k: k=8 flips at litc15 (B2);
k~13 RAW thru litc21 (B4); high-k (8+R, 13+R) RAW thru litc32/37
(B1/B3). dc (0 vs 1) co-varies here, split in (c).
REFINEMENT (B5/D1): k alone insufficient — S3.8 header cost scales
with groups spanned g=popcount(bitmap): n=51 HUFs at k=4 iff g<=2
(same-k g=4 RAW); n=60 K=5 any-g, K=6 iff g<=2. Q6 "k-gate" ->
(k,g) JOINT gate + counts. Packer P3 MUST cost the (k,g) header,
never litc alone (litc=37 RAW attested).

## (c) H1/H2 SPLIT — ANSWERED (no class boundary; instance rule)

5 bases, full XOR01 maps, all RT-OK. Tolerant bytes: H1a win43-pub
8/31 (16-19D + 27D,29D,30S,31S=ib); H1b my-uc2-n42 5/31
(27-30D + 31S) = Q4c-H1 EXACT repro; H1c win63-pub e05 22/50
(payload DATA + 51S=ib); H2a R7 4/31 (32-34D + 35S=ib); H2b R8
SAME 4. UNIVERSAL 5/5: footer/counts EXACT-gate (litc +-1/+-2 REF,
tc REF, m1 2->0/1 REF); ib-low3 SAME.
Q4c "H2 ZERO tolerant" REFUTED as class rule: H2a/H2b (same D2/D3
family, adjacent cells R7/R8) show a 3-byte index DIFF window + ib
SAME. H1a vs H1b (SAME class/shape, diff input) map DIFFERENTLY
(8 vs 5) -> tolerance is LAYOUT/instance-dependent, not class-gated:
DATA bits decode-through (DIFF), STRUCTURAL bits refuse, pads per
S3.3, counts exact. Q4c-H1/H2 gap = instance artifact of its two
blobs. (Q4c-H2's exact R6 base unreproducible — input outside
read-allow; adjacent-cell reproduction stands.)

## (d) R-081 BISECTION COMPLETION — ANSWERED (lit closed; tok/len/dist cut)

Lit edge CLOSED from both sides: D2 K(n) g=1: 42:2 45:2 48:2 51:4
55:4 60:6 65:6 70:8 — PREDICTS every Q4a onset (u2:42 u3/4:50
u5/6:58 u8:66 all inside K-flip intervals). Per-u + per-n views are
the same edge. Test4 lower edge 11..50 (S5.5 OPEN R-081): the
multi-distinct rollback IS the (k,g,n) surface — bisected above.
tok/len/dist edges (lcg8-e05, NEW): tok (20,21]@n175 (m0002->m0012);
len (19,20]@n272 (m0012->m0092); dist (34,35)@n277 (m0092->m0492,
all-four). Modes path m0002->m0012->m0092->m0492. S5.5 (13,14] is
FAMILY-specific (here (20,21], census min tokc=11): counts never
gate, 3rd instance. lorem/word: lit-HUF ONLY thru n4000 (tc frozen
8/1) — tok-HUF needs token COUNT. Lane periodic edges u32/48/64:
firstCOMP 59/75/91 = 27+u (joins Q6a u11/14/26; u4/6/8 on 22+u;
u2 special; u1 REPEAT; break = fo==bo->fo>bo). Sharp 1-step, RT'd.
D5: q7lcg-u8 e05 n62 -> 63B m000a (Q6-win63 SHAPE reproduced with an
independent PRNG at the SAME n!) + hole n68 + reflip n71 m0202:
oscillation 5th instance; gate with margin.

## (e) TAG-11 ROUND-2 — ANSWERED (ACCEPT exists; 2 never-11 ctx)

ACCEPT EXISTS, abundantly: 09/51B bit0/N=2 (AB50/ab50/A50B50/skew2/
A1B): 11 native (ff/fe) + forced-11 DIFF wherever bit0-count
preserved (E6 no-native-11 cell: H1/H2 DIFF); 09/51B bit0/N=1 (uc2
family, NEW regime at 51B, 5 identical cells): 11 NATIVE H1 (ff),
bit0=1 required; 01 p16: 11 native 6/7, REQUIRED (21/21 flips REF);
91 abc: 11 native H2/H3, ACCEPT there (N=3 break elsewhere).
Never-11: p12-ctx MEASURED (02-led, natives all-10, forced-11 7/7
REF; L1-3 pin-10 + L4-L7 {10,01}, extends Q4d to L6/L7). s01
low2/N=1 ctx NOT reproduced (~370 screened, 0 sigs; L0[8]=02 alone
insufficient, confirms Q3 no-factorization) — P1's never-11 stands
P1-only there. Rule: 11 refused ONLY where regime count/form breaks
(s01 {01,10}-only per P1; p12 pin-10/{10,01} per Q7); elsewhere 11
is data-or-native. F1 map DISCARDED (43B blob x 51B geometry).

## Still-OPEN (owed, not findings)

1. Island micro-mechanism (which table-cost step crosses 8n; 5
   families: e00-u14/u28, e05-LCG, +Q6's 2).
2. Census tokc-11 texture (min tok-HUF at tokc=11 < any Q7 edge 21;
   S5.5 (13,14] vs 11 vs 21 unresolved to one surface).
3. Dist-HUF edge texture-dependence (single edge (34,35) lcg8-only).
4. s01-regime input (low2/N=1 unreproduced; P1 never-11 unreplicated).
5. Exhaustive sub-43B proof (Q6 carryover stands).
6. u33 packer-side build (P1-P4 vs Q7 goldens/edges at merge battery).

## Verdict

ANSWERED: (a) higher-u table (107..1594, u256 none) + dense-island
142/142 + T3 RAW<=4000, (b) (k,g) joint-gate mechanism + B1-B4/B6
grids, (c) H1/H2 no-boundary + instance rule + Q4c-H2 refuted,
(d) lit edge closed both sides + tok/len/dist edges (20,21]/19,20]/
(34,35) + lane 27+u law + 63B-shape repro, (e) tag-11 ACCEPT in 4/5
families + p12 never-11 + L6/L7 extension. 890/6000 decodes, 0
crash/nondet. Packer-gating data served: (family,k,g)+margin gate,
exact-shape routing (never edge thresholds), (k,g,n) lit surface +
tok/len/dist edge pins for P3 mode tests.
Files: o7.py, smoke_q7.py, probe_q7a/b/c/d/d2/e/e2/e3/e4/e5/e6.py,
res_q7a/b/c/d/d2/e/e2/e3/e4.txt, FLUSH1-4, Q7-ANSWERS.md.

# Q6-ANSWERS — QUERYPROBE-Q6 Huffman-attack oracle batch (ORACLE-ONLY)

Owner: cleanroom-re (this session). Wall: ORACLE-RIG lane — fresh
harness (q6/o6.py, written fresh, zero prior-rig reads) dlopening
/usr/lib/libcompression.dylib; selectors {0xE00,E01,E05,E09} as
algorithm ids (S1.2), NULL scratch (S1.6). ENC for minting + DEC for
verdicts. Reads: SPECFINAL-v2 (S1/S2.3/S2.5/S5.5/S5.7), P1/Q3/Q4/Q5-
ANSWERS, HUF-CENSUS-R1, REFRESH19-NOTES, OPEN-FIXES (Huffman rows),
GAPLOG-u31/u32, DECISIONS-head (all read_file). NO port/main/evidence
/.c, NO base search — all shapes minted in-q6 (every base RT-verified).
Writes: q6/ only. No commits.

Oracle decodes: 2374 (budget <=6000: MET). Smoke 13 + q6a 1049 + q6b
300 + q6c 389 + q6c2 279 + q6d 75 + q6e 264 + q6e2 5 (enc uncounted
per Q3 precedent; golden-blob saves enc-only). UB/nondet: NONE (0
crashes, 0 timeouts, 0 partials; re-runs identical incl D1 island).

## (a) R-081 edges at e01/e05/e09 — ANSWERED (NOT the e00 table)

Uniform-cycle-u texture (Q4a-identical; e00 parity CONFIRMED u8 n65
RAW71 / n66 HUF67 m004a). e01 == e05 == e09 BYTE-IDENTICAL on all 24
cells (edges + shapes + trails): L1==L5==L9 on periodic (S5.7.b).

| u | last RAW n/B | first COMP n/B | first-COMP shape (all 3 sels) |
| 1 | 21/27 | 22/23 | m0049 tc1 lc1 lic1 dc0 bo12 fo12 (REPEAT) |
| 2 | 22/28 | 23/24 | m0208 tc1 lc0 lic2 dc1 bo13 fo13 |
| 4 | 25/31 | 26/27 | m0248 tc1 lc1 lic4 dc1 bo16 fo16 |
| 6 | 27/33 | 28/29 | m0248 lic6 bo18 fo18 |
| 8 | 29/35 | 30/31 | m0248 lic8 bo20 fo20 |
| 11 | 37/43 | 38/39 | m0248 lic11 bo23 fo28 |
| 14 | 40/46 | 41/42 | m0248 lic14 bo26 fo31 |
| 26 | 52/58 | 53/54 | m0248 lic26 bo38 fo43 |

Single-match parse (tc=1 dc=1 litc=u), lit-RAW (m1=0). RAW->COMP
SHARP (bisected 1-step). first-HUF: NONE <=4000 in ANY cell (coarse
8..608 + 800/1200/2000/4000 extension, all COMP non-HUF). Periodic
never HUFs under L1/L5/L9 — match parse pins litc==u, counts frozen
as n grows. Extends Q4b-C3 (n60/100) to n<=4000, u<=26, 3 sels.
R-081 datum: lit-RAW holds at litc=14 AND litc=26 here (q6a-u14/u26
m1=0) while litc=14 is HUF in D2/D3 — counts alone never gate lit-HUF.
Rule: at e01/e05/e09 the periodic per-u table is RAW->COMP(non-HUF)
only; HUF edges there live on match-defeating textures (b/c/e).

## (b) text-shape classes — ANSWERED (min 76B; L1 beats L5 on lorem)

Minted in-q6 (deterministic): T1 letters-u27, T3 bytes-u256 (seeds
7/99), T2 word-cycle, T4 lorem. All flips RAW->HUF DIRECT (D5 gap
windows 105..113 / 73..74 / 73..83 / 105..109 pure RAW, no COMP).

| tex | e01 firstHUF | e05 firstHUF | e09 |
| T1 | 114/115B m004a tc1 lc1 lic114 dc0 bo11 fo104 | SAME | SAME |
| T3 | none<=264 (ALL RAW, both seeds) | none | none |
| T2 | 75/76B m024a tc1 lc1 lic45 dc1 bo12 fo65 | 75/76B m0002 tc2 lc2 lic41 dc2 bo15 fo65 | =e05 |
| T4 | 84/85B m004a tc1 lc1 lic84 dc0 (L1 zero-match!) | 110/109B m0002 tc8 lc6 lic87 dc7 bo30 fo98 | =e05 |

e05==e09 byte-identical everywhere again; e01==e05==09 on random,
differs on structured text (parse). e01 HUFs EARLIER than e05 on
lorem (84 vs 110): L1 match-miss leaves pure-lit run (lic==n, dc0)
so HUF amortizes sooner; L5's 8 matches shrink the lit leg and DELAY
lit-HUF. Match-finding delays lit-HUF onset on text.
Minimal text-bearing ACCEPTED HUF: T2 word-cycle n=75, 76B, all sels.
T3 (max-entropy u256): RAW at ALL n<=264 AND at 400/600/800/1200, all
sels/seeds (D4 12/12 RAW) — uniform-256 random is permanently RAW
(entropy 8.0/sym + table > 8n always; multi-distinct rollback never
releases). Census "random HUF" cells are LOW-u random (consistent
with litc-12 winners at n56..62).

## (c) litc-threshold sweep at fixed u — ANSWERED (curve + k-gate)

C1 e00 fine sweep (litc==n): u2 HUF@42 / u5 HUF@58 / u8 HUF@66, sharp
1-step, monotonic, match Q4a exactly. u14: NON-MONOTONIC — HUF@75..78,
RAW@79..81 (HOLE), HUF@82+; D1 re-run CONFIRMS deterministic. True
first-HUF u14 = 75/76B (m004a lic75), NOT Q4a's 82 (bisect caught the
upper edge). TIER-rollback oscillation at the amortization boundary.
D2: all other Q4a u's CLEAN single edges at Q4a values exactly (u3/u4
@50, u6 @58, u7 @59, u10 @73, u11 @74, u26 @107). u14 is the lone
bistable u in 1..26. Q4a correction: u14 row only (75, island 75..78,
hole 79..81, upper 82).
C2 novel-trail (ucycle(8,60)+R novel, e05): ALL COMP non-HUF R0..R16,
m1=0, litc 8..24 — D2-flip NOT reproduced with novel trail.
C2b/D3 cycling-trail (trail i%8): R0..R6 COMP (litc..14), R7/litc15 ->
HUF m0202 47B, R8/litc16 HUF 47B, R9+ match-ABSORBED (m0000 tc2 lc2
lic8 dc2 39B fixed; litc 16->8, HUF OFF). MECHANISM: lit-leg DISTINCT
count k (not litc) gates lit-HUF — high-k trail RAW to litc>=24,
low-k trail HUF at litc15. Q4b-D2's R6/litc14 flip (47B, same TIER
point) is a low-k-trail instance (R6 vs R7 = trail-skew detail). S2.9
live: trail>=9 matches back, HUF window closes.
Rule for u33: gate lit-HUF on (parse-family, lit-leg k), never litc
alone. Attested: litc=14 HUF (D2/D3) AND RAW (C2, q6a-u14); litc=24
RAW (C2); litc=26 RAW (q6a).

## (d) HUF x rep-chain — ANSWERED (disjoint zones, no interaction)

D-leg1 e05 run-cores + novel trail R1..20: 60/60 COMP non-HUF, m1=0.
A30: R1-2 m0040 tc2 lc1, R3+ m0000 tc2 lc2 (lic..21). A30B30: m0040
tc3 lc2 R1-2, m0000 tc3 lc3 R3+ (lic..22). A30X2B12: m0000 tc3 lc3/4
(lic..24). Oracle stays COMP (no RAW-veto, no HUF) — rep-chain +
novel trail is a permanent non-HUF zone (high-k lit leg).
D-leg2 (T2-HUF m0002 base + C2bR5 m0200 base): m1-strip 2->0 REFUSE;
litc 41->40/42 REFUSE x2; m1-add 0->2 REFUSE. 4/4 refuse both dirs.
D-leg3 (same HUF+match base, dc=2): tc/lc/lic/dc +-1 8/8 REFUSE —
EXACT-gate holds on match-bearing HUF (extends Q4c-H1 dc0). ib-low3
(|0x07) -> SAME (tolerance holds on L5-shape).
Rule: Huffman changes NOTHING about TRAIL/TC1/TC2 acceptance —
rep parses never emit HUF under trail growth, decode-side HUF<->
non-HUF mutually exclusive. u33 shape-gate keeps (rep-chain)->non-HUF
and (low-k lit-leg)->HUF disjoint; no cross-verdict exists.

## (e) smallest ACCEPTED Huffman emission — ANSWERED (43B / 63B)

Overall min: 43B, e00, n=42 — uniform-u2 (Q4a: m004a tc1 lc1 lic42
dc0 bo11 fo32) AND skewed-u2 k=1..4 AND skewed-u3 k=2..4 (all 43B,
same shape; skew moves u3 onset 50->42 but floor is 42). F2: n41
skewed k1/k2 -> RAW 47B. Floor HOLDS: no HUF below n=42/43B (uniform
+ skewed). Single-outlier (41xA+1xB) HUFs at n=42.
Lane min (e01/e05/e09): 63B — LCG-u8 n62, onset EXACT n=62 in all 6
cells (e01/e05/e09 x s7/s99; RAW@61 F3, HUF@62). m000a tc2 lc2 lic60
dc0 bo12 fo52 (lit-only HUF, dc0). u12: HUF@74 (75B s99) / @76 e01s7
(74B) / @80 e05s7 (80B). No non-HUF COMP in E2 grid (direct flips).
Oscillation GENERAL: post-onset RAW holes e01u8s99@64, e05u8s7@68,70,
e05u8s99@64-70 (e01s7 clean on SAME bytes as e05s7-holed: parse shifts
TIER crossings). 4th family after e00-u14. u33: gate shapes with
margin, never at edge.
u33 GOLDEN TARGET: e05 LCG-u8 seed7 n62 -> 63B lit-only HUF, RT-OK,
fully reproducible (o6.lcg(62,8,7) + enc e05). win63-e05.bin:
m=000a tc=2 lc=2 lic=60 dc=0 bo=12 fo=52 len=63:
013e0000000c003400c0290c8022000002000000ae34bf0a10671e3abedd009
c2a0b421d04e6700779bfb3016353053c343304200a00020002003c000000ff
src62 (62B): 0406040203050206010105030602050201060604040307020500
0701020605060202040303000004070604050606060002010107050301060203
04060506
e00 floor vector win43-e00.bin (skewed-u2 n42 k1, 41xA+1xB):
m=004a tc=1 lc=1 lic=42 dc=0 bo=11 fo=32 len=43:
012a0000000b002000c026090000000002000000010100000800001911110120
4a00010001002a000000ff

## Still-OPEN (owed, not findings)

1. Higher-u e00 onset formula (u>26; Q4b+ carryover stands).
2. R-081 tok/len/dist edges at e01/e05/e09 (Q6 covered lit only;
   census tokc-11 tension untouched).
3. Exact (k, litc, counts) lit-HUF decision surface (Test4 lower edge
   11..50: sampled, not bisected; multi-distinct threshold unpinned).
4. Exhaustive sub-43B proof (floor sampled: uniform + skewed u2/u3;
   other textures unprobed below 42).
5. Island/oscillation micro-mechanism (which table-cost step crosses
   8n; 4 families attested, step unidentified).
6. u33 packer-side work (S3.7+Q4+S3.5+S3.3+S5.6+S5.5 VERDICT vs R-081
   vectors incl 63B/43B goldens; merge-battery oracle cross-legs).

## Verdict

ANSWERED: (a) per-u table e01=e05=e09 (RAW->COMP edges, zero HUF
<=4000 on periodic), (b) text minima (76B T2; L1< L5 on lorem; T3
permanent RAW), (c) litc curve (u14 island 75..78/hole 79..81, Q4a
u14 correction; k-gates-lit-HUF mechanism; match-absorb window),
(d) HUF x rep-chain disjoint (60/60 non-HUF; forges 4/4 + 8/8 refuse;
ib-low3 SAME), (e) smallest HUF 43B global / 63B lane + golden blobs.
2374/6000 decodes, 0 crash/nondet. u33 unblocked: lead with e05
63B lit-only (LCG-u8 s7 n62, dc0 tc2); gate on (family, k) with
margin; expect oracle oscillation at edges.
Files: o6.py, probe_q6a/b/c/c2/d/e/e2.py, res_q6a/b/c/c2/d/e/e2.txt,
win63-e05.bin, win43-e00.bin, FLUSH1-4, Q6-ANSWERS.md.

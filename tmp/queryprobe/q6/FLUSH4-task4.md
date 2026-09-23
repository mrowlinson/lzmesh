# Q6 FLUSH4 — task4 (d) HUF x rep-chain + (e) smallest-HUF DONE

Spend: q6d 75 + q6e 264 + q6e2 5 = 344 dec. 0 crash/nondet.
Grand total: 2374/6000. Golden blobs saved (enc-only, 0 dec).

## (d) HUF x rep-chain — ANSWERED (no interaction; disjoint zones)

D-leg1 (e05, run-cores + novel trail R1..20): 60/60 COMP non-HUF,
m1=0 throughout. A30: R1-2 m0040 tc2 lc1 lic2-3, R3+ m0000 tc2 lc2
lic..21. A30B30: m0040 tc3 lc2 R1-2, m0000 tc3 lc3 R3+ (lic..22).
A30X2B12 (TC2-live-ish): m0000 tc3 lc3/4, lic..24. NO HUF at any R.
Oracle stays COMP (never RAW-veto, never HUF) — rep-chain + novel
trail is a permanent non-HUF zone (high-k lit leg, cf C2).
D-leg2 (T2-HUF e05 n75 m0002 fo65): m1-strip 2->0 REFUSE; litc 41->40
REFUSE, 41->42 REFUSE; C2bR5 m1-add 0->2 REFUSE. Mode/count forges
refuse BOTH directions (4/4).
D-leg3 (same base): tc/lc/lic/dc +-1 8/8 REFUSE — EXACT-gate holds on
HUF+match (dc=2; extends Q4c-H1 dc0). ib-low3 (|0x07) -> SAME
(tolerance holds on L5-shape).
Rule: Huffman presence changes NOTHING about TRAIL/TC1/TC2
acceptance — rep parses never emit HUF under trail growth, and
decode-side HUF<->non-HUF are mutually exclusive (forges refuse).
u33 shape-gate keeps (rep-chain)->non-HUF and (low-k lit-leg)->HUF
disjoint; no cross-verdict exists.

## (e) smallest ACCEPTED HUF — ANSWERED (43B global / 63B lane)

E1 e00 skewed: min HUF 43B = Q4a uniform floor, NOT beaten. u2 n42
k=1..4 + u3 n42 k=2..4 ALL 43B m004a tc1 lc1 lic42 dc0 bo11 fo32
(same shape as uniform; skew moves u3 onset 50->42 but floor is 42).
F2: n41 skewed k1/k2 -> RAW 47B. Floor HOLDS: no HUF below n=42/43B
(uniform + skewed).
E2 low-u random: min 63B — LCG-u8 n62, ALL of e01/e05/e09 x s7/s99
onset EXACT n=62 (RAW@61, HUF@62; F1 e09=63B =e05 =e01; F3 n61 RAW).
m000a tc2 lc2 lic60 dc0 bo12 fo52 (lit-only HUF, dc0!). u12: HUF@74
(75B, s99 both sels) / @76 e01s7 (74B) / @80 e05s7 (80B). Higher u ->
later onset (table cost). NO non-HUF COMP anywhere in E2 (direct flips).
Oscillation GENERAL: post-onset RAW holes in e01u8s99@64, e05u8s7
@68,70, e05u8s99@64-70 (e01s7 clean on SAME bytes as e05s7-holed:
parse shifts TIER crossings). 4th instance family after e00-u14.
u33 GOLDEN TARGET (first e01/e05/e09 lit-only HUF): e05 LCG-u8 seed7
n62 -> 63B. Blobs: win63-e05.bin (hex in Q6-ANSWERS) + win43-e00.bin
(e00 floor). Fully reproducible: o6.lcg(62,8,7) + enc e05. RT-OK.
Text min (b): 76B T2-n75 (all sels) — NOT the u33 lead; random-u8
63B is smaller and simpler (dc0, tc2).

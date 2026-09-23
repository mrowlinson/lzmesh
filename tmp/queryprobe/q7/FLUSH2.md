# Q7 FLUSH2 — Task 2 done (higher-u + C2/C4). 247/6000 decodes.

## (a) HIGHER-U onset e00 (ucycle, ENC scan + RT'd boundaries)
u27:107 u28:107+hole111-113 u30:114 u32:114 u40:131 u48:154 u56:170
u64:187 | u96:304 u128:448 u192:1594 | u256:NONE<=2000.
Plateau pairs persist (27/28 like Q4a 3/4,5/6). u28 = 2nd e00 island
family (107-110H/111-113R/114+H). u96+ onset shape flips m004a->m000a
(tc1 lc5, len leg RAW, bo15). Blowup u128->u192 (448->1594) =
amortization margin (8-log2u)->0 + header growth. u256 random AND
cycle: no HUF <=2000/4000.
Dense-island (audit S5): e05 u8 + u14 n60..130 = 142/142 COMP
non-HUF, ZERO HUF -> dense non-existence (grid-relative upgraded).
T3-4pt: u256 q7lcg n2000/4000 x seeds7/99 x e05/e00 = 8/8 RAW.

## (b) C2-vs-C4 MECHANISM (all RT-OK)
B1 C2-novel R0..24: ALL COMP m0200, litc 8..32, never HUF (Q6 ext).
B2 C2b-cycling: R7/litc15 + R8/litc16 HUF m0202 47B, R9+ absorb
m0000 fixed-39B lic8 (Q6 EXACT repro).
B3 C4-novel (lead12+body30+R): ALL COMP m0000 dc0, litc 13..37, never
HUF, NO absorb thru R24 (trail never matches back).
B4 C4-cycling: NO HUF (litc14..21 RAW), absorb R9-12 fixed-43B lic13
dc1, regrow R13+ (tc3).
B6 core-len 40..100+R8: blob frozen 42B lic16 (match eats core).
MECHANISM: lit-HUF needs LOW lit-leg k: k=8 flips at litc15 (B2);
k~13 RAW thru litc21 (B4); high-k (8+R, 13+R) RAW thru litc32/37
(B1/B3). dc (0 vs 1) co-varies, not yet split (owed: B7 below).
B5 e00 fixed-n k-sweep: n=51 HUF iff k<=3; n=60 HUF iff k<=4 (sharp).
SURPRISE: Q4a-u4 (vals 0..3) HUFs at n=50 but kcycle k=4 (vals
11/48/85/122) RAW at n=51 -> symbol SPREAD matters: S3.8 header cost
~ used=8*popcount(bitmap groups): {0..3}=1 group vs 4 groups.
OWED B7 (Task 3): same-k different-groupspan sweep (step1 vs step37
vs step64) to pin (k,g) joint gate + dc-split pair.

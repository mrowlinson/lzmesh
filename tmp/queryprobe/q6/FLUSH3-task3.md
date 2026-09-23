# Q6 FLUSH3 — task3 (b) text + (c) litc sweep DONE

Spend this flush: q6b 300 + q6c 389 + q6c2 279 = 968 dec. 0 crash/nondet.
Running total: 13 + 1049 + 968 = 2030. Remaining ~3970.

## (b) text-shape minima — ANSWERED

All RT-OK. RAW->HUF DIRECT (D5 gap windows pure RAW, no COMP between).

| tex | e01 firstHUF | e05 firstHUF | e09 firstHUF |
| T1 letters-u27 | 114/115B m004a tc1 lc1 lic114 dc0 bo11 fo104 | SAME | SAME |
| T3 bytes-u256 | none<=264 (ALL RAW) | none | none |
| T2 word-cycle | 75/76B m024a tc1 lc1 lic45 dc1 bo12 fo65 | 75/76B m0002 tc2 lc2 lic41 dc2 bo15 fo65 | =e05 |
| T4 lorem | 84/85B m004a tc1 lc1 lic84 dc0 (L1 no-match!) | 110/109B m0002 tc8 lc6 lic87 dc7 bo30 fo98 | =e05 |

- e05==e09 BYTE-IDENTICAL everywhere again. e01==e05==e09 on random
  (T1/T3); differs on structured text (T2/T4 parse).
- e01 HUFs EARLIER than e05 on lorem (84 vs 110): L1 match-miss leaves
  pure-lit run (dc0, lic==n) so HUF amortizes sooner; L5's 8 matches
  shrink the lit leg and DELAY lit-HUF. Match-finding delays lit-HUF.
- Minimal text-bearing ACCEPTED HUF: T2 word-cycle n=75, 76B (all sels).
- T3 (max-entropy u256): RAW at ALL n<=264 (both seeds, all sels) AND
  D4: still RAW at 400/600/800/1200 all sels. Uniform-256 random is
  permanently RAW (entropy 8.0/sym + table overhead > 8n always;
  multi-distinct rollback never releases). Census "random HUF" cells
  must be LOW-u random (consistent: litc-12 winners n56..62).

## (c) litc sweep at fixed u — ANSWERED

C1 e00 fine sweep (litc==n): u2 HUF@42 / u5 HUF@58 / u8 HUF@66 —
all sharp 1-step, monotonic, match Q4a exactly.
u14: NON-MONOTONIC — HUF@75..78, RAW@79..81 (HOLE), HUF@82+.
D1 re-run CONFIRMS deterministic. True first-HUF u14 = 75/76B
(m004a tc1 lc1 lic75 dc0), NOT Q4a's 82. TIER-rollback oscillation
near the amortization boundary (table-cost step vs 8n line).
D2: all other Q4a u's CLEAN single edges at Q4a values exactly
(u3/u4@50, u6@58, u7@59, u10@73, u11@74, u26@107). u14 is the
lone bistable u in 1..26. Q4a correction: u14 row only.
C2 novel-trail (ucycle(8,60)+R novel bytes, e05): ALL COMP non-HUF
R0..R16, m1=0, litc 8..24. D2-flip NOT reproduced with novel trail.
C2b/D3 cycling-trail (same core, trail i%8): R0..R6 COMP (litc..14),
R7/litc15 -> HUF m0202 47B, R8/litc16 HUF 47B, R9+ match-ABSORBED
(m0000 tc2 lc2 lic8 dc2 39B fixed, litc collapses 16->8, HUF OFF).
MECHANISM: lit-leg DISTINCT count k (not litc) gates lit-HUF —
high-k trail RAW to litc>=24, low-k trail HUF at litc15. Q4b-D2's
R6/litc14 flip (47B, same TIER point) is a low-k-trail instance;
off-by-one R (R6 vs our R7) = trail-skew detail. + S2.9 live demo:
trail>=9 matches back, HUF window closes.

Rule for u33: gate lit-HUF emission on (parse-family, lit-leg k),
never on litc alone. litc=14: HUF (D2/D3) AND RAW (C2, q6a-u14)
attested. litc=24: RAW attested (C2). litc=26: RAW attested (q6a).

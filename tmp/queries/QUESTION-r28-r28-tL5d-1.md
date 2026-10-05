# QUESTION-r28-r28-tL5d-1 (SHIP-tip follow: T1 SFX op-cut spec price + T2 acc_put_l0 warmed-lean bed)

lane: r28-r28-tL5d | base fdd6327ba (SHIP tip, dec 5a147a81 merged) | blocks: T1 vehicle call + T2 rig pre-reg.
need: black-box/static beds on SHIP-tip tree, ZERO Air timing (memo -S + counts only):
(a) T1: price 2 spec'd SFX constructions on tip-PGO comp_block (own T0): F1 mask+dist fold
`suffix=(u32)(w64>>ssh)&((1u<<sb)-1); d=(8<<sb)+low3+8*suffix-7` fused as
`t=(8<<sb); d=t+low3+(((u64)(w64>>ssh)<<3)&(t-8))-7` — my reading: INVALID, breaks
sb>=29 wrap (base==0 arm; fused mask 0xFFF..F8 wrong). confirm INVALID-or-valid + -S delta.
F2 double-shift extract `(u32)((w64>>ssh)<<(32-sb))>>(32-sb)`: my count 4v4 (lsr+sub+lsl+lsr
vs lsr+lsl+sub+and) + serial-after-load => neutral-to-slower. confirm + -S delta.
(b) T1 floor re-confirm on tip: per-site SFX op budget (extract+window+ld64+shift+mask+dist)
in tip-PGO -S + verdict: any remaining cut above floor (name it or close T1 no-vehicle).
(c) T2: acc_put_l0 warmed-lean bed: m8 ctab loop (enc L9477) per-put -S op budget tip-PGO
+ uacc[8]/pos[8] reg-pressure/spill census + warmed-vs-cold delta mechanism (which of
I-cache/BP/D-cache moves, counts) on gate-corpus L0 blocks. verdict: warmed-lottery
priceable (>=5-plausible) or micro.
tried: R27 T2 closed NO-VEHICLE (sfxprice1: mask-table +11/+2ld ALU-floor, DO-NOT-BURN;
decleg1: WINMISS 0/15, MC/ESC micro, PGO fully flattened; ANSWER-r27-tL5d-1-FORMAL:
shape EXHAUSTED, algorithmic-op-only). first-hand tip re-read: 3 SFX sites (dec
L2550/L2914/L3197) + dist L375 (wrap arm sb>=29) + put_l0 L9303 + m8 loop L9477.
T2 rig pre-reg: warmed k=7 banked recipe verbatim on L0 put path; falsifier = run-parity +
drop-1 directional; verdicts non-binding until gate. prize bar >=5 SEP + 0 slower.
exhibits: DROP-r27-tL5d-t2verdict1 + DROP-r27-memo-sfxprice1 + DROP-r27-memo-decleg1 +
ANSWER-r27-tL5d-1-FORMAL + DROP-r27-memo-duall01 (put_l0 262K/524K hottest L0 fn).

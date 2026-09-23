# CKPT-02 — sweep done, T2 table + 15/16 edge confirm
- sweep 20/20 ok ret0, el 0.3-0.5s, slide 0x4bbc000 hdr, x23fail 0
- p1..15: A 0, B_c15=1 (p:1), B_T3=1 B_T1=1 B_c7=1; B_T2=1 p1..7, 0 p8..15
- p16..20: A 0, B_c15=1 (p:1 blocked), B_T3/T1/c7/T2 0
- matches IDXHIST3 (1..17), extends 18/19/20 blocked
- T3=T1=c7 holds sweep-wide; T2 = <=7 subset
- next: bound 32 (13..20 x sizes) for size-invariance

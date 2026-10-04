# DROP-r21-tL9-dust1-ADD1 (split-fusion KILLED: lookahead 32082/32083, recompute loses)

lane: r21-tL9 | rig: NVME shape/enc-fusion.c (warn0, EXACT 79169).
numbers (text-L9/encode): iters 32083 / litcut 0 / lookahead 32082.
math: fused = +N x tok_esc recompute (~15-25cy, esc1-class) vs -N x (8B write + 12B L2 reads ~5-10cy).
lookahead fires every iter => net +10-15cy x 32K = +3-5% SLOWER. P17 S-ESC arrays stand (correct tradeoff).
verdict: split-fusion KILLED. dust space FULLY priced ( dust1 OPEN item closed): nothing >=0.7 anywhere.
R22 seeds from this lane: mblk-copies ~0.4 (risky) + M1-inherit (mL9's) + policy ruling.
consumes: DROP-r21-tL9-dust1 (OPEN item) | enc.c h3_split (S-ESC comment corroborated).

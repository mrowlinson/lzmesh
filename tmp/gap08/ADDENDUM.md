# GAP-08 ADDENDUM — u32 wrap (pred BEFORE probes, after L2 28/30)
Finding: L29max (d=8589934599 sb30 suf1) ACCEPT 2003, L31mid (d=17179869185 sb31 suf1) ACCEPT 2003.
Both pred REJECT. Hypothesis: decoder distance uses u32, (8<<sb) for sb>=29 wraps to 0 mod 2^32.
d' = (low + 8*suf - 7) mod 2^32. Small suf => small d' => C13-legal => ACCEPT.
Pred deck 6 cells, small carrier T-ALLA ds=2003 bytes=2001. ACCEPT iff 1<=d'<=2001.

W29s1l0 sb29 low0 suf1 symE8. d64=4294967297. d'=1. pred ACCEPT 2003 all-41.
W29s1l1 sb29 low1 suf1 symE9. d64=4294967298. d'=2. pred ACCEPT 2003 all-41.
W29s0l7 sb29 low7 suf0 symEF. d64=4294967296. d'=0. pred REJECT 0 (C13 d==0).
W30s1l0 sb30 low0 suf1 symF0. d64=8589934593. d'=1. pred ACCEPT 2003 all-41.
W31s2l0 sb31 low0 suf2 symF8. d64=17179869193. d'=9. pred ACCEPT 2003 all-41.
L29maxFIX sb29 max d=8589934584 symEF suf536870911. d64=8589934584. d'=4294967288 (>2001).
 pred REJECT 0. (Original L29max d=8589934599 was sb30 mislabel, VOID + wrap evidence.)
Census pred: 4 ACCEPT (W29s1l0,W29s1l1,W30s1l0,W31s2l0), 2 REJECT (W29s0l7,L29maxFIX).
Bytes: ACCEPT all-41 len 2003 (d' small, prefix all-A). REJECT ret 0.

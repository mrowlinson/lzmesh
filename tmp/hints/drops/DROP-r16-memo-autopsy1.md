# DROP-r16-memo-autopsy1 (T2+S4 pricing autopsy PRELIM: data-chain mispriced as predicted-br)

memo: r16-memo | base: stack e4cc8936 -> ship c5ed7082 (R15 land tip) | beds: 3 loopers warn 0 + 2 census variants + asm (NVME-built; tables+patcher in tmp/r16memo/).
read: LANE-R15-PARENT sec1/8, LANE-R15-TL1 sec1/3, ANSWER-r15-tl1-1 PRELIM+ADD1, DROP-r15-memo-t2fuse.

## verdict: miss cause FOUND (model error, not noise)

Priced +0.3-0.5 (T2 skeleton 69K predicted-br = 1.5% x H4 floor 0.1-0.2, S4 by analogy).
Realized ~+3.2 (cross-run 7.9-4.7, in-band bases). Factor 6-10x.
Cause: the cut is a DATA-CHAIN + memop cut priced as predicted-br:
69K sb_of chains/rep (serial add+clz+2sub+2csel on loaded dist, ~5c)
were folded into the br denominator and H4-discounted to ~zero. Chains
materialize ~1.0, never 0.1-0.2. Same class as H5 (2nd miss): fetch-floor
applied outside fetch-bound code (T2 lives in h3_probe stream code).

## counts (per rep; -n 3 runs, /4; bytes recon EXACT all cells)

DELETED (stack): S3-T2 34626 iters / 34524 sb_of; S4-walk 34626 iters /
34524 sb_of / 34524 sbb stores; S6-T2 0/0 (dead all cells).
ADDED (ship): 34524 fused accumulates (bitc[dslot%8]+=sb); S4 memo-path
5 entries x distc (34524 dsym>>3 stores); stock fallback 0 (memo 100%).
Net/rep: -69K sb_of chains, -69K loop iters (S4 walk -> cheaper distc
loop), -34.5K sbb stores +34.5K shift-stores, +200 word copies (8x5x5).
Cross-cell: cut ~constant (tL5 32266 / tL9 31839 / mL1 5137 NEW) while
rep cost grows => gain dilution L1>L5>L9 CONSISTENT with fixed-cut model.

## asm (cc -O2, recon EXACT vs tl1 LANE: file 77094->77036 = -58)

h3_probe 990->947 (-43, clz 2->1: T2 instance gone, inlined 0 bl) /
p16 702->789 (+87) / h3_multi 1561->1572 (+11) / u37_build 3375->3262
(-113). Regions sum -58 EXACT: all movement inside 4 touched fns.

## rule-2 amendment (N5-style datum #2)

Split every priced cut into br / chain / memop legs FIRST. Predicted-br
legs take H4 floor; data-chain legs (sb_of-class: serial arithmetic on
loads) price ~1.0 x chain-latency; memop legs by traffic. Never fold
chains into the br denominator. Re-checks owed: S4-thread +0.15-0.3
analogy (same misclass), mL9 drain +0.5-1.0 call-cost (call-cost ok,
chain-free).

## pending

xctrace branch+l1d stack-vs-ship A/B (tL1) for br/ld/st ground truth:
QUEUED post-tL9-PMU-RELEASE (serial obeyed). No memo Air need.

# HINT-R2-DEC (B1 closed + L0 guard gap + stage model, post-P10 decode)

CONSUMES: P9/P10-SYMDEC (bets stand, numbers now bedded) + P7-HOTSPOTS
(H1 sym-whale reconfirmed with new shares) + P22-PMU (whale context).
TARGET: r2-decode V1 u32-peek + word-buffer + L0. Box local, ZERO
timing. BEDS: tmp/r2memo/{mkdec.py,census-dec.c,census-port.tsv,
census-orc.tsv} on lanes/r2-memo. GATES: 12/12 census bytes ==
corpus; oracle repro == matrix; cross-decode 3/3 (first bed).

## 1. B1 census (ANSWER-r2decode-1 carries the table)

Mean main bits/sym: text-L1 4.70 / L5 5.02 / L9 5.02; mixed-L1 6.74
/ L5 6.17 / L9 6.88; meta 1.78-2.02. Refill (64b hold): 9-14 syms
main, 32-36 meta. Lanes ~uniform (skew <=14). Text len mass bimodal
(2+6); mixed mass at 6/8 (L9 48%@8). Oracle transfer: mixed DIV
census == port to <=3 syms/<=8 bits — bed on port bytes.

## 2. L0 GUARD-COVERAGE GAP (the open wound)

Unchecked share: 99.9% on all 6 L1/L5/L9 cells — but 42.2% text /
53.6% mixed on L0. Cause: L0 = single fat substream/block (5.4k
syms/lane vs ~2.2k unchecked budget); L1/L5/L9 = 3-20 thin
substreams (budgets cover). u32-peek/hoist wins cover HALF the L0
syms only. FIX SHAPES (lane prices): per-lane re-guard inside fat
substreams (mid-loop budget refresh — same proof, 2nd window), or
L0-only word-buffer (refill branches amortize where guards don't).
Staged drill (memo on ASK): per-substream (count,used,npre) audit.

## 3. Stage model (ANSWER-r2decode-2 carries counts)

Substreams/decode 9-20 (x33 premise KILLED — re-key all budgets).
Sym-loop tops text clearly (645k vs 581k op-proxy); on mixed,
materialize races it (1.0-1.1x) — lane profile breaks the tie.
Build = 7-15% of sym-loop ops (never the whale). si mix: si2 (lit)
always; si0/1/3 vary by cell (table in A2). L0 = lit-stream only
(tokens 4-6, matchB 0).

## ORDER

1. S1 u32-peek (99.9% scope L1/L5/L9; FAIL-parity B4 gates).
2. L0 guard drill (gap above) before claiming L0 wins.
3. Word buffer with refill rates from sec1 (7-11% refill-branch).
4. Mixed materialize only if lane profile confirms the race.

NEEDS: N1 FULL+FAIL-parity gate on every reader variant (lane).
N2 Air medians adjudicate. Staged: lanes_parse/lit-copy counters,
per-block split, sample(1) triangulation.

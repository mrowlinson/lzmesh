# DROP-r20-memo-losskip1 (lo-skip LIVENESS: CLOSE, text-L9 DIVs, 26 consumes/rep)

memo: r20-memo | rigs: loop_loskiptag (tag-watch: 69 sites, warn0,
EXACT 79169/b022) + loop_loskip (skip variant: 8 loops, warn0).
base H9 3fec8aa3. n=3enc flagship (per-rep /3).

## tag census (text-L9): 243 EXACT, all legs

lotot 32083/rep/leg, losame 31840, tagged (non-same) 243/leg
(R19 31840/32083 corroborated EXACT). total tagged 729/rep.

## consumes (tagged-slot query loads; 3enc => /3 per-rep)

r0-h1 33 (11/rep), r1-h1 24 (8), r1-h2 15 (5), r0-h3 3 (1), r1-h3 3
(1). TOTAL 78/3 = 26/rep (3.6% of tagged). all other sites ZERO:
slot_best stock 3, h1only, o4a/b, C1 3, trh 3. (stock legs ~0 on
flagship: r0/r1 fast paths serve ~all queries under r1-contract.)

## soundness verdict: CLOSE (flagship DIV vetoes, no FULL needed)

loop_loskip (unconditional span_lo skip, all 8 span loops):
text-L9 DIV (m0=79171 vs 79169, ck differs); tL5/tL1/mL9/mL5/mL1
ALL EXACT (pins match). same-valued skips are no-ops => the DIV is
caused by the 243 non-same (consumed 26x/rep via r0/r1). the `continue`
skips nothing else behavioral (loop bodies = pure loads/hashes +
stores; run-arm isrun check pure; L1 mx_link skip EXACT).
asymmetry note: non-same consumed ONLY on text-L9 (text queries WIN
73-76% and reach the values; mixed queries die at range 84-90%).
mixed-only skip analyzed + REJECTED (no sound runtime gate distinguishes
inputs; FULL textlike cells would DIV; vehicle must hold all cells).
coverage: 6 flagship cells (1 DIV vetoes); FULL-span moot (flagship-
decisive per Q2 rule). lo-skip family CLOSED.

## consumes

QUESTION-r20-tL9-1 Q2 (CLOSED) | ANSWER-r19-tL9-1 (243 + pmok-refute;
collisions-consumed prior CONFIRMED) | DROP-r19-mL9-qcensus1 (win-rate
asymmetry mechanism) | DROP-r20-memo-peekmix1 (r0/r1 fast-path context).

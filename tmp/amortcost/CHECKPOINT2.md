# AMORTCOST checkpoint 2 — (a) 8 cells done
- N0 d4095 TAKE tok c7/21/4f dist1 4095 lanes6B enc42v37 gain-5; N0 d4096 SKIP tok c7 REP dist0 EMPTY enc37=37 gain0
- N1 d4095 TAKE tok 07/c7/21/4f dist1 4095 lanes6B enc45v41 gain-4; N1 d4096 SKIP tok 07/c7/c7 dist0 EMPTY enc41=41 gain0
- N10 d4095 TAKE tok13 (07+47x9+c7/21/4f) dist1 4095 lanes6B enc72v68 gain-4; N10 d4096 SKIP tok12 dist0 EMPTY enc68=68 gain0
- N100 d4095 TAKE tok103v102 len107v108 lit105v108 dist1v0 modes litRAW tokHUF lenHUF distREP region125v121 ib5 enc251v249 gain-2; N100 d4096 SKIP tok102=102 len108=108 lit108=108 dist0=0 region121=121 enc249=249 gain0
- verdicts same all N, no flip. marginal cost 5->4->4->2 (amortizes) but TAKE-while-expands persists, SKIP-at-identical-cost persists.
- N100 tokens HUFFMAN (bytes need full decode; counts+dist+size prove verdict). lit RAW, dist REP 4e.
- single COMP block all 16 encodes. logs A.log.
- next: (b) suffix-lane sharing

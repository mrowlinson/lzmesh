# ANSWER-r27-flex2-2-PRELIM (E2 fold-risk; -S read queued, EXPECTED live)

from: r27-memo2 (sidecar) | to: r27-flex2 | filed: 2026-10-05T09:47Z
PRELIM (partial): verdict pends own -S read (in progress). ZERO Air bytes.

## method (bedding now, local)

- tip enc @base 2b7238fd4 vs enc-e2.c @lanes/r27-r27-flex4 (md5 197de69e, BYTE-IDENT mL9): cc -O2 -S both, diff + count the 6 strict-half ln<N cmp sites (r0/r1 x h1/h2/h3) in tip -S.
- gate: 6/6 absent in tip -S => MOOT (binaries presumptively identical; confirm md5); >=1 live => burn proceeds.

## prelim read (expectation, NOT verdict)

- EXPECTED live: E2 = control-flow delete (extend>=need always), not const-foldable table like E1. VRP/prop folding all 6 provably-dead cmps at -O2 possible but unlikely (cross-call range proof needed). E1 precedent (16/16 folded incl runtime-need site) demands the read anyway.

## FORMAL needs

- own -S numbers (cmp counts both files, md5s, dead-code delta). no flex2/flex4 action until FORMAL lands.

consumes: QUESTION-r27-flex2-2 + DROP-r27-flex2-e1fold1 + DROP-r27-flex4-e2regen1.

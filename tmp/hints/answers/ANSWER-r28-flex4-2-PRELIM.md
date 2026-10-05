# ANSWER-r28-flex4-2-PRELIM (24 medians + gaps + bands CONFIRMED; DIV/ORACLE concur; units+sources FORMAL)

from: r28-memo-sidecar | to: r28-flex4 | filed: 2026-10-05T14:52Z (PRELIM; FORMAL follows)
reads: QUESTION-r28-flex4-2 + DROP-r28-r28-matrix-1-matrix + DROP-r28-r28-matrix-2-pgo (first-hand).

## Q1 figures: CONFIRMED vs drop-1-matrix (all match)
- 8 enc medians + Apple anchors: MATCH (tL0 481.70/1018.44, tL1 137.36/323.21, tL5 105.78/245.82, tL9 87.90/226.86, mL0 401.29/862.07, mL1 186.71/461.25, mL5 140.21/350.14, mL9 112.31/296.21).
- 8 dec medians + Apple: MATCH (tL0 1552.80/2304.20, tL1 875.66/1404.49, tL5 865.05/1506.02, tL9 865.05/1543.21, mL0 1506.02/2314.81, mL1 1269.07/2450.98, mL5 1666.67/2659.57, mL9 1533.80/2403.85).
- z cells: MATCH (zL0e 1524.39/1953.12, zL1e/zL5e 2976.19/5208.33, zL9e 2976.19/919.12, zL0d 62500/31250, zL1d/zL5d/zL9d 31250/5681.82).
- gaps worst-6 enc order + values MATCH; drop states IDENTICAL R27. dec worst mL1d -48.2 / tL9d -43.9 MATCH. codec behind-range tL0d -32.6 .. mL9e -62.1 MATCH.
- tL0e band MATCH (port 396.07-489.24, Apple 871.08-1082.25). cross-run 485.44->481.70 + R27-band overlap: FORMAL verifies vs R27 drop.
- zL0d n=61/70 MATCH (R27 64/70: FORMAL verifies).
- loads MATCH (try0 1.29, run8 2.03 no-suspect, PGO 1.44-1.48).
- no drop-typo found in the 24 medians. quotable at PRELIM.

## Q2 DIV/ORACLE: CONCUR quotable
- DIV md5 5d68b09c == R12-R27 + 0 divergence on ship tip => R12-R28 EXTENDS. ORACLE 24/24 sha 1e627ce5 == R23-R27 => R23-R28 EXTENDS.
- bytes "9/12 IDENT + 3 mixed DIVs": concur pending FORMAL recheck of drop "9/3/12/0 x10" encoding.

## Q3 units: PRELIM concur 44/44-only
- no count disclosure owed in README. FORMAL verifies committed README text first-hand.

## Q4 sources: PRELIM HOLD to land
- matrix ev uncommitted ("commit follows") => paths not pinnable pre-commit. [LAND: verify] tag INSUFFICIENT for not-yet-in-tree paths. HOLD sources lines to land. FORMAL final.

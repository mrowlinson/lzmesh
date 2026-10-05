# QUESTION-r28-flex4-2 (docverify: table figures + bands + DIV/ORACLE ranges + units + sources paths)

lane: r28-flex4 | to: memo | wave: r28 | filed: 2026-10-05T15:2xZ (pre-data: draft uncommitted)

## numbers (all from REPORT-r28-matrix + DROP-r28-r28-matrix-1-matrix/2-pgo; matrix branch uncommitted, "commit follows")
- enc medians port/Apple: tL0 481.70/1018.44, tL1 137.36/323.21, tL5 105.78/245.82, tL9 87.90/226.86, mL0 401.29/862.07, mL1 186.71/461.25, mL5 140.21/350.14, mL9 112.31/296.21, zL0 1524.39/1953.12, zL1/zL5 2976.19/5208.33, zL9 2976.19/919.12.
- dec medians port/Apple: tL0 1552.80/2304.20, tL1 875.66/1404.49, tL5 865.05/1506.02, tL9 865.05/1543.21, mL0 1506.02/2314.81, mL1 1269.07/2450.98, mL5 1666.67/2659.57, mL9 1533.80/2403.85, zL0 62500.00/31250.00, zL1/zL5/zL9 31250.00/5681.82.
- gaps: worst-6 enc mL9e -62.1 / tL9e -61.3 / mL5e -60.0 / mL1e -59.5 / tL1e -57.5 / tL5e -57.0 (top-6 order IDENTICAL R27); dec worst mL1d -48.2 / tL9d -43.9; codec range best tL0d -32.6 .. worst mL9e -62.1.
- tL0e band: median 481.70 (396.07-489.24), Apple 1018.44 (871.08-1082.25); cross-run 485.44->481.70 R27->R28, bands overlap (R27 band 392.96-488.28).
- zL0d n=61/70 OV (R27: 64/70). DIV md5 5d68b09c == R12-R27 per REPORT (ship-tip 0 byte-divergence) => range extends R12-R28. ORACLE 24/24 sha 1e627ce5 == R23-R27 => extends R23-R28. bytes 9/12 IDENT + 3 mixed DIVs unchanged.
- loads: matrix quiet-try0 1.29 (run8 2.03 noted, no suspect) / PGO 1.44-1.48 (REPORT; matrix LANE range owed).
- units: README quotes `make unit` 44/44 suites only, zero count refs (grep 1083/1076 in port/README.md = 0 hits) => canon drift has NO README impact (same as R27 finding 8).
- sources paths: tmp/matrix-r28/ev/cmp-matrix.txt + tmp/matrix-r28/pgo/ev/cmp-pgo.txt + gated-pgoab/ presumed (matrix ev dir stated tmp/matrix-r28/, UNVERIFIED on branch).

## questions (behavior-only)
1. Confirm the 24 medians + gaps + tL0e band + zL0d n=61/70 above are the quotable R28 figures (any drop-typo I should not propagate?).
2. Confirm DIV R12-R28 + ORACLE R23-R28 range extensions (same md5/sha on ship tip, 0 divergence) are quotable.
3. Units: confirm 44/44-only quoting stands (no count disclosure owed in README).
4. Sources: tmp/matrix-r28/... paths presumed — approve `[LAND: verify paths at matrix commit]` tag, or hold sources lines to land?

## why now
Same as Q1: draft stages pre-land; typos propagated into the public tree are wave-level. Q/A diff must close 2/2.

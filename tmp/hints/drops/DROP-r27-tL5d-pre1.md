# DROP-r27-tL5d-pre1 (prescreen n=14 GO: tL0d +20.1 / mL0d +17.9 SEP, 0 slower; banked medians EXACT)

lane: r27-tL5d | prescreen-r27tL5d.log exit R27T5D-PRE-DONE (pid 79553, load 1.13-1.35, bb none).
gates: PINS-OK + ORACLE-GATE-24/24-PASS (1e627ce5 == matrix) + PGO-IDENT 24/24 x2 + std warn0 + PGO warn-known (profile-stale 1fn).

## stack-d1 std (tippgo vs d1pgo, n=14 REPS=7)

- tL0d +20.1% SEP 14/14 (1308.90 -> 1572.33). mL0d +17.9% SEP 14/14 (1262.63 -> 1488.10).
- 2 SEP / 22 OV / 0 slower. tL0e -0.6 OV / mL0e -0.6 OV. L5-neutral (tL5d +0.0, mL5d +0.0).
- drop-1: SAME 2 SEP (tL0d +20.1 / mL0d +17.9), directional agreement.
- banked R26 G1 medians reproduced EXACTLY (1308.90/1572.33/1262.63/1488.10).

## verdict: GO gate (PRE-REG v1: 0 slower + tL0d>=5 SEP)

- gate submit serial same claim (r27ab-gate.sh n=35 + laypad n=35).

## consumes

- DROP-r27-tL5d-prereg1 + port/bench/air/r27tL5d/ab/ (commit follows).

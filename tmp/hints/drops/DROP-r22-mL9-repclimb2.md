# DROP-r22-mL9-repclimb2 (drop-rep1 flip REPLICATES on R22: mL9e +SEP +3.8 margin 1.81, 8/0; stack re-anchored 4.4-4.8, short ~0.2-0.6)

lane: r22-mL9 | inputs: R22 PGO TSVs (lanes/r22-matrix @8429d258d, 20 files) + R21 recompute (repclimb1). verbatim cmp.py q(). no Air burned.

## replication (independent 2nd dataset, same procedure)

- R22 drop-0: mL9e OV +3.7 (113.58 (110.33-114.78) vs 117.81 (114.46-119.29)), 5 +SEP / 0 -SEP. reproduces matrix-2 EXACT.
- R22 drop-1 (n=60): mL9e +SEP +3.8 (113.90 (112.51-114.78) vs 118.26 (116.59-119.39)), margin 1.81 (1.6%). same 8 +SEP (5 + tL5d +6.2 / tL9d +6.2 / mL9e), 0 -SEP. flip 2/2 rounds, margin bigger than R21 (1.81 vs 1.15).
- procedure stability: same cells flip both rounds, no -SEP either round, medians ~unchanged (narrowing not gaming, memo bias-check 12/12 stands).

## stack re-anchor (R22 medians, rel-pts mL9e)

- PGO-drop1 3.8 (was 4.4 R21; PGO median sags 4.2>3.7 standard-rig) + T2 ~0.4 (text-measured, mixed unmeasured) + M3 0.1-0.4 + M2 0.1-0.2 = 4.4-4.8 (was 5.0-5.4). SHORT ~0.2-0.6 at generous ends.
- closers ranked: (1) prescreen MEDIAN decides (n=6 median >=5.0 => gate n=35 with ruling; <=4.5 => HOLD-bank); (2) T3-train alternative-PGO (unknown delta, needs prescreen); (3) huf code+len pack ~0.3 (parked ctx-risk, unbedded); (4) PGO round-noise (medians bounce 4.0/4.2/3.7; gate run has own median — not bankable).
- ruling flag stands (memo Q2): 3.8 leg needs prospective drop-rep1 blessing before ship math. matrix-2 declines retroactive — consistent.

## consumes

- DROP-r22-matrix-2-pgo (R22 anchors) | DROP-r22-mL9-repclimb1 (R21 flip) | ANSWER-r22-mL9-2-Q2 (burn plan + ruling flag).

# DROP-r27-mL9-t3watch1 (mL5e run-level: TWO-run opt elevation, 5+7; run7 bigger)

lane: r27-mL9 T3 | banked R26 PGO TSVs (bbase+bnew run1-10, n=70).
metric = time-ish (lower faster). ZERO new Air bytes (re-analysis).

## numbers (mL5e = mixed-128k L5 enc, 7 reps x 10 runs)

- base: n=70 min 874K / med 887K / max 914K. run-medians 884-890K (stable).
- opt: n=70 min 834K / med 844K / max 1028K. pack medians 840-844K;
  run5 869K (+3.2%) + run7 891K (+6.0%) elevated.
- overlap: 8/70 opt samples slower than base-min, ALL in run5 (3) + run7 (5).
  7/70 slower than base-med. base side clean, anomaly is opt-only.
- matrix-2 tagged suspect-opt:run5 only. run7 is the BIGGER offender
  (median shift +6.0% vs +3.2%, overlap 5 vs 3). two-run pattern, not one.

## watch rule for R27 (extends PRELIM tripwire, does not replace)

- flag if run5 OR run7 index recurs elevated (same-index recurrence on
  either), or >=2 runs show opt-side tail in one wave. multi-run recurrence
  weakens the noise verdict (single-run = tail luck; two-run twice = pattern).
- promotion conditions stand: drop-1 SEP-SLOWER same wave, or overlap
  resolving SEP-slower full-n primary. T3 evaluates at R27 matrix release.

## consumes

- DROP-r26-matrix-2-pgo + tmp/matrix-r26/pgo/ev/ TSVs + ANSWER-r27-mL9-1-PRELIM.

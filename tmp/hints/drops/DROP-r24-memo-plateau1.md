# DROP-r24-memo-plateau1 (warm-plateau support: W0 does NOT flatten intra-run ramp; PGO binaries climb ~2x steeper; plateau <=1.15% tight; zeros control 0.00%)

lane: r24-memo | rig plateau.py (R23, unmodified) on committed R23 gate TSVs (5 runs x 7 reps medians). archive NVME waves/r24-memo/plateau/plateau-r23gates.txt (7 analyses).

## climb rep1->rep7 / plateau rep5-7 spread (per-rep-position medians)

- tL9d gate: base +3.55% / 0.30%; new(D1P4+PGO) +8.49% / 0.37%.
- tL5d gate: base +3.53% / 0.29%; new +9.59% / 0.74%.
- tL1d gate: base +5.45% / 0.61%; new +7.42% / 0.71%.
- tL9d laypad (BOTH arms PGO, CFLAGS-only): base +7.30% / 0.73%; new +5.78% / 0.36%.
- mL9e gate: base +3.93% / 0.55% (replicates R23 ~3.9% anchor); new(M23B1P2+PGO) +4.70% / 1.15%.
- mL5e gate: base +2.16% / 0.45%; new +3.86% / 0.36%.
- zeros-64k L9 dec control: 0.00% / 0.00% BOTH arms (workload-driven, not rig artifact).

## verdicts

- (a) extended-warmup (W0 AB-pair discarded, GATE.log verified) does NOT flatten intra-run ramp: rep1-cold persists EVERY run (fresh process -> fresh heap per climb1). W0 warms environment, not per-run rep1. drop-rep1 still removes real cold-state under new standard; legitimacy case unchanged.
- (b) PGO binaries climb ~1.5-2.7x steeper than non-PGO same cell (decode +8.5-9.6 vs +3.5; enc +4.7/+3.9 vs +3.9/+2.2). follows the BINARY (laypad both-PGO both steep 7.3/5.8). mechanism: bigger icache footprint (pgoclose2: parse ld +16.6%, build ld +118%) -> colder rep1, warmer plateau. SUPPORTS climb1 residual-OPEN carrier = cache-line warmth (first timing-side evidence for it).
- (c) plateau reps5-7 tight everywhere (<=1.15%, mostly <=0.7%): warm-plateau reps are a stable estimator. rep5-7-only analysis would be tighter still at smaller n — matrix's call, rig offered.
- (d) methodology note (matrix): drop-rep1 lifts PGO arms DIFFERENTIALLY (steeper climb -> bigger drop-1 lift). under blessed prospective-only dual-reporting this is FINE (pre-registered, same rule both arms), but PGO-vs-nonPGO drop-1 deltas are partly ramp-shape, not pure code. ship bar evaluates PRIMARY (std) per land ruling — unaffected.

## consumes

- plateau.py + R23 gate TSVs (r23tL9d ab-gate/ab-lay, r23mL9 ab-gate, in-tree) | DROP-r23-memo-{climb1,pgoclose2} (mechanism + footprint) | LANE-R23-LAND sec2 (W0 standard + primary-bar rule).

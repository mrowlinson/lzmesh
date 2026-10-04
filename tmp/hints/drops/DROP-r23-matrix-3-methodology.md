# DROP-r23-matrix-3-methodology (PRE-REGISTER: extended-warmup rule = drop first timed rep per cell per run, uniform; R23-onward standard; R21/R22 verdicts stand)

lane: r23-matrix | base 9a4c6fc0c. filed BEFORE R23 PGO submit (prospective; no R23 PGO data exists yet).
status: RULE DECLARED. R23 PGO re-derivation under it follows as ADD1 post-data. mL9 n=35 gate may cite.

## rule text (the R23-onward standard)

- extended warmup: discard first timed rep per (corpus, level, op) per run-file, EVERY cell,
  BOTH sides, ALL rigs (matrix + PGO + future gates). n=70>60 (RUNS=10 x REPS=7); zeros-L0d
  floor n=66>56. no per-cell/per-side exceptions, no tuning.
- verdict engine UNTOUCHED: filter rows, then verbatim cmp.py (p10-p90 rule, same binary).
- filed R21/R22 verdicts STAND (OV as filed); ship math uses re-runs under this rule. retro
  re-verdict OPPOSED (memo Q2 position, land standing).
- standard-rig numbers stay alongside every re-derivation (continuity + audit).

## mechanism (why hygiene, not gaming)

- rep1-cold REAL (memo climb1): fresh heap addrs + cold lines, bimodal cold/warm pooling genuine.
- hides NO code term (climb1 beds): malloc-internals DEAD (ceiling ~1.2% vs 4-8% needed, trend
  coin-flip); pages DEAD (minflt positional 1/0.., majflt 0); ctx = jitter not mechanism;
  heap-reuse gradient PARTIAL (rep1 15-22/24 reused, flat from rep3); residual reps3-7 OPEN.
- shape (repclimb1): fixed-cost-over-rep gradient (mL0e 7.6% > mL9e 3.9% > tL9e ~1%);
  position-paired gaps ALL favor opt (+2.9..+5.3); overlap = pooled cold-vs-warm artifact.
- bias-check (memo Q2 FORMAL): rep1-only uplift same sign 12/12 (mL9e +3.3 vs +4.2 pooled).
  dropping narrows, never reverses.

## implementation (on lane branch)

- port/bench/droprep1.py <indir> <outdir> [--drop K=1]: order-preserving, header-preserving,
  provenance `# extended-warmup` trailer per file. bench.c + abench.c both emit reps r=0..N-1
  sequentially per cell (read first-hand), so first-row-per-cell == rep1 on BOTH sides.
- drop=0 is analysis-IDENTICAL (cmp output byte-equal, proven R22 PGO).
- R21 replication EXACT: mL9e +SEP +4.4 (113.43 (112.01-114.69) vs 118.37 (115.84-119.50),
  margin 1.15), 8 SEP / 0 slower. R22 replication EXACT: mL9e +SEP +3.8 (113.90 (112.51-114.78)
  vs 118.26 (116.59-119.39), margin 1.81), same 8 SEP (5 + tL5d +6.2 / tL9d +6.2 / mL9e).
- scale anchor (both pp): R22 mL9e drop-1 leg rel +3.8pts / gap-share ~+1.5pp (vs apple ~297).

## application plan

- R23 PGO: collect standard rig (comparability), derive standard (Mission A) + re-derive under
  rule (Mission B ADD1, mL9e SEP-flip expected 3/3).
- R23 matrix: standard-rig primary (ranking continuity); drop-1 uniformity check alongside
  (expect 0 matrix flips — gaps >> climb scale).
- mL9 re-gate: run standard n=35 collection, analyze with droprep1.py (tool on this branch).

## consumes

- DROP-r23-memo-climb1 (mechanism beds) | ANSWER-r22-mL9-1-Q2 (prospective-only formula) |
  DROP-r22-mL9-repclimb1/2 (flip 2/2 + re-anchor) | DROP-r22-memo-pgoflip1 (jitter frame) |
  bench.c/abench.c/cmp.py (first-hand reads) | R21/R22 PGO TSVs (replication inputs).
